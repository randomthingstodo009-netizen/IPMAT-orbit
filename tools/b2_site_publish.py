#!/usr/bin/env python3
"""Upload website content to an isolated private B2 bucket.

This is a publishing primitive, not a website integration: an asset appears in
Orbit only after the website is taught to use its URL. Credentials are read
from environment variables and are never written to the output or repository.
"""
import argparse
import hashlib
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import base64
from pathlib import Path

MAX_BYTES = 20 * 1024 * 1024
TYPES = {'.json': 'application/json', '.pdf': 'application/pdf',
         '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg'}


class PublishError(Exception):
    pass


def request_json(url, *, headers=None, body=None):
    payload = None if body is None else json.dumps(body).encode('utf-8')
    hdrs = dict(headers or {})
    if body is not None:
        hdrs['Content-Type'] = 'application/json'
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=payload, headers=hdrs), timeout=30) as response:
            return json.load(response)
    except (urllib.error.URLError, ValueError, OSError) as exc:
        # Provider responses can include credentials or request details; do not print them.
        raise PublishError('B2 request failed; check the bucket, key permissions and network.') from exc


def read_asset(path):
    path = Path(path)
    mime = TYPES.get(path.suffix.lower())
    if not mime:
        raise PublishError('Only JSON, PDF, PNG and JPEG files are supported.')
    try:
        with path.open('rb') as f:
            data = f.read(MAX_BYTES + 1)
    except OSError as exc:
        raise PublishError('Could not read the input file.') from exc
    if not data or len(data) > MAX_BYTES:
        raise PublishError('File must be nonempty and at most 20 MiB.')
    if mime == 'application/json':
        try:
            json.loads(data.decode('utf-8'))
        except (UnicodeDecodeError, ValueError) as exc:
            raise PublishError('JSON must be valid UTF-8 JSON.') from exc
    elif mime == 'application/pdf' and not data.startswith(b'%PDF-'):
        raise PublishError('The file is not a PDF.')
    elif mime == 'image/png' and not data.startswith(b'\x89PNG\r\n\x1a\n'):
        raise PublishError('The file is not a PNG.')
    elif mime == 'image/jpeg' and not data.startswith(b'\xff\xd8\xff'):
        raise PublishError('The file is not a JPEG.')
    return data, mime, path.suffix.lower()


def publish(path, env):
    data, mime, ext = read_asset(path)
    key_id = env.get('ORBIT_SITE_B2_KEY_ID', '')
    key = env.get('ORBIT_SITE_B2_APPLICATION_KEY', '')
    bucket_id = env.get('ORBIT_SITE_B2_BUCKET_ID', '')
    endpoint = env.get('ORBIT_SITE_CONTENT_ENDPOINT', '')
    private_id = env.get('B2_BUCKET_ID', '')
    if not all((key_id, key, bucket_id, private_id, endpoint)):
        raise PublishError('Set the site key, site bucket ID, student bucket ID and site content endpoint.')
    parsed = urllib.parse.urlsplit(endpoint)
    if parsed.scheme != 'https' or not parsed.hostname or not parsed.hostname.endswith('.supabase.co') or parsed.username or parsed.password or parsed.port or parsed.path != '/functions/v1/site-content' or parsed.query or parsed.fragment:
        raise PublishError('The site content endpoint must be the HTTPS Supabase site-content function URL.')
    if bucket_id == private_id:
        raise PublishError('The site bucket must be different from the private student bucket.')
    basic = base64.b64encode((key_id + ':' + key).encode()).decode()
    auth = request_json('https://api.backblazeb2.com/b2api/v3/b2_authorize_account',
                        headers={'Authorization': 'Basic ' + basic})
    try:
        info = auth['apiInfo']['storageApi']
        api = info['apiUrl'] + '/b2api/v3/'
        headers = {'Authorization': auth['authorizationToken']}
        account = auth['accountId']
        buckets = request_json(api + 'b2_list_buckets', headers=headers,
                               body={'accountId': account, 'bucketId': bucket_id})['buckets']
        bucket = next((b for b in buckets if b['bucketId'] == bucket_id and b['bucketType'] == 'allPrivate'), None)
        if not bucket:
            raise PublishError('Site bucket must exist and be private; no files were uploaded.')
        upload = request_json(api + 'b2_get_upload_url', headers=headers, body={'bucketId': bucket_id})
        # Names are based on content; publishing a new version never overwrites an old URL.
        name = 'site-assets/sha256-' + hashlib.sha256(data).hexdigest() + ext
        req = urllib.request.Request(upload['uploadUrl'], data=data, method='POST', headers={
            'Authorization': upload['authorizationToken'],
            'X-Bz-File-Name': urllib.parse.quote(name, safe='/'),
            'Content-Type': mime,
            'X-Bz-Content-Sha1': hashlib.sha1(data).hexdigest(),
            'X-Bz-Info-b2-cache-control': 'public, max-age=31536000, immutable',
        })
        try:
            with urllib.request.urlopen(req, timeout=60) as response:
                result = json.load(response)
        except (urllib.error.URLError, ValueError, OSError) as exc:
            raise PublishError('Upload failed or its result is uncertain; check B2 before retrying.') from exc
        if result.get('fileName') != name or result.get('bucketId') != bucket_id:
            raise PublishError('Upload response did not match the requested asset.')
        return endpoint + '?asset=' + urllib.parse.quote(name, safe='')
    except (KeyError, TypeError, ValueError) as exc:
        raise PublishError('Unexpected B2 response; no usable asset URL was returned.') from exc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', help='JSON, PDF, PNG or JPEG to publish through the public read-only function')
    args = parser.parse_args()
    try:
        print(publish(args.file, os.environ))
    except PublishError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

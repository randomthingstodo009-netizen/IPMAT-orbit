import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import b2_site_publish as p

ENV = {'ORBIT_SITE_B2_KEY_ID': 'id', 'ORBIT_SITE_B2_APPLICATION_KEY': 'secret',
       'ORBIT_SITE_B2_BUCKET_ID': 'site', 'B2_BUCKET_ID': 'student',
       'ORBIT_SITE_CONTENT_ENDPOINT': 'https://example.supabase.co/functions/v1/site-content'}

class Response(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *args): self.close()

class PublishTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / 'test.json'
        self.path.write_text('{"ok":true}', encoding='utf8')
        self.addCleanup(self.tmp.cleanup)

    def test_rejects_student_bucket_before_any_network_call(self):
        with patch.object(p, 'request_json') as call:
            with self.assertRaises(p.PublishError): p.publish(self.path, {**ENV, 'ORBIT_SITE_B2_BUCKET_ID': 'student'})
            call.assert_not_called()

    def test_invalid_file_fails(self):
        self.path.write_text('{bad', encoding='utf8')
        with self.assertRaises(p.PublishError): p.read_asset(self.path)

    def test_rejects_public_bucket(self):
        results = [{'accountId': 'account', 'authorizationToken': 'token', 'apiInfo': {'storageApi': {'apiUrl': 'https://api', 'downloadUrl': 'https://download'}}},
                   {'buckets': [{'bucketId': 'site', 'bucketName': 'bucket', 'bucketType': 'allPublic'}]}]
        with patch.object(p, 'request_json', side_effect=results), patch.object(p.urllib.request, 'urlopen') as upload:
            with self.assertRaises(p.PublishError): p.publish(self.path, ENV)
            upload.assert_not_called()

    def test_uploads_hash_addressed_asset(self):
        auth = {'accountId': 'account', 'authorizationToken': 'token', 'apiInfo': {'storageApi': {'apiUrl': 'https://api', 'downloadUrl': 'https://download'}}}
        buckets = {'buckets': [{'bucketId': 'site', 'bucketName': 'site-bucket', 'bucketType': 'allPrivate'}]}
        upload = {'uploadUrl': 'https://upload', 'authorizationToken': 'upload-token'}
        def open_upload(request, timeout):
            name = request.get_header('X-bz-file-name')
            return Response(json.dumps({'bucketId': 'site', 'fileName': name}).encode())
        with patch.object(p, 'request_json', side_effect=[auth, buckets, upload]), patch.object(p.urllib.request, 'urlopen', side_effect=open_upload):
            url = p.publish(self.path, ENV)
        self.assertTrue(url.startswith('https://example.supabase.co/functions/v1/site-content?asset=site-assets%2Fsha256-'))
        self.assertTrue(url.endswith('.json'))

if __name__ == '__main__': unittest.main()

// Exercise the real Edge Function handler with a simulated Auth and B2 API.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const { webcrypto } = require('node:crypto');
const user = 'aaaaaaaa-aaaa-4aaa-aaaa-aaaaaaaaaaaa';
const other = 'bbbbbbbb-bbbb-4bbb-bbbb-bbbbbbbbbbbb';
const key = `${user}/cccccccc-cccc-4ccc-8ccc-cccccccccccc/bm90ZXMucGRm`;
let handler, calls, listed, downloadData, bucketType = 'allPrivate';
const values = { SUPABASE_URL: 'https://auth.example', SUPABASE_ANON_KEY: 'anon', SUPABASE_SERVICE_ROLE_KEY: 'service', B2_KEY_ID: 'key', B2_APPLICATION_KEY: 'secret', B2_BUCKET_ID: 'bucket' };
const response = (v, status = 200) => new Response(JSON.stringify(v), { status });
async function fakeFetch(url, init = {}) {
  calls.push({ url: String(url), init });
  if (url === 'https://auth.example/rest/v1/rpc/orbit_reserve_private_file') return response(true);
  if (url === 'https://auth.example/rest/v1/rpc/orbit_set_private_file_state') return response(true);
  if (url === 'https://auth.example/rest/v1/rpc/orbit_release_private_file') return response(null);
  if (url === 'https://auth.example/auth/v1/user') {
    return init.headers.Authorization === 'Bearer good' ? response({ id: user }) : response({}, 401);
  }
  if (url === 'https://api.backblazeb2.com/b2api/v3/b2_authorize_account') return response({ authorizationToken: 'server-token', accountId: 'account', apiInfo: { storageApi: { apiUrl: 'https://b2.example', downloadUrl: 'https://download.example' } } });
  if (url.endsWith('/b2_list_buckets')) return response({ buckets: [{ bucketId: 'bucket', bucketType }] });
  if (url.endsWith('/b2_get_upload_url')) return response({ uploadUrl: 'https://upload.example', authorizationToken: 'upload-token' });
  if (url === 'https://upload.example') return response({ fileId: 'new' });
  if (url.endsWith('/b2_list_file_names')) return response({ files: listed, nextFileName: null });
  if (url.endsWith('/b2_delete_file_version')) return response({});
  if (url.startsWith('https://download.example/')) return new Response(downloadData);
  throw Error('unexpected fetch: ' + url);
}
const context = { Deno: { env: { get: (key) => values[key] }, serve: (fn) => { handler = fn; } }, fetch: fakeFetch, Request, Response, Headers, TextEncoder, TextDecoder, Uint8Array, URL, btoa, atob, crypto: webcrypto, console };
vm.runInNewContext(fs.readFileSync('supabase/functions/private-files/index.ts', 'utf8'), context);
function request(action, token, body, extra = {}) {
  return new Request('https://edge.example/private-files?action=' + action, { method: 'POST', headers: { ...(token ? { Authorization: 'Bearer ' + token } : {}), ...extra }, body: body === undefined ? undefined : body });
}
async function run() {
  calls = []; listed = []; downloadData = 'pdf';
  assert.equal((await handler(request('list'))).status, 401);
  assert.equal(calls.length, 0);
  assert.equal((await handler(request('list', 'bad'))).status, 401);
  assert.equal(calls.length, 1);
  calls = [];
  assert.equal((await handler(request('delete', 'good', JSON.stringify({ key: key.replace(user, other) })))).status, 404);
  assert.equal(calls.length, 1, 'cross-user key rejected before B2');
  assert.equal((await handler(request('upload', 'good', 'not a file', { 'x-orbit-file-name': 'a.pdf' }))).status, 400);
  assert.equal((await handler(request('upload', 'good', new Uint8Array(3 * 1024 * 1024 + 1), { 'x-orbit-file-name': 'a.pdf' }))).status, 413);
  calls = [];
  assert.equal((await handler(request('upload', 'good', '%PDF-1.4', { 'x-orbit-file-name': encodeURIComponent('नोट्स.pdf') }))).status, 200);
  const sent = calls.find((c) => c.url === 'https://upload.example');
  assert.equal(sent.init.headers['Content-Type'], 'application/pdf');
  assert.ok(decodeURIComponent(sent.init.headers['X-Bz-File-Name']).startsWith(user + '/'));
  assert.equal(sent.init.headers.Authorization, 'upload-token');
  listed = [{ fileName: key, fileId: 'real-id', action: 'upload', contentLength: 3, uploadTimestamp: 1 }];
  const list = await (await handler(request('list', 'good'))).json();
  assert.equal(list.files[0].name, 'notes.pdf');
  calls = [];
  let res = await handler(request('download', 'good', JSON.stringify({ key, fileId: 'evil-id' })));
  assert.equal(res.status, 200); assert.equal(await res.text(), 'pdf');
  assert.equal(res.headers.get('content-type'), 'application/octet-stream');
  assert.ok(calls.some((c) => c.url.includes('fileId=real-id')));
  calls = [];
  res = await handler(request('delete', 'good', JSON.stringify({ key, fileId: 'evil-id' })));
  assert.equal(res.status, 200);
  const deleted = JSON.parse(calls.find((c) => c.url.endsWith('/b2_delete_file_version')).init.body);
  assert.equal(deleted.fileId, 'real-id');
  listed = [{ fileName: key + 'extra', fileId: 'wrong', action: 'upload' }];
  assert.equal((await handler(request('delete', 'good', JSON.stringify({ key })))).status, 404);
  assert.equal((await handler(new Request('https://edge.example', { method: 'OPTIONS' }))).status, 204);
  bucketType = 'allPublic'; calls = [];
  assert.equal((await handler(request('upload', 'good', '%PDF-1.4', { 'x-orbit-file-name': 'safe.pdf' }))).status, 503);
  assert.ok(!calls.some((c) => c.url === 'https://upload.example'), 'public buckets must be rejected before upload');
  bucketType = 'allPrivate';
  delete values.B2_APPLICATION_KEY;
  assert.equal((await handler(request('list', 'good'))).status, 503);
  console.log('Private files: authentication, isolation, size, type, listing, download and delete checks passed.');
}
run().catch((error) => { console.error(error); process.exitCode = 1; });

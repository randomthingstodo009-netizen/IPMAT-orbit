const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
let handler, deleted = [], finish = 0, failDelete = false;
const user = 'aaaaaaaa-aaaa-4aaa-aaaa-aaaaaaaaaaaa';
const values = { SUPABASE_URL: 'https://auth.example', SUPABASE_SERVICE_ROLE_KEY: 'service', B2_BUCKET_ID: 'bucket', B2_KEY_ID: 'id', B2_APPLICATION_KEY: 'key' };
const resp = (v, status = 200) => new Response(JSON.stringify(v), { status });
async function fetchMock(url, init = {}) {
  url = String(url);
  if (url.includes('/rpc/orbit_verify_private_files_scheduler')) return resp(JSON.parse(init.body).p_token === 'a'.repeat(64));
  if (url.includes('/orbit_private_file_deletions?')) return resp([{ user_id: user }]);
  if (url.includes('/orbit_private_file_reservations?')) return resp([]);
  if (url.includes('/rpc/orbit_finish_private_file_deletion')) { finish++; return resp(null); }
  if (url.includes('b2_authorize_account')) return resp({ accountId: 'acct', authorizationToken: 'token', apiInfo: { storageApi: { apiUrl: 'https://b2.example' } } });
  if (url.includes('b2_list_buckets')) return resp({ buckets: [{ bucketId: 'bucket', bucketType: 'allPrivate' }] });
  if (url.includes('b2_list_file_versions')) return resp({ files: deleted.length ? [] : [{ fileName: user + '/file', fileId: 'version-1' }] });
  if (url.includes('b2_delete_file_version')) { if (failDelete) return resp({}, 500); deleted.push(JSON.parse(init.body)); return resp({}); }
  throw Error('Unexpected request ' + url);
}
vm.runInNewContext(fs.readFileSync('supabase/functions/private-files-maintenance/index.ts', 'utf8'), { Deno: { env: { get: (x) => values[x] }, serve: (fn) => { handler = fn; } }, fetch: fetchMock, Request, Response, URL, btoa, Date, console });
const request = (token) => new Request('https://edge.example', { method: 'POST', headers: { 'x-orbit-scheduler-token': token } });
(async () => {
  assert.equal((await handler(request('not-service'))).status, 401);
  failDelete = true;
  assert.equal((await handler(request('a'.repeat(64)))).status, 503);
  assert.equal(finish, 0, 'failed deletion must remain queued');
  failDelete = false;
  assert.equal((await handler(request('a'.repeat(64)))).status, 200);
  assert.equal(deleted[0].fileId, 'version-1');
  assert.equal(finish, 1, 'outbox acknowledged only after versions are gone');
  console.log('Private files maintenance: scheduler authorization and retryable cleanup passed.');
})().catch((e) => { console.error(e); process.exitCode = 1; });

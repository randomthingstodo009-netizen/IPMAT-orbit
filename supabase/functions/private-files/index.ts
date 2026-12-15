// Private student files, proxied through Supabase so B2 credentials never reach
// the browser. Use a dedicated PRIVATE bucket and a bucket-restricted key.
const cors = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Headers': 'authorization, apikey, content-type, x-orbit-file-name',
  'Access-Control-Allow-Methods': 'POST, OPTIONS',
  'Cache-Control': 'no-store',
};
const MAX_BYTES = 3 * 1024 * 1024;
const json = (value, status = 200) => new Response(JSON.stringify(value), {
  status, headers: { ...cors, 'Content-Type': 'application/json' },
});
const fail = (message, status) => json({ error: message }, status);
const env = (key) => Deno.env.get(key) || '';
const utf8 = new TextEncoder();

function encodeName(name) {
  return btoa(Array.from(utf8.encode(name), (b) => String.fromCharCode(b)).join(''))
    .replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
function decodeName(name) {
  try {
    const data = atob(name.replace(/-/g, '+').replace(/_/g, '/'));
    return new TextDecoder('utf-8', { fatal: true }).decode(Uint8Array.from(data, (c) => c.charCodeAt(0)));
  } catch { return 'download'; }
}
function mediaType(bytes) {
  if (bytes.length >= 5 && new TextDecoder().decode(bytes.slice(0, 5)) === '%PDF-') return 'application/pdf';
  if (bytes.length >= 3 && bytes[0] === 255 && bytes[1] === 216 && bytes[2] === 255) return 'image/jpeg';
  if (bytes.length >= 8 && [137,80,78,71,13,10,26,10].every((v, i) => bytes[i] === v)) return 'image/png';
  return '';
}
async function limitedBody(request, limit = MAX_BYTES) {
  if (Number(request.headers.get('content-length')) > limit) throw new Error('too-large');
  if (!request.body) return new Uint8Array();
  const reader = request.body.getReader();
  const chunks = []; let size = 0;
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    size += value.length;
    if (size > limit) { await reader.cancel(); throw new Error('too-large'); }
    chunks.push(value);
  }
  const result = new Uint8Array(size); let offset = 0;
  for (const chunk of chunks) { result.set(chunk, offset); offset += chunk.length; }
  return result;
}
async function b2json(url, token, body) {
  const response = await fetch(url, { method: 'POST', headers: {
    Authorization: token, 'Content-Type': 'application/json',
  }, body: JSON.stringify(body) });
  if (!response.ok) throw new Error('B2 request failed');
  return await response.json();
}
async function handle(request) {
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (request.method !== 'POST') return fail('Method not allowed.', 405);
  const token = request.headers.get('authorization') || '';
  if (!/^Bearer \S+$/i.test(token)) return fail('Please sign in.', 401);
  const supabaseUrl = env('SUPABASE_URL');
  const anon = env('SUPABASE_ANON_KEY');
  const keyId = env('B2_KEY_ID'); const appKey = env('B2_APPLICATION_KEY'); const bucketId = env('B2_BUCKET_ID');
  const service = env('SUPABASE_SERVICE_ROLE_KEY');
  if (!supabaseUrl || !anon || !service || !keyId || !appKey || !bucketId) return fail('Private files are not configured yet.', 503);
  const auth = await fetch(`${supabaseUrl}/auth/v1/user`, { headers: { Authorization: token, apikey: anon } });
  if (!auth.ok) return fail('Please sign in again.', 401);
  const user = await auth.json();
  if (!/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(user.id || '')) return fail('Please sign in again.', 401);
  const action = new URL(request.url).searchParams.get('action');
  if (!['list', 'upload', 'download', 'delete'].includes(action)) return fail('Unknown action.', 400);
  let bytes, name, input;
  if (action === 'upload') {
    try { name = decodeURIComponent(request.headers.get('x-orbit-file-name') || ''); } catch { return fail('Invalid filename.', 400); }
    name = name.trim();
    if (!name || utf8.encode(name).length > 180 || /[\x00-\x1f\x7f/\\]/.test(name)) return fail('Invalid filename.', 400);
    try { bytes = await limitedBody(request); } catch { return fail('Files must be at most 3 MB.', 413); }
    if (!mediaType(bytes)) return fail('Only PDF, JPEG and PNG files are accepted.', 400);
  } else if (action !== 'list') {
    // Restrict the body as well as the object name; clients never choose a fileId.
    if (Number(request.headers.get('content-length')) > 4096) return fail('Invalid request.', 400);
    try { input = JSON.parse(new TextDecoder().decode(await limitedBody(request, 4096))); } catch { return fail('Invalid request.', 400); }
    if (typeof input?.key !== 'string' || !input.key.startsWith(user.id + '/') ||
      !/^[0-9a-f-]{36}\/[0-9a-f-]{36}\/[A-Za-z0-9_-]+$/i.test(input.key) || input.key.length > 400) return fail('File not found.', 404);
  }
  const credentials = btoa(`${keyId}:${appKey}`);
  const authB2 = await fetch('https://api.backblazeb2.com/b2api/v3/b2_authorize_account', { headers: { Authorization: `Basic ${credentials}` } });
  if (!authB2.ok) throw new Error('B2 authorization failed');
  const b2 = await authB2.json();
  const api = b2.apiInfo.storageApi.apiUrl + '/b2api/v3/';
  const access = b2.authorizationToken;
  // Fail closed if an operator accidentally points this feature at a public bucket.
  const buckets = await b2json(api + 'b2_list_buckets', access, { accountId: b2.accountId, bucketId });
  if (!(buckets.buckets || []).some((bucket) => bucket.bucketId === bucketId && bucket.bucketType === 'allPrivate')) {
    return fail('Private files are not configured yet.', 503);
  }
  if (action === 'upload') {
    const key = `${user.id}/${crypto.randomUUID()}/${encodeName(name)}`;
    const reserved = await fetch(`${supabaseUrl}/rest/v1/rpc/orbit_reserve_private_file`, { method: 'POST', headers: { Authorization: `Bearer ${service}`, apikey: service, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_user: user.id, p_key: key, p_size: bytes.length }) });
    if (!reserved.ok) throw new Error('Reservation failed');
    if (!await reserved.json()) return fail('Storage limit reached: 25 files or 30 MB per account.', 409);
    // An uncertain upload outcome retains the reservation rather than allowing
    // concurrency or a network failure to bypass the quota.
    const upload = await b2json(api + 'b2_get_upload_url', access, { bucketId });
    const digest = new Uint8Array(await crypto.subtle.digest('SHA-1', bytes));
    const sha1 = Array.from(digest, (x) => x.toString(16).padStart(2, '0')).join('');
    const result = await fetch(upload.uploadUrl, { method: 'POST', headers: {
      Authorization: upload.authorizationToken, 'X-Bz-File-Name': encodeURIComponent(key),
      'Content-Type': mediaType(bytes), 'X-Bz-Content-Sha1': sha1,
    }, body: bytes });
    if (!result.ok) throw new Error('B2 upload failed');
    const marked = await fetch(`${supabaseUrl}/rest/v1/rpc/orbit_set_private_file_state`, { method: 'POST', headers: { Authorization: `Bearer ${service}`, apikey: service, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_user: user.id, p_key: key, p_state: 'stored' }) });
    if (!marked.ok || !await marked.json()) throw new Error('Reservation update failed');
    return json({ ok: true });
  }
  if (action === 'list') {
    const files = []; let startFileName;
    do {
      const page = await b2json(api + 'b2_list_file_names', access, { bucketId, prefix: user.id + '/', maxFileCount: 1000, ...(startFileName ? { startFileName } : {}) });
      for (const f of page.files || []) {
        const parts = f.fileName.split('/');
        if (f.action === 'upload' && parts.length === 3 && parts[0] === user.id) files.push({ key: f.fileName, name: decodeName(parts[2]), size: f.contentLength, uploadedAt: f.uploadTimestamp });
      }
      startFileName = page.nextFileName;
    } while (startFileName);
    return json({ files });
  }
  // Resolve the exact object inside the caller's prefix. Never trust an arbitrary
  // B2 file ID supplied by a browser for either a read or a deletion.
  const page = await b2json(api + 'b2_list_file_names', access, { bucketId, prefix: input.key, startFileName: input.key, maxFileCount: 1 });
  const file = (page.files || [])[0];
  if (!file || file.fileName !== input.key || file.action !== 'upload') return fail('File not found.', 404);
  if (action === 'delete') {
    const marked = await fetch(`${supabaseUrl}/rest/v1/rpc/orbit_set_private_file_state`, { method: 'POST', headers: { Authorization: `Bearer ${service}`, apikey: service, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_user: user.id, p_key: file.fileName, p_state: 'deleting' }) });
    if (!marked.ok || !await marked.json()) throw new Error('Reservation update failed');
    await b2json(api + 'b2_delete_file_version', access, { fileName: file.fileName, fileId: file.fileId });
    const released = await fetch(`${supabaseUrl}/rest/v1/rpc/orbit_release_private_file`, { method: 'POST', headers: { Authorization: `Bearer ${service}`, apikey: service, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_user: user.id, p_key: file.fileName }) });
    if (!released.ok) throw new Error('Reservation release failed');
    return json({ ok: true });
  }
  const download = await fetch(`${b2.apiInfo.storageApi.downloadUrl}/b2api/v3/b2_download_file_by_id?fileId=${encodeURIComponent(file.fileId)}`, { headers: { Authorization: access } });
  if (!download.ok) throw new Error('B2 download failed');
  return new Response(download.body, { headers: { ...cors, 'Content-Type': 'application/octet-stream', 'Content-Disposition': 'attachment', 'X-Content-Type-Options': 'nosniff' } });
}
Deno.serve(async (request) => {
  try { return await handle(request); }
  catch { return fail('Private files are temporarily unavailable. Please try again.', 502); }
});

// Public, read-only access to specifically named website content in a separate
// PRIVATE B2 bucket. Never use the student-file bucket for this endpoint.
const LIMIT = 20 * 1024 * 1024;
const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, OPTIONS',
  'X-Content-Type-Options': 'nosniff' };
const types = { json: 'application/json; charset=utf-8', pdf: 'application/pdf', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg' };
const error = (status) => new Response('Content unavailable', { status, headers: { ...cors, 'Cache-Control': 'no-store' } });

async function handle(req) {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (req.method !== 'GET') return error(405);
  const url = new URL(req.url);
  if ([...url.searchParams.keys()].some(k => k !== 'asset') || url.searchParams.getAll('asset').length !== 1) return error(400);
  const name = url.searchParams.get('asset') || '';
  const match = /^site-assets\/(supabase-)?sha256-([a-f0-9]{64})(?:-[a-z0-9]+(?:-[a-z0-9]+)*)?\.(json|pdf|png|jpg|jpeg)$/.exec(name);
  if (!match) return error(400);
  const env = k => Deno.env.get(k) || '';
  const service = env('SUPABASE_SERVICE_ROLE_KEY');
  const projectUrl = env('SUPABASE_URL');
  const studentId = env('B2_BUCKET_ID');
  if (!service || !projectUrl) return error(503);
  // Only catalogued assets are public. Enforce the same global uncached-fetch budget
  // for both storage backends before reading any private object.
  const permit = await fetch(projectUrl + '/rest/v1/rpc/orbit_site_content_permit', {
    method: 'POST', headers: { Authorization: 'Bearer ' + service, apikey: service, 'Content-Type': 'application/json' }, body: JSON.stringify({p_asset: name})
  });
  if (!permit.ok || !(await permit.json())) return error(404);
  // Supabase-backed assets bypass B2 entirely, which also keeps delivery working
  // when the separate B2 account reaches its transaction cap.
  if (match[1]) {
    const response = await fetch(projectUrl + '/storage/v1/object/orbit-site-assets/' + name, {
      headers: { Authorization: 'Bearer ' + service, apikey: service }, signal: AbortSignal.timeout(30000)
    });
    if (!response.ok || !response.body) return error(response.status === 404 ? 404 : 502);
    const mime = (response.headers.get('content-type') || '').split(';')[0].toLowerCase();
    if (mime !== types[match[3]]) return error(502);
    const bytes = new Uint8Array(await response.arrayBuffer());
    if (!bytes.length || bytes.length > LIMIT) return error(502);
    const digest = new Uint8Array(await crypto.subtle.digest('SHA-256', bytes));
    const hex = Array.from(digest, n => n.toString(16).padStart(2, '0')).join('');
    if (hex !== match[2]) return error(502);
    return new Response(bytes, { headers: { ...cors, 'Content-Type': mime,
      'Content-Disposition': ['png','jpg','jpeg'].includes(match[3]) ? 'inline' : 'attachment',
      'Cache-Control': 'public, max-age=31536000, immutable',
      'Content-Security-Policy': "default-src 'none'; sandbox" } });
  }
  if (!studentId) return error(503);
  const secrets = await fetch(projectUrl + '/rest/v1/rpc/orbit_site_content_credentials', {
    method: 'POST', headers: { Authorization: 'Bearer ' + service, apikey: service, 'Content-Type': 'application/json' }, body: '{}'
  });
  if (!secrets.ok) return error(503);
  const credentials = await secrets.json();
  const bucketId = credentials?.orbit_site_b2_bucket_id;
  const keyId = credentials?.orbit_site_b2_key_id;
  const key = credentials?.orbit_site_b2_application_key;
  if (!bucketId || bucketId === studentId || !keyId || !key) return error(503);
  const auth = await fetch('https://api.backblazeb2.com/b2api/v3/b2_authorize_account', {
    headers: { Authorization: 'Basic ' + btoa(keyId + ':' + key) }
  });
  if (!auth.ok) return error(502);
  const b2 = await auth.json();
  if (b2.apiInfo?.storageApi?.bucketId !== bucketId) return error(503);
  const api = b2.apiInfo.storageApi.apiUrl + '/b2api/v3/';
  const headers = { Authorization: b2.authorizationToken, 'Content-Type': 'application/json' };
  async function b2json(operation, body) {
    const response = await fetch(api + operation, { method: 'POST', headers, body: JSON.stringify(body) });
    if (!response.ok) throw new Error('B2 request failed');
    return await response.json();
  }
  const buckets = await b2json('b2_list_buckets', { accountId: b2.accountId, bucketId });
  if (!(buckets.buckets || []).some(b => b.bucketId === bucketId && b.bucketType === 'allPrivate')) return error(503);
  const listing = await b2json('b2_list_file_names', { bucketId, prefix: name, startFileName: name, maxFileCount: 1 });
  const file = (listing.files || [])[0];
  if (!file || file.fileName !== name || file.action !== 'upload') return error(404);
  if (!Number.isSafeInteger(file.contentLength) || file.contentLength <= 0 || file.contentLength > LIMIT) return error(502);
  const response = await fetch(b2.apiInfo.storageApi.downloadUrl + '/b2api/v3/b2_download_file_by_id?fileId=' + encodeURIComponent(file.fileId), {
    headers: { Authorization: b2.authorizationToken }
  });
  if (!response.ok || !response.body) return error(502);
  // Enforce the actual byte limit, not just the metadata or Content-Length.
  const reader = response.body.getReader(); const chunks = []; let size = 0;
  while (true) {
    const part = await reader.read();
    if (part.done) break;
    size += part.value.length;
    if (size > LIMIT || size > file.contentLength) { await reader.cancel(); return error(502); }
    chunks.push(part.value);
  }
  if (size !== file.contentLength) return error(502);
  const bytes = new Uint8Array(size); let offset = 0;
  for (const chunk of chunks) { bytes.set(chunk, offset); offset += chunk.length; }
  const digest = new Uint8Array(await crypto.subtle.digest('SHA-256', bytes));
  const hex = Array.from(digest, n => n.toString(16).padStart(2, '0')).join('');
  if (hex !== match[2]) return error(502);
  return new Response(bytes, { headers: { ...cors, 'Content-Type': types[match[3]],
    'Content-Disposition': match[3] === 'png' || match[3] === 'jpg' || match[3] === 'jpeg' ? 'inline' : 'attachment', 'Cache-Control': 'public, max-age=31536000, immutable',
    'Content-Security-Policy': "default-src 'none'; sandbox" } });
}
Deno.serve(async req => { try { return await handle(req); } catch { return error(502); } });

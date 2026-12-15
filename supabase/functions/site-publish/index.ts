// Trusted operator only. Tokens and B2 keys are stored server-side in Vault.
// Publishing an asset does NOT make it appear on the website automatically.
const LIMIT = 3 * 1024 * 1024;
const MAX_BODY = 4 * 1024 * 1024 + 8192;
const types = { json: 'application/json', pdf: 'application/pdf', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg' };
const json = (obj, status = 200) => new Response(JSON.stringify(obj), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' } });
async function bodyLimited(req) {
  if (Number(req.headers.get('content-length') || 0) > MAX_BODY || !req.body) throw Error('body');
  const r = req.body.getReader(), chunks = []; let len = 0;
  while (true) { const v = await r.read(); if (v.done) break; len += v.value.length;
    if (len > MAX_BODY) { await r.cancel(); throw Error('body'); } chunks.push(v.value); }
  const bytes = new Uint8Array(len); let i = 0;
  for (const chunk of chunks) { bytes.set(chunk, i); i += chunk.length; }
  return JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(bytes));
}
const hex = a => Array.from(a, x => x.toString(16).padStart(2, '0')).join('');
async function handle(req) {
  if (req.method !== 'POST') return json({error:'Method not allowed'}, 405);
  const env = n => Deno.env.get(n) || '', service = env('SUPABASE_SERVICE_ROLE_KEY'), base = env('SUPABASE_URL');
  if (!service || !base || !env('B2_BUCKET_ID')) return json({error:'Not configured'}, 503);
  const h = {Authorization:'Bearer ' + service, apikey:service, 'Content-Type':'application/json'};
  const v = await fetch(base + '/rest/v1/rpc/orbit_verify_site_publisher', {method:'POST', headers:h,
    body:JSON.stringify({p_token:req.headers.get('x-orbit-site-publisher-token') || ''})});
  if (!v.ok || !(await v.json())) return json({error:'Unauthorized'}, 401);
  let input;
  try { input = await bodyLimited(req); } catch { return json({error:'Invalid request'}, 400); }
  const ext = input?.type;
  if (!Object.hasOwn(types, ext) || typeof input?.base64 !== 'string' || input.base64.length > 4 * Math.ceil(LIMIT / 3) || !/^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$/.test(input.base64)) return json({error:'Invalid asset'}, 400);
  let data;
  try { const raw = atob(input.base64); data = Uint8Array.from(raw, x => x.charCodeAt(0)); }
  catch { return json({error:'Invalid asset'}, 400); }
  if (!data.length || data.length > LIMIT) return json({error:'Invalid asset size'}, 400);
  if (ext === 'json') { try { JSON.parse(new TextDecoder('utf-8', {fatal:true}).decode(data)); } catch { return json({error:'Invalid JSON'}, 400); } }
  if (ext === 'pdf' && new TextDecoder().decode(data.slice(0,5)) !== '%PDF-') return json({error:'Invalid PDF'},400);
  if (ext === 'png' && ![137,80,78,71,13,10,26,10].every((v,i)=>data[i]===v)) return json({error:'Invalid PNG'},400);
  if ((ext === 'jpg' || ext === 'jpeg') && !(data[0]===255 && data[1]===216 && data[2]===255)) return json({error:'Invalid JPEG'},400);
  const secret = await fetch(base + '/rest/v1/rpc/orbit_site_content_credentials', {method:'POST',headers:h,body:'{}'});
  if (!secret.ok) return json({error:'Not configured'},503);
  const c = await secret.json(), bucketId = c?.orbit_site_b2_bucket_id;
  if (!bucketId || bucketId === env('B2_BUCKET_ID') || !c?.orbit_site_b2_key_id || !c?.orbit_site_b2_application_key) return json({error:'Not configured'},503);
  const a = await fetch('https://api.backblazeb2.com/b2api/v3/b2_authorize_account', {headers:{Authorization:'Basic ' + btoa(c.orbit_site_b2_key_id+':'+c.orbit_site_b2_application_key)}});
  if (!a.ok) return json({error:'Storage unavailable'},502);
  const b2 = await a.json(), api = b2.apiInfo.storageApi.apiUrl + '/b2api/v3/', bh = {Authorization:b2.authorizationToken,'Content-Type':'application/json'};
  if (b2.apiInfo.storageApi.bucketId !== bucketId) return json({error:'Invalid storage scope'},503);
  async function apiJson(op, body) { const r=await fetch(api+op,{method:'POST',headers:bh,body:JSON.stringify(body)}); if(!r.ok) throw Error('B2'); return await r.json(); }
  const buckets = await apiJson('b2_list_buckets',{accountId:b2.accountId,bucketId});
  if (!(buckets.buckets || []).some(b=>b.bucketId===bucketId&&b.bucketType==='allPrivate')) return json({error:'Invalid storage bucket'},503);
  const sha256 = hex(new Uint8Array(await crypto.subtle.digest('SHA-256',data)));
  const sha1 = hex(new Uint8Array(await crypto.subtle.digest('SHA-1',data)));
  const name = 'site-assets/sha256-' + sha256 + '.' + ext;
  const upload = await apiJson('b2_get_upload_url',{bucketId});
  const result = await fetch(upload.uploadUrl,{method:'POST',headers:{Authorization:upload.authorizationToken,'X-Bz-File-Name':encodeURIComponent(name),'Content-Type':types[ext],'X-Bz-Content-Sha1':sha1},body:data});
  if(!result.ok) return json({error:'Upload failed or uncertain'},502);
  const stored = await result.json();
  if(stored.fileName!==name||stored.bucketId!==bucketId) return json({error:'Upload response mismatch'},502);
  return json({ok:true,asset:name,sha256,size:data.length});
}
Deno.serve(async req => { try { return await handle(req); } catch { return json({error:'Publishing unavailable'},502); } });

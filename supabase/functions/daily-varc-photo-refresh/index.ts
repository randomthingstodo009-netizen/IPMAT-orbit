// Photo-only Daily VARC import. Only licensed Wikimedia Commons JPEGs with
// strong lexical evidence in both the headword and definition can be published.
const BATCH = 8;
const MAX_BYTES = 3 * 1024 * 1024;
const MANIFEST = 'https://raw.githubusercontent.com/randomthingstodo009-netizen/IPMAT-orbit/0472302806f0541afe2c799786b0f08d29fe318f/assets/daily/daily-varc-image-manifest.json.gz';
const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'POST, OPTIONS', 'Access-Control-Allow-Headers': 'content-type, x-orbit-site-publisher-token, x-orbit-worker-key' };
const json = (data: unknown, status = 200) => new Response(JSON.stringify(data), { status, headers: { ...cors, 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const norm = (s: string) => s.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const stop = new Set('a an the to of in on at by for from with as or and is are be being it this that something someone which who whose their its one typically usually often may might can could would should will when where how what'.split(/\s+/));
const words = (s: string) => (norm(s).match(/[a-z0-9]{3,}/g) || []).filter(x => !stop.has(x));
const text = (v: unknown) => typeof v === 'string' ? v.replace(/<[^>]*>/g, ' ').replace(/&nbsp;/gi, ' ').replace(/&amp;/gi, '&').replace(/&quot;/gi, '"').replace(/&#39;|&apos;/gi, "'").replace(/\s+/g, ' ').trim() : '';
const hex = (b: Uint8Array) => Array.from(b, x => x.toString(16).padStart(2, '0')).join('');
const licenseOK = (s: string) => { const n = s.toLowerCase().trim(); return n === 'cc0' || n === 'public domain' || n === 'public domain mark' || /^cc by(?:-sa)?(?:\s|$)/.test(n); };
async function fetchJSON(url: string, init: RequestInit = {}, ms = 30000) {
  for (let attempt = 0; attempt < 3; attempt++) {
    const r = await fetch(url, { ...init, signal: AbortSignal.timeout(ms) });
    if (r.status === 429 && attempt < 2) {
      const raw = r.headers.get('retry-after') || '';
      const parsed = /^\d+(?:\.\d+)?$/.test(raw) ? Number(raw) * 1000 : Date.parse(raw) - Date.now();
      const wait = Number.isFinite(parsed) && parsed > 0 ? parsed : 10000;
      await new Promise(resolve => setTimeout(resolve, Math.min(60000, Math.max(1500, wait)) + Math.floor(Math.random() * 700)));
      continue;
    }
    if (!r.ok) throw Error('http-' + r.status);
    return await r.json();
  }
  throw Error('http-429');
}
async function manifest() {
  const r = await fetch(MANIFEST, { signal: AbortSignal.timeout(30000) }); if (!r.ok || !r.body) throw Error('manifest');
  const stream = r.body.pipeThrough(new DecompressionStream('gzip'));
  const d = await new Response(stream).json(); if (!Array.isArray(d?.items) || d.items.length !== 824) throw Error('manifest-count'); return d.items;
}
async function verify(base: string, key: string, token: string) {
  const r = await fetch(base + '/rest/v1/rpc/orbit_verify_site_publisher', { method: 'POST', headers: { Authorization: 'Bearer ' + key, apikey: key, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_token: token }), signal: AbortSignal.timeout(10000) });
  return r.ok && await r.json() === true;
}
async function candidateFor(w: any) {
  const meaning = [...new Set([...words(w.meaning), ...(Array.isArray(w.synonyms) ? w.synonyms.flatMap(words) : [])])];
  const usage = words(typeof w.usage === 'string' ? w.usage : '');
  if (!meaning.length) return null;
  const queries = [...new Set([w.term, [...meaning.slice(0, 2), ...usage.slice(0, 2)].join(' ')])].filter(Boolean);
  let best: any = null;
  for (const q of queries) {
    const u = new URL('https://commons.wikimedia.org/w/api.php');
    u.search = new URLSearchParams({ action: 'query', generator: 'search', gsrnamespace: '6', gsrsearch: q, gsrlimit: '18', prop: 'imageinfo', iiprop: 'url|extmetadata|size|mime', iiurlwidth: '1200', format: 'json' }).toString();
    const data = await fetchJSON(u.toString(), { headers: { 'User-Agent': 'IPMATOrbitDailyVARC/1.0 (photo cards; attribution retained)' } });
    if (data?.error) {
      if (data.error.code === 'cirrussearch-too-busy-error') await new Promise(resolve => setTimeout(resolve, 12000));
      continue;
    }
    for (const p of Object.values(data?.query?.pages || {}) as any[]) {
      const ii = p?.imageinfo?.[0], m = ii?.extmetadata || {}; if (!ii || ii.mime !== 'image/jpeg' || !licenseOK(text(m.LicenseShortName?.value)) || ii.width < 600 || ii.height < 400) continue;
      const title = text(p.title).replace(/^File:/, ''), desc = text(m.ImageDescription?.value || m.ObjectName?.value || ''), evidence = title + ' ' + desc;
      if (/(diagram|illustration|drawing|engraving|woodcut|lithograph|map|logo|icon|chart|screenshot|poster|painting|sculpture|coat of arms|3d render|computer[- ]generated|digital art|book cover|album cover)/i.test(evidence)) continue;
      const surface = words(evidence), et = new Set(surface.flatMap(x => [x, x.endsWith('s') && x.length > 4 ? x.slice(0, -1) : x]));
      const head = words(w.term), headSet = new Set(head), semantic = meaning.filter(x => !headSet.has(x));
      const hits = semantic.filter(x => et.has(x)).length, exactHead = head.length > 0 && head.every(x => et.has(x));
      const usageHits = usage.filter(x => !headSet.has(x) && et.has(x)).length;
      if (!(hits >= 2 || hits >= 1 && usageHits >= 1 || exactHead && hits >= 1)) continue;
      const titleHits = words(title).filter(x => meaning.includes(x) || head.includes(x) || usage.includes(x)).length;
      const score = hits / Math.min(5, meaning.length) + (exactHead ? .25 : 0) + (usageHits ? .08 : 0) + Math.min(.1, titleHits * .025);
      if (score < .42 || !/^https:\/\/(?:upload|thumb)\.wikimedia\.org\//.test(ii.thumburl || '')) continue;
      const x = { score, url: ii.thumburl, mime: ii.thumbmime || ii.mime, source: ii.descriptionurl, title, description: desc || title, creator: text(m.Artist?.value || m.Credit?.value || 'Wikimedia Commons contributor'), license: text(m.LicenseShortName?.value), licenseUrl: m.LicenseUrl?.value || 'https://commons.wikimedia.org/wiki/Commons:Licensing' };
      if (x.mime !== 'image/jpeg' || !x.source?.startsWith('https://commons.wikimedia.org/wiki/File:') || !x.licenseUrl.startsWith('https://')) continue;
      if (!best || x.score > best.score) best = x;
    }
    if (best?.score >= .65) break;
  }
  if (!best) return null;
  const r = await fetch(best.url, { signal: AbortSignal.timeout(30000), headers: { 'User-Agent': 'IPMATOrbitDailyVARC/1.0' } });
  if (!r.ok || !r.headers.get('content-type')?.toLowerCase().startsWith('image/jpeg')) throw Error('image-download');
  const bytes = new Uint8Array(await r.arrayBuffer()); if (bytes.length < 5000 || bytes.length > MAX_BYTES || bytes[0] !== 255 || bytes[1] !== 216 || bytes[2] !== 255) throw Error('image-not-jpeg');
  return { ...best, bytes };
}
async function credentials(base: string, key: string, studentBucket: string) {
  const c = await fetchJSON(base + '/rest/v1/rpc/orbit_site_content_credentials', { method: 'POST', headers: { Authorization: 'Bearer ' + key, apikey: key, 'Content-Type': 'application/json' }, body: '{}' });
  if (!c.orbit_site_b2_bucket_id || c.orbit_site_b2_bucket_id === studentBucket || !c.orbit_site_b2_key_id || !c.orbit_site_b2_application_key) throw Error('b2-config');
  return c;
}
async function storeB2(photo: any, c: any, studentBucket: string) {
  if (c.orbit_site_b2_bucket_id === studentBucket) throw Error('wrong-bucket');
  const auth = await fetchJSON('https://api.backblazeb2.com/b2api/v3/b2_authorize_account', { headers: { Authorization: 'Basic ' + btoa(c.orbit_site_b2_key_id + ':' + c.orbit_site_b2_application_key) } });
  const storage = auth?.apiInfo?.storageApi; if (storage?.bucketId !== c.orbit_site_b2_bucket_id) throw Error('b2-scope');
  const api = storage.apiUrl + '/b2api/v3/', headers = { Authorization: auth.authorizationToken, 'Content-Type': 'application/json' };
  const call = (op: string, body: unknown) => fetchJSON(api + op, { method: 'POST', headers, body: JSON.stringify(body) });
  const buckets = await call('b2_list_buckets', { accountId: auth.accountId, bucketId: c.orbit_site_b2_bucket_id });
  if (!(buckets.buckets || []).some((b: any) => b.bucketId === c.orbit_site_b2_bucket_id && b.bucketType === 'allPrivate')) throw Error('b2-not-private');
  const digest = hex(new Uint8Array(await crypto.subtle.digest('SHA-256', photo.bytes))), name = `site-assets/sha256-${digest}.jpg`;
  const up = await call('b2_get_upload_url', { bucketId: c.orbit_site_b2_bucket_id });
  const sha1 = hex(new Uint8Array(await crypto.subtle.digest('SHA-1', photo.bytes)));
  const r = await fetch(up.uploadUrl, { method: 'POST', signal: AbortSignal.timeout(45000), body: photo.bytes, headers: { Authorization: up.authorizationToken, 'X-Bz-File-Name': encodeURIComponent(name), 'Content-Type': 'image/jpeg', 'X-Bz-Content-Sha1': sha1 } });
  if (!r.ok) throw Error('b2-upload'); const saved = await r.json(); if (saved.fileName !== name || saved.bucketId !== c.orbit_site_b2_bucket_id) throw Error('b2-mismatch'); return name;
}
async function register(base: string, key: string, w: any, photo: any, asset: string) {
  const metadata = { term_key: w.term_key, term: w.term, meaning: w.meaning, alt: photo.description.slice(0, 480), source_page: photo.source, source_id: photo.source, creator: photo.creator.slice(0, 280), license: photo.license, license_url: photo.licenseUrl };
  const r = await fetch(base + '/rest/v1/orbit_site_catalog', { method: 'POST', headers: { Authorization: 'Bearer ' + key, apikey: key, 'Content-Type': 'application/json', Prefer: 'return=minimal' }, body: JSON.stringify({ asset, title: `Daily VARC photo: ${w.term}`.slice(0, 120), description: `Topic-matched licensed photo for Daily VARC; attribution is in metadata.`, kind: 'daily-image', metadata }), signal: AbortSignal.timeout(15000) });
  if (!r.ok) throw Error('catalog-' + r.status);
}
async function jobPatch(base: string, key: string, id: string, value: unknown) {
  const r = await fetch(base + '/rest/v1/orbit_daily_varc_image_jobs?id=eq.' + encodeURIComponent(id), { method: 'PATCH', headers: { Authorization: 'Bearer ' + key, apikey: key, 'Content-Type': 'application/json', Prefer: 'return=minimal' }, body: JSON.stringify(value), signal: AbortSignal.timeout(10000) }); if (!r.ok) throw Error('job-patch');
}
async function countJob(base: string, key: string, id: string) {
  const r = await fetchJSON(base + '/rest/v1/orbit_daily_varc_image_jobs?id=eq.' + encodeURIComponent(id) + '&select=completed,failed', { headers: { Authorization: 'Bearer ' + key, apikey: key } }); return r[0] || { completed: 0, failed: 0 };
}
async function batch(base: string, key: string, bucket: string, job: string, items: any[], remain: any[], all: any[], photoOnly: boolean) {
  await jobPatch(base, key, job, { status: 'running' });
  const rows = await fetchJSON(base + '/rest/v1/orbit_site_catalog?kind=eq.daily-image&select=metadata&limit=1000', { headers: { Authorization: 'Bearer ' + key, apikey: key } });
  const existing = new Set((rows || []).map((x: any) => x.metadata?.term_key));
  const sources = new Set((rows || []).map((x: any) => x.metadata?.source_id).filter(Boolean));
  const c = await credentials(base, key, bucket);
  let firstFailure = '';
  const importOne = async (w: any) => {
    if (existing.has(w.term_key)) return true;
    try {
      const photo = await candidateFor(w); if (!photo || sources.has(photo.source)) throw Error('no-unique-relevant-photo-match');
      sources.add(photo.source);
      const asset = await storeB2(photo, c, bucket); await register(base, key, w, photo, asset); existing.add(w.term_key); return true;
    } catch (e) { firstFailure ||= e instanceof Error ? e.message.slice(0, 100) : 'import-error'; return false; }
  };
  const results: boolean[] = [];
  for (let offset = 0; offset < items.length; offset += 2) results.push(...await Promise.all(items.slice(offset, offset + 2).map(importOne)));
  const ok = results.filter(Boolean).length, fail = results.length - ok, old = await countJob(base, key, job);
  await jobPatch(base, key, job, { completed: old.completed + ok, failed: old.failed + fail, last_error: fail ? `Photo import pending: ${firstFailure || 'no relevant result'}` : null });
  if (remain.length) {
    // Pace chained Edge Function invocations below the gateway's burst ceiling.
    await new Promise(resolve => setTimeout(resolve, 12000));
    let scheduled = false, why = 'no response';
    for (let i = 0; i < 3 && !scheduled; i++) {
      try {
        const r = await fetch(base + '/functions/v1/daily-varc-photo-refresh', { method: 'POST', signal: AbortSignal.timeout(25000), headers: { 'Content-Type': 'application/json', 'x-orbit-worker-key': key }, body: JSON.stringify({ job_id: job, items: remain.slice(0, BATCH), remaining: remain.slice(BATCH), all, photo_only: true }) });
        const detail = (await r.text().catch(() => '')).replace(/\s+/g, ' ').slice(0, 180); if (r.ok) scheduled = true; else {
          why = `HTTP ${r.status}: ${detail}`;
          const retry = /Retry after (\d+)ms/i.exec(detail);
          if (r.status === 429 && retry) await new Promise(resolve => setTimeout(resolve, Math.min(45000, Number(retry[1]) + 500)));
        }
      } catch (e) { why = e instanceof Error ? e.message : 'network error'; }
      if (!scheduled && i < 2 && !/Retry after \d+ms/i.test(why)) await new Promise(resolve => setTimeout(resolve, 1500 * (i + 1)));
    }
    if (!scheduled) await jobPatch(base, key, job, { status: 'partial', last_error: 'Continuation failure: ' + why });
  } else {
    const n = await countJob(base, key, job); await jobPatch(base, key, job, { status: n.failed ? 'partial' : 'complete' });
  }
}
Deno.serve(async req => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (req.method !== 'POST') return json({ error: 'Method not allowed' }, 405);
  const env = (k: string) => Deno.env.get(k) || '', key = env('SUPABASE_SERVICE_ROLE_KEY'), base = env('SUPABASE_URL'), student = env('B2_BUCKET_ID');
  if (!key || !base || !student) return json({ error: 'Not configured' }, 503);
  let body: any; try { body = await req.json(); } catch { return json({ error: 'Invalid JSON' }, 400); }
  const internal = req.headers.get('x-orbit-worker-key') === key;
  let id: string, items: any[], remaining: any[], all: any[], photoOnly = false;
  if (internal) {
    if (!/^[0-9a-f-]{36}$/.test(body?.job_id || '') || !Array.isArray(body.items) || body.items.length > BATCH || !Array.isArray(body.remaining) || !Array.isArray(body.all)) return json({ error: 'Invalid continuation' }, 400);
    id = body.job_id; items = body.items; remaining = body.remaining; all = body.all; photoOnly = true;
  } else {
    const publisher = req.headers.get('x-orbit-site-publisher-token') || ''; if (!await verify(base, key, publisher)) return json({ error: 'Unauthorized' }, 401);
    try {
      const words = body?.manifest_url === 'daily-varc-v1' ? await manifest() : body?.items;
      if (!Array.isArray(words) || words.length !== 824) return json({ error: 'Expected the pinned 824-word manifest' }, 400);
      all = words.map((w: any) => ({ ...w, term_key: norm(w.term).replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 120) }));
      const created = await fetchJSON(base + '/rest/v1/orbit_daily_varc_image_jobs', { method: 'POST', headers: { Authorization: 'Bearer ' + key, apikey: key, 'Content-Type': 'application/json', Prefer: 'return=representation' }, body: JSON.stringify({ total: all.length, status: 'queued' }) });
      id = created?.[0]?.id; if (!id) throw Error('job-create'); items = all.slice(0, BATCH); remaining = all.slice(BATCH); photoOnly = true;
    } catch (e) { return json({ error: e instanceof Error ? e.message : 'Import setup failed' }, 503); }
  }
  const work = batch(base, key, student, id, items, remaining, all, photoOnly).catch(async () => { try { await jobPatch(base, key, id, { status: 'partial', last_error: 'Batch runtime failure; retry the pending words.' }); } catch {} });
  const runtime = (globalThis as any).EdgeRuntime; if (runtime?.waitUntil) { runtime.waitUntil(work); return json({ ok: true, job_id: id, queued: !internal }, 202); }
  await work; return json({ ok: true, job_id: id }, 202);
});
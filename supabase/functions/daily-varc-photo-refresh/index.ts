// Compatibility entry point for the former photo-only importer. Forward work to
// the image worker, which now prefers relevant licensed photos and falls back
// only to visibly labeled, topic-specific AI-generated scenes.
const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'POST, OPTIONS',
  'Access-Control-Allow-Headers': 'content-type, x-orbit-site-publisher-token, x-orbit-worker-key',
  'X-Content-Type-Options': 'nosniff' };
const json = (body: unknown, status = 200) => new Response(JSON.stringify(body), {
  status, headers: { ...cors, 'Content-Type': 'application/json', 'Cache-Control': 'no-store' }
});
const BATCH = 2;
async function readBody(req: Request) {
  const length = Number(req.headers.get('content-length') || 0);
  if (length > 1_000_000) throw Error('input');
  return await req.json();
}
async function patchJob(base: string, service: string, id: string, body: Record<string, unknown>) {
  const res = await fetch(base + '/rest/v1/orbit_daily_varc_image_jobs?id=eq.' + encodeURIComponent(id), {
    method: 'PATCH', headers: { Authorization: 'Bearer ' + service, apikey: service,
      'Content-Type': 'application/json', Prefer: 'return=minimal' },
    body: JSON.stringify(body), signal: AbortSignal.timeout(10_000)
  });
  if (!res.ok) throw Error('job-patch');
}
async function lastError(base: string, service: string, id: string) {
  const res = await fetch(base + '/rest/v1/orbit_daily_varc_image_jobs?id=eq.' + encodeURIComponent(id) + '&select=last_error', {
    headers: { Authorization: 'Bearer ' + service, apikey: service }, signal: AbortSignal.timeout(10_000)
  });
  if (!res.ok) throw Error('job-read');
  const rows = await res.json(); return rows?.[0]?.last_error || null;
}
async function delegate(base: string, service: string, body: unknown, headers: Record<string,string>) {
  const res = await fetch(base + '/functions/v1/daily-varc-image-worker', {
    method: 'POST', headers: { 'Content-Type': 'application/json', ...headers },
    body: JSON.stringify(body), signal: AbortSignal.timeout(25_000)
  });
  const text = await res.text();
  return new Response(text, { status: res.status, headers: { ...cors, 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
}
Deno.serve(async req => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (req.method !== 'POST') return json({ error: 'Method not allowed' }, 405);
  const env = (name: string) => Deno.env.get(name) || '';
  const service = env('SUPABASE_SERVICE_ROLE_KEY'), base = env('SUPABASE_URL');
  if (!service || !base) return json({ error: 'Not configured' }, 503);
  let body: any;
  try { body = await readBody(req); } catch { return json({ error: 'Invalid request' }, 400); }
  if (req.headers.get('x-orbit-worker-key') === service) {
    if (!/^[0-9a-f-]{36}$/.test(body?.job_id || '') || !Array.isArray(body.all) || body.all.length !== 824) return json({ error: 'Invalid continuation handoff' }, 400);
    try {
      const marker = 'AI fallback handoff started';
      if (await lastError(base, service, body.job_id) === marker) return json({ ok: true, delegated: true, duplicate: true }, 202);
      await patchJob(base, service, body.job_id, { completed: 0, failed: 0, status: 'running', last_error: marker });
      const all = body.all;
      const result = await delegate(base, service, { job_id: body.job_id, items: all.slice(0, BATCH), remaining: all.slice(BATCH) },
        { 'x-orbit-worker-key': service });
      if (!result.ok) await patchJob(base, service, body.job_id, { status: 'partial', last_error: 'AI fallback handoff failed: HTTP ' + result.status });
      return result;
    } catch { return json({ error: 'Could not hand off the pinned image job' }, 503); }
  }
  const token = req.headers.get('x-orbit-site-publisher-token') || '';
  const verify = await fetch(base + '/rest/v1/rpc/orbit_verify_site_publisher', {
    method: 'POST', headers: { Authorization: 'Bearer ' + service, apikey: service, 'Content-Type': 'application/json' },
    body: JSON.stringify({ p_token: token }), signal: AbortSignal.timeout(10_000)
  });
  if (!verify.ok || await verify.json() !== true) return json({ error: 'Unauthorized' }, 401);
  return await delegate(base, service, body, { 'x-orbit-site-publisher-token': token });
});

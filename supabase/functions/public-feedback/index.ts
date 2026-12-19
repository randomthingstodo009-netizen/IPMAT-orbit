const cors = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
  'Access-Control-Max-Age': '86400',
};
const json = (data: unknown, status = 200) => new Response(JSON.stringify(data), {
  status,
  headers: { ...cors, 'Content-Type': 'application/json', 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' },
});
const env = (name: string) => Deno.env.get(name) || '';

async function readLimited(req: Request, max = 4096): Promise<unknown> {
  const length = Number(req.headers.get('content-length') || 0);
  if (length > max || !req.body) throw new Error('body');
  const reader = req.body.getReader();
  const chunks: Uint8Array[] = [];
  let size = 0;
  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    size += value.length;
    if (size > max) { await reader.cancel(); throw new Error('body'); }
    chunks.push(value);
  }
  const bytes = new Uint8Array(size);
  let offset = 0;
  for (const chunk of chunks) { bytes.set(chunk, offset); offset += chunk.length; }
  return JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(bytes));
}

async function handle(req: Request): Promise<Response> {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (req.method !== 'GET' && req.method !== 'POST') return json({ error: 'Method not allowed' }, 405);

  const base = env('SUPABASE_URL').replace(/\/$/, '');
  const service = env('SUPABASE_SERVICE_ROLE_KEY');
  if (!base || !service) return json({ error: 'Feedback is not configured yet.' }, 503);
  const headers = { Authorization: `Bearer ${service}`, apikey: service, 'Content-Type': 'application/json' };

  if (req.method === 'GET') {
    const result = await fetch(`${base}/rest/v1/orbit_public_feedback?select=id,display_name,message,created_at&order=created_at.desc&limit=50`, { headers });
    if (!result.ok) return json({ error: 'Feedback could not be loaded.' }, 502);
    return json({ items: await result.json() });
  }

  if (!req.headers.get('content-type')?.toLowerCase().includes('application/json')) return json({ error: 'Invalid request.' }, 415);
  let input: any;
  try { input = await readLimited(req); } catch { return json({ error: 'Please check the feedback and try again.' }, 400); }
  if (!input || typeof input !== 'object' || Array.isArray(input)) return json({ error: 'Please check the feedback and try again.' }, 400);
  if (typeof input.website === 'string' && input.website.trim()) return json({ ok: true }); // honeypot
  if (input.consent !== true) return json({ error: 'Please confirm that your feedback may be shown publicly.' }, 400);

  const normalize = (s: unknown, max: number) => typeof s === 'string'
    ? s.normalize('NFKC').replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, '').trim().slice(0, max)
    : '';
  const displayName = normalize(input.display_name, 50) || 'Anonymous';
  const message = normalize(input.message, 600);
  if (displayName.length < 1 || message.length < 8) return json({ error: 'Add a name (or leave it blank) and a little more detail.' }, 400);

  // Keep only a salted digest for rate limiting; raw IPs are never persisted.
  const forwarded = req.headers.get('cf-connecting-ip') || req.headers.get('x-forwarded-for') || '';
  const ip = forwarded.split(',').map(x => x.trim()).filter(Boolean).at(-1) || 'unknown';
  const digest = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(`${service}:${ip}`)));
  const fingerprint = Array.from(digest, x => x.toString(16).padStart(2, '0')).join('');
  const permit = await fetch(`${base}/rest/v1/rpc/orbit_feedback_claim_rate_limit`, {
    method: 'POST', headers, body: JSON.stringify({ p_fingerprint: fingerprint }),
  });
  if (!permit.ok) return json({ error: 'Feedback is temporarily unavailable.' }, 503);
  if (await permit.json() !== true) return json({ error: 'Please wait a little before sending another note.' }, 429);

  const result = await fetch(`${base}/rest/v1/orbit_public_feedback`, {
    method: 'POST',
    headers: { ...headers, Prefer: 'return=representation' },
    body: JSON.stringify({ display_name: displayName, message }),
  });
  if (!result.ok) return json({ error: 'Your feedback could not be saved right now.' }, 502);
  const rows = await result.json();
  return json({ ok: true, item: rows[0] }, 201);
}

Deno.serve(async req => {
  try { return await handle(req); }
  catch { return json({ error: 'Feedback is temporarily unavailable.' }, 502); }
});

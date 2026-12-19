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
const escapeHtml = (value: unknown) => String(value ?? '').replace(/[&<>"']/g, ch => ({
  '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
}[ch]!));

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

async function verifiedUserId(base: string, service: string, req: Request): Promise<string | null> {
  const authorization = req.headers.get('authorization') || '';
  const token = authorization.toLowerCase().startsWith('bearer ')
    ? authorization.slice(7).trim()
    : '';
  if (!token) return null;
  const result = await fetch(`${base}/auth/v1/user`, {
    headers: { Authorization: `Bearer ${token}`, apikey: service },
  });
  if (!result.ok) return null;
  const user = await result.json();
  const id = typeof user?.id === 'string' ? user.id : '';
  return id.length === 36 && id.split('-').length === 5 && /^[0-9a-f-]+$/i.test(id) ? id : null;
}

function feedbackHtml(items: Array<{ display_name?: string; message?: string; created_at?: string }>) {
  const cards = items.length ? items.map(item => {
    const date = new Date(item.created_at || '');
    const iso = Number.isNaN(date.getTime()) ? '' : date.toISOString();
    const shownDate = iso ? new Intl.DateTimeFormat('en', { dateStyle: 'medium', timeZone: 'UTC' }).format(date) : '';
    return `<article class="note"><p>${escapeHtml(item.message)}</p><footer><strong>${escapeHtml(item.display_name || 'Anonymous')}</strong>${shownDate ? ` · <time datetime="${iso}">${escapeHtml(shownDate)}</time>` : ''}</footer></article>`;
  }).join('') : '<p>No public feedback yet.</p>';
  return `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Orbit community feedback | IPMAT Orbit</title>
<meta name="description" content="Public feedback notes shared by the IPMAT Orbit community.">
<link rel="canonical" href="https://ipmatorbit1.vercel.app/feedback">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<style>body{margin:0;background:#f5f6f0;color:#1d2a24;font:16px/1.65 system-ui,sans-serif}.wrap{max-width:760px;margin:auto;padding:24px 20px}a{color:#306450}h1{line-height:1.2}.note{padding:18px;margin:14px 0;background:#fff;border:1px solid #dfe3d8;border-radius:14px}.note p{white-space:pre-wrap;margin:0 0 12px}.note footer{color:#5c6b62;font-size:14px}.quiet{color:#5c6b62}</style></head>
<body><main class="wrap"><p><a href="https://ipmatorbit1.vercel.app/">IPMAT Orbit</a></p><h1>Orbit community feedback</h1>
<p class="quiet">Notes below were shared publicly by Orbit account holders. Names and messages appear as submitted (or as Anonymous).</p>
<section aria-label="Public feedback">${cards}</section>
<p class="quiet">Feedback is shared publicly with the submitter’s consent. <a href="https://ipmatorbit1.vercel.app/#feedback">Visit Orbit</a>.</p>
</main></body></html>`;
}

async function handle(req: Request): Promise<Response> {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (req.method !== 'GET' && req.method !== 'POST') return json({ error: 'Method not allowed' }, 405);

  const base = env('SUPABASE_URL').replace(/\/$/, '');
  const service = env('SUPABASE_SERVICE_ROLE_KEY');
  if (!base || !service) return json({ error: 'Feedback is not configured yet.' }, 503);
  const headers = { Authorization: `Bearer ${service}`, apikey: service, 'Content-Type': 'application/json' };

  if (req.method === 'GET') {
    const result = await fetch(`${base}/rest/v1/orbit_public_feedback?select=id,display_name,message,created_at&order=created_at.desc&limit=100`, { headers });
    if (!result.ok) return json({ error: 'Feedback could not be loaded.' }, 502);
    const items = await result.json();
    if (new URL(req.url).searchParams.get('format') === 'html') {
      return new Response(feedbackHtml(items), {
        headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'public, max-age=300, s-maxage=300', 'X-Content-Type-Options': 'nosniff' },
      });
    }
    const userId = await verifiedUserId(base, service, req);
    let remaining: number | null = null;
    if (userId) {
      const countResult = await fetch(`${base}/rest/v1/orbit_public_feedback?select=id&user_id=eq.${encodeURIComponent(userId)}`, { headers: { ...headers, Prefer: 'count=exact', Range: '0-0' } });
      if (countResult.ok) {
        const contentRange = countResult.headers.get('content-range') || '';
        const count = Number(contentRange.split('/').at(-1));
        if (Number.isFinite(count)) remaining = Math.max(0, 2 - count);
      }
    }
    return json({ items, remaining });
  }

  if (!req.headers.get('content-type')?.toLowerCase().includes('application/json')) return json({ error: 'Invalid request.' }, 415);
  let input: any;
  try { input = await readLimited(req); } catch { return json({ error: 'Please check the feedback and try again.' }, 400); }
  if (!input || typeof input !== 'object' || Array.isArray(input)) return json({ error: 'Please check the feedback and try again.' }, 400);
  if (typeof input.website === 'string' && input.website.trim()) return json({ ok: true }); // honeypot
  if (input.consent !== true) return json({ error: 'Please confirm that your feedback may be shown publicly.' }, 400);

  const userId = await verifiedUserId(base, service, req);
  if (!userId) return json({ error: 'Sign in to your Orbit account to post feedback.', code: 'sign_in_required' }, 401);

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
  const result = await fetch(`${base}/rest/v1/rpc/orbit_submit_public_feedback`, {
    method: 'POST', headers,
    body: JSON.stringify({
      p_user_id: userId,
      p_display_name: displayName,
      p_message: message,
      p_fingerprint: fingerprint,
    }),
  });
  if (!result.ok) return json({ error: 'Your feedback could not be saved right now.' }, 502);
  const data = await result.json();
  if (data.error === 'limit_reached') return json({ error: 'Your Orbit account has already posted two feedback notes.', code: 'limit_reached', remaining: 0 }, 409);
  if (data.error === 'rate_limited') return json({ error: 'Please wait a little before sending another note.' }, 429);
  if (data.error === 'invalid_feedback') return json({ error: 'Please check the feedback and try again.' }, 400);
  if (!data.ok || !data.item) return json({ error: 'Your feedback could not be saved right now.' }, 502);
  return json(data, 201);
}

Deno.serve(async req => {
  try { return await handle(req); }
  catch { return json({ error: 'Feedback is temporarily unavailable.' }, 502); }
});

// Privacy-conscious account summaries and coarse section-open tracking.
// All cross-account reads are gated by the server-only admin allowlist.
const CORS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
  'Access-Control-Allow-Headers': 'authorization, apikey, content-type',
  'Content-Type': 'application/json; charset=utf-8',
  'Cache-Control': 'no-store',
  'X-Content-Type-Options': 'nosniff',
};
const env = (key: string) => (Deno.env.get(key) || '').trim();
const json = (value: unknown, status = 200) => new Response(JSON.stringify(value), { status, headers: CORS });
const SECTIONS = new Set([
  'home', 'planner', 'study_paths', 'learn', 'practice', 'mock',
  'leaderboard', 'daily_practice', 'tutor', 'resources', 'feedback',
]);
function adminEmails() {
  return (env('ORBIT_ADMIN_EMAILS') || env('ONEDRIVE_ADMIN_EMAILS'))
    .split(',').map(value => value.trim().toLowerCase()).filter(Boolean);
}
async function authenticate(req: Request) {
  const authorization = req.headers.get('Authorization') || '';
  if (!/^Bearer\s+\S+$/i.test(authorization) || !env('SUPABASE_URL') || !env('SUPABASE_ANON_KEY')) return null;
  const response = await fetch(env('SUPABASE_URL').replace(/\/$/, '') + '/auth/v1/user', {
    headers: { apikey: env('SUPABASE_ANON_KEY'), Authorization: authorization },
  });
  if (!response.ok) return null;
  const user = await response.json();
  if (!user?.id || !user?.email || user.email_confirmed_at == null) return null;
  return { id: String(user.id), email: String(user.email).trim().toLowerCase() };
}
function serviceHeaders(extra: Record<string, string> = {}) {
  const key = env('SUPABASE_SERVICE_ROLE_KEY');
  return { apikey: key, Authorization: 'Bearer ' + key, ...extra };
}
async function rest(path: string, init: RequestInit = {}) {
  const response = await fetch(env('SUPABASE_URL').replace(/\/$/, '') + '/rest/v1/' + path, {
    ...init, headers: { ...serviceHeaders(), ...(init.headers as Record<string, string> || {}) },
  });
  if (!response.ok) throw Error('database unavailable');
  return response;
}
async function recordSection(req: Request, user: { id: string }) {
  const raw = await req.text();
  if (raw.length > 1024) return json({ error: 'Invalid event.' }, 400);
  let body: any;
  try { body = JSON.parse(raw); } catch { return json({ error: 'Invalid event.' }, 400); }
  const section = String(body?.section || '');
  if (!body || typeof body !== 'object' || Array.isArray(body) || !SECTIONS.has(section) || Object.keys(body).length !== 1) {
    return json({ error: 'Invalid event.' }, 400);
  }
  // Database transaction lock makes the 10-minute debounce race-safe even if
  // multiple tabs report the same section at once.
  const result = await rest('rpc/orbit_record_section_open', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ p_user_id: user.id, p_section: section }),
  });
  return json({ accepted: true, recorded: await result.json() === true }, 202);
}
async function summary() {
  const response = await rest('rpc/orbit_admin_usage_summary', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ p_since: new Date(Date.now() - 30 * 86400_000).toISOString() }),
  });
  return await response.json();
}
Deno.serve(async req => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
  if (!['GET', 'POST'].includes(req.method)) return json({ error: 'Not found.' }, 404);
  try {
    const user = await authenticate(req);
    if (!user) return json({ error: 'Sign in with a confirmed Orbit account.' }, 401);
    const mode = new URL(req.url).searchParams.get('mode') || '';
    if (req.method === 'POST' && mode === 'event') return await recordSection(req, user);
    if (req.method === 'GET' && mode === 'summary') {
      if (!adminEmails().includes(user.email)) return json({ error: 'Forbidden.' }, 403);
      return json(await summary());
    }
    if (req.method === 'GET' && mode === 'admin-status') {
      return json({ isAdmin: adminEmails().includes(user.email) });
    }
    return json({ error: 'Not found.' }, 404);
  } catch {
    return json({ error: 'Usage summary is temporarily unavailable.' }, 503);
  }
});

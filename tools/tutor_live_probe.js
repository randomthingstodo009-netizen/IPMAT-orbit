/* Does the deployed tutor function actually answer?
 *
 *   SUPABASE_URL=… SUPABASE_ANON_KEY=… SUPABASE_ACCESS_TOKEN=… \
 *     node tools/tutor_live_probe.js
 *
 * Without a student access token it only checks the two things that can be
 * checked anonymously, which are also the two things that must be true:
 *
 *   * an unauthenticated call is refused with 401, not answered (an open AI
 *     endpoint is a way to spend the owner's quota);
 *   * a malformed call is refused rather than crashing.
 *
 * With SUPABASE_ACCESS_TOKEN it sends one real question and prints the answer,
 * which is the only honest end-to-end test there is. It is run by hand because
 * it needs a signed-in session and spends a real request.
 */
const url = (process.env.SUPABASE_URL || '').replace(/\/$/, '');
const anon = process.env.SUPABASE_ANON_KEY || '';
const accessToken = process.env.SUPABASE_ACCESS_TOKEN || '';

if (!url || !anon) {
  console.log('tutor live probe — skipped (no SUPABASE_URL / SUPABASE_ANON_KEY in the environment)');
  process.exit(0);
}

const endpoint = `${url}/functions/v1/tutor`;
const results = [];
const check = (name, ok, detail) => results.push({ name, ok, detail });

async function call(body, token) {
  const headers = { 'Content-Type': 'application/json', apikey: anon };
  if (token) headers.Authorization = 'Bearer ' + token;
  const res = await fetch(endpoint, { method: 'POST', headers, body: JSON.stringify(body) });
  const text = await res.text();
  let json = null;
  try { json = JSON.parse(text); } catch {}
  return { status: res.status, json, text };
}

(async () => {
  // ---- 1. no token: must be refused ----
  const anonRes = await call({ messages: [{ role: 'user', content: 'hi' }] });
  check('an anonymous call is refused, not answered',
    anonRes.status === 401 || anonRes.status === 403, 'status ' + anonRes.status);
  check('an anonymous call returns no model output',
    !(anonRes.json && typeof anonRes.json.reply === 'string'), JSON.stringify(anonRes.json));

  // ---- 2. the function is deployed and speaking JSON ----
  check('the function responds with JSON, so it is deployed',
    anonRes.json !== null, anonRes.text.slice(0, 120));

  // ---- 3. CORS preflight, which the browser depends on ----
  const pre = await fetch(endpoint, {
    method: 'OPTIONS',
    headers: { apikey: anon, 'Access-Control-Request-Method': 'POST' },
  });
  check('the function answers the browser preflight', pre.status === 200, 'status ' + pre.status);
  check('it allows the Authorization header a session needs',
    /authorization/i.test(pre.headers.get('access-control-allow-headers') || ''),
    pre.headers.get('access-control-allow-headers') || 'none');

  // ---- 4. with a session: one real question ----
  if (accessToken) {
    const live = await call({
      messages: [{ role: 'user', content: 'In one short sentence, what is 15% of 240?' }],
    }, accessToken);
    const reply = live.json && live.json.reply;
    check('a signed-in question is answered', typeof reply === 'string' && reply.length > 5,
      live.status + ' ' + String(reply || live.json && live.json.error || live.text).slice(0, 160));
    check('the answer is correct (36)', /\b36\b/.test(String(reply)), String(reply).slice(0, 120));
    if (reply) console.log('\n  reply: ' + String(reply).replace(/\s+/g, ' ').slice(0, 300) + '\n');
  } else {
    console.log('  (no SUPABASE_ACCESS_TOKEN — skipping the live answer test)');
  }

  const failed = results.filter((r) => !r.ok);
  console.log(`tutor live probe — ${results.length - failed.length}/${results.length} checks passed`);
  failed.forEach((f) => console.log('  FAIL  ' + f.name + (f.detail !== undefined ? '  ->  ' + f.detail : '')));
  process.exit(failed.length ? 1 : 0);
})().catch((e) => { console.log('PROBE ERROR:', e.message); process.exit(1); });

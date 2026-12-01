/* Ask the deployed tutor a real question and print exactly what comes back.
 *
 *   URL=… ANON=… TOKEN=… node tools/tutor_smoke.js
 *
 * Written to be run where the internet is reachable (a GitHub runner, or the
 * user's machine). It checks the four layers in order, so the first failure
 * names the layer instead of leaving one vague "could not be reached":
 *
 *   1. DNS / TLS          can the host be reached at all
 *   2. deployment         is the function there, and does it speak JSON
 *   3. refusal path       does an anonymous call get a clean 401, not a crash
 *   4. the real question  does a signed-in call get an answer
 *
 * Nothing here prints a token or a key.
 */
const URL_BASE = (process.env.URL || process.env.TUTOR_SMOKE_URL || '').replace(/\/$/, '');
const ANON = process.env.ANON || process.env.TUTOR_SMOKE_ANON || '';
const TOKEN = process.env.TOKEN || process.env.TUTOR_SMOKE_TOKEN || '';

if (!URL_BASE || !ANON) {
  console.log('tutor smoke — skipped (need URL and ANON)');
  process.exit(0);
}

const endpoint = `${URL_BASE}/functions/v1/tutor`;
const results = [];
const check = (name, ok, detail) => {
  results.push({ name, ok, detail });
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail !== undefined ? '  ->  ' + detail : ''}`);
};

async function call(body, { token, label } = {}) {
  const headers = { apikey: ANON };
  if (token) headers.Authorization = 'Bearer ' + token;
  // No Content-Type: the gateway's allow-list has no content-type, and the
  // browser build omits it for exactly that reason.
  const started = Date.now();
  try {
    const res = await fetch(endpoint, { method: 'POST', headers, body: JSON.stringify(body) });
    const text = await res.text();
    let json = null;
    try { json = JSON.parse(text); } catch {}
    return { ok: true, status: res.status, text, json, ms: Date.now() - started, label };
  } catch (err) {
    // This is what the browser has been reporting: no status, just a dead fetch.
    return { ok: false, error: err.message, ms: Date.now() - started, label };
  }
}

(async () => {
  console.log('endpoint: ' + endpoint + '\n');

  // ---- 1. host reachable? -------------------------------------------------
  try {
    const res = await fetch(`${URL_BASE}/auth/v1/health`, { headers: { apikey: ANON } });
    check('the Supabase host answers (DNS + TLS)', res.status < 500, 'status ' + res.status);
  } catch (err) {
    check('the Supabase host answers (DNS + TLS)', false, err.message);
  }

  // ---- 2. is the function deployed? --------------------------------------
  const anon = await call({ messages: [{ role: 'user', content: 'hi' }] });
  if (!anon.ok) {
    check('the function responds at all', false,
      anon.error + ' — a dead fetch here means the function is not deployed, or the path is wrong');
    console.log('\nStopping: nothing further can be learned until that resolves.');
    process.exit(1);
  }
  check('the function responds at all', true, anon.status + ' in ' + anon.ms + 'ms');
  check('it speaks JSON, so the function is running', anon.json !== null,
    anon.text.slice(0, 140));

  // ---- 3. the refusal path ------------------------------------------------
  check('an anonymous call is refused cleanly, not crashing',
    anon.status === 401 || anon.status === 403, 'status ' + anon.status);
  check('the refusal is a JSON body, not an HTML error page',
    anon.json !== null && (anon.json.error || anon.json.code || anon.json.message),
    anon.text.slice(0, 140));

  // ---- 4. the real question ----------------------------------------------
  if (!TOKEN) {
    console.log('\nNo TOKEN supplied — stopping before the signed-in call.');
    console.log('The refusal path is healthy, so a failure in the app is either the');
    console.log('session token or the call itself. Add TUTOR_SMOKE_TOKEN to test the rest.');
  } else {
    const live = await call({
      messages: [{ role: 'user', content: 'What is 15% of 240? Answer with the number only.' }],
    }, { token: TOKEN });

    if (!live.ok) {
      check('a signed-in call completes', false,
        live.error + ' — the fetch itself died, which is a network/CORS wall, not the function');
    } else {
      check('a signed-in call completes', true, live.status + ' in ' + live.ms + 'ms');
      const reply = live.json && live.json.reply;
      check('it answers with text', typeof reply === 'string' && reply.length > 0,
        JSON.stringify(live.json && live.json.error || live.text.slice(0, 200)));
      if (reply) {
        console.log('\n  model: ' + (live.json.model || 'unknown'));
        console.log('  reply: ' + String(reply).replace(/\s+/g, ' ').slice(0, 400));
        check('the answer is right (36)', /\b36\b/.test(reply), String(reply).slice(0, 80));
      }
    }
  }

  const failed = results.filter((r) => !r.ok);
  console.log(`\ntutor smoke — ${results.length - failed.length}/${results.length} checks passed`);
  process.exit(failed.length ? 1 : 0);
})().catch((e) => { console.log('SMOKE ERROR: ' + e.message); process.exit(1); });

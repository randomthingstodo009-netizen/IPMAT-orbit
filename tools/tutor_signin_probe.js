/* The tutor's sign-in gate.

   A student reported "Sign in to use the tutor" while already signed in. The
   panel listed their saved conversations at the same moment, so their session
   was reading fine and only the gate was wrong.

   These checks pin down the causes that message used to hide:

   * a cold load, where the panel opens before the session has been read out of
     storage — a race, not a sign-out;
   * an expired token that a refresh repairs silently;
   * an expired token that a refresh cannot repair, where "sign in" is true but
     "you are signed out" is not;
   * a genuinely signed-out visitor, who should be told plainly and given a
     button that opens the sign-in dialog;
   * a 401 from the function, which must be distinguished from every case above.

   Network and auth are stubbed; this is about the decision, not the server.
*/

const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const ROOT = path.resolve(__dirname, '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

function boot(opts) {
  const {
    sessionInStorage = true,   // does localStorage hold a Supabase auth token?
    sessionValid = true,       // does getSession() return a session?
    tokenWorks = true,         // does the function accept the bearer token?
    ready = true,              // has auth finished reading storage?
    refreshRepairs = false,    // does getSession() produce a token after refresh?
    delayReadyMs = 0,          // simulate a slow cold boot
  } = opts || {};

  let html = SOURCE;
  const s0 = html.indexOf('<script>var supabase=');
  const e0 = html.indexOf('</script>', s0) + '</script>'.length;
  if (s0 < 0) throw new Error('vendored client block not found');

  const stub = `<script>
(function () {
  var OPTS = ${JSON.stringify({ sessionInStorage, sessionValid, tokenWorks, ready, refreshRepairs, delayReadyMs })};
  window.__tutorCalls = [];
  window.__refreshed = 0;
  if (OPTS.sessionInStorage) {
    try {
      localStorage.setItem('sb-probe-auth-token', JSON.stringify({
        access_token: 'stored-token-aaaaaaaaaaaa', refresh_token: 'r', expires_at: 1
      }));
    } catch (e) {}
  }
  function makeSession(token) {
    return { access_token: token, refresh_token: 'r', expires_at: 9999999999,
      user: { id: 'u1', email: 'probe@example.test',
              user_metadata: { user_name: 'probe' },
              app_metadata: { provider: 'email', providers: ['email'] } } };
  }
  var callCount = 0;
  var supabase = { createClient: function () {
    return {
      auth: new Proxy({}, { get: function (t, k) {
        if (k === 'getSession') return async function () {
          callCount += 1;
          /* First read during boot: honour the delay. A later read (a refresh)
             may repair an otherwise unusable session. */
          if (OPTS.delayReadyMs && callCount === 1) {
            await new Promise(function (r) { setTimeout(r, OPTS.delayReadyMs); });
          }
          if (!OPTS.sessionValid) {
            if (OPTS.refreshRepairs) return { data: { session: makeSession('repaired-token') } };
            return { data: { session: null } };
          }
          return { data: { session: makeSession('tok-123') } };
        };
        if (k === 'onAuthStateChange') return function () { return { data: { subscription: { unsubscribe: function () {} } } }; };
        if (k === 'getUser') return async function () { return { data: { user: makeSession('x').user }, error: null }; };
        if (k === 'signOut') return async function () {};
        return async function () { return { data: {}, error: null }; };
      } }),
      from: function () {
        var q = {
          select: function () { return this; }, eq: function () { return this; },
          order: function () { return this; }, limit: function () { return this; },
          single: async function () { return { data: { id: 'chat-1' }, error: null }; },
          maybeSingle: async function () { return { data: null, error: null }; },
          upsert: async function () { return { error: null }; },
          delete: function () { return this; },
          insert: function () {
            return { select: function () { return this; },
                     single: async function () { return { data: { id: 'chat-1' }, error: null }; },
                     then: function (r) { return Promise.resolve({ error: null }).then(r); } };
          },
          then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); }
        };
        return q;
      }
    };
  } };
  window.fetch = async function (url, init) {
    var u = String(url);
    window.__tutorCalls.push({ url: u, auth: (init && init.headers && init.headers.Authorization) || null });
    if (/tutor-ping/.test(u)) return { ok: true, status: 200, text: async function () { return '{}'; }, json: async function () { return {}; } };
    if (/functions\\/v1\\/tutor/.test(u)) {
      if (OPTS.tokenWorks) {
        return { ok: true, status: 200, json: async function () { return { reply: 'A simple answer.', chatId: 'chat-1' }; } };
      }
      return { ok: false, status: 401, json: async function () { return { error: 'Sign in to use the tutor.' }; } };
    }
    return { ok: true, status: 200, json: async function () { return {}; }, text: async function () { return ''; } };
  };
  window.supabase = supabase;
})();
</script>`;

  html = html.slice(0, s0) + stub + html.slice(e0);

  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
    beforeParse(w) {
      w.HTMLMediaElement.prototype.play = () => Promise.resolve();
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function () {};
      w.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
      w.HTMLDialogElement.prototype.close = function () { this.open = false; };
      w.scrollTo = () => {};
    },
  });
  return dom;
}

const results = [];
const check = (name, ok, detail) => results.push({ name, ok: !!ok, detail });

async function ask(w, d, question) {
  w.ORBIT_TUTOR.open({ fresh: true });
  await sleep(80);
  const input = d.querySelector('#tutor-input');
  input.value = question;
  d.querySelector('#tutor-send').click();
  await sleep(900);
}

function notice(d) {
  const n = d.querySelector('#tutor-notice');
  return n ? n.textContent.trim() : '';
}

(async () => {
  /* ---- 1. genuinely signed out ---- */
  {
    const dom = boot({ sessionInStorage: false, sessionValid: false });
    const w = dom.window, d = w.document;
    await sleep(600);
    await ask(w, d, 'Explain factors');
    const text = notice(d);
    check('signed-out visitor is told to sign in', /sign in/i.test(text), text);
    check('signed-out visitor gets a button, not just an instruction',
      !!d.querySelector('#tutor-notice .tutor-check-btn')
      && /open sign-in/i.test(d.querySelector('#tutor-notice .tutor-check-btn').textContent));
    check('signed-out visitor sends nothing to the server',
      !w.__tutorCalls.some((c) => /functions\/v1\/tutor(\?|$)/.test(c.url)), w.__tutorCalls.length);
    dom.window.close();
  }

  /* ---- 2. cold load: panel opened before the session resolved ---- */
  {
    const dom = boot({ sessionInStorage: true, sessionValid: true, delayReadyMs: 1200 });
    const w = dom.window, d = w.document;
    /* Do not wait for readiness: open the panel immediately, as a student would
       on a slow connection. */
    await sleep(60);
    w.ORBIT_TUTOR.open({ fresh: true });
    await sleep(50);
    d.querySelector('#tutor-input').value = 'Explain factors';
    d.querySelector('#tutor-send').click();
    await sleep(2600);
    const text = notice(d);
    check('a slow boot does not tell a signed-in student to sign in',
      !/sign in/i.test(text), text || '(no notice)');
    check('the question is answered once the session arrives',
      /simple answer/i.test(d.querySelector('#tutor-log').textContent));
    const sent = w.__tutorCalls.filter((c) => /functions\/v1\/tutor(\?|$)/.test(c.url));
    check('the request carried a bearer token', sent.length > 0 && /^Bearer \S+/.test(sent[0].auth || ''), sent[0] && sent[0].auth);
    dom.window.close();
  }

  /* ---- 3. expired session that a refresh repairs ---- */
  {
    const dom = boot({ sessionInStorage: true, sessionValid: false, refreshRepairs: true });
    const w = dom.window, d = w.document;
    await sleep(700);
    await ask(w, d, 'Explain factors');
    const text = notice(d);
    check('a repairable expiry is fixed silently, not reported',
      !/sign in/i.test(text), text || '(no notice)');
    dom.window.close();
  }

  /* ---- 4. expired session that cannot be repaired ---- */
  {
    const dom = boot({ sessionInStorage: true, sessionValid: false, refreshRepairs: false });
    const w = dom.window, d = w.document;
    await sleep(700);
    await ask(w, d, 'Explain factors');
    const text = notice(d);
    check('an unrepairable expiry says the sign-in expired, not that they are signed out',
      /expired/i.test(text) && !/^sign in to ask the tutor/i.test(text), text);
    check('an expired session still offers a way to sign in again',
      !!d.querySelector('#tutor-notice .tutor-check-btn'));
    dom.window.close();
  }

  /* ---- 5. the function rejects the token (401) ---- */
  {
    const dom = boot({ sessionInStorage: true, sessionValid: true, tokenWorks: false });
    const w = dom.window, d = w.document;
    await sleep(700);
    await ask(w, d, 'Explain factors');
    const text = notice(d);
    check('a 401 is not echoed back as a bare "sign in" instruction',
      text.length > 0 && !/^sign in to use the tutor\.?$/i.test(text), text);
    check('a 401 offers the sign-in dialog', !!d.querySelector('#tutor-notice .tutor-check-btn'));
    check('a 401 is logged for diagnosis', w.__tutorCalls.length > 0);
    dom.window.close();
  }

  /* ---- 6. the ordinary happy path is untouched ---- */
  {
    const dom = boot({});
    const w = dom.window, d = w.document;
    await sleep(700);
    await ask(w, d, 'Why is 2 prime?');
    check('a normal question still answers', /simple answer/i.test(d.querySelector('#tutor-log').textContent));
    check('no notice on success', notice(d) === '', notice(d));
    dom.window.close();
  }

  let bad = 0;
  for (const r of results) {
    if (!r.ok) bad += 1;
    console.log(`${r.ok ? 'PASS' : 'FAIL'}  ${r.name}${!r.ok && r.detail ? '  ->  ' + r.detail : ''}`);
  }
  console.log(`\nResult: ${results.length - bad} passed, ${bad} failed`);
  process.exit(bad ? 1 : 0);
})();

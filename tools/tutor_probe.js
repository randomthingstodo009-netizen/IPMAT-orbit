/* The AI tutor panel.

   The network is stubbed here: this probe is about the panel, not about Google.
   What it asserts is the behaviour a student depends on —

   * it opens from the header and from a question they got wrong, without
     leaving the screen they were on;
   * a reply is rendered as text, never as HTML, so a model that echoes
     <script> cannot run it;
   * a failure keeps the question on screen instead of eating it;
   * a signed-out visitor is told to sign in rather than being given a broken
     button.

   tools/tutor_live_probe.js is the one that talks to the real function, and is
   run by hand because it needs a key.
*/

const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const ROOT = path.resolve(__dirname, '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

function boot({ signedIn = true, reply = 'A simple answer.', ok = true, status = 200 } = {}) {
  let html = SOURCE;
  const s0 = html.indexOf('<script>var supabase=');
  const e0 = html.indexOf('</script>', s0) + '</script>'.length;
  if (s0 < 0) throw new Error('vendored client block not found');
  html = html.slice(0, s0) + `<script>
var supabase = { createClient: function () {
  var s = { access_token: 'tok-123', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'probe' },
            app_metadata: { provider: 'email', providers: ['email'] } } };
  window.__inserts = [];
  return { auth: new Proxy({}, { get: function (t, k) {
      if (k === 'getSession') return async () => ({ data: { session: ${signedIn ? 's' : 'null'} } });
      if (k === 'onAuthStateChange') return () => ({ data: { subscription: { unsubscribe: function () {} } } });
      if (k === 'getUser') return async () => ({ data: { user: s.user }, error: null });
      return async () => ({ data: {}, error: null });
    } }),
    from: function (table) {
      var q = { select: function () { return this; }, eq: function () { return this; },
        order: function () { return this; }, limit: function () { return this; },
        single: async () => ({ data: { id: 'chat-1' }, error: null }),
        maybeSingle: async () => ({ data: null, error: null }),
        upsert: async () => ({ error: null }),
        insert: (rows) => {
          window.__inserts.push({ table: table, rows: rows });
          return { select: function () { return this; },
                   single: async () => ({ data: { id: 'chat-1' }, error: null }),
                   then: function (r) { return Promise.resolve({ error: null }).then(r); } };
        },
        delete: function () { return this; },
        then: function (r) { return Promise.resolve({ data: table === 'tutor_messages' ? [] : [], error: null }).then(r); } };
      return q;
    } };
} };
</script>` + html.slice(e0);

  const calls = [];
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
    beforeParse(w) {
      w.HTMLMediaElement.prototype.play = () => Promise.resolve();
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function () {};
      w.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
      w.HTMLDialogElement.prototype.close = function () { this.open = false; };
      w.scrollTo = () => {};
      w.fetch = async (url, init) => {
        calls.push({ url: String(url), init });
        if (/functions\/v1\/tutor-ping/.test(String(url))) {
          return { ok: true, status: 200, text: async () => JSON.stringify({ ok: true }) };
        }
        if (/functions\/v1\/tutor/.test(String(url))) {
          return {
            ok, status,
            json: async () => (ok
              ? { reply, chatId: 'chat-1', remaining: 79 }
              : { error: 'The tutor has used up its free allowance for now.' }),
          };
        }
        return { ok: true, status: 200, json: async () => ({}), text: async () => '' };
      };
    },
  });
  return { dom, calls };
}

const results = [];
const check = (name, ok, detail) => results.push({ name, ok, detail });
const ready = async (w) => {
  for (let i = 0; i < 80 && !(w.ORBIT_AUTH && w.ORBIT_AUTH.snapshot().ready); i += 1) await sleep(25);
};

(async () => {
  /* ---------------- 1. opening from the header ---------------- */
  {
    const { dom } = boot();
    const w = dom.window, d = w.document;
    await ready(w);
    await sleep(150);

    const panel = d.querySelector('#tutor-panel');
    check('the panel starts hidden', panel.hidden === true);
    check('the header has a way in', !!d.querySelector('#tutor-open-header'));

    d.querySelector('#tutor-open-header').click();
    await sleep(120);
    check('clicking Ask Doubt opens the panel', panel.hidden === false);
    check('it invites a question when empty', /ask anything/i.test(panel.textContent));
    check('it offers starter questions', d.querySelectorAll('.tutor-idea').length >= 3);

    d.querySelector('#tutor-close').click();
    await sleep(60);
    check('it closes again', panel.hidden === true);
    dom.window.close();
  }

  /* ---------------- 2. a real exchange ---------------- */
  {
    const { dom, calls } = boot({ reply: 'Because **2 is prime**.\nStep 1: check `2`.' });
    const w = dom.window, d = w.document;
    await ready(w);
    await sleep(150);
    w.ORBIT_TUTOR.open({ fresh: true });
    await sleep(80);

    const input = d.querySelector('#tutor-input');
    input.value = 'Why is 2 a prime number?';
    d.querySelector('#tutor-send').click();
    await sleep(250);

    const bubbles = d.querySelectorAll('.tutor-msg');
    check('the question appears in the log', bubbles.length >= 1 &&
      /prime number/.test(d.querySelector('.tutor-msg.is-user').textContent));
    check('the answer appears in the log',
      /2 is prime/.test(d.querySelector('#tutor-log').textContent));
    check('the waiting state is gone once the answer arrives',
      !d.querySelector('.tutor-elapsed'), 'a stale "Thinking…" label would look stuck');
    check('bold from the reply is rendered as a <strong>, not shown raw',
      !!d.querySelector('#tutor-log strong') && !/\*\*/.test(d.querySelector('#tutor-log').textContent));
    check('inline code is rendered as <code>', !!d.querySelector('#tutor-log code'));

    const post = calls.find((c) => /functions\/v1\/tutor/.test(c.url));
    check('the request went to the Supabase function, not to a provider',
      !!post, post ? post.url : 'no call');
    check('the request carries the session token',
      !!(post && post.init.headers.Authorization && /^Bearer tok-123$/.test(post.init.headers.Authorization)),
      post ? String(post.init.headers.Authorization) : 'none');
    check('the API key is not in the page',
      !/GEMINI|generativelanguage/.test(w.document.documentElement.innerHTML),
      'a provider key would be public if it were here');

    /* The CORS trap that broke the tutor in production on 2 Dec: the browser
       refuses a header it was not told is allowed, and fetch then throws a bare
       TypeError, which reads as "no internet" even though the connection is
       fine. application/json is NOT CORS-safelisted, so sending it forces the
       preflight — and the Supabase gateway's allow-list has no content-type.
       Assert the request stays safelisted instead of trusting it does. */
    const sent = post ? Object.keys(post.init.headers || {}) : [];
    check('the request sends no CORS-unsafe Content-Type header',
      !sent.some((k) => k.toLowerCase() === 'content-type'),
      'sends: ' + sent.join(', '));
    check('every header sent is on the gateway allow-list',
      sent.every((k) => ['authorization', 'apikey', 'x-client-info'].includes(k.toLowerCase())),
      sent.join(', '));
    check('the apikey is in the query string, not a header',
      /apikey=/.test(post.url) && !sent.some((k) => k.toLowerCase() === 'apikey'),
      post.url.slice(0, 80));
    check('the body is still JSON, which is what the function parses',
      (() => { try { JSON.parse(post.init.body); return true; } catch { return false; } })(),
      String(post.init.body).slice(0, 60));

    const saved = w.__inserts.filter((i) => i.table === 'tutor_messages');
    check('the turn is saved to the account', saved.length === 1 && saved[0].rows.length === 2,
      String(saved.length));
    dom.window.close();
  }

  /* ---------------- 3. a reply cannot inject markup ---------------- */
  {
    const nasty = '<img src=x onerror="window.__pwned=1"><script>window.__pwned=2<\/script>**bold**';
    const { dom } = boot({ reply: nasty });
    const w = dom.window, d = w.document;
    await ready(w);
    await sleep(150);
    w.ORBIT_TUTOR.open({ fresh: true });
    await sleep(60);
    d.querySelector('#tutor-input').value = 'hello';
    d.querySelector('#tutor-send').click();
    await sleep(250);

    check('a reply containing a script tag does not execute it', w.__pwned === undefined,
      String(w.__pwned));
    check('no <img> from the reply was inserted into the page',
      d.querySelectorAll('#tutor-log img').length === 0);
    check('the raw tag is shown as text instead',
      /onerror/.test(d.querySelector('#tutor-log').textContent));
    dom.window.close();
  }

  /* ---------------- 4. failure keeps the question ---------------- */
  {
    const { dom } = boot({ ok: false, status: 503 });
    const w = dom.window, d = w.document;
    await ready(w);
    await sleep(150);
    w.ORBIT_TUTOR.open({ fresh: true });
    await sleep(60);
    d.querySelector('#tutor-input').value = 'Explain ratios';
    d.querySelector('#tutor-send').click();
    await sleep(250);

    check('a failure is explained in words', d.querySelector('#tutor-notice').hidden === false &&
      /allowance/.test(d.querySelector('#tutor-notice').textContent),
      d.querySelector('#tutor-notice').textContent);
    check('the failed question is not left dangling in the log',
      d.querySelectorAll('.tutor-msg.is-user').length === 0);
    check('the input is usable again', d.querySelector('#tutor-input').disabled === false);
    dom.window.close();
  }

  /* ---------------- 4b. a thrown request is not blamed on the internet ---- */
  {
    const { dom } = boot();
    const w = dom.window, d = w.document;
    // Simulate the preflight rejection: fetch throws, as it does in a browser.
    w.fetch = async () => { throw new TypeError('Failed to fetch'); };
    await ready(w);
    await sleep(150);
    w.ORBIT_TUTOR.open({ fresh: true });
    await sleep(60);
    d.querySelector('#tutor-input').value = 'Explain ratios';
    d.querySelector('#tutor-send').click();
    await sleep(250);
    const notice = d.querySelector('#tutor-notice').textContent;
    check('a thrown request does not claim the student is offline',
      !/check your internet/i.test(notice), notice);
    check('it says the request did not reach the tutor, rather than blaming the student',
      /did not reach the tutor/i.test(notice) && !/check your internet/i.test(notice), notice);
    check('it offers a connection check to find out which layer failed',
      !!d.querySelector('.tutor-check-btn'));
    dom.window.close();
  }

  /* ---------------- 4c. the connection check ---------------- */
  {
    const { dom, calls } = boot();
    const w = dom.window, d = w.document;
    await ready(w);
    await sleep(150);

    await w.ORBIT_TUTOR.runSelfCheck();
    await sleep(120);
    const ping = calls.find((c) => /tutor-ping/.test(c.url));
    check('the check calls an endpoint that needs no sign-in', !!ping,
      calls.map((c) => c.url.split('/').pop()).join(' | '));
    check('the check sends no Authorization header of its own',
      !ping || !ping.init || !ping.init.headers);
    check('a healthy platform is reported as healthy',
      /passed/i.test(d.querySelector('#tutor-notice').textContent),
      d.querySelector('#tutor-notice').textContent);
    dom.window.close();
  }

  /* ---------------- 5. signed out ---------------- */
  {
    const { dom, calls } = boot({ signedIn: false });
    const w = dom.window, d = w.document;
    await ready(w);
    await sleep(150);
    w.ORBIT_TUTOR.open({ fresh: true });
    await sleep(60);
    d.querySelector('#tutor-input').value = 'Help me';
    d.querySelector('#tutor-send').click();
    await sleep(150);

    check('a signed-out visitor is told to sign in',
      /sign in/i.test(d.querySelector('#tutor-notice').textContent),
      d.querySelector('#tutor-notice').textContent);
    check('nothing was sent to the server', !calls.some((c) => /tutor/.test(c.url)));
    dom.window.close();
  }

  /* ---------------- 6. the home page question box works ---------------- */
  {
    const { dom, calls } = boot({ reply: 'Here you go.' });
    const w = dom.window, d = w.document;
    await ready(w);
    await sleep(150);
    const form = d.querySelector('#doubt-form');
    const box = d.querySelector('#doubt-input');
    check('the home page still has its question box', !!form && !!box);
    box.value = 'How do I improve reading speed?';
    form.dispatchEvent(new w.Event('submit', { bubbles: true, cancelable: true }));
    await sleep(250);
    check('submitting it opens the tutor', d.querySelector('#tutor-panel').hidden === false);
    check('and asks the question rather than dropping it',
      calls.some((c) => /functions\/v1\/tutor/.test(c.url)));
    check('the answer lands in the log', /Here you go/.test(d.querySelector('#tutor-log').textContent));
    dom.window.close();
  }

  /* ---------------- 6b. the floating button ---------------- */
  {
    const { dom } = boot();
    const w = dom.window, d = w.document;
    await ready(w);
    await sleep(150);
    const fab = d.querySelector('#tutor-fab');
    check('a floating tutor button exists', !!fab);
    check('it is visible once the app has booted', fab.hidden === false);
    fab.click();
    await sleep(120);
    check('it opens the panel', d.querySelector('#tutor-panel').hidden === false);
    check('and the button steps out of the way while open', fab.hidden === true);
    d.querySelector('#tutor-close').click();
    await sleep(80);
    check('closing brings the button back', fab.hidden === false);
    dom.window.close();
  }

  /* ---------------- 7. the in-question button carries the question ---------- */
  {
    const { dom } = boot();
    const w = dom.window, d = w.document;
    await ready(w);
    await sleep(150);
    const q = {
      promptText: 'If x^2 - 5x + 6 = 0, what is x?',
      options: ['2 or 3', '1 or 6', '-2 or -3', '5 or 6'],
      answer: 0,
      explanation: 'Factorise: (x-2)(x-3)=0.',
    };
    w.ORBIT_TUTOR.ask(q, { label: 'this question' });
    await sleep(120);
    const ctx = d.querySelector('#tutor-context');
    check('the panel says what it is being asked about', ctx.hidden === false);
    check('the question text is carried across', ctx.textContent.length > 10);
    check('the prefill invites a different explanation',
      /differently|simple/i.test(d.querySelector('#tutor-input').value),
      d.querySelector('#tutor-input').value);
    dom.window.close();
  }

  const failed = results.filter((r) => !r.ok);
  console.log(`tutor probe — ${results.length - failed.length}/${results.length} checks passed`);
  failed.forEach((f) => console.log('  FAIL  ' + f.name + (f.detail !== undefined ? '  ->  ' + f.detail : '')));
  process.exit(failed.length ? 1 : 0);
})().catch((e) => { console.log('PROBE ERROR:', e.message, '\n', e.stack); process.exit(1); });

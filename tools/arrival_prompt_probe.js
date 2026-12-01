/* The sign-in window on arrival, and what a guest may do afterwards.

   Two separate promises are checked here:

   1. A signed-out visitor meets the sign-in window when the page loads, with a
      working "Continue as guest".
   2. Once they are a guest, they may read everything and start nothing — and
      the prompt they get names the exact thing they reached for.

   The second promise is the reason the first is acceptable: the window can be
   closed, and closing it costs nothing. */

const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');
const sleep = ms => new Promise(r => setTimeout(r, ms));

const ROOT = path.resolve(__dirname, '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

function boot({ signedIn = false, storage = {} } = {}) {
  let html = SOURCE;
  const s0 = html.indexOf('<script>var supabase=');
  const e0 = html.indexOf('</script>', s0) + '</script>'.length;
  if (s0 < 0) throw new Error('vendored client block not found');
  html = html.slice(0, s0) + `<script>
var supabase = { createClient: function () {
  var s = { access_token: 't', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'probe' },
            app_metadata: { provider: 'email', providers: ['email'] } } };
  return { auth: new Proxy({}, { get: function (t, k) {
      if (k === 'getSession') return async () => ({ data: { session: ${signedIn ? 's' : 'null'} } });
      if (k === 'onAuthStateChange') return () => ({ data: { subscription: { unsubscribe: function () {} } } });
      if (k === 'getUser') return async () => ({ data: { user: s.user }, error: null });
      return async () => ({ data: {}, error: null });
    } }),
    from: function () { return { select: function () { return this; }, eq: function () { return this; },
      order: function () { return this; }, limit: function () { return this; },
      maybeSingle: async () => ({ data: null, error: null }), upsert: async () => ({ error: null }),
      then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); } }; } };
} };
</script>` + html.slice(e0);

  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
    beforeParse(w) {
      w.HTMLMediaElement.prototype.play = () => Promise.resolve();
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function () {};
      w.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
      w.HTMLDialogElement.prototype.close = function () { this.open = false; this.dispatchEvent(new w.Event('close')); };
      w.scrollTo = () => {};
      w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
      // Seed the session before any inline script runs: these are inline and
      // execute during parsing, well before DOMContentLoaded.
      Object.keys(storage).forEach(k => { try { w.sessionStorage.setItem(k, storage[k]); } catch {} });
    }
  });
  return dom;
}

const results = [];
const check = (name, ok, detail) => results.push({ name, ok, detail });
const ready = async (w) => {
  for (let i = 0; i < 80 && !(w.ORBIT_AUTH && w.ORBIT_AUTH.snapshot().ready); i += 1) await sleep(25);
};

(async () => {
  /* ---------- 1. arriving signed out ---------- */
  {
    const dom = boot();
    const w = dom.window, doc = w.document;
    await ready(w);
    await sleep(120);

    const dlg = doc.querySelector('#auth-dialog');
    check('the sign-in window opens on arrival', dlg.open === true);
    check('it offers a way in without an account',
      !!doc.querySelector('#auth-continue-guest') &&
      !doc.querySelector('#auth-continue-guest').parentElement.hidden);
    check('it explains what an account does',
      /save|progress/i.test(doc.querySelector('#auth-sub').textContent));
    check('it warns that some things need an account before they start',
      /account/i.test(doc.querySelector('#auth-sub').textContent));
    check('the note under Continue as guest says browsing is open',
      /brows/i.test(doc.querySelector('.auth-guest-note').textContent));

    /* ---------- 2. choosing guest ---------- */
    doc.querySelector('#auth-continue-guest').click();
    await sleep(80);
    check('Continue as guest closes the window', dlg.open === false);
    check('a guest is left signed out', w.ORBIT_AUTH.isSignedIn() === false);
    check('the guest banner appears', doc.querySelector('#guest-banner').hidden === false);
    check('the banner says what is and is not open',
      /look around|brows/i.test(doc.querySelector('#guest-banner').textContent) &&
      /account/i.test(doc.querySelector('#guest-banner').textContent));

    /* ---------- 3. browsing still works ---------- */
    const daily = doc.querySelector('[data-mode="daily"][data-subject="VARC"]');
    daily.click();
    await sleep(150);
    const cdialog = doc.querySelector('#content-dialog');
    check('a guest can open the Daily VARC dashboard', cdialog.open === true);
    check('the track cards are visible to a guest',
      cdialog.querySelectorAll('.dv-track').length === 3,
      String(cdialog.querySelectorAll('.dv-track').length));

    /* ---------- 4. but starting one does not ---------- */
    const startBtn = cdialog.querySelectorAll('.dv-track')[0].querySelector('.solid-button');
    startBtn.click();
    await sleep(150);
    check('starting a track opens the sign-in window', dlg.open === true);
    check('the window names the track they reached for',
      /vocabulary/i.test(doc.querySelector('#auth-title').textContent),
      doc.querySelector('#auth-title').textContent);
    check('nothing was started', !cdialog.querySelector('.dv-phase'));
    cdialog.close();
    dom.window.close();
  }

  /* ---------- 5. the prompt does not nag during a visit ---------- */
  {
    const dom = boot({ storage: { 'orbit.guest.promptSeen': '1' } });
    const w = dom.window, doc = w.document;
    await ready(w);
    await sleep(150);
    check('it does not reopen in the same tab once answered',
      doc.querySelector('#auth-dialog').open === false);
    dom.window.close();
  }

  /* ---------- 6. someone already signed in is not asked ---------- */
  {
    const dom = boot({ signedIn: true });
    const w = dom.window, doc = w.document;
    await ready(w);
    await sleep(150);
    check('a signed-in user is not shown the sign-in window',
      doc.querySelector('#auth-dialog').open === false);
    check('a signed-in user sees no guest banner',
      doc.querySelector('#guest-banner').hidden === true);
    dom.window.close();
  }

  /* ---------- 7. a guest may not sit a mock either ---------- */
  {
    const dom = boot();
    const w = dom.window;
    await ready(w);
    const allowed = w.ORBIT_ACCOUNTS.allowAttempt('mock', 'paper-1', 'Mock 01');
    check('a guest is refused a mock paper', allowed === false);
    check('the prompt quotes the paper by name',
      /Mock 01/.test(w.document.querySelector('#auth-title').textContent),
      w.document.querySelector('#auth-title').textContent);
    check('and nothing was recorded', w.ORBIT_AUTH.snapshot().attempts.length === 0,
      String(w.ORBIT_AUTH.snapshot().attempts.length));
    dom.window.close();
  }

  const failed = results.filter(r => !r.ok);
  console.log(`arrival prompt probe — ${results.length - failed.length}/${results.length} checks passed`);
  failed.forEach(f => console.log('  FAIL  ' + f.name + (f.detail !== undefined ? '  ->  ' + f.detail : '')));
  process.exit(failed.length ? 1 : 0);
})().catch(e => { console.log('PROBE ERROR:', e.message, '\n', e.stack); process.exit(1); });

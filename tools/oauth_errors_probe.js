/* OAuth failure paths.

   The bug this guards against: a provider rejects the sign-in, the browser
   comes back with the reason in the URL, and the page silently discards it —
   so a failed sign-in is indistinguishable from a button that does nothing.
   That is exactly how the original "login does nothing" report stayed hidden.

   Each case boots the real built page at a URL shaped the way the provider
   returns, plus a simulated backend, and checks what the student is told. */

const fs = require('fs');
const path = require('path');
const { JSDOM } = require(require.resolve('jsdom'));
const sleep = ms => new Promise(r => setTimeout(r, ms));

const ROOT = path.resolve(__dirname, '..');
let html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

// Swap the vendored client for a simulated backend, and make sure the page is
// on the configured path regardless of how this build was produced.
const swapStart = html.indexOf('<script>var supabase=');
const swapEnd = html.indexOf('</script>', swapStart) + '</script>'.length;
if (swapStart < 0) throw new Error('could not find the vendored client block');
html = html.slice(0, swapStart)
  + '<script>var supabase={createClient:function(){return window.__orbitFakeClient;}};</script>'
  + html.slice(swapEnd);
html = html
  .replace(/'__SUPABASE_URL__'/g, "'https://probe.supabase.co'")
  .replace(/'__SUPABASE_PUBLISHABLE_KEY__'/g, "'sb_publishable_probe_key_0123456789abcdef'");

function boot(url, providerError) {
  const state = { calls: [] };
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, url,
    beforeParse(w) {
      w.HTMLMediaElement.prototype.play = () => Promise.resolve();
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function () {};
      w.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
      w.HTMLDialogElement.prototype.close = function () { this.open = false; };
      w.scrollTo = () => {};
      w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
      w.__orbitFakeClient = {
        auth: new Proxy({}, {
          get(t, k) {
            if (k === 'getSession') return async () => ({ data: { session: null } });
            if (k === 'onAuthStateChange') return () => ({ data: { subscription: { unsubscribe() {} } } });
            if (k === 'signInWithOAuth') return async () => {
              state.calls.push('signInWithOAuth:' + (providerError ? 'error' : 'ok'));
              return providerError
                ? { error: { message: providerError } }
                : { data: {}, error: null };
            };
            return async () => ({ data: {}, error: null });
          }
        }),
        from: () => ({
          select() { return this; }, eq() { return this; }, order() { return this; }, limit() { return this; },
          maybeSingle: async () => ({ data: null, error: null }),
          upsert: async () => ({ error: null }),
          then(res) { return Promise.resolve({ data: [], error: null }).then(res); },
        }),
      };
    }
  });
  return { dom, state };
}

const results = [];
const check = (name, ok, detail) => results.push({ name, ok, detail });

(async () => {
  // ---------- 1. the provider returns a failure in the query string ----------
  const url = 'https://orbit.test/index.html?error=server_error'
    + '&error_code=validation_failed'
    + '&error_description=Unable+to+exchange+external+code%3A+redirect_uri_mismatch';
  const { dom } = boot(url);
  const win = dom.window, doc = win.document;
  await sleep(350);

  const dialog = doc.querySelector('#auth-dialog');
  const notice = doc.querySelector('#auth-notice');
  check('the sign-in dialog opens when a provider returns an error',
    !!(dialog && dialog.open), dialog ? String(dialog.open) : 'no dialog');
  check('a reason is shown instead of a blank signed-out page',
    !!(notice && !notice.hidden && notice.textContent.trim().length > 20),
    notice ? JSON.stringify(notice.textContent) : 'no notice');
  check('the message names the actual problem (callback address)',
    /callback address|redirect/i.test(notice.textContent), notice.textContent);
  check('the message is styled as an error', notice.classList.contains('error'));
  check('the raw OAuth error is not dumped at the student',
    !/error_code|validation_failed|server_error/i.test(notice.textContent), notice.textContent);
  check('the reason is stripped from the address bar',
    !/[?&]error=/.test(win.location.search), win.location.search);
  check('the student is still signed out', win.ORBIT_AUTH.isSignedIn() === false);

  // ---------- 2. a hash-style return is understood too ----------
  const hashUrl = 'https://orbit.test/index.html#error=access_denied'
    + '&error_description=Access+blocked%3A+this+app+is+in+testing';
  const h = boot(hashUrl);
  await sleep(350);
  const hNotice = h.dom.window.document.querySelector('#auth-notice');
  check('a hash-style error is understood as well',
    !!(hNotice && !hNotice.hidden && /test user|not allowed/i.test(hNotice.textContent)),
    hNotice ? JSON.stringify(hNotice.textContent) : 'none');

  // ---------- 3. a provider that is switched off marks its own button ----------
  const p = boot('https://orbit.test/index.html',
    'Unsupported provider: provider is not enabled');
  const pwin = p.dom.window, pdoc = pwin.document;
  await sleep(350);
  pdoc.querySelector('#account-button').click();
  await sleep(120);
  const googleBtn = pdoc.querySelector('[data-provider="google"]');
  googleBtn.click();
  await sleep(250);
  const pNotice = pdoc.querySelector('#auth-notice');
  check('clicking a switched-off provider reports the failure',
    !!(pNotice && !pNotice.hidden && pNotice.textContent.trim().length > 20),
    pNotice ? JSON.stringify(pNotice.textContent) : 'none');
  check('the message says the method is not switched on',
    /not switched on|not enabled/i.test(pNotice.textContent), pNotice.textContent);
  check('the button is marked unavailable rather than left looking live',
    googleBtn.classList.contains('is-unavailable'));
  check('the button is usable again (not stuck disabled)',
    googleBtn.disabled === false, String(googleBtn.disabled));

  // reopening the dialog keeps the knowledge
  pdoc.querySelector('.auth-close').click();
  await sleep(60);
  pdoc.querySelector('#account-button').click();
  await sleep(150);
  check('reopening the dialog keeps the unavailable marking',
    pdoc.querySelector('[data-provider="google"]').classList.contains('is-unavailable'));

  // ---------- 4. Facebook is gone ----------
  check('no Facebook button', !pdoc.querySelector('[data-provider="facebook"]'));
  check('email + password is still offered as the working path',
    !!pdoc.querySelector('#auth-password') && pdoc.querySelector('#auth-password').disabled === false);

  // ---------- 5. a clean load shows nothing alarming ----------
  const clean = boot('https://orbit.test/index.html');
  await sleep(350);
  const cNotice = clean.dom.window.document.querySelector('#auth-notice');
  check('a normal page load shows no error',
    !cNotice || cNotice.hidden || !cNotice.textContent.trim(), cNotice ? cNotice.textContent : '');

  const failed = results.filter(r => !r.ok);
  console.log(`OAuth error probe — ${results.length - failed.length}/${results.length} checks passed`);
  failed.forEach(f => console.log('  FAIL  ' + f.name + (f.detail !== undefined ? '  ->  ' + f.detail : '')));
  process.exit(failed.length ? 1 : 0);
})().catch(e => { console.log('PROBE ERROR:', e.message, '\n', e.stack); process.exit(1); });

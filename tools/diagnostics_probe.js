/* The in-app diagnostic.

   Students cannot open a developer console, so "it does not work" is not
   actionable. This panel must state which backend the page uses, whether a
   session already exists, and the RAW error behind a friendly message.

   The last check is the important one: a wrong password has to surface as the
   server's own words, not the softened sentence, or the panel is decorative. */

const fs = require('fs');
const path = require('path');
const { JSDOM } = require(require.resolve('jsdom'));
const sleep = ms => new Promise(r => setTimeout(r, ms));

const ROOT = path.resolve(__dirname, '..');
let html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const s0 = html.indexOf('<script>var supabase=');
const e0 = html.indexOf('</script>', s0) + '</script>'.length;
if (s0 < 0) throw new Error('could not find the vendored client block');
html = html.slice(0, s0)
  + '<script>var supabase={createClient:function(){return window.__orbitFakeClient;}};</script>'
  + html.slice(e0);
html = html
  .replace(/'__SUPABASE_URL__'/g, "'https://probe.supabase.co'")
  .replace(/'__SUPABASE_PUBLISHABLE_KEY__'/g, "'sb_publishable_probe_key_0123456789abcdef'");

function boot(serverError) {
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://probe.test/index.html',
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
            if (k === 'signInWithPassword') return async () => ({ data: {}, error: serverError });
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
  return dom;
}

const results = [];
const check = (name, ok, detail) => results.push({ name, ok, detail });

(async () => {
  const dom = boot({ code: 'invalid_credentials', status: 400, message: 'Invalid login credentials' });
  const win = dom.window, doc = win.document;
  await sleep(400);

  doc.querySelector('#account-button').click();
  await sleep(150);

  const toggle = doc.querySelector('#auth-diag-toggle');
  const panel = doc.querySelector('#auth-diag');
  check('the dialog offers a troubleshoot link', !!toggle);
  check('the panel starts hidden', panel.hidden === true);

  toggle.click();
  await sleep(120);
  check('the panel opens', panel.hidden === false);

  const shown = doc.querySelector('#auth-diag-out').textContent;
  // The panel reads the configured backend, which is the real project URL even
  // in this probe (only the client is faked). What matters is that it is a
  // concrete URL, not a vague word.
  check('it names the backend the page uses',
    /BACKEND\s+https:\/\/[a-z0-9]+\.supabase\.co/.test(shown), shown);
  check('it reports the session state', /signed out|signed in as/i.test(shown), shown);
  check('it reports online state', /ONLINE\s+(yes|no)/.test(shown), shown);
  check('it does not claim an error before one happened', /LAST SIGN-IN ERROR none/.test(shown), shown);

  // typing nothing and pressing Test must not blow up
  doc.querySelector('#auth-diag-test').click();
  await sleep(150);
  check('Test without credentials explains what to do',
    /type your email and password/i.test(doc.querySelector('#auth-diag-out').textContent),
    doc.querySelector('#auth-diag-out').textContent);

  // a real attempt with the server saying no
  doc.querySelector('#auth-email').value = 'granthgoyal404@gmail.com';
  doc.querySelector('#auth-password').value = 'WrongPassword1';
  doc.querySelector('#auth-diag-test').click();
  await sleep(300);

  const after = doc.querySelector('#auth-diag-out').textContent;
  check('a failed test says FAILED', /TEST\s+FAILED/.test(after), after);
  check('the raw server code is shown, not the friendly sentence',
    /invalid_credentials/.test(after), after);
  check('the raw message is shown too',
    /Invalid login credentials/.test(after), after);

  // and a success case is reported as success
  const okDom = (() => {
    const d = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://probe.test/index.html',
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
              if (k === 'signInWithPassword') return async () => ({ data: { session: { access_token: 't', refresh_token: 'r', user: { id: 'u1', email: 'a@b.co' } } }, error: null });
              if (k === 'getUser') return async () => ({ data: { user: { id: 'u1', email: 'a@b.co' } }, error: null });
              return async () => ({ data: {}, error: null });
            }
          }),
          from: () => ({ select() { return this; }, eq() { return this; }, order() { return this; }, limit() { return this; },
            maybeSingle: async () => ({ data: null, error: null }), upsert: async () => ({ error: null }),
            then(res) { return Promise.resolve({ data: [], error: null }).then(res); } }),
        };
      } });
    return d;
  })();
  const owin = okDom.window, odoc = owin.document;
  await sleep(400);
  odoc.querySelector('#account-button').click();
  await sleep(150);
  odoc.querySelector('#auth-diag-toggle').click();
  await sleep(100);
  odoc.querySelector('#auth-email').value = 'a@b.co';
  odoc.querySelector('#auth-password').value = 'LongEnough123';
  odoc.querySelector('#auth-diag-test').click();
  await sleep(300);
  check('a successful test says SUCCESS',
    /TEST\s+SUCCESS/.test(odoc.querySelector('#auth-diag-out').textContent),
    odoc.querySelector('#auth-diag-out').textContent);

  const failed = results.filter(r => !r.ok);
  console.log(`diagnostics probe — ${results.length - failed.length}/${results.length} checks passed`);
  failed.forEach(f => console.log('  FAIL  ' + f.name + (f.detail !== undefined ? '  ->  ' + f.detail : '')));
  process.exit(failed.length ? 1 : 0);
})().catch(e => { console.log('PROBE ERROR:', e.message, '\n', e.stack); process.exit(1); });

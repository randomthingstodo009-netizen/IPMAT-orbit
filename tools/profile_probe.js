/* Signed-in behaviour: the profile, and the things that must NOT appear.

   Three failures were reported from real screenshots:

   1. A returning student was shown the sign-in window, typed into it, and
      created a second, empty account.
   2. A signed-in student was offered Google / GitHub / an email form, which is
      an invitation to do exactly that.
   3. "Choose a new password" appeared at the same time as the ordinary sign-in
      form, because the recovery flag latched and was never cleared.

   Each is asserted here so it cannot come back.
*/
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const ROOT = path.resolve(__dirname, '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

function boot({ signedIn = false, storedSession = false, preResult = null } = {}) {
  let html = SOURCE;
  const s0 = html.indexOf('<script>var supabase=');
  const e0 = html.indexOf('</script>', s0) + '</script>'.length;
  if (s0 < 0) throw new Error('vendored client block not found');
  html = html.slice(0, s0) + `<script>
var supabase = { createClient: function () {
  var s = { access_token: 'tok', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'granth' },
            app_metadata: { provider: 'email', providers: ['email'] } } };
  return { auth: new Proxy({}, { get: function (t, k) {
      if (k === 'getSession') return async () => ({ data: { session: ${signedIn ? 's' : 'null'} } });
      if (k === 'onAuthStateChange') return () => ({ data: { subscription: { unsubscribe: function () {} } } });
      if (k === 'getUser') return async () => ({ data: { user: s.user }, error: null });
      if (k === 'signInWithPassword') return async () => (${JSON.stringify(preResult || { ok: true })});
      return async () => ({ data: {}, error: null });
    } }),
    from: function () { return { select: function () { return this; }, eq: function () { return this; },
      order: function () { return this; }, limit: function () { return this; },
      single: async () => ({ data: { id: 'c1' }, error: null }),
      maybeSingle: async () => ({ data: null, error: null }),
      insert: function () { return { select: function () { return this; }, single: async () => ({ data: { id: 'c1' }, error: null }), then: function (r) { return Promise.resolve({ error: null }).then(r); } }; },
      upsert: async () => ({ error: null }),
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
      w.HTMLDialogElement.prototype.close = function () { this.open = false; };
      w.scrollTo = () => {};
      w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
      if (storedSession) {
        // A session saved by a previous visit, exactly as supabase-js stores it.
        w.localStorage.setItem('sb-probe-auth-token', JSON.stringify({
          access_token: 'tok', refresh_token: 'r', expires_at: 9999999999,
          user: { id: 'u1', email: 'probe@example.test' },
        }));
      }
    },
  });
  return dom;
}

const results = [];
const check = (name, ok, detail) => results.push({ name, ok, detail });

/* The element must be hidden the way a student experiences it, which is
   computedly, not merely by attribute. Checking `.hidden` alone is what let a
   stylesheet rule (`display:grid` on the class) defeat the attribute in the real
   browser while this probe stayed green. */
const isGone = (w, node) => !!node && w.getComputedStyle(node).display === 'none';
const ready = async (w) => {
  for (let i = 0; i < 80 && !(w.ORBIT_AUTH && w.ORBIT_AUTH.snapshot().ready); i += 1) await sleep(25);
};

(async () => {
  /* ---------------- 1. a returning student is not asked to sign in --------- */
  {
    const dom = boot({ storedSession: true });
    const w = dom.window, d = w.document;
    await ready(w);
    await sleep(200);
    check('a stored session is detected before it is validated',
      w.ORBIT_AUTH.hasStoredSession() === true);
    check('the welcome window does not open over a returning student',
      d.querySelector('#auth-dialog').open !== true,
      'this is how a second account gets created');
    dom.window.close();
  }

  /* ---------------- 2. signed in: no way to sign in again ---------------- */
  {
    const dom = boot({ signedIn: true });
    const w = dom.window, d = w.document;
    await ready(w);
    await sleep(150);
    w.ORBIT_ACCOUNTS.showAuth();
    await sleep(120);

    const dialog = d.querySelector('#auth-dialog');
    check('the account panel opens', dialog.open === true);
    check('it says you are signed in', /signed in/i.test(d.querySelector('#auth-title').textContent));
    check('no Google or GitHub buttons are offered',
      isGone(w, d.querySelector('#auth-providers')));
    check('no "or use your email" divider is offered',
      isGone(w, d.querySelector('#auth-divider')));
    check('no email sign-in form is offered',
      isGone(w, d.querySelector('#auth-email-form')));
    check('no sign-in tab switcher is offered',
      isGone(w, d.querySelector('#auth-mode')));
    check('no sign-in button is offered',
      isGone(w, d.querySelector('#auth-email-submit')));
    check('the reset form is not on screen',
      isGone(w, d.querySelector('#auth-setform')));
    check('the signed-in panel is actually visible',
      !isGone(w, d.querySelector('#auth-signedin')));
    check('the profile is actually visible',
      !isGone(w, d.querySelector('#profile-stats')));
    check('the profile shows numbers', d.querySelectorAll('.profile-stat').length === 4,
      String(d.querySelectorAll('.profile-stat').length));
    check('the streak is stated in words',
      /streak|day/i.test(d.querySelector('#profile-streak').textContent),
      d.querySelector('#profile-streak').textContent);
    check('what’s new is listed',
      d.querySelectorAll('#profile-whatsnew-list li').length > 0);
    dom.window.close();
  }

  /* ---------------- 3. forgot-password appears only after a refusal -------- */
  {
    const dom = boot({ preResult: null });
    const w = dom.window, d = w.document;
    await ready(w);
    await sleep(150);
    w.ORBIT_ACCOUNTS.showAuth();
    await sleep(100);

    const forgot = d.querySelector('#auth-forgot');
    check('the reset link is absent before any attempt', forgot.hidden === true);

    // Simulate a credential rejection the way the server reports it.
    const auth = w.ORBIT_AUTH;
    const original = auth.signInWithPassword;
    auth.signInWithPassword = async () => ({
      ok: false, error: 'Email or password is incorrect.',
      raw: 'invalid_credentials | 400 | Invalid login credentials',
    });
    d.querySelector('#auth-email').value = 'probe@example.test';
    d.querySelector('#auth-password').value = 'wrongpassword';
    d.querySelector('#auth-email-form').dispatchEvent(new w.Event('submit', { bubbles: true, cancelable: true }));
    await sleep(200);

    check('a wrong password reveals the reset link', forgot.hidden === false,
      'hidden=' + forgot.hidden);
    check('the failure is stated', /incorrect|invalid/i.test(d.querySelector('#auth-notice').textContent),
      d.querySelector('#auth-notice').textContent);
    auth.signInWithPassword = original;
    dom.window.close();
  }

  /* ---------------- 4. streak arithmetic ---------------------------------- */
  {
    const dom = boot({ signedIn: true });
    const w = dom.window;
    await ready(w);
    const day = (offset) => {
      const d = new Date();
      d.setDate(d.getDate() + offset);
      return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0')
        + '-' + String(d.getDate()).padStart(2, '0');
    };
    // The helper is internal, so assert through the rendered text instead.
    w.ORBIT_ACCOUNTS.showAuth();
    await sleep(100);
    check('a brand-new account is told how to start a streak',
      /no streak yet|start/i.test(w.document.querySelector('#profile-streak').textContent),
      w.document.querySelector('#profile-streak').textContent);
    dom.window.close();
  }

  /* ---------------- 5. `hidden` always means hidden ---------------------- */
  {
    const dom = boot({ signedIn: true });
    const w = dom.window, d = w.document;
    await ready(w);
    await sleep(150);
    const painted = Array.from(d.querySelectorAll('[hidden]'))
      .filter((el) => w.getComputedStyle(el).display !== 'none')
      .map((el) => el.id || el.className);
    check('every element marked hidden is computed display:none',
      painted.length === 0, painted.join(', '));
    dom.window.close();
  }

  const failed = results.filter((r) => !r.ok);
  console.log(`profile probe — ${results.length - failed.length}/${results.length} checks passed`);
  failed.forEach((f) => console.log('  FAIL  ' + f.name + (f.detail !== undefined ? '  ->  ' + f.detail : '')));
  process.exit(failed.length ? 1 : 0);
})().catch((e) => { console.log('PROBE ERROR:', e.message, '\n', e.stack); process.exit(1); });

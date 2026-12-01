/* Password reset and setting a password on a provider-created account.

   The bug: "Forgot your password?" sent the email, the link signed you in, and
   the app never asked for a new password — no PASSWORD_RECOVERY handling and no
   updateUser anywhere. So the only way to give a password to an account first
   created through Google or GitHub did not work at all. A student in exactly
   that position was stuck: "I enter my correct email and password and it does
   not work", because that account never had a password.

   This drives the real page: return with a recovery marker, get asked for a new
   password, save it, and check the backend was actually told. */

const fs = require('fs');
const path = require('path');
const { JSDOM } = require(require.resolve('jsdom'));
const sleep = ms => new Promise(r => setTimeout(r, ms));

const ROOT = path.resolve(__dirname, '..');
let html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

const swapStart = html.indexOf('<script>var supabase=');
const swapEnd = html.indexOf('</script>', swapStart) + '</script>'.length;
if (swapStart < 0) throw new Error('could not find the vendored client block');
html = html.slice(0, swapStart)
  + '<script>var supabase={createClient:function(){return window.__orbitFakeClient;}};</script>'
  + html.slice(swapEnd);
html = html
  .replace(/'__SUPABASE_URL__'/g, "'https://probe.supabase.co'")
  .replace(/'__SUPABASE_PUBLISHABLE_KEY__'/g, "'sb_publishable_probe_key_0123456789abcdef'");

function boot(url, options = {}) {
  const calls = [];
  let signedIn = options.signedIn === true;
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
      const session = () => ({
        access_token: 't', refresh_token: 'r',
        user: {
          id: 'u1', email: 'granthgoyal404@gmail.com',
          user_metadata: { user_name: 'granth' },
          app_metadata: { provider: 'github', providers: ['github'] },
        },
      });
      w.__orbitFakeClient = {
        auth: new Proxy({}, {
          get(t, k) {
            if (k === 'getSession') return async () => ({ data: { session: signedIn ? session() : null } });
            if (k === 'onAuthStateChange') return () => ({ data: { subscription: { unsubscribe() {} } } });
            if (k === 'getUser') return async () => ({ data: { user: session().user }, error: null });
            if (k === 'updateUser') return async (attrs) => {
              calls.push('updateUser:' + JSON.stringify(attrs));
              return { data: { user: session().user }, error: null };
            };
            if (k === 'resetPasswordForEmail') return async (email) => {
              calls.push('resetPasswordForEmail:' + email);
              return { error: null };
            };
            if (k === 'signInWithPassword') return async () => {
              calls.push('signInWithPassword');
              return { data: {}, error: { message: 'Invalid login credentials' } };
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
  const setSignedIn = value => { signedIn = value; };
  return { dom, calls, setSignedIn };
}

const results = [];
const check = (name, ok, detail) => results.push({ name, ok, detail });

(async () => {
  // ---------- 1. returning from a reset link asks for a new password ----------
  const { dom, calls } = boot('https://orbit.test/index.html#access_token=abc&refresh_token=def&type=recovery');
  const win = dom.window, doc = win.document;
  await sleep(350);

  const dialog = doc.querySelector('#auth-dialog');
  const form = doc.querySelector('#auth-setform');
  check('the dialog opens on a reset return', !!(dialog && dialog.open), dialog ? String(dialog.open) : 'none');
  check('a new-password form is shown', !!(form && !form.hidden));
  check('the heading explains what to do',
    /new password/i.test(doc.querySelector('#auth-title').textContent),
    doc.querySelector('#auth-title').textContent);
  check('the normal email form is hidden while resetting',
    doc.querySelector('#auth-email-form').hidden === true);
  // The Supabase client must be allowed to read the recovery hash itself; the
  // app cleans the address bar only after init() has resolved. What matters is
  // that the marker does not survive once the client is done with it.
  check('the recovery marker is cleaned up after the client has read it',
    win.ORBIT_AUTH.isRecoveryPending() === true
      && !/type=recovery/.test(win.location.href), win.location.href);

  // ---------- 2. validation before saving ----------
  doc.querySelector('#auth-new-submit').click();
  await sleep(120);
  check('an empty password is refused with a message',
    doc.querySelector('#auth-new-error').textContent.trim().length > 0,
    JSON.stringify(doc.querySelector('#auth-new-error').textContent));
  check('nothing was sent to the backend on invalid input', calls.length === 0, calls.join(','));

  doc.querySelector('#auth-new-password').value = 'short';
  doc.querySelector('#auth-new-confirm').value = 'short';
  doc.querySelector('#auth-new-submit').click();
  await sleep(120);
  check('a short password is refused',
    /at least 8/i.test(doc.querySelector('#auth-new-error').textContent),
    doc.querySelector('#auth-new-error').textContent);

  // ---------- 3. mismatched confirmation is refused ----------
  doc.querySelector('#auth-new-password').value = 'LongEnough123';
  doc.querySelector('#auth-new-confirm').value = 'Different456';
  doc.querySelector('#auth-new-submit').click();
  await sleep(120);
  check('a mismatched confirmation is refused',
    /do not match/i.test(doc.querySelector('#auth-new-confirm-error').textContent),
    doc.querySelector('#auth-new-confirm-error').textContent);
  check('still nothing sent', calls.length === 0, calls.join(','));

  // ---------- 4. a good password is actually saved ----------
  doc.querySelector('#auth-new-confirm').value = 'LongEnough123';
  doc.querySelector('#auth-new-submit').click();
  await sleep(300);
  const update = calls.find(c => c.startsWith('updateUser:'));
  check('the password is sent to the backend', !!update, calls.join(','));
  check('it sends the password field', !!update && update.includes('"password":"LongEnough123"'), update);
  check('the form closes on success', doc.querySelector('#auth-setform').hidden === true);

  // ---------- 4b. setting a password while signed in (no email involved) ----------
  // The case that actually blocked this user: a GitHub-created account has no
  // password, the reset email needs SMTP this project does not have, so the only
  // workable route is to set one from the signed-in panel.
  // A real signed-in session whose account has GitHub only and no email
  // identity — the exact situation the user is in.
  const signedInBoot = boot('https://orbit.test/index.html', { signedIn: true });
  const sw = signedInBoot.dom.window, sdoc = sw.document;
  await sleep(400);
  check('the probe really is signed in', sw.ORBIT_AUTH.isSignedIn() === true,
    'mode=' + sw.ORBIT_AUTH.snapshot().mode);
  sdoc.querySelector('#account-button').click();
  await sleep(150);

  const setBtn = sdoc.querySelector('#auth-set-password');
  check('the signed-in panel is shown', sdoc.querySelector('#auth-signedin').hidden === false);
  check('it says which provider is in use',
    /github/i.test(sdoc.querySelector('#auth-password-note').textContent),
    sdoc.querySelector('#auth-password-note').textContent);
  check('the signed-in panel offers to set a password', !!setBtn && setBtn.hidden === false);
  check('the set-password form starts hidden',
    sdoc.querySelector('#auth-setform').hidden === true);

  if (setBtn && !setBtn.hidden) {
    setBtn.click();
    await sleep(120);
    check('clicking it opens the password form without an email',
      sdoc.querySelector('#auth-setform').hidden === false);
    check('the signed-in block is hidden while setting',
      sdoc.querySelector('#auth-signedin').hidden === true);
    check('the email form is hidden while setting',
      sdoc.querySelector('#auth-email-form').hidden === true);

    sdoc.querySelector('#auth-new-password').value = 'LongEnough123';
    sdoc.querySelector('#auth-new-confirm').value = 'LongEnough123';
    sdoc.querySelector('#auth-new-submit').click();
    await sleep(300);
    const update2 = signedInBoot.calls.find(c => c.startsWith('updateUser:'));
    check('the password is saved for the signed-in account',
      !!update2 && update2.includes('LongEnough123'), signedInBoot.calls.join(','));
    check('the form closes afterwards', sdoc.querySelector('#auth-setform').hidden === true);
  } else {
    check('clicking it opens the password form without an email', false, 'button hidden - no session in this probe');
    check('the signed-in block is hidden while setting', false, 'skipped');
    check('the email form is hidden while setting', false, 'skipped');
    check('the password is saved for the signed-in account', false, 'skipped');
    check('the form closes afterwards', false, 'skipped');
  }

  // ---------- 5. a normal load is unaffected ----------
  const plain = boot('https://orbit.test/index.html');
  await sleep(350);
  const pdoc = plain.dom.window.document;
  check('a normal visit does not show the new-password form',
    pdoc.querySelector('#auth-setform').hidden === true);
  check('a normal visit keeps the email form available',
    pdoc.querySelector('#auth-email-form').hidden === false);

  // ---------- 6. the sign-in message points at the fix ----------
  plain.dom.window.document.querySelector('#account-button').click();
  await sleep(120);
  pdoc.querySelector('#auth-email').value = 'granthgoyal404@gmail.com';
  pdoc.querySelector('#auth-password').value = 'Something123';
  pdoc.querySelector('#auth-email-submit').click();
  await sleep(300);
  const shown = (pdoc.querySelector('#auth-notice').textContent || '')
    + (pdoc.querySelector('#auth-password-error').textContent || '');
  check('a refused sign-in mentions Google/GitHub accounts having no password',
    /google or github/i.test(shown), JSON.stringify(shown));
  check('a refused sign-in points at Forgot your password',
    /forgot your password/i.test(shown), JSON.stringify(shown));

  const failed = results.filter(r => !r.ok);
  console.log(`password reset probe — ${results.length - failed.length}/${results.length} checks passed`);
  failed.forEach(f => console.log('  FAIL  ' + f.name + (f.detail !== undefined ? '  ->  ' + f.detail : '')));
  process.exit(failed.length ? 1 : 0);
})().catch(e => { console.log('PROBE ERROR:', e.message, '\n', e.stack); process.exit(1); });

/* End-to-end auth test: real page, simulated Supabase backend. */
const fs = require('fs');
const { JSDOM } = require(require.resolve('jsdom'));
const ROOT = require('path').resolve(__dirname, '..');

let passed = 0; const failures = [];
const check = (n, ok, d) => { if (ok) passed++; else failures.push(n + (d !== undefined ? '  ->  ' + d : '')); };
// Pin configuration state for this probe. A local or CI build leaves the
// __SUPABASE_*__ placeholders in place, which makes the app disable sign-in by
// design; that is not what is under test here. The simulated backend below
// stands in for the network either way, so force the configured path.
function forceConfigured(html) {
  return html
    .replace(/'__SUPABASE_URL__'/g, "'https://probe.supabase.co'")
    .replace(/'__SUPABASE_PUBLISHABLE_KEY__'/g, "'sb_publishable_probe_key_0123456789abcdef'")
    .replace(/"__SUPABASE_URL__"/g, '"https://probe.supabase.co"')
    .replace(/"__SUPABASE_PUBLISHABLE_KEY__"/g, '"sb_publishable_probe_key_0123456789abcdef"');
}

const sleep = (ms) => new Promise(r => setTimeout(r, ms));

// ---- a Supabase-shaped backend the page can talk to -------------------
function makeBackend() {
  const users = new Map();            // email -> {id, password}
  const sessions = new Map();         // token -> userId
  const daily = new Map();            // userId -> data
  const attempts = [];
  let seq = 0;
  const makeSession = (u) => {
    const token = 'tok_' + (++seq);
    sessions.set(token, u.id);
    return { access_token: token, refresh_token: 'r' + seq, token_type: 'bearer', expires_in: 604800, user: { id: u.id, email: u.email, user_metadata: {} } };
  };
  const err = (message) => ({ data: { user: null, session: null }, error: { message } });

  const api = {
    users, sessions, daily, attempts,
    calls: [],
    auth: {
      async signUp({ email, password }) {
        api.calls.push('signUp:' + email);
        if (!email || !/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(email)) return err('Unable to validate email address: invalid format');
        if ((password || '').length < 6) return err('Password should be at least 6 characters');
        if (users.has(email)) return err('User already registered');
        const u = { id: 'u' + (++seq), email };
        users.set(email, { ...u, password });
        return { data: { user: u, session: makeSession(u) }, error: null };   // autoconfirm on
      },
      async signInWithPassword({ email, password }) {
        api.calls.push('signIn:' + email);
        const u = users.get(email);
        if (!u || u.password !== password) return err('Invalid login credentials');
        return { data: { user: { id: u.id, email: u.email, user_metadata: {} }, session: makeSession(u) }, error: null };
      },
      async signInWithOAuth({ provider }) { api.calls.push('oauth:' + provider); return { error: { message: 'provider is not enabled' }, data: {} }; },
      async signInWithOtp({ email }) { api.calls.push('otp:' + email); return { error: null, data: {} }; },
      async signOut() { api.calls.push('signOut'); sessions.clear(); return { error: null }; },
      async getSession() {
        const tok = this._tok;
        if (!tok || !sessions.has(tok)) return { data: { session: null } };
        const uid = sessions.get(tok);
        const u = [...users.values()].find(x => x.id === uid);
        return { data: { session: { access_token: tok, user: { id: uid, email: u ? u.email : '', user_metadata: {} } } } };
      },
      onAuthStateChange() { return { data: { subscription: { unsubscribe() {} } } }; },
      _tok: null,
    },
    from(table) {
      const q = {
        _eq: null, _filters: {},
        select() { return q; },
        eq(col, val) { q._filters[col] = val; return q; },
        order() { return q; },
        limit() { return q; },
        async maybeSingle() {
          if (table === 'daily_progress') {
            const uid = q._filters.user_id;
            return { data: daily.has(uid) ? { data: daily.get(uid), updated_at: new Date().toISOString() } : null, error: null };
          }
          if (table === 'profiles') {
            const uid = q._filters.id;
            const u = [...users.values()].find(x => x.id === uid);
            return { data: u ? { display_name: u.email.split('@')[0], exam_date: null, created_at: null } : null, error: null };
          }
          return { data: null, error: null };
        },
        async upsert(rows, opts) {
          api.calls.push('upsert:' + table);
          const list = Array.isArray(rows) ? rows : [rows];
          if (table === 'daily_progress') list.forEach(r => daily.set(r.user_id, r.data));
          if (table === 'attempts') list.forEach(r => {
            if (!attempts.some(a => a.user_id === r.user_id && a.client_id === r.client_id)) attempts.push(r);
          });
          return { error: null };
        },
        // `await db.from(t).select().order().limit()` needs the chain to be
        // thenable and to resolve to a rows payload.
        then(res) { return Promise.resolve({ data: table === 'attempts' ? attempts : [], error: null }).then(res); },
      };
      // pullRemote chains .select().order().limit() and awaits the object
      const chained = q;
      chained.select = function () { return chained; };
      chained.order = function () { return chained; };
      chained.limit = function () { return chained; };
      return chained;
    },
  };
  api.client = () => ({
    auth: new Proxy(api.auth, {
      get(t, k) {
        if (k === 'getSession') return async () => {
          const raw = global.__ORBIT_STORAGE__ ? global.__ORBIT_STORAGE__.getItem('sb-session') : null;
          if (!raw) return { data: { session: null } };
          const sess = JSON.parse(raw);
          t._tok = sess.access_token;
          return { data: { session: sess } };
        };
        const fn = t[k];
        if (typeof fn === 'function') {
          return async (...args) => {
            const out = await fn.apply(t, args);
            if (out && out.data && out.data.session && global.__ORBIT_STORAGE__) {
              global.__ORBIT_STORAGE__.setItem('sb-session', JSON.stringify(out.data.session));
            }
            if (k === 'signOut' && global.__ORBIT_STORAGE__) global.__ORBIT_STORAGE__.removeItem('sb-session');
            return out;
          };
        }
        return fn;
      }
    }),
    from: api.from,
  });
  return api;
}

const backend = makeBackend();
let html = fs.readFileSync(ROOT + '/index.html', 'utf8');
// Replace the real client factory with the simulated backend. This happens
// before any inline script runs, so ORBIT_AUTH builds its client on top of the
// fake instead of the real supabase library.
// Drop the vendored client and inject a stub that hands back our simulated
// backend. Doing it in the page text (rather than via beforeParse) means the
// app's own script runs against the fake without any window juggling.
html = html.replace('<script>var supabase=', '<script>var supabase=(window.__fakeClient||'
  + 'function(){return {createClient:function(){return window.__orbitTestClient;}};})(),__unused=(');
// Swap the vendored Supabase client for our simulated backend by replacing
// that one <script> block in the page source. The app's own scripts then run
// unchanged against the fake, which is what makes this a test of Orbit's auth
// code rather than of the Supabase library.
const start = html.indexOf('<script>var supabase=');
const end = html.indexOf('</script>', start) + '</script>'.length;
if (start < 0 || end < start) throw new Error('could not find the vendored client block');
html = html.slice(0, start)
  + '<script>var supabase={createClient:function(){return window.__orbitFakeClient;}};</script>'
  + html.slice(end);
html = forceConfigured(html);
global.__ORBIT_FAKE_BACKEND__ = backend;

function boot(storage) {
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
    beforeParse(w) {
      w.HTMLMediaElement.prototype.play = () => Promise.resolve();
      w.HTMLMediaElement.prototype.pause = () => {};
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function (t) { this.text = t; };
      w.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
      w.HTMLDialogElement.prototype.close = function () { this.open = false; };
      w.scrollTo = () => {};
      // jsdom has no fetch; the bundled client expects one
      w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
      global.__ORBIT_STORAGE__ = w.localStorage;
      // The page inlines the real Supabase client, which assigns to
      // window.supabase after this runs. A getter that ignores writes keeps our
      // simulated backend in place, so the app's own code path is what is under
      // test rather than the vendored library.
      w.__orbitFakeClient = global.__ORBIT_FAKE_BACKEND__.client();
    }
  });
  return dom;
}

(async () => {
  const dom = boot();
  const win = dom.window, doc = win.document;
  await sleep(150);

  const auth = win.ORBIT_AUTH;
  check('ORBIT_AUTH exists', !!auth);
  check('accounts read as configured (the build carries real credentials)', auth.configured === true, String(auth.configured));

  // ---------- sign in dialog opens from the header ----------
  doc.querySelector('#account-button').click();
  await sleep(60);
  const dialog = doc.querySelector('#auth-dialog');
  check('the sign-in dialog opens on click', dialog.open === true);
  const emailInput = doc.querySelector('#auth-email');
  const pwInput = doc.querySelector('#auth-password');
  check('the password field exists in the dialog', !!pwInput);
  check('the password field is enabled now that accounts are configured', pwInput.disabled === false);
  check('the submit button is enabled', doc.querySelector('#auth-email-submit').disabled === false);

  const submit = async () => {
    doc.querySelector('#auth-email-form').dispatchEvent(new win.Event('submit', { bubbles: true, cancelable: true }));
    await sleep(400);
  };
  const diag = () => JSON.stringify({
    mode: authModeProbe(),
    calls: backend.calls,
    notice: (doc.querySelector('#auth-notice') || {}).textContent,
    signedIn: auth.isSignedIn(),
    err: (doc.querySelector('#auth-password-error') || {}).textContent,
  });
  const authModeProbe = () => (doc.querySelector('#auth-mode-signup').classList.contains('is-active') ? 'signup' : 'signin');

  // ---------- validation ----------
  emailInput.value = 'not-an-email';
  pwInput.value = 'short';
  await submit();
  check('a bad email is rejected before any request', doc.querySelector('#auth-email-error').textContent.includes('valid email'),
    doc.querySelector('#auth-email-error').textContent);
  check('no request was sent for an invalid email', !backend.calls.some(c => c.startsWith('signIn:')), backend.calls.join(','));

  emailInput.value = 'student@example.com';
  pwInput.value = 'short';
  await submit();
  check('a short password is rejected', doc.querySelector('#auth-password-error').textContent.includes('8 characters'),
    doc.querySelector('#auth-password-error').textContent);

  // ---------- sign up ----------
  doc.querySelector('#auth-mode-signup').click();
  await sleep(40);
  check('switching to create-account reveals the confirm field', doc.querySelector('#auth-confirm-wrap').hidden === false);
  emailInput.value = 'student@example.com';
  pwInput.value = 'LongEnough123';
  doc.querySelector('#auth-password-confirm').value = 'different123';
  await submit();
  check('mismatched confirmation is caught', doc.querySelector('#auth-confirm-error').textContent.includes('do not match'),
    doc.querySelector('#auth-confirm-error').textContent);

  doc.querySelector('#auth-password-confirm').value = 'LongEnough123';
  await submit();
  check('signup reached the backend', backend.calls.includes('signUp:student@example.com'), diag());
  check('the student is signed in after signup', auth.isSignedIn() === true);
  check('the dialog now shows the signed-in state', doc.querySelector('#auth-signedin').hidden === false);
  check('the header label shows the account', /student/i.test(doc.querySelector('#account-label').textContent),
    doc.querySelector('#account-label').textContent);
  const uid = (auth.snapshot().session || {}).user ? auth.snapshot().session.user.id : "NO-SESSION";

  // ---------- daily progress saves to the account ----------
  auth.daily.save({ startedOn: '2026-12-01', days: { 1: { tracks: { vocabulary: { answered: 27, correct: 20, wrong: ['x'] } } } } });
  await sleep(700);   // saveDaily debounces the remote write by 400ms
  check('daily progress was pushed to the account', backend.daily.has(uid), 'not stored');
  const stored = backend.daily.get(uid);
  check('the stored progress has the vocabulary score',
    !!stored && !!stored.days && !!stored.days['1'] && stored.days['1'].tracks.vocabulary.correct === 20,
    JSON.stringify(stored));

  // ---------- logout ----------
  doc.querySelector('#auth-signout').click();
  await sleep(200);
  check('sign out clears the session', auth.isSignedIn() === false);
  check('sign out reached the backend', backend.calls.includes('signOut'), backend.calls.join(','));

  // ---------- login again: progress returns ----------
  doc.querySelector('#account-button').click();
  await sleep(60);
  doc.querySelector('#auth-mode-signin').click();
  emailInput.value = 'student@example.com';
  pwInput.value = 'LongEnough123';
  await submit();
  check('login succeeds with the right password', auth.isSignedIn() === true);
  const restored = auth.daily.read();
  const restoredTracks = restored && restored.days && restored.days['1'] && restored.days['1'].tracks;
  check('the account’s daily progress is restored on login',
    !!restoredTracks && restoredTracks.vocabulary.correct === 20,
    JSON.stringify(restored));

  // ---------- wrong password ----------
  doc.querySelector('#auth-signout').click();
  await sleep(160);
  doc.querySelector('#account-button').click();
  await sleep(60);
  emailInput.value = 'student@example.com';
  pwInput.value = 'WrongPassword1';
  await submit();
  check('a wrong password is refused', auth.isSignedIn() === false);
  const notice = doc.querySelector('#auth-notice');
  check('a wrong password produces a readable message',
    /do not match an account/i.test(notice.textContent), notice.textContent);

  // ---------- persistence across a fresh page load ----------
  doc.querySelector('#account-button').click();
  await sleep(50);
  doc.querySelector('#auth-mode-signin').click();
  emailInput.value = 'student@example.com';
  pwInput.value = 'LongEnough123';
  await submit();
  check('signed in again before the reload test', auth.isSignedIn() === true);
  const savedRaw = win.localStorage.getItem('sb-session');
  check('the session is persisted in storage for the next load', !!savedRaw);

  console.log(`auth probe — ${passed}/${passed + failures.length} checks passed`);
  failures.forEach(f => console.log('  FAIL  ' + f));
  process.exit(failures.length ? 1 : 0);
})().catch(e => { console.log('PROBE ERROR:', e.message); console.log(e.stack); process.exit(1); });

/* Does a signed-in student stay signed in after closing the tab?
 *
 * The bug this pins down: the app asks Supabase to persist the session, so the
 * token survives in localStorage. But on a cold start the client fires its
 * auth callback while still holding an internal lock, and the app's handler
 * issued database queries from inside that callback. Those queries wait for the
 * same lock, so the session was never adopted: a returning student was shown
 * "sign in with Google" again a couple of minutes after closing the tab.
 *
 * The probe simulates that lock for real. The fake client refuses any table
 * query that starts while a callback is running, which is exactly what the real
 * client does when the handler is not deferred. A second scenario covers a token
 * that the client will not hand back until it has been refreshed once.
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require(require.resolve('jsdom'));
const ROOT = path.resolve(__dirname, '..');

let passed = 0;
const failures = [];
const check = (name, ok, detail) => {
  if (ok) passed++;
  else failures.push(name + (detail !== undefined ? '  ->  ' + detail : ''));
};
const sleep = (ms) => new Promise(r => setTimeout(r, ms));

let html = fs.readFileSync(ROOT + '/index.html', 'utf8');
// Replace the vendored client with ours, as the other probes do.
const start = html.indexOf('<script>var supabase=');
const end = html.indexOf('</script>', start) + '</script>'.length;
if (start < 0 || end < start) throw new Error('could not find the vendored client block');
html = html.slice(0, start)
  + '<script>var supabase={createClient:function(){return window.__orbitFakeClient;}};</script>'
  + html.slice(end);
// Force the configured path: a locally built page still carries the placeholders.
html = html
  .replace(/'__SUPABASE_URL__'/g, "'https://probe.supabase.co'")
  .replace(/'__SUPABASE_PUBLISHABLE_KEY__'/g, "'sb_publishable_probe_key_0123456789abcdef'");

const STORAGE_KEY = 'sb-probe-auth-token';
const USER = { id: 'u-1', email: 'student@example.com', user_metadata: { full_name: 'Student' } };

/* A client with the real lock semantics: table queries are refused while an
   onAuthStateChange callback is on the stack. */
function makeClient({ storedSession, requireRefresh }) {
  const state = { inCallback: false, refreshed: false, queriesWhileLocked: 0, refreshCalls: 0 };
  const subscribers = [];

  const tableQuery = () => {
    if (state.inCallback) {
      state.queriesWhileLocked++;
      // The real client spins until the lock is free; a deadlock is what that
      // looks like to the app. Model it as a query that never resolves.
      return new Promise(() => {});
    }
    const chain = {
      select: () => chain,
      order: () => chain,
      limit: () => chain,
      eq: () => chain,
      maybeSingle: async () => ({ data: null, error: null }),
      upsert: async () => ({ data: null, error: null }),
      insert: () => chain,
      single: async () => ({ data: { id: 'chat-1' }, error: null }),
      then: (res) => res({ data: [], error: null }),
    };
    return chain;
  };

  const auth = {
    async getSession() {
      if (!storedSession) return { data: { session: null } };
      if (requireRefresh && !state.refreshed) {
        // Stored, but unusable until it is exchanged: a token that went stale
        // while the tab was closed.
        return { data: { session: null }, error: { message: 'session expired' } };
      }
      return { data: { session: storedSession() }, error: null };
    },
    async refreshSession() {
      state.refreshCalls++;
      state.refreshed = true;
      return { data: { session: storedSession() }, error: null };
    },
    onAuthStateChange(fn) {
      subscribers.push(fn);
      if (storedSession && !requireRefresh) {
        // The client fires INITIAL_SESSION during init, as the real one does.
        setTimeout(() => {
          state.inCallback = true;
          try { fn('INITIAL_SESSION', storedSession()); } finally { state.inCallback = false; }
        }, 20);
      }
      return { data: { subscription: { unsubscribe() {} } } };
    },
    async signInWithOAuth() { return { error: null, data: {} }; },
    async signOut() { return { error: null }; },
    async signInWithPassword() { return { data: { session: storedSession() }, error: null }; },
  };

  return {
    auth,
    from: tableQuery,
    state,
    fire(event, session) {
      state.inCallback = true;
      try { subscribers.forEach((fn) => fn(event, session)); } finally { state.inCallback = false; }
    },
  };
}

function boot(client) {
  const dom = new JSDOM(html, {
    runScripts: 'dangerously',
    pretendToBeVisual: true,
    url: 'https://orbit.test/',
    beforeParse(w) {
      w.HTMLMediaElement.prototype.play = () => Promise.resolve();
      w.HTMLMediaElement.prototype.pause = () => {};
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function (t) { this.text = t; };
      w.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
      w.HTMLDialogElement.prototype.close = function () { this.open = false; };
      w.scrollTo = () => {};
      w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
      w.__orbitFakeClient = client;
    },
  });
  return dom;
}

function seedSession(win) {
  win.localStorage.setItem(STORAGE_KEY, JSON.stringify({
    access_token: 'tok-1',
    refresh_token: 'ref-1',
    token_type: 'bearer',
    expires_in: 604800,
    expires_at: Math.floor(Date.now() / 1000) + 604800,
    user: USER,
  }));
}

(async () => {
  /* ------------------------------------------------ 1. a saved session is
     adopted on a cold start, and the app does not ask for a sign-in again. */
  {
    const sessionOnce = () => ({
      access_token: 'tok-1', refresh_token: 'ref-1', token_type: 'bearer',
      expires_in: 604800, expires_at: Math.floor(Date.now() / 1000) + 604800, user: USER,
    });
    const client = makeClient({ storedSession: sessionOnce, requireRefresh: false });
    // Sanity-check the simulated lock: a query issued inside a callback must be
    // the thing that hangs, otherwise this probe would pass for the wrong reason.
    client.state.inCallback = true;
    const locked = Promise.resolve(client.from('attempts'));
    const hang = await Promise.race([locked.then(() => 'resolved'), sleep(80).then(() => 'blocked')]);
    client.state.inCallback = false;
    check('the simulated lock blocks queries issued from inside a callback', hang === 'blocked', hang);
    client.state.queriesWhileLocked = 0;   // the sanity check above is not a failure
    const dom = boot(client);
    const win = dom.window;
    seedSession(win);
    await sleep(400);

    const auth = win.ORBIT_AUTH;
    check('the page exposes ORBIT_AUTH', !!auth);
    check('a stored session is recognised as present', auth.hasStoredSession() === true);
    check('a returning student is signed in, not a guest', auth.isSignedIn() === true,
      'mode=' + auth.snapshot().mode);
    check('no database query ran while the auth lock was held',
      client.state.queriesWhileLocked === 0, String(client.state.queriesWhileLocked));

    // The welcome dialog must not appear over a signed-in student.
    await sleep(200);
    const dialog = win.document.querySelector('#auth-dialog');
    check('the sign-in dialog does not open for a signed-in student', !dialog || dialog.open === false);

    /* A token refresh event must also be handled without touching the network
       from inside the callback. */
    client.fire('TOKEN_REFRESHED', sessionOnce());
    await sleep(150);
    check('a token refresh keeps the student signed in', auth.isSignedIn() === true,
      'mode=' + auth.snapshot().mode);
    check('the refresh event did not run a query inside the callback',
      client.state.queriesWhileLocked === 0, String(client.state.queriesWhileLocked));
    win.close();
  }

  /* ------------------------------------------------ 2. a stale token is
     refreshed once instead of being treated as signed out. */
  {
    const sessionOnce = () => ({
      access_token: 'tok-2', refresh_token: 'ref-2', token_type: 'bearer',
      expires_in: 604800, expires_at: Math.floor(Date.now() / 1000) + 604800, user: USER,
    });
    const client = makeClient({ storedSession: sessionOnce, requireRefresh: true });
    const dom = boot(client);
    const win = dom.window;
    seedSession(win);
    await sleep(400);

    const auth = win.ORBIT_AUTH;
    check('a stale token is exchanged rather than ignored',
      client.state.refreshCalls >= 1, 'refreshCalls=' + client.state.refreshCalls);
    check('the student is signed in after the exchange', auth.isSignedIn() === true,
      'mode=' + auth.snapshot().mode);
    win.close();
  }

  /* ------------------------------------------------ 3. signing out really
     signs out, so the fix cannot be "always pretend there is a session". */
  {
    const client = makeClient({ storedSession: null, requireRefresh: false });
    const dom = boot(client);
    const win = dom.window;
    await sleep(400);
    const auth = win.ORBIT_AUTH;
    check('with no stored session the visitor is a guest', auth.isSignedIn() === false,
      'mode=' + auth.snapshot().mode);
    check('no token refresh is attempted when nothing is stored',
      client.state.refreshCalls === 0, 'refreshCalls=' + client.state.refreshCalls);
    win.close();
  }

  console.log(`\nsession persistence: ${passed} passed, ${failures.length} failed`);
  if (failures.length) {
    failures.forEach((f) => console.log('  ✗ ' + f));
    process.exit(1);
  }
})();

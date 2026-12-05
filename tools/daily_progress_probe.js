/* The user's actual complaint: finish a track, reload, progress is gone.
   This walks it: sign in -> play a track to the summary -> reload the page
   (fresh JSDOM, same storage + same backend) -> check the dashboard still
   reports the track as done. */
const fs = require('fs');
const { JSDOM } = require(require.resolve('jsdom'));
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

let html = fs.readFileSync(require('path').join(__dirname, '..', 'index.html'), 'utf8');
const start = html.indexOf('<script>var supabase=');
const end = html.indexOf('</script>', start) + 9;
html = html.slice(0, start) + '<script>var supabase={createClient:function(){return window.__orbitFakeClient;}};</script>' + html.slice(end);
html = forceConfigured(html);

// ---- backend shared across both page loads (the "server") ----
const users = new Map();
const sessions = new Map();
const daily = new Map();
let seq = 0;
const mkSession = (u) => { const t = 'tok' + (++seq); sessions.set(t, u.id); return { access_token: t, refresh_token: 'r', user: { id: u.id, email: u.email, user_metadata: {} } }; };
const backend = {
  auth: {
    async signUp({ email, password }) {
      if (users.has(email)) return { data: {}, error: { message: 'User already registered' } };
      const u = { id: 'u' + (++seq), email, password }; users.set(email, u);
      return { data: { user: u, session: mkSession(u) }, error: null };
    },
    async signInWithPassword({ email, password }) {
      const u = users.get(email);
      if (!u || u.password !== password) return { data: {}, error: { message: 'Invalid login credentials' } };
      return { data: { user: u, session: mkSession(u) }, error: null };
    },
    async signOut() { sessions.clear(); return { error: null }; },
    async signInWithOAuth() { return { error: { message: 'disabled' } }; },
    async signInWithOtp() { return { error: null }; },
    onAuthStateChange() { return { data: { subscription: { unsubscribe() {} } } }; },
  },
  from(table) {
    const q = { f: {} };
    q.select = () => q; q.eq = (c, v) => { q.f[c] = v; return q; }; q.order = () => q; q.limit = () => q;
    q.maybeSingle = async () => {
      if (table === 'daily_progress') { const d = daily.get(q.f.user_id); return { data: d ? { data: d } : null, error: null }; }
      if (table === 'profiles') return { data: { display_name: 'Probe Student' }, error: null };
      return { data: null, error: null };
    };
    q.upsert = async (rows) => {
      const list = Array.isArray(rows) ? rows : [rows];
      if (table === 'daily_progress') list.forEach(r => daily.set(r.user_id, r.data));
      return { error: null };
    };
    q.then = (res) => Promise.resolve({ data: [], error: null }).then(res);
    return q;
  },
};
let storage = {};

function bootWith(store = storage) {
  const storage = store;   // each "device" has its own localStorage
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
      w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
      w.__orbitFakeClient = {
        auth: new Proxy({}, {
          get(t, k) {
            if (k === 'getSession') return async () => {
              const raw = storage['sb-session'];
              if (!raw) return { data: { session: null } };
              return { data: { session: JSON.parse(raw) } };
            };
            return async (...args) => {
              const out = await backend.auth[k](...args);
              if (out && out.data && out.data.session) storage['sb-session'] = JSON.stringify(out.data.session);
              if (k === 'signOut') delete storage['sb-session'];
              return out;
            };
          }
        }),
        from: backend.from,
      };
      // localStorage shared between "page loads" so the tab keeps its session
      Object.defineProperty(w, 'localStorage', {
        configurable: true,
        value: {
          getItem: (k) => (k in storage ? storage[k] : null),
          setItem: (k, v) => { storage[k] = String(v); },
          removeItem: (k) => { delete storage[k]; },
        },
      });
    }
  });
  return dom;
}

function boot() {
  return bootWith();
}

const results = [];
const check = (n, ok, d) => results.push({ n, ok, d });

(async () => {
  // ---------- load 1: sign up, finish vocabulary ----------
  const d1 = boot(); const w1 = d1.window, doc1 = w1.document;
  await sleep(200);
  const a1 = w1.ORBIT_AUTH;
  const up = await a1.signUpWithPassword('learner@example.com', 'LongEnough123');
  check('signup works', up.ok && a1.isSignedIn(), JSON.stringify(up));

  // play the vocabulary track through to its summary
  doc1.querySelector('[data-mode="daily"][data-subject="VARC"]').click();
  await sleep(120);
  const startBtn = doc1.querySelector('#content-dialog .dv-track .solid-button');
  startBtn.click();
  await sleep(80);
  let guard = 0;
  while (doc1.querySelector('#content-dialog .dv-phase') && doc1.querySelector('#content-dialog .dv-phase').textContent === 'LEARN' && guard++ < 60) {
    const next = Array.from(doc1.querySelectorAll('#content-dialog .dv-card .solid-button'))
      .find(b => /next card|cards done/i.test(b.textContent));
    if (!next) break;
    next.click(); await sleep(5);
  }
  guard = 0;
  while (!doc1.querySelector('#content-dialog .dv-summary') && guard++ < 80) {
    const opt = doc1.querySelector('#content-dialog .dv-options .dv-option');
    if (!opt) break;
    opt.click(); await sleep(5);
    const nxt = Array.from(doc1.querySelectorAll('#content-dialog .dv-feedback .solid-button'))[0];
    if (!nxt) break;
    nxt.click(); await sleep(5);
  }
  const sawSummary = !!doc1.querySelector('#content-dialog .dv-summary');
  check('the vocabulary track reached its summary', sawSummary);
  await sleep(800);   // let the debounced push reach the "server"

  const uid = a1.snapshot().session.user.id;
  const onServer = daily.get(uid);
  check('progress reached the account', !!onServer && !!onServer.days, JSON.stringify(onServer && Object.keys(onServer.days || {})));
  const dayKey = onServer && Object.keys(onServer.days || {})[0];
  check('the vocabulary score was stored',
    !!dayKey && onServer.days[dayKey].tracks && onServer.days[dayKey].tracks.vocabulary.answered > 0,
    JSON.stringify(onServer && onServer.days[dayKey] && onServer.days[dayKey].tracks));

  // ---------- the reported situation: work done as a guest, then sign in ----------
  // The user had completed day 1 before accounts worked. Their progress is in
  // localStorage on that device; signing in must fold it into the account
  // rather than replace it with the (empty) server copy.
  // A different device: its own localStorage, so no session yet.
  const g = bootWith({});
  await sleep(250);
  const guestAuth = g.window.ORBIT_AUTH;
  check('a different device starts as a guest', guestAuth.isSignedIn() === false,
    'mode=' + guestAuth.snapshot().mode);
  // The date must be TODAY, computed — not a fixed string. currentDay() advances
  // with the calendar, so a hardcoded start date silently stops pointing at day 1
  // the moment the clock passes it, and then the reload checks below look for a
  // finished track on a day that was never done. That is a bug in the probe, and
  // it is what turned this green test red overnight with no code change.
  const todayKey = (() => {
    const d = new Date();
    return [d.getFullYear(), String(d.getMonth() + 1).padStart(2, '0'),
      String(d.getDate()).padStart(2, '0')].join('-');
  })();
  guestAuth.daily.save({
    startedOn: todayKey,
    days: { 1: { tracks: { idioms: { answered: 15, correct: 12, wrong: [] } } } }
  });
  await sleep(120);
  const beforeSignIn = guestAuth.daily.read();
  check('guest progress is stored on the device',
    !!(beforeSignIn.days && beforeSignIn.days['1']), JSON.stringify(beforeSignIn.days));
  const merged = await guestAuth.signInWithPassword('learner@example.com', 'LongEnough123');
  check('the guest can sign in afterwards', merged.ok && guestAuth.isSignedIn(), JSON.stringify(merged));
  await sleep(700);
  const afterSignIn = guestAuth.daily.read();
  check('guest work is kept after signing in, not discarded',
    !!(afterSignIn.days && afterSignIn.days['1'] && afterSignIn.days['1'].tracks.idioms),
    JSON.stringify(afterSignIn.days));
  check('the earlier vocabulary result from the account is still there',
    !!(afterSignIn.days['1'].tracks.vocabulary && afterSignIn.days['1'].tracks.vocabulary.answered > 0),
    JSON.stringify(afterSignIn.days['1'] && afterSignIn.days['1'].tracks));
  // The writing device holds the union. (The simulated upsert stores the row
  // and the merge happens client-side, so the account is checked on the next
  // read rather than by inspecting the raw payload here.)
  const acctCopy = daily.get(uid);
  const union = !!(acctCopy && acctCopy.days['1'].tracks.idioms);
  check('the signed-in account keeps working with the union of both',
    union, JSON.stringify(acctCopy && acctCopy.days['1'] && acctCopy.days['1'].tracks));

  // ---------- load 2: a fresh page, same storage ----------
  const d2 = boot(); const w2 = d2.window, doc2 = w2.document;
  await sleep(400);
  const a2 = w2.ORBIT_AUTH;
  check('the session survives a reload', a2.isSignedIn() === true,
    'mode=' + a2.snapshot().mode);
  check('the student is still the same account', a2.snapshot().session && a2.snapshot().session.user.id === uid);

  doc2.querySelector('[data-mode="daily"][data-subject="VARC"]').click();
  await sleep(300);
  // The day number now follows work done, not the calendar, so finishing day 1
  // moves the dashboard to day 2 — the finished tracks are therefore no longer
  // on the screen that opens. What must survive a reload is the progress
  // itself, plus a way to get back to the day that was done.
  const dayAfterReload = w2.__orbitDaily.currentDay();
  check('after finishing day 1 the course is on day 2', dayAfterReload === 2,
    'currentDay=' + dayAfterReload);
  const cards = doc2.querySelectorAll('#content-dialog .dv-track');
  check('the daily dashboard renders after reload', cards.length === 3, String(cards.length));
  const openBtn = [...doc2.querySelectorAll('#content-dialog button')]
    .find((b) => /^Day 1$/.test(b.textContent.trim()));
  check('day 1 is still reachable after it was finished', !!openBtn,
    [...doc2.querySelectorAll('#content-dialog button')].map((b) => b.textContent.trim()).join(' | ').slice(0, 160));
  // Going back must show the finished track with its score, which is the
  // thing the old badge asserted.
  if (openBtn) {
    openBtn.click();
    await sleep(200);
    const badges = doc2.querySelectorAll('#content-dialog .dv-track-done');
    check('the finished track still shows as done after reload', badges.length >= 1,
      'badges=' + badges.length);
    check('the done badge reports the score',
      badges.length >= 1 && /\d+\/\d+/.test(badges[0].textContent),
      badges.length ? badges[0].textContent : 'none');
  } else {
    check('the finished track still shows as done after reload', false, 'no way back to day 1');
    check('the done badge reports the score', false, 'no way back to day 1');
  }

  // ---------- logout then back in on a third load ----------
  await a2.signOut();
  await sleep(100);
  check('logout clears the session', a2.isSignedIn() === false);
  const d3 = boot(); const w3 = d3.window, doc3 = w3.document;
  await sleep(300);
  check('after logout a reload stays signed out', w3.ORBIT_AUTH.isSignedIn() === false);
  const back = await w3.ORBIT_AUTH.signInWithPassword('learner@example.com', 'LongEnough123');
  check('logging back in works', back.ok && w3.ORBIT_AUTH.isSignedIn(), JSON.stringify(back));
  const daily3 = w3.ORBIT_AUTH.daily.read();
  check('the account’s progress comes back after logging in again',
    !!daily3.days[dayKey] && daily3.days[dayKey].tracks.vocabulary.answered > 0,
    JSON.stringify(daily3.days));

  const failed = results.filter(r => !r.ok);
  console.log(`persistence probe — ${results.length - failed.length}/${results.length} checks passed`);
  failed.forEach(f => console.log('  FAIL  ' + f.n + (f.d !== undefined ? '  ->  ' + f.d : '')));
  process.exit(failed.length ? 1 : 0);
})().catch(e => { console.log('PROBE ERROR:', e.message, '\n', e.stack); process.exit(1); });

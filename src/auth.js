/* ============================================================================
   Orbit — accounts, sessions and progress sync.

   Design notes that matter:

   * The app is still ONE static file. The Supabase client is embedded at build
     time, so nothing is fetched from a CDN and the page keeps working offline
     for anyone who never signs in.

   * Only a PUBLISHABLE (anon) key is ever present in this file. It is designed
     to be public. Every table is protected by Row Level Security, so the key
     alone grants no access to anybody's data. A service-role key must never
     appear here.

   * Signed-out visitors are "guests". Their progress lives in localStorage
     under a separate namespace and is deliberately capped (see GUEST_LIMITS).
     When they sign in, local rows are merged into the account rather than
     discarded.
   ========================================================================== */
(() => {
  'use strict';

  /* ---------------------------------------------------------------------
     Configuration.
     Filled in by build.py from the environment when the values are present;
     the placeholders below keep the app fully functional (as a local-only
     tracker) when no backend is configured.
     --------------------------------------------------------------------- */
  const SUPABASE_URL = '__SUPABASE_URL__';
  const SUPABASE_KEY = '__SUPABASE_PUBLISHABLE_KEY__';

  const configured = /^https:\/\/[a-z0-9]+\.supabase\.co$/.test(SUPABASE_URL) && SUPABASE_KEY.length > 20;

  /* What a guest may do before being asked to sign in.
     Zero: a guest may browse the whole site — lessons, topic lists, charts,
     study sheets — but any attempt that produces a score requires an account.
     Nothing is recorded for a guest, so nothing can be lost by signing in. */
  const GUEST_LIMITS = Object.freeze({ mocks: 0, practiceSets: 0, history: 0 });

  /* How many full papers the library holds. Read from the data the page ships,
     so a paper added tomorrow changes this sentence with no edit here. */
  function allPapers() {
    const data = window.ORBIT_MOCK_DATA;
    const papers = (data && data.papers) || [];
    return papers.length ? 'all ' + papers.length + ' papers' : 'every mock paper';
  }

  const LOCAL_PREFIX = 'orbit.';        // existing app keys (examDate, strategy…)
  const GUEST_PREFIX = 'orbit.guest.';  // guest-only progress
  const USER_PREFIX = 'orbit.user.';    // last signed-in snapshot for offline

  const store = {
    get(key, fallback = null) {
      try {
        const raw = localStorage.getItem(key);
        return raw === null ? fallback : raw;
      } catch { return fallback; }
    },
    set(key, value) {
      try { localStorage.setItem(key, value); return true; } catch { return false; }
    },
    remove(key) { try { localStorage.removeItem(key); } catch {} },
    json(key, fallback) {
      try {
        const raw = localStorage.getItem(key);
        return raw === null ? fallback : JSON.parse(raw);
      } catch { return fallback; }
    }
  };

  /* ---------------------------------------------------------------------
     Progress model — deliberately the same shape locally and remotely, so a
     merge is a union rather than a translation.
       { id, kind: 'mock'|'practice', refId, title, area, correct, total,
         score, maxScore, accuracy, seconds, finishedAt }
     --------------------------------------------------------------------- */

  function readList(key) {
    const list = store.json(key, []);
    return Array.isArray(list) ? list : [];
  }

  function writeList(key, list) {
    // Newest first, bounded so localStorage cannot grow without limit.
    const trimmed = list
      .sort((a, b) => (b.finishedAt || 0) - (a.finishedAt || 0))
      .slice(0, 200);
    store.set(key, JSON.stringify(trimmed));
    return trimmed;
  }

  function guestKey() { return GUEST_PREFIX + 'attempts'; }
  function userKey(userId) { return USER_PREFIX + userId + '.attempts'; }

  /* Daily VARC is a different shape of progress from a finished attempt: it is
     the day the student is on, and what they scored in each of the three
     tracks. It is synced as one JSON document rather than a row per event,
     because it is only ever read and written as a whole. */
  const DAILY_KEY = 'orbit.daily.varc';
  function userDailyKey(userId) { return USER_PREFIX + userId + '.daily'; }

  /* ---------------------------------------------------------------------
     Supabase client — created lazily, only when configured and only once.
     --------------------------------------------------------------------- */
  let client = null;
  function sb() {
    if (!configured) return null;
    if (client) return client;
    if (typeof window.supabase === 'undefined' || !window.supabase.createClient) return null;
    client = window.supabase.createClient(SUPABASE_URL, SUPABASE_KEY, {
      auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true, flowType: 'pkce' }
    });
    return client;
  }

  const state = {
    ready: false,
    configured,
    session: null,
    profile: null,
    mode: 'guest',           // 'guest' | 'user'
    attempts: [],
    lastError: ''
  };

  const listeners = new Set();
  function emit() { listeners.forEach(fn => { try { fn(snapshot()); } catch {} }); }
  function subscribe(fn) { listeners.add(fn); return () => listeners.delete(fn); }

  /* True once the browser holds a stored session, even before it has been
     validated. The welcome prompt and the sign-in dialog must not open while
     this is true: asking a signed-in student to sign in is how they end up
     creating a second, empty account. */
  function hasStoredSession() {
    try {
      for (let i = 0; i < window.localStorage.length; i++) {
        const key = window.localStorage.key(i) || '';
        if (key === 'orbit.session' || key.endsWith('.auth-token') || /^sb-.*-auth-token$/.test(key)) {
          const raw = window.localStorage.getItem(key) || '';
          if (raw && raw.length > 10) return true;
        }
      }
    } catch { /* storage blocked: treat as no session */ }
    return false;
  }

  function snapshot() {
    return {
      ready: state.ready,
      configured: state.configured,
      mode: state.mode,
      session: state.session,
      profile: state.profile,
      attempts: state.attempts.slice(),
      limits: state.mode === 'guest' ? GUEST_LIMITS : null,
      /* True while this browser still holds a saved session. A guest mode with
         a stored session means the token exists but has not been read yet (or
         could not be refreshed), which is a different situation from being
         signed out, and the UI says so rather than repeating "sign in". */
      storedSession: hasStoredSession(),
      lastError: state.lastError
    };
  }

  /* ---------------------------------------------------------------------
     Identity helpers
     --------------------------------------------------------------------- */
  function displayName(session, profile) {
    if (profile && profile.display_name) return profile.display_name;
    const u = session && session.user;
    if (!u) return 'Guest';
    const meta = u.user_metadata || {};
    return meta.full_name || meta.name || meta.user_name || (u.email ? u.email.split('@')[0] : 'You');
  }

  function avatarUrl(session) {
    const meta = (session && session.user && session.user.user_metadata) || {};
    return meta.avatar_url || meta.picture || '';
  }

  function shortLabel(name) {
    const clean = String(name || '').trim();
    if (!clean) return '?';
    return clean.slice(0, 1).toUpperCase();
  }

  const BLOCKED_DISPLAY_WORDS = Object.freeze([
    'asshole', 'bastard', 'bitch', 'bullshit', 'cocksucker', 'cunt', 'dickhead',
    'faggot', 'fuck', 'fucking', 'motherfucker', 'nigga', 'nigger', 'piss',
    'pussy', 'shit', 'slut', 'stfu', 'whore', 'wanker',
    'चूतिया', 'भोसड़ी', 'भोसड़ीके', 'मादरचोद', 'बहनचोद', 'हरामी', 'लंड', 'गांड'
  ]);

  function validateDisplayName(value) {
    const name = String(value == null ? '' : value).trim().replace(/\s+/g, ' ');
    const length = Array.from(name).length;
    if (length < 2 || length > 32) {
      return { ok: false, error: 'Use a display name between 2 and 32 characters.' };
    }
    if (!/^[\p{L}\p{N}][\p{L}\p{M}\p{N} .'’_-]{1,31}$/u.test(name)) {
      return { ok: false, error: 'Use letters, numbers, spaces, apostrophes, periods, underscores or hyphens.' };
    }
    const folded = name.normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase();
    const containsBlockedWord = BLOCKED_DISPLAY_WORDS.some(word => {
      const normalizedWord = word.normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase();
      const spaced = normalizedWord.split('').join('[\\s._-]*');
      const separated = normalizedWord.split('').join('[\\s._-]+');
      return new RegExp('(^|[^\\p{L}\\p{N}])' + spaced + '($|[^\\p{L}\\p{N}])', 'u').test(folded)
        || new RegExp(separated, 'u').test(folded);
    });
    if (containsBlockedWord) {
      return { ok: false, error: 'Please choose a respectful display name.' };
    }
    return { ok: true, value: name };
  }

  /* ---------------------------------------------------------------------
     Remote progress
     --------------------------------------------------------------------- */
  async function pullRemote() {
    const db = sb();
    if (!db || !state.session) return [];
    const { data, error } = await db
      .from('attempts')
      .select('client_id,kind,ref_id,title,area,correct,total,score,max_score,accuracy,seconds,finished_at')
      .order('finished_at', { ascending: false })
      .limit(400);
    if (error) { state.lastError = error.message; return []; }
    return (data || []).map(row => ({
      id: row.client_id,
      kind: row.kind,
      refId: row.ref_id,
      title: row.title,
      area: row.area,
      correct: row.correct,
      total: row.total,
      score: Number(row.score),
      maxScore: Number(row.max_score),
      accuracy: row.accuracy,
      seconds: row.seconds,
      finishedAt: new Date(row.finished_at).getTime()
    }));
  }

  function toRow(attempt, userId) {
    return {
      user_id: userId,
      client_id: attempt.id,
      kind: attempt.kind,
      ref_id: attempt.refId,
      title: attempt.title || '',
      area: attempt.area || '',
      correct: attempt.correct | 0,
      total: attempt.total | 0,
      score: Number(attempt.score) || 0,
      max_score: Number(attempt.maxScore) || 0,
      accuracy: attempt.accuracy | 0,
      seconds: attempt.seconds | 0,
      finished_at: new Date(attempt.finishedAt || Date.now()).toISOString()
    };
  }

  /* Uploads every local attempt not yet stored remotely. Safe to call often:
     client_id is unique per user, so a repeat is ignored rather than doubled. */
  async function pushRemote(list) {
    const db = sb();
    if (!db || !state.session || !list.length) return false;
    const userId = state.session.user.id;
    const rows = list.map(a => toRow(a, userId));
    const { error } = await db.from('attempts').upsert(rows, { onConflict: 'user_id,client_id', ignoreDuplicates: true });
    if (error) { state.lastError = error.message; return false; }
    return true;
  }

  /* ---------------------------------------------------------------------
     Daily VARC progress, synced to the account.

     Shape: { startedOn, days: { "1": { tracks: { vocabulary: {...}, ... } } } }
     Local and remote hold the same shape, so merging is a union: per day and
     per track, the better score wins and the earliest start date is kept. That
     way signing in on a second device cannot wipe a higher score earned on the
     first, and a guest's work is folded in rather than thrown away.
     --------------------------------------------------------------------- */

  function readDaily() {
    const value = store.json(DAILY_KEY, null);
    if (value && typeof value === 'object') {
      value.days = value.days || {};
      return value;
    }
    return { startedOn: null, days: {} };
  }

  function writeDaily(value) {
    store.set(DAILY_KEY, JSON.stringify(value));
    return value;
  }

  function betterTrack(a, b) {
    if (!a) return b;
    if (!b) return a;
    const aScore = (a.correct || 0) / Math.max(1, a.answered || 0);
    const bScore = (b.correct || 0) / Math.max(1, b.answered || 0);
    const winner = bScore > aScore ? b : a;
    const loser = winner === a ? b : a;
    return {
      ...winner,
      answered: Math.max(a.answered || 0, b.answered || 0),
      correct: Math.max(a.correct || 0, b.correct || 0),
      wrong: [...new Set([...(loser.wrong || []), ...(winner.wrong || [])])].slice(-40)
    };
  }

  function mergeDaily(local, remote) {
    const out = { startedOn: null, days: {} };
    const starts = [local && local.startedOn, remote && remote.startedOn].filter(Boolean).sort();
    out.startedOn = starts[0] || null;
    const days = [local && local.days, remote && remote.days].filter(Boolean);
    for (const set of days) {
      for (const [day, record] of Object.entries(set || {})) {
        const target = out.days[day] || { tracks: {} };
        target.tracks = target.tracks || {};
        for (const [track, value] of Object.entries((record && record.tracks) || {})) {
          target.tracks[track] = betterTrack(target.tracks[track], value);
        }
        target.answered = Object.values(target.tracks).reduce((n, t) => n + (t.answered || 0), 0);
        target.correct = Object.values(target.tracks).reduce((n, t) => n + (t.correct || 0), 0);
        target.taught = Object.keys(target.tracks).length > 0;
        out.days[day] = target;
      }
    }
    return out;
  }

  async function pullDaily() {
    const db = sb();
    if (!db || !state.session) return null;
    const { data, error } = await db
      .from('daily_progress')
      .select('data,updated_at')
      .eq('user_id', state.session.user.id)
      .maybeSingle();
    if (error) { state.lastError = error.message; return null; }
    return data && data.data ? data.data : null;
  }

  async function pushDaily(value) {
    const db = sb();
    if (!db || !state.session) return false;
    const { error } = await db
      .from('daily_progress')
      .upsert({
        user_id: state.session.user.id,
        data: value,
        updated_at: new Date().toISOString()
      }, { onConflict: 'user_id' });
    if (error) { state.lastError = error.message; return false; }
    return true;
  }

  /* Called by the Daily VARC module whenever it changes its own state. Local
     write happens immediately so the app never blocks on the network; the
     remote write follows and is safe to repeat. */
  let pushTimer = null;
  function saveDaily(value) {
    writeDaily(value);
    if (!isSignedIn()) return Promise.resolve(false);
    clearTimeout(pushTimer);
    return new Promise(resolve => {
      pushTimer = setTimeout(async () => {
        const ok = await pushDaily(value);
        resolve(ok);
        emit();
      }, 400);
    });
  }

  function mergeById(...lists) {
    const seen = new Map();
    for (const list of lists) {
      for (const item of list || []) {
        if (!item || !item.id) continue;
        if (!seen.has(item.id)) seen.set(item.id, item);
      }
    }
    return [...seen.values()].sort((a, b) => (b.finishedAt || 0) - (a.finishedAt || 0));
  }

  /* ---------------------------------------------------------------------
     Public API used by app code
     --------------------------------------------------------------------- */

  function isSignedIn() { return state.mode === 'user' && !!state.session; }

  function localAttempts() {
    if (isSignedIn()) return readList(userKey(state.session.user.id));
    return readList(guestKey());
  }

  function setAttempts(list) {
    state.attempts = list;
    if (isSignedIn()) writeList(userKey(state.session.user.id), list);
    else writeList(guestKey(), list);
    emit();
  }

  /* Guest allowances. Returns { allowed, used, limit, reason }. */
  function canStart(kind, refId) {
    if (isSignedIn()) return { allowed: true, used: 0, limit: Infinity, reason: '' };
    const attempts = readList(guestKey());
    if (kind === 'mock') {
      const used = new Set(attempts.filter(a => a.kind === 'mock').map(a => a.refId)).size;
      if (used < GUEST_LIMITS.mocks) return { allowed: true, used, limit: GUEST_LIMITS.mocks, reason: '' };
      return {
        allowed: false, used, limit: GUEST_LIMITS.mocks,
        // The count is read from the library, not typed: this said "all 14
        // papers" while the Mock shelf held 35, and a student who has just hit
        // the limit is the least tolerant reader of a wrong number.
        reason: 'Sign in first to sit a mock paper. A free account keeps every score and unlocks '
          + allPapers() + '.'
      };
    }
    const used = new Set(attempts.filter(a => a.kind === 'practice').map(a => a.refId)).size;
    if (used < GUEST_LIMITS.practiceSets) return { allowed: true, used, limit: GUEST_LIMITS.practiceSets, reason: '' };
    return {
      allowed: false, used, limit: GUEST_LIMITS.practiceSets,
      reason: 'Sign in first to practise. A free account saves your answers and unlocks every set.'
    };
  }

  /* Records one finished attempt locally and (when signed in) remotely. */
  async function recordAttempt(attempt) {
    const entry = {
      id: attempt.id || (Date.now().toString(36) + Math.random().toString(36).slice(2, 8)),
      kind: attempt.kind,
      refId: attempt.refId,
      title: attempt.title || '',
      area: attempt.area || '',
      correct: attempt.correct | 0,
      total: attempt.total | 0,
      score: Number(attempt.score) || 0,
      maxScore: Number(attempt.maxScore) || 0,
      accuracy: attempt.accuracy | 0,
      seconds: attempt.seconds | 0,
      finishedAt: attempt.finishedAt || Date.now()
    };
    const list = mergeById([entry], localAttempts());
    setAttempts(list);
    if (isSignedIn()) pushRemote([entry]);
    return entry;
  }

  async function signInWithProvider(provider) {
    const db = sb();
    if (!db) { state.lastError = 'Accounts are not configured yet.'; return { ok: false, error: state.lastError }; }
    const redirectTo = window.location.origin + window.location.pathname;
    let error = null;
    try {
      ({ error } = await db.auth.signInWithOAuth({
        provider,
        options: { redirectTo, queryParams: provider === 'google' ? { prompt: 'select_account' } : undefined }
      }));
    } catch (thrown) {
      // A network failure used to escape as an unhandled rejection, leaving the
      // button stuck on "Opening…" with no message.
      error = { message: (thrown && thrown.message) || 'Could not reach the sign-in provider.' };
    }
    if (error) {
      const message = friendlyAuthError(error.message);
      // "not enabled" is a fact about the project, worth remembering. A wrong
      // password or a closed popup is not.
      const off = /not enabled|unsupported provider/i.test(error.message || '');
      if (off) providerState[provider] = { available: false, error: message };
      state.lastError = message;
      emit();
      return { ok: false, error: message, unavailable: off };
    }
    delete providerState[provider];
    return { ok: true };  // browser navigates away
  }

  /* What the dialog should show for a provider: null while unknown. */
  function providerStatus(provider) {
    readOAuthReturn();
    const known = providerState[provider];
    if (known) return known;
    if (pendingOAuthError) {
      const message = friendlyAuthError(pendingOAuthError);
      // Do not pin the failure on a specific button: the error does not say
      // which provider was used, only that it failed.
      return { available: null, error: message };
    }
    return null;
  }

  /* ---------------------------------------------------------------------
     Returning from a password-reset email.

     Supabase puts a recovery marker in the URL (a `type=recovery` hash, a
     `code`, or a `?code=` token exchange). Detect it, remember it, and the
     dialog can ask for a new password. Without this the reset link signed the
     student in and asked for nothing — the one way to give a password to an
     account first created through Google or GitHub simply did not work.
     --------------------------------------------------------------------- */
  let recoveryPending = false;
  let recoveryChecked = false;

  /* A recovery return is a one-shot event: the link was used, the password
     form was shown, and that is the end of it. Holding the flag until a password
     was saved meant that a later reload put the "Choose a new password" form on
     screen at the same time as the ordinary sign-in form — two forms, one
     dialog, and no way to tell which was current. The flag is now forgotten as
     soon as it has been acted on, and separately expires after a short while so
     an abandoned tab cannot resurrect it. */
  const RECOVERY_WINDOW_MS = 15 * 60 * 1000;
  let recoveryAt = 0;

  function readRecoveryReturn() {
    if (recoveryChecked) return recoveryPending;
    recoveryChecked = true;
    let url;
    try { url = new URL(window.location.href); } catch { return false; }
    const hash = new URLSearchParams(url.hash.replace(/^#/, ''));
    const query = url.searchParams;
    const type = query.get('type') || hash.get('type') || '';
    const code = query.get('code') || hash.get('code') || '';
    const tokenHash = hash.get('token_hash') || '';
    // `type=recovery` is unambiguous. A bare token_hash is also a recovery link
    // in some flows, but only while the hash is actually present — once the
    // client has consumed and cleaned it, there is nothing left to react to.
    recoveryPending = type === 'recovery' || !!tokenHash;
    if (!recoveryPending) return false;
    recoveryAt = Date.now();
    /* Deliberately leaves the URL alone. Supabase's client exchanges `?code=`
       while it is being created, and creating it happens after this runs — so
       rewriting the address here would hide the code from the client and the
       sign-in would complete nowhere. The client cleans the URL itself once it
       has the session. */
    return true;
  }

  function isRecoveryPending() {
    if (recoveryPending && recoveryAt && Date.now() - recoveryAt > RECOVERY_WINDOW_MS) {
      // A reset that was started and abandoned should not keep hijacking the
      // sign-in dialog an hour later.
      recoveryPending = false;
    }
    return recoveryPending;
  }
  function clearRecovery() { recoveryPending = false; recoveryAt = 0; }

  /* Set a password on the account that just proved it owns the email. */
  async function updatePassword(password) {
    const db = requireClient();
    if (!db) return { ok: false, error: state.lastError };
    const passwordError = validatePassword(password);
    if (passwordError) return { ok: false, error: passwordError, field: 'password' };
    const { error } = await db.auth.updateUser({ password });
    if (error) {
      state.lastError = friendlyAuthError(error.message);
      return { ok: false, error: state.lastError };
    }
    clearRecovery();
    // Supabase updates the user in place; refresh so the dialog can show that a
    // password now exists alongside the provider.
    try {
      const { data } = await db.auth.getUser();
      if (data && data.user) {
        state.session = Object.assign({}, state.session, { user: data.user });
        emit();
      }
    } catch {}
    return { ok: true };
  }

  /* Which sign-in methods this account already has, as far as we can tell.
     Supabase reports the providers on the user object. */
  function accountProviders() {
    const user = (state.session && state.session.user) || null;
    if (!user) return [];
    const meta = user.app_metadata || {};
    const providers = Array.isArray(meta.providers) ? meta.providers.slice() : [];
    if (meta.provider && !providers.includes(meta.provider)) providers.push(meta.provider);
    return providers;
  }

  function hasPassword() {
    return accountProviders().includes('email');
  }

  /* Ask for the reset email. Reports honestly when mail cannot be delivered. */
  async function sendPasswordReset(email) {
    const db = requireClient();
    if (!db) return { ok: false, error: state.lastError };
    const emailError = validateEmail(email);
    if (emailError) return { ok: false, error: emailError, field: 'email' };
    try {
      const { error } = await db.auth.resetPasswordForEmail(email.trim().toLowerCase(), {
        redirectTo: window.location.origin + window.location.pathname
      });
      if (error) {
        state.lastError = friendlyAuthError(error.message);
        return { ok: false, error: state.lastError };
      }
    } catch (thrown) {
      return { ok: false, error: (thrown && thrown.message) || 'Could not reach the server.' };
    }
    return { ok: true };
  }

  function takeOAuthError() {
    const message = readOAuthReturn() ? friendlyAuthError(pendingOAuthError) : '';
    pendingOAuthError = '';
    return message;
  }

  async function signInWithEmail(email) {
    const db = sb();
    if (!db) { state.lastError = 'Accounts are not configured yet.'; return { ok: false, error: state.lastError }; }
    const { error } = await db.auth.signInWithOtp({
      email,
      options: { emailRedirectTo: window.location.origin + window.location.pathname, shouldCreateUser: true }
    });
    if (error) { state.lastError = error.message; return { ok: false, error: error.message }; }
    return { ok: true };
  }

  /* ---------------------------------------------------------------------
     Email + password. This is the method that works with no extra setup:
     OAuth providers need a client id and secret registered with Google,
     GitHub or Meta before those buttons can do anything, so password
     sign-in is what a new project can actually use on day one.
     --------------------------------------------------------------------- */

  /* Supabase returns its own wording; these are the ones a student can act on. */
  function friendlyAuthError(message) {
    const m = (message || '').toLowerCase();
    if (m.includes('invalid login credentials')) {
      return 'That email and password do not match an account. If you first signed in with '
        + 'Google or GitHub, that account has no password yet — use “Forgot your password?” '
        + 'to set one, or sign in with that provider.';
    }
    if (m.includes('email not confirmed')) return 'Please confirm your email address before signing in.';
    if (m.includes('user already registered')) {
      return 'An account with that email already exists. Sign in instead — or if you first '
        + 'signed in with Google or GitHub, use “Forgot your password?” to set a password on it.';
    }
    if (m.includes('password should be at least')) return 'Your password is too short. Use at least 8 characters.';
    if (m.includes('password') && m.includes('weak')) return 'That password is too common. Choose something harder to guess.';
    if (m.includes('unable to validate email') || m.includes('invalid email')) return 'That does not look like a valid email address.';
    if (m.includes('rate limit') || m.includes('too many')) return 'Too many attempts. Please wait a minute and try again.';
    if (m.includes('signups not allowed') || m.includes('signup is disabled')) return 'New sign-ups are closed on this project.';
    if (m.includes('failed to fetch') || m.includes('networkerror')) return 'Could not reach the server. Check your connection and try again.';
    /* OAuth failures. These are the ones that used to vanish silently: the
       browser comes back with the reason in the URL and, without this, the
       student just sees an ordinary signed-out page. */
    if (m.includes('provider is not enabled') || m.includes('unsupported provider')) {
      return 'That sign-in method is not switched on for this project yet. Use your email and password instead.';
    }
    if (m.includes('redirect_uri_mismatch') || m.includes('redirect uri')) {
      return 'The sign-in provider rejected our callback address. The redirect URL registered with the provider must match the project exactly.';
    }
    if (m.includes('access_denied') || m.includes('access blocked')) {
      return 'That account was not allowed to sign in. If this is a Google app still in testing, add the account as a test user.';
    }
    if (m.includes('invalid_client') || m.includes('client id') || m.includes('client secret') || m.includes('unauthorized_client')) {
      return 'The provider rejected the app credentials. The client id or secret saved for this provider is wrong or has expired.';
    }
    if (m.includes('invalid_grant') || m.includes('code verifier') || m.includes('code challenge')) {
      return 'That sign-in attempt expired before it finished. Please try again.';
    }
    if (m.includes('email not provided') || m.includes('no email')) {
      return 'The provider did not share an email address. Make it public on that account, or use your email and password.';
    }
    if (m.includes('popup')) return 'The sign-in window was closed before it finished.';
    return message || 'Something went wrong. Please try again.';
  }

  /* Validated on the client so a student gets an answer without a round trip;
     the server enforces the same rules, so this is convenience, not security. */
  const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function validateEmail(email) {
    const value = (email || '').trim();
    if (!value) return 'Enter your email address.';
    if (!EMAIL_RE.test(value)) return 'Enter a valid email address, like you@example.com.';
    if (value.length > 254) return 'That email address is too long.';
    return '';
  }
  function validatePassword(password, { withConfirm } = {}) {
    const value = password || '';
    if (!value) return 'Enter a password.';
    if (value.length < 8) return 'Use at least 8 characters.';
    if (value.length > 72) return 'Use 72 characters or fewer.';
    if (withConfirm !== undefined && value !== withConfirm) return 'The two passwords do not match.';
    return '';
  }

  function requireClient() {
    const db = sb();
    if (!db) {
      state.lastError = 'Accounts are not configured in this build.';
      return null;
    }
    return db;
  }

  async function signUpWithPassword(email, password) {
    const db = requireClient();
    if (!db) return { ok: false, error: state.lastError };
    const emailError = validateEmail(email);
    if (emailError) return { ok: false, error: emailError, field: 'email' };
    const passwordError = validatePassword(password);
    if (passwordError) return { ok: false, error: passwordError, field: 'password' };
    const { data, error } = await db.auth.signUp({
      email: email.trim().toLowerCase(),
      password,
      options: { emailRedirectTo: window.location.origin + window.location.pathname }
    });
    if (error) {
      state.lastError = friendlyAuthError(error.message);
      return { ok: false, error: state.lastError };
    }
    // With confirmation switched off Supabase returns a live session straight
    // away; with it switched on it returns a user and no session.
    if (data && data.session) {
      await adoptSession(data.session);
      return { ok: true, signedIn: true };
    }
    return { ok: true, signedIn: false, needsConfirmation: true };
  }

  async function signInWithPassword(email, password) {
    const db = requireClient();
    if (!db) return { ok: false, error: state.lastError };
    const emailError = validateEmail(email);
    if (emailError) return { ok: false, error: emailError, field: 'email' };
    if (!password) return { ok: false, error: 'Enter your password.', field: 'password' };
    const { data, error } = await db.auth.signInWithPassword({
      email: email.trim().toLowerCase(),
      password
    });
    if (error) {
      state.lastError = friendlyAuthError(error.message);
      // Keep the untouched message: the friendly one is for students, this one
      // is for diagnosing, and they must not be confused with each other.
      state.lastRawError = [error.code, error.status, error.message]
        .filter(Boolean).join(' | ');
      return { ok: false, error: state.lastError, raw: state.lastRawError };
    }
    state.lastRawError = '';
    if (data && data.session) await adoptSession(data.session);
    return { ok: true, signedIn: true };
  }

  async function resetPassword(email) {
    const db = requireClient();
    if (!db) return { ok: false, error: state.lastError };
    const emailError = validateEmail(email);
    if (emailError) return { ok: false, error: emailError, field: 'email' };
    const { error } = await db.auth.resetPasswordForEmail(email.trim().toLowerCase(), {
      redirectTo: window.location.origin + window.location.pathname
    });
    if (error) {
      state.lastError = friendlyAuthError(error.message);
      return { ok: false, error: state.lastError };
    }
    return { ok: true };
  }

  async function signOut() {
    const db = sb();
    if (db) await db.auth.signOut();
    state.session = null;
    state.profile = null;
    state.mode = 'guest';
    state.attempts = localAttempts();
    emit();
  }

  async function loadProfile() {
    const db = sb();
    if (!db || !state.session) return null;
    const { data, error } = await db.from('profiles').select('display_name,exam_date,created_at').eq('id', state.session.user.id).maybeSingle();
    if (error) { state.lastError = error.message; return null; }
    return data;
  }

  /* Called after a sign-in (including returning from an OAuth redirect).
     Guest attempts and account attempts are merged, then the merged set is
     written both locally and remotely — nothing the student earned is lost. */
  async function adoptSession(session) {
    state.session = session || null;
    if (!session) {
      state.mode = 'guest';
      state.profile = null;
      state.attempts = localAttempts();
      emit();
      return;
    }
    state.mode = 'user';
    const guestRows = readList(guestKey());
    const localRows = readList(userKey(session.user.id));
    state.profile = await loadProfile();
    const remoteRows = await pullRemote();
    const merged = mergeById(remoteRows, localRows, guestRows);
    writeList(userKey(session.user.id), merged);
    state.attempts = merged;
    if (guestRows.length) store.remove(guestKey());
    if (merged.length) await pushRemote(merged);

    // Daily VARC progress travels the same way: whatever is on this device
    // (guest or from a previous session) is merged with the account's copy and
    // the result is written to both. Nothing a student earned is dropped.
    const localDaily = readDaily();
    const remoteDaily = await pullDaily();
    const mergedDaily = mergeDaily(localDaily, remoteDaily);
    writeDaily(mergedDaily);
    await pushDaily(mergedDaily);
    state.daily = mergedDaily;
    emit();
  }

  /* ---------------------------------------------------------------------
     Which social providers can be started.

     Supabase does not expose the enabled providers to a browser, so the page
     only LEARNS a provider is off by attempting it and reading the error.
     Remembering that here is what lets an unavailable button become a
     one-line explanation instead of a dead-looking control.
     --------------------------------------------------------------------- */
  const providerState = {};   // provider -> { available: bool, error: string }

  /* ---------------------------------------------------------------------
     Returning from an OAuth provider.

     With flowType 'pkce' Supabase reports failures in the query string
     (?error=…&error_description=…&error_code=…). Without this the message is
     silently discarded and a failed sign-in is indistinguishable from a
     page that simply did nothing.
     --------------------------------------------------------------------- */
  let pendingOAuthError = '';
  let oauthReturnAttempted = false;

  function readOAuthReturn() {
    if (oauthReturnAttempted) return pendingOAuthError;
    oauthReturnAttempted = true;
    let url;
    try { url = new URL(window.location.href); } catch { return ''; }
    const hash = new URLSearchParams(url.hash.replace(/^#/, ''));
    const pick = name => url.searchParams.get(name) || hash.get(name) || '';
    const code = pick('error_code');
    const description = pick('error_description') || pick('error');
    if (!code && !description) return '';
    pendingOAuthError = code ? (description + ' ' + code) : description;
    /* Read-only on purpose: the Supabase client reads this URL while it is being
       created, which happens after this runs. Cleaning happens in
       cleanReturnUrl(), once init() has resolved. */
    return pendingOAuthError;
  }

  /* Tidy the address bar after the client has finished with the URL, so a
     reload does not replay a failure and the student is not left on a URL full
     of internal parameters. */
  function cleanReturnUrl() {
    let url;
    try { url = new URL(window.location.href); } catch { return; }
    /* searchParams.delete() mutates `url`, so comparing the result against
       `url` afterwards can never detect a change — that is exactly how a
       previous version silently stopped cleaning the address bar. Track it. */
    let dirty = false;
    ['error', 'error_code', 'error_description', 'state'].forEach(name => {
      if (url.searchParams.has(name)) { url.searchParams.delete(name); dirty = true; }
    });
    const hashPart = url.hash.replace(/^#/, '');
    /* On a recovery return the client has already saved the session and fired
       PASSWORD_RECOVERY, so the tokens in the hash have done their job and
       should not be left sitting in the address bar. Outside that case the hash
       is left alone: it belongs to the client. */
    const drop = recoveryPending
      ? /^(error|error_code|error_description|state|type|access_token|refresh_token|expires_in|expires_at|token_type|provider_token)=/
      : /^(error|error_code|error_description|state)=/;
    const keep = hashPart.split('&').filter(part => part && !drop.test(part));
    if (keep.length !== hashPart.split('&').filter(Boolean).length) dirty = true;
    if (!dirty) return;
    const next = url.pathname
      + (url.searchParams.toString() ? '?' + url.searchParams : '')
      + (keep.length ? '#' + keep.join('&') : '');
    try { window.history.replaceState({}, document.title, next); } catch {}
  }

  async function init() {
    readOAuthReturn();
    readRecoveryReturn();
    const db = sb();
    if (!db) {
      state.mode = 'guest';
      state.attempts = readList(guestKey());
      state.ready = true;
      emit();
      return snapshot();
    }
    let session = null;
    try {
      const { data } = await db.auth.getSession();
      session = (data && data.session) || null;
    } catch { session = null; }

    /* A token is in storage but the client would not hand back a session: it is
       stale, was revoked, or the machine was asleep across a rotation. Ask for
       one refresh before deciding this visitor is signed out. Without this the
       student was quietly demoted to guest on a cold start and shown "sign in
       with Google" again — every time a tab was closed for a few minutes. */
    if (!session && hasStoredSession()) {
      try {
        const { data } = await db.auth.refreshSession();
        session = (data && data.session) || null;
      } catch { session = null; }
    }

    await adoptSession(session);

    db.auth.onAuthStateChange((event, session) => {
      if (event === 'PASSWORD_RECOVERY') {
        /* The client has exchanged the code and told us this was a reset link.
           Trusting this event is what makes the ?code= form of the link work:
           the URL alone cannot say whether a code is a recovery or an OAuth. */
        recoveryPending = true;
        emit();
        return;
      }
      /* Everything below touches the network, so it must not run inside this
         callback. Supabase keeps its auth lock held for the duration of the
         handler, and adoptSession() issues queries (profiles, attempts,
         daily_progress) that wait on the same lock: the two deadlock, the
         session is never adopted, and a returning student is treated as a
         guest. Deferring by one turn lets the lock go first. */
      setTimeout(() => applyAuthEvent(event, session), 0);
    });

    /* Coming back from a background tab or a sleeping phone: the access token
       may have expired while nothing was running. Re-read it once so the next
       action does not fail as "signed out". */
    if (typeof document !== 'undefined') {
      document.addEventListener('visibilitychange', () => {
        if (document.visibilityState !== 'visible') return;
        if (!hasStoredSession()) return;
        refresh().catch(() => {});
      });
    }

    state.ready = true;
    emit();
    return snapshot();
  }

  /* Auth events are applied here rather than inside the client's callback, so
     no database query runs while Supabase holds the auth lock. */
  function applyAuthEvent(event, session) {
    if (event === 'SIGNED_OUT') { adoptSession(null); return; }
    if (!session) return;
    if (!state.session || state.session.user.id !== session.user.id) adoptSession(session);
    else { state.session = session; emit(); }
  }

  /* ---------------------------------------------------------------------
     Small derived stats for the progress panel
     --------------------------------------------------------------------- */
  function summary() {
    const list = state.attempts;
    const mocks = list.filter(a => a.kind === 'mock');
    const practice = list.filter(a => a.kind === 'practice');
    const scored = mocks.filter(a => a.maxScore > 0);
    const avgPct = scored.length
      ? Math.round(scored.reduce((s, a) => s + (a.score / a.maxScore) * 100, 0) / scored.length)
      : null;
    const acc = list.filter(a => a.correct + (a.total - a.correct) > 0 && a.total > 0);
    const accuracy = acc.length
      ? Math.round(acc.reduce((s, a) => s + a.accuracy, 0) / acc.length)
      : null;
    // Trend: compare the most recent half of mocks against the older half.
    let trend = null;
    if (scored.length >= 2) {
      const half = Math.floor(scored.length / 2);
      const recent = scored.slice(0, half);
      const older = scored.slice(half);
      const r = recent.reduce((s, a) => s + (a.score / a.maxScore) * 100, 0) / recent.length;
      const o = older.reduce((s, a) => s + (a.score / a.maxScore) * 100, 0) / older.length;
      trend = Math.round(r - o);
    }
    return {
      attempts: list.length,
      mocks: mocks.length,
      practice: practice.length,
      bestMock: scored.length ? Math.max(...scored.map(a => Math.round((a.score / a.maxScore) * 100))) : null,
      averageMock: avgPct,
      accuracy,
      trend
    };
  }

  /* Save the account's public-facing name. Validation also runs in the
     database trigger so a direct API call cannot bypass the moderation rules. */
  async function updateDisplayName(value) {
    const checked = validateDisplayName(value);
    if (!checked.ok) return checked;
    const db = sb();
    if (!db || !state.session) return { ok: false, error: 'Sign in to change your display name.' };
    try {
      const { data, error } = await db.from('profiles')
        .update({ display_name: checked.value })
        .eq('id', state.session.user.id)
        .select('display_name')
        .maybeSingle();
      if (error) return { ok: false, error: error.message || 'Could not save your display name.' };
      if (!data) return { ok: false, error: 'Your account profile could not be found. Please sign in again.' };
      state.profile = { ...(state.profile || {}), display_name: data.display_name || checked.value };
      emit();
      return { ok: true, displayName: state.profile.display_name };
    } catch (error) {
      return { ok: false, error: (error && error.message) || 'Could not save your display name.' };
    }
  }

  /* Return only the privacy-safe public aggregate, never another student's
     attempts or account identifier. The database function is the sole public
     access path and is safe for both guests and signed-in students. */
  async function getLeaderboard() {
    const db = sb();
    if (!db) return { data: null, error: new Error('Leaderboard is not configured.') };
    try { return await db.rpc('get_orbit_leaderboard'); }
    catch (error) { return { data: null, error }; }
  }

  /* Reload whatever the account holds. Used when the page is restored from a
     background tab, where the session may have been refreshed underneath us. */
  async function refresh() {
    const db = sb();
    if (!db) return snapshot();
    let session = null;
    try {
      const { data } = await db.auth.getSession();
      session = (data && data.session) || null;
    } catch { session = null; }
    if (!session && hasStoredSession()) {
      try {
        const { data } = await db.auth.refreshSession();
        session = (data && data.session) || null;
      } catch { session = null; }
    }
    if (session) await adoptSession(session);
    return snapshot();
  }

  window.ORBIT_AUTH = {
    init, subscribe, snapshot,
    isSignedIn, canStart, recordAttempt, summary, getLeaderboard,
    validateDisplayName, updateDisplayName,
    signInWithProvider, signInWithEmail, signOut,
    providerStatus, takeOAuthError, cleanReturnUrl,
    isRecoveryPending, clearRecovery, updatePassword, sendPasswordReset,
    accountProviders, hasPassword,
    signUpWithPassword, signInWithPassword, resetPassword,
    validateEmail, validatePassword, friendlyAuthError,
    daily: { read: readDaily, save: saveDaily },
    displayName, avatarUrl, shortLabel,
    GUEST_LIMITS, LOCAL_PREFIX, GUEST_PREFIX,
    client: sb,
    hasStoredSession,
    get attempts() { return state.attempts; },
    get mode() { return state.mode; },
    get ready() { return state.ready; },
    get configured() { return state.configured; },
    refresh,
  };
})();

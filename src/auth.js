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

  /* What a guest may do before being asked to sign in. */
  const GUEST_LIMITS = Object.freeze({ mocks: 1, practiceSets: 3, history: 0 });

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

  function snapshot() {
    return {
      ready: state.ready,
      configured: state.configured,
      mode: state.mode,
      session: state.session,
      profile: state.profile,
      attempts: state.attempts.slice(),
      limits: state.mode === 'guest' ? GUEST_LIMITS : null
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
        reason: `Guest mode includes ${GUEST_LIMITS.mocks} full mock. Create a free account to unlock all 14 papers and keep your scores.`
      };
    }
    const used = new Set(attempts.filter(a => a.kind === 'practice').map(a => a.refId)).size;
    if (used < GUEST_LIMITS.practiceSets) return { allowed: true, used, limit: GUEST_LIMITS.practiceSets, reason: '' };
    return {
      allowed: false, used, limit: GUEST_LIMITS.practiceSets,
      reason: `Guest mode includes ${GUEST_LIMITS.practiceSets} practice sets. Create a free account to keep going and track your progress.`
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
    const { error } = await db.auth.signInWithOAuth({
      provider,
      options: { redirectTo, queryParams: provider === 'google' ? { prompt: 'select_account' } : undefined }
    });
    if (error) { state.lastError = error.message; return { ok: false, error: error.message }; }
    return { ok: true };  // browser navigates away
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
    emit();
  }

  async function init() {
    const db = sb();
    if (!db) {
      state.mode = 'guest';
      state.attempts = readList(guestKey());
      state.ready = true;
      emit();
      return snapshot();
    }
    const { data } = await db.auth.getSession();
    await adoptSession(data && data.session);
    db.auth.onAuthStateChange((event, session) => {
      if (event === 'SIGNED_OUT') { adoptSession(null); return; }
      if (session && (!state.session || state.session.user.id !== session.user.id)) adoptSession(session);
      else if (session) { state.session = session; emit(); }
    });
    state.ready = true;
    emit();
    return snapshot();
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

  window.ORBIT_AUTH = {
    init, subscribe, snapshot,
    isSignedIn, canStart, recordAttempt, summary,
    signInWithProvider, signInWithEmail, signOut,
    displayName, avatarUrl, shortLabel,
    GUEST_LIMITS, LOCAL_PREFIX, GUEST_PREFIX,
    get attempts() { return state.attempts; },
    get mode() { return state.mode; },
    get ready() { return state.ready; },
    get configured() { return state.configured; }
  };
})();

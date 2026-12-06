/* Orbit — the AI tutor panel
 *
 * A student who is stuck can ask for help without leaving what they are doing:
 * the panel opens over the question, keeps its place, and closes back onto the
 * exact screen they were on.
 *
 * Two halves:
 *   - `tutor.ask()` opens the panel from anywhere, optionally carrying the
 *     question the student is staring at. Practice, mocks and Daily VARC call
 *     this with a `context` string.
 *   - `tutor.render()` draws the full-screen tutor used from the home screen,
 *     with a conversation list down the side.
 *
 * The AI key lives in the Supabase edge function, never here. The browser sends
 * the conversation and the function answers; without a signed-in session the
 * function refuses, and the panel says so plainly.
 *
 * Nothing in this file writes raw HTML from a model reply. Assistant text goes
 * through a tiny formatter that produces text nodes and <strong>/<code>/<br>,
 * so a reply containing script tags is shown as characters, not executed.
 */
(function () {
  'use strict';

  const root = window;
  const doc = document;
  const $ = (sel) => doc.querySelector(sel);
  const $$ = (sel) => Array.from(doc.querySelectorAll(sel));

  function el(tag, cls, text) {
    const node = doc.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function icon(name) {
    const svg = doc.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('class', 'icon');
    const use = doc.createElementNS('http://www.w3.org/2000/svg', 'use');
    use.setAttribute('href', '#i-' + name);
    svg.append(use);
    return svg;
  }

  let lastError = '';

  let ticker = null;
  function startTicker() {
    stopTicker();
    state.elapsed = 0;
    state.startedAt = Date.now();
    ticker = setInterval(() => {
      state.elapsed = Math.floor((Date.now() - state.startedAt) / 1000);
      const label = $('#tutor-log .tutor-elapsed');
      if (label) label.textContent = 'Thinking… ' + state.elapsed + 's';
    }, 250);
  }
  function stopTicker() {
    if (ticker) clearInterval(ticker);
    ticker = null;
  }

  const state = {
    open: false,
    elapsed: 0,
    startedAt: 0,
    chatId: null,
    messages: [],        // {role, content}
    sending: false,
    context: '',
    mode: '',            // '' | 'card' — card mode gets the word/idiom format
    loadedList: false,
  };

  function accounts() { return root.ORBIT_ACCOUNTS || null; }
  function auth() { return root.ORBIT_AUTH || null; }
  function signedIn() { return !!(auth() && auth().isSignedIn()); }

  // ------------------------------------------------------------------ panel
  function panel() { return $('#tutor-panel'); }
  function log() { return $('#tutor-log'); }

  function toast(msg) {
    const a = accounts();
    if (a && a.toast) a.toast(msg);
  }

  /* --------------------------------------------------------------- render
     Assistant replies are plain text with light markdown. Rather than parse
     HTML (which would let a reply inject markup), walk the text and build
     nodes. **bold**, `code`, and line breaks only — nothing else is honoured,
     which is enough for formulas and step lists and impossible to exploit. */
  /* A model that has been told not to write LaTeX will still occasionally write
     it, and a student who sees $a\\sqrt{3}$ on screen learns nothing. So maths is
     rendered when it is written in dollars and written back in plain notation
     when the maths engine is missing or refuses the string — never printed raw.
     Plain notation is also what the rest of Orbit uses, so the tutor ends up
     looking like the formula key rather than like a document. */
  function appendMath(container, token) {
    const display = token.startsWith('$$');
    const tex = token.slice(display ? 2 : 1, display ? -2 : -1).trim();
    const katex = root.katex;
    if (katex && tex) {
      const span = doc.createElement('span');
      span.className = 'tutor-math' + (display ? ' is-display' : '');
      span.setAttribute('role', 'math');
      span.setAttribute('aria-label', tex);
      try {
        katex.render(tex, span, { throwOnError: true, strict: false, displayMode: display, output: 'html' });
        container.append(span);
        return;
      } catch (_) { /* fall through to plain notation */ }
    }
    container.append(doc.createTextNode(plainMath(tex)));
  }

  /* The last resort: the few LaTeX commands a tutor actually reaches for,
     turned into the characters they stand for. Anything unrecognised is
     dropped rather than shown, because a backslash on screen is the bug. */
  function plainMath(tex) {
    return String(tex)
      .replace(/\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}/g, '$1/$2')
      .replace(/\\sqrt\{([^{}]*)\}/g, '√($1)')
      .replace(/\\sqrt\[([^\]]*)\]\{([^{}]*)\}/g, '$2^(1/$1)')
      .replace(/\\binom\{([^{}]*)\}\{([^{}]*)\}/g, 'C($1,$2)')
      .replace(/\\times/g, '×').replace(/\\div/g, '÷')
      .replace(/\\pm/g, '±').replace(/\\cdot/g, '·')
      .replace(/\\le(q)?/g, '≤').replace(/\\ge(q)?/g, '≥')
      .replace(/\\ne(q)?/g, '≠').replace(/\\approx/g, '≈')
      .replace(/\\pi/g, 'π').replace(/\\theta/g, 'θ')
      .replace(/\\alpha/g, 'α').replace(/\\beta/g, 'β')
      .replace(/\\left|\\right|\\,|\\;|\\!|\\quad|\\qquad/g, '')
      .replace(/\\text\{([^{}]*)\}/g, '$1')
      .replace(/\\[a-zA-Z]+/g, '')
      .replace(/[{}]/g, '')
      .replace(/\s+/g, ' ')
      .trim();
  }

  /* Text that was not written as maths can still be LaTeX: a model that ignores
     the instruction writes \\frac with no dollars around it. That is still a
     backslash on a student's screen, so a chunk carrying a command is reduced to
     plain notation before it is shown. A chunk with none is appended as-is,
     because most text is just text. */
  function appendText(container, chunk) {
    const text = /\\[a-zA-Z]{2,}/.test(chunk) ? plainMath(chunk) : chunk;
    container.append(doc.createTextNode(text));
  }

  function formatInto(container, text) {
    const lines = String(text).split('\n');
    lines.forEach((line, i) => {
      if (i) container.append(doc.createElement('br'));
      let rest = line;
      /* bold, code, and maths, repeatedly, left to right. Maths is last in the
         alternation so that a $ inside a code span is never treated as a
         formula opener. $$…$$ is display maths, $…$ is inline. */
      const pattern = /(\*\*[^*]+\*\*|`[^`]+`|\$\$[^$]+\$\$|\$[^$\n]+\$)/;
      while (rest.length) {
        const m = pattern.exec(rest);
        if (!m) { appendText(container, rest); break; }
        if (m.index) appendText(container, rest.slice(0, m.index));
        const token = m[0];
        if (token.startsWith('**')) {
          container.append(el('strong', '', token.slice(2, -2)));
        } else if (token[0] === '$') {
          appendMath(container, token);
        } else {
          container.append(el('code', 'tutor-code', token.slice(1, -1)));
        }
        rest = rest.slice(m.index + token.length);
      }
    });
  }

  function bubble(message) {
    const row = el('div', 'tutor-msg is-' + message.role);
    const body = el('div', 'tutor-bubble');
    if (message.role === 'assistant') {
      formatInto(body, message.content);
    } else {
      body.textContent = message.content;
    }
    row.append(body);
    return row;
  }

  function renderLog() {
    const box = log();
    if (!box) return;
    box.replaceChildren();

    if (!state.messages.length) {
      const empty = el('div', 'tutor-empty');
      empty.append(el('strong', '', 'Ask anything you are stuck on.'));
      empty.append(el('p', '', 'It explains in simple words, shows the steps, and gives the exam shortcut afterwards. If the explanation does not make sense, say so — it will explain differently, not repeat itself.'));
      const ideas = el('div', 'tutor-ideas');
      const suggestions = state.mode === 'card'
        ? ['Give me one more example',
           'Where have I seen this before?',
           'How is this tested in the exam?',
           'A trick to remember it']
        : ['Explain factors and multiples with an easy example',
           'Why is my answer to this wrong?',
           'Shortcut for percentages in my head',
           'How do I read a passage faster?'];
      suggestions.forEach((text) => {
        const b = el('button', 'tutor-idea', text);
        b.type = 'button';
        b.addEventListener('click', () => {
          const input = $('#tutor-input');
          input.value = text;
          input.focus();
        });
        ideas.append(b);
      });
      empty.append(ideas);
      box.append(empty);
      return;
    }

    state.messages.forEach((m) => box.append(bubble(m)));
    if (state.sending) {
      const waiting = el('div', 'tutor-msg is-assistant is-thinking');
      const body = el('div', 'tutor-bubble');
      body.append(el('span', 'tutor-dot'), el('span', 'tutor-dot'), el('span', 'tutor-dot'));
      body.append(el('span', 'tutor-elapsed', 'Thinking… ' + state.elapsed + 's'));
      waiting.append(body);
      box.append(waiting);
    }
    box.scrollTop = box.scrollHeight;
  }

  /* ------------------------------------------------------------- sending */
  function endpoint() {
    const snap = auth() ? auth().snapshot() : null;
    const url = snap && snap.url ? snap.url : null;
    // config.js publishes the backend URL; fall back to the auth snapshots.
    const cfg = root.ORBIT_CONFIG || {};
    const base = cfg.supabaseUrl || cfg.SUPABASE_URL || url;
    return base ? base.replace(/\/$/, '') + '/functions/v1/tutor' : null;
  }

  function token() {
    const snap = auth() ? auth().snapshot() : null;
    const session = snap && snap.session;
    return session && session.access_token ? session.access_token : null;
  }

  /* Ask the auth layer to re-read the stored session.
     The tutor panel can be opened on a page that has been sitting in a
     background tab, in which case the token in memory is whatever the last
     refresh left there. refresh() re-reads getSession(), which also refreshes
     an expired token, and adoptSession() republishes the result — so this is the
     one call that can turn a stale token into a usable one. */
  async function refreshSession() {
    const a = auth();
    if (!a || typeof a.refresh !== 'function') return null;
    try { await a.refresh(); } catch { /* fall through to whatever we have */ }
    return token();
  }

  /* Work out a usable token, refreshing once, and report the exact reason when
     there is none.

     The previous version collapsed every cause into "sign in", which is wrong
     in three of the four cases below and sends a signed-in student round a
     sign-in loop that cannot fix anything.

     One refresh covers two of those causes at once: it awaits the client's
     getSession(), which reads storage on a cold load AND exchanges a refresh
     token that has expired. Polling for readiness instead would park a student
     with a lapsed session in front of a dead panel for seconds before telling
     them anything, which is a second fault of its own. */
  async function resolveToken() {
    if (token()) return { token: token(), reason: '' };

    const fresh = await refreshSession();
    if (fresh) return { token: fresh, reason: '' };

    const snap = auth() ? auth().snapshot() : null;
    if (!snap || !snap.ready) return { token: null, reason: 'not-ready' };
    /* A session is saved on this device but no usable token came back: it has
       expired or been revoked and the client could not refresh it. The honest
       instruction differs from a plain sign-out. */
    if (snap.storedSession) return { token: null, reason: 'expired' };
    return { token: null, reason: 'signed-out' };
  }

  const TOKEN_REASON = {
    'not-ready': 'The tutor is still loading your account. Give it a moment and ask again.',
    'expired': 'Your sign-in has expired on this device. Open Account and sign in once more — '
      + 'your saved scores and conversations are kept.',
    'signed-out': 'Sign in to ask the tutor. It is free, and your conversation is saved so you '
      + 'can come back to it.',
  };

  /* Ask the function with as little CORS surface as possible.
     The Supabase gateway's preflight allows exactly this list:

       access-control-allow-headers: authorization, x-client-info, apikey

     and nothing else. `Content-Type: application/json` is NOT on it, and it is
     not CORS-safelisted either, so sending it makes the browser refuse the
     request before it leaves — which surfaces as a dead fetch with no status,
     not as an error anyone can read. supabase-js `functions.invoke` sets that
     header unconditionally, so it cannot be used here.

     So: no Content-Type (the body is still JSON and the function parses it
     either way), and the apikey goes in the query string rather than a header,
     leaving `Authorization` as the only non-safelisted header in the preflight. */
  function functionUrl(name) {
    const cfg = root.ORBIT_CONFIG || {};
    const a = auth();
    const snap = a ? a.snapshot() : null;
    const base = (cfg.supabaseUrl || snap && snap.url || '').replace(/\/$/, '');
    if (!base) return null;
    const key = cfg.supabaseKey ? '?apikey=' + encodeURIComponent(cfg.supabaseKey) : '';
    return base + '/functions/v1/' + name + key;
  }

  async function post(url, bearer, bodyJson) {
    let res;
    try {
      res = await fetch(url, {
        method: 'POST',
        headers: { Authorization: 'Bearer ' + bearer },
        body: JSON.stringify(bodyJson),
      });
    } catch (netErr) {
      // No response at all: the browser gave up before or during the request.
      const e = new Error('no response from the server');
      e.network = true;
      throw e;
    }
    return res;
  }

  async function callFunction(bodyJson) {
    const url = functionUrl('tutor');
    const bearer = token();
    if (!url || !bearer) throw new Error('not signed in');

    let res = await post(url, bearer, bodyJson);

    /* A 401 here means the function's own check of /auth/v1/user did not accept
       the token. That is the one failure a student cannot do anything about,
       and it is also the one that can be repaired without them noticing: the
       client can refresh the session and the request simply works. Retry once,
       and only when the token actually changed — retrying with the same dead
       token would just burn a second round trip. */
    if (res.status === 401 || res.status === 403) {
      const fresh = await refreshSession();
      if (fresh && fresh !== bearer) {
        res = await post(url, fresh, bodyJson);
        if (res.ok) {
          if (typeof console !== 'undefined') console.info('[tutor] token refreshed and the retry succeeded');
        }
      }
    }

    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      const e = new Error((data && data.error) || 'the server refused the request');
      e.status = res.status;
      throw e;
    }
    return data;
  }

  /* A one-tap check that separates three causes which all look the same on a
     phone: no connection, the function not running, or the browser refusing
     the request. It calls a throwaway endpoint that needs no sign-in and no
     custom headers, so a success here proves the path works and the problem is
     above it. */
  async function runSelfCheck() {
    const load = (msg) => setNotice(msg);
    load('Checking…');
    const url = functionUrl('tutor-ping');
    if (!url) { load('This build has no backend address configured.'); return; }

    let res, text;
    try {
      res = await fetch(url, { method: 'POST', body: '{"check":1}' });
      text = await res.text();
    } catch (err) {
      load('Connection check failed: the browser could not reach Supabase at all. '
        + 'That is a network, DNS or content-blocker problem on this device.');
      return;
    }

    if (!res.ok) {
      load('Connection check: Supabase answered but the function did not (' + res.status + '). '
        + 'The function needs redeploying.');
      return;
    }

    load('Connection check passed — Supabase is reachable from this device and the '
      + 'function platform is healthy. If asking still fails, the problem is the '
      + 'signed-in call rather than the network.');
    if (typeof console !== 'undefined') console.info('[tutor] self-check', res.status, text);
  }

  async function send(text) {
    const question = String(text || '').trim();
    if (!question || state.sending) return;

    const resolved = await resolveToken();
    if (!resolved.token) {
      setNotice(TOKEN_REASON[resolved.reason] || TOKEN_REASON['signed-out']);
      /* Both "signed out" and "session expired" end the same way — a sign-in —
         so both get the button. Only a boot that has not finished is left
         alone: nothing is wrong there and a sign-in would be pointless. */
      if (resolved.reason === 'signed-out' || resolved.reason === 'expired') {
        showSignInButton(true);
      }
      if (typeof console !== 'undefined') {
        console.info('[tutor] no token: ' + resolved.reason);
      }
      return;
    }

    state.messages.push({ role: 'user', content: question });
    state.sending = true;
    startTicker();
    renderLog();
    const input = $('#tutor-input');
    if (input) input.value = '';

    // The conversation row has to exist before the turn can be saved against
    // it. Creating it here rather than racing it against the request is the
    // difference between a history that works and one that quietly loses the
    // first question of every thread.
    await ensureChat();

    try {
      const data = await callFunction({
        chatId: state.chatId,
        messages: state.messages.slice(-20),
        context: state.context || undefined,
        mode: state.mode || undefined,
      });

      if (!data || !data.reply) {
        state.messages.pop();
        setNotice((data && data.error) || 'The tutor did not answer. Try again.');
        state.sending = false;
        stopTicker();
        renderLog();
        return;
      }

      if (data.chatId) state.chatId = data.chatId;
      state.messages.push({ role: 'assistant', content: data.reply || '' });
      setNotice('');
      state.sending = false;
      stopTicker();
      state.lastMs = Date.now() - state.startedAt;
      // The size of the answer is part of why it felt slow; say which model
      // answered so a slow answer can be traced to the model that took it.
      if (typeof console !== 'undefined') {
        console.info('[tutor] answered by ' + (data.model || 'unknown') + ' in ' + state.lastMs + 'ms');
      }
      renderLog();
      await persistLast();
      if (typeof data.remaining === 'number' && data.remaining <= 5 && data.remaining > 0) {
        toast('You have ' + data.remaining + ' tutor questions left today.');
      }
      if (state.loadedList) refreshList();
    } catch (err) {
      state.messages.pop();
      state.sending = false;
      stopTicker();
      const offline = typeof navigator !== 'undefined' && navigator.onLine === false;
      const status = err && err.status ? ' (' + err.status + ')' : '';
      const message = err && err.message ? err.message : 'unknown error';
      const serverSaid = /sign in|allowance|too long|not found|switched on|internal error|not configured/i.test(message);
      /* A 401/403 means the function did not accept our bearer token, even
         though the app believed it was signed in. Refreshing once is the only
         fix that can work silently; if it still fails the token is genuinely
         dead and the student needs to sign in again. Echoing the server's own
         "Sign in" line at someone who IS signed in is what produced the loop
         this replaced. */
      const authRefused = err && (err.status === 401 || err.status === 403);
      if (authRefused) {
        /* callFunction already tried a refresh and a retry, so reaching here
           means the token could not be made acceptable. Say what is actually
           wrong: the sign-in on this device has lapsed. */
        setNotice('The tutor could not verify this sign-in — it has lapsed on this device. '
          + 'Open Account and sign in once more; your scores and saved conversations are kept.');
        showSignInButton(true);
        showCheckButton(false);
        lastError = message + status;
        renderLog();
        return;
      }
      // Three distinguishable failures, because they have three different
      // causes and guessing between them has already cost several rounds:
      //   no status        -> the request never reached the function
      //   status present   -> the function answered, the app did not like it
      //   offline          -> genuinely no connection
      const shape = err && err.status
        ? 'The tutor answered with an error' + status + '. ' + message
        : 'The request did not reach the tutor — no response at all. ' +
          'That usually means the function is not running. Please tell the site owner.';
      setNotice(offline
        ? 'You are offline. Reconnect and ask again — your question is kept.'
        : serverSaid ? message : shape);
      showCheckButton(!offline && !serverSaid);
      // Shown in the panel too: a student can read this out, and it is the only
      // way a failure that only happens on their device can be diagnosed.
      if (typeof console !== 'undefined') console.warn('[tutor]', message, err);
      lastError = message + status;
      renderLog();
    }
  }

  function setNotice(text) {
    const note = $('#tutor-notice');
    if (!note) return;
    note.replaceChildren();
    if (text) note.append(doc.createTextNode(text));
    note.hidden = !text;
  }

  /* Offered only when the failure is unexplained, so a student can turn "it
     does not work" into one sentence that says which layer is broken. */
  function showCheckButton(visible) {
    const note = $('#tutor-notice');
    if (!note || !visible) return;
    const button = el('button', 'tutor-check-btn', 'Run a connection check');
    button.type = 'button';
    button.addEventListener('click', runSelfCheck);
    note.append(button);
  }

  /* A real way out instead of an instruction. When the answer is "sign in",
     the note should contain something that signs them in; the Account panel is
     where the auth UI already lives, so open it rather than duplicating a form
     inside the tutor. */
  function showSignInButton(visible) {
    const note = $('#tutor-notice');
    if (!note || !visible) return;
    const button = el('button', 'tutor-check-btn', 'Open sign-in');
    button.type = 'button';
    button.addEventListener('click', () => {
      const a = accounts();
      if (a && typeof a.showAuth === 'function') { a.showAuth(); return; }
      const dialog = $('#auth-dialog');
      if (dialog && dialog.showModal) dialog.showModal();
    });
    note.append(button);
  }

  /* ---------------------------------------------------------- conversation
     The chat row itself is created here (under RLS) so the function only ever
     answers. If the student is signed in but offline, the panel still works for
     the current page — the reply arrives or it does not, and nothing is lost on
     screen until the page is closed. */
  async function ensureChat() {
    if (state.chatId) return state.chatId;
    const a = accounts();
    if (!a || !a.tutorCreateChat) return null;
    const id = await a.tutorCreateChat('tutor');
    if (id) state.chatId = id;
    return id;
  }

  async function persistLast() {
    const a = accounts();
    if (!a || !a.tutorSaveTurn) return;
    if (!state.chatId) await ensureChat();
    if (!state.chatId) return;
    const last = state.messages.slice(-2);
    if (last.length === 2) await a.tutorSaveTurn(state.chatId, last[0].content, last[1].content);
  }

  function refreshList() {
    const a = accounts();
    const list = $('#tutor-list');
    if (!a || !a.tutorListChats || !list) return;
    a.tutorListChats().then((chats) => {
      list.replaceChildren();
      if (!chats || !chats.length) {
        list.append(el('p', 'tutor-list-empty', 'No conversations yet. The first question starts one.'));
        return;
      }
      chats.forEach((chat) => {
        const row = el('button', 'tutor-list-row');
        row.type = 'button';
        row.append(el('span', 'tutor-list-title', chat.title || 'New conversation'));
        row.append(el('span', 'tutor-list-when', when(chat.updated_at)));
        if (chat.id === state.chatId) row.classList.add('is-current');
        row.addEventListener('click', () => loadChat(chat.id));
        list.append(row);
      });
    });
  }

  function when(iso) {
    if (!iso) return '';
    const then = new Date(iso);
    const mins = Math.round((Date.now() - then.getTime()) / 60000);
    if (mins < 1) return 'just now';
    if (mins < 60) return mins + 'm ago';
    if (mins < 1440) return Math.round(mins / 60) + 'h ago';
    return then.toLocaleDateString(undefined, { day: 'numeric', month: 'short' });
  }

  async function loadChat(id) {
    const a = accounts();
    if (!a || !a.tutorLoadChat) return;
    const rows = await a.tutorLoadChat(id);
    state.chatId = id;
    state.messages = (rows || []).map((r) => ({ role: r.role, content: r.content }));
    renderLog();
    refreshList();
  }

  async function newChat() {
    state.chatId = null;
    state.messages = [];
    state.context = '';
    state.mode = '';
    const ctxBox = $('#tutor-context');
    if (ctxBox) ctxBox.hidden = true;
    setNotice('');
    renderLog();
    const input = $('#tutor-input');
    if (input) input.focus();
  }

  /* -------------------------------------------------------------- opening
     A <dialog> opened with showModal() is in the browser's TOP LAYER. Nothing
     with a z-index can paint above it — the top layer is not part of the normal
     stacking order — so the tutor panel, however high its z-index, opened
     underneath the Daily VARC paper and appeared to do nothing at all.

     jsdom has no top layer, and every probe opened the tutor from a page with no
     dialog on it, so the tests were green while the button did nothing on a
     phone. The panel is now moved INTO the open dialog instead: a modal dialog
     makes everything outside it inert, so a child of it is not just painted
     above the paper, it is clickable.

     Returns the dialog the panel was adopted by, or null. */
  function closeHostDialogs(adopted) {
    if (typeof doc.querySelectorAll !== 'function') return;
    Array.from(doc.querySelectorAll('dialog[open]')).forEach((d) => {
      if (d === adopted || d.contains(panel())) return;
      try { d.close(); } catch { /* already closing */ }
    });
  }

  /* A dialog is a modal: everything outside it is inert, so a panel placed
     outside would be painted over and unclickable. Adopting means the panel is a
     child of the dialog, which is the only place that works. */
  function adoptIntoDialog() {
    const p = panel();
    if (!p) return null;
    const top = doc.querySelector('dialog[open]');
    if (!top) return null;
    if (p.parentElement !== top) top.appendChild(p);
    return top;
  }

  /* Undo the adoption so the panel does not live inside a dialog that is about
     to be reused for something else. */
  function releaseFromDialog() {
    const p = panel();
    if (!p) return;
    const host = p.parentElement;
    if (host && host.tagName === 'DIALOG' && doc.body) doc.body.appendChild(p);
  }

  function open(options) {
    const opts = options || {};
    const p = panel();
    if (!p) return;
    state.context = opts.context || '';
    state.mode = opts.mode === 'card' ? 'card' : '';

    /* `fresh` no longer wipes the thread when there is context.

       It used to, so every word card started its own conversation and the next
       question lost the last one — the opposite of a chat. The tutor is a
       conversation: asking about "onus" and then "ephemeral" should be one
       thread with both in it, and the student should be able to say "now give me
       a sentence using both" and be understood.

       `fresh: true` is still honoured where it means "start over": an explicit
       New chat. Context only changes what the model is told is on screen. */
    if (opts.fresh === true && !state.messages.length && opts.reset) {
      state.chatId = null;
      state.messages = [];
    }

    if (opts.context) {
      const ctxBox = $('#tutor-context');
      if (ctxBox) {
        ctxBox.replaceChildren();
        ctxBox.append(el('strong', '', 'Asking about: '));
        ctxBox.append(el('span', '', opts.contextLabel || 'the question on your screen'));
        ctxBox.hidden = false;
      }
    } else {
      const ctxBox = $('#tutor-context');
      if (ctxBox) ctxBox.hidden = true;
    }

    // Order matters: adopt first, then close the others. Closing a dialog the
    // panel currently sits inside would take the panel down with it.
    const host = adoptIntoDialog();
    closeHostDialogs(host);

    p.hidden = false;
    setFab(false);
    doc.body.classList.add('tutor-open');
    state.open = true;
    renderLog();
    setNotice('');
    if (signedIn() && !state.chatId) ensureChat();
    refreshList();
    const input = $('#tutor-input');
    if (input) {
      input.value = opts.ask ? '' : (opts.prefill || '');
      // `ask` means the question is already written and the student only wants
      // the answer. Typing "Explain the word onus" again after pressing a button
      // that says Explain is the sort of small friction that makes a feature go
      // unused, so it is sent for them.
      if (opts.ask) setTimeout(() => send(opts.ask), 80);
      else setTimeout(() => input.focus(), 60);
    }
  }

  function close() {
    const p = panel();
    if (!p) return;
    p.hidden = true;
    releaseFromDialog();
    doc.body.classList.remove('tutor-open');
    state.open = false;
    setFab(true);
  }

  /* --------------------------------------------------------------- events */
  function setFab(visible) {
    const fab = $('#tutor-fab');
    if (!fab) return;
    // Only offer it once the app has booted, so it never floats over the
    // sign-in prompt on first load.
    const ready = !!(auth() && auth().snapshot().ready);
    fab.hidden = !visible || !ready;
  }

  function wire() {
    const fab = $('#tutor-fab');
    if (fab) fab.addEventListener('click', () => open({ fresh: false }));
    const sendBtn = $('#tutor-send');
    const input = $('#tutor-input');
    if (sendBtn) sendBtn.addEventListener('click', () => send(input.value));
    if (input) {
      input.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
          e.preventDefault();
          send(input.value);
        }
      });
      // Grow with the question, up to a point, so a pasted maths problem is
      // readable before it is sent.
      input.addEventListener('input', () => {
        input.style.height = 'auto';
        input.style.height = Math.min(input.scrollHeight, 160) + 'px';
      });
    }
    const header = $('#tutor-open-header');
    if (header) header.addEventListener('click', () => open({ fresh: false }));
    const closeBtn = $('#tutor-close');
    if (closeBtn) closeBtn.addEventListener('click', close);
    const newBtn = $('#tutor-new');
    if (newBtn) newBtn.addEventListener('click', newChat);
    $$('[data-tutor-open]').forEach((btn) => {
      btn.addEventListener('click', () => open({ fresh: false }));
    });
    doc.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && state.open) close();
    });

    // The home page has always had a "Your question" box that did nothing when
    // submitted. It now hands the question straight to the tutor, so the most
    // obvious place to ask is no longer the one place that fails.
    const form = $('#doubt-form');
    if (form) {
      form.addEventListener('submit', (e) => {
        e.preventDefault();
        const box = $('#doubt-input');
        const question = box ? box.value.trim() : '';
        if (!question) return;
        open({ fresh: true, prefill: question });
        // Send it immediately: the student has already typed and submitted, so
        // making them press send again would be a second, pointless step.
        send(question);
        if (box) box.value = '';
      });
    }
  }

  /* --------------------------------------------------- context from a question
     Callers pass the question they are looking at. It is described in plain
     words rather than JSON so the model reads it as part of the conversation. */
  function describeQuestion(q, extra) {
    if (!q) return '';
    const lines = [];
    if (q.subject) lines.push('Subject: ' + q.subject);
    if (q.topic) lines.push('Topic: ' + q.topic);
    if (q.promptText || q.prompt) lines.push('Question: ' + (q.promptText || q.prompt));
    if (Array.isArray(q.options) && q.options.length) {
      lines.push('Options:');
      q.options.forEach((opt, i) => lines.push('  ' + String.fromCharCode(65 + i) + ') ' + opt));
    }
    if (q.answerText) lines.push('Correct answer: ' + q.answerText);
    else if (typeof q.answer === 'number' && Array.isArray(q.options)) {
      lines.push('Correct answer: ' + String.fromCharCode(65 + q.answer));
    }
    if (q.explanation) lines.push('The explanation the student has already been shown: ' + q.explanation);
    if (extra) lines.push(extra);
    return lines.join('\n');
  }

  /* A vocabulary or idiom card, described for the model. Deliberately includes
     the student's own definition as "already shown", so the reply adds to it
     instead of repeating the card back to them. No marks and no answer key:
     a Daily VARC paper may still be in progress. */
  function describeWordCard(card, kind) {
    if (!card) return '';
    const idiom = kind === 'idiom';
    const lines = [];
    lines.push(idiom ? 'Idiom or phrase: ' + card.term : 'Word: ' + card.term);
    if (card.pos) lines.push('Part of speech: ' + card.pos);
    if (!idiom && card.say) lines.push('Pronounced: ' + card.say);
    lines.push('Kind: ' + (idiom ? 'idiom/phrase' : 'vocabulary word'));
    if (card.meaning) lines.push('The definition the app has already shown: ' + card.meaning);
    if (card.usage) lines.push('The example sentence the app has already shown: ' + card.usage);
    if (card.synonyms && card.synonyms.length) {
      lines.push((idiom ? 'Similar phrases' : 'Synonyms') + ' already listed: ' + card.synonyms.join(', '));
    }
    lines.push('What the student wants: a fuller explanation than the card gives, with 2 to 4 example sentences.');
    return lines.join('\n');
  }

  /* Open the tutor on a word or idiom card and ask straight away. */
  function askAboutCard(card, opts) {
    const options = opts || {};
    const idiom = options.kind === 'idiom';
    open({
      mode: 'card',
      context: describeWordCard(card, options.kind),
      contextLabel: (idiom ? 'the idiom “' : 'the word “') + (card && card.term ? card.term : '') + '”',
      fast: true,
      ask: idiom
        ? 'Explain this idiom properly with 2 to 4 examples I can use in a sentence.'
        : 'Explain this word properly with 2 to 4 examples I can use in a sentence.',
      // Continues the conversation: a second word joins the same thread, so
      // "now use both in one sentence" makes sense.
      fresh: false,
    });
  }

  /* Ask about the thing on screen right now. Used by the in-question button. */
  function askAbout(question, opts) {
    const options = opts || {};
    open({
      context: describeQuestion(question, options.extra),
      contextLabel: options.label || 'the question on your screen',
      // Someone pressing this has already read one explanation and it did not
      // work, so the default ask is for a different one — not a blank box that
      // makes them describe the problem again.
      prefill: options.prefill
        || 'I did not understand the explanation. Please explain it in a simpler way, step by step.',
      /* `send` asks immediately instead of dropping the words into the box.
         Only the explanation buttons in mocks and practice set it: there the
         student has just pressed "ask" and has nothing to add, so making them
         press send as well is a second tap for no reason. Every existing
         caller is untouched and still lands in the box with focus. */
      ask: options.send ? options.prefill : undefined,
      // Continues the thread: a student often comes back to the same question.
    });
  }

  root.ORBIT_TUTOR = {
    open,
    close,
    ask: askAbout,
    askAboutCard,
    describeWordCard,
    send,
    runSelfCheck,
    describeQuestion,
    render: open,
    state,
    get lastError() { return lastError; },
  };

  function boot() {
    wire();
    setFab(true);
    // Show/hide with sign-in state, since the tutor needs an account.
    const a = auth();
    if (a && a.subscribe) {
      a.subscribe(() => { if (!state.open) setFab(true); });
    }
  }

  if (doc.readyState === 'loading') {
    doc.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();

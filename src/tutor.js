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

  const state = {
    open: false,
    chatId: null,
    messages: [],        // {role, content}
    sending: false,
    context: '',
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
  function formatInto(container, text) {
    const lines = String(text).split('\n');
    lines.forEach((line, i) => {
      if (i) container.append(doc.createElement('br'));
      let rest = line;
      // bold then code, repeatedly, left to right
      const pattern = /(\*\*[^*]+\*\*|`[^`]+`)/;
      while (rest.length) {
        const m = pattern.exec(rest);
        if (!m) { container.append(doc.createTextNode(rest)); break; }
        if (m.index) container.append(doc.createTextNode(rest.slice(0, m.index)));
        const token = m[0];
        if (token.startsWith('**')) {
          container.append(el('strong', '', token.slice(2, -2)));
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
      ['Explain factors and multiples with an easy example',
       'Why is my answer to this wrong?',
       'Shortcut for percentages in my head',
       'How do I read a passage faster?'].forEach((text) => {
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

  /* Ask the function through the Supabase client rather than hand-rolled fetch.
     The client builds the header set the gateway expects and surfaces Edge
     Function errors as readable messages instead of a bare TypeError, which is
     the difference between "could not be reached" and knowing why. */
  async function callFunction(bodyJson) {
    const a = auth();
    const db = a && a.client ? a.client() : null;
    if (db && typeof db.functions?.invoke === 'function') {
      const { data, error } = await db.functions.invoke('tutor', { body: bodyJson });
      if (error) {
        // FunctionsHttpError carries the response; read the server's own words.
        let detail = '';
        try {
          const ctx = error.context;
          if (ctx && typeof ctx.json === 'function') {
            const parsed = await ctx.json();
            detail = parsed && parsed.error ? parsed.error : '';
          } else if (ctx && ctx.body) {
            const parsed = JSON.parse(ctx.body);
            detail = parsed && parsed.error ? parsed.error : '';
          }
        } catch {}
        const err = new Error(detail || error.message || 'invoke failed');
        err.status = error.context && error.context.status;
        throw err;
      }
      return data;
    }
    // Fallback: no client available (not configured). Straight fetch, no
    // Content-Type, because that header is what the gateway refuses.
    const url = endpoint();
    const bearer = token();
    if (!url || !bearer) throw new Error('not signed in');
    const res = await fetch(url, {
      method: 'POST',
      headers: { Authorization: 'Bearer ' + bearer },
      body: JSON.stringify(bodyJson),
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) { const e = new Error(data.error || 'request failed'); e.status = res.status; throw e; }
    return data;
  }

  async function send(text) {
    const question = String(text || '').trim();
    if (!question || state.sending) return;

    if (!signedIn()) {
      setNotice('Sign in to ask the tutor. It is free, and your conversation is saved so you can come back to it.');
      return;
    }

    if (!token()) {
      setNotice('Sign in to ask the tutor.');
      return;
    }

    state.messages.push({ role: 'user', content: question });
    state.sending = true;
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
      });

      if (!data || !data.reply) {
        state.messages.pop();
        setNotice((data && data.error) || 'The tutor did not answer. Try again.');
        state.sending = false;
        renderLog();
        return;
      }

      if (data.chatId) state.chatId = data.chatId;
      state.messages.push({ role: 'assistant', content: data.reply || '' });
      setNotice('');
      state.sending = false;
      renderLog();
      await persistLast();
      if (typeof data.remaining === 'number' && data.remaining <= 5 && data.remaining > 0) {
        toast('You have ' + data.remaining + ' tutor questions left today.');
      }
      if (state.loadedList) refreshList();
    } catch (err) {
      state.messages.pop();
      state.sending = false;
      const offline = typeof navigator !== 'undefined' && navigator.onLine === false;
      const status = err && err.status ? ' (' + err.status + ')' : '';
      const message = err && err.message ? err.message : 'unknown error';
      const serverSaid = /sign in|allowance|too long|not found|switched on/i.test(message);
      setNotice(offline
        ? 'You are offline. Reconnect and ask again — your question is kept.'
        : serverSaid
          ? message
          : 'The tutor could not be reached' + status + '. Try again in a moment.');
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
    note.textContent = text || '';
    note.hidden = !text;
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
    setNotice('');
    renderLog();
    const input = $('#tutor-input');
    if (input) input.focus();
  }

  /* -------------------------------------------------------------- opening */
  function open(options) {
    const opts = options || {};
    const p = panel();
    if (!p) return;
    state.context = opts.context || '';

    if (opts.fresh !== false) {
      // Asking from a question starts a clean thread; asking from the home
      // screen continues where they left off.
      if (opts.context) { state.chatId = null; state.messages = []; }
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
      input.value = opts.prefill || '';
      setTimeout(() => input.focus(), 60);
    }
  }

  function close() {
    const p = panel();
    if (!p) return;
    p.hidden = true;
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
      fresh: true,
    });
  }

  root.ORBIT_TUTOR = {
    open,
    close,
    ask: askAbout,
    send,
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

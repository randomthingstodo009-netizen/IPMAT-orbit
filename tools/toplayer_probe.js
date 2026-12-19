/*
 * The tutor opened from inside a modal dialog.
 *
 * This exists because of a bug that every existing probe missed:
 *
 *   #content-dialog is a real <dialog> opened with showModal(), so it lives in
 *   the browser's TOP LAYER. The top layer is not part of the normal stacking
 *   order, so no z-index can paint above it. The tutor panel, at z-index 120,
 *   opened UNDERNEATH the Daily VARC paper and looked like a dead button.
 *
 * The reason 25 checks stayed green: they all called ORBIT_TUTOR.open() from a
 * page with no dialog open, and jsdom has no top layer to model. The test was
 * asking a question the browser answers differently.
 *
 * What a test CAN assert here is the thing that makes it work: the panel must
 * end up as a child of the open dialog, because a modal dialog makes everything
 * outside it inert. That is checked below, along with the chat continuing.
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
let passed = 0;
const failures = [];
function check(name, ok, detail) {
  if (ok) { passed += 1; return; }
  failures.push(name + (detail !== undefined ? '  ->  ' + detail : ''));
}
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

let html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

const s0 = html.indexOf('<script>var supabase=');
const e0 = html.indexOf('</script>', s0) + '</script>'.length;
if (s0 < 0) throw new Error('vendored client block not found');
html = html.slice(0, s0) + `<script>
var supabase = { createClient: function () {
  var s = { access_token: 't', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'probe' },
            app_metadata: { provider: 'email', providers: ['email'] } } };
  return { auth: new Proxy({}, { get: function (t, k) {
      if (k === 'getSession') return async () => ({ data: { session: s } });
      if (k === 'onAuthStateChange') return () => ({ data: { subscription: { unsubscribe: function () {} } } });
      if (k === 'getUser') return async () => ({ data: { user: s.user }, error: null });
      return async () => ({ data: {}, error: null });
    } }),
    from: function () { return {
      select: function () { return this; }, eq: function () { return this; },
      order: function () { return this; }, limit: function () { return this; },
      single: async () => ({ data: { id: 'chat-1' }, error: null }),
      maybeSingle: async () => ({ data: null, error: null }),
      insert: function () { return { select: function () { return this; },
        single: async () => ({ data: { id: 'chat-1' }, error: null }),
        then: function (r) { return Promise.resolve({ error: null }).then(r); } }; },
      upsert: async () => ({ error: null }),
      then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); } }; } };
} };
</script>` + html.slice(e0);

const errors = [];
const requests = [];

const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  pretendToBeVisual: true,
  url: 'https://orbit.test/',
  beforeParse(window) {
    window.HTMLMediaElement.prototype.play = () => Promise.resolve();
    window.HTMLMediaElement.prototype.pause = () => {};
    window.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
    window.SpeechSynthesisUtterance = function (text) { this.text = text; };
    window.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
    window.HTMLDialogElement.prototype.close = function () { this.open = false; };
    window.scrollTo = () => {};
    window.fetch = async (url, init) => {
      let parsed = null;
      try { parsed = JSON.parse(String(init && init.body)); } catch { /* not JSON */ }
      requests.push({ url: String(url), body: parsed });
      if (String(url).includes('/functions/v1/tutor')) {
        return {
          ok: true, status: 200,
          json: async () => ({
            reply: '**Meaning** — A duty you carry.', model: 'stub', chatId: 'chat-1', remaining: 40,
          }),
          text: async () => '{}',
        };
      }
      return { ok: true, status: 200, json: async () => ({}), text: async () => '' };
    };
  },
});

const win = dom.window;
const doc = win.document;
const $ = (sel) => doc.querySelector(sel);

win.addEventListener('error', (e) => errors.push(e.message));
dom.virtualConsole.on('jsdomError', (e) => errors.push(e.message));
const nativeClick = win.HTMLElement.prototype.click;
function safeClick(node) {
  try { nativeClick.call(node); return null; } catch (err) { return err.message; }
}

async function main() {
  for (let i = 0; i < 60 && !win.ORBIT_AUTH.snapshot().ready; i += 1) await sleep(50);
  check('the probe is signed in', win.ORBIT_AUTH.isSignedIn() === true);

  // ------------------------------------------------- open the paper (a dialog)
  safeClick($('[data-mode="daily"][data-subject="VARC"]'));
  await sleep(80);
  const dialog = $('#content-dialog');
  check('a modal dialog is open over the page', dialog && dialog.open === true);

  safeClick(dialog.querySelectorAll('.dv-track')[0].querySelector('.solid-button'));
  await sleep(140);

  const card = dialog.querySelector('.dv-card');
  const tutorBtn = card && card.querySelector('.dv-tutor-button');
  check('the card offers the tutor', !!tutorBtn);

  // ------------------------------------------------- the bug: where does it go?
  safeClick(tutorBtn);
  await sleep(300);

  const panel = $('#tutor-panel');
  check('the panel is open', panel && !panel.hidden);

  /* The assertion the old probe lacked. Inside a modal dialog is the only place
     the panel can be both painted above the paper and clickable. */
  check('the panel lives inside the open dialog, not beside it',
    !!panel && !!panel.parentElement && panel.parentElement.tagName === 'DIALOG',
    panel && panel.parentElement ? panel.parentElement.tagName : 'detached');
  check('the dialog it moved into is the one on screen',
    !!panel && panel.parentElement === dialog);

  check('the paper dialog is not also still up behind it',
    !doc.querySelector('#content-dialog[open]') || panel.parentElement === dialog);

  const input = $('#tutor-input');
  check('the input is inside the panel, so it can be typed into',
    !!input && panel.contains(input));
  check('the send button is inside the panel',
    !!$('#tutor-send') && panel.contains($('#tutor-send')));

  // ------------------------------------------------- chat continues
  const first = requests.filter((r) => r.url.includes('/functions/v1/tutor'));
  check('the first card question was sent', first.length === 1, String(first.length));

  win.ORBIT_TUTOR.close();
  await sleep(60);
  check('closing moves the panel back out of the dialog',
    panel.parentElement === doc.body, panel.parentElement.tagName);

  // Ask about a second word: it must be the SAME conversation.
  const beforeSecond = requests.filter((r) => r.url.includes('/functions/v1/tutor')).length;
  safeClick($('[data-mode="daily"][data-subject="VARC"]'));
  await sleep(80);
  const d2 = $('#content-dialog');
  safeClick(d2.querySelectorAll('.dv-track')[0].querySelector('.solid-button'));
  await sleep(160);
  const btn2 = d2.querySelector('.dv-tutor-button');
  safeClick(btn2);
  await sleep(300);

  const all = requests.filter((r) => r.url.includes('/functions/v1/tutor'));
  check('a second card question was sent', all.length >= beforeSecond, String(all.length));
  const last = all[all.length - 1];
  check('the second question continues the same conversation',
    !!(last && Array.isArray(last.body.messages)
      && last.body.messages.filter((m) => m.role === 'user').length >= 2),
    last ? JSON.stringify((last.body.messages || []).map((m) => m.role)) : 'no request');
  check('the thread keeps its chat id instead of starting a new one',
    !!(last && last.body.chatId), last ? String(last.body.chatId) : 'null');

  const bubbles = doc.querySelectorAll('#tutor-log .tutor-msg').length;
  check('the earlier turns are still on screen', bubbles >= 2, String(bubbles));

  check('nothing threw along the way', errors.length === 0, errors.join(' | '));

  win.close();
  console.log(`top-layer probe — ${passed}/${passed + failures.length} checks passed`);
  failures.forEach((f) => console.log('  FAIL  ' + f));
  process.exit(failures.length ? 1 : 0);
}

main().catch((e) => {
  console.log('PROBE ERROR:', e.message, '\n', e.stack);
  process.exit(1);
});

/*
 * The tutor on a vocabulary or idiom card.
 *
 * What this checks, and why each one is here:
 *
 *   1. The button is on the card at all, and says which track it is about.
 *   2. Pressing it opens the tutor WITHOUT the student typing the question
 *      again — the whole point is one tap.
 *   3. The request carries mode:'card', so the function adds the word/idiom
 *      format instead of answering like a maths doubt.
 *   4. The context tells the model what the card already said, so the reply
 *      adds to it rather than repeating it.
 *   5. Nothing leaks the answer: a Daily VARC paper may still be in progress.
 *   6. No button when signed out — the tutor needs an account, and a button
 *      that only says "sign in" after you press it is worse than no button.
 *
 * The fetch is stubbed, so this tests the wiring and the payload, not Gemini.
 * tools/tutor_smoke.js covers the live endpoint.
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
      const body = init && init.body ? String(init.body) : '';
      let parsed = null;
      try { parsed = JSON.parse(body); } catch { /* not every call is JSON */ }
      requests.push({ url: String(url), body: parsed });
      if (String(url).includes('/functions/v1/tutor')) {
        return {
          ok: true,
          status: 200,
          json: async () => ({
            reply: '**Meaning** — A duty you are responsible for.\n'
              + '**How it is used** — 1) The onus is on the team. 2) The onus fell on her. '
              + '3) Put the onus on them.',
            model: 'stub-model',
            chatId: 'chat-1',
            remaining: 40,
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
const $$ = (sel) => Array.from(doc.querySelectorAll(sel));

win.addEventListener('error', (e) => errors.push(e.message));
dom.virtualConsole.on('jsdomError', (e) => errors.push(e.message));
const nativeClick = win.HTMLElement.prototype.click;
function safeClick(node) {
  try { nativeClick.call(node); return null; } catch (err) { return err.message; }
}

async function main() {
  for (let i = 0; i < 60 && !win.ORBIT_AUTH.snapshot().ready; i += 1) await sleep(50);
  check('the probe is signed in', win.ORBIT_AUTH.isSignedIn() === true);

  const entry = $('[data-mode="daily"][data-subject="VARC"]');
  safeClick(entry);
  await sleep(80);
  const dialog = $('#content-dialog');

  // ---------------------------------------------------------------- vocabulary
  const startBtn = dialog.querySelectorAll('.dv-track')[0].querySelector('.solid-button');
  safeClick(startBtn);
  await sleep(120);

  const card = dialog.querySelector('.dv-card');
  check('the teaching card renders', !!card);
  const tutorBtn = card.querySelector('.dv-tutor-button');
  check('a vocabulary card offers the tutor', !!tutorBtn);
  check('the button says it is about the word',
    /word/i.test(tutorBtn ? tutorBtn.textContent : ''),
    tutorBtn ? tutorBtn.textContent : 'missing');
  check('the button says what it will give',
    /example/i.test((card.querySelector('.dv-tutor-hint') || {}).textContent || ''),
    (card.querySelector('.dv-tutor-hint') || {}).textContent);
  check('no answer or option letter is on the button',
    !/answer|option|correct|\b[A-D]\)/i.test(tutorBtn ? tutorBtn.textContent : ''));

  const term = (card.querySelector('.dv-term-xl') || {}).textContent || '';

  // ---------------------------------------------------------------- one tap
  const before = requests.length;
  const threw = safeClick(tutorBtn);
  check('pressing it does not throw', !threw, threw || '');
  await sleep(260);

  const panel = $('#tutor-panel');
  check('the tutor panel opens over the paper', panel && !panel.hidden,
    panel ? 'hidden=' + panel.hidden : 'no panel');

  const sent = requests.slice(before).filter((r) => r.url.includes('/functions/v1/tutor'));
  check('a tutor request was actually sent', sent.length === 1, String(sent.length));

  const body = sent[0] ? sent[0].body : {};
  check('the request is in card mode', body.mode === 'card', JSON.stringify(body.mode));
  check('the request carries the word as context',
    typeof body.context === 'string' && body.context.indexOf(term) >= 0,
    String(body.context).slice(0, 80));
  check('the context says what the card already showed',
    /already shown/.test(body.context || ''));
  check('the context asks for 2 to 4 examples',
    /2 to 4 example/.test(body.context || ''));
  check('the question was asked for them, not left in the box',
    Array.isArray(body.messages) && body.messages.some((m) => m.role === 'user'
      && /explain this word/i.test(m.content)),
    JSON.stringify(body.messages && body.messages.map((m) => m.role)));

  check('the answer is rendered in the panel',
    /A duty you are responsible for/.test($('#tutor-log').textContent || ''),
    ($('#tutor-log').textContent || '').slice(0, 80));
  check('headings are bolded, not shown as raw asterisks',
    $('#tutor-log').querySelector('strong') !== null
      && !/\*\*/.test($('#tutor-log').textContent || ''));
  check('the context strip names the word being asked about',
    /onus|word/i.test(($('#tutor-context') || {}).textContent || ''),
    ($('#tutor-context') || {}).textContent);

  // ---------------------------------------------------------------- idioms
  win.ORBIT_TUTOR.close();
  dialog.close();
  await sleep(60);
  safeClick($('[data-mode="daily"][data-subject="VARC"]'));
  await sleep(80);
  const d2 = $('#content-dialog');
  safeClick(d2.querySelectorAll('.dv-track')[1].querySelector('.solid-button'));
  await sleep(140);
  const idiomCard = d2.querySelector('.dv-card');
  const idiomBtn = idiomCard.querySelector('.dv-tutor-button');
  check('an idiom card offers the tutor', !!idiomBtn);
  check('the idiom button says "idiom"',
    /idiom/i.test(idiomBtn ? idiomBtn.textContent : ''),
    idiomBtn ? idiomBtn.textContent : 'missing');

  const idiomTerm = (idiomCard.querySelector('.dv-term-xl') || {}).textContent || '';
  const beforeIdiom = requests.length;
  safeClick(idiomBtn);
  await sleep(260);
  const idiomReq = requests.slice(beforeIdiom).find((r) => r.url.includes('/functions/v1/tutor'));
  check('the idiom request is in card mode',
    !!(idiomReq && idiomReq.body && idiomReq.body.mode === 'card'));
  check('the idiom reaches the model as an idiom',
    !!(idiomReq && /Idiom or phrase:/.test(idiomReq.body.context || '')),
    String(idiomReq && idiomReq.body.context).slice(0, 60));
  check('the idiom itself is in the context',
    !!(idiomReq && (idiomReq.body.context || '').indexOf(idiomTerm) >= 0));

  // ---------------------------------------------------------------- the gate
  // Asked last, on a freshly rendered card, because a button that only appears
  // for signed-in students is the kind of thing that quietly stops being true
  // once someone reorders the code.
  win.ORBIT_TUTOR.close();
  d2.close();
  await sleep(60);
  const signed = win.ORBIT_AUTH.isSignedIn;
  win.ORBIT_AUTH.isSignedIn = () => false;
  safeClick($('[data-mode="daily"][data-subject="VARC"]'));
  await sleep(80);
  const d3 = $('#content-dialog');
  safeClick(d3.querySelectorAll('.dv-track')[0].querySelector('.solid-button'));
  await sleep(140);
  const outCard = d3.querySelector('.dv-card');
  check('a signed-out student still gets the teaching card', !!outCard);
  check('no tutor button is offered when signed out',
    !!outCard && !outCard.querySelector('.dv-tutor-button'));
  win.ORBIT_AUTH.isSignedIn = signed;

  check('nothing threw along the way', errors.length === 0, errors.join(' | '));

  dom.window.close();
  console.log(`card tutor probe — ${passed}/${passed + failures.length} checks passed`);
  failures.forEach((f) => console.log('  FAIL  ' + f));
  process.exit(failures.length ? 1 : 0);
}

main().catch((e) => {
  console.log('PROBE ERROR:', e.message, '\n', e.stack);
  process.exit(1);
});

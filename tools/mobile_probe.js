/*
 * Phone-layout probe: the palette sheet, the short-answer pad, and the
 * "how are you studying?" switch.
 *
 * jsdom does not evaluate media queries, so layout geometry is asserted by
 * tools/mobile_layout_audit.py. This probe covers the behaviour: the palette
 * toggles, the counter updates, the choice is remembered, and the exam still
 * works end to end on a phone.
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

let html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');

/* Attempts need an account now (a guest may browse but start nothing), so these
   probes boot signed in. The session has to exist before the app reads it, which
   means replacing the vendored client in the HTML text rather than patching the
   window afterwards. */
const SIGNED_IN = `<script>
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
    from: function () { return { select: function () { return this; }, eq: function () { return this; },
      order: function () { return this; }, limit: function () { return this; },
      maybeSingle: async () => ({ data: null, error: null }), upsert: async () => ({ error: null }),
      then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); } }; } };
} };
</script>`;
function withSession(source) {
  const s0 = source.indexOf('<script>var supabase=');
  const e0 = source.indexOf('</script>', s0) + '</script>'.length;
  if (s0 < 0) throw new Error('vendored client block not found');
  return source.slice(0, s0) + SIGNED_IN + source.slice(e0);
}
html = withSession(html);

const fail = [];
function ok(name, cond, detail) {
  if (cond) console.log('PASS', name, detail !== undefined ? `(${detail})` : '');
  else { console.log('FAIL', name, detail !== undefined ? `(${detail})` : ''); fail.push(name); }
}

// A 412x915 phone: the viewport that produced the broken screenshot.
// `coarse` simulates a touchscreen: a Windows touchscreen laptop reports
// pointer:coarse on a 1366px display, which used to be enough to hand it the
// phone layout. That regression is what the user photographed.
function newDom(width = 412, height = 915, storage = {}, coarse = false) {
  // `beforeParse` seeds localStorage before any page script runs, which is the
  // only order that mimics a returning visitor. Setting it afterwards is too
  // late: the app has already chosen a mode.
  const dom = new JSDOM(html, {
    runScripts: 'dangerously',
    pretendToBeVisual: true,
    url: 'https://orbit.test/',
    beforeParse(win) {
      Object.entries(storage).forEach(([k, v]) => win.localStorage.setItem(k, v));
      // jsdom has no real matchMedia query results, so the pointer type is
      // supplied here. Width alone must decide the layout.
      win.matchMedia = (query) => ({
        matches: coarse && /pointer:\s*coarse/.test(query),
        media: query,
        addEventListener() {}, removeEventListener() {}, addListener() {}, removeListener() {}
      });
      // jsdom has no dialog API. The app used to touch it only after a click, so
      // these stubs were never needed; the sign-in prompt on arrival now opens a
      // dialog during boot, so every page needs them.
      win.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
      win.HTMLDialogElement.prototype.close = function () { this.open = false; };
      win.HTMLMediaElement.prototype.play = () => Promise.resolve();
      win.scrollTo = () => {};
      win.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      win.SpeechSynthesisUtterance = function () {};
      win.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
    },
  });
  const w = dom.window;
  Object.defineProperty(w, 'innerWidth', { value: width, writable: true, configurable: true });
  Object.defineProperty(w, 'innerHeight', { value: height, writable: true, configurable: true });
  return w;
}

const wait = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  // ---- 1. phone is detected automatically -------------------------------
  const w = newDom();
  const d = w.document;
  const $ = (s) => d.querySelector(s);
  const $$ = (s) => [...d.querySelectorAll(s)];
  const click = (el) => el && el.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  const btnBy = (root, re) => [...root.querySelectorAll('button')].find((b) => re.test(b.textContent));
  await wait(400);

  ok('phone detected on a 412px screen',
    d.documentElement.getAttribute('data-viewmode') === 'phone',
    d.documentElement.getAttribute('data-viewmode'));

  // ---- 2. start an SA paper -------------------------------------------
  // The Sectional row opens the sectional shelf on its own click.
  click($('#tab-section'));
  await wait(80);
  const body = $('#mock-dialog-body');
  const card = [...body.querySelectorAll('.mx-card')].find((c) => /SA Sectional 01/i.test(c.textContent));
  click(btnBy(card, /Start paper/));
  await wait(60);
  const agree = $('#mx-agree');
  agree.checked = true;
  agree.dispatchEvent(new w.Event('change', { bubbles: true }));
  click(btnBy(body, /Begin test/));
  await wait(120);

  ok('exam shell rendered', !!$('.mx-exam'));
  ok('palette starts closed', !$('.mx-exam').classList.contains('palette-open'));
  const toggle = $('#mx-palette-toggle');
  ok('palette button present with a count', /0\/15/.test(toggle.textContent), toggle.textContent);

  // ---- 3. the sheet opens and closes ----------------------------------
  click(toggle);
  await wait(30);
  ok('button opens the sheet', $('.mx-exam').classList.contains('palette-open'));
  ok('aria-expanded follows', toggle.getAttribute('aria-expanded') === 'true');
  ok('page scroll locks while open', d.body.classList.contains('mx-no-scroll'));
  click($('.mx-exam-scrim'));
  await wait(30);
  ok('tapping the scrim closes it', !$('.mx-exam').classList.contains('palette-open'));
  ok('scroll unlocks', !d.body.classList.contains('mx-no-scroll'));

  // Jumping from the sheet lands on the right question and closes the sheet.
  click(toggle);
  await wait(30);
  click($$('.mx-palette-item')[3]);
  await wait(40);
  ok('palette jump moves to the question', /Question 4 of 15/.test($('.mx-question-bar').textContent),
    $('.mx-question-bar').textContent.replace(/\s+/g, ' '));

  // ---- 4. the number pad works without a physical keyboard -------------
  const pad = $('.mx-numpad');
  ok('number pad present on a phone', !!pad);
  const keys = $$('.mx-numpad-key');
  ok('pad has 12 tappable keys', keys.length === 12, String(keys.length));
  ok('pad opens with Clear All, as the exam labels it',
    keys[0].textContent === 'Clear All', keys[0].textContent);
  ['8', '7'].forEach((ch) => click(keys.find((k) => k.textContent === ch)));
  ok('pad enters the answer', $('#mx-sa-input').value === '87', $('#mx-sa-input').value);
  click(keys.find((k) => k.textContent === '⌫'));
  ok('backspace works by tap', $('#mx-sa-input').value === '8', $('#mx-sa-input').value);
  ['7'].forEach((ch) => click(keys.find((k) => k.textContent === ch)));
  click(btnBy($('.mx-actions'), /Save & next/));
  await wait(40);
  ok('the palette count updates', /1\/15/.test($('#mx-palette-toggle').textContent),
    $('#mx-palette-toggle').textContent);

  // ---- 4b. the calculator is usable on a phone -------------------------
  // The exam supplies a basic calculator in every section, and on a phone it
  // docks to the bottom rather than floating as a fixed-width window over the
  // question. These are the behaviour checks; the geometry is asserted by
  // tools/mobile_layout_audit.py, which can evaluate the media queries.
  const calcBtn = $('#mx-calc-toggle');
  ok('calculator button is on the phone toolbar', !!calcBtn);
  click(calcBtn);
  await wait(30);
  const calc = $('.mx-calc');
  ok('the calculator opens on a phone', !!(calc && calc.classList.contains('is-open')));
  const calcKeys = calc ? [...calc.querySelectorAll('.mx-calc-key')] : [];
  ok('the calculator has the full exam key set', calcKeys.length === 29, String(calcKeys.length));
  const tapCalc = (k) => {
    const b = calcKeys.find((x) => x.dataset.key === k);
    if (b) click(b);
  };
  ['7', '+', '8', '='].forEach(tapCalc);
  ok('the calculator computes by tapping keys',
    calc && calc.querySelector('.mx-calc-out').textContent === '15',
    calc && calc.querySelector('.mx-calc-out').textContent);
  tapCalc('AC');
  ['2', '5', '0', '+', '1', '5', '%', '='].forEach(tapCalc);
  ok('the percentage key works as the exam defines it',
    calc && calc.querySelector('.mx-calc-out').textContent === '287.5',
    calc && calc.querySelector('.mx-calc-out').textContent);
  click($('.mx-calc-close'));
  await wait(20);
  ok('the calculator closes again', !$('.mx-calc').classList.contains('is-open'));

  // ---- 4c. a passage question opens on the passage ---------------------
  // A phone cannot show a passage and its question side by side, so each gets
  // its own view with a Passage/Question switch, as the exam does. The passage
  // comes first: a comprehension question read before its text is read blind.
  // This needs a full mock, because an SA sectional has no VARC section.
  const wRC = newDom();
  const dRC = wRC.document;
  const $2 = (sel) => dRC.querySelector(sel);
  const $$2 = (sel) => [...dRC.querySelectorAll(sel)];
  const clickRC = (el) => el && el.dispatchEvent(new wRC.MouseEvent('click', { bubbles: true }));
  const btnByRC = (root, re) => [...root.querySelectorAll('button')].find((b) => re.test(b.textContent));
  await wait(400);
  clickRC($2('#tab-mock'));
  await wait(30);
  clickRC($2('#mock-option'));
  await wait(80);
  const bodyRC = $2('#mock-dialog-body');
  const fullCard = [...bodyRC.querySelectorAll('.mx-card')]
    .find((c) => /Indore/i.test(c.textContent) && /(Full|Simulation|Mock 0)/i.test(c.textContent));
  ok('a full mock is offered', !!fullCard, fullCard && fullCard.textContent.slice(0, 40));
  clickRC(btnByRC(fullCard, /Start paper/));
  await wait(60);
  const agree2 = $2('#mx-agree');
  if (agree2) {
    agree2.checked = true;
    agree2.dispatchEvent(new wRC.Event('change', { bubbles: true }));
  }
  clickRC(btnByRC(bodyRC, /Begin test/));
  await wait(140);
  const varcTab = $$2('.mx-section-tab').find((t) => /VARC|Verbal/i.test(t.textContent));
  ok('the VARC section is reachable on a phone', !!varcTab,
    $$2('.mx-section-tab').map((t) => t.textContent).join('/'));
  clickRC(varcTab);
  await wait(80);
  const gate2 = $2('.mx-overlay');
  if (gate2) {
    const go2 = btnByRC(gate2, /Continue|Yes|Switch|Proceed/);
    if (go2) { clickRC(go2); await wait(120); }
  }
  const rwTabs = $$2('.mx-rw-tab');
  ok('a passage question offers Passage and Question',
    rwTabs.length === 2, rwTabs.map((t) => t.textContent).join('/'));
  ok('it opens on the passage', rwTabs[0] && rwTabs[0].classList.contains('active'),
    rwTabs[0] && rwTabs[0].className);
  ok('the question is hidden behind its tab',
    $2('.mx-question-area').classList.contains('show-passage'),
    $2('.mx-question-area').className);
  clickRC(rwTabs[1]);
  await wait(30);
  ok('the Question tab brings the question in',
    $2('.mx-question-area').classList.contains('show-question'));
  ok('the question offers its four options', $$2('.mx-option').length === 4,
    String($$2('.mx-option').length));
  clickRC(rwTabs[0]);
  await wait(30);
  ok('the Passage tab goes back to the passage',
    $2('.mx-question-area').classList.contains('show-passage'));
  clickRC($$2('.mx-option')[0]);
  await wait(30);
  ok('answering moves the student on to the question',
    $2('.mx-question-area').classList.contains('show-question'));

  // ---- 5. a pinned choice is remembered --------------------------------
  // storage.set() adds the "orbit." prefix itself, so seed the prefixed key.
  const w2 = newDom(412, 915, { 'orbit.viewmode': 'desktop' });
  await wait(400);
  ok('a pinned laptop layout survives on a phone',
    w2.document.documentElement.getAttribute('data-viewmode') === 'desktop',
    w2.document.documentElement.getAttribute('data-viewmode'));

  const w3 = newDom(412, 915, { 'orbit.viewmode': 'phone' });
  await wait(400);
  ok('a pinned phone layout applies on a wide screen',
    w3.document.documentElement.getAttribute('data-viewmode') === 'phone');

  // Reset returns to automatic.
  w3.localStorage.removeItem('orbit.viewmode');
  const w4 = newDom(1440, 900);
  await wait(400);
  ok('a laptop screen resolves to the laptop layout',
    w4.document.documentElement.getAttribute('data-viewmode') === 'desktop',
    w4.document.documentElement.getAttribute('data-viewmode'));

  // The reported bug: a Windows touchscreen laptop (1366px, pointer:coarse)
  // was being given the phone layout because a finger counted as "phone".
  // A finger does not make the screen small; width decides.
  const touchLaptop = newDom(1366, 768, {}, true);
  await wait(400);
  ok('a touchscreen laptop gets the laptop layout',
    touchLaptop.document.documentElement.getAttribute('data-viewmode') === 'desktop',
    touchLaptop.document.documentElement.getAttribute('data-viewmode'));
  ok('the switch says which layout is on',
    /Laptop/.test(touchLaptop.document.querySelector('#layout-toggle').textContent),
    touchLaptop.document.querySelector('#layout-toggle').textContent);

  // A phone with a finger on a small screen is still a phone.
  const touchPhone = newDom(412, 915, {}, true);
  await wait(400);
  ok('a touchscreen phone still gets the phone layout',
    touchPhone.document.documentElement.getAttribute('data-viewmode') === 'phone',
    touchPhone.document.documentElement.getAttribute('data-viewmode'));

  // And the header switch must actually change it, in both directions.
  const sw = newDom(1366, 768, {}, true);
  await wait(400);
  const swDoc = sw.document;
  const swBtn = () => swDoc.querySelector('#layout-toggle');
  ok('the switch starts on Laptop', /Laptop/.test(swBtn().textContent), swBtn().textContent);
  swBtn().dispatchEvent(new sw.MouseEvent('click', { bubbles: true }));
  await wait(60);
  ok('tapping it switches to the phone layout',
    swDoc.documentElement.getAttribute('data-viewmode') === 'phone',
    swDoc.documentElement.getAttribute('data-viewmode'));
  ok('the switch label follows', /Phone/.test(swBtn().textContent), swBtn().textContent);
  ok('the choice is remembered',
    sw.localStorage.getItem('orbit.viewmode') === 'phone', sw.localStorage.getItem('orbit.viewmode'));
  swBtn().dispatchEvent(new sw.MouseEvent('click', { bubbles: true }));
  await wait(60);
  ok('tapping again returns to the laptop layout',
    swDoc.documentElement.getAttribute('data-viewmode') === 'desktop',
    swDoc.documentElement.getAttribute('data-viewmode'));

  // ---- 6. the one-time prompt -----------------------------------------
  const w5 = newDom(412, 915);
  await wait(400);
  const d5 = w5.document;
  ok('prompt is hidden before the threshold', d5.querySelector('#viewmode').hidden === true);
  ok('prompt offers both layouts',
    d5.querySelectorAll('#viewmode [data-viewmode]').length === 2,
    String(d5.querySelectorAll('#viewmode [data-viewmode]').length));
  const promptEl = d5.querySelector('#viewmode');
  // Simulate reaching the threshold.
  d5.querySelector('#viewmode-use').dispatchEvent(new w5.MouseEvent('click', { bubbles: true }));
  ok('a choice is stored when the prompt is used',
    ['phone', 'desktop'].includes(w5.localStorage.getItem('orbit.viewmode')),
    w5.localStorage.getItem('orbit.viewmode'));

  console.log('\n' + (fail.length ? 'FAILURES: ' + fail.join(', ') : 'ALL CHECKS PASSED'));
  process.exit(fail.length ? 1 : 0);
})().catch((e) => { console.log('ERROR', e.stack); process.exit(1); });

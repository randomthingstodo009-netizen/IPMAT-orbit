/*
 * Sectional QA probe: the six new papers (request 38) on the shelf, inside the
 * exam shell, and the candidate block the reference screen shows.
 *
 * What this proves, and why each check exists:
 *   - the six sets sit on the Practice / QA shelf as real sectional cards, in
 *     their own area, with the 30q · 40m meta the papers were specified with;
 *   - every id in every paper resolves to a bank entry that is a 4-option MCQ
 *     with a valid key and all three explanation tiers, because the analysis
 *     screen reads explanation, shortcut and trap;
 *   - the exam engine runs a new paper without any special case — options
 *     render, a choice survives, the palette counts 30;
 *   - the sidebar shows the signed-in person's initials and name and nothing of
 *     their account: no email, no sign-in provider.
 *
 * The probe boots signed in and clicks the real UI rather than calling module
 * functions, so it fails if the shelf or the exam shell regresses.
 *
 * Run from the repo root after `python3 build.py`:
 *   NODE_PATH=/home/user/domtest/node_modules node tools/sectional_qa_probe.js
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

let html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');

// Attempts need an account, so the probe boots signed in. The session must
// exist before the app reads it, which means replacing the vendored client in
// the HTML text rather than patching the window afterwards.
const SIGNED_IN = `<script>
var supabase = { createClient: function () {
  var s = { access_token: 't', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'Rajat Agrawal' },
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
const open = html.indexOf('<script>var supabase=');
if (open < 0) throw new Error('vendored client block not found');
const close = html.indexOf('</script>', open) + '</script>'.length;
html = html.slice(0, open) + SIGNED_IN + html.slice(close);

const fail = [];
function ok(name, cond, detail) {
  if (cond) console.log('PASS', name, detail !== undefined ? `(${detail})` : '');
  else { console.log('FAIL', name, detail !== undefined ? `(${detail})` : ''); fail.push(name); }
}

const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  pretendToBeVisual: true,
  url: 'https://orbit.test/',
  beforeParse(win) {
    win.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
    win.HTMLDialogElement.prototype.close = function () { this.open = false; };
    win.HTMLMediaElement.prototype.play = () => Promise.resolve();
    win.scrollTo = () => {};
    win.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
    win.SpeechSynthesisUtterance = function () {};
    win.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
  }
});
const w = dom.window;
const d = w.document;
const $ = (s) => d.querySelector(s);
const $$ = (s) => [...d.querySelectorAll(s)];
const click = (el) => el && el.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  await wait(600);

  // ---- 1. the data itself ------------------------------------------------
  const DATA = w.ORBIT_MOCK_DATA;
  const qa = DATA.practice.find((p) => p.stream === 'QA');
  const area = qa.groups.find((g) => g.group === 'Sectional Mocks');
  ok('a Sectional Mocks area exists on the QA shelf', !!area);
  // Counted against the published data, not against a number written here: a
  // ninth and tenth paper are a fact about the content, not about the shelf.
  const PUBLISHED = area ? area.items.length : 0;
  ok('the shelf holds every published paper', PUBLISHED >= 8, PUBLISHED);

  let bad = 0;
  (area ? area.items : []).forEach((set) => {
    const ids = set.sections[0].questionIds;
    if (set.questionCount !== 30 || ids.length !== 30) bad += 1;
    if (set.durationMin !== 40) bad += 1;
    if (set.sections[0].qtype !== 'mcq') bad += 1;
    ids.forEach((qid) => {
      const q = DATA.bank[qid];
      if (!q) { bad += 1; return; }
      if (q.qtype !== 'mcq' || q.options.length !== 4) bad += 1;
      if (!Number.isInteger(q.answer) || q.answer < 0 || q.answer > 3) bad += 1;
      if (!q.explanation || !q.shortcut || !q.trap) bad += 1;
    });
  });
  ok('every paper is 30 MCQs / 40 min and every key resolves', bad === 0, bad + ' problems');

  // ---- 2. the shelf ------------------------------------------------------
  click($('[data-mode="practice"][data-subject="QA"]'));
  await wait(400);
  const body = $('#mock-dialog-body');
  ok('the practice catalogue opened', !!body);
  const tile = [...body.querySelectorAll('.mx-area-tile')]
    .find((t) => /Sectional Mocks/.test(t.textContent));
  ok('the papers get their own area tile', !!tile);
  ok('the tile advertises its own paper and question counts',
    new RegExp(`${PUBLISHED} papers`).test(tile.textContent)
    && new RegExp(`${PUBLISHED * 30} questions`).test(tile.textContent),
    tile.textContent.replace(/\s+/g, ' ').slice(0, 120));

  click(tile);
  await wait(250);
  const cards = [...body.querySelectorAll('.mx-pc-card, .mx-card')]
    .filter((c) => /Sectional QA \d\d/.test(c.textContent));
  ok('every paper renders a card on the shelf', cards.length === PUBLISHED, cards.length);
  ok('each card is badged Sectional with 30q · 40m',
    cards.every((c) => /Sectional/.test(c.textContent) && /30q · 40m/.test(c.textContent)));

  // ---- 3. the exam engine runs one of them -------------------------------
  const first = cards.find((c) => /Sectional QA 01/.test(c.textContent));
  click([...first.querySelectorAll('button')].find((b) => /Start paper/.test(b.textContent)));
  await wait(250);
  const agree = $('#mx-agree');
  if (agree) { agree.checked = true; agree.dispatchEvent(new w.Event('change', { bubbles: true })); }
  click([...body.querySelectorAll('button')].find((b) => /Begin test/.test(b.textContent)));
  await wait(300);

  ok('the exam shell opened', !!$('.mx-exam'));
  ok('the palette lists all 30 questions', $$('.mx-palette-item').length === 30,
    $$('.mx-palette-item').length);
  const opts = $$('.mx-option');
  ok('a question renders four options', opts.length === 4, opts.length);
  ok('the letter blocks read A to D',
    opts.map((o) => o.querySelector('.mx-option-letter').textContent).join('') === 'ABCD');
  click(opts[1]);
  await wait(60);
  ok('the chosen option is highlighted', opts[1].classList.contains('chosen'));
  ok('only one option is chosen at a time', $$('.mx-option.chosen').length === 1);

  // ---- 4. the candidate block -------------------------------------------
  const cand = $('.mx-candidate');
  ok('the sidebar shows the candidate block', !!cand);
  ok('the avatar carries the initials',
    $('.mx-candidate-avatar') && $('.mx-candidate-avatar').textContent === 'RA',
    $('.mx-candidate-avatar') && $('.mx-candidate-avatar').textContent);
  ok('the candidate name is shown',
    $('.mx-candidate-name') && /Rajat Agrawal/.test($('.mx-candidate-name').textContent));
  const sideText = $('.mx-exam-side').textContent;
  ok('no email address in the sidebar', !/probe@example/.test(sideText));
  ok('no sign-in provider in the sidebar', !/email|google|github/i.test(sideText));

  // ---- 5. the same papers must also be reachable from the Sectional tab ----
  // This is the regression the user reported: the six papers existed on the
  // Practice shelf but the Sectional tab only knew about the SA block.
  // The Sectional row opens the sectional shelf directly.
  click($('#tab-section'));
  await wait(200);
  const catBody = $('#mock-dialog-body');
  const streams = $$('.mx-stream-tab').map((t) => t.textContent.split(' ')[0]);
  ok('the sectional tab offers QA, VARC and LRDI', streams.join(',') === 'QA,VARC,LRDI', streams.join(','));
  ok('RC is not a section of its own', !streams.includes('RC'));
  const blocks = $$('.mx-block-tab').map((t) => t.textContent.split(' ')[0]);
  ok('QA is split into its SA and MCQ blocks', blocks.join(',') === 'SA,MCQ', blocks.join(','));
  const mcqTab = $$('.mx-block-tab').find((t) => /MCQ/.test(t.textContent));
  click(mcqTab);
  await wait(250);
  const sectionCards = $$('.mx-card').filter((c) => /Sectional QA \d\d/.test(c.textContent));
  ok('the MCQ block lists every paper', sectionCards.length === PUBLISHED, sectionCards.length);
  ok('each lists 30 questions at 40 minutes',
    sectionCards.every((c) => /30 questions/.test(c.textContent) && /40 min/.test(c.textContent)));
  const fromTab = sectionCards.find((c) => /Sectional QA 01/.test(c.textContent));
  click([...fromTab.querySelectorAll('button')].find((b) => /Start paper/.test(b.textContent)));
  await wait(250);
  const agree2 = $('#mx-agree');
  if (agree2) { agree2.checked = true; agree2.dispatchEvent(new w.Event('change', { bubbles: true })); }
  click([...catBody.querySelectorAll('button')].find((b) => /Begin test/.test(b.textContent)));
  await wait(300);
  ok('a paper started from the tab opens the exam', !!$('.mx-exam'));
  ok('it still carries the candidate block',
    !!$('.mx-candidate-name') && /Rajat Agrawal/.test($('.mx-candidate-name').textContent));

  console.log('\n' + (fail.length ? `FAILED (${fail.length}): ${fail.join(', ')}` : 'sectional QA probe — all checks passed'));
  process.exit(fail.length ? 1 : 0);
})();

/**
 * Orbit smoke test — boots the built index.html in jsdom and drives the real UI:
 * catalogue -> instructions -> attempt (MCQ + short answer) -> save/next ->
 * palette -> submit -> results -> solution review. Fails on uncaught errors.
 *
 *   node tools/smoke_test.js [path/to/index.html]
 *
 * Requires jsdom:  npm i --no-save jsdom   (dev-only, not needed to run the app)
 */
const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');

const file = process.argv[2] || path.join(__dirname, '..', 'index.html');
let html = fs.readFileSync(file, 'utf8');

/* Starting a paper needs an account now — a guest may browse but start nothing —
   so the smoke test boots signed in. The session must exist before the app reads
   it, which means replacing the vendored client in the HTML text. */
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
const s0 = html.indexOf('<script>var supabase=');
const e0 = html.indexOf('</script>', s0) + '</script>'.length;
if (s0 < 0) throw new Error('vendored client block not found');
html = html.slice(0, s0) + SIGNED_IN + html.slice(e0);

const problems = [];
const vc = new VirtualConsole();
vc.on('jsdomError', (e) => problems.push('jsdomError: ' + (e.detail || e.message)));
vc.on('error', (...a) => problems.push('console.error: ' + a.join(' ')));

const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  url: 'https://orbit.test/',
  pretendToBeVisual: true,
  virtualConsole: vc,
});
const { window } = dom;
const { document } = window;

// ---- polyfills jsdom lacks ---------------------------------------------- //
window.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
window.HTMLDialogElement.prototype.show = function () { this.setAttribute('open', ''); };
window.HTMLDialogElement.prototype.close = function () {
  this.removeAttribute('open');
  this.dispatchEvent(new window.Event('close'));
};
if (!window.matchMedia) {
  window.matchMedia = () => ({ matches: false, addEventListener() {}, removeEventListener() {} });
}
window.Element.prototype.scrollIntoView = function () {};
window.HTMLElement.prototype.requestFullscreen = function () { return Promise.resolve(); };

const results = [];
function check(name, condition, detail = '') {
  results.push({ name, ok: !!condition, detail });
  if (!condition) problems.push(`assertion failed: ${name}${detail ? ' — ' + detail : ''}`);
}
const text = (n) => (n && n.textContent ? n.textContent.replace(/\s+/g, ' ').trim() : '');
const click = (n) => n && n.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
const radio = (n) => n && n.dispatchEvent(new window.Event('change', { bubbles: true }));
const buttonByText = (root, re) => [...root.querySelectorAll('button')].find((b) => re.test(b.textContent));
const wait = (ms = 0) => new Promise((r) => window.setTimeout(r, ms));
const body = () => document.querySelector('#mock-dialog-body');
const overlayButton = (re) => {
  const ov = document.querySelector('.mx-overlay');
  return ov ? buttonByText(ov, re) : null;
};

(async () => {
  await wait(60);

  // ---- data ------------------------------------------------------------ //
  const data = window.ORBIT_MOCK_DATA;
  check('mock data loaded', !!(data && data.papers && data.papers.length >= 13),
    String(data && data.papers && data.papers.length));
  check('bank loaded', data && Object.keys(data.bank).length > 2000, String(data && Object.keys(data.bank).length));

  let dangling = 0;
  for (const p of [...data.papers, ...data.topics]) {
    for (const s of p.sections) for (const id of s.questionIds) if (!data.bank[id]) dangling++;
  }
  check('every referenced question resolves', dangling === 0, `${dangling} dangling`);

  // ---- homepage -------------------------------------------------------- //
  check('hero renders', /A big goal/i.test(text(document.querySelector('#hero-heading'))));
  check('mock card shows real counts', /\d+ (exam-plus|curated)/i.test(text(document.querySelector('#mock-description'))), text(document.querySelector('#mock-description')));
  check('no "no mock content" placeholder', !/No mock content added/.test(text(document.querySelector('#mock-note'))));

  // planner round-trip
  click(document.querySelector('#exam-date-button'));
  await wait(10);
  const examDialog = document.querySelector('#exam-dialog');
  check('exam-date dialog opens', examDialog.hasAttribute('open'));
  const dateInput = document.querySelector('#exam-date');
  dateInput.value = '2027-06-15';
  document.querySelector('#exam-form').dispatchEvent(new window.Event('submit', { bubbles: true, cancelable: true }));
  await wait(10);
  check('countdown shows a number', /^\d+$/.test(text(document.querySelector('#countdown'))), text(document.querySelector('#countdown')));

  // ---- mock library ---------------------------------------------------- //
  click(document.querySelector('#mock-option'));
  await wait(30);
  const dialog = document.querySelector('#mock-dialog');
  check('mock library opens', dialog.hasAttribute('open'));
  const cards = body().querySelectorAll('.mx-card');
  check('catalogue shows all papers', cards.length >= data.papers.length, `${cards.length} cards`);

  // ---- open an Indore paper that starts with the MCQ section ----------- //
  // Selected by the section line, not by card position. The shelf order is a
  // product decision and changes; the runner test needs a paper whose FIRST
  // section is MCQ, which is what the rest of this file drives.
  const indoreCard = [...cards].find((c) => {
    const secs = text(c.querySelector('.mx-sections') || c);
    return /Indore/.test(text(c)) && /^QA \(MCQ\)/.test(secs);
  });
  check('Indore paper starting with MCQ present', !!indoreCard);
  const startPaper = indoreCard && buttonByText(indoreCard, /Start paper|Resume attempt/);
  click(startPaper);
  await wait(30);
  check('instructions screen shown', /INSTRUCTIONS/i.test(text(document.querySelector('#mock-dialog-eyebrow'))), text(document.querySelector('#mock-dialog-eyebrow')));
  check('instruction table lists sections', body().querySelectorAll('.mx-table tbody tr').length === 3, String(body().querySelectorAll('.mx-table tbody tr').length));
  const beginBtn = buttonByText(body(), /Begin test/);
  check('begin button starts disabled', beginBtn && beginBtn.disabled === true);
  document.querySelector('#mx-agree').checked = true;
  radio(document.querySelector('#mx-agree'));
  await wait(5);
  check('begin enabled after agreeing', beginBtn.disabled === false);

  // ---- attempt --------------------------------------------------------- //
  click(beginBtn);
  await wait(60);
  const prompt = text(document.querySelector('.mx-prompt'));
  check('first question rendered', prompt.length > 10, prompt.slice(0, 50));
  const opts = document.querySelectorAll('.mx-option input[type=radio]');
  check('four MCQ options', opts.length === 4, String(opts.length));
  check('palette lists section questions', document.querySelectorAll('.mx-palette-item').length === 30,
    String(document.querySelectorAll('.mx-palette-item').length));
  check('section timer running', /^\d\d:\d\d$/.test(text(document.querySelector('#mx-sec-timer'))), text(document.querySelector('#mx-sec-timer')));
  check('total timer running', /\d\d:\d\d/.test(text(document.querySelector('#mx-total-timer'))), text(document.querySelector('#mx-total-timer')));

  // answer question 1, save, confirm the palette updates
  opts[0].click();
  await wait(5);
  const saveNext = buttonByText(document, /Save & next/);
  check('save & next present', !!saveNext);
  click(saveNext);
  await wait(30);
  check('advanced to question 2', /Question 2 of 30/.test(text(document.querySelector('.mx-question-bar'))),
    text(document.querySelector('.mx-question-bar')));
  check('palette marks answered question', document.querySelectorAll('.mx-palette-item.answered').length === 1,
    String(document.querySelectorAll('.mx-palette-item.answered').length));

  // mark for review, confirm it toggles
  document.querySelectorAll('.mx-option input[type=radio]')[1].click();
  click(buttonByText(document, /Mark for review/));
  await wait(30);
  check('palette marks review question',
    document.querySelectorAll('.mx-palette-item.marked, .mx-palette-item.answered-marked').length === 1,
    String(document.querySelectorAll('.mx-palette-item.marked, .mx-palette-item.answered-marked').length));

  // clear response should unmark it
  click(buttonByText(document, /Clear response/));
  await wait(30);
  const clearedBar = text(document.querySelector('.mx-question-bar'));
  check('clear response returns to an unanswered question',
    document.querySelectorAll('.mx-palette-item.visited, .mx-palette-item.not-visited').length >= 28, clearedBar);

  // ---- run the whole paper: walk the palette, answer every question -------- //
  const paper = data.papers.find((p) => p.id === 'indore-01');
  const allIds = paper.sections.flatMap((s) => s.questionIds);
  let touched = 0;
  for (const qid of allIds) {
    // switch section if the question lives in another one
    const sectionIdx = paper.sections.findIndex((s) => s.questionIds.includes(qid));
    const tabs = [...document.querySelectorAll('.mx-section-tab')];
    if (tabs[sectionIdx] && !tabs[sectionIdx].classList.contains('active')) {
      click(tabs[sectionIdx]);
      await wait(20);
      const warn = document.querySelector('.mx-overlay');
      if (warn) {
        const go = buttonByText(warn, /Continue|Yes|Switch|Proceed/);
        if (go) { click(go); await wait(20); }
      }
    }
    const qi = paper.sections[sectionIdx].questionIds.indexOf(qid);
    const pill = document.querySelectorAll('.mx-palette-item')[qi];
    if (!pill) break;
    click(pill);
    await wait(6);
    const sa = document.querySelector('.mx-sa-input');
    if (sa) {
      sa.value = '0';
      sa.dispatchEvent(new window.Event('input', { bubbles: true }));
    } else {
      const r = document.querySelectorAll('.mx-option input[type=radio]')[0];
      if (r) r.click();
    }
    const next = buttonByText(document, /Save & next/);
    if (next) click(next);
    await wait(6);
    touched++;
  }
  check('walked the whole paper', touched === allIds.length, `${touched}/${allIds.length}`);
  const curSec = paper.sections[paper.sections.length - 1];
  const answeredUi = document.querySelectorAll('.mx-palette-item.answered, .mx-palette-item.answered-marked').length;
  check('palette shows answered questions in the current section', answeredUi >= curSec.questionIds.length - 2,
    `${answeredUi}/${curSec.questionIds.length} (VARC)`);

  // ---- submit ---------------------------------------------------------- //
  click(buttonByText(document, /Submit test/));
  await wait(30);
  check('submit confirmation appears', !!document.querySelector('.mx-overlay'));
  click(overlayButton(/Confirm submission/));
  await wait(120);
  check('results screen rendered', /Marks/i.test(text(body())), text(body()).slice(0, 120));

  // scoring must match an independent recomputation from the saved answers
  const attempts = JSON.parse(window.localStorage.getItem('orbit.mock.attempts') || '[]');
  const attempt = attempts[0];
  const pat = data.patterns[paper.patternKey];
  let expected = 0;
  let expectedCorrect = 0;
  for (const s of paper.sections) {
    for (const id of s.questionIds) {
      const q = data.bank[id];
      if (q.qtype === 'mcq') {
        if (attempt.answers[id] === undefined) continue;
        if (attempt.answers[id] === q.answer) { expected += pat.correct; expectedCorrect++; }
        else expected -= pat.negative;
      } else {
        const typed = String(attempt.typed[id] === undefined ? '' : attempt.typed[id]).trim();
        if (!typed) continue;
        if (typed === String(q.answerText).trim()) { expected += pat.correct; expectedCorrect++; }
        else expected -= pat.negativeSA || 0;
      }
    }
  }
  check('attempt persisted', !!attempt && typeof attempt.score === 'number', String(attempt && attempt.score));
  check('score matches independent recomputation', attempt && Math.abs(attempt.score - expected) < 1e-9,
    `ui ${attempt && attempt.score} vs expected ${expected}`);
  check('correct count matches', attempt && attempt.correct === expectedCorrect,
    `ui ${attempt && attempt.correct} vs expected ${expectedCorrect}`);
  check('max score is 90 x 4', attempt && attempt.maxScore === 360, String(attempt && attempt.maxScore));

  // ---- review ---------------------------------------------------------- //
  const reviewBtn = buttonByText(body(), /Review|Solutions|Answer key/);
  check('review button offered', !!reviewBtn,
    [...body().querySelectorAll('button')].map((b) => b.textContent).join(' | ').slice(0, 160));
  if (reviewBtn) {
    click(reviewBtn);
    await wait(80);
    check('review screen shows a banner', !!document.querySelector('.mx-rev-banner'), text(body()).slice(0, 80));
    check('review marks option states', document.querySelectorAll('.mx-rev-opt-badge').length > 0,
      String(document.querySelectorAll('.mx-rev-opt-badge').length));
    check('review palette rendered', document.querySelectorAll('.mx-rev-pal-btn').length > 0,
      String(document.querySelectorAll('.mx-rev-pal-btn').length));
  }

  // ---- topic drills (home card -> Topic-wise tab) ----------------------- //
  document.querySelector('#mock-dialog').close();
  await wait(20);
  click(document.querySelector('#tab-section'));
  await wait(20);
  check('sectional tab is labelled Sectional', /Sectional/.test(text(document.querySelector('#tab-section'))),
    text(document.querySelector('#tab-section')));
  click(document.querySelector('#mock-option'));
  await wait(60);
  check('sectional catalogue opens', /sectional/i.test(text(document.querySelector('#mock-dialog-title')) + text(document.querySelector('#mock-dialog-eyebrow'))),
    text(document.querySelector('#mock-dialog-eyebrow')));
  // RC is not a section of the exam — it sits inside VARC — so it has no tab.
  // QA is examined in two blocks, and the block row below the tabs is what
  // makes the MCQ sectionals reachable.
  const sectionTabs = Array.from(body().querySelectorAll('.mx-stream-tab')).map((b) => text(b).split(' ')[0]);
  check('three exam sections offered', sectionTabs.join(',') === 'QA,VARC,LRDI', sectionTabs.join(','));
  const blockTabs = Array.from(body().querySelectorAll('.mx-block-tab')).map((b) => text(b).split(' ')[0]);
  // DI is a third block of its own: the DI sectionals are 12 questions, under
  // the length floor the MCQ block applies, so they cannot be listed there.
  check('QA splits into SA, MCQ and DI blocks', blockTabs.join(',') === 'SA,MCQ,DI', blockTabs.join(','));
  const sectionCard = body().querySelector('.mx-card-section');
  check('section card renders', !!sectionCard);
  // QA now has real papers, so the tab lists them instead of pointing at
  // Practice. The card must name the short-answer block and the papers must be
  // startable from here.
  check('section card describes the SA block', /short-answer block/i.test(text(sectionCard)),
    sectionCard ? text(sectionCard).slice(0, 90) : '<no card>');
  const saCards = Array.from(body().querySelectorAll('.mx-card'))
    .filter((c) => /SA Sectional/i.test(text(c)));
  check('six SA sectionals listed', saCards.length === 6, String(saCards.length));
  const startSa = saCards.length && buttonByText(saCards[0], /Start paper/);
  check('SA paper can be started', !!startSa);
  click(startSa);
  await wait(60);
  check('SA instructions shown', /INSTRUCTIONS/i.test(text(document.querySelector('#mock-dialog-eyebrow'))),
    text(document.querySelector('#mock-dialog-eyebrow')));
  const saRows = body().querySelectorAll('.mx-table tbody tr');
  check('instructions list the single SA section', saRows.length === 1, String(saRows.length));
  check('SA section is 15 questions for 60 marks',
    /15/.test(text(saRows[0])) && /60/.test(text(saRows[0])), text(saRows[0]));
  // A stream with no papers still explains where the drills live.
  click(buttonByText(body(), /Back to catalogue/i));
  await wait(60);
  const lrdiTab = Array.from(body().querySelectorAll('.mx-stream-tab'))
    .find((b) => /LRDI/.test(text(b)));
  click(lrdiTab);
  await wait(60);
  const lrdiCard = body().querySelector('.mx-card-section');
  check('empty stream points to Practice', /Practice →/.test(text(lrdiCard)),
    lrdiCard ? text(lrdiCard).slice(0, 90) : '<no card>');
  const toPractice = lrdiCard && buttonByText(lrdiCard, /Open Practice/);
  check('empty stream links to Practice', !!toPractice);
  click(toPractice);
  await wait(80);
  // Practice now opens the exam-style catalogue: area chart first.
  const areas = Array.from(document.querySelectorAll('.mx-area-tile'));
  check('practice opens the area chart', areas.length >= 3, String(areas.length) + ' area tiles');
  check('practice chart lives in the mock dialog',
    /PRACTICE/.test(text(document.querySelector('#mock-dialog-eyebrow'))),
    text(document.querySelector('#mock-dialog-eyebrow')));
  const firstArea = areas[0];
  check('area tile names its topics', /\d+ topics?/.test(text(firstArea)),
    firstArea ? text(firstArea).slice(0, 60) : '<no tile>');
  click(firstArea);
  await wait(60);
  const chips = document.querySelectorAll('.mx-topic-chips .mx-filter');
  check('opening an area lists topic chips', chips.length >= 2, String(chips.length));
  check('the All chip comes first and is active', /^All \(\d+\)/.test(text(chips[0])) && chips[0].classList.contains('active'),
    text(chips[0]));
  const allCards = document.querySelectorAll('.mx-pc-card').length;
  check('All chip shows the whole area', allCards === Number((text(chips[0]).match(/\((\d+)\)/) || [])[1]),
    allCards + ' cards vs ' + text(chips[0]));
  const topicChip = Array.from(chips).find(c => !/^All \(/.test(text(c)));
  click(topicChip);
  await wait(60);
  const topicCards = document.querySelectorAll('.mx-pc-card').length;
  const topicCount = Number((text(topicChip).match(/\((\d+)\)/) || [])[1]);
  check('a topic chip narrows the shelf to that topic', topicCards === topicCount && topicCards < allCards,
    topicCards + ' cards for ' + text(topicChip) + ', area had ' + allCards);

  // ---- report ---------------------------------------------------------- //
  const failed = results.filter((r) => !r.ok);
  console.log(`\nOrbit smoke test — ${results.length - failed.length}/${results.length} checks passed`);
  for (const r of results) console.log(`  ${r.ok ? 'PASS' : 'FAIL'}  ${r.name}${r.ok ? '' : '  -> ' + r.detail}`);
  if (problems.length) {
    console.log('\nProblems:');
    for (const p of [...new Set(problems)]) console.log('  ! ' + p);
  }
  process.exit(problems.length ? 1 : 0);
})().catch((e) => {
  console.error('smoke test crashed:', e);
  process.exit(1);
});

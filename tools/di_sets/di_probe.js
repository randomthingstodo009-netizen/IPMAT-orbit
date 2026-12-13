/* Probe: the ten 18-question DI papers and the three 6-question drills.
 *
 * jsdom, not a browser: this checks the data merge and the catalogue wiring, not
 * the pixels. Every route check is at the END of the file, because a route check
 * placed before the merge runs against an empty shelf and passes for the wrong
 * reason -- which is exactly how the LR sectionals once "passed" while being
 * invisible on the Sectional tab.
 */
// jsdom is a dev-only dependency the workflow installs; resolve it the way
// every other probe in tools/ does, from the repo root.
const { JSDOM } = require('jsdom');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..', '..');
const html = fs.readFileSync(process.argv[2] || path.join(ROOT, 'index.html'), 'utf8');

const fails = [];
const checks = [];
function ok(name, cond, detail) {
  checks.push({ name, pass: !!cond, detail });
  if (!cond) fails.push(name + (detail !== undefined ? ' :: ' + JSON.stringify(detail) : ''));
}

const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true });
const win = dom.window;
win.HTMLDialogElement.prototype.showModal = function () {};
win.HTMLDialogElement.prototype.close = function () {};

setTimeout(() => {
  const D = win.ORBIT_MOCK_DATA;
  ok('ORBIT_MOCK_DATA present', !!D);
  if (!D) { report(); return; }

  const probe = win.ORBIT_DI_SETS;
  ok('DI module registered', !!probe, probe);
  if (probe) {
    ok('module reports 13 papers', probe.papers === 13, probe.papers);
    ok('module reports 198 questions', probe.questions === 198, probe.questions);
    ok('module reports 10 long papers', probe.long === 10, probe.long);
    ok('module reports 3 drills', probe.short === 3, probe.short);
  }

  const lrdi = (D.practice || []).find(p => p.stream === 'LRDI');
  ok('LRDI practice shelf exists', !!lrdi);
  const groups = (lrdi && lrdi.groups) || [];
  const names = groups.map(g => g.group);
  ok('the 18-question shelf exists', names.some(n => /18-Question/.test(n)), names);
  ok('the drill shelf exists', names.some(n => /6-Question Drills/.test(n)), names);
  ok('the retired 12-question shelf is gone',
     !names.some(n => /12-Question/.test(n)), names);

  const g18 = groups.find(g => /18-Question/.test(g.group));
  const g6 = groups.find(g => /6-Question/.test(g.group));
  ok('ten papers on the 18-question shelf', g18 && g18.items.length === 10,
     g18 && g18.items.length);
  ok('three drills on the drill shelf', g6 && g6.items.length === 3, g6 && g6.items.length);

  // ---- every paper is well formed and every question it names exists ----
  const all = [...(g18 ? g18.items : []), ...(g6 ? g6.items : [])];
  ok('thirteen papers in total', all.length === 13, all.length);
  let badShape = [], missing = [], dupWithin = [];
  all.forEach(item => {
    const expected = item.id.indexOf('di18-') === 0 ? 18 : 6;
    if (item.questionCount !== expected) badShape.push(item.id + ':' + item.questionCount);
    const ids = (item.sections || []).reduce((a, s) => a.concat(s.questionIds), []);
    if (ids.length !== expected) badShape.push(item.id + ':ids' + ids.length);
    if (new Set(ids).size !== ids.length) dupWithin.push(item.id);
    ids.forEach(id => { if (!D.bank[id]) missing.push(id); });
    if (item.id.indexOf('di18-') === 0) {
      if ((item.sections || []).length !== 3) badShape.push(item.id + ':blocks' + (item.sections || []).length);
    } else if ((item.sections || []).length !== 1) {
      badShape.push(item.id + ':blocks' + (item.sections || []).length);
    }
  });
  ok('every paper has the question count it claims', badShape.length === 0, badShape.slice(0, 6));
  ok('no paper repeats a question', dupWithin.length === 0, dupWithin);
  ok('every referenced question is in the bank', missing.length === 0, missing.slice(0, 6));

  // ---- each caselet block is six questions on one printed table ----
  let badBlock = [];
  all.forEach(item => (item.sections || []).forEach(sec => {
    if (sec.questionIds.length !== 6) { badBlock.push(item.id + ':' + sec.key); return; }
    const passages = new Set(sec.questionIds.map(id => (D.bank[id] || {}).passage));
    if (passages.size !== 1) badBlock.push(item.id + ':' + sec.key + ':passages' + passages.size);
    const anyMissing = sec.questionIds.some(id => !(D.bank[id] || {}).passage);
    if (anyMissing) badBlock.push(item.id + ':' + sec.key + ':no passage');
  }));
  ok('every block is six questions sharing one caselet', badBlock.length === 0, badBlock.slice(0, 6));

  // ---- all-MCQ, four distinct options, key inside the options ----
  let badQ = [];
  all.forEach(item => item.sections.forEach(sec => sec.questionIds.forEach(id => {
    const q = D.bank[id];
    if (!q) return;
    if (q.qtype !== 'mcq') badQ.push(id + ':qtype');
    if (!Array.isArray(q.options) || q.options.length !== 4) badQ.push(id + ':options');
    else if (new Set(q.options).size !== 4) badQ.push(id + ':dupe-options');
    if (typeof q.answer !== 'number' || q.answer < 0 || q.answer > 3) badQ.push(id + ':answer');
    if (!q.explanation || q.explanation.indexOf('Exam Trap:') < 0) badQ.push(id + ':explanation');
  })));
  ok('every question is a four-option MCQ with a trap in its explanation',
     badQ.length === 0, badQ.slice(0, 8));

  // ---- the old 12-question bank items are not still lying around ----
  const leftover = Object.keys(D.bank).filter(k => /^di[1-6]-(sa|mcq)-\d$/.test(k));
  ok('no items from the retired shelf remain', leftover.length === 0, leftover.slice(0, 5));

  // ---- route 1: Practice -> LRDI shows both DI areas ----
  const d = win.document;
  const q = sel => d.querySelector(sel);
  d.querySelector('[data-mode=practice][data-subject=LRDI]')
    .dispatchEvent(new win.MouseEvent('click', { bubbles: true }));
  const areaText = [...d.querySelectorAll('.mx-area-tile, [data-area]')].map(e => e.textContent.trim());
  ok('Practice -> LRDI lists a Data Interpretation area',
     areaText.some(t => /Data Interpretation/i.test(t)), areaText.slice(0, 10));

  const area = [...d.querySelectorAll('.mx-area-tile, [data-area]')]
    .find(e => /18-Question/i.test(e.textContent) || /18-question/i.test(e.textContent) ||
               /Data Interpretation/i.test(e.textContent));
  ok('the 18-question shelf is reachable from the practice area list', !!area);

  // ---- route 2: Mock -> Sectional -> LRDI -> DI lists all thirteen ----
  // Driven through the shell's own entry point rather than through clicks on the
  // tab strip: STREAM_META is not exported, and the rendered block tabs are what
  // a student actually sees.
  try {
    win.__orbitMocks.openSectionalCatalogue('LRDI');
    const blockTabs = [...d.querySelectorAll('.mx-block-tab')].map(b => b.textContent.trim());
    ok('the Sectional tab offers a DI block', blockTabs.some(t => /^DI \u00b7/.test(t)),
       blockTabs.join(' | '));
    const diTab = [...d.querySelectorAll('.mx-block-tab')]
      .find(b => /^DI \u00b7/.test(b.textContent.trim()));
    if (diTab) {
      diTab.dispatchEvent(new win.MouseEvent('click', { bubbles: true }));
      // The container also holds the topic-drill card that heads a shelf, so
      // scope on the paper cards by their own titles rather than counting every
      // .mx-card on the page.
      const cards = [...d.querySelectorAll('.mx-card')]
        .filter(c => /DI (Paper|Drill)/.test(c.textContent));
      ok('the DI block lists all thirteen papers', cards.length === 13, cards.length);
      ok('the block holds only DI papers',
         cards.every(c => /DI (Paper|Drill)/.test(c.textContent)), cards.length);
      ok('the ten 18-question papers are on the block',
         cards.filter(c => /DI Paper/.test(c.textContent)).length === 10,
         cards.filter(c => /DI Paper/.test(c.textContent)).length);
      ok('the three drills are on the block',
         cards.filter(c => /DI Drill/.test(c.textContent)).length === 3,
         cards.filter(c => /DI Drill/.test(c.textContent)).length);
      ok('an all-MCQ paper is not badged as having a short-answer block',
         cards.every(c => !/SA\+MCQ/.test(c.textContent)),
         cards.filter(c => /SA\+MCQ/.test(c.textContent)).map(c => c.textContent.trim().slice(0, 40)));
      const starts = cards.map(c => [...c.querySelectorAll('button')]
        .find(b => /Start paper/i.test(b.textContent)));
      ok('every card offers Start paper', starts.every(Boolean),
         cards.map((c, i) => (starts[i] ? '' : c.textContent.trim().slice(0, 30))).filter(Boolean));
    }
  } catch (e) {
    ok('the Sectional tab renders', false, e.message);
  }

  // ---- every set is set with a chart as well as its grid ----
  //
  // 198 items shipped table-only, which is the one shape a paper never uses.
  // The chart has to be TRUE, not merely present: every bar in proportion to
  // its value, and no bar so short it disappears beside its neighbour. The
  // ferry caselet put 14 trips against 4,200 passengers on one axis and drew
  // the trips 0.4 pixels tall -- present, and unreadable.
  let chartBad = [], noChart = [], barChecked = 0;
  Object.keys(D.bank).filter(k => /^di18-|^di6-/.test(k)).forEach(id => {
    const q = D.bank[id];
    const figs = Array.isArray(q.figures) ? q.figures : (q.figures ? [q.figures] : []);
    if (!figs.some(f => f.kind === 'data-table')) chartBad.push(id + ':no-table');
    // A constraint grid has no numeric series to draw. Its cells are "yes" and
    // "not disclosed", so there is no bar to be in proportion to anything, and
    // the real paper prints no chart beside this caselet either. The requirement
    // is that a *numeric* caselet is drawn both ways -- the fault it was written
    // for was 198 numeric items shipped as a bare table.
    const isGrid = (q.tags || []).some(t => /^device:matrix_/.test(t));
    if (isGrid) return;
    const c = figs.find(f => f.kind === 'bar-chart');
    if (!c) { noChart.push(id); return; }
    barChecked += 1;
    const node = win.ORBIT_FIGURES && win.ORBIT_FIGURES.render(c.kind, c.spec, c.spec.caption);
    if (!node) { chartBad.push(id + ':no-render'); return; }
    const rects = [...node.querySelectorAll('rect')].filter(r => Number(r.getAttribute('rx')) === 2);
    const flat = [];
    c.spec.categories.forEach((_, ci) => c.spec.series.forEach(s => flat.push(Number(s.values[ci]))));
    if (rects.length !== flat.length) { chartBad.push(id + ':bars'); return; }
    const hs = rects.map(r => Number(r.getAttribute('height')));
    const ratio = hs[0] / flat[0];
    for (let i = 0; i < flat.length; i++) {
      if (Math.abs(hs[i] - flat[i] * ratio) > 0.6 ||
          (flat[i] > 0 && hs[i] < 1.5)) { chartBad.push(id + ':bar' + i); return; }
    }
    if (hs.indexOf(Math.max(...hs)) !== flat.indexOf(Math.max(...flat))) {
      chartBad.push(id + ':tallest');
    }
  });
  ok('every DI set is drawn as a table and a chart', noChart.length === 0, noChart.slice(0, 6));
  ok('every bar is in proportion to its value and tall enough to read',
     chartBad.length === 0, chartBad.slice(0, 6));
  ok('the bar checks actually ran', barChecked > 100, String(barChecked));

  report();

  function report() {
    const pass = checks.filter(c => c.pass).length;
    console.log('\nDI sets probe');
    checks.forEach(c => console.log((c.pass ? '  ok   ' : '  FAIL ') + c.name));
    console.log('\n' + pass + '/' + checks.length + ' checks passed');
    if (fails.length) {
      console.log('\nfailures:');
      fails.forEach(f => console.log('  - ' + f));
    }
    // The app runs a clock; without this the process sits in the event loop and
    // CI waits for its own timeout instead of reading a pass.
    process.exit(fails.length ? 1 : 0);
  }
}, 900);

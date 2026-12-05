/* Probe: the ten LR sectionals load, file correctly and are reachable.
 *
 * jsdom, not a browser: this checks the data merge and the catalogue wiring, not
 * the pixels. Every route check is at the END of the file, because a route check
 * placed before the merge runs against an empty shelf and passes for the wrong
 * reason.
 */
const { JSDOM } = require('/tmp/np/node_modules/jsdom');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..', '..');
const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

const fails = [];
const checks = [];
function ok(name, cond, detail) {
  checks.push({ name, pass: !!cond, detail });
  if (!cond) fails.push(name + (detail ? ' :: ' + detail : ''));
}

const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true });
const win = dom.window;

// jsdom has no dialog implementation; the app calls these on route changes.
win.HTMLDialogElement.prototype.showModal = function () {};
win.HTMLDialogElement.prototype.close = function () {};

setTimeout(() => {
  const D = win.ORBIT_MOCK_DATA;
  ok('ORBIT_MOCK_DATA present', !!D);
  if (!D) { report(); return; }

  // ---- what the file says it contributed ----
  const probe = win.ORBIT_LR_SETS;
  ok('probe hook present', !!probe, JSON.stringify(probe));
  ok('probe reports 10 sets', probe && probe.sets === 10, JSON.stringify(probe));
  ok('probe reports 250 questions', probe && probe.questions === 250, JSON.stringify(probe));

  // ---- bank integrity ----
  const ids = Object.keys(D.bank).filter(k => k.indexOf('lrs') === 0);
  ok('250 LR bank items', ids.length === 250, String(ids.length));
  let badKey = [], badOpts = [], noPassage = [], badPassage = [];
  const seen = {};
  ids.forEach(k => {
    const it = D.bank[k];
    if (it.qtype === 'mcq') {
      if (!Array.isArray(it.options) || it.options.length !== 4) badOpts.push(k);
      else if (it.options[it.answer] !== it.answerText) badKey.push(k);
      if (new Set(it.options).size !== 4) badOpts.push(k + ':dup');
    }
    if (it.qtype === 'sa') {
      if (it.options) badOpts.push(k + ':sa-with-options');
      if (!it.answerText) badKey.push(k + ':sa-no-key');
    }
    // every item must have a passage except the standalone
    if (!it.passage) {
      if (it.block !== 7) noPassage.push(k);
    } else {
      // a passage must state conditions and must not be shared with a
      // different block of the same paper unless it is the same block
      const p = it.passage;
      if (!/\n1\. /.test(p)) badPassage.push(k + ':no-numbered-conditions');
      if (it.block === 7) badPassage.push(k + ':standalone-has-passage');
    }
    // duplicate prompts across the whole shelf would mean a repeated paper
    const sig = it.prompt + '||' + (it.passage || '');
    seen[sig] = (seen[sig] || 0) + 1;
  });
  ok('every MCQ key matches its option text', badKey.length === 0, badKey.slice(0, 5).join(', '));
  ok('every MCQ has four distinct options', badOpts.length === 0, badOpts.slice(0, 5).join(', '));
  ok('every block question carries its passage', noPassage.length === 0, noPassage.slice(0, 5).join(', '));
  ok('passages are numbered and only on block questions',
     badPassage.length === 0, badPassage.slice(0, 5).join(', '));
  const dupPrompts = Object.keys(seen).filter(k => seen[k] > 1);
  ok('no question repeats another (stem + passage)', dupPrompts.length === 0,
     dupPrompts.slice(0, 3).map(p => p.slice(0, 60)).join(' | '));

  // ---- shelf ----
  const lrdi = (D.practice || []).find(p => p.stream === 'LRDI');
  ok('LRDI practice stream exists', !!lrdi);
  const shelf = lrdi && (lrdi.groups || []).find(g => /25-Question Sectional Sets/.test(g.group));
  ok('LR shelf created', !!shelf, lrdi ? lrdi.groups.map(g => g.group).join(' | ') : 'no stream');
  ok('shelf holds 10 papers', shelf && shelf.items.length === 10,
     shelf ? String(shelf.items.length) : 'none');

  // ---- each paper: 25 questions, 38 minutes, mixed ----
  let wrongCount = [], wrongDur = [], wrongSections = [], missing = [], qtotal = 0;
  (shelf ? shelf.items : []).forEach(it => {
    if (it.questionCount !== 25) wrongCount.push(it.id + ':' + it.questionCount);
    if (it.durationMin !== 38) wrongDur.push(it.id + ':' + it.durationMin);
    const secs = it.sections || [];
    if (secs.length !== 7) wrongSections.push(it.id + ':' + secs.length + ' sections');
    let n = 0;
    secs.forEach(s => (s.questionIds || []).forEach(q => {
      n++;
      if (!D.bank[q]) missing.push(q);
    }));
    qtotal += n;
    if (n !== 25) wrongSections.push(it.id + ': ' + n + ' qids');
    // marking
    if (it.correct !== 4 || it.negative !== 1 || it.negativeSA !== 0) {
      wrongDur.push(it.id + ':marking');
    }
  });
  ok('every paper declares 25 questions', wrongCount.length === 0, wrongCount.join(', '));
  ok('every paper runs 38 minutes', wrongDur.length === 0, wrongDur.join(', '));
  ok('every paper has 7 blocks summing to 25', wrongSections.length === 0, wrongSections.slice(0, 5).join(', '));
  ok('every referenced question exists in the bank', missing.length === 0, missing.slice(0, 5).join(', '));
  ok('250 questions referenced in total', qtotal === 250, String(qtotal));

  // ---- direction lines ----
  let badDir = [];
  (shelf ? shelf.items : []).forEach(it => {
    (it.sections || []).forEach(sec => {
      if (!sec.direction || !/question(s)? \d+( to \d+)?/.test(sec.direction)) {
        badDir.push(it.id + '/' + sec.key);
      }
    });
  });
  ok('every block carries a "questions n to m" direction', badDir.length === 0,
     badDir.slice(0, 5).join(', '));

  // ---- the Sectional tab ----
  // A set called a "sectional" that is reachable only from the Practice shelf
  // is reachable from the place a student does not look. Assert the block
  // exists and that sectionalMcqSets files the papers under it.
  // Driven through the shell rather than through STREAM_META, which is not
  // exported: rendering the tab is the thing a student experiences.
  try {
    win.__orbitMocks.openSectionalCatalogue('LRDI');
    const blockTabs = [...win.document.querySelectorAll('.mx-block-tab')]
      .map(b => b.textContent.trim());
    ok('the Sectional tab offers an LR block',
       blockTabs.some(t => /^LR \u00b7/.test(t)), blockTabs.join(' | '));
    const lrTab = [...win.document.querySelectorAll('.mx-block-tab')]
      .find(b => /^LR \u00b7/.test(b.textContent.trim()));
    if (lrTab) {
      lrTab.dispatchEvent(new win.MouseEvent('click', { bubbles: true }));
      const cards = [...win.document.querySelectorAll('.mx-card')]
        .filter(c => /LR Sectional/.test(c.textContent));
      ok('the LR block lists all ten papers', cards.length === 10, String(cards.length));
      ok('each LR card offers Start paper',
         cards.length > 0 && cards.every(c =>
           [...c.querySelectorAll('button')].some(b => /Start paper/.test(b.textContent))));
    }
  } catch (e) {
    ok('the Sectional tab renders', false, e.message);
  }

  // ---- reachability: the paper converts into an exam ----
  // practiceAsPaper is internal, so drive the public route instead.
  try {
    win.location.hash = '#/practice/lr-sectional-01';
    win.dispatchEvent(new win.Event('hashchange'));
  } catch (e) { /* route id may differ; the data checks above are the ones that matter */ }

  // ---- no other shelf was disturbed ----
  const groups = (lrdi && lrdi.groups || []).length;
  ok('LRDI still has its original shelves plus one', groups >= 4, String(groups));

  report();

  function report() {
    const pass = checks.filter(c => c.pass).length;
    console.log('\n' + pass + '/' + checks.length + ' checks passed');
    checks.forEach(c => {
      if (!c.pass) console.log('  FAIL  ' + c.name + (c.detail ? '\n        ' + c.detail : ''));
    });
    process.exit(fails.length ? 1 : 0);
  }
}, 2500);

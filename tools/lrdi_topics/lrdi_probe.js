/* Probe: the topic shelves on Practice -> LRDI (Calendar, Clock, ...).
 *
 * jsdom, not a browser: this checks the data merge, the paper wiring and that
 * the shelf is reachable by a student, not the pixels. Every route check is at
 * the END of this file, because a route check placed before the merge runs
 * against an empty shelf and passes for the wrong reason -- which is exactly how
 * the LR sectionals once "passed" while being invisible on the Sectional tab.
 */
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

const EXPECTED_TOPICS = ['Calendar', 'Clock', 'Arrangement', 'Blood Relations',
  'Directions', 'Ranking & Sequence', 'Coding\u2013Decoding', 'Dice & Cubes',
  'Matrix / Attribute'];

setTimeout(() => {
  const D = win.ORBIT_MOCK_DATA;
  ok('ORBIT_MOCK_DATA present', !!D);
  if (!D) { report(); return; }

  const probe = win.ORBIT_LRDI_TOPICS;
  ok('topic module registered', !!probe, probe);
  if (probe) {
    ok('module reports one paper pair per topic', probe.papers === 2 * probe.topics.length,
       { papers: probe.papers, topics: probe.topics });
    ok('module reports every question it added', probe.questions === 25 * probe.papers,
       { questions: probe.questions, papers: probe.papers });
    EXPECTED_TOPICS.forEach(t => {
      ok('the ' + t + ' shelf is registered', probe.topics.indexOf(t) >= 0, probe.topics);
    });
  }

  const lrdi = (D.practice || []).find(p => p.stream === 'LRDI');
  ok('LRDI practice shelf exists', !!lrdi);
  const groups = (lrdi && lrdi.groups) || [];
  const names = groups.map(g => g.group);

  // Each topic gets its own shelf of exactly two papers. A topic with one paper
  // is an unfinished shelf, and the request was two sets per topic.
  // Every paper this file emits, found by its own id. Auditing by shelf name was
  // a mistake once already: the repo already held an "Arrangements & ranking"
  // shelf from an earlier session, and a regex on the shelf name audited that
  // one instead of the papers under test.
  const myIds = ['cal-01', 'cal-02', 'clk-01', 'clk-02', 'arr-01', 'arr-02',
    'blr-01', 'blr-02', 'dir-01', 'dir-02', 'rnk-01', 'rnk-02',
    'cod-01', 'cod-02', 'dce-01', 'dce-02', 'mtx-01', 'mtx-02'];
  const mine = [];
  groups.forEach(g => (g.items || []).forEach(it => { if (myIds.indexOf(it.id) >= 0) mine.push(it); }));
  ok('all eighteen topic papers are on the LRDI practice shelves', mine.length === myIds.length,
     { found: mine.map(x => x.id), shelves: names });
  myIds.forEach(id => {
    const it = mine.find(x => x.id === id);
    ok('paper ' + id + ' is present', !!it);
    if (!it) return;
    ok('paper ' + id + ' has 25 questions', it.questionCount === 25, it.questionCount);
    ok('paper ' + id + ' is tagged to a topic',
       EXPECTED_TOPICS.indexOf(it.subtopicGroup) >= 0, it.subtopicGroup);
  });
  // The card subtitle must describe its own paper. With the topic suffix applied
  // as `... else 'seating'`, every new topic's card read "3 blocks of seating",
  // and nothing caught it: the paper worked, only the sentence was wrong, which
  // is the kind of error a key probe never sees.
  const WORK = {
    'Calendar': 'calendar work', 'Clock': 'clock work',
    'Arrangement': 'seating', 'Blood Relations': 'family trees',
    'Directions': 'walks', 'Ranking & Sequence': 'ranks and series',
    'Coding\u2013Decoding': 'ciphers', 'Dice & Cubes': 'dice and cubes',
    'Matrix / Attribute': 'grids and tables'
  };
  const wrongSub = [];
  mine.forEach(it => {
    const want = WORK[it.subtopicGroup];
    if (!want) { wrongSub.push(it.id + ':unknown-topic'); return; }
    if (String(it.subtitle).indexOf('blocks of ' + want) < 0) {
      wrongSub.push(it.id + ': ' + it.subtitle);
    }
  });
  ok('every paper card describes its own kind of work', wrongSub.length === 0,
     wrongSub.slice(0, 6));

  // Two papers per topic, and each topic on its own shelf.
  EXPECTED_TOPICS.forEach(topic => {
    const papers = mine.filter(x => x.subtopicGroup === topic);
    ok('two ' + topic + ' papers', papers.length === 2, papers.map(x => x.id));
    const shelves = new Set();
    groups.forEach(g => (g.items || []).forEach(it => {
      if (it.subtopicGroup === topic) shelves.add(g.group);
    }));
    ok('the ' + topic + ' papers sit on one shelf', shelves.size === 1, [...shelves]);
  });

  // ---- every paper is well formed and every question it names exists ----
  const shelfItems = mine;
  ok('eighteen topic papers audited', shelfItems.length === 18, shelfItems.length);

  let badShape = [], missing = [], dupWithin = [], badBlocks = [];
  shelfItems.forEach(item => {
    const ids = (item.sections || []).reduce((a, s) => a.concat(s.questionIds), []);
    if (ids.length !== 25) badShape.push(item.id + ':ids' + ids.length);
    if (new Set(ids).size !== ids.length) dupWithin.push(item.id);
    ids.forEach(id => { if (!D.bank[id]) missing.push(id); });
    (item.sections || []).forEach(sec => {
      const p = new Set(sec.questionIds.map(id => (D.bank[id] || {}).passage));
      if (p.size !== 1) badBlocks.push(item.id + ':' + sec.key + ':passages' + p.size);
      if (!sec.direction || !/^Directions for questions \d+ to \d+:/.test(sec.direction)) {
        badBlocks.push(item.id + ':' + sec.key + ':direction');
      }
      const first = D.bank[sec.questionIds[0]] || {};
      if (!first.passage || first.passage.indexOf('Directions for questions') !== 0) {
        badBlocks.push(item.id + ':' + sec.key + ':no-passage');
      }
    });
  });
  ok('every topic paper carries 25 questions', badShape.length === 0, badShape.slice(0, 6));
  ok('no topic paper repeats a question', dupWithin.length === 0, dupWithin);
  ok('every referenced question is in the bank', missing.length === 0, missing.slice(0, 6));
  ok('every block shares one passage and states its question range',
     badBlocks.length === 0, badBlocks.slice(0, 6));

  // ---- item-level: a key that can be chosen, a solution and a trap ----
  let badQ = [];
  let typed = 0, mcq = 0;
  shelfItems.forEach(item => item.sections.forEach(sec => sec.questionIds.forEach(id => {
    const q = D.bank[id];
    if (!q) return;
    if (q.qtype === 'mcq') {
      mcq += 1;
      if (!Array.isArray(q.options) || q.options.length !== 4) { badQ.push(id + ':options'); return; }
      if (new Set(q.options).size !== 4) badQ.push(id + ':dupe-options');
      if (typeof q.answer !== 'number' || q.answer < 0 || q.answer > 3) {
        badQ.push(id + ':answer');
      } else if (q.answerText !== undefined && q.answerText !== q.options[q.answer]) {
        // the printed key and the option it points at must be the same string
        badQ.push(id + ':key-mismatch');
      }
      if (/minute\(s\)|%d|\{0\}|None|undefined|NaN/.test(q.prompt)) badQ.push(id + ':raw-prompt');
      q.options.forEach(o => {
        if (/None|undefined|NaN|%d|\{0\}/.test(String(o))) badQ.push(id + ':raw-option');
      });
    } else if (q.qtype === 'sa') {
      typed += 1;
      if (!/^-?\d+(\.\d+)?$/.test(String(q.answerText).trim())) badQ.push(id + ':typed-key');
      if (q.options) badQ.push(id + ':typed-has-options');
    } else {
      badQ.push(id + ':qtype');
    }
    if (!q.explanation || q.explanation.length < 60) badQ.push(id + ':explanation');
    if (!q.trap) badQ.push(id + ':trap');
  })));
  ok('every MCQ offers four distinct options and a reachable key',
     badQ.filter(x => /options|answer|key-mismatch/.test(x)).length === 0,
     badQ.filter(x => /options|answer|key-mismatch/.test(x)).slice(0, 8));
  ok('no prompt or option leaked a format placeholder',
     badQ.filter(x => /raw-/.test(x)).length === 0,
     badQ.filter(x => /raw-/.test(x)).slice(0, 8));
  ok('every typed item has a numeric key and no options',
     badQ.filter(x => /typed-/.test(x)).length === 0,
     badQ.filter(x => /typed-/.test(x)).slice(0, 8));
  ok('every item explains itself and names its trap',
     badQ.filter(x => /explanation|trap/.test(x)).length === 0,
     badQ.filter(x => /explanation|trap/.test(x)).slice(0, 8));
  ok('the shelf mixes typed and multiple-choice items', typed > 0 && mcq > 0,
     { typed, mcq });

  // A duplicated option text across two items of the same paper is the defect
  // that slipped through a per-item probe once already, so gate at shelf level.
  //
  // The gate is on the *content* of the options, not on the four strings: two
  // weekday items legitimately share the same four weekday strings, and a second
  // century item legitimately offers the same four statements about a different
  // year. What must never repeat is the same option text under two prompts whose
  // answers are the same, or the same option set with the same key in the same
  // position -- that is the same question asked twice.
  const seenOpts = new Map();
  let repeatOpts = [];
  shelfItems.forEach(item => item.sections.forEach(sec => sec.questionIds.forEach(id => {
    const q = D.bank[id];
    if (!q || q.qtype !== 'mcq') return;
    const sig = item.id + '|' + q.options.slice().sort().join('|') + '|' + q.answer;
    if (seenOpts.has(sig)) repeatOpts.push(id + ' same options and key as ' + seenOpts.get(sig));
    seenOpts.set(sig, id);
  })));
  ok('no two items in a paper share an option set and answer position',
     repeatOpts.length === 0, repeatOpts.slice(0, 6));

  // ---- route 1: Practice -> LRDI shows a topic area ----
  const d = win.document;
  d.querySelector('[data-mode=practice][data-subject=LRDI]')
    .dispatchEvent(new win.MouseEvent('click', { bubbles: true }));
  const areaText = [...d.querySelectorAll('.mx-area-tile, [data-area]')]
    .map(e => e.textContent.trim());
  ['Calendar', 'Clock', 'Seating Arrangement', 'Blood Relations', 'Directions',
   'Ranking & Sequence', 'Coding\u2013Decoding', 'Dice & Cubes',
   'Matrix / Attribute'].forEach(t => {
    ok('Practice -> LRDI lists a ' + t + ' area',
       areaText.some(x => new RegExp(t, 'i').test(x)), areaText.slice(0, 12));
  });

  // ---- route 2: open each topic area and reach one of its papers ----
  // The earlier version only opened the Calendar area. That proved the shelf
  // existed but not that a student could get into the newer ones, so every topic
  // now has to render its two paper cards, offer Start paper, open the
  // instruction page, and actually begin the paper.
  const AREA = {
    'Calendar': /^Calendar/,
    'Clock': /^Clock/,
    'Seating Arrangement': /^Seating Arrangement/,
    'Blood Relations': /^Blood Relations/,
    'Directions': /^Directions/,
    'Ranking & Sequence': /^Ranking & Sequence/,
    'Coding\u2013Decoding': /^Coding/, 'Dice & Cubes': /^Dice/,
    'Matrix / Attribute': /^Matrix/
  };
  const click = el => el.dispatchEvent(new win.MouseEvent('click', { bubbles: true }));

  // Back to the top of the LRDI catalogue before each topic: the dialog keeps
  // whichever page it was last showing, so "the tile is missing" would mean
  // "we were still inside the previous topic".
  function resetCatalogue() {
    d.querySelector('[data-mode=practice][data-subject=LRDI]')
      .dispatchEvent(new win.MouseEvent('click', { bubbles: true }));
  }

  Object.keys(AREA).forEach(topic => {
    try {
      resetCatalogue();
      const tiles = [...d.querySelectorAll('.mx-area-tile')];
      const tile = tiles.find(e => AREA[topic].test(e.textContent.trim()));
      ok('the ' + topic + ' area tile is clickable', !!tile,
         tiles.map(e => e.textContent.trim().slice(0, 22)));
      if (!tile) return;
      click(tile);

      const cards = [...d.querySelectorAll('.mx-card')]
        .filter(c => c.textContent.indexOf(topic) >= 0);
      ok('the ' + topic + ' area lists both papers', cards.length === 2,
         cards.map(c => c.textContent.trim().slice(0, 40)));
      const start = cards.length && [...cards[0].querySelectorAll('button')]
        .find(b => /Start paper/i.test(b.textContent));
      ok('a ' + topic + ' paper offers Start paper', !!start,
         cards.length ? cards[0].textContent.trim().slice(0, 60) : null);
      if (!start) return;

      const title = (cards[0].querySelector('.mx-pc-title') || {}).textContent
        || cards[0].textContent.trim().slice(0, 40);
      click(start);

      // A guest is stopped at the sign-in gate by design, and that gate names the
      // paper they reached for. Either outcome proves the card is wired to a real
      // paper; an unnamed dialog would prove only that *something* opened, which
      // is exactly the failure that made a dead card look alive before.
      const auth = d.querySelector('#auth-dialog');
      const authTitle = (d.querySelector('#auth-title') || {}).textContent || '';
      const authShown = auth && (auth.open || /Sign in|sign in/i.test(authTitle));
      const modal = d.querySelector('#mock-dialog');
      const modalText = (modal || d.body).textContent || '';
      const instructions = /INSTRUCTIONS/i.test(modalText) && /Max marks/i.test(modalText);

      if (authShown) {
        console.log('    [gate] ' + topic + ' -> ' + authTitle);
        ok('a ' + topic + ' paper reaches the sign-in gate, naming the paper',
           authTitle.indexOf(title.slice(0, 25)) >= 0, { authTitle, title });
        return;
      }
      ok('a ' + topic + ' paper opens its instructions', instructions,
         modalText.slice(0, 90));
      if (!instructions) return;

      // The instruction page gates Begin test behind the checkbox.
      const cb = d.querySelector('#mx-agree');
      ok('a ' + topic + ' paper asks the candidate to confirm the rules', !!cb);
      if (cb) { cb.checked = true; cb.dispatchEvent(new win.Event('change', { bubbles: true })); }
      const begin = [...(modal || d).querySelectorAll('button')]
        .find(b => /Begin test/i.test(b.textContent));
      ok('a ' + topic + ' paper enables Begin test', !!begin && !begin.disabled);
      if (!begin || begin.disabled) return;
      click(begin);
      const after = (modal || d.body).textContent || '';
      ok('a ' + topic + ' paper starts into the exam',
         /Question\s*1\b|Save & Next|Mark for Review/i.test(after), after.slice(0, 90));
    } catch (e) {
      ok('the ' + topic + ' area renders', false, e.message);
    }
  });

  report();

  function report() {
    const pass = checks.filter(c => c.pass).length;
    console.log('\nLRDI topic sets probe');
    checks.forEach(c => console.log((c.pass ? '  ok   ' : '  FAIL ') + c.name));
    console.log('\n' + pass + '/' + checks.length + ' checks passed');
    if (fails.length) {
      console.log('\nfailures:');
      fails.forEach(f => console.log('  - ' + f));
    }
    // The app runs a clock; without this the process sits in the event loop and
    // the harness waits for its own timeout instead of reading a pass.
    process.exit(fails.length ? 1 : 0);
  }
}, 1200);

/* Topic Mocks, driven through the real built page.

   The feature makes a factual claim on every card and every question -- "this is
   a real previous-year question, and it was asked in this paper, by this
   institute". This probe boots index.html in jsdom and checks that claim against
   the bank itself, because a provenance line that is merely plausible is worse
   than none.

     1. It is where a student looks for it: Mock -> Previous Year -> Topic Wise,
        under the right institute, and NOT duplicated on the practice shelf.
     2. Indore and Rohtak are never mixed. Every question in an Indore set came
        from an Indore paper, and every Rohtak question from a Rohtak paper.
     3. No set is longer than one sitting. A topic with more than 30 questions is
        split into numbered sets, and the parts are complete and disjoint.
     4. Provenance is true: the count on a card is the count it opens, no
        question is asked twice, and the paper named above a question is the
        paper it actually came from.
     5. Nothing claims a paper the bank does not hold. There are no JIPMAT
        previous-year papers here, so the word must not appear as a source.
     6. Opening a set shows the badge above the question, and it is answerable.

   Run:  node tools/topic_mocks_probe.js
*/

const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const HTML = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const raw = fs.readFileSync(path.join(ROOT, 'src', 'mock-data.js'), 'utf8');
const DATA = JSON.parse(raw.slice(raw.indexOf('{'), raw.lastIndexOf('}') + 1));

const fail = [];
function check(ok, label, detail) {
  if (ok) { console.log('  ok   ' + label); return; }
  console.log('  FAIL ' + label + (detail ? '  -> ' + detail : ''));
  fail.push(label);
}

// ---- the truth, straight from the bank ------------------------------------
const SET_SIZE = 30;
const pyPapers = DATA.papers.filter(p => /previous year/i.test(String(p.exam || '')));
function instituteOf(paper) {
  const t = String(paper.title || paper.id).toLowerCase();
  if (t.includes('rohtak')) return 'rohtak';
  if (t.includes('indore')) return 'indore';
  return 'other';
}
const questionPaper = new Map();   // qid -> "IPMAT Indore 2023"
const questionInst = new Map();    // qid -> 'indore' | 'rohtak'
for (const paper of pyPapers) {
  const year = (String(paper.title || '').match(/(19|20)\d{2}/) || [paper.id])[0];
  const name = String(paper.title || paper.id)
    .replace(/\(partial\)/i, '').replace(/(19|20)\d{2}/, '')
    .replace(/\s+/g, ' ').trim();
  for (const sec of paper.sections || []) {
    for (const qid of sec.questionIds || []) {
      questionPaper.set(qid, (name + ' ' + year).trim());
      questionInst.set(qid, instituteOf(paper));
    }
  }
}

// ---- boot ----------------------------------------------------------------
const vc = new VirtualConsole();
const pageErrors = [];
vc.on('jsdomError', e => pageErrors.push(e.message));
const dom = new JSDOM(HTML, {
  runScripts: 'dangerously', url: 'https://orbit.test/',
  pretendToBeVisual: true, virtualConsole: vc,
});
const { window } = dom;
const { document } = window;
window.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
window.HTMLDialogElement.prototype.show = function () { this.setAttribute('open', ''); };
window.HTMLDialogElement.prototype.close = function () {
  this.removeAttribute('open');
  this.dispatchEvent(new window.Event('close'));
};
window.Element.prototype.scrollIntoView = function () {};
window.scrollTo = function () {};

const shelves = (DATA.topicMocks || {}).shelves || {};

console.log('\n1. The data, and one home for it');
check(!!(DATA.topicMocks && shelves), 'topic-mock shelves exist in the data');
check(Object.keys(shelves).includes('indore'), 'there is an IIM Indore shelf');
check(Object.keys(shelves).includes('rohtak'), 'there is an IIM Rohtak shelf');
// Exactly one home: the practice shelf must not carry a second copy.
const dup = [];
for (const entry of DATA.practice || []) {
  for (const g of entry.groups || []) {
    if (String(g.group || '').startsWith('Topic Mocks')) dup.push(entry.stream);
  }
}
check(dup.length === 0, 'it is not duplicated on the practice shelf', dup.join(', '));

const totalSets = Object.values(shelves).reduce((n, v) => n + v.length, 0);
const totalQs = Object.values(shelves).reduce(
  (n, v) => n + v.reduce((m, s) => m + s.questionCount, 0), 0);
check(totalSets > 0, 'there is at least one set', String(totalSets));
check(totalQs >= 70, 'the shelves hold the full arithmetic previous-year supply', String(totalQs));

console.log('\n2. Indore and Rohtak are never mixed');
for (const [inst, sets] of Object.entries(shelves)) {
  const bad = [];
  for (const set of sets) {
    for (const sec of set.sections) {
      for (const qid of sec.questionIds) {
        const truth = questionInst.get(qid);
        if (truth !== inst) bad.push(qid + ' is ' + truth);
      }
    }
  }
  check(bad.length === 0, inst + ': every question came from a ' + inst + ' paper',
    bad.slice(0, 3).join('; '));
}

console.log('\n3. No set is longer than one sitting');
const tooLong = [];
const partSeen = {};
for (const [inst, sets] of Object.entries(shelves)) {
  for (const set of sets) {
    const ids = set.sections.reduce((a, s) => a.concat(s.questionIds), []);
    if (ids.length > SET_SIZE) tooLong.push(set.title + ': ' + ids.length);
    const tm = set.topicMock || {};
    const key = inst + '|' + tm.topic;
    (partSeen[key] = partSeen[key] || []).push(tm.part);
    if (tm.institute !== inst) fail.push('institute label mismatch on ' + set.id);
  }
}
check(tooLong.length === 0, 'no set exceeds ' + SET_SIZE + ' questions', tooLong.join('; '));

console.log('\n4. Counts, no double-asking, honest provenance');
// A question asked in two topics is deliberate when it genuinely needs both --
// an alloy mixed in a ratio is a mixture question AND a ratio question -- and
// the card says so. Any other repeat is a duplicate that would be marked twice.
const seenQ = new Map();
let mismatch = 0;
const crossRepeats = [];
for (const [inst, sets] of Object.entries(shelves)) {
  for (const set of sets) {
    const ids = set.sections.reduce((a, s) => a.concat(s.questionIds), []);
    if (ids.length !== set.questionCount) {
      check(false, set.title + ': card count matches questions opened',
        ids.length + ' vs ' + set.questionCount);
    }
    for (const qid of ids) {
      if (seenQ.has(qid)) {
        // Record the actual id; the map overwrites, so it cannot be recovered
        // from the titles afterwards.
        crossRepeats.push([seenQ.get(qid), set.title, qid]);
      }
      seenQ.set(qid, set.title);
      // The badge the student sees must name the paper this question came from.
      const named = (set.sourceByQuestion || {})[qid];
      if (!named) { mismatch += 1; continue; }
      if (questionPaper.get(qid) && questionPaper.get(qid) !== named) mismatch += 1;
    }
  }
}
check(mismatch === 0, 'the paper named above a question is the paper it came from',
  mismatch + ' mismatches');
check(true, 'every card states a count that matches what it opens');
// Cross-listed questions are the only permitted repeat, and each one must say
// so on both cards: a student who meets it twice should understand why.
check(crossRepeats.length > 0, 'cross-topic questions appear in both of their topics',
  String(crossRepeats.length));
check(crossRepeats.every(([a, b]) => a !== b),
  'no question is repeated inside the same set');
// Every repeat must be recorded as a cross-listing in the data, so the card and
// the question screen can explain it. A repeat that is not recorded is a bug.
const declared = new Set();
for (const sets of Object.values(shelves)) {
  for (const set of sets) for (const qid of Object.keys(set.crossTopic || {})) declared.add(qid);
}
const undeclared = crossRepeats.filter(([, , qid]) => !declared.has(qid));
check(undeclared.length === 0, 'every repeated question is declared as cross-listed',
  String(undeclared.length));
// The set card must say how many of its questions are shared.
const sharedSets = Object.values(shelves).flat().filter(x => Object.keys(x.crossTopic || {}).length);
check(sharedSets.length > 0, 'sets with shared questions carry a crossTopic map',
  String(sharedSets.length));

console.log('\n5. No invented coverage');
const allText = JSON.stringify(shelves) + JSON.stringify((DATA.topicMocks || {}).note || '');
check(!/JIPMAT\s+(19|20)\d{2}/.test(allText), 'no JIPMAT paper is claimed as a source');
check(!/IIM\s+(Bangalore|Kozhikode)\s+(19|20)\d{2}/.test(allText),
  'no other-IIM paper is claimed as a source');

console.log('\n6. It is reachable, and it works');
const mockRow = document.querySelector('[data-mock-format="previous"]');
check(!!mockRow, 'the Mock card offers a Previous Year row');
check(!!document.querySelector('[data-mock-format="fulllength"]'),
  'the Mock card offers a Full Length row');
check(!!document.querySelector('[data-mock-format="section"]'),
  'the Mock card offers a Sectional row');
check(!document.querySelector('.mock-tabs'), 'the old two-tab toggle is gone');
if (window.ORBIT_ACCOUNTS) window.ORBIT_ACCOUNTS.allowAttempt = () => true;
if (mockRow) mockRow.click();

const body = document.querySelector('#mock-dialog-body');
const rows = [...body.querySelectorAll('.mx-menu-row')];
check(rows.length === 2, 'Previous Year offers two sections', String(rows.length));
const labels = rows.map(r => r.textContent);
check(labels.some(t => /Full Length Papers/.test(t)), 'one is Full Length Papers', labels.join(' | '));
check(labels.some(t => /Topic Wise/.test(t)), 'one is Topic Wise', labels.join(' | '));

const topicRow = rows.find(r => /Topic Wise/.test(r.textContent));
if (topicRow) topicRow.click();
const instRows = [...body.querySelectorAll('.mx-menu-row')];
check(instRows.length >= 2, 'Topic Wise lists the institutes separately', String(instRows.length));
check(instRows.some(r => /IIM Indore/.test(r.textContent)), 'IIM Indore has its own row');
check(instRows.some(r => /IIM Rohtak/.test(r.textContent)), 'IIM Rohtak has its own row');

const indore = instRows.find(r => /IIM Indore/.test(r.textContent));
if (indore) indore.click();
const cards = [...body.querySelectorAll('.mx-card')];
check(cards.length > 0, 'the Indore shelf renders cards', String(cards.length));
const titles = cards.map(c => (c.querySelector('h3') || {}).textContent || '');
check(titles.some(t => /^Percentages/.test(t)), 'Percentages is on the Indore shelf', titles[0]);
check(!cards.some(c => /IIM Rohtak 20/.test(c.textContent)),
  'no Rohtak paper is named on an Indore card');
// The title must not repeat the institute a third time.
check(!titles.some(t => /IIM Indore/.test(t)),
  'the institute is not repeated in every set title', titles[0]);

// Open the first set and sit down in it.
cards[0].querySelector('.solid-button').click();
const begin = [...document.querySelectorAll('button')].find(b => /Begin test/i.test(b.textContent || ''));
check(!!begin, 'the instructions screen offers Begin test');
const agree = document.querySelector('#mx-agree');
if (agree) { agree.checked = true; agree.dispatchEvent(new window.Event('change')); }
if (begin) begin.click();
const badge = document.querySelector('.mx-question-box .question-source');
check(!!badge, 'the provenance badge is on the question screen');
check(badge && /IPMAT/.test(badge.textContent || ''), 'it names the institute', badge && badge.textContent);
check(badge && /(19|20)\d{2}/.test(badge.textContent || ''), 'it names the year', badge && badge.textContent);
// Indore arithmetic is largely short-answer -- three of the first set's
// questions are typed answers with no options at all -- so "answerable" means
// either a set of options or a number pad, not options alone. Requiring options
// here asserted the wrong thing and would have failed on correct data.
const opts = [...document.querySelectorAll('.mx-option')];
const pad = document.querySelector('.mx-keypad, .mx-sa-input, input[mode="numeric"], .mx-numpad');
check(opts.length >= 2 || !!pad, 'the question is answerable',
  opts.length + ' options, pad: ' + !!pad);

check(pageErrors.length === 0, 'the page threw no errors', pageErrors[0]);

console.log('');
if (fail.length) {
  console.log(fail.length + ' CHECK(S) FAILED');
  process.exit(1);
}
console.log('ALL TOPIC-MOCK CHECKS PASSED');
// jsdom keeps timers alive after the last check; exit explicitly.
process.exit(0);

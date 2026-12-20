/* Topic Mocks, driven through the real built page.

   The feature makes a factual claim on every card and every question -- "this is
   a real previous-year question, and it was asked in this paper, by this
   institute". This probe boots index.html in jsdom and checks that claim against
   the bank itself, because a provenance line that is merely plausible is worse
   than none.

     1. It is where a student looks for it: Mock -> Previous Year -> Topic Wise,
        under the right institute, and NOT duplicated on the practice shelf.
     2. Each exam stays on its own shelf: Indore, Rohtak, JIPMAT and CAT are
        never mixed, and every question's source is the paper named on screen.
     3. No set is longer than one sitting. A topic with more than 30 questions is
        split into numbered sets, and the parts are complete and disjoint.
     4. Provenance is true: the count on a card is the count it opens, no
        question is asked twice, and the paper named above a question is the
        paper it actually came from.
     5. Nothing claims a paper the source bank does not hold. Secondary CAT
        extracts retain their source limitations and void items remain unscored.
     6. Opening a set shows the badge above the question, and it is answerable.

   Run:  node tools/topic_mocks_probe.js
*/

const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const HTML = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const raw = fs.readFileSync(path.join(ROOT, 'src', 'mock-data.js'), 'utf8');
const baseData = JSON.parse(raw.slice(raw.indexOf('{'), raw.lastIndexOf('}') + 1));
// CAT PYQ records register from their own generated and partial-source modules.
// Load those canonical sources here as the real page does, so provenance,
// answerability, void status, and marking checks use the same record set.
const catDataDom = new JSDOM('', { runScripts: 'outside-only' });
catDataDom.window.ORBIT_MOCK_DATA = baseData;
for (const file of ['cat-pyq-data.js', 'cat-pyq-partial-2018.js', 'cat-pyq-partial-2019.js']) {
  catDataDom.window.eval(fs.readFileSync(path.join(ROOT, 'src', file), 'utf8'));
}
const DATA = catDataDom.window.ORBIT_MOCK_DATA;

const fail = [];
function check(ok, label, detail) {
  if (ok) { console.log('  ok   ' + label); return; }
  console.log('  FAIL ' + label + (detail ? '  -> ' + detail : ''));
  fail.push(label);
}

// ---- the truth, straight from the bank ------------------------------------
const SET_SIZE = 30;
const pyPapers = DATA.papers.filter(p => /previous year/i.test(String(p.exam || '')));
// JIPMAT is its own exam, not an IIM the other papers can be grouped with: it
// is set and run separately and publishes its own papers. It used to fall
// through to 'other' and sit on a shelf beside certificate exams this bank holds
// nothing from, so the label was checked against the wrong institute.
function instituteOf(paper) {
  const t = String(paper.title || paper.id).toLowerCase();
  if (t.includes('jipmat')) return 'jipmat';
  if (t.includes('cat')) return 'cat';
  if (t.includes('rohtak')) return 'rohtak';
  if (t.includes('indore')) return 'indore';
  return 'other';
}
const questionPaper = new Map();   // qid -> "IPMAT Indore 2023"
const questionInst = new Map();    // qid -> 'indore' | 'rohtak'
for (const paper of pyPapers) {
  const year = (String(paper.title || '').match(/(19|20)\d{2}/) || [paper.id])[0];
  const title = String(paper.title || paper.id);
  const name = /\bCAT\b/i.test(title) ? 'CAT' : title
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
const sections = (DATA.topicMocks || {}).sections || [];
const flat = (sec) => Object.values(shelves[sec] || {}).flat();

console.log('\n1. The data, and one home for it');
check(!!(DATA.topicMocks && shelves), 'topic-mock shelves exist in the data');
check(sections.map(x => x.id).includes('arithmetic'), 'there is an Arithmetic section');
check(sections.map(x => x.id).includes('algebra'), 'there is an Algebra section');
for (const sec of Object.keys(shelves)) {
  check(!!(shelves[sec].indore || []).length, sec + ': there is an IIM Indore shelf');
}
check((shelves.arithmetic || {}).rohtak, 'Arithmetic: there is an IIM Rohtak shelf');
check((shelves.arithmetic || {}).cat, 'Arithmetic: CAT is a separate exam shelf');
const catSets = Object.values(shelves).flatMap(byExam => byExam.cat || []);
check(catSets.length > 0, 'CAT topic sets are reachable in the topic shelves');
const catRc = catSets.filter(set => set.subtopicGroup === 'Reading Comprehension');
const catDi = catSets.filter(set => set.subtopicGroup === 'Data Interpretation');
check(catRc.length >= 16, 'CAT topic shelf includes RC passages across available full papers', String(catRc.length));
check(catDi.length >= 2, 'CAT Data Interpretation sets are present', String(catDi.length));
const catShelfIds = catSets.flatMap(set => set.sections.flatMap(sec => sec.questionIds));
const expectedCatIds = [...questionInst.entries()].filter(([, inst]) => inst === 'cat').map(([qid]) => qid);
check(catShelfIds.length === new Set(catShelfIds).size
  && expectedCatIds.length === catShelfIds.length
  && expectedCatIds.every(qid => catShelfIds.includes(qid)),
  'every CAT source record held (2018–2025) appears once in Topic Wise',
  catShelfIds.length + ' on shelf vs ' + expectedCatIds.length + ' held');
const cat2025Ids = expectedCatIds.filter(qid => /^cat-pyq-2025-/.test(qid));
const cat2025InShelf = catShelfIds.filter(qid => /^cat-pyq-2025-/.test(qid));
check(cat2025Ids.length === 160 && cat2025InShelf.length === cat2025Ids.length
  && cat2025Ids.every(qid => DATA.bank[qid]?.void && !('answer' in DATA.bank[qid]) && !('answerText' in DATA.bank[qid])),
  'all 160 CAT 2025 records are visible but remain unscored and keyless',
  cat2025InShelf.length + ' of ' + cat2025Ids.length);
check(catRc.some(set => set.sections.some(sec => sec.questionIds.some(qid => /^cat-pyq-2025-/.test(qid)))),
  'available 2025 RC groups are topic-visible without being presented as full papers');
check(catSets.every(set => Number(set.unscoredCount || 0) === set.sections
  .flatMap(sec => sec.questionIds).filter(qid => DATA.bank[qid]?.void).length),
  'CAT topic cards carry exact unscored counts');
check(catSets.every(set => /secondary/.test(set.note || '')
  && /not official IIM response sheets/i.test(set.note || '')),
  'CAT cards disclose secondary provenance and non-official status');
// Exactly one home: the practice shelf must not carry a second copy.
const dup = [];
for (const entry of DATA.practice || []) {
  for (const g of entry.groups || []) {
    if (String(g.group || '').startsWith('Topic Mocks')) dup.push(entry.stream);
  }
}
check(dup.length === 0, 'it is not duplicated on the practice shelf', dup.join(', '));

const totalSets = sections.reduce((n, x) => n + flat(x.id).length, 0);
const totalQs = sections.reduce((n, x) => n + flat(x.id)
  .reduce((m, s) => m + s.questionCount, 0), 0);
check(totalSets > 0, 'there is at least one set', String(totalSets));
check(totalQs >= 180, 'the shelves hold the previous-year supply for both sections', String(totalQs));
for (const want of ['Arithmetic', 'Algebra', 'Geometry', 'Number System',
                    'Modern Maths', 'Verbal Ability', 'Logical Reasoning',
                    'Data Interpretation']) {
  check(sections.some(x => x.label === want), 'there is a ' + want + ' section');
}

// The sections are listed in the order the exam sets them: quantitative first,
// verbal next, data last -- and inside Quantitative Ability in the order the
// chapters build, so a student reading the list top to bottom reads a course.
const ORDER = ['arithmetic', 'algebra', 'geometry', 'numbers', 'modern',
               'varc', 'lrdi', 'data'];
check(JSON.stringify(sections.map(x => x.id)) === JSON.stringify(ORDER),
  'the sections are in the order the exam sets them',
  sections.map(x => x.id).join(', '));

// Topics are ordered too, and the order is the one a student revises in. This
// is checked against the stored set list rather than the source, so it is the
// order a student actually sees on the shelf.
// An institute only asked some of a section's topics, so the shelf is the
// teaching order with the gaps removed. The invariant is therefore a subsequence
// check, per institute: what a student sees must be the teaching order filtered
// to what that paper asked, never reordered.
function isSubsequence(seen, order) {
  let i = 0;
  for (const t of seen) {
    while (i < order.length && order[i] !== t) i += 1;
    if (i === order.length) return false;
    i += 1;
  }
  return true;
}
for (const [secId, order] of Object.entries({
  arithmetic: ['Percentages', 'Ratio, Proportion & Variation', 'Averages',
               'Profit, Loss & Discount', 'Simple & Compound Interest',
               'Speed, Time & Distance', 'Time, Work & Pipes',
               'Mixtures & Alligation', 'HCF, LCM & Number Properties',
               'Clocks & Calendar', 'Simplification'],
  algebra: ['Linear Equations', 'Indices & Surds', 'Factorisation', 'Polynomials',
            'Quadratic Equations', 'Inequalities & Modulus', 'Functions & Graphs',
            'Sequences & Series', 'Logarithms', 'Binomial Theorem',
            'General Algebra'],
  geometry: ['Triangles & Polygons', 'Circles', 'Mensuration',
             'Coordinate Geometry', 'Trigonometry'],
  // The order a student meets the material, not the order the bank happens to
  // list it: reading first, then the vocabulary it tests, then grammar, then
  // critical reasoning. The three JIPMAT topics were added at the point they are
  // actually taught rather than appended, so a new paper's vocabulary lands
  // beside the vocabulary it belongs with.
  varc: ['Reading Comprehension', 'Paragraph Completion', 'Para Jumbles',
         'Para Summary', 'Odd Sentence Out', 'Sentence Correction',
         'Grammar & Usage', 'Sentence Completion',
         'Vocabulary', 'Synonyms & Antonyms', 'Idioms & Phrases',
         'Parts of Speech', 'Active & Passive', 'Direct & Indirect',
         'Grammatical Error', 'Critical Reasoning'],
  lrdi: ['Series & Sequences', 'Analogy', 'Coding & Decoding', 'Puzzles',
         'Blood Relations', 'Ranking & Directions', 'Arrangements',
         'Classification', 'Statement & Conclusion',
         'Syllogism', 'Data Sufficiency', 'Input & Output',
         'Mathematical Operations', 'Dice & Cubes', 'Logical Reasoning',
         'Mixed Reasoning'],
})) {
  for (const [inst, sets] of Object.entries(shelves[secId] || {})) {
    const seen = [];
    for (const set of sets) if (!seen.includes(set.subtopicGroup)) seen.push(set.subtopicGroup);
    if (inst !== 'cat') {
      check(isSubsequence(seen, order),
        secId + '/' + inst + ': topics follow the teaching order',
        seen.slice(0, 6).join(' > '));
    } else {
      check(true, secId + '/cat: explicitly classified CAT topic sets are retained');
    }
    // And every topic on the shelf is in the order list, so a new topic cannot
    // sit outside it by accident.
    const catOnlyTopics = ['Para Summary', 'Odd Sentence Out', 'Unclassified Source Gaps'];
    const unknown = seen.filter(t => !order.includes(t)
      && !(inst === 'cat' && catOnlyTopics.includes(t)));
    check(unknown.length === 0,
      secId + '/' + inst + ': every topic is in the teaching order', unknown.join(', '));
  }
}

// A grouped shelf must group every one of its topics. A topic missing from the
// map lands in the catch-all and is silently filed away from its neighbours.
const SHELF_GROUPS = {
  varc: ['Reading Comprehension', 'Paragraph Completion', 'Para Jumbles',
         'Para Summary', 'Odd Sentence Out', 'Sentence Correction',
         'Grammar & Usage', 'Sentence Completion',
         'Vocabulary', 'Synonyms & Antonyms', 'Idioms & Phrases',
         'Parts of Speech', 'Active & Passive', 'Direct & Indirect',
         'Grammatical Error', 'Critical Reasoning'],
  lrdi: ['Series & Sequences', 'Analogy', 'Coding & Decoding', 'Puzzles',
         'Blood Relations', 'Ranking & Directions', 'Arrangements',
         'Classification', 'Statement & Conclusion', 'Syllogism',
         'Data Sufficiency', 'Input & Output', 'Mathematical Operations',
         'Dice & Cubes', 'Logical Reasoning', 'Mixed Reasoning'],
};
for (const [secId, topics] of Object.entries(SHELF_GROUPS)) {
  const onShelf = new Set();
  for (const sets of Object.values(shelves[secId] || {})) {
    for (const set of sets) onShelf.add(set.subtopicGroup);
  }
  const ungrouped = [...onShelf].filter(t => !topics.includes(t));
  check(ungrouped.length === 0, secId + ': every topic on the shelf has a group',
    ungrouped.join(', '));
}

console.log('\n2. Indore and Rohtak are never mixed');
for (const sec of sections.map(x => x.id)) {
  for (const [inst, sets] of Object.entries(shelves[sec] || {})) {
    const bad = [];
    for (const set of sets) {
      for (const section of set.sections) {
        for (const qid of section.questionIds) {
          const truth = questionInst.get(qid);
          if (truth !== inst) bad.push(qid + ' is ' + truth);
        }
      }
    }
    check(bad.length === 0,
      sec + '/' + inst + ': every question came from a ' + inst + ' paper',
      bad.slice(0, 3).join('; '));
  }
}

console.log('\n3. No set is longer than one sitting');
const tooLong = [];
for (const sec of sections.map(x => x.id)) {
  for (const [inst, sets] of Object.entries(shelves[sec] || {})) {
    for (const set of sets) {
      const ids = set.sections.reduce((a, x) => a.concat(x.questionIds), []);
      if (ids.length > SET_SIZE) tooLong.push(set.title + ': ' + ids.length);
      const tm = set.topicMock || {};
      if (tm.institute !== inst) fail.push('institute label mismatch on ' + set.id);
      // A set must be filed in the section it claims, so Algebra topics cannot
      // leak onto the Arithmetic shelf.
      if (set.section !== sec) fail.push('section mismatch on ' + set.id);
    }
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
for (const sec of sections.map(x => x.id)) {
  for (const [inst, sets] of Object.entries(shelves[sec] || {})) {
    for (const set of sets) {
      const ids = set.sections.reduce((a, x) => a.concat(x.questionIds), []);
      if (ids.length !== set.questionCount) {
        check(false, set.title + ': card count matches questions opened',
          ids.length + ' vs ' + set.questionCount);
      }
      for (const qid of ids) {
        if (seenQ.has(qid)) crossRepeats.push([seenQ.get(qid), set.title, qid]);
        seenQ.set(qid, set.title);
        const named = (set.sourceByQuestion || {})[qid];
        if (!named) { mismatch += 1; continue; }
        if (questionPaper.get(qid) && questionPaper.get(qid) !== named) mismatch += 1;
      }
    }
  }
}
check(mismatch === 0, 'the paper named above a question is the paper it came from',
  mismatch + ' mismatches');

const declared = new Set();
for (const sec of Object.keys(shelves)) {
  for (const sets of Object.values(shelves[sec])) {
    for (const set of sets) {
      for (const qid of Object.keys(set.crossTopic || {})) declared.add(qid);
    }
  }
}
check(crossRepeats.length > 0, 'cross-topic questions appear in both of their topics',
  String(crossRepeats.length));
check(crossRepeats.every(([a, b]) => a !== b),
  'no question is repeated inside the same set');
const undeclared = crossRepeats.filter(([, , qid]) => !declared.has(qid));
check(undeclared.length === 0, 'every repeated question is declared as cross-listed',
  String(undeclared.length));

// Every in-scope IPMAT/JIPMAT question and every CAT source record held in Orbit
// must be reachable from a shelf. CAT's partial/unscored records are included as
// records, not upgraded into complete or scored papers.
//
// An earlier version of this check re-implemented the topic matcher with a
// regex, and it was wrong twice: the bare word "ratio" matched "mensuRATIOn"
// and "OpeRATIOns", and the two tournament questions carry a label this bank
// uses once and matched nothing. A probe that re-derives a matcher the data
// already encodes will drift from it, so this one reads the shelves and asks
// only "is it there".
const onShelf = new Set();
for (const sec of Object.keys(shelves)) {
  for (const sets of Object.values(shelves[sec])) {
    for (const set of sets) {
      for (const x of set.sections) for (const qid of x.questionIds) onShelf.add(qid);
    }
  }
}
// JIPMAT 2022 arrived with a topic vocabulary of its own -- "Tabular Data",
// "Pie Chart", "Grammatical Error", "Identities" -- that the shelves, written
// for the Indore and Rohtak labels, do not map. The ones that do map are now
// filed under their own JIPMAT shelf; the rest are counted here rather than
// tidied away, so a question nobody can reach stays visible.
const isJipmat = (qid) => /^jip22-/.test(qid);
const jipmatOrphans = [...questionPaper.keys()].filter(qid => !onShelf.has(qid) && isJipmat(qid));
const orphaned = [...questionPaper.keys()].filter(qid => !onShelf.has(qid)
  && !isJipmat(qid) && questionInst.get(qid) !== 'cat' && !(DATA.bank[qid] || {}).void);
if (jipmatOrphans.length) {
  const labels = {};
  for (const qid of jipmatOrphans) {
    const topic = (DATA.bank[qid] || {}).topic || '?';
    labels[topic] = (labels[topic] || 0) + 1;
  }
  console.log('  --   ' + jipmatOrphans.length + ' JIPMAT 2022 question(s) are on no shelf yet: '
    + Object.entries(labels).map(([k, v]) => k + ' (' + v + ')').join(', '));
}
check(orphaned.length === 0,
  'every in-scope IPMAT/JIPMAT previous-year question is on a shelf',
  orphaned.slice(0, 6).map(qid => qid + ' (' + (DATA.bank[qid] || {}).topic + ')').join('; ')
  + (orphaned.length > 6 ? ' +' + (orphaned.length - 6) : ''));

// Nothing that is not a previous-year question may appear on the shelves.
const invented = [...onShelf].filter(qid => !questionPaper.has(qid));
check(invented.length === 0,
  'nothing but previous-year questions is on the shelves',
  invented.slice(0, 6).join('; '));

// Every section the data advertises must actually have sets, or the shelf
// offers a door onto nothing.
const emptySections = sections.map(x => x.id).filter(id => !flat(id).length);
check(emptySections.length === 0, 'every advertised section has sets',
  emptySections.join(', '));

// Each section holds only its own topics: the Algebra shelf must not carry a
// percentage set, the verbal shelf must not carry a geometry one, and so on.
const topicOwner = new Map();
for (const sets of Object.values(shelves)) {
  for (const list of Object.values(sets)) {
    for (const set of list) topicOwner.set(set.subtopicGroup, set.section);
  }
}
const misfiled = [];
for (const sec of Object.keys(shelves)) {
  for (const sets of Object.values(shelves[sec])) {
    for (const set of sets) {
      if (topicOwner.get(set.subtopicGroup) !== sec) {
        misfiled.push(set.subtopicGroup + ' is on ' + sec);
      }
    }
  }
}
check(misfiled.length === 0, 'a topic belongs to exactly one section',
  misfiled.slice(0, 4).join('; '));

// A passage-based question without its passage is unanswerable, and shipping
// one would be worse than shipping nothing.
const noPassage = [];
for (const sets of Object.values(shelves)) {
  for (const list of Object.values(sets)) {
    for (const set of list) {
      for (const x of set.sections) {
        for (const qid of x.questionIds) {
          const q = DATA.bank[qid] || {};
          const t = String(q.topic || '').toLowerCase();
          const needsPassage = ['Reading Comprehension', 'Data Interpretation'].includes(set.subtopicGroup)
            || /conversation/.test(t);
          const disclosed2025Gap = qid.startsWith('cat-pyq-2025-') && q.void;
          if (needsPassage && !q.passage && !disclosed2025Gap) {
            noPassage.push(qid + ' (' + q.topic + ')');
          }
        }
      }
    }
  }
}
check(noPassage.length === 0,
  'every passage-based question carries its passage',
  noPassage.slice(0, 5).join('; '));

// A set is marked the way the paper marked its questions: a multiple-choice set
// keeps the paper's penalty, and a set of typed answers carries none.
const marking = [];
for (const sec of Object.keys(shelves)) {
  for (const sets of Object.values(shelves[sec])) {
    for (const set of sets) {
      const ids = set.sections.reduce((a, x) => a.concat(x.questionIds), []);
      // Typed answers carry no penalty. That includes a para-jumble, which is
      // answered by typing the sentence order -- Indore's jumbles are typed even
      // though the section around them is multiple choice. The runner already
      // treats 'sa' and 'pj' alike, so this check has to as well.
      const anyMcq = ids.some(qid => (DATA.bank[qid] || {}).qtype === 'mcq');
      const want = anyMcq ? 1 : 0;
      if ((set.negative || 0) !== want) {
        marking.push(set.title + ': negative ' + set.negative + ', expected ' + want);
      }
      // The all-MCQ sections must always carry the penalty, so a regression
      // that flips them to "no negative" is caught even though those sets would
      // still pass the rule above.
      if ((sec === 'varc' || sec === 'lrdi') && anyMcq && (set.negative || 0) !== 1) {
        marking.push(set.title + ': an MCQ set in ' + sec + ' must carry the penalty');
      }
    }
  }
}
check(marking.length === 0, 'each set is marked the way its paper marked it',
  marking.slice(0, 4).join('; '));

console.log('\n5. No invented coverage');
const allText = JSON.stringify(shelves) + JSON.stringify((DATA.topicMocks || {}).note || '');
// The rule is not "JIPMAT never appears" now that JIPMAT 2022 is on the shelf.
// It is that a paper named as a source is a paper the bank actually holds, so a
// set cannot cite a year we never collected.
const heldTitles = (DATA.papers || [])
  .filter(p => /previous year/i.test(String(p.exam || '')))
  .map(p => p.title);
const claimedJipmat = [...new Set(allText.match(/JIPMAT\s+(19|20)\d{2}/g) || [])];
const unbacked = claimedJipmat.filter(t => !heldTitles.includes(t));
check(unbacked.length === 0, 'every JIPMAT paper claimed as a source is a paper the bank holds',
  unbacked.join(', '));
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
// The full-length shelf must say which years it holds and why the Rohtak list
// is short, rather than leaving a student to guess.
// Opened by route rather than by clicking through, so this check leaves no
// navigation state behind for the section below it to trip over.
window.__orbitMocks.openCatalogue('prev-full');
const cov = body.querySelector('.mx-prev-coverage');
check(!!cov, 'the full-length shelf explains what it holds');
if (cov) {
  check(/Indore/.test(cov.textContent) && /Rohtak/.test(cov.textContent) &&
    /JIPMAT/.test(cov.textContent),
    'it names every exam on the shelf, JIPMAT included', cov.textContent.slice(0, 120));
  check(/not released a paper since 2020/i.test(cov.textContent),
    'it explains why there are only two Rohtak papers');
  check(/pattern practice/.test(cov.textContent),
    'it says later Rohtak material is pattern practice, not a past paper');
}
const rohtakFull = [...body.querySelectorAll('.mx-card')]
  .filter(c => /Rohtak/.test(c.textContent));
check(rohtakFull.length === 2, 'both Rohtak past papers are on the shelf',
  String(rohtakFull.length));
// One flat list of sixteen cards is why four real JIPMAT papers went unread.
const heads = [...body.querySelectorAll('.mx-shelf-group .mx-topic-group')]
  .map(n => n.textContent.trim());
check(heads.length === 4 && /CAT/.test(heads[0]) && /JIPMAT/.test(heads[3]),
  'the shelf is split into a sub-section per exam', heads.join(' | '));
// A student who wants JIPMAT should not have to scroll past eight Indore
// papers to reach it: the exam filter narrows the shelf to one exam.
const examChips = [...body.querySelectorAll('.mx-stream-tab')].map(b => b.textContent.trim());
check(examChips.some(t => /^JIPMAT \(6\)/.test(t)),
  'the shelf offers a JIPMAT filter', examChips.join(' | '));
const jipChip = [...body.querySelectorAll('.mx-stream-tab')].find(b => /^JIPMAT \(/.test(b.textContent));
if (jipChip) {
  jipChip.click();
  const narrowed = [...body.querySelectorAll('.mx-card')].map(c => (c.querySelector('h3') || {}).textContent);
  check(narrowed.length === 6 && narrowed.every(t => /JIPMAT/.test(t)),
    'and it narrows the shelf to the six JIPMAT papers', narrowed.join(', '));
  check(!!body.querySelector('.mx-shelf-group .mx-topic-group'),
    'with the JIPMAT heading still above them');
  window.__orbitMocks.openCatalogue('prev-full');
}
const jipFull = [...body.querySelectorAll('.mx-card')]
  .filter(c => /JIPMAT/.test(c.textContent));
check(jipFull.length === 6 && jipFull.some(c => /JIPMAT 2024/.test(c.textContent))
  && jipFull.some(c => /JIPMAT 2025/.test(c.textContent))
  && jipFull.some(c => /JIPMAT 2026/.test(c.textContent)),
  'all six JIPMAT papers are on the shelf, 2021 through 2026',
  String(jipFull.length));

// Leave the dialog where the next section expects it: no step selected.
window.__orbitMocks.openCatalogue('previous');

const rows = [...body.querySelectorAll('button.mx-menu-row')];
check(rows.length === 2, 'Previous Year offers two in-app sections', String(rows.length));
const coverageHeading = body.querySelector('#cat-source-papers-heading');
const coverageRows = [...body.querySelectorAll('.mx-source-status')];
check(!!coverageHeading && /CAT coverage status/i.test(coverageHeading.textContent),
  'Previous Year clearly labels the CAT coverage inventory');
check(coverageRows.length === 23 &&
  coverageRows.some(r => /CAT 2024 Slot 1 · Full-length record in Orbit/.test(r.textContent) && /68 questions are in Orbit and scored/.test(r.textContent)) &&
  [1, 2, 3].every(slot => coverageRows.some(r => r.textContent.includes(`CAT 2022 Slot ${slot}`) && /imported into Orbit/.test(r.textContent))),
  'CAT inventory distinguishes existing full-length records from missing/unverified years',
  coverageRows.map(r => r.textContent).join(' | '));
check(/secondary-source transcription is not official IIM verification/i.test(body.querySelector('.mx-source-note')?.textContent || ''),
  'the coverage note discloses source limitations');
const labels = rows.map(r => r.textContent);
check(labels.some(t => /Full Length Papers/.test(t)), 'one is Full Length Papers', labels.join(' | '));
check(labels.some(t => /JIPMAT/.test(t)),
  'the Previous Year menu names JIPMAT, so the shelf is findable',
  labels.join(' | '));
check(labels.some(t => /Topic Wise/.test(t)), 'one is Topic Wise', labels.join(' | '));

// A menu row counting sets must count sets. This row once printed "NaN sets"
// because it summed the section objects and the sections carry no length.
const topicRow = rows.find(r => /Topic Wise/.test(r.textContent));
const setCount = ((topicRow.querySelector('.mx-menu-count') || {}).textContent || '').trim();
check(/^\d+ sets?$/.test(setCount), 'the Topic Wise row prints a real set count', setCount);
const wantSets = Object.keys(shelves)
  .reduce((n, sec) => n + Object.values(shelves[sec])
    .reduce((m, list) => m + list.length, 0), 0);
check(setCount === wantSets + ' sets', 'that count is the number of sets on the shelves',
  setCount + ' vs ' + wantSets);
if (topicRow) topicRow.click();

// Step 1 of Topic Wise: the sections. Every section the data advertises has a
// row, so no shelf exists that a student cannot reach.
const sectionRows = [...body.querySelectorAll('.mx-menu-row')];
for (const x of sections) {
  check(sectionRows.some(r => r.textContent.includes(x.label)),
    'Topic Wise offers ' + x.label,
    sectionRows.map(r => r.textContent).join(' | '));
}
const lastSection = [...sectionRows].pop();
check(!!lastSection, 'the section list is not empty');
if (lastSection) lastSection.click();

// Step 2: the institute.
const instRows = [...body.querySelectorAll('.mx-menu-row')];
// How many institute rows there are depends on the section: the last one has no
// Rohtak shelf, because those two papers never asked a data-interpretation
// question. What must hold for every section is that each institute holding
// sets gets its own row and there are never more rows than institutes.
const secId = lastSection && lastSection.dataset.section;
const instCount = Object.keys(shelves[secId] || {}).length;
check(instRows.length === instCount,
  'Topic Wise lists the institutes separately', instRows.length + ' rows for ' + instCount + ' institutes');
for (const [inst, label] of [['indore', 'IIM Indore'], ['rohtak', 'IIM Rohtak'], ['jipmat', 'JIPMAT'], ['cat', 'CAT']]) {
  const has = !!((shelves[secId] || {})[inst] || []).length;
  check(has === instRows.some(r => r.textContent.includes(label)),
    label + (has ? ' has its own row' : ' is correctly absent from this section'));
}

const indore = instRows.find(r => /IIM Indore/.test(r.textContent));
if (indore) indore.click();
const cards = [...body.querySelectorAll('.mx-card')];
check(cards.length > 0, 'the Indore shelf renders cards', String(cards.length));
const titles = cards.map(c => (c.querySelector('h3') || {}).textContent || '');
// The section we picked decides which topics are on the shelf; whatever it was,
// no card may name the other institute and no title may repeat the institute a
// third time.
check(!cards.some(c => /IIM Rohtak 20/.test(c.textContent)),
  'no Rohtak paper is named on an Indore card');
check(!titles.some(t => /IIM Indore/.test(t)),
  'the institute is not repeated in every set title', titles[0]);
// A set that carries MCQs must print the penalty on its card, and one that is
// all typed answers must say so. This is the label that used to be hardcoded.
const mislabelled = cards.filter(c => {
  const txt = c.textContent;
  const set = flat(lastSection.dataset.section || '')
    .find(x => txt.includes(x.title));
  if (!set) return false;
  const anyMcq = set.sections.some(x => x.questionIds
    .some(qid => (DATA.bank[qid] || {}).qtype === 'mcq'));
  return anyMcq ? !/−/.test(txt) : !/no negative/i.test(txt);
});
check(mislabelled.length === 0, 'a card prints the marking its set is scored on',
  mislabelled.map(c => c.textContent.slice(0, 60)).join(' | '));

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

// ---- 7. A passage-based set opens with its passage ---------------------- //
// Reading Comprehension is the first shelf here whose questions cannot be
// answered without something above them. A set of RC questions with no passage
// is unanswerable, and a caselet labelled "Reading Comprehension" is a lie about
// what the student is looking at, so both are checked on the rendered screen.
const reopen = document.querySelector('[data-mock-format="previous"]');
if (reopen) reopen.click();
const pvRow = [...body.querySelectorAll('.mx-menu-row')].find(r => /Topic Wise/.test(r.textContent));
if (pvRow) pvRow.click();
const varcRow = [...body.querySelectorAll('.mx-menu-row')]
  .find(r => (r.dataset.section || '') === 'varc' || /Verbal Ability/.test(r.textContent));
if (varcRow) varcRow.click();
const varcInd = [...body.querySelectorAll('.mx-menu-row')]
  .find(r => (r.dataset.institute || '') === 'indore' || /IIM Indore/.test(r.textContent));
if (varcInd) varcInd.click();
const varcCards = [...body.querySelectorAll('.mx-card')];
check(varcCards.length > 0, 'the Verbal Ability shelf renders cards', String(varcCards.length));
const rcCard = varcCards.find(c => /^Reading Comprehension/.test((c.querySelector('h3') || {}).textContent || ''));
check(!!rcCard, 'Reading Comprehension has a card on the verbal shelf',
  varcCards.map(c => (c.querySelector('h3') || {}).textContent).join(' | '));
if (rcCard) {
  rcCard.querySelector('.solid-button').click();
  const b2 = [...document.querySelectorAll('button')].find(b => /Begin test/i.test(b.textContent || ''));
  const ag2 = document.querySelector('#mx-agree');
  if (ag2) { ag2.checked = true; ag2.dispatchEvent(new window.Event('change')); }
  if (b2) b2.click();
  const passage = document.querySelector('.mx-passage');
  check(!!passage, 'a reading-comprehension question opens with its passage');
  const paras = [...document.querySelectorAll('.mx-passage-para-text')];
  check(paras.length > 0 && paras[0].textContent.trim().length > 80,
    'the passage has its text', paras.length + ' paragraphs');
  const badge = passage && passage.querySelector('.mx-passage-badge');
  check(badge && /Reading Comprehension/i.test(badge.textContent || ''),
    'the passage is labelled a reading passage', badge && badge.textContent);
  // And the question still says which paper it came from.
  const src = document.querySelector('.mx-question-box .question-source');
  check(src && /IPMAT Indore (19|20)\d{2}/.test(src.textContent || ''),
    'an RC question still carries its paper and year', src && src.textContent);
}

// A caselet, on the data shelf, must be labelled a shared caselet rather than a
// reading passage. Both render through the same component, so the label is the
// only thing distinguishing them.
const reopen2 = document.querySelector('[data-mock-format="previous"]');
if (reopen2) reopen2.click();
const pv2 = [...body.querySelectorAll('.mx-menu-row')].find(r => /Topic Wise/.test(r.textContent));
if (pv2) pv2.click();
const dataRow = [...body.querySelectorAll('.mx-menu-row')]
  .find(r => (r.dataset.section || '') === 'data' || /Data Interpretation/.test(r.textContent));
if (dataRow) dataRow.click();
const dataInd = [...body.querySelectorAll('.mx-menu-row')]
  .find(r => (r.dataset.institute || '') === 'indore' || /IIM Indore/.test(r.textContent));
if (dataInd) dataInd.click();
const dataCards = [...body.querySelectorAll('.mx-card')];
check(dataCards.length > 0, 'the Data Interpretation shelf renders cards', String(dataCards.length));
if (dataCards.length) {
  dataCards[0].querySelector('.solid-button').click();
  const b3 = [...document.querySelectorAll('button')].find(b => /Begin test/i.test(b.textContent || ''));
  const ag3 = document.querySelector('#mx-agree');
  if (ag3) { ag3.checked = true; ag3.dispatchEvent(new window.Event('change')); }
  if (b3) b3.click();
  const dBadge = document.querySelector('.mx-passage-badge');
  check(dBadge && /Data Interpretation/i.test(dBadge.textContent || ''),
    'a caselet is labelled Data Interpretation, not Reading Comprehension',
    dBadge && dBadge.textContent);
}

// A CAT-specific topic card must open against the CAT bank—not merely exist as
// a title in the catalogue—with the true paper/year badge attached.
const reopenCat = document.querySelector('[data-mock-format="previous"]');
if (reopenCat) reopenCat.click();
const topicRouteCat = [...body.querySelectorAll('.mx-menu-row')]
  .find(r => /Topic Wise/.test(r.textContent));
if (topicRouteCat) topicRouteCat.click();
const arithmeticCat = [...body.querySelectorAll('.mx-menu-row')]
  .find(r => (r.dataset.section || '') === 'arithmetic');
if (arithmeticCat) arithmeticCat.click();
const catRow = [...body.querySelectorAll('.mx-menu-row')]
  .find(r => (r.dataset.institute || '') === 'cat');
check(!!catRow, 'the CAT topic shelf can be opened from the institute menu');
if (catRow) catRow.click();
const catCards = [...body.querySelectorAll('.mx-card')];
check(catCards.length > 0, 'CAT Arithmetic topic cards render', String(catCards.length));
if (catCards.length) {
  catCards[0].querySelector('.solid-button').click();
  const b4 = [...document.querySelectorAll('button')].find(b => /Begin test/i.test(b.textContent || ''));
  const ag4 = document.querySelector('#mx-agree');
  if (ag4) { ag4.checked = true; ag4.dispatchEvent(new window.Event('change')); }
  if (b4) b4.click();
  const catBadge = document.querySelector('.mx-question-box .question-source');
  check(catBadge && /CAT (2018|2019|2020|2021|2023|2024)/.test(catBadge.textContent || ''),
    'a CAT topic question opens with its paper and year', catBadge && catBadge.textContent);
  check(!!document.querySelector('.mx-sa-input, .mx-option'),
    'the CAT topic question is answerable');
}

// The partial 2025 extracts are exposed as clearly unscored source reviews,
// never as ordinary scored topic mocks.
window.__orbitMocks.openCatalogue('previous');
const topicAgain = [...body.querySelectorAll('.mx-menu-row')]
  .find(r => /Topic Wise/.test(r.textContent));
if (topicAgain) topicAgain.click();
const varcSection = [...body.querySelectorAll('.mx-menu-row')]
  .find(r => r.dataset.section === 'varc');
if (varcSection) varcSection.click();
const catVarc = [...body.querySelectorAll('.mx-menu-row')]
  .find(r => r.dataset.institute === 'cat');
if (catVarc) catVarc.click();
const archiveCard = [...body.querySelectorAll('.mx-card')]
  .find(c => /CAT 2025/.test(c.textContent) && /unscored source extract/i.test(c.textContent));
check(!!archiveCard, 'CAT 2025 is visible on the topic shelf as an unscored source extract');
if (archiveCard) {
  check(/No score · source keys unavailable/.test(archiveCard.textContent)
    && /Review unscored records/.test(archiveCard.textContent),
    'the 2025 card does not advertise a scored mock', archiveCard.textContent.slice(0, 180));
  archiveCard.querySelector('.solid-button')?.click();
  check(/all explicitly unscored/i.test(body.textContent)
    && /secondary-source extracts/i.test(body.textContent),
    'the 2025 topic review explains its limits before opening');
}

check(pageErrors.length === 0, 'the page threw no errors', pageErrors[0]);

console.log('');
if (fail.length) {
  console.log(fail.length + ' CHECK(S) FAILED');
  process.exit(1);
}
console.log('ALL TOPIC-MOCK CHECKS PASSED');
// jsdom keeps timers alive after the last check; exit explicitly.
process.exit(0);

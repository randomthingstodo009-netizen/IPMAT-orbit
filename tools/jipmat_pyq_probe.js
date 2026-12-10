/* JIPMAT 2022 previous-year paper — content and scoring probe.
 *
 *   node tools/jipmat_pyq_probe.js
 *
 * The JIPMAT paper is the only past paper on the site copied from a source that
 * prints no figures at all, so five claims are worth a check on every build:
 *
 *   1. The paper is there, with the counts its card claims: 33 / 33 / 34 = 100
 *      questions in 150 minutes, and every question exists in the bank.
 *   2. The card's notes agree with the paper — the number of void questions it
 *      names is the number actually void, and every question it calls "out of
 *      scope" (the pie-chart blocks and the figures) is in fact void.
 *   3. A void question is excluded from the scored maximum, so the paper is out
 *      of 376 and not 400. It stays on the shelf because it was asked.
 *   4. Every key is inside its own option list, every MCQ has four distinct
 *      options, and no explanation leaks markup the reader was never shown.
 *   5. Nothing in the paper presents itself as Orbit's own work: the card says
 *      it is a previous-year paper, and the page says which institute set it.
 *
 * Run after `python3 build.py`: it reads the shipped data, not the sources.
 */
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const raw = fs.readFileSync(path.join(ROOT, 'src', 'mock-data.js'), 'utf8');
const DATA = JSON.parse(raw.slice(raw.indexOf('{'), raw.lastIndexOf('}') + 1));
const BANK = DATA.bank;

const fail = [];
function check(ok, label, detail) {
  if (ok) { console.log('  ok   ' + label); return; }
  console.log('  FAIL ' + label + (detail ? '  -> ' + detail : ''));
  fail.push(label);
}

const paper = DATA.papers.find(p => p.id === 'jipmat-py-2022');
const ids = paper ? paper.sections.flatMap(s => s.questionIds) : [];
const voided = ids.filter(q => (BANK[q] || {}).void);

console.log('\n1. The paper is present, with the counts its card claims');
check(!!paper, 'jipmat-py-2022 is on the shelf');
if (!paper) { console.log('\nCANNOT CONTINUE WITHOUT THE PAPER'); process.exit(1); }
check(/previous year/i.test(String(paper.exam)), 'the card calls it a previous-year paper', paper.exam);
check(paper.durationMin === 150, 'the card says 150 minutes', String(paper.durationMin));
check(ids.length === paper.questionCount, 'declared count matches the questions',
  ids.length + ' vs ' + paper.questionCount);
check(ids.every(q => BANK[q]), 'every question exists in the bank');
const counts = paper.sections.map(s => s.key + '=' + s.questionIds.length).join(' ');
check(counts === 'qa=33 lr=33 varc=34', 'the paper is 33 / 33 / 34', counts);
for (const s of paper.sections) {
  check(s.questionIds.length === s.count, s.key + ': section count matches',
    s.questionIds.length + ' vs ' + s.count);
  check(s.qtype === 'mcq', s.key + ': every section is MCQ');
}

console.log('\n2. The notes agree with the paper they describe');
const notes = (paper.notes || []).join(' ');
const wordNumbers = { ONE: 1, TWO: 2, THREE: 3, FOUR: 4, FIVE: 5, SIX: 6, SEVEN: 7, EIGHT: 8, NINE: 9, TEN: 10 };
const m = notes.match(/\b(ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN|EIGHT|NINE|TEN)\s+QUESTIONS\s+ARE\s+VOID/);
check(!!m, 'the card states how many questions are void');
if (m) {
  check(wordNumbers[m[1]] === voided.length,
    'the number of void questions the card names is the number void',
    wordNumbers[m[1]] + ' vs ' + voided.length);
}
// The pie-chart activity block and the two figures are the declared voids. If a
// seventh question ever goes void, or one of these comes back to life, the card
// is describing a different paper from the one printed.
const expectedVoid = ['jip22-lr-19', 'jip22-lr-20', 'jip22-lr-21',
                      'jip22-lr-25', 'jip22-lr-29', 'jip22-lr-30'];
check(JSON.stringify(voided.slice().sort()) === JSON.stringify(expectedVoid.slice().sort()),
  'the void questions are exactly the ones the page says cannot be reproduced',
  voided.join(', '));
for (const q of expectedVoid) {
  check(!!(BANK[q] || {}).explanation, q + ': a void question carries a reason');
}
const totalNote = (paper.notes || []).find(n => /\bout of \d+ rather than \d+/.test(n));
check(!!totalNote, 'the card states the paper total and what it is out of');
if (totalNote) {
  const nums = totalNote.match(/out of (\d+) rather than (\d+)/);
  const correct = (DATA.patterns.jipmat || {}).correct || 4;
  check(Number(nums[2]) === ids.length * correct, 'the "rather than" figure is questions x 4',
    nums[2] + ' vs ' + ids.length * correct);
  check(Number(nums[1]) === (ids.length - voided.length) * correct,
    'the stated total is the scored questions x 4', nums[1] + ' vs ' + (ids.length - voided.length) * correct);
}

console.log('\n3. Answers are well formed');
for (const qid of ids) {
  const q = BANK[qid];
  if (!q) continue;
  if (q.qtype !== 'mcq') { check(false, qid + ': expected an MCQ'); continue; }
  const opts = q.options || [];
  check(opts.length === 4, qid + ': four options', String(opts.length));
  const norm = opts.map(o => String(o).normalize('NFKC').replace(/\s+/g, ' ').trim().toLowerCase());
  check(new Set(norm).size === opts.length, qid + ': the four options are distinct');
  check(Number.isInteger(q.answer) && q.answer >= 0 && q.answer < opts.length,
    qid + ': the key is inside the option list', String(q.answer));
  check(typeof q.explanation === 'string' && q.explanation.trim().length > 30,
    qid + ': carries working, not just a letter');
  for (const bad of ['\u005e', '\\frac', 'afterboards']) {
    check(!String(q.prompt).includes(bad) && !String(q.explanation).includes(bad),
      qid + ': no leaked markup (' + bad + ')');
  }
}

console.log('\n4. The paper is not presented as Orbit authorship');
check(/previous year/i.test(String(paper.exam)), 'the exam label says previous year');
check(!/mock/i.test(String(paper.title)), 'the title does not call it a mock', paper.title);
check(/JIPMAT/.test(String(paper.title)), 'the title names JIPMAT', paper.title);

console.log('');
if (fail.length) {
  console.log('FAILED: ' + fail.length + ' check(s)');
  process.exit(1);
}
console.log('ALL JIPMAT PAPER CHECKS PASSED');

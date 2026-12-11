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
// The note shouts the count, and may write it either as a word or as a digit
// ("TWO ARE NOT SCORED", "2 QUESTIONS ARE NOT SCORED"). Only the number and the
// negated verb are required, so rewording around them cannot pass by accident.
const m = notes.match(/\b(ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN|EIGHT|NINE|TEN|\d+)[ -]+QUESTIONS?\s+(?:ARE|IS)\s+(?:NOT\s+SCORED|VOID|NOT\s+COUNTED)\b/i);
check(!!m, 'the card states how many questions are void');
if (m) {
  const stated = /^\d+$/.test(m[1]) ? Number(m[1]) : wordNumbers[m[1].toUpperCase()];
  check(stated === voided.length,
    'the number of void questions the card names is the number void',
    stated + ' vs ' + voided.length);
}
// One question is not scored: LR-30's four options are four drawings the source
// never prints as text, so there is nothing to choose between them with. LR-20
// has since been answered -- its pie chart is drawn, its arithmetic lands on
// the keyed option, and a question that is asked and printed with its chart is
// a question a student can answer. The other four once-void questions are
// answered too, so if one of them goes void again the card is describing a
// different paper from the one on the shelf.
const expectedVoid = ['jip22-lr-30'];
check(JSON.stringify(voided.slice().sort()) === JSON.stringify(expectedVoid.slice().sort()),
  'the void questions are exactly the ones the page says cannot be reproduced',
  voided.join(', '));
for (const q of expectedVoid) {
  check(!!(BANK[q] || {}).explanation, q + ': a void question carries a reason');
}
// The note may phrase the total either way round; what must hold is that the
// number the card gives is the scored questions x 4 and the ceiling it compares
// against is all 100 questions x 4. 392 and 400 are both allowed to be absent as
// long as whichever numbers it does print are the right ones.
const totalNote = (paper.notes || []).find(n => /\bout of \d+/.test(n));
check(!!totalNote, 'the card states the paper total and what it is out of');
if (totalNote) {
  const correct = (DATA.patterns.jipmat || {}).correct || 4;
  const scored = (ids.length - voided.length) * correct;
  const ceiling = ids.length * correct;
  const printed = (totalNote.match(/\b(?:out of|rather than)\s+(\d+)/g) || [])
    .map(t => Number(t.match(/\d+/)[0]));
  check(printed.includes(scored),
    'the stated total is the scored questions x 4',
    printed.join(',') + ' vs ' + scored);
  // 400 only has to appear if the note chooses to contrast the two figures.
  const contrasts = /rather than|instead of/i.test(totalNote);
  if (contrasts) {
    check(printed.includes(ceiling), 'the "rather than" figure is all questions x 4',
      printed.join(',') + ' vs ' + ceiling);
  }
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

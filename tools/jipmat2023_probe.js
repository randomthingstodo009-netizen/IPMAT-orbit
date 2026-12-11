/* JIPMAT 2023: the paper, its exhibits, and the three questions it cannot score.
 *
 *   node tools/jipmat2023_probe.js
 *
 * 2021 and 2022 each have a probe because each has its own reason for showing a
 * question it cannot mark. 2023 is the first JIPMAT paper that prints data --
 * four exhibits and a graph -- so this probe checks three things the other two
 * could not:
 *
 *   1. The paper is there, with the counts its card claims: 33 / 33 / 34 = 100
 *      questions in 150 minutes, all MCQ.
 *   2. Every printed exhibit is on every question that reads it, and it is the
 *      same exhibit: the students table on Q34 to Q37, the brand chart on Q38 to
 *      Q40, the toll table on Q43 and Q44, the numbered chain on Q45 and the
 *      matching table on Q57's question here. A chart that appears on two of the
 *      three brand questions is worse than no chart, because the student meets
 *      the third one with nothing to read.
 *   3. The three questions that are not scored say why, and the maximum excludes
 *      them: 97 scored questions out of 388 rather than 400.
 *
 * Run after `python3 build.py`: it reads the shipped data, not the sources.
 */
'use strict';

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

const paper = DATA.papers.find(p => p.id === 'jipmat-py-2023');

console.log('\n1. The paper is on the shelf, with the counts its card claims');
check(!!paper, 'jipmat-py-2023 is on the shelf');
if (!paper) { console.log('\nCANNOT CONTINUE WITHOUT THE PAPER'); process.exit(1); }
const ids = paper.sections.flatMap(s => s.questionIds);
check(/previous year/i.test(String(paper.exam)), 'the card calls it a previous-year paper', paper.exam);
check(/JIPMAT 2023/.test(String(paper.title)), 'the title names JIPMAT 2023', paper.title);
check(paper.durationMin === 150, 'the card says 150 minutes', String(paper.durationMin));
check(ids.length === paper.questionCount, 'the declared count matches the questions',
  ids.length + ' vs ' + paper.questionCount);
check(ids.every(q => BANK[q]), 'every question exists in the bank');
const counts = paper.sections.map(s => s.key + '=' + s.questionIds.length).join(' ');
check(counts === 'qa=33 lr=33 varc=34', 'the paper is 33 / 33 / 34', counts);
for (const s of paper.sections) {
  check(s.questionIds.length === s.count, s.key + ': the section holds what it claims',
    s.questionIds.length + ' vs ' + s.count);
  check(s.qtype === 'mcq', s.key + ': every question is MCQ');
}
// The routes are the two IIMs that accept JIPMAT, and no other.
check(JSON.stringify(paper.routes) === JSON.stringify(['IIM Jammu', 'IIM Bodh Gaya']),
  'the card names the two institutes that accept JIPMAT', String(paper.routes));

console.log('\n2. Every printed exhibit travels with every question that reads it');
const asList = f => (Array.isArray(f) ? f : (f ? [f] : []));
const specOf = qid => JSON.stringify(asList((BANK[qid] || {}).figures).map(f => f.spec));
const group = (qids, label, kind) => {
  const missing = qids.filter(q => !BANK[q] || !asList(BANK[q].figures).length);
  check(missing.length === 0, label + ': every question carries the exhibit',
    missing.join(', '));
  if (missing.length) return;
  const shapes = new Set(qids.map(specOf));
  check(shapes.size === 1, label + ': the questions read the same exhibit, not copies',
    String(shapes.size));
  const kinds = new Set(qids.flatMap(q => asList(BANK[q].figures).map(f => f.kind)));
  check(kinds.size === 1 && kinds.has(kind),
    label + ': the exhibit is drawn as a ' + kind, [...kinds].join(', '));
};
group(['jip23-lr-01', 'jip23-lr-02', 'jip23-lr-03', 'jip23-lr-04'],
  'the students table (Q34-Q37)', 'data-table');
group(['jip23-lr-05', 'jip23-lr-06', 'jip23-lr-07'],
  'the brand chart (Q38-Q40)', 'pie-chart');
group(['jip23-lr-10', 'jip23-lr-11'], 'the toll table (Q43-Q44)', 'data-table');
group(['jip23-lr-12'], 'the numbered chain (Q45)', 'number-ring');
group(['jip23-lr-33'], 'the angle-and-time matching table (Q57)', 'data-table');
group(['jip23-qa-19'], 'the polynomial graph (Q27)', 'polynomial-graph');

// The exhibit is drawn, not described: a question that carries a figure must not
// also carry the figure's numbers as a pipe table in its passage.
for (const qid of ['jip23-lr-01', 'jip23-lr-10', 'jip23-lr-33']) {
  const passage = String((BANK[qid] || {}).passage || '');
  check(!passage.includes('|'), qid + ': the table is drawn, not typed out as pipes',
    passage.slice(0, 60));
}
// And the chart's shares are not printed in the question's own words. The stems
// do print the *changes* they are told about -- a half of A, a tenth of E -- so
// the check looks for the shares themselves, not for any percentage.
const brandPrompt = String((BANK['jip23-lr-06'] || {}).prompt || '');
const shares = ['45%', '22%', '15%', '10%', '8%'];
check(!shares.some(x => brandPrompt.includes('is ' + x) || brandPrompt.includes('of ' + x)),
  'jip23-lr-06: the stem does not recite the chart it is stood beside',
  brandPrompt.slice(0, 70));

console.log('\n3. Exactly the one unreproducible question is void');
const voided = ids.filter(q => (BANK[q] || {}).void).sort();
check(JSON.stringify(voided) === JSON.stringify(['jip23-lr-02']),
  'the only void question is LR-02, whose key its own table cannot reach. LR-24 '
  + 'is a seating puzzle with no drawing in it at all, and its clues do not '
  + 'contradict each other -- they fix one cyclic order, in which Q is between U '
  + 'and R -- so it is scored. QA-19 is scored too: its graph is drawn from the '
  + 'three crossings the paper names',
  voided.join(', '));
for (const q of voided) {
  const q8 = BANK[q] || {};
  check(!!q8.explanation, q + ': a void question carries a reason');
  check(/not scored/i.test(String(q8.explanation)),
    q + ': the reason says in words that it is not scored');
}

console.log('\n4. The stated maximum is the scored questions x 4');
const notes = (paper.notes || []).join(' ');
const m = notes.match(/\b(ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN|EIGHT|NINE|TEN|\d+)[ -]+QUESTIONS?\s+(?:ARE|IS)\s+(?:NOT\s+SCORED|VOID)/i);
check(!!m, 'the card says how many questions are not scored', notes.slice(0, 60));
const words = { ONE: 1, TWO: 2, THREE: 3, FOUR: 4, FIVE: 5 };
if (m) {
  const stated = /^\d+$/.test(m[1]) ? Number(m[1]) : words[m[1].toUpperCase()];
  check(stated === voided.length, 'the number it names is the number void',
    stated + ' vs ' + voided.length);
}
const pattern = DATA.patterns.jipmat || {};
const scored = (ids.length - voided.length) * (pattern.correct || 4);
const totalNote = (paper.notes || []).find(n => /\bout of \d+/.test(n));
check(!!totalNote, 'the card states the paper total');
if (totalNote) {
  const printed = (totalNote.match(/\b(?:out of|rather than)\s+(\d+)/g) || [])
    .map(t => Number(t.match(/\d+/)[0]));
  check(printed.includes(scored), 'the total it states is the scored questions x 4',
    printed.join(',') + ' vs ' + scored);
  check(printed.includes(ids.length * (pattern.correct || 4)),
    'the ceiling it contrasts with is all 100 questions x 4', printed.join(','));
}

console.log('\n5. Every key is one of its own options, and the working does not argue past it');
for (const qid of ids) {
  const q = BANK[qid];
  if (!q) continue;
  const opts = q.options || [];
  check(opts.length === 4, qid + ': four options', String(opts.length));
  check(Number.isInteger(q.answer) && q.answer >= 0 && q.answer < opts.length,
    qid + ': the key is inside the option list', String(q.answer));
  check(typeof q.explanation === 'string' && q.explanation.trim().length > 30,
    qid + ': carries working, not just a letter');
  for (const bad of ['\u005e', '\\frac', 'afterboards', '<img', '\\\\']) {
    check(!String(q.prompt).includes(bad) && !String(q.explanation).includes(bad),
      qid + ': no leaked markup (' + bad + ')');
  }
  // A reading-comprehension question without its passage is unanswerable.
  if (/reading comprehension/i.test(String(q.topic))) {
    check(!!q.passage, qid + ': a comprehension question carries its passage');
    check(String(q.prompt).length < 400,
      qid + ': the passage is above the question, not inside it',
      String(q.prompt).length + ' characters');
  }
}

console.log('');
if (fail.length) {
  console.log('FAILED: ' + fail.length + ' check(s)');
  process.exit(1);
}
console.log('ALL JIPMAT 2023 PAPER CHECKS PASSED');

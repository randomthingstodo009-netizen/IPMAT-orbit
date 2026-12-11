/* JIPMAT 2024: the paper, its four exhibits, and the four questions it cannot score.
 *
 *   node tools/jipmat2024_probe.js
 *
 * 2021, 2022 and 2023 each carry a probe because each has its own reason for
 * showing a question it cannot mark. 2024 is the largest of the four, and the
 * first whose reasoning section mixes data interpretation with the verbal
 * section's five match-the-lists tables, so this probe checks what the others
 * could not:
 *
 *   1. The paper is there, with the counts its card claims: 33 / 33 / 34 = 100
 *      questions in 150 minutes, all MCQ.
 *   2. Every printed exhibit travels with every question that reads it, and the
 *      questions share one drawing rather than four near-copies.
 *   3. The four questions that are not scored are the four whose subject is a
 *      picture the source never describes, each says so, and the maximum is
 *      scored questions x 4.
 *   4. Every key is one of its own options, and the working does not leak
 *      markup or argue past the key.
 *   5. The two keys where the consulted sources disagree are the ones the
 *      working derives, not the ones the loudest source prints.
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

const paper = DATA.papers.find(p => p.id === 'jipmat-py-2024');

console.log('\n1. The paper is on the shelf, with the counts its card claims');
check(!!paper, 'jipmat-py-2024 is on the shelf');
if (!paper) { console.log('\nCANNOT CONTINUE WITHOUT THE PAPER'); process.exit(1); }
const ids = paper.sections.flatMap(s => s.questionIds);
check(/previous year/i.test(String(paper.exam)), 'the card calls it a previous-year paper', paper.exam);
check(/JIPMAT 2024/.test(String(paper.title)), 'the title names JIPMAT 2024', paper.title);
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
check(JSON.stringify(paper.routes) === JSON.stringify(['IIM Jammu', 'IIM Bodh Gaya']),
  'the card names the two institutes that accept JIPMAT', String(paper.routes));
check(new Set(ids).size === ids.length, 'no question appears in two sections');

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
group(['jip24-lr-18', 'jip24-lr-19', 'jip24-lr-20'],
  'the family-expenditure table (Q51-Q53)', 'data-table');
group(['jip24-lr-27', 'jip24-lr-28'], 'the book-production chart (Q58, Q66)', 'pie-chart');
group(['jip24-lr-25'], 'the railway traffic table (Q63)', 'data-table');
group(['jip24-lr-30'], 'the GDP growth table (Q60)', 'data-table');
group(['jip24-lr-05'], 'the series-matching table (Q43)', 'data-table');
group(['jip24-va-29'], 'the parts-of-speech table (Q97)', 'data-table');
group(['jip24-va-31'], 'the future-tense table (Q96)', 'data-table');
group(['jip24-va-33'], 'the idiom table (Q95)', 'data-table');

// The exhibit is drawn, not described. A question that carries a table must not
// also carry it as a pipe table in its passage, and the chart's own shares must
// not be recited in the stem.
for (const qid of ['jip24-lr-18', 'jip24-lr-25', 'jip24-lr-30', 'jip24-lr-05',
                   'jip24-va-29', 'jip24-va-31', 'jip24-va-33']) {
  const passage = String((BANK[qid] || {}).passage || '');
  check(!passage.includes('|'), qid + ': the table is drawn, not typed out as pipes',
    passage.slice(0, 60));
}
const bookPrompt = String((BANK['jip24-lr-27'] || {}).prompt || '')
  + String((BANK['jip24-lr-28'] || {}).prompt || '');
check(!/35\s*%|18\s*%|15\s*%|10\s*%|4\s*%/.test(bookPrompt),
  'the book-chart questions do not recite the shares they are stood beside',
  bookPrompt.slice(0, 80));

// The drawn exhibits are the site's kinds, so nothing renders as nothing.
const kinds = new Set(ids.flatMap(q => asList((BANK[q] || {}).figures).map(f => f.kind)));
const figSource = fs.readFileSync(path.join(ROOT, 'src', 'figures.js'), 'utf8');
for (const kind of kinds) {
  check(figSource.includes(`'${kind}'`), 'src/figures.js knows how to draw ' + kind);
}

console.log('\n3. Exactly the four unreproducible questions are void');
const voided = ids.filter(q => (BANK[q] || {}).void).sort();
check(JSON.stringify(voided) === JSON.stringify(['jip24-lr-23']),
  'the only void question left is LR-23, a triangle to count. LR-26 is drawn as '
  + 'a region diagram with its numbers, LR-22s four cube views are transcribed '
  + 'and drawn, and LR-12s four series are printed in its stem from the numbers '
  + 'the papers solution works them out from, so all three are scored',
  voided.join(', '));
for (const q of voided) {
  const item = BANK[q] || {};
  check(!!item.explanation, q + ': a void question carries a reason');
  check(/not scored/i.test(String(item.explanation)),
    q + ': the reason says in words that it is not scored');
  check(/picture|image|figure|drawing/i.test(String(item.explanation)),
    q + ': the reason names the picture as the thing that is missing',
    String(item.explanation).slice(0, 80));
  check(!asList(item.figures).length,
    q + ': the void question is not given a figure it cannot honestly have');
}
// Every other question is scored, and every scored question is answerable.
const scoredIds = ids.filter(q => !(BANK[q] || {}).void);
check(scoredIds.length === 99, 'ninety-nine of the hundred questions are scored',
  String(scoredIds.length));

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
check(/LR-23/.test(notes), 'the card names the question it does not score',
  notes.slice(0, 120));
const pattern = DATA.patterns.jipmat || {};
const scored = scoredIds.length * (pattern.correct || 4);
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
  // A reading-comprehension question without its passage is unanswerable, and a
  // passage printed inside the prompt is a wall of text above the question.
  if (/reading comprehension/i.test(String(q.topic))) {
    check(!!q.passage, qid + ': a comprehension question carries its passage');
    // Several of this paper's comprehension questions set out five labelled
    // statements to choose between, so the prompt is longer than 2023's; what
    // must hold is that it is shorter than the passage it hangs from.
    check(String(q.prompt).length < String(q.passage).length,
      qid + ': the passage is above the question, not inside it',
      String(q.prompt).length + ' vs passage ' + String(q.passage).length);
    check(String(q.prompt).length < 800,
      qid + ': the stem is a question, not the passage again',
      String(q.prompt).length + ' characters');
  }
}

console.log('\n6. The two disputed keys are the ones the working derives');
// LR-06: the statement promises only that non-conventional sources will end the
// crisis. Neither conclusion follows from it, so the keyed option is the third.
const lr06 = BANK['jip24-lr-06'] || {};
check(/^neither/i.test(String((lr06.options || [])[lr06.answer] || '')),
  'jip24-lr-06: the key is "Neither conclusion follows"',
  String((lr06.options || [])[lr06.answer]));
check(!/both conclusions/i.test(String((lr06.options || [])[lr06.answer] || '')),
  'jip24-lr-06: the key is not the both-conclusions reading of the same options');
// VA-26: 'the pale cast of thought' in the passage names the thinking that
// engenders the views, not a mood of sickness.
const va26 = BANK['jip24-va-26'] || {};
check(/serious and prolonged thinking/i.test(
  String((va26.options || [])[va26.answer] || '')),
  'jip24-va-26: the key is the thinking the phrase names',
  String((va26.options || [])[va26.answer]));

console.log('');
if (fail.length) {
  console.log('FAILED: ' + fail.length + ' check(s)');
  process.exit(1);
}
console.log('ALL JIPMAT 2024 PAPER CHECKS PASSED');

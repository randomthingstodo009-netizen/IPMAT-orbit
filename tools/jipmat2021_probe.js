/* JIPMAT 2021: the paper, its keys, and the two figures it prints as pictures.
 *
 *   node tools/jipmat2021_probe.js
 *
 * The 2022 probe checks one paper against the void set it declares. This one
 * checks the second JIPMAT paper on the shelf, and the things that are specific
 * to it:
 *
 *   1. It is the paper: 100 questions, 150 minutes, 33 / 33 / 34, all MCQ.
 *   2. One question is not scored, and for a reason the paper gives -- LR-07's
 *      cube cut is not described anywhere. LR-15's four options are drawings
 *      too, but they are the four ways three sets can relate, which its stem
 *      now says, so it is scored. Nothing else may be void.
 *   3. The stated maximum is the scored questions x 4.
 *   4. Two questions carry a figure, and each figure agrees with the key its
 *      question was marked from. LR-22's labour slice is *not* printed in the
 *      stem -- it is what the question asks the student to find -- so the figure
 *      must carry it and the arithmetic must still give 0.5%.
 *   5. Every key is one of the four options, and no working argues for a
 *      different option than the one keyed.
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

const paper = DATA.papers.find(p => p.id === 'jipmat-py-2021');

console.log('\n1. The paper is on the shelf, with the counts its card claims');
check(!!paper, 'jipmat-py-2021 is on the shelf');
if (!paper) { console.log('\nCANNOT CONTINUE WITHOUT THE PAPER'); process.exit(1); }
const ids = paper.sections.flatMap(s => s.questionIds);
check(/previous year/i.test(String(paper.exam)), 'the card calls it a previous-year paper', paper.exam);
check(/JIPMAT 2021/.test(String(paper.title)), 'the title names JIPMAT 2021', paper.title);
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

console.log('\n2. Exactly the one unreproducible question is void');
const voided = ids.filter(q => (BANK[q] || {}).void).sort();
check(JSON.stringify(voided) === JSON.stringify(['jip21-lr-07']),
  'the only void question is LR-07, an undescribed cut: LR-15s four options are '
  + 'the four ways three sets can stand to each other -- separate, two overlapping, '
  + 'two inside a third, all three intersecting -- which its stem now says, so it '
  + 'is scored',
  voided.join(', '));
for (const q of voided) {
  check(!!(BANK[q] || {}).explanation, q + ': a void question carries a reason');
  check(!(BANK[q] || {}).figures, q + ': a void question does not pretend to have a figure');
}

console.log('\n3. The stated maximum is the scored questions x 4');
const notes = (paper.notes || []).join(' ');
const m = notes.match(/\b(ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN|EIGHT|NINE|TEN|\d+)[ -]+QUESTIONS?\s+(?:ARE|IS)\s+(?:NOT\s+SCORED|VOID)/i);
check(!!m, 'the card says how many questions are not scored');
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
}

console.log('\n4. The two figures agree with the keys they were marked from');
const figured = ids.filter(q => (BANK[q] || {}).figures);
check(figured.join(',') === 'jip21-qa-28,jip21-lr-22,jip21-lr-27',
  'three questions carry a figure, and they are the three the paper prints',
  figured.join(', '));

const one = q => { const f = BANK[q].figures; return Array.isArray(f) ? f[0] : f; };

// LR-22: the labour slice is the answer, so the figure must carry it and the
// arithmetic must still land on the keyed 300%.
const cost = one('jip21-lr-22');
const slices = {};
cost.spec.sectors.forEach(s => { slices[s.label] = s.value; });
const pctTotal = Object.values(slices).reduce((a, b) => a + b, 0);
check(Math.abs(pctTotal - 100) < 1e-9, 'the cost chart adds up to 100%', String(pctTotal));
const labour = slices['Labour cost'];
check(Math.abs(labour - 0.5) < 1e-9, 'labour cost is the 0.5% the question finds in it',
  String(labour));
const lakh = labour * cost.spec.total / 100;
const rise = (2.4 - lakh) / lakh * 100;
check(Math.round(rise) === 300, 'a rise from the chart to 2.4 lakh is the 300% keyed',
  rise.toFixed(1));
const lr22opts = BANK['jip21-lr-22'].options;
check(String(lr22opts[BANK['jip21-lr-22'].answer]).includes('300'),
  'the keyed option for LR-22 is 300%', lr22opts[BANK['jip21-lr-22'].answer]);
// The figure must not be the only place 0.5 appears: the stem prints the other
// three shares, or the question would be unanswerable.
const stem = String(BANK['jip21-lr-22'].prompt);
for (const v of ['49', '11', '39.5']) {
  check(stem.includes(v), 'the LR-22 stem prints the ' + v + '% slice', stem.slice(0, 80));
}
check(!/labour cost \(0\.5|Labour cost.*0\.5/.test(stem),
  'the stem does not print the labour share, which is what the question asks');

// LR-27: the set totals in the figure are what the key is read from.
const venn = one('jip21-lr-27');
const totals = {};
(venn.spec.sets || []).forEach(s => { totals[s.label] = s.total; });
check(Object.keys(totals).length === 4, 'the diagram carries four sets',
  Object.keys(totals).join(', '));
const largest = Object.keys(totals).sort((a, b) => totals[b] - totals[a])[0];
const lr27 = BANK['jip21-lr-27'];
check(largest === lr27.options[lr27.answer],
  'the largest set in the diagram is the option keyed', largest + ' vs ' + lr27.options[lr27.answer]);
check(totals.History > totals.Science && totals.Science > totals.Mathematics
  && totals.Mathematics > totals.Geography,
  'the four totals are distinct, so the largest is unambiguous',
  JSON.stringify(totals));

// QA-28: the construction is drawn from the two radii, and the chord it asks for
// comes out of them.
const circ = one('jip21-qa-28');
check(circ.spec.outer === 13 && circ.spec.inner === 8,
  'the circle figure carries the two radii the stem states',
  circ.spec.outer + ' / ' + circ.spec.inner);
const cosT = circ.spec.inner / circ.spec.outer;
const ad = Math.sqrt(circ.spec.outer ** 2 + circ.spec.inner ** 2
  + 2 * circ.spec.outer * circ.spec.inner * cosT);
check(Math.round(ad) === 19, 'AD falls out of the two radii as the 19 cm keyed',
  ad.toFixed(2));
check(String(BANK['jip21-qa-28'].options[BANK['jip21-qa-28'].answer]).startsWith('19'),
  'the keyed option for QA-28 is 19 cm',
  BANK['jip21-qa-28'].options[BANK['jip21-qa-28'].answer]);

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
  for (const bad of ['\u005e', '\\frac', 'afterboards', '<img']) {
    check(!String(q.prompt).includes(bad) && !String(q.explanation).includes(bad),
      qid + ': no leaked markup (' + bad + ')');
  }
}

// One question in this paper prints the same option twice, because the paper
// does. It has to stay visible as a decision rather than look like a typo.
const dup = BANK['jip21-va-09'];
check(dup.options[2].toLowerCase() === dup.options[3].toLowerCase(),
  'VA-09 reproduces the paper, which prints VOILANCE as both options 3 and 4',
  dup.options.join(' / '));
check(/prints VOILANCE twice|same option/i.test(String(dup.explanation + (paper.notes || []).join(' '))),
  'VA-09 says in its working that the paper repeats the option');

console.log('');
if (fail.length) {
  console.log('FAILED: ' + fail.length + ' check(s)');
  process.exit(1);
}
console.log('ALL JIPMAT 2021 PAPER CHECKS PASSED');

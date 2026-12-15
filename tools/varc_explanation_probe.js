#!/usr/bin/env node
/*
 * An explanation must not contradict its own answer key.
 *
 * WHY THIS EXISTS
 * ---------------
 * Options move. When a paper's answer positions are rebalanced, the option
 * arrays are permuted and `answer` is remapped -- and any sentence in the
 * explanation that says "option 3" has to move with them. Six explanations in
 * the 2025-26 VARC sectionals were left naming the key's own number and
 * calling it wrong, which is worse than a wrong key: a candidate who chose
 * correctly reads the solution, is told they were wrong, and learns to
 * distrust a correct answer.
 *
 * Nothing in the existing gates could see it. `verify_varc_latest.py` checks
 * that a key is in range and that the explanation is long enough; it never
 * asks whether the explanation agrees with the key. This does, by extracting
 * the option numbers the explanation calls right and wrong and comparing them
 * with `answer`.
 *
 * Run: node tools/varc_explanation_probe.js
 */
'use strict';

const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = path.resolve(__dirname, '..');
const ctx = { window: { ORBIT_MOCK_DATA: {
  papers: [], topics: [], bank: {}, patterns: {}, sources: [], practice: []
} } };
vm.createContext(ctx);
for (const f of ['src/mock-data.js', 'src/varc-sectionals.js',
                 'src/varc-sectionals-latest.js', 'src/varc-sectionals-indore.js', 'src/varc-sectionals-11-12.js']) {
  vm.runInContext(fs.readFileSync(path.join(ROOT, f), 'utf8'), ctx, { filename: f });
}
const DATA = ctx.window.ORBIT_MOCK_DATA;
const BANK = DATA.bank;

const SHELF = /^sec-varc-(latest|indore)-\d+$/;
const papers = [];
(DATA.practice || []).filter((p) => p.stream === 'VARC').forEach((p) => {
  (p.groups || []).forEach((g) => (g.items || []).forEach((it) => {
    if (!Array.isArray(it.sections)) return;
    const ids = it.sections[0].questionIds || [];
    if (ids.length) papers.push({ id: it.id, ids });
  }));
});

// The phrasings that mark an option as the one the explanation is arguing FOR.
// These are deliberately narrow: a loose pattern matches ordinary prose such as
// "option 2 states that the paragraph does not discuss etymology", which names a
// distractor without endorsing it, and produces a wall of false positives.
const RIGHT = [
  /\bthat is option (\d)\b(?!'s|\u2019s)/i,
  // "which is option 4's addition" distances the author from the option -- a
  // possessive is a rejection, so it must not count as an endorsement.
  /\bwhich is (?:exactly |precisely )?option (\d)\b(?!'s|\u2019s)/i,
  /\b(?:exactly|precisely) option (\d)\b/i,
  // "Together these give option 4." -- the summary of the reasoning
  /\b(?:together|these|that)\s+gives?\s+(?:you\s+)?option (\d)/i,
  // "Option 4 is that distinction." / "Option 2 names exactly that."
  /\boption (\d) is (?:that|exactly that|precisely that)\b/i,
  /\boption (\d) (?:states?|names?|gives?|supplies?|reports?|restates?) (?:exactly |precisely )?that\b/i,
];

// The phrasings that mark an option as a rejected one.
const WRONG = [
  /\boption (\d) is (?:wrong|false|incorrect|mistaken|too strong|the opposite|the trap)/i,
  /\boption (\d) (?:overstates|understates|invents|misreads|inverts|contradicts|reverses|ignores|overshoots|confuses|denies|attributes|abandons|substitutes|reinstates|retreats|cannot be|would mean|shares the vocabulary)/i,
];

function numbersAgainst(text, patterns) {
  const found = new Set();
  for (const re of patterns) {
    const g = new RegExp(re.source, 'gi');
    let m;
    while ((m = g.exec(text)) !== null) found.add(Number(m[1]));
  }
  return found;
}

const problems = [];
const seen = new Set();
for (const p of papers) {
  if (!SHELF.test(p.id)) continue;
  for (const id of p.ids) {
    const q = BANK[id];
    if (!q || q.qtype !== 'mcq' || seen.has(id)) continue;
    seen.add(id);
    const ex = q.explanation || '';
    const key = q.answer + 1; // explanations number options from 1

    const right = numbersAgainst(ex, RIGHT);
    const wrong = numbersAgainst(ex, WRONG);

    // The explanation must not call the correct option wrong.
    if (wrong.has(key)) {
      problems.push(id + ': the key is option ' + key + ' but the explanation calls it wrong');
    }
    // And it must not present a different option as the correct one.
    for (const n of right) {
      if (n < 1 || n > 4) continue;
      if (n !== key) {
        problems.push(id + ': the key is option ' + key +
                      ' but the explanation names option ' + n + ' as the answer');
      }
    }
  }
}

console.log('VARC explanations — each one agrees with its own key');
console.log('  papers checked: ' + papers.filter((p) => SHELF.test(p.id)).length);
console.log('  explanations checked: ' + seen.size);

if (problems.length) {
  console.log('\nFAIL: ' + problems.length + ' explanation(s) disagree with the key');
  problems.slice(0, 30).forEach((p) => console.log('  - ' + p));
  process.exit(1);
}
console.log('\nEvery explanation argues for the option its key marks correct.');

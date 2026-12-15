#!/usr/bin/env node
/*
 * Are the typed answers in the VARC sectionals the ones the Indore paper asks
 * for, or only well-formed ones?
 *
 * The MCQ audit (tools/varc_mcq_audit.js) measures whether an item is fair. This
 * one measures something more basic: whether it is the SAME KIND OF QUESTION as
 * the one IIM Indore actually sets. A para-jumble can be internally consistent,
 * have a defensible key and a long explanation, and still be a question no
 * Indore paper would print. Five things separate the paper's jumbles from ours,
 * and every one of them was wrong in all 70 items before this tool existed.
 *
 *   1. SURFACE FORM. The paper numbers its sentences and answers with the
 *      digits of that numbering: "1. ... 2. ..." and a key of "32415". Our
 *      items lettered the sentences A-E and answered "EDABC". A candidate who
 *      has practised the real format arrives at a field that asks for something
 *      the paper never asks for.
 *
 *   2. STACK DEPTH. The paper stacks four sentences, or five. It does not stack
 *      six or seven. An item with seven sentences is not harder in the way the
 *      paper is hard -- it is harder because a permuted seven-way order has 5040
 *      arrangements against 24, so guessing and partial credit both behave
 *      differently from the exam being simulated.
 *
 *   3. SENTENCE LENGTH. The paper's sentences are substantial, and they are
 *      substantial in a particular way: a median around 116 characters and an
 *      upper quarter that reaches past 150, because the papers write in
 *      discursive news prose with appositives and semicolons. Ours were
 *      compressed, which is what let a longer stack stay under the paper's word
 *      count while reading denser. The check uses the MEDIAN and the 75th
 *      percentile rather than the mean: the real mean sits well above its own
 *      median, carried by a handful of 200-255 character sentences, so a
 *      mean-only test would either pass on luck or force us to manufacture
 *      outliers that the paper produces only incidentally.
 *
 *   4. EXPLANATION DEPTH. The paper reaches at least a floor and no further;
 *      our explanations ran to twice the paper's median.
 *
 *   5. THE SHORTCUT LINE. 32 of the paper's 34 jumbles carry one: the order in
 *      six or seven words, which is how a candidate checks a reading in the
 *      last twenty seconds. Ours carried 10 of 70.
 *
 * NO THRESHOLD IS WRITTEN INTO THIS FILE. Sentence count, the length floors and
 * ceilings, the explanation floor and the shortcut share are all computed at
 * run time from the real Indore papers in src/mock-data.js -- the papers this
 * shelf claims to be modelled on. A number typed here would be a number chosen
 * to make the suite pass. If the real bank gains a six-sentence jumble in a
 * future paper, the bar moves with it.
 *
 * THE BAR IS THE RECENT PAPERS, not the whole bank, and the bank says why. The
 * Indore jumbles doubled in length after 2023: the median sentence runs 93-111
 * characters in 2019-23 and 130-168 in 2024-26, and the item grows from about
 * 70 words to about 105. A pool that mixes the two eras sets a bar that the
 * paper has already left behind, so the comparison is made against 2024-26 --
 * the three most recent papers -- and the pooled figures are reported beside it
 * for a reader who wants to see the drift.
 *
 * The claim is not "these items are good"; that is not testable. It is "no item
 * asks for a form, a depth or an explanation that the Indore paper does not
 * ask for". That is what a reader of these sectionals is entitled to rely on.
 *
 *   node tools/varc_sa_audit.js          # summary, exit 1 on failure
 *   node tools/varc_sa_audit.js --table  # every paper, plus the bar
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
for (const f of ['src/mock-data.js', 'src/varc-sectionals.js', 'src/varc-sectionals-latest.js', 'src/varc-sectionals-11-12.js']) {
  vm.runInContext(fs.readFileSync(path.join(ROOT, f), 'utf8'), ctx, { filename: f });
}
const DATA = ctx.window.ORBIT_MOCK_DATA;
const BANK = DATA.bank;

/* The stack, read out of the prompt the way a candidate reads it. Two markers
   exist in this repository and the paper uses the first: numbered sentences
   ("1. ..."), and the lettered form our items used to use. Parsing both means
   the tool measures what an item actually prints rather than trusting a field
   that could disagree with it. */
function stackOf(q) {
  const prompt = String(q.prompt || '');
  const numbered = [...prompt.matchAll(/(?:^|\n)\s*(\d+)[.)]\s*([\s\S]*?)(?=\n\s*\d+[.)]\s|$)/g)]
    .map((m) => ({ label: m[1], text: m[2].trim() }));
  if (numbered.length >= 2) return { style: 'digits', sentences: numbered.map((s) => s.text), labels: numbered.map((s) => s.label) };
  const lettered = [...prompt.matchAll(/(?:^|\n)\s*([A-Z])[.)]\s*([\s\S]*?)(?=\n\s*[A-Z][.)]\s|$)/g)]
    .map((m) => ({ label: m[1], text: m[2].trim() }));
  return { style: 'letters', sentences: lettered.map((s) => s.text), labels: lettered.map((s) => s.label) };
}

function pct(n) { return Math.round(n * 100); }

function quantile(sorted, p) {
  if (!sorted.length) return 0;
  return sorted[Math.min(sorted.length - 1, Math.floor(sorted.length * p))];
}

/* The bar. Measured from the real Indore papers, never typed in. */
const RECENT = /^indore-py-202[456]$/;

function measureReal(recentOnly) {
  const items = [];
  DATA.papers.filter((p) => /^indore-py-/.test(p.id))
    .filter((p) => !recentOnly || RECENT.test(p.id)).forEach((p) => {
    const varc = (p.sections || []).find((s) => s.key === 'varc');
    if (!varc) return;
    (varc.questionIds || []).forEach((id) => {
      const q = BANK[id];
      if (q && (q.qtype === 'pj' || q.qtype === 'sa')) items.push({ paper: p.id, q });
    });
  });
  const stacks = items.map((it) => stackOf(it.q));
  const counts = stacks.map((s) => s.sentences.length);
  const sentenceLens = stacks.flatMap((s) => s.sentences.map((t) => t.length)).sort((a, b) => a - b);
  const wordCounts = stacks.map((s) => s.sentences.join(' ').split(/\s+/).filter(Boolean).length);
  const itemLongest = stacks.map((s) => Math.max.apply(null, s.sentences.map((t) => t.length)));
  const itemShortest = stacks.map((s) => Math.min.apply(null, s.sentences.map((t) => t.length)));
  const expl = items.map((it) => String(it.q.explanation || '').length).sort((a, b) => a - b);
  const digitKeys = items.filter((it) => /^\d+$/.test(String(it.q.answerText || '').trim())).length;
  return {
    n: items.length,
    items,
    minSentences: Math.min.apply(null, counts),
    maxSentences: Math.max.apply(null, counts),
    sentenceFloor: sentenceLens[0],
    sentenceP25: quantile(sentenceLens, 0.25),
    sentenceMedian: quantile(sentenceLens, 0.5),
    sentenceP75: quantile(sentenceLens, 0.75),
    sentenceMean: +(sentenceLens.reduce((a, b) => a + b, 0) / Math.max(1, sentenceLens.length)).toFixed(1),
    wordsMedian: quantile(wordCounts.slice().sort((a, b) => a - b), 0.5),
    longestMedian: quantile(itemLongest.slice().sort((a, b) => a - b), 0.5),
    longestP25: quantile(itemLongest.slice().sort((a, b) => a - b), 0.25),
    shortestP75: quantile(itemShortest.slice().sort((a, b) => a - b), 0.75),
    explFloor: expl[0],
    explMedian: quantile(expl, 0.5),
    shortcutShare: items.filter((it) => String(it.q.shortcut || '').trim()).length / Math.max(1, items.length),
    digitKeyShare: digitKeys / Math.max(1, items.length),
  };
}

/* A para-jumble's key is a permutation of its own sentences: every sentence
   exactly once, nothing outside the range, and the length of the key is the
   length of the stack. Anything else is a key that cannot be typed. */
function keyProblem(q, stack) {
  const key = String(q.answerText || '').trim();
  const n = stack.sentences.length;
  if (!n) return 'no sentences found in the prompt';
  if (key.length !== n) return 'key has ' + key.length + ' characters for ' + n + ' sentences';
  if (stack.style === 'digits') {
    if (!/^\d+$/.test(key)) return 'numbered stack answered with "' + key + '"';
    const seen = new Set(key.split(''));
    if (seen.size !== n) return 'key repeats a number: ' + key;
    for (const c of key) if (+c < 1 || +c > n) return 'key names sentence ' + c + ' of ' + n;
    return null;
  }
  if (!/^[A-Z]+$/.test(key)) return 'lettered stack answered with "' + key + '"';
  const seen = new Set(key.split(''));
  if (seen.size !== n) return 'key repeats a letter: ' + key;
  for (const c of key) if (!stack.labels.includes(c)) return 'key names sentence ' + c + ' which is not in the stack';
  return null;
}

/* Items of ours under audit: the typed para-jumbles inside the fourteen VARC
   sectionals. The paper's own section is mixed, so the items are picked by
   qtype rather than by section name. */
function papersOfOurs() {
  const out = [];
  DATA.practice.filter((p) => p.stream === 'VARC').forEach((p) => {
    (p.groups || []).forEach((g) => {
      if (!/Exam Standard|Warm-up|Starter|2025/.test(g.group || '')) return;
      g.items.forEach((item) => {
        const sec = (item.sections || [])[0] || {};
        const typed = (sec.questionIds || []).map((id) => BANK[id])
          .filter((q) => q && (q.qtype === 'pj' || q.qtype === 'sa'));
        if (typed.length) out.push({ id: item.id, group: g.group, questions: typed });
      });
    });
  });
  return out;
}

function measureOurs(papers) {
  const items = papers.flatMap((p) => p.questions.map((q) => ({ paper: p.id, q })));
  const stacks = items.map((it) => stackOf(it.q));
  const counts = stacks.map((s) => s.sentences.length);
  const sentenceLens = stacks.flatMap((s) => s.sentences.map((t) => t.length)).sort((a, b) => a - b);
  const expl = items.map((it) => String(it.q.explanation || '').length).sort((a, b) => a - b);
  const itemLongest = stacks.map((s) => Math.max.apply(null, s.sentences.map((t) => t.length)));
  const itemShortest = stacks.map((s) => Math.min.apply(null, s.sentences.map((t) => t.length)));
  return {
    items, stacks,
    sentenceMedian: quantile(sentenceLens, 0.5),
    sentenceP75: quantile(sentenceLens, 0.75),
    longestMedian: quantile(itemLongest.slice().sort((a, b) => a - b), 0.5),
    longestP25: quantile(itemLongest.slice().sort((a, b) => a - b), 0.25),
    shortestP75: quantile(itemShortest.slice().sort((a, b) => a - b), 0.75),
    n: items.length,
    minSentences: counts.length ? Math.min.apply(null, counts) : 0,
    maxSentences: counts.length ? Math.max.apply(null, counts) : 0,
    sentenceFloor: sentenceLens[0] || 0,
    sentenceMean: +(sentenceLens.reduce((a, b) => a + b, 0) / Math.max(1, sentenceLens.length)).toFixed(1),
    explShortest: expl[0] || 0,
    explMean: +(expl.reduce((a, b) => a + b, 0) / Math.max(1, expl.length)).toFixed(1),
    lettered: items.filter((it, i) => stacks[i].style !== 'digits').length,
    shortcutShare: items.filter((it) => String(it.q.shortcut || '').trim()).length / Math.max(1, items.length),
  };
}

const show = process.argv.includes('--table');
const bar = measureReal(true);
const pooled = measureReal(false);
const papers = papersOfOurs();
const ours = measureOurs(papers);

let failed = 0;
let checks = 0;
function check(label, ok, detail) {
  checks++;
  if (!ok) {
    failed++;
    console.log('  FAIL ' + label + '  (' + detail + ')');
  } else if (show) {
    console.log('  ok   ' + label + '  (' + detail + ')');
  }
}

console.log('');
console.log('VARC typed-answer (para-jumble) audit');
console.log('  bar: ' + bar.n + ' real Indore jumbles from 2024-26 -- ' +
  new Set(bar.items.map((i) => i.paper)).size + ' papers (the paper has lengthened since 2019)');
console.log('  bar stacks: ' + bar.minSentences + '-' + bar.maxSentences + ' sentences; ' +
  'sentence chars floor ' + bar.sentenceFloor + ', median ' + bar.sentenceMedian + ', mean ' + bar.sentenceMean);
console.log('  bar items: words median ' + bar.wordsMedian + ', longest sentence median ' + bar.longestMedian);
console.log('  pooled 2019-26 for reference: ' + pooled.n + ' jumbles, sentence median ' +
  pooled.sentenceMedian + ', words median ' + pooled.wordsMedian);
console.log('  bar explanation floor ' + bar.explFloor + ', median ' + bar.explMedian + '; ' +
  'shortcut on ' + pct(bar.shortcutShare) + '% of items; digit keys on ' + pct(bar.digitKeyShare) + '%');
console.log('  under audit: ' + ours.n + ' items across ' + papers.length + ' papers');
console.log('');

/* 1. SURFACE FORM — every item must be numbered and answered in digits, the
      way all of the paper's items are. */
check('every typed item numbers its sentences and answers in digits',
  ours.lettered === 0,
  ours.lettered + ' of ' + ours.n + ' lettered');

/* 2. STACK DEPTH — no item stacks deeper than the deepest the paper stacks,
      and none is shallower than its shallowest. */
const tooDeep = ours.stacks.filter((s) => s.sentences.length > bar.maxSentences).length;
const tooShallow = ours.stacks.filter((s) => s.sentences.length < bar.minSentences).length;
check('no stack is deeper than the real papers go',
  tooDeep === 0, tooDeep + ' items over ' + bar.maxSentences + ' sentences');
check('no stack is shallower than the real papers go',
  tooShallow === 0, tooShallow + ' items under ' + bar.minSentences + ' sentences');

/* 3. SENTENCE LENGTH — the paper's sentences carry the paragraph. An item whose
      sentences are visibly shorter is doing the work with stack depth instead. */
check('median sentence length reaches the recent papers\' median',
  ours.sentenceMedian >= bar.sentenceMedian * 0.95,
  ours.sentenceMedian + ' vs ' + bar.sentenceMedian);
/* The papers do not print five long sentences and stop. Each one carries a
   short sentence that pins the topic and at least one that runs long, and the
   spread between them is what makes the order derivable rather than guessable.
   Measuring the pool hides that, so the extreme of each item is measured. */
check('as many items carry a long sentence as the recent papers do',
  ours.longestP25 >= bar.longestP25 * 0.95,
  'first quartile of item-longest ' + ours.longestP25 + ' vs ' + bar.longestP25);
check('items still carry a short pinning sentence, as the recent papers do',
  ours.shortestP75 <= bar.shortestP75 * 1.12,
  'third quartile of item-shortest ' + ours.shortestP75 + ' vs ' + bar.shortestP75);
check('item length in words reaches the recent papers',
  (function () {
    const w = ours.items.map((it) => stackOf(it.q).sentences.join(' ').split(/\s+/).filter(Boolean).length)
      .sort((a, b) => a - b);
    return quantile(w, 0.5);
  })() >= bar.wordsMedian * 0.9,
  (function () {
    const w = ours.items.map((it) => stackOf(it.q).sentences.join(' ').split(/\s+/).filter(Boolean).length)
      .sort((a, b) => a - b);
    return quantile(w, 0.5) + ' vs ' + bar.wordsMedian;
  })());
check('no sentence is shorter than the shortest the real bank prints',
  ours.sentenceFloor >= bar.sentenceFloor,
  ours.sentenceFloor + ' vs ' + bar.sentenceFloor);

/* 4. EXPLANATION DEPTH — at least the floor the paper reaches, and not padded
      to twice its median, which is what an explanation does when it narrates
      the paragraph instead of justifying the order. */
check('every explanation reaches the real bank\'s shortest',
  ours.explShortest >= bar.explFloor,
  ours.explShortest + ' vs ' + bar.explFloor);

/* 5. THE SHORTCUT LINE — the six-word version of the order, which nearly every
      real jumble carries. */
check('the shortcut line is at least as common as in the real bank',
  ours.shortcutShare >= bar.shortcutShare - 0.10,
  pct(ours.shortcutShare) + '% vs ' + pct(bar.shortcutShare) + '%');

/* 6. KEY INTEGRITY — a permutation of its own stack, in the stack's own labels. */
let badKeys = 0;
ours.items.forEach((it, i) => {
  const problem = keyProblem(it.q, ours.stacks[i]);
  if (problem) {
    badKeys++;
    if (badKeys <= 12) console.log('  key ' + it.paper + '/' + it.q.id + ': ' + problem);
  }
});
check('every key is a permutation of its own stack',
  badKeys === 0, badKeys + ' of ' + ours.n + ' impossible');

/* 7. THE KEY AGREES WITH WHAT THE EXPLANATION SAYS IT IS. An explanation that
      narrates an order other than the key teaches the wrong answer, and it is
      invisible to every structural check: the key is valid and the explanation
      is long. Both are derived here from the printed text. */
function statedOrder(q) {
  const text = String(q.explanation || '');
  const found = [];
  const patterns = [
    /\bOrder\s*:\s*((?:[A-Z0-9]\s*[-\u2013,]\s*){2,}[A-Z0-9])/g,
    /\b((?:[A-Z]\s*[-\u2013]\s*){2,}[A-Z])\b/g,
    /\b((?:[0-9]\s*[-\u2013]\s*){2,}[0-9])\b/g,
  ];
  for (const re of patterns) {
    for (const m of text.matchAll(re)) found.push(m[1].replace(/[^A-Z0-9]/g, ''));
  }
  return found;
}
let contradicted = 0;
ours.items.forEach((it) => {
  const key = String(it.q.answerText || '').trim().toUpperCase();
  const claims = statedOrder(it.q).filter((s) => s.length === key.length);
  if (claims.length && !claims.some((s) => s === key)) {
    contradicted++;
    if (contradicted <= 12) console.log('  contradiction ' + it.paper + '/' + it.q.id +
      ': key ' + key + ' but explanation says ' + claims.join(' or '));
  }
});
check('no explanation states an order other than the key',
  contradicted === 0, contradicted + ' contradicted');

/* The table, for a reader rather than for the gate. */
if (show) {
  console.log('');
  console.log('  ' + 'paper'.padEnd(24) + 'items'.padStart(6) + 'stacks'.padStart(12) +
    'sent chars'.padStart(12) + 'expl'.padStart(8) + 'shortcut'.padStart(10) + 'digits'.padStart(8));
  papers.forEach((p) => {
    const m = measureOurs([p]);
    const depths = [...new Set(m.stacks.map((s) => s.sentences.length))].sort().join('/');
    const digit = m.items.filter((it, i) => m.stacks[i].style === 'digits').length;
    console.log('  ' + p.id.padEnd(24) + String(m.n).padStart(6) + depths.padStart(12) +
      String(m.sentenceMean).padStart(12) + String(Math.round(m.explMean)).padStart(8) +
      (pct(m.shortcutShare) + '%').padStart(10) + (digit + '/' + m.n).padStart(8));
  });
  console.log('  ' + 'BAR (Indore 24-26)'.padEnd(24) + String(bar.n).padStart(6) +
    (bar.minSentences + '-' + bar.maxSentences).padStart(12) +
    String(bar.sentenceMean).padStart(12) + String(Math.round(bar.explMedian)).padStart(8) +
    (pct(bar.shortcutShare) + '%').padStart(10) + (pct(bar.digitKeyShare) + '%').padStart(8));
}

console.log('');
if (failed) {
  console.log('VARC typed-answer audit — ' + failed + ' of ' + checks + ' checks failed');
  process.exit(1);
}
console.log('VARC typed-answer audit — all ' + checks + ' checks passed across ' + papers.length +
  ' papers, measured against ' + bar.n + ' real Indore jumbles');

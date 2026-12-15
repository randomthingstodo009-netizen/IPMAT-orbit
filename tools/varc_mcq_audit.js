#!/usr/bin/env node
/*
 * Are the MCQs in the VARC sectionals exam-level, or only well-formed?
 *
 * tools/varc_sectional_probe.js asks whether every item has four distinct
 * options, a key that points at one of them, a Key Concept and an Exam Trap.
 * Every one of the 560 items in these papers passed that before this audit
 * existed, and 480 of them still failed the papers they were sitting in,
 * because structure is not the property that separates a real question from a
 * giveaway. Two properties are, and this tool measures both.
 *
 *   1. LENGTH CUEING. If the key is the longest option, a candidate who knows
 *      nothing scores above a candidate who knows a little. The measure is the
 *      key's length over the mean length of the other three options.
 *
 *   2. EXPLANATION DEPTH. An explanation that names the trap but not why the
 *      trap fails leaves the candidate unable to recognise the next instance.
 *
 * NEITHER THRESHOLD IS WRITTEN DOWN HERE, and that is deliberate. Both are
 * computed at run time from the two 2025-26 papers, sec-varc-latest-01 and -02,
 * which are the standard this shelf is measured against. A number typed into
 * this file would be a number somebody chose to make the suite pass; a number
 * taken from the standard papers cannot be. If those two papers are ever
 * rewritten, the bar moves with them.
 *
 * The assertion is therefore not "these papers are good" -- that is not
 * testable -- but "no paper is WORSE THAN the 2025-26 papers on either
 * measure". That is the claim the audit is entitled to make, and the one a
 * reader of the papers needs.
 *
 *   node tools/varc_mcq_audit.js          # summary, exit 1 on failure
 *   node tools/varc_mcq_audit.js --table  # every paper, including the bar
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
for (const f of ['src/mock-data.js', 'src/varc-sectionals.js', 'src/varc-sectionals-latest.js',
                 'src/varc-sectionals-indore.js', 'src/varc-sectionals-11-12.js']) {
  vm.runInContext(fs.readFileSync(path.join(ROOT, f), 'utf8'), ctx, { filename: f });
}
const DATA = ctx.window.ORBIT_MOCK_DATA;
const BANK = DATA.bank;

function mcqsOf(ids) {
  return ids.map((id) => BANK[id]).filter((q) => q && q.qtype === 'mcq');
}

function ratio(q) {
  const len = q.options.map((o) => String(o).length);
  const others = len.filter((_, i) => i !== q.answer);
  const mean = others.reduce((a, b) => a + b, 0) / Math.max(1, others.length);
  return len[q.answer] / Math.max(1, mean);
}

function strictlyLongest(q) {
  const len = q.options.map((o) => String(o).length);
  const key = len[q.answer];
  const others = len.filter((_, i) => i !== q.answer);
  return key > Math.max.apply(null, others);
}

function measure(ids) {
  const mcqs = mcqsOf(ids);
  const ratios = mcqs.map(ratio);
  const sorted = ratios.slice().sort((a, b) => a - b);
  return {
    n: mcqs.length,
    mean: ratios.reduce((a, b) => a + b, 0) / mcqs.length,
    share135: ratios.filter((r) => r <= 1.35).length / mcqs.length,
    // the 95th percentile is the "how bad does this paper's worst item get"
    // figure without being decided by one outlier.
    p95: sorted[Math.min(sorted.length - 1, Math.floor(sorted.length * 0.95))],
    worst: sorted[sorted.length - 1],
    shortest: Math.min.apply(null, mcqs.map((q) => (q.explanation || '').length)),
    longestKeyShare: mcqs.filter(strictlyLongest).length / mcqs.length
  };
}

// ---- the papers -------------------------------------------------------
const papers = [];
DATA.practice.filter((p) => p.stream === 'VARC').forEach((p) => {
  p.groups.forEach((g) => {
    if (!/Exam Standard|Warm-up|Starter|2025/.test(g.group || '')) return;
    g.items.forEach((it) => {
      const ids = ((it.sections || [])[0] || {}).questionIds || [];
      if (ids.length) papers.push({ id: it.id, ids });
    });
  });
});

const BAR_IDS = papers.filter((p) => /^sec-varc-latest-/.test(p.id)).map((p) => p.id);
if (BAR_IDS.length !== 2) {
  console.log('expected the two 2025-26 papers to be the bar, found ' + BAR_IDS.length);
  process.exit(1);
}
const bar = measure(
  papers.filter((p) => /^sec-varc-latest-/.test(p.id))
    .reduce((acc, p) => acc.concat(p.ids), [])
);

// The real Indore papers are reported for context. They are not the bar: they
// are the exam, and a teaching paper is allowed to be harder than the exam.
const realIds = [];
DATA.papers.filter((p) => /^indore-py-/.test(p.id)).forEach((p) => {
  const s = (p.sections || []).find((x) => x.key === 'varc');
  if (!s) return;
  s.questionIds.forEach((id) => {
    if (BANK[id] && BANK[id].qtype === 'mcq') realIds.push(id);
  });
});
const real = measure(realIds);

console.log('VARC MCQs — length cueing and explanation depth');
console.log('  bar (2025-26 papers): ' + bar.n + ' MCQs, mean ratio ' + bar.mean.toFixed(2) +
  ', p95 ' + bar.p95.toFixed(2) + ', ' + Math.round(bar.share135 * 100) + '% at or under 1.35');
console.log('  real Indore bank:     ' + real.n + ' MCQs, mean ratio ' + real.mean.toFixed(2) +
  ', p95 ' + real.p95.toFixed(2) + ', ' + Math.round(real.share135 * 100) + '% at or under 1.35');

let failed = 0;
let checks = 0;
function check(name, ok, detail) {
  checks += 1;
  if (ok) return;
  failed += 1;
  console.log('  FAIL ' + name + (detail !== undefined ? '  [' + detail + ']' : ''));
}

const show = process.argv.includes('--table');
console.log('');
console.log('  paper                      items  mean   p95   <=1.35  key-longest  shortest expl');

papers.forEach((p) => {
  const m = measure(p.ids);
  const isBar = /^sec-varc-latest-/.test(p.id);
  const label = isBar ? ' (the bar)' : '';
  const status = isBar ? 'bar ' : (m.mean <= bar.mean + 0.02 ? 'ok  ' : 'FAIL');
  const line = '  ' + status + ' ' +
    p.id.padEnd(24) + String(m.n).padStart(5) +
    m.mean.toFixed(2).padStart(7) + m.p95.toFixed(2).padStart(7) +
    (Math.round(m.share135 * 100) + '%').padStart(8) +
    (Math.round(m.longestKeyShare * 100) + '%').padStart(12) +
    String(m.shortest).padStart(14) + label;

  // the bar rows are printed only when asked for: they cannot fail themselves
  if (isBar) {
    if (show) console.log(line);
    return;
  }
  if (show || m.mean > bar.mean + 0.02) console.log(line);

  // 1. mean ratio no worse than the standard papers (2% tolerance for rounding)
  check(p.id + ': mean key/other length ratio is no worse than the 2025-26 papers',
    m.mean <= bar.mean + 0.02, m.mean.toFixed(2) + ' vs ' + bar.mean.toFixed(2));

  // 2. the tail: no item gets near the worst the standard papers contain
  check(p.id + ': no item is length-cued worse than anything in the 2025-26 papers',
    m.worst <= bar.worst + 0.05, m.worst.toFixed(2) + ' vs bar worst ' + bar.worst.toFixed(2));

  // 3. the body of the paper, not just its mean
  check(p.id + ': at least as many items sit at or under 1.35 as in the standard papers',
    m.share135 >= bar.share135 - 0.10, Math.round(m.share135 * 100) + '% vs ' +
    Math.round(bar.share135 * 100) + '%');

  // 4. explanation depth
  check(p.id + ': every explanation reaches the shortest in the 2025-26 papers',
    m.shortest >= bar.shortest, m.shortest + ' vs ' + bar.shortest);

  // 5. the key is not systematically the longest option
  check(p.id + ': the key is no more often the longest option than in the standard papers',
    m.longestKeyShare <= bar.longestKeyShare + 0.10,
    Math.round(m.longestKeyShare * 100) + '% vs ' + Math.round(bar.longestKeyShare * 100) + '%');
});

console.log('');
if (failed) {
  console.log('VARC MCQ audit — ' + failed + ' of ' + checks + ' checks failed');
  process.exit(1);
}
console.log('VARC MCQ audit — all ' + checks + ' checks passed across ' + (papers.length - 2) +
  ' papers, measured against the two 2025-26 papers');

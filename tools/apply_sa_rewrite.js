#!/usr/bin/env node
/*
 * Rewrites typed para-jumble blocks in src/varc-sectionals.js from a JSON spec.
 *
 * The spec is written the way the item READS, which is the only order an author
 * can reason about:
 *
 *   { "s": [sentences in READING order], "print": [reading indices as printed],
 *     "traps": [...], "explanation": "...", "shortcut": "..." }
 *
 * The tool derives the printed prompt and the digit key from those two lists, so
 * the key can never disagree with the paragraph it describes. It then refuses to
 * write anything unless the result loads, carries the intended values, and the
 * key is a genuine permutation rather than the identity -- a jumble whose answer
 * is 12345 teaches nothing, whatever its explanation says.
 */
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = path.resolve(__dirname, '..');
const FILES = [path.join(ROOT, 'src/varc-sectionals.js'),
               path.join(ROOT, 'src/varc-sectionals-latest.js')];
const specDir = process.argv[2] || '/tmp/new';
const spec = {};
for (const f of fs.readdirSync(specDir).filter((f) => f.endsWith('.json')).sort()) {
  Object.assign(spec, JSON.parse(fs.readFileSync(path.join(specDir, f), 'utf8')));
}

/* print = [reading indices in printed order] -> prompt sentences + digit key */
function derive(it) {
  const reading = it.s;
  const n = reading.length;
  const print = it.print;
  const printed = print.map((r) => reading[r - 1]);
  const order = print.map((r, i) => ({ r, printed: i + 1 })).sort((a, b) => a.r - b.r);
  const key = order.map((o) => o.printed).join('');
  // A sentence's printed number, by its reading position. Prose can then be
  // written against the paragraph an author actually composed, and the tool
  // renumbers it for the reader, so a reference can never point at the wrong
  // sentence once the scramble is chosen.
  const printedNo = {};
  print.forEach((r, i) => { printedNo[r] = i + 1; });
  return { printed, key, n, printedNo };
}

/* The explanation is authored against the paragraph as it READS, which is the
   only order an author can reason about. The reader, however, sees the sentences
   in the scrambled order, so every sentence reference has to be renumbered or
   the solution describes a sentence that is not where it says it is -- which is
   the defect this whole rewrite existed to remove.
   Both '@3' and a bare '3' mean "third in reading order". A bare digit is only
   rewritten when it stands alone (never inside 2017 or 0.5) and is within the
   stack, so no numeric fact in a sentence can be damaged. */
function renumber(text, d) {
  return String(text).replace(/@([1-9])|(?<![\w.])([1-9])(?![\w.])/g, (m, at, bare) => {
    const k = +(at || bare);
    const no = d.printedNo[k];
    return no === undefined ? m : String(no);
  });
}

const srcs = FILES.map((f) => fs.readFileSync(f, 'utf8'));
const problems = [];
const done = [];

for (const [id, it] of Object.entries(spec)) {
  const n = it.s.length;
  if (n < 4 || n > 5) problems.push(id + ': ' + n + ' sentences');
  if (!Array.isArray(it.print) || it.print.length !== n) problems.push(id + ': print list');
  else {
    const sorted = it.print.slice().sort((a, b) => a - b).join('');
    const want = [...Array(n)].map((_, i) => i + 1).join('');
    if (sorted !== want) problems.push(id + ': print is not a permutation');
  }
  const d = derive(it);
  if (d.key === [...Array(n)].map((_, i) => i + 1).join('')) problems.push(id + ': key is the reading order itself');
  if (d.key.split('').slice().sort().join('') !== d.key && false) problems.push(id + ': unreachable');
  if (!Array.isArray(it.traps) || it.traps.length !== 3) problems.push(id + ': traps');
  else it.traps.forEach((t) => {
    if (t.length !== n || new Set(t).size !== n || t === d.key) problems.push(id + ': bad trap ' + t);
    if (![...t].every((c) => +c >= 1 && +c <= n)) problems.push(id + ': trap out of range ' + t);
  });
  if (!it.explanation || it.explanation.length < 200) problems.push(id + ': explanation short');
  if (!it.shortcut || it.shortcut.length < 40) problems.push(id + ': shortcut short');
  if (it.s.some((s) => s.length < 34)) problems.push(id + ': a sentence is shorter than the real bank prints');
  if (it.explanation && renumber(it.explanation, d).length > 520) problems.push(id + ': explanation ' + renumber(it.explanation, d).length + ' chars, the real median is 293');

  const prompt = d.printed.map((t, i) => (i + 1) + '. ' + t).join('\n');
  // Two declaration styles exist in this repository: a bank assignment in
  // varc-sectionals.js and an add({...}) call in varc-sectionals-latest.js. The
  // item content is identical; only the wrapper differs, so both are written
  // from the same spec.
  const styles = [
    { open: '  BANK["' + id + '"] = {', close: '\n  };\n',
      body: [
        '  BANK["' + id + '"] = {',
        '    id: ' + JSON.stringify(id) + ', topic: "Para-jumbles", qtype: "pj",',
        '    difficulty: "IPMAT Indore \\u00b7 exam standard \\u00b7 typed answer",',
        '    prompt: ' + JSON.stringify(prompt) + ',',
        '    answerText: ' + JSON.stringify(d.key) + ',',
        '    traps: ' + JSON.stringify(it.traps) + ',',
        '    explanation: ' + JSON.stringify(renumber(it.explanation, d)) + ',',
        '    shortcut: ' + JSON.stringify(renumber(it.shortcut, d)) + ',',
        '  };',
      ].join('\n') },
    { open: '  add({\n    id: "' + id + '"', close: '\n  });\n',
      body: [
        '  add({',
        '    id: ' + JSON.stringify(id) + ', topic: "Para-jumbles", qtype: "pj",',
        '    difficulty: "IPMAT Indore \\u00b7 2025\\u201326 pattern \\u00b7 typed answer",',
        '    prompt: ' + JSON.stringify(prompt) + ',',
        '    answerText: ' + JSON.stringify(d.key) + ',',
        '    traps: ' + JSON.stringify(it.traps) + ',',
        '    explanation: ' + JSON.stringify(renumber(it.explanation, d)) + ',',
        '    shortcut: ' + JSON.stringify(renumber(it.shortcut, d)) + ',',
        '  });',
      ].join('\n') },
  ];
  const found = [];
  styles.forEach((st) => srcs.forEach((src, fi) => {
    const at = src.indexOf(st.open);
    if (at >= 0) found.push({ st, fi, at });
  }));
  if (found.length === 0) { problems.push(id + ': block not found'); continue; }
  if (found.length > 1) { problems.push(id + ': block found twice'); continue; }
  const { st, fi, at } = found[0];
  const close = srcs[fi].indexOf(st.close, at);
  if (close < 0) { problems.push(id + ': terminator not found'); continue; }
  srcs[fi] = srcs[fi].slice(0, at) + st.body + srcs[fi].slice(close + st.close.length - 1);
  done.push(id);
}

if (problems.length) {
  console.error('spec rejected, file untouched:');
  [...new Set(problems)].forEach((p) => console.error('  ' + p));
  process.exit(1);
}

const ctx = { window: { ORBIT_MOCK_DATA: { papers: [], topics: [], bank: {}, patterns: {}, sources: [], practice: [] } } };
vm.createContext(ctx);
try {
  for (const f of FILES) {
    vm.runInContext(fs.readFileSync(f, 'utf8'), ctx, { filename: path.basename(f) });
  }
  for (let i = 0; i < FILES.length; i++) {
    vm.runInContext(srcs[i], ctx, { filename: 'candidate:' + path.basename(FILES[i]) });
  }
} catch (e) {
  console.error('rewritten file does not parse: ' + e.message);
  process.exit(1);
}
const BANK = ctx.window.ORBIT_MOCK_DATA.bank;
const wrong = [];
for (const [id, it] of Object.entries(spec)) {
  const q = BANK[id];
  const d = derive(it);
  if (!q) { wrong.push(id + ' missing after rewrite'); continue; }
  if (String(q.answerText) !== d.key) wrong.push(id + ' key mismatch');
  if ((q.prompt.match(/^\d+\.\s/gm) || []).length !== d.n) wrong.push(id + ' prompt labels');
  if (q.qtype !== 'pj') wrong.push(id + ' qtype');
  if (q.options || q.answer !== undefined) wrong.push(id + ' carries options');
}
if (wrong.length) {
  console.error('value check failed, file untouched:');
  wrong.forEach((w) => console.error('  ' + w));
  process.exit(1);
}

FILES.forEach((f, i) => fs.writeFileSync(f, srcs[i]));
console.log('rewrote ' + done.length + ' items: ' + done.join(' '));

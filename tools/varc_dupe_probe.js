#!/usr/bin/env node
/*
 * No VARC question in the 2025-26 pattern shelf may repeat one already on the
 * shelf, in either direction.
 *
 * WHY THIS EXISTS
 * ---------------
 * `tools/duplicate_gate.py` compares the papers in src/varc-sectionals.js by
 * splitting that file on `BANK["`. The 2025-26 pattern papers are written in a
 * different shape (an `add({...})` helper), so that gate cannot see them at
 * all -- which means four published papers, 180 questions, sit outside the one
 * check whose job is to catch a repeated question.
 *
 * The test is the repo's own: the question form with its numbers masked, plus
 * its option set. Two items are the same question when the masked stem matches
 * and the options match. Numbers are masked because "what is the remainder when
 * 47 is divided by 5" and "when 91 is divided by 4" is one question printed
 * twice, and the exact-match gates cannot see it.
 *
 * Run: node tools/varc_dupe_probe.js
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

const NEW_SHELF = /^sec-varc-(latest|indore)-\d+$/;
const papers = [];
(DATA.practice || []).filter((p) => p.stream === 'VARC').forEach((p) => {
  (p.groups || []).forEach((g) => (g.items || []).forEach((it) => {
    if (!Array.isArray(it.sections)) return;
    const ids = it.sections[0].questionIds || [];
    if (ids.length) papers.push({ id: it.id, group: g.group, ids });
  }));
});

const isNew = (pid) => NEW_SHELF.test(pid);
const newPapers = papers.filter((p) => isNew(p.id));

function norm(text) {
  return String(text || '')
    .toLowerCase()
    .replace(/[0-9]+/g, '#')
    .replace(/[^a-z# ]/g, ' ')
    .split(/\s+/)
    .filter(Boolean)
    .join(' ');
}

function signature(q) {
  // The task, the masked stem and the choices. A jumble's "options" are its
  // sentences, so its prompt carries the whole question.
  const opts = Array.isArray(q.options) ? q.options.map(norm).sort().join('|') : '';
  return norm(q.prompt) + ' ## ' + opts;
}

// Every MCQ and typed item on every shelf, keyed by signature.
const bySig = new Map();
for (const p of papers) {
  for (const id of p.ids) {
    const q = BANK[id];
    if (!q) continue;
    const sig = signature(q);
    if (!bySig.has(sig)) bySig.set(sig, []);
    bySig.get(sig).push({ paper: p.id, id });
  }
}

const problems = [];
for (const [sig, hits] of bySig) {
  if (hits.length < 2) continue;
  const papersHit = new Set(hits.map((h) => h.paper));
  // A pair from the new shelf colliding with anything, or two new papers
  // colliding with each other, is a defect. Identical sentence-lists across
  // old papers are the pre-existing condition this probe does not relitigate.
  const touchesNew = hits.some((h) => isNew(h.paper));
  if (!touchesNew) continue;
  if (papersHit.size > 1) {
    problems.push('same question in two papers: ' + hits.map((h) => h.id + ' (' + h.paper + ')').join(', '));
  } else {
    problems.push('same question twice in one paper: ' + hits.map((h) => h.id).join(', '));
  }
}

// The two new pairs must also not repeat each other's passages: two papers
// built on the same prose are one paper with two answer keys.
const passageByText = new Map();
for (const p of newPapers) {
  for (const id of p.ids) {
    const q = BANK[id];
    if (!q || !q.passage) continue;
    const key = norm(q.passage).slice(0, 400);
    if (!passageByText.has(key)) passageByText.set(key, []);
    passageByText.get(key).push(p.id);
  }
}
for (const [key, ids] of passageByText) {
  const uniq = new Set(ids);
  if (uniq.size > 1) problems.push('one passage is printed by two new papers: ' + [...uniq].join(', '));
}

console.log('VARC 2025-26 shelf — no repeated question');
console.log('  papers walked: ' + papers.length + ' (' + newPapers.length + ' on the new shelf)');
console.log('  signatures: ' + bySig.size);

if (problems.length) {
  console.log('\nFAIL: ' + problems.length + ' problem(s)');
  problems.slice(0, 20).forEach((p) => console.log('  - ' + p));
  process.exit(1);
}
console.log('\nNo new-shelf question repeats another, and no passage is printed twice.');

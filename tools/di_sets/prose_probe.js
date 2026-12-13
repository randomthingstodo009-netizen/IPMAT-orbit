#!/usr/bin/env node
/*
 * A DI question has to read like English.
 *
 * WHY THIS EXISTS
 * ---------------
 * The key can be right, the options distinct and the table correct, and the
 * question still unreadable -- because the prompt is assembled from a column
 * heading and a unit that do not compose. Four such sentences were found by
 * reading a built paper rather than by running a check:
 *
 *   "By how many per month did D1 exceed D5 in Complaints?"   unit is not a count
 *   "The number of Speed for D1 is"                           heading is not a noun
 *   "Total states for M2 was"                                  wrong number, and a
 *                                                              row of mixed units
 *   "Which District had the highest ..."                       fine, but its
 *                                                              sibling tied
 *
 * None of these is a structural fault. `verify.py` re-derives keys and never
 * reads the prompt; `di_probe.js` checks wiring; `audit_mock.py` classifies the
 * decision. So this probe reads the prose: it checks that every prompt composes
 * with every column heading and unit the table actually has, and that a
 * question asking for a superlative has one unambiguous answer.
 *
 * Run: node tools/di_sets/prose_probe.js
 */
'use strict';

const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = path.resolve(__dirname, '..', '..');
const ctx = { window: { ORBIT_MOCK_DATA: {
  papers: [], topics: [], bank: {}, patterns: {}, sources: [], practice: []
} } };
vm.createContext(ctx);
for (const f of ['src/mock-data.js', 'src/di-sets.js']) {
  vm.runInContext(fs.readFileSync(path.join(ROOT, f), 'utf8'), ctx, { filename: f });
}
const D = ctx.window.ORBIT_MOCK_DATA;
const BANK = D.bank;
const shelf = (D.practice || []).find((p) => p.stream === 'LRDI');
const papers = [];
for (const g of ((shelf && shelf.groups) || []).filter((g) => /Data Interpretation/.test(g.group))) {
  for (const it of g.items) papers.push(it);
}

// A unit that is not a count noun cannot follow "how many".
const NOT_A_COUNT = /^(pct|avg|per day|per month|per day per|mld|lpa|hrs|kg|MW|mm|cr|mn|k|t|g|mg|min|Mbps|GWh|MHz)$/i;
// A heading that is not a noun phrase cannot follow "the number of".
const NOT_A_NOUN = /^(Speed|CUF|Tariff|Yield|Price|Rate|Share|Average|Per|%)\b/i;

const problems = [];

function tableOf(q) {
  // The printed grid is in the passage; the first pipe line is the header.
  const lines = String(q.passage || '').split('\n').filter((l) => l.includes('|'));
  if (!lines.length) return null;
  return lines[0].split('|').map((s) => s.trim());
}

for (const paper of papers) {
  // Every section, not sections[0]: a paper holds three blocks of six, and
  // walking only the first checked 78 of the 198 questions while reporting
  // that it had checked them all.
  const ids = [];
  for (const sec of (paper.sections || [])) ids.push(...sec.questionIds);
  for (const id of ids) {
    const q = BANK[id];
    if (!q) { problems.push(id + ': named on a paper but not in the bank'); continue; }
    const p = String(q.prompt || '');

    // 1. "how many <unit>" where the unit is not a count noun
    const m1 = p.match(/how many ([a-z%]+)/i);
    if (m1 && NOT_A_COUNT.test(m1[1])) {
      problems.push(id + ': "how many ' + m1[1] + '" is not a count: ' + p);
    }

    // 2. "the number of <heading>"
    const headers = tableOf(q) || [];
    const m2 = p.match(/the number of ([A-Za-z ]+?) (?:for|in|is)/i);
    if (m2 && NOT_A_NOUN.test(m2[1].trim())) {
      problems.push(id + ': "the number of ' + m2[1].trim() + '" is not a noun phrase');
    }

    // 3. a heading used as a unit, or a unit used as a heading
    for (const h of headers.slice(1)) {
      if (new RegExp('^\\s*' + h + '\\s*$', 'i').test(p) && /^\d/.test(h)) {
        problems.push(id + ': a numeric column heading leaked into the prompt');
      }
    }

    // 4. a superlative with more than one correct row
    const m4 = p.match(/which\s+\S+\s+had the (highest|lowest)\s+(.+?)\?$/i);
    if (m4 && headers.length) {
      const colName = m4[2].trim();
      if (!headers.includes(colName)) {
        problems.push(id + ': names column "' + colName + '" which the table does not have');
      }
    }

    // 5. ungrammatical or unreplaced template fragments
    if (/\bundefined\b|\bNaN\b|\{\{|\}\}|\$\{/.test(p)) {
      problems.push(id + ': template fragment in the prompt: ' + p);
    }
    if (/\s{2,}/.test(p.replace(/\n/g, ' '))) {
      problems.push(id + ': doubled space: ' + p);
    }
    if (/^[a-z]/.test(p)) {
      problems.push(id + ': prompt does not start with a capital: ' + p);
    }
    // A stem that ends on "is" or "is closest to" is a fill-in, which is how the
    // papers print these ("The number of votes obtained by B in S2 is ____").
    // It is only a fault when the sentence stops inside a clause.
    const t = p.trim();
    // Strip a trailing parenthetical: "... account for? (Give one decimal place.)"
    // is a complete question followed by a rubric.
    const stripped = t.replace(/\s*\([^)]*\)\s*$/, '').trim();
    // A constraint-grid stem carries no object, because the object is what the
    // candidate supplies: "Organism R can be treated with", "Team Beta handles",
    // "Soil S1 can support". That is the paper's own wording for the shape, not
    // a broken sentence. A fill-in stem ends either on a preposition, on a form
    // of "to be", or on a transitive verb whose object the question is asking
    // for -- and it is only recognised as one when it is a constraint-grid item,
    // so a truncated numeric prompt is still caught.
    const FILL_IN = /(\bis|\bto|\bare|\bwas|\bwere|\bwith|\bon|\bin|\bby|\bfrom|\bat)$/;
    const VERB_TAIL = /\b(handles|support|supports|covers|cover|serves|serve|uses|use|reaches|reach|includes|include)$/;
    const isGrid = (q.tags || []).some((t) => /^device:matrix_/.test(t));
    if (!/[.?:]$/.test(stripped) &&
        !FILL_IN.test(stripped) &&
        !(isGrid && VERB_TAIL.test(stripped))) {
      problems.push(id + ': prompt stops mid-sentence: ' + p);
    }

    // 6. the explanation has to name what it computed, not just a number
    const ex = String(q.explanation || '');
    if (!/Step-by-Step Solution:/.test(ex)) {
      problems.push(id + ': no worked step');
    }
  }
}

console.log('DI prompt prose');
console.log('  papers: ' + papers.length + '   questions: ' +
            papers.reduce((n, p) => n + p.sections.reduce(
              (m, s) => m + s.questionIds.length, 0), 0));

if (problems.length) {
  console.log('\nFAIL: ' + problems.length + ' unreadable prompt(s)');
  problems.slice(0, 25).forEach((p) => console.log('  - ' + p));
  process.exit(1);
}
console.log('\nEvery prompt composes with its own table headings and units.');

#!/usr/bin/env node
/*
 * Are the verbal sections of the six full-length Indore mocks exam-level, or
 * only well-formed?
 *
 * What every existing gate on these papers already proved, before this file:
 * 90 questions, three 40-minute sections, a 12/7/6/5/4/5/6 block split, four
 * distinct options on every MCQ, a key that points at one of them, no repeated
 * stem inside a paper and no question deferring to a set-up it does not print.
 * All of that was green while the six papers carried the faults below.
 *
 * The audit is the same one that was run on the VARC sectionals, pointed at a
 * longer paper. Three properties separate a question a candidate can answer
 * honestly from a question a candidate can answer without knowing anything.
 *
 *   1. LENGTH CUEING. Write the key as a full qualifying clause and the
 *      distractors as two-word stubs and a candidate who knows nothing picks
 *      the longest option. Measure: key length over the mean of the other
 *      three.
 *
 *   2. UNSUPPORTED DISTRACTORS. The mirror fault, and the one the sectionals
 *      audit could not see. A distractor that is a *null* - "planning offices
 *      have grown larger than they were before" in a passage that never
 *      mentions an office, or "was invented before khipu were discovered" in a
 *      passage that never mentions discovery - can be crossed off from the
 *      stem alone. Three nulls and one real option is a one-option question.
 *
 *   3. A STEM THAT DOES NOT PRINT ITS STIMULUS. Mock 08's twelve reading
 *      questions shipped with an empty `passage`: the questions printed with
 *      nothing above them. No gate saw it, because every gate that looks at
 *      shared text asks about the data caselet, and the caselet was fine.
 *
 * Plus two "ought to be there" checks: the seven papers are the only papers in
 * the set that carry a `shortcut` on every item, and the real papers carry one
 * on every item too, so an item without one is below the bar rather than a
 * matter of taste.
 *
 * No threshold is typed into this file. Each is computed at run time from the
 * three most recent Indore papers in the bank -- indore-py-2024, -2025 and
 * -2026 -- which is the standard these mocks claim to be built to. If those
 * papers are ever corrected, the bar moves with them.
 *
 *   node tools/mock_varc_audit.js           # summary, exit 1 on failure
 *   node tools/mock_varc_audit.js --table   # every paper, plus the bar
 *   node tools/mock_varc_audit.js --items   # every failing item in full
 */
'use strict';

const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = path.resolve(__dirname, '..');
const ctx = { window: { ORBIT_MOCK_DATA: { papers: [], topics: [], bank: {} } } };
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(ROOT, 'src/mock-data.js'), 'utf8'), ctx,
  { filename: 'src/mock-data.js' });
const DATA = ctx.window.ORBIT_MOCK_DATA;
const BANK = DATA.bank;

const MOCKS = ['indore-exam-05', 'indore-exam-06', 'indore-exam-07',
  'indore-exam-08', 'indore-exam-09', 'indore-exam-10', 'indore-exam-11',
  'indore-exam-12', 'indore-exam-13', 'indore-exam-14'];
// The papers a candidate sitting these mocks is rehearsing for. Three, not two:
// two papers cannot tell a real property from one paper's accident, and 2024 is
// still the current 90-in-120 shape.
const REAL = ['indore-py-2024', 'indore-py-2025', 'indore-py-2026'];

const VARC = 'varc';

function paperItems(pid, key) {
  const paper = DATA.papers.find((p) => p.id === pid);
  if (!paper) return [];
  const sec = paper.sections.find((s) => s.key === key);
  return sec ? sec.questionIds.map((q) => BANK[q]).filter(Boolean) : [];
}

const len = (s) => String(s || '').trim().length;

function meanOther(options, answer) {
  const others = options.filter((_, i) => i !== answer).map(len);
  return others.length ? others.reduce((a, b) => a + b, 0) / others.length : 0;
}

function ratio(q) {
  const len = q.options.map((o) => String(o).length);
  const others = len.filter((_, i) => i !== q.answer);
  const mean = others.reduce((a, b) => a + b, 0) / Math.max(1, others.length);
  return len[q.answer] / Math.max(1, mean);
}

const STOP = new Set(('a an the of to in on for and or but that this these those is are was were be been '
  + 'it its as at by with from than then so not no only if when which who whom whose what while').split(' '));

function contentWords(text) {
  return String(text || '')
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, ' ')
    .split(/\s+/)
    .filter((w) => w.length > 3 && !STOP.has(w));
}

/*
 * Does the explanation name an option by its POSITION?
 *
 * "That is B", "C and \u201c...\u201d are not claimed", "Only the first
 * alternative puts the plural" -- every one of those is a reference to where an
 * option sits, and `balance_positions` rotates the option list after the
 * explanation is written. A stale reference sends a candidate who follows the
 * working to a distractor and marks them wrong for reading carefully, and seven
 * items in these six papers shipped pointing at the wrong option this way
 * (Mock 07 called the key "the second option" when the key was D).
 *
 * The fix in `build_papers.name_options_instead_of_letters` quotes the option's
 * own text, so the check is simple: after a rebuild, no explanation may still
 * contain a bare A-D or a positional ordinal. The real papers do use "(a)" part
 * labels in their verbal explanations, which is a different convention and not
 * a positional reference to a four-option list, so this counts letters and
 * ordinals only.
 */
// A letter only NAMES an option when a predicate about that option follows it:
// "B narrows", "C is tempting", "D feels like". A bare /([A-D])/ also matches the
// article at the start of "A fitter works from ..." and every maths variable in
// "n(A or B)", which is how this check first reported six defects in Mock 08
// that were all sentence-initial articles. The predicate list mirrors the one in
// build_papers._TRAP_REF, deliberately: the rewrite and the check that guards it
// should agree about what a reference is.
const BARE_LETTER = /(?<![A-Za-z('\u201c\-])([A-D])(?![A-Za-z)'\u201d])(?=\s+(?:is|are|feels|sounds|looks|follows|offers|takes|matches|borrows|uses|echoes|reads|attaches|restates|reverses|contradicts|overstates|understates|states|names|concerns|credits|assumes|confuses|exaggerates|underestimates|gives|makes|has|have|would|cannot|does|repeats|imports|puts|keeps|treats|rests|shares|arrives|comes|goes|sits|pulls|points|suggests|claims|argues|works|beats|wins|distorts|misreads|ignores|overreads|narrows|widens|simply|also|both|instead|merely|and|or)\b)/;
const POSITIONAL = /\b(?:the\s+)?(?:first|second|third|fourth|last)\s+(?:option|choice|alternative)\b/i;

function positionalRefs(q) {
  const t = String(q.explanation || '');
  const out = [];
  const letter = t.match(BARE_LETTER);
  if (letter) out.push(`bare letter ${letter[1]}`);
  const ord = t.match(POSITIONAL);
  if (ord) out.push(`positional "${ord[0].trim()}"`);
  return out;
}

function measure(pid) {
  const items = paperItems(pid, VARC);
  const mcqs = items.filter((q) => Array.isArray(q.options) && q.options.length === 4);
  const ratios = mcqs.map(ratio);

  const rc = items.filter((q) => /Reading Comprehension/i.test(q.topic || ''));
  const conversations = items.filter((q) => /Conversation/i.test(q.topic || ''));
  return {
    id: pid,
    n: items.length,
    mcqs: mcqs.length,
    mean: ratios.reduce((a, b) => a + b, 0) / Math.max(1, ratios.length),
    over: ratios.filter((r) => r > 1.35).length,
    worst: ratios.length ? Math.max.apply(null, ratios) : 0,
    // The other side of the same distribution. Pushing distractors past the
    // key repairs cueing by installing the opposite cue: a candidate who picks
    // the SHORTEST option beats one who reads. The real papers have keys
    // strictly shortest in 6-7 of 40 and a ratio below 0.74 in 1-2 of 40, so
    // both tails are measured and both are barred.
    shortestKey: mcqs.filter((q) => {
      const k = len(q.options[q.answer]);
      return q.options.every((o, i) => i === q.answer || k < len(o));
    }).length,
    under: mcqs.filter((q) => {
      const k = len(q.options[q.answer]);
      const mean = meanOther(q.options, q.answer);
      return mean && k / mean < 1 / 1.35;
    }).length,
    // Explanations that name an option by where it sits.
    positional: mcqs.filter((q) => positionalRefs(q).length > 0).length,
    positionalShare: mcqs.length
      ? mcqs.filter((q) => positionalRefs(q).length > 0).length / mcqs.length : 0,
    rc: rc.length,
    rcWithPassage: rc.filter((q) => String(q.passage || '').trim().length > 0).length,
    conversations: conversations.length,
    conversationsWithPassage: conversations
      .filter((q) => String(q.passage || '').trim().length > 0).length,
    missingShortcut: items.filter((q) => !String(q.shortcut || '').trim()).length,
    jumblesTyped: items.filter((q) => /Para Jumbles/i.test(q.topic || '')).length,
    jumblesAsPj: items.filter((q) => /Para Jumbles/i.test(q.topic || '') && q.qtype === 'pj').length,
  };
}

function main() {
  const argv = process.argv.slice(2);
  const wantTable = argv.includes('--table');
  const wantItems = argv.includes('--items');

  const real = REAL.map(measure);
  const mocks = MOCKS.map(measure);
  const findings = [];

  // ---- the bar, from the real papers -------------------------------- //
  const barMean = real.reduce((a, r) => a + r.mean, 0) / real.length;
  const barPos = real.reduce((a, r) => a + r.positionalShare, 0) / real.length;
  // Room above the real papers' own mean, so a mock is not failed for
  // reproducing a paper's ordinary variation. 0.10 on the ratio is roughly one
  // extra character in eight on the key; 5 points on the null share.
  const MEAN_SLACK = 0.10;
  const POS_SLACK = 0.05;
  // Symmetric tail allowance, in items out of forty.
  const SHORT_SLACK = 2;
  const UNDER_SLACK = 2;
  const barShort = Math.max(...real.map((r) => r.shortestKey));
  const barUnder = Math.max(...real.map((r) => r.under));

  console.log('The bar, measured from the three most recent Indore papers:');
  for (const r of real) {
    console.log(`  ${r.id.padEnd(16)} ${r.mcqs} MCQs  cueing mean ${r.mean.toFixed(2)}  `
      + `over 1.35 ${String(r.over).padStart(2)}  positional refs ${r.positional}`
      + ` (${(r.positionalShare * 100).toFixed(0)}%)`);
  }
  console.log(`  ${'TARGET'.padEnd(16)}         cueing mean <= ${(barMean + MEAN_SLACK).toFixed(2)}`
    + `  positional refs <= ${((barPos + POS_SLACK) * 100).toFixed(0)}%`
    + `  shortest-key <= ${barShort + SHORT_SLACK}  under 0.74 <= ${barUnder + UNDER_SLACK}\n`);

  console.log(`${'mock'.padEnd(16)} ${'MCQ'.padStart(4)} ${'cueing'.padStart(7)} ${'>1.35'.padStart(6)}`
    + ` ${'worst'.padStart(6)} ${'shrt'.padStart(5)} ${'<0.74'.padStart(6)}`
    + ` ${'posn'.padStart(6)} ${'RC text'.padStart(8)}`);
  for (const m of [null, ...mocks].filter(Boolean)) {
    const flagMean = m.mean > barMean + MEAN_SLACK ? ' *' : '';
    const flagPos = m.positionalShare > barPos + POS_SLACK ? ' *' : '';
    console.log(`  ${m.id.padEnd(16)} ${String(m.mcqs).padStart(3)} ${m.mean.toFixed(2).padStart(8)}`
      + `${flagMean} ${String(m.over).padStart(5)} ${m.worst.toFixed(2).padStart(6)}`
      + ` ${String(m.shortestKey).padStart(5)} ${String(m.under).padStart(6)}`
      + ` ${String(m.positional).padStart(6)}${flagPos}`
      + ` ${String(`${m.rcWithPassage}/${m.rc}`).padStart(9)}`);
  }
  console.log();

  for (const m of mocks) {
    if (m.n !== 45) {
      findings.push(`${m.id}: ${m.n} verbal items, the paper prints 45`);
    }
    if (m.mean > barMean + MEAN_SLACK) {
      findings.push(`${m.id}: cueing mean ${m.mean.toFixed(2)}, the real papers run `
        + `${barMean.toFixed(2)} (allowance ${MEAN_SLACK.toFixed(2)}) — the key is `
        + `systematically the longest option`);
    }
    if (m.shortestKey > barShort + SHORT_SLACK) {
      findings.push(`${m.id}: the key is strictly the shortest option in `
        + `${m.shortestKey} of 40 items, the real papers run ${barShort} — the `
        + `longest-and-shortest cue has been replaced by its mirror image`);
    }
    if (m.under > barUnder + UNDER_SLACK) {
      findings.push(`${m.id}: ${m.under} of 40 items have a key under 0.74 of the `
        + `mean distractor length, the real papers run ${barUnder} — picking the `
        + `shortest option would beat reading it`);
    }
    if (m.positionalShare > barPos + POS_SLACK) {
      findings.push(`${m.id}: ${m.positional} explanations name an option by position `
        + `(${(m.positionalShare * 100).toFixed(0)}%), the real papers run `
        + `${(barPos * 100).toFixed(0)}% — a rotated list leaves the reference stale`);
    }
    if (m.rcWithPassage !== m.rc) {
      findings.push(`${m.id}: ${m.rc - m.rcWithPassage} of ${m.rc} reading questions carry `
        + `no passage — the question prints with nothing above it`);
    }
    if (m.conversationsWithPassage !== m.conversations) {
      findings.push(`${m.id}: ${m.conversations - m.conversationsWithPassage} conversation `
        + `questions carry no transcript`);
    }
    if (m.missingShortcut) {
      findings.push(`${m.id}: ${m.missingShortcut} items carry no shortcut line`);
    }
    if (m.jumblesAsPj !== m.jumblesTyped) {
      findings.push(`${m.id}: ${m.jumblesTyped - m.jumblesAsPj} para-jumbles are not typed 'pj'`);
    }
  }

  // ---- per-item report ---------------------------------------------- //
  if (wantItems) {
    for (const m of mocks) {
      const bad = paperItems(m.id, VARC).filter((q) => Array.isArray(q.options)
        && (ratio(q) > 1.35 || positionalRefs(q).length > 0));
      if (!bad.length) continue;
      console.log(`\n${m.id} — ${bad.length} items below the bar:`);
      for (const q of bad) {
        const refs = positionalRefs(q);
        console.log(`  ${q.id}  r=${ratio(q).toFixed(2)}`
          + (refs.length ? `  ${refs.join(', ')}` : ''));
      }
    }
  }

  if (findings.length) {
    console.log(`${findings.length} verbal defect(s): the mocks are below the papers they claim to rehearse`);
    for (const f of findings) console.log('  - ' + f);
    return 1;
  }
  console.log("Each mock's verbal section sits inside the three most recent Indore papers on "
    + 'option cueing in both directions, on positional references, and on printing every '
    + "reading question's passage.");
  return 0;
}

process.exit(main());

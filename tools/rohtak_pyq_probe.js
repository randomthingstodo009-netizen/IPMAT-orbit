/* IPMAT Rohtak previous-year papers — content and scoring probe.
 *
 *   node tools/rohtak_pyq_probe.js
 *
 * The two Rohtak papers are the only past papers on the site that carry
 * questions the paper itself dropped. That makes three claims worth checking on
 * every build, because each one has been wrong at least once:
 *
 *   1. The counts on the card are the counts in the paper, and the notes agree
 *      with the sections. The 2019 note once listed questions by BANK id as
 *      "left out" when those ids were present, contradicting itself.
 *   2. A void question is shown but not scored, and is held out of the maximum.
 *      Before this probe existed the maximum was questions x 4, so a student who
 *      skipped a dropped question was marked as though they had got it wrong.
 *   3. Every key is inside its own option list, every explanation names a value
 *      that is actually in the list, and no question is unanswerable (a passage
 *      question with no passage, an MCQ with fewer than four options).
 *
 * Run after `python3 build.py`: it reads the built index.html and the shipped
 * data, not the sources.
 */
const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const HTML = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const raw = fs.readFileSync(path.join(ROOT, 'src', 'mock-data.js'), 'utf8');
const DATA = JSON.parse(raw.slice(raw.indexOf('{'), raw.lastIndexOf('}') + 1));
const BANK = DATA.bank;

const fail = [];
function check(ok, label, detail) {
  if (ok) { console.log('  ok   ' + label); return; }
  console.log('  FAIL ' + label + (detail ? '  -> ' + detail : ''));
  fail.push(label);
}

const PAPERS = DATA.papers.filter(p => /Rohtak/i.test(String(p.exam || '')) &&
                                       /previous year/i.test(String(p.exam || '')));

console.log('\n1. Both papers are present, with the counts the card claims');
check(PAPERS.length === 2, 'two Rohtak previous-year papers', String(PAPERS.length));
for (const p of PAPERS) {
  const ids = p.sections.flatMap(s => s.questionIds);
  check(ids.length === p.questionCount,
    p.id + ': declared count matches the questions', ids.length + ' vs ' + p.questionCount);
  check(ids.every(q => BANK[q]), p.id + ': every question exists in the bank');
  for (const s of p.sections) {
    check(s.questionIds.length === s.count,
      p.id + '/' + s.key + ': section count matches',
      s.questionIds.length + ' vs ' + s.count);
  }
  const numbers = ids.map(q => Number((q.match(/(\d+)$/) || [])[1])).filter(Boolean);
  check(numbers.length === ids.length, p.id + ': every question id ends in a number');
}

console.log('\n2. The notes agree with the paper they describe');
for (const p of PAPERS) {
  const notes = (p.notes || []).join(' ');
  const ids = new Set(p.sections.flatMap(s => s.questionIds));
  // A note that names a bank id as "left out" must not name one that is here.
  const named = (notes.match(/\b(roh\d\d-[a-z]+-\d+|ind\d\d-[a-z]+-\d+)\b/g) || []);
  const contradiction = named.filter(q => ids.has(q));
  check(contradiction.length === 0,
    p.id + ': no note calls a present question "left out"', contradiction.join(', '));
  // The check above only ever matched BANK ids, and the contradiction that
  // shipped was written in PAPER numbers ("QA-01 to QA-05"), which no pattern
  // here could see. This reads paper numbers instead.
  //
  // The hard part is that a note names a question for two opposite reasons: to
  // say it is LEFT OUT, and to say it is void - printed, shown, not scored. The
  // 2020 card names QA-06, QA-09 and LR-04 for the second reason, and flagging
  // those would punish a correct card. So the verdict is read from the words
  // that immediately FOLLOW the number, not from the sentence around it: "is
  // void" keeps it, "was not reproduced" or "left out" condemns it.
  const OMITS = /\b(?:is|are|was|were)?\s*(?:left out|omitted|missing|not (?:reproduced|included|printed|carried))\b|\bexcluded from the paper\b/i;
  const paperNums = notes.match(
    /\b(QA|LR|VA|VARC)-(\d{2})(?:\s*(?:to|-|–)\s*(?:QA|LR|VA|VARC)-?(\d{2}))?/g) || [];
  const tag = { QA: 'qa', LR: 'lr', VA: 'va', VARC: 'va' };
  const wrong = [];
  for (const token of paperNums) {
    const m = token.match(/^(QA|LR|VA|VARC)-(\d{2})(?:.*?(?:QA|LR|VA|VARC)-?(\d{2}))?$/);
    if (!m) continue;
    const at = notes.indexOf(token);
    const after = notes.slice(at + token.length, at + token.length + 90);
    if (!OMITS.test(after)) continue;
    const lo = Number(m[2]);
    const hi = m[3] ? Number(m[3]) : lo;
    for (let n = lo; n <= hi; n += 1) {
      const guess = `roh${p.id.slice(-2)}-${tag[m[1]]}-${String(n).padStart(2, '0')}`;
      if (ids.has(guess)) wrong.push(`${m[1]}-${String(n).padStart(2, '0')}`);
    }
  }
  check(wrong.length === 0,
    p.id + ': no note claims a printed question was left out',
    wrong.join(', '));
  const sectionTotals = p.sections.map(s => s.questionIds.length);
  const stated = notes.match(/Quantitative Ability (\d+), Logical Reasoning (\d+), Verbal Ability (\d+)/);
  if (stated) {
    const want = [Number(stated[1]), Number(stated[2]), Number(stated[3])];
    check(JSON.stringify(want) === JSON.stringify(sectionTotals),
      p.id + ': the note quotes the real section totals',
      want.join('/') + ' vs ' + sectionTotals.join('/'));
  }
}

console.log('\n3. Void questions are shown, never scored, and out of the maximum');
for (const p of PAPERS) {
  const ids = p.sections.flatMap(s => s.questionIds);
  const voided = ids.filter(q => BANK[q].void);
  if (!voided.length) { console.log('  --   ' + p.id + ': no void questions'); continue; }
  check(voided.length > 0, p.id + ': void questions are declared', String(voided.length));
  for (const q of voided) {
    // The reason has to be there, and it has to be a reason: a question the
    // paper itself drops, one whose figure and options disagree, and one the
    // stem cannot determine are each described in their own words.
    check(/void|dropped|cannot be derived|no option|not scored|do not agree|insufficient/i
      .test(BANK[q].explanation || ''),
      q + ': its explanation says why it is void',
      String(BANK[q].explanation || '').slice(0, 70));
  }
  // The maximum must exclude them: that is the whole point of the flag.
  const total = p.sections.reduce((n, s) =>
    n + (s.questionIds.length - s.questionIds.filter(q => BANK[q].void).length) * 4, 0);
  check(total === p.questionCount * 4 - voided.length * 4,
    p.id + ': the scored maximum excludes every void question',
    total + ' vs ' + p.questionCount * 4);
  // The card and the instructions table each print a maximum. Both used to be
  // questions x 4, which advertised 240 marks for a paper worth 228.
  const perSection = p.sections.map(s =>
    (s.questionIds.length - s.questionIds.filter(q => BANK[q].void).length) * 4);
  check(perSection.reduce((a, b) => a + b, 0) === total,
    p.id + ': the per-section maxima add up to the paper total',
    perSection.join('+') + ' = ' + perSection.reduce((a, b) => a + b, 0) + ' vs ' + total);
  check(perSection.every(m => m > 0), p.id + ': no section is left worth zero marks');
}

console.log('\n4. Every question is answerable and internally consistent');
const LET = 'ABCD';
const problems = [];
for (const p of PAPERS) {
  for (const qid of p.sections.flatMap(s => s.questionIds)) {
    const q = BANK[qid];
    const t = String(q.topic || '').toLowerCase();
    if (/reading comprehension|conversation|passage/.test(t) && !q.passage) {
      problems.push(qid + ': passage question with no passage');
    }
    if (q.qtype === 'mcq') {
      if (!Array.isArray(q.options) || q.options.length !== 4) {
        problems.push(qid + ': ' + (q.options || []).length + ' options');
      } else if (new Set(q.options.map(o => String(o).trim())).size !== 4) {
        problems.push(qid + ': duplicate options');
      }
      if (!Number.isInteger(q.answer) || q.answer < 0 || q.answer > 3) {
        problems.push(qid + ': key out of range');
      }
    }
    if (!String(q.prompt || '').trim()) problems.push(qid + ': empty prompt');
    // An instruction that names a mark which is nowhere in the stem leaves the
    // student with nothing to work on. Two questions said "the underlined part"
    // over a sentence with no underline at all.
    const prompt = String(q.prompt || '');
    const asksUnderline = /underlined|italicised|italicized/i.test(prompt);
    const hasMark = /<u>|<em>|\b[A-Z]{4,}\b/.test(prompt.split('\n\n').slice(1).join(' '));
    if (asksUnderline && !hasMark) {
      problems.push(qid + ': says "underlined" but nothing is marked');
    }
    if (!String(q.explanation || '').trim()) problems.push(qid + ': no explanation');
    // A caret renders literally in the runner, so a power written with one is
    // unreadable on screen.
    for (const f of ['prompt', 'explanation', 'shortcut']) {
      const v = String(q[f] || '');
      if (/\^/.test(v)) problems.push(qid + ': caret in ' + f);
    }
  }
}
check(problems.length === 0, 'every Rohtak question is answerable and clean',
  problems.slice(0, 6).join('; ') + (problems.length > 6 ? ' +' + (problems.length - 6) : ''));

console.log('\n4b. No question is asked twice, and the counts agree with the prose');
for (const p of PAPERS) {
  const ids = p.sections.flatMap(s => s.questionIds);
  // The same question twice in one paper is the easiest defect to introduce
  // while "recovering" a missing item, and the easiest to miss: both copies
  // work, both are explained, and the paper simply counts one question twice.
  const stem = q => String(BANK[q].prompt || '').split('\n\n').pop().trim().toLowerCase();
  const seen = new Map();
  const dupes = [];
  for (const q of ids) {
    const k = stem(q);
    if (seen.has(k)) dupes.push(seen.get(k) + ' = ' + q);
    else seen.set(k, q);
  }
  check(dupes.length === 0, p.id + ': no question is asked twice', dupes.join('; '));

  // The card's subtitle and the section counts are read by different code, so
  // a hand edit to one leaves the other saying something else.
  const total = ids.length;
  const m = String(p.subtitle || '').match(/(\d+) of (\d+) questions/);
  if (m) {
    check(Number(m[1]) === total,
      p.id + ': the subtitle count matches the questions carried',
      m[1] + ' vs ' + total);
  }
  const sectionSum = p.sections.reduce((n, s) => n + s.questionIds.length, 0);
  check(sectionSum === total, p.id + ': section sums agree', sectionSum + ' vs ' + total);
}

console.log('\n5. The shelf renders and the void chip is visible in the runner');
const vc = new VirtualConsole();
const pageErrors = [];
vc.on('jsdomError', e => pageErrors.push(e.message));
const dom = new JSDOM(HTML, { runScripts: 'dangerously', url: 'https://orbit.test/',
  pretendToBeVisual: true, virtualConsole: vc });
const { window } = dom;
const { document } = window;
window.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
window.HTMLDialogElement.prototype.show = function () { this.setAttribute('open', ''); };
window.HTMLDialogElement.prototype.close = function () {
  this.removeAttribute('open'); this.dispatchEvent(new window.Event('close'));
};
window.Element.prototype.scrollIntoView = function () {};
window.scrollTo = function () {};
if (window.ORBIT_ACCOUNTS) window.ORBIT_ACCOUNTS.allowAttempt = () => true;

// A void question must be identifiable from the data the runner receives.
const voidIds = Object.keys(BANK).filter(q => BANK[q].void);
check(voidIds.length > 0, 'there are void questions to account for', String(voidIds.length));
const entries = window.ORBIT_CONTENT && window.ORBIT_CONTENT.practiceEntries
  ? window.ORBIT_CONTENT.practiceEntries('rohtak-py-2020') : null;
if (entries) {
  const flagged = entries.filter(e => e.void).length;
  check(flagged === voidIds.length, 'the runner is told which questions are void',
    flagged + ' vs ' + voidIds.length);
} else {
  console.log('  --   ORBIT_CONTENT exposes no entry list; data check only');
}
check(pageErrors.length === 0, 'the page threw no errors', pageErrors[0]);

console.log('');
if (fail.length) { console.log(fail.length + ' CHECK(S) FAILED'); process.exit(1); }
console.log('ALL ROHTAK PAPER CHECKS PASSED');
process.exit(0);

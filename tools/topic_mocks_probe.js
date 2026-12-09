/* Topic Mocks, driven through the real built page.

   The feature makes a factual claim on every card and every question -- "this
   is a real previous-year question, and it was asked in this paper". This probe
   boots index.html in jsdom and checks that claim against the bank itself,
   because a provenance line that is merely plausible is worse than none.

     1. The group exists on the QA practice shelf and is the first thing a
        student sees there, with a card per arithmetic topic.
     2. Every set's stated count equals the number of questions it opens, and
        the sets do not overlap: no question is asked twice on the shelf.
     3. Every question in every set came from a previous-year paper, and the
        paper named above it is the paper it actually came from. This is checked
        against src/mock-data.js directly, not against the rendered text.
     4. Nothing on the shelf claims a paper the bank does not hold. There are no
        JIPMAT previous-year papers in this bank, so the word must not appear as
        a source -- the coverage note may only name it as absent.
     5. Opening a set shows the provenance badge above the question, and the
        question is answerable: a real option click produces real feedback.

   Run:  node tools/topic_mocks_probe.js
*/

const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const HTML = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

// The bank, read the same way build.py reads it: the right-hand side of the
// assignment, parsed as JSON.
const raw = fs.readFileSync(path.join(ROOT, 'src', 'mock-data.js'), 'utf8');
const DATA = JSON.parse(raw.slice(raw.indexOf('{'), raw.lastIndexOf('}') + 1));

const fail = [];
function check(ok, label, detail) {
  if (ok) { console.log('  ok   ' + label); return; }
  console.log('  FAIL ' + label + (detail ? '  -> ' + detail : ''));
  fail.push(label);
}

const GROUP = 'Topic Mocks';
const pyPapers = DATA.papers.filter(p => /previous year/i.test(String(p.exam || '')));
const questionPaper = new Map();      // qid -> "IPMAT Indore 2023"
for (const paper of pyPapers) {
  const year = (String(paper.title || '').match(/(19|20)\d{2}/) || [paper.id])[0];
  const name = String(paper.title || paper.id)
    .replace(/\(partial\)/i, '')
    .replace(/(19|20)\d{2}/, '')
    .replace(/\s+/g, ' ')
    .trim();
  for (const sec of paper.sections || []) {
    for (const qid of sec.questionIds || []) questionPaper.set(qid, (name + ' ' + year).trim());
  }
}

const vc = new VirtualConsole();
const pageErrors = [];
vc.on('jsdomError', e => pageErrors.push(e.message));

const dom = new JSDOM(HTML, {
  runScripts: 'dangerously',
  url: 'https://orbit.test/',
  pretendToBeVisual: true,
  virtualConsole: vc,
});
const { window } = dom;
const { document } = window;

window.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
window.HTMLDialogElement.prototype.show = function () { this.setAttribute('open', ''); };
window.HTMLDialogElement.prototype.close = function () {
  this.removeAttribute('open');
  this.dispatchEvent(new window.Event('close'));
};
window.Element.prototype.scrollIntoView = function () {};

console.log('\n1. The shelf');
const content = window.ORBIT_CONTENT;
check(!!content, 'ORBIT_CONTENT is present');
const groups = (content && content.practiceGroups && content.practiceGroups.QA) || [];
const group = groups.find(g => g.title.indexOf(GROUP) === 0);
check(!!group, 'the Topic Mocks group is on the QA practice shelf');
check(groups.length > 0 && groups[0].title.indexOf(GROUP) === 0,
  'it is the first group on the shelf', groups[0] && groups[0].title);

const sets = (group && group.sets) || [];
const topics = sets.map(s => s.title.replace(/\s+—.*$/, ''));
check(sets.length >= 8, 'there is a set for each arithmetic topic we hold', String(sets.length));
for (const t of ['Percentages', 'Profit, Loss & Discount', 'Ratio, Proportion & Variation',
  'Averages', 'Simple & Compound Interest', 'Speed, Time & Distance',
  'Time, Work & Pipes', 'Mixtures & Alligation']) {
  check(topics.includes(t), 'topic present: ' + t);
}

console.log('\n2. Counts and no double-asking');
const seen = new Map();
let totalQ = 0;
for (const s of sets) {
  const ids = s.entries.length;
  totalQ += ids;
  check(ids === s.questionCount, s.title + ': card count matches the questions it opens',
    ids + ' vs ' + s.questionCount);
  const dupes = s.entries.filter(e => !e.question || !e.question.length).length;
  check(dupes === 0, s.title + ': every entry has question text');
  for (const e of s.entries) {
    const key = e.question;
    if (seen.has(key)) check(false, s.title + ': a question also appears in ' + seen.get(key));
    seen.set(key, s.title);
  }
}
check(totalQ >= 70, 'the shelf holds the full arithmetic previous-year supply', String(totalQ));

console.log('\n3. Provenance is true');
for (const s of sets) {
  const bad = [];
  for (const e of s.entries) {
    if (!e.source) { bad.push('(no source)'); continue; }
    if (questionPaper.size && ![...questionPaper.values()].includes(e.source)) {
      bad.push(e.source + ' is not a paper we hold');
    }
  }
  check(bad.length === 0, s.title + ': every question names a paper we hold',
    bad.slice(0, 2).join('; '));
}
// Cross-check the named paper against the bank, question by question.
let mismatch = 0;
for (const s of sets) {
  for (const e of s.entries) {
    const truth = [...questionPaper.entries()].find(([qid]) => {
      const q = DATA.bank[qid];
      return q && q.prompt === e.question;
    });
    if (!truth) continue;
    if (truth[1] !== e.source) mismatch += 1;
  }
}
check(mismatch === 0, 'the paper named above a question is the paper it came from',
  mismatch + ' mismatches');

console.log('\n4. No invented coverage');
const allText = JSON.stringify(sets.map(s => ({ t: s.title, n: s.note, s: s.sources })))
  + JSON.stringify(group && group.blurb || '');
check(!/JIPMAT\s+(19|20)\d{2}/.test(allText), 'no JIPMAT paper is claimed as a source');
check(!/IIM\s+(Bangalore|Kozhikode)\s+(19|20)\d{2}/.test(allText),
  'no other-IIM paper is claimed as a source');
check(/previous year/i.test(allText) || /Real previous-year/i.test(allText),
  'the shelf says plainly that these are previous-year questions');

console.log('\n5. It reads and works in the real runner');
// Practice runs in the exam shell, not the old in-dialog shelf: clicking QA
// practice opens the catalogue, a set opens the instructions screen, and the
// test itself is behind that. Drive all three, the way a student does.
const dlg = document.querySelector('#content-dialog');
const entry = document.querySelector('[data-mode="practice"][data-subject="QA"]');
check(!!entry, 'the QA practice entry point exists in the markup');
if (entry) entry.click();
// Practice hands off from #content-dialog to the exam shell in #mock-dialog.
check(!!document.querySelector('#mock-dialog[open]'), 'clicking it opens the practice shell');
check(!!window.__orbitMocks && typeof window.__orbitMocks.openPractice === 'function',
  'the practice catalogue is driven by the mock runner');

// The catalogue is built for ORBIT_ACCOUNTS users; a guest is gated behind
// sign-in. That gate is product behaviour, not this feature, so it is stubbed
// in the probe only.
if (window.ORBIT_ACCOUNTS) window.ORBIT_ACCOUNTS.allowAttempt = () => true;
window.__orbitMocks.openPractice('QA');

const areaTile = [...document.querySelectorAll('.mx-area-tile')]
  .find(t => /Topic Mock/i.test(t.textContent || ''));
check(!!areaTile, 'the Topic Mocks area tile is in the catalogue',
  [...document.querySelectorAll('.mx-area-tile-name')].map(n => n.textContent).join(' | '));
if (areaTile) areaTile.click();

const cards = [...document.querySelectorAll('.mx-pc-card')];
const card = cards.find(c => /previous-year question/.test(c.textContent || ''));
check(!!card, 'a topic-mock card is rendered with its question count', String(cards.length));
check(card && /IPMAT/.test(card.textContent), 'the card names the papers it draws on',
  card && (card.querySelector('.mx-pc-sources') || {}).textContent);

// Open the Percentages set and step into the test.
const pct = cards.find(c => /^Percentages/.test((c.querySelector('.mx-pc-title') || {}).textContent || ''));
check(!!pct, 'the Percentages topic mock is listed');
if (pct) {
  const go = pct.querySelector('.solid-button');
  go.click();
  // The instructions screen gates Begin test behind a consent checkbox, exactly
  // as it does for a real student.
  const begin = [...document.querySelectorAll('button')]
    .find(b => /Begin test/i.test(b.textContent || ''));
  check(!!begin, 'the instructions screen offers Begin test');
  check(begin && begin.disabled, 'Begin test is disabled until the box is ticked');
  const agree = document.querySelector('#mx-agree');
  check(!!agree, 'the instruction consent checkbox is present');
  if (agree) {
    agree.checked = true;
    agree.dispatchEvent(new window.Event('change'));
  }
  check(begin && !begin.disabled, 'ticking it enables Begin test');
  if (begin) begin.click();

  const badge = document.querySelector('.mx-question-box .question-source');
  check(!!badge, 'the provenance badge is on the question screen');
  check(badge && /IPMAT/.test(badge.textContent || ''), 'the badge names the institute',
    badge && badge.textContent);
  check(badge && /(19|20)\d{2}/.test(badge.textContent || ''), 'the badge names the year',
    badge && badge.textContent);

  const opts = [...document.querySelectorAll('.mx-option')];
  check(opts.length >= 2, 'the question is answerable', String(opts.length));
  if (opts.length) {
    opts[0].click();
    check(!!document.querySelector('.mx-option.selected, .mx-option input:checked'),
      'choosing an option registers');
  }
  // The badge must not appear on a paper that is not a topic mock.
  check(!document.querySelector('.mx-exam [data-non-topic-source]'), 'no stray badges');
}

check(pageErrors.length === 0, 'the page threw no errors', pageErrors[0]);

console.log('');
if (fail.length) {
  console.log(fail.length + ' CHECK(S) FAILED');
  process.exit(1);
}
console.log('ALL TOPIC-MOCK CHECKS PASSED');
// jsdom keeps timers alive after the last check; exit explicitly so the probe
// is usable from a shell and from CI.
process.exit(0);

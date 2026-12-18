/* CAT Full-Length Original Mock 01: bank, blueprint, timing and catalogue probe.
   Run after build.py: node tools/cat_mock01_probe.js
*/
const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');
const ROOT = path.resolve(__dirname, '..');
const HTML = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const raw = fs.readFileSync(path.join(ROOT, 'src', 'mock-data.js'), 'utf8');
const DATA = JSON.parse(raw.slice(raw.indexOf('{'), raw.lastIndexOf('}') + 1));
const failures = [];
process.on('uncaughtException', error => {
  const detail = String(error && error.stack || error).replace(/[\r\n]+/g, ' | ').slice(0, 700);
  process.stdout.write('::error title=CAT mock probe crashed::' + detail + '\n');
  process.exit(1);
});
function check(ok, label, detail) {
  if (ok) console.log('  ok   ' + label);
  else { console.log('  FAIL ' + label + (detail ? ' -> ' + detail : '')); failures.push(label); }
}

const paper = DATA.papers.find(p => p.id === 'cat-original-01');
check(!!paper, 'the original CAT-style paper is in the bank');
if (paper) {
  check(paper.title === 'CAT Full-Length Original Mock 01', 'paper title labels it as an original mock');
  check(!/previous year|pyq/i.test(paper.exam + ' ' + paper.title), 'it is not labelled as a CAT previous-year paper');
  check(paper.questionCount === 68 && paper.durationMin === 120, '68 questions fit the 120-minute recent-pattern model');
  check(JSON.stringify(paper.sections.map(s => [s.key, s.count, s.durationMin])) ===
    JSON.stringify([['varc',24,40],['dilr',22,40],['qa',22,40]]), 'three 40-minute locked sections have 24/22/22 items');
  check(DATA.patterns.cat.correct === 3 && DATA.patterns.cat.negative === 1 &&
    DATA.patterns.cat.negativeSA === 0 && DATA.patterns.cat.locked === true,
    'CAT scoring and section-lock settings match the mock instructions');
  const ids = paper.sections.flatMap(s => s.questionIds);
  check(ids.length === 68 && new Set(ids).size === 68, 'paper has 68 unique question IDs');
  const qs = ids.map(id => DATA.bank[id]);
  check(qs.every(q => q && q.explanation && q.prompt), 'all paper items have prompts and explanations');
  check(qs.filter(q => q.qtype === 'sa').length === 18, '18 items are typed-answer questions');
  check(qs.filter(q => q.qtype === 'mcq').length === 50, '50 items are multiple choice');
  check(qs.filter(q => q.qtype === 'mcq').every(q => q.options.length === 4 && new Set(q.options).size === 4 && q.answer >= 0 && q.answer < 4),
    'every MCQ has four distinct options and a valid key');
  check(paper.sections.every(s => {
    const counts = [0, 0, 0, 0];
    s.questionIds.map(id => DATA.bank[id]).filter(q => q.qtype === 'mcq').forEach(q => counts[q.answer]++);
    return Math.max(...counts) - Math.min(...counts) <= 1;
  }), 'MCQ answer positions are evenly balanced in each section');
  check(qs.filter(q => q.qtype === 'sa').every(q => q.answerText), 'every TITA item has an answer key');
  check(qs.every(q => /CAT-style original practice/.test(q.difficulty)), 'items are explicitly marked as original practice');
  const old = DATA.papers.filter(p => /previous year/i.test(p.exam || ''));
  check(!old.some(p => /cat/i.test(p.exam + ' ' + p.title)), 'CAT original mock is separate from the Previous Year shelf');
}

const errors = [];
const vc = new VirtualConsole();
vc.on('jsdomError', e => errors.push(e.message));
const dom = new JSDOM(HTML, { runScripts: 'dangerously', url: 'https://orbit.test/',
  pretendToBeVisual: true, virtualConsole: vc });
const { window } = dom;
const { document } = window;
window.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
window.HTMLDialogElement.prototype.show = function () { this.setAttribute('open', ''); };
window.HTMLDialogElement.prototype.close = function () { this.removeAttribute('open'); this.dispatchEvent(new window.Event('close')); };
window.Element.prototype.scrollIntoView = function () {};
window.scrollTo = function () {};
if (window.ORBIT_ACCOUNTS) window.ORBIT_ACCOUNTS.allowAttempt = () => true;

console.log('\nCAT mock catalogue reachability');
if (window.__orbitMocks) {
  window.__orbitMocks.openCatalogue('all');
  let catTab = [...document.querySelectorAll('.mx-cat-tab')]
    .find(b => /CAT-style originals \(1\)/.test(b.textContent));
  check(!!catTab, 'the Full Length catalogue has a dedicated CAT-style tab');
  if (catTab) {
    catTab.click();
    const cards = [...document.querySelectorAll('#mock-dialog-body .mx-card')];
    const card = cards.find(c => (c.querySelector('h3') || {}).textContent === 'CAT Full-Length Original Mock 01');
    check(!!card, 'the CAT-style tab presents the original full-length card');
    if (card) {
      check(/not an official paper or PYQ/i.test(card.textContent),
        'the card makes its non-PYQ status clear');
      const starts = [...card.querySelectorAll('button')].find(b => /Start paper/.test(b.textContent));
      check(!!starts, 'the paper can be started from its card');
      if (starts) {
        starts.click();
        const instructions = document.querySelector('#mock-dialog-body').textContent;
        check(/VARC/.test(instructions) && /DILR/.test(instructions) && /Quantitative Aptitude/.test(instructions),
          'start instructions expose the three CAT sections');
        check(/204/.test(instructions) && /40/.test(instructions), 'instructions show marks and per-section timing');
      }
    }
  }
  window.__orbitMocks.openCatalogue('prev-full');
  const previousCards = [...document.querySelectorAll('#mock-dialog-body .mx-card')];
  check(!previousCards.some(c => /CAT Full-Length Original Mock/.test(c.textContent)),
    'CAT practice is not mixed into the real previous-year-paper list');
  const typingFree = ['varc', 'dilr', 'qa'].every(k => window.__orbitMocks.typedMarking(paper, k));
  check(typingFree, 'TITA answers carry no wrong-answer penalty in every section');
} else check(false, 'mock engine booted');
check(errors.length === 0, 'the built page has no jsdom errors', errors.slice(0, 3).join('; '));
dom.window.close();
if (failures.length) {
  // Keep the failed assertions visible in the GitHub check annotation as well
  // as the action log, which makes CI failures diagnosable at the PR surface.
  process.stdout.write('::error title=CAT mock probe failed::' + failures.join('; ') + '\n');
  process.exit(1);
}
console.log('\nCAT Mock 01 probe passed.');

/* Does JIPMAT 2026 (and 2025) actually run as a full-length paper on the site?

   The bank can hold a paper that the shelf never offers, and it can offer one
   whose sections do not add up. This drives the built page the way a student
   does -- open Previous Year, pick Full Length Papers, narrow to JIPMAT, open
   the 2026 card -- and then reads the timer, the section tabs and the counts
   out of the running mock.

   Run: node tools/jipmat2026_probe.js     (jsdom, no browser)              */
const { JSDOM } = require('jsdom');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
let failures = 0;
function ok(label, cond, detail) {
  console.log((cond ? '  ok   ' : '  FAIL ') + label + (detail ? '  -> ' + detail : ''));
  if (!cond) failures++;
}

const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const { VirtualConsole } = require('jsdom');
const vc = new VirtualConsole();
const pageErrors = [];
vc.on('jsdomError', (e) => pageErrors.push(e.message));
const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  pretendToBeVisual: true,
  virtualConsole: vc,
  url: 'https://orbit.test/',
});
const w = dom.window;
// jsdom has no <dialog>; the site opens its catalogue as one.
w.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
w.HTMLDialogElement.prototype.show = function () { this.setAttribute('open', ''); };
w.HTMLDialogElement.prototype.close = function () {
  this.removeAttribute('open');
  this.dispatchEvent(new w.Event('close'));
};
w.Element.prototype.scrollIntoView = function () {};
w.scrollTo = function () {};

setTimeout(() => {
  const doc = w.document;
  const body = doc.body;
  try {
    // The account gate would stop a click on Begin test; a student who is
    // signed in and allowed an attempt is what this stands for.
    if (w.ORBIT_ACCOUNTS) w.ORBIT_ACCOUNTS.allowAttempt = () => true;
    w.__orbitMocks.openCatalogue('prev-full');

    const cards = [...body.querySelectorAll('.mx-card')];
    const titles = cards.map(c => (c.querySelector('h3') || {}).textContent || '');
    ok('the Full Length shelf lists sixteen papers', titles.length === 16, String(titles.length));
    ['JIPMAT 2021', 'JIPMAT 2022', 'JIPMAT 2023', 'JIPMAT 2024', 'JIPMAT 2025',
     'JIPMAT 2026'].forEach(t =>
      ok('the shelf carries ' + t, titles.some(x => x.trim() === t), titles.join(', ')));

    const chip = [...body.querySelectorAll('.mx-stream-tab')].find(b => /^JIPMAT \(/.test(b.textContent.trim()));
    ok('the exam filter counts six JIPMAT papers', /JIPMAT \(6\)/.test(chip ? chip.textContent : ''),
      chip ? chip.textContent : 'no chip');
    if (chip) { chip.click(); }

    const jipmat = [...body.querySelectorAll('.mx-card')]
      .filter(c => /JIPMAT/.test((c.querySelector('h3') || {}).textContent || ''));
    ok('the filter narrows the shelf to JIPMAT only', jipmat.length === 6, String(jipmat.length));

    // Open 2026 the way the card does, then walk into the runner.
    const card = jipmat.find(c => /JIPMAT 2026/.test(c.textContent));
    ok('the 2026 card is on the shelf', !!card);
    const data = w.ORBIT_MOCK_DATA;
    const paper = data.papers.find(p => p.title === 'JIPMAT 2026');
    ok('the bank holds JIPMAT 2026', !!paper);
    if (paper) {
      const ids = paper.sections.flatMap(s => s.questionIds);
      ok('JIPMAT 2026 is a hundred questions', ids.length === 100, String(ids.length));
      ok('in three sections of 33, 33 and 34',
        paper.sections.map(s => s.count).join('/') === '33/33/34',
        paper.sections.map(s => s.count).join('/'));
      ok('with a shared 150-minute timer', paper.durationMin === 150, String(paper.durationMin));
      const voids = ids.filter(id => data.bank[id].void);
      ok('seven questions are shown but not scored', voids.length === 7, voids.join(', '));
      const scored = ids.length - voids.length;
      ok('so 93 questions score out of 372', scored === 93 && scored * 4 === 372,
        scored + ' scored, ' + scored * 4 + ' marks');
      const keyed = ids.filter(id => data.bank[id].answer !== undefined);
      ok('every question carries the paper\'s own key', keyed.length === 100,
        String(keyed.length));
      // Its two exhibits must travel with it: a data question with no table is
      // unanswerable, and the table is the only reason the key can be checked.
      const figured = ids.filter(id => data.bank[id].figures);
      ok('the nine data questions carry their tables', figured.length === 9, figured.join(', '));
      // Nine data questions and six verbal ones stand on material NTA did not
      // print; every one of them says so on itself.
      const said = ids.filter(id => /rebuilt|memory/i.test(data.bank[id].explanation || ''));
      ok('the nine rebuilt data questions and six rebuilt passages say so',
        said.length === 15, said.join(', '));
      const passages = ids.filter(id => (data.bank[id].passage || '').length > 200);
      ok('the two rebuilt passages are printed with the six questions that read them',
        passages.length === 6, passages.join(', '));
      ok('and the 2026 paper names its own voids in its notes',
        (paper.notes || []).join(' ').match(/SEVEN QUESTIONS ARE NOT SCORED/) !== null);
    }

    // Open it the way a student does: the card's own button, then Begin test.
    if (card) (card.querySelector('button') || { click() {} }).click();
    setTimeout(() => {
      const dialog = doc.querySelector('#mock-dialog');
      const instructions = dialog ? dialog.textContent : '';
      ok('the 2026 card opens its own instructions screen', /JIPMAT 2026/.test(instructions));
      ok('the instructions promise 150 minutes for 100 questions',
        /150 minutes/.test(instructions), instructions.slice(0, 80));
      ok('the instructions total the paper at 372 marks, the seven voids excluded',
        /372/.test(instructions), (instructions.match(/\d+\s*of the 100/) || [''])[0]);
      ok('and say, in words, how many questions cannot be scored',
        /7 of the 100 questions/.test(instructions),
        (instructions.match(/\d+ of the 100 questions/) || [''])[0]);
      const begin = [...(dialog ? dialog.querySelectorAll('button') : [])]
        .find(b => /^Begin/i.test(b.textContent.trim()));
      if (begin) begin.click();
      setTimeout(() => {
        const text = body.textContent;
        ok('Begin test starts the runner on a running clock', /Time Left/.test(text),
          (text.match(/Time Left:?\s*\S*/) || [''])[0]);
        ok('and offers the three JIPMAT sections',
          /QA/.test(text) && /LR/.test(text) && /VARC/.test(text));
        ok('the first question of the paper is on screen',
          /divisible by which one/.test(text), text.slice(0, 80));
        ok('the page threw no errors', pageErrors.length === 0, pageErrors.join(' | '));
        console.log(failures ? '\n' + failures + ' CHECK(S) FAILED'
          : '\nALL JIPMAT 2026 PAPER CHECKS PASSED');
        w.close();
        process.exit(failures ? 1 : 0);
      }, 300);
    }, 300);
  } catch (err) {
    console.error('probe threw:', err);
    process.exit(1);
  }
}, 400);

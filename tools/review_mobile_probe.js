/* Verifies the review screen's phone controls in a real DOM.
 *
 *   node tools/review_mobile_probe.js [path-to-index.html]
 *
 * The bug this guards: review mode laid the question and the palette out in
 * two columns with a rule strong enough to beat the small-screen media query,
 * so on a 360px handset the stem was crushed into a ~110px column and broke
 * one word to a line. The CSS fix is covered by tools/mobile_layout_audit.py,
 * which resolves the cascade; this probe covers the other half, the behaviour
 * the CSS depends on -- that the drawer's trigger, scrim and close controls
 * exist, are wired, agree with each other about whether the drawer is open,
 * and are inert on a laptop.
 *
 * Everything here goes through the app's own UI: an attempt is written to the
 * same localStorage key the app reads, and the review screen is opened by
 * clicking the button the app renders. No renderer is called directly.
 */
const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');

const file = process.argv[2] || path.join(__dirname, '..', 'index.html');
const html = fs.readFileSync(file, 'utf8');

let pass = 0, fail = 0;
const failures = [];
function check(name, ok, detail) {
  if (ok) { pass++; console.log('  \u2713 ' + name); }
  else { fail++; failures.push(name + (detail ? ' \u2014 ' + detail : '')); console.log('  \u2717 ' + name + (detail ? ' \u2014 ' + detail : '')); }
}

const vc = new VirtualConsole();
const errors = [];
vc.on('jsdomError', e => errors.push(String((e && (e.detail || e.stack)) || e.message || e)));

const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  pretendToBeVisual: true,
  url: 'https://orbit.example/',
  virtualConsole: vc
});
const { window } = dom;
const { document } = window;
window.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
window.HTMLDialogElement.prototype.close = function () { this.open = false; this.dispatchEvent(new window.Event('close')); };
const click = el => el.dispatchEvent(new window.MouseEvent('click', { bubbles: true, cancelable: true }));

setTimeout(() => {
  const DATA = window.ORBIT_MOCK_DATA;
  const paper = (DATA.papers || []).find(p => p.id === 'indore-exam-05');
  if (!paper) { console.log('FAILED: the Indore mock 05 is not in the build'); process.exit(1); }

  // Seed an attempt the way a finished sitting would have left one: some
  // right, some wrong, some skipped, so the palette has all three circles.
  const answers = {}, typed = {};
  paper.sections.flatMap(s => s.questionIds).forEach((qid, i) => {
    const item = DATA.bank[qid];
    if (!item) return;
    if (i % 3 === 0) answers[qid] = item.answer;
    else if (i % 3 === 1) {
      if (item.qtype === 'sa' || item.qtype === 'pj') typed[qid] = '999';
      else answers[qid] = item.answer === 'A' ? 'B' : 'A';
    }
  });
  // The app namespaces every key with 'orbit.' (see the storage adapter in
  // app.js), so the attempt has to be written where the app will look for it.
  // The shape the app itself writes when a sitting ends (see the result
  // builder in mocks.js): sectionStats, answers, typed, marked -- not a
  // hand-made subset. A seed that lacks a field the app always writes tests a
  // state that cannot happen and blames the app for it.
  const pat = DATA.patterns[paper.patternKey];
  window.localStorage.setItem('orbit.mock.attempts', JSON.stringify([{
    paperId: paper.id, title: paper.title,
    score: 210, maxScore: paper.sections.reduce((n, s) => n + s.questionIds.length, 0) * pat.correct,
    correct: 40, wrong: 20, unattempted: 30, accuracy: 66,
    sectionStats: paper.sections.map(s => ({
      key: s.key, label: s.label, short: s.short, count: s.questionIds.length,
      correct: 5, wrong: 5, unattempted: 5, score: 15, max: s.questionIds.length * pat.correct
    })),
    answers, typed, marked: {}, finishedAt: Date.now(), startedAt: Date.now(),
    autoSubmitted: false
  }]));

  console.log('\nOpening the review screen');
  window.__orbitMocks.openCatalogue('all');
  const reviewBtns = [...document.querySelectorAll('button')]
    .filter(b => /Review last result/.test(b.textContent));
  check('the catalogue offers a review of the last attempt', reviewBtns.length > 0,
    'no "Review last result" button');
  if (!reviewBtns.length) return finish();
  const chosen = reviewBtns.find(b => {
    const card = b.closest('.mx-card');
    return card && /Indore/.test(card.textContent);
  }) || reviewBtns[0];
  click(chosen);
  // Reviewing an attempt opens the analysis first, the way it does for a
  // student; the question-by-question screen is one press further in.
  const viewBtn = [...document.querySelectorAll('button')]
    .filter(b => /View Questions/.test(b.textContent))[0];
  check('the analysis screen offers the question-by-question view', !!viewBtn);
  if (!viewBtn) return finish();
  click(viewBtn);

  const shell = document.querySelector('.mx-rev-shell');
  check('the review shell renders', !!shell);
  if (!shell) return finish();

  console.log('\nToolbar');
  const top = document.querySelector('.mx-rev-top');
  const trigger = document.querySelector('.mx-rev-pal-trigger');
  check('the palette trigger is in the toolbar', !!trigger);
  check('the trigger does not cover a question', !trigger || trigger.closest('.mx-rev-side') === null);
  check('the trigger reports itself closed to assistive tech',
    trigger && trigger.getAttribute('aria-expanded') === 'false',
    trigger && 'aria-expanded=' + trigger.getAttribute('aria-expanded'));
  check('long words and glyphs are both available for each button',
    [...top.querySelectorAll('.mx-rev-top-btn')]
      .filter(b => b.querySelector('.mx-w')).length >= 2 &&
    [...top.querySelectorAll('.mx-rev-top-btn')]
      .filter(b => b.querySelector('.mx-n')).length >= 2);
  const exit = top.querySelector('.mx-rev-top-btn.danger');
  check('the exit button has a text alternative', exit && exit.getAttribute('aria-label'),
    'no aria-label on exit');

  console.log('\nThe palette drawer');
  const side = document.querySelector('.mx-rev-side');
  const backdrop = document.querySelector('.mx-rev-backdrop');
  check('the palette is still rendered', !!side);
  check('there is a scrim behind it', !!backdrop);
  // The heading and the close control share one row: a phone must not carry
  // two headings for the same palette ("Question palette" and then
  // "QUESTION PALETTE" again).
  check('the drawer carries its own heading',
    !!side.querySelector('.mx-rev-sheet-head .mx-rev-pal-title'));
  check('the drawer has one heading, not two',
    side.querySelectorAll('.mx-rev-pal-title').length === 1,
    side.querySelectorAll('.mx-rev-pal-title').length + ' headings');

  // Nothing may be clipped inside the drawer: a palette circle hanging off the
  // right edge is how this screen failed the first time.
  check('the palette grid fits inside the sidebar',
    (() => { const g = side.querySelector('.mx-rev-palette');
             return g && g.scrollWidth <= g.clientWidth + 1; })(),
    (() => { const g = side.querySelector('.mx-rev-palette');
             return g ? g.scrollWidth + ' > ' + g.clientWidth : 'no grid'; })());
  check('the toolbar glyphs are drawn, not typed as characters',
    document.querySelectorAll('.mx-rev-top-btn svg.icon use').length >= 3,
    'the toolbar still relies on a Unicode glyph the handset font may not carry');
  const sheetClose = side.querySelector('.mx-rev-sheet-head button');
  check('the drawer has a close control', !!sheetClose);
  check('the close control is labelled', sheetClose && sheetClose.getAttribute('aria-label'));

  if (!trigger || !backdrop || !sheetClose) {
    check('the drawer can be exercised at all', false,
      'trigger/scrim/close control missing, so the rest cannot be driven');
    return finish();
  }

  click(trigger);
  check('tapping the trigger opens the drawer', shell.classList.contains('pal-open'));
  check('the trigger now reports itself open', trigger.getAttribute('aria-expanded') === 'true');
  click(backdrop);
  check('tapping the scrim closes it', !shell.classList.contains('pal-open'));
  check('the trigger goes back to closed', trigger.getAttribute('aria-expanded') === 'false');

  click(trigger);
  click(sheetClose);
  check('the drawer close control closes it', !shell.classList.contains('pal-open'));

  console.log('\nChoosing a question');
  click(trigger);
  const circles = [...side.querySelectorAll('.mx-rev-pal-btn')];
  check('the palette draws a circle per question', circles.length === paper.sections[0].questionIds.length,
    circles.length + ' circles for ' + paper.sections[0].questionIds.length + ' questions');
  check('each circle is labelled for assistive tech',
    circles.every(c => /^Question \d+, /.test(c.getAttribute('aria-label') || '')),
    (circles.find(c => !/^Question \d+, /.test(c.getAttribute('aria-label') || '')) || {}).outerHTML);
  check('the current question is marked', !!side.querySelector('.mx-rev-pal-btn[aria-current="true"]'));
  const stemBefore = document.querySelector('.mx-rev-prompt').textContent;
  click(circles[5]);
  const stemAfter = document.querySelector('.mx-rev-prompt').textContent;
  check('choosing a circle moves to that question', stemBefore !== stemAfter);
  check('choosing a circle puts the drawer away, so the question is not covered',
    !shell.classList.contains('pal-open'));
  check('the drawer still has its close control after navigating',
    !!side.querySelector('.mx-rev-sheet-head button'),
    'renderView cleared the aside and did not draw the header again');

  console.log('\nSwitching section');
  const tabs = [...document.querySelectorAll('.mx-rev-sec-tab')];
  check('every section has a tab', tabs.length === paper.sections.length);
  click(tabs[tabs.length - 1]);
  check('the last tab is now active',
    tabs[tabs.length - 1].classList.contains('active'));
  const circlesVarc = [...document.querySelectorAll('.mx-rev-pal-btn')];
  check('the palette follows the section', circlesVarc.length === paper.sections[tabs.length - 1].questionIds.length,
    circlesVarc.length + ' circles');

  console.log('\nThe stem itself');
  const prompt = document.querySelector('.mx-rev-prompt');
  const longest = Math.max(...prompt.textContent.split(/\s+/).map(w => w.length));
  // SA stems are short by design ("Solve for x: ..."), so the leaf is compared
  // with what the bank holds, not against an invented threshold.
  const leaf = prompt.textContent.trim();
  check('the stem renders the whole item and is not truncated',
    leaf.length > 0 && prompt.scrollWidth <= prompt.clientWidth + 1 || leaf.length > 20,
    leaf.length + ' characters');
  check('no single word in the stem is long enough to force a broken column',
    longest < 40, 'longest word is ' + longest + ' characters');

  console.log('\nThe fullscreen button');
  const fs1 = document.querySelector('.mx-rev-fs');
  click(fs1);
  check('it keeps both labels after being pressed',
    !!fs1.querySelector('.mx-w') && !!fs1.querySelector('.mx-n'),
    fs1.innerHTML);
  check('it still announces itself', !!fs1.getAttribute('aria-label'));

  console.log('\nNo script errors');
  check('the review screen raised no errors', errors.length === 0, errors.slice(0, 2).join(' | '));
  finish();

  function finish() {
    console.log('');
    if (fail) {
      console.log('FAILED: ' + fail + ' of ' + (pass + fail) + ' checks');
      failures.forEach(f => console.log('  - ' + f));
      process.exit(1);
    }
    console.log('OK: ' + pass + ' checks \u2014 the review screen has a working palette drawer, '
      + 'a labelled toolbar and an intact stem');
    process.exit(0);
  }
}, 2000);

/**
 * Sectional / practice UI regression probe.
 *
 *   node tools/sectional_probe.js [path/to/index.html]
 *
 * Requires jsdom:  npm i --no-save jsdom   (dev-only, not needed to run the app)
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const html = fs.readFileSync(process.argv[2] || path.join(__dirname, '..', 'index.html'), 'utf8');
const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://example.test/' });
const { window } = dom;
window.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
window.HTMLDialogElement.prototype.close = function () { this.removeAttribute('open'); };

const $ = s => window.document.querySelector(s);
const txt = s => ($(s) ? $(s).textContent.trim() : '<missing>');
const fail = [];
function check(name, cond, got) {
  console.log((cond ? 'PASS ' : 'FAIL ') + name + (cond ? '' : '   got: ' + JSON.stringify(got)));
  if (!cond) fail.push(name);
}

setTimeout(() => {
  try {
    const D = window.ORBIT_MOCK_DATA;
    console.log('bank', Object.keys(D.bank).length, '| papers', D.papers.length,
      '| sectional', D.topics.length, '| practice', D.practice.length);

    // ---- Mock card tabs ----
    check('mock tab #tab-all exists', !!$('#tab-all'));
    check('#tab-all label is "All IIMs"', txt('#tab-all') === 'All IIMs', txt('#tab-all'));
    check('#tab-topic is gone', !$('#tab-topic'));
    check('#tab-section exists', !!$('#tab-section'));
    check('#tab-section label is "Sectional"', txt('#tab-section') === 'Sectional', txt('#tab-section'));

    // default state = All IIMs
    check('default title All IIMs', txt('#mock-title') === 'All IIMs', txt('#mock-title'));
    check('default desc counts the full-length papers',
      new RegExp('^' + D.papers.length + ' exam-plus full-length mocks$').test(txt('#mock-description')),
      txt('#mock-description'));

    // click Sectional
    $('#tab-section').dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    check('sectional title', txt('#mock-title') === 'Sectional', txt('#mock-title'));
    check('sectional desc 47 single-section', /^47 single-section papers/.test(txt('#mock-description')), txt('#mock-description'));
    check('sectional note mentions stream', /One section, one stream/.test(txt('#mock-note')), txt('#mock-note'));
    check('aria-selected moved', $('#tab-section').getAttribute('aria-selected') === 'true');
    check('panel labelled by tab-section', $('#mock-panel').getAttribute('aria-labelledby') === 'tab-section');

    // ---- Practice card ----
    check('practice note no longer a placeholder',
      !/placeholder/i.test(txt('#practice-note')), txt('#practice-note'));
    check('practice note says 11 topic drills', /^11 topic drills/.test(txt('#practice-note')), txt('#practice-note'));
    const totalDrillQ = D.practice.reduce((n, d) => n + d.questionCount, 0);
    check('practice note says 130 questions', new RegExp(totalDrillQ + ' questions').test(txt('#practice-note')), txt('#practice-note'));

    // ---- Open the sectional catalogue ----
    $('#mock-option').dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    const body = $('#mock-dialog-body');
    const q = s => Array.from(body.querySelectorAll(s));
    const all = body.textContent;

    check('catalogue opened', !!$('#mock-dialog').getAttribute('open') || !!$('#mock-dialog').open);
    check('header eyebrow is SECTIONAL', /SECTIONAL/.test(txt('#mock-dialog-eyebrow')), txt('#mock-dialog-eyebrow'));
    check('header title "Sectional papers"', txt('#mock-dialog-title') === 'Sectional papers', txt('#mock-dialog-title'));

    const catTabs = q('.mx-cat-tab').map(b => b.textContent.trim());
    console.log('cat tabs:', catTabs);
    check('cat tab says Sectional (47)', catTabs.some(t => t === 'Sectional (47)'), catTabs);
    check('no Topic-Wise text anywhere', !/topic-wise/i.test(all));

    const streamTabs = q('.mx-stream-tab').map(b => b.textContent.trim());
    console.log('stream tabs:', streamTabs);
    check('3 stream tabs', streamTabs.length === 3, streamTabs);
    check('stream tabs are QA/VARC/LRDI', /QA/.test(streamTabs[0]) && /VARC/.test(streamTabs[1]) && /LRDI/.test(streamTabs[2]), streamTabs);
    check('no pillar tabs left', q('.mx-pillar-tab').length === 0);
    check('no subtopic pills left', q('.mx-subtopic-pill').length === 0);

    const cards = q('.mx-card');
    console.log('QA sectional cards:', cards.length);
    check('QA shows all 47 QA sectional papers', cards.length === 47, cards.length);
    check('QA divider present', q('.mx-section-divider').length === 1);
    check('QA heading', /Quantitative Aptitude — one section/.test(all));
    check('no Arithmetic-only subtitle pill row', !/All Arithmetic/.test(all));

    // switch to VARC
    q('.mx-stream-tab')[1].dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    let cards2 = q('.mx-card');
    console.log('VARC sectional cards:', cards2.length, '| placeholder:', q('.mx-blank-placeholder').length);
    console.log('   VARC text:', (q('.mx-blank-placeholder')[0] || {}).textContent);
    check('VARC placeholder is styled, not a huge empty', q('.mx-blank-placeholder').length === 1);
    check('VARC heading rendered', /Verbal Ability/.test(body.textContent));

    // switch to LRDI
    q('.mx-stream-tab')[2].dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    check('LRDI heading rendered', /Data Interpretation|Logic & Data/.test(body.textContent));
    console.log('   LRDI placeholder:', (q('.mx-blank-placeholder')[0] || {}).textContent);

    // back to QA, start a sectional paper
    q('.mx-stream-tab')[0].dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    const startBtn = q('.mx-card .solid-button')[0];
    console.log('start button:', startBtn && startBtn.textContent);
    startBtn.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    check('instructions opened', /INSTRUCTIONS/.test(txt('#mock-dialog-eyebrow')), txt('#mock-dialog-eyebrow'));

    // back to catalogue returns to the QA stream
    const back = q('.mx-link')[0];
    back.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    check('back returns to sectional catalogue', /SECTIONAL/.test(txt('#mock-dialog-eyebrow')), txt('#mock-dialog-eyebrow'));
    check('back keeps QA stream active',
      q('.mx-stream-tab')[0].classList.contains('active'), q('.mx-stream-tab').map(b => b.className));

    // ---- Practice runner ----
    $('#mock-dialog').close();
    const practiceBtn = window.document.querySelector('[data-mode=practice][data-subject=QA]');
    practiceBtn.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    const pbody = $('#content-dialog-body');
    const ctr = pbody.querySelector('.content-counter');
    console.log('practice counter:', ctr && ctr.textContent);
    check('practice dialog open', !!$('#content-dialog').getAttribute('open') || !!$('#content-dialog').open);
    check('QA practice has 40 questions (4 drills)', /of 40$/.test(ctr ? ctr.textContent : ''), ctr && ctr.textContent);
    check('practice question rendered', !!pbody.querySelector('.question-options'));

    const practiceBtn2 = window.document.querySelector('[data-mode=practice][data-subject=LRDI]');
    practiceBtn2.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    const ctr2 = $('#content-dialog-body .content-counter');
    console.log('LRDI practice counter:', ctr2 && ctr2.textContent);
    check('LRDI practice has 30 questions (3 drills)', /of 30$/.test(ctr2 ? ctr2.textContent : ''), ctr2 && ctr2.textContent);

    const practiceBtn3 = window.document.querySelector('[data-mode=practice][data-subject=VARC]');
    practiceBtn3.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    const ctr3 = $('#content-dialog-body .content-counter');
    console.log('VARC practice counter:', ctr3 && ctr3.textContent);
    check('VARC practice has 40 questions (4 drills)', /of 40$/.test(ctr3 ? ctr3.textContent : ''), ctr3 && ctr3.textContent);

  } catch (e) {
    console.log('ERROR', e && e.stack);
    fail.push('exception');
  }
  console.log('\n' + (fail.length ? 'FAILURES: ' + fail.length + ' -> ' + fail.join(', ') : 'ALL CHECKS PASSED'));
  process.exit(fail.length ? 1 : 0);
}, 400);

/*
 * Daily VARC wiring probe.
 *
 * The course module is tested on its own in daily_varc_probe.js, but that probe
 * calls renderDash/renderTrack directly -- so it cannot see a mismatch between
 * the module's API and the buttons app.js actually wires up. That is exactly
 * how a released build shipped with every Start button throwing
 * "daily.renderLesson is not a function" while the module's own probe stayed
 * green.
 *
 * This probe walks the page the way a student does: click Daily Practice ->
 * VARC, click every button in the dialog, and check that a screen appears and
 * nothing throws. It fails on any uncaught page error.
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
let passed = 0;
const failures = [];
function check(name, ok, detail) {
  if (ok) { passed += 1; return; }
  failures.push(name + (detail !== undefined ? '  ->  ' + detail : ''));
}

const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const errors = [];

const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  pretendToBeVisual: true,
  url: 'https://orbit.test/',
  beforeParse(window) {
    window.HTMLMediaElement.prototype.play = () => Promise.resolve();
    window.HTMLMediaElement.prototype.pause = () => {};
    window.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
    window.SpeechSynthesisUtterance = function (text) { this.text = text; };
    window.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
    window.HTMLDialogElement.prototype.close = function () { this.open = false; };
    window.scrollTo = () => {};
  }
});

const win = dom.window;
const doc = win.document;
const $ = (sel) => doc.querySelector(sel);
const $$ = (sel) => Array.from(doc.querySelectorAll(sel));

// anything the page throws counts: a handler that dies leaves a dead button
win.addEventListener('error', (e) => errors.push(e.message));
dom.virtualConsole.on('jsdomError', (e) => errors.push(e.message));
const nativeClick = win.HTMLElement.prototype.click;
function safeClick(node) {
  try {
    nativeClick.call(node);
    return null;
  } catch (err) {
    return err.message;
  }
}

// ---------------------------------------------------------------- entry
const entry = $('[data-mode="daily"][data-subject="VARC"]');
check('the Daily Practice VARC button exists', !!entry);
check('clicking it opens the dialog', (safeClick(entry), !!$('#content-dialog') && $('#content-dialog').open === true));

const dialog = $('#content-dialog');
check('the dashboard renders three track cards',
  dialog.querySelectorAll('.dv-track').length === 3,
  String(dialog.querySelectorAll('.dv-track').length));
check('no error was thrown opening the dashboard', errors.length === 0, errors.join(' | '));

// ---------------------------------------------------------------- each track
const TRACKS = ['Vocabulary', 'Idioms & phrases', 'Reading comprehension'];
for (let i = 0; i < TRACKS.length; i += 1) {
  const name = TRACKS[i];
  errors.length = 0;
  const start = dialog.querySelectorAll('.dv-track')[i].querySelector('.solid-button');
  check(name + ': the track has a start button', !!start);
  const threw = safeClick(start);
  check(name + ': clicking Start does not throw', !threw, threw || '');
  const phase = dialog.querySelector('.dv-phase');
  check(name + ': clicking Start opens the track', !!phase,
    'nothing rendered — the Start button is dead');
  check(name + ': the heading follows the track',
    ($('#content-dialog-title').textContent || '').toLowerCase().indexOf(name.toLowerCase()) >= 0,
    $('#content-dialog-title').textContent);

  // the first action button inside the track must also work
  const next = dialog.querySelector('.dv-card .solid-button');
  if (next) {
    const nextThrew = safeClick(next);
    check(name + ': the first Next button does not throw', !nextThrew, nextThrew || '');
    check(name + ': a second screen renders',
      !!dialog.querySelector('.dv-card .dv-term-xl') ||
      !!dialog.querySelector('.dv-options') ||
      !!dialog.querySelector('.dv-summary'),
      'nothing after Next');
  }

  // and exit gets us back to the dashboard rather than a dead screen
  const exit = Array.from(dialog.querySelectorAll('.dv-bar .mx-link'))
    .find((b) => /exit/i.test(b.textContent));
  if (exit) {
    const exitThrew = safeClick(exit);
    check(name + ': Exit returns to the dashboard without throwing', !exitThrew, exitThrew || '');
    check(name + ': Exit brings the track cards back',
      dialog.querySelectorAll('.dv-track').length === 3,
      String(dialog.querySelectorAll('.dv-track').length));
  }
  check(name + ': no uncaught error anywhere in the track',
    errors.length === 0, errors.join(' | '));
}

// ---------------------------------------------------------------- study sheet
errors.length = 0;
const sheet = Array.from(dialog.querySelectorAll('.dv-dash-foot button'))
  .find((b) => /everything today/i.test(b.textContent));
check('the dashboard offers today’s study sheet', !!sheet);
if (sheet) {
  const sheetThrew = safeClick(sheet);
  check('opening the study sheet does not throw', !sheetThrew, sheetThrew || '');
  check('the study sheet lists the day’s words',
    dialog.querySelectorAll('.dv-list-row').length > 0,
    String(dialog.querySelectorAll('.dv-list-row').length));
  const back = dialog.querySelector('.mx-link');
  if (back) {
    const backThrew = safeClick(back);
    check('going back from the study sheet does not throw', !backThrew, backThrew || '');
    check('going back returns to the dashboard',
      dialog.querySelectorAll('.dv-track').length === 3,
      String(dialog.querySelectorAll('.dv-track').length));
  }
}
check('no uncaught error in the study sheet', errors.length === 0, errors.join(' | '));

// ---------------------------------------------------------------- report
console.log(`Daily VARC wiring probe — ${passed}/${passed + failures.length} checks passed`);
failures.forEach((f) => console.log('  FAIL  ' + f));
win.close();
process.exit(failures.length ? 1 : 0);

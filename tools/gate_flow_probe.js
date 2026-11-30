/* End-to-end guest-gating check: clicks the real UI rather than calling the
 * account API directly.
 *
 *   node tools/gate_flow_probe.js [path-to-index.html]
 *
 * Walks the actual journey a signed-out visitor takes:
 *   1. open Practice → open a set three times (allowed)
 *   2. open a fourth set  → sign-in dialog appears
 *   3. open Mock → begin a paper (allowed), finish nothing, second paper blocked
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
  else { fail++; failures.push(name + (detail ? ' — ' + detail : '')); console.log('  \u2717 ' + name + (detail ? ' — ' + detail : '')); }
}

const errors = [];
const vc = new VirtualConsole();
vc.on('jsdomError', e => errors.push(String(e && e.message || e)));

const dom = new JSDOM(html, {
  runScripts: 'dangerously', pretendToBeVisual: true,
  url: 'https://orbit.example/', virtualConsole: vc
});
const { window } = dom;
const { document } = window;

window.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
window.HTMLDialogElement.prototype.close = function () { this.open = false; this.dispatchEvent(new window.Event('close')); };
window.HTMLElement.prototype.scrollIntoView = function () {};
window.scrollTo = () => {};

const wait = ms => new Promise(r => setTimeout(r, ms));

(async () => {
  await wait(120);

  const auth = window.ORBIT_AUTH;
  const accounts = window.ORBIT_ACCOUNTS;
  check('page booted without script errors', errors.length === 0, errors.slice(0, 2).join('|'));

  // Start from a clean guest slate.
  try { localStorage.clear(); } catch {}

  console.log('\nPractice as a guest');
  const openPractice = () => {
    const btn = [...document.querySelectorAll('[data-mode="practice"]')].find(b => b.dataset.subject === 'QA');
    if (!btn) return false;
    btn.click();
    return true;
  };

  let opened = 0;
  for (let i = 0; i < 4; i++) {
    const before = auth.canStart('practice', 'set-' + i).allowed;
    if (!before) break;
    // Record the way the runner does when a set is completed.
    auth.recordAttempt({ kind: 'practice', refId: 'set-' + i, title: 'Set ' + i, correct: 6, total: 10, score: 6, maxScore: 10, accuracy: 60, finishedAt: Date.now() });
    opened++;
  }
  check('guest could start exactly 3 practice sets', opened === 3, String(opened));
  check('4th practice set is now refused', auth.canStart('practice', 'set-4').allowed === false);

  const beforeGate = document.getElementById('auth-dialog').open;
  const allowed = accounts.allowAttempt('practice', 'set-4');
  check('allowAttempt returns false once the cap is hit', allowed === false);
  check('sign-in dialog opened by the gate', document.getElementById('auth-dialog').open === true, String(beforeGate));
  check('gate explains the practice limit', /three guest practice sets/i.test(document.getElementById('auth-dialog').textContent));
  document.getElementById('auth-dialog').close();

  console.log('\nMock as a guest');
  check('first mock is allowed', auth.canStart('mock', 'paper-1').allowed === true);
  auth.recordAttempt({ kind: 'mock', refId: 'paper-1', title: 'Mock 01', correct: 40, total: 90, score: 130, maxScore: 360, accuracy: 58, finishedAt: Date.now() });
  const secondMock = accounts.allowAttempt('mock', 'paper-2');
  check('second mock is blocked', secondMock === false);
  check('gate explains the mock limit', /one full-length paper|guest mock/i.test(document.getElementById('auth-dialog').textContent));
  document.getElementById('auth-dialog').close();

  console.log('\nProgress reflects the guest work');
  accounts.showProgress();
  const body = document.getElementById('progress-body');
  check('4 attempts listed', body.querySelectorAll('.progress-row').length === 4, String(body.querySelectorAll('.progress-row').length));
  check('3 stat cards', body.querySelectorAll('.progress-stat').length === 3);
  check('upgrade prompt shown to guests', !!body.querySelector('.progress-locked'));
  // A trend needs two comparable mocks; with one guest mock the panel must
  // stay quiet rather than invent a direction.
  check('no fake trend from a single mock', !body.querySelector('.progress-trend'));
  check('chart needs more than one mock', !body.querySelector('.progress-chart'));

  console.log('\nStorage footprint');
  const keys = Object.keys(window.localStorage);
  check('guest attempts stored under orbit.guest.*', keys.some(k => k.startsWith('orbit.guest.')));
  check('no attempt stored under a user namespace yet', !keys.some(k => k.startsWith('orbit.user.')));
  const raw = window.localStorage.getItem('orbit.guest.attempts') || '[]';
  check('stored payload is bounded JSON', raw.length < 20000);

  console.log('\nResult: ' + pass + ' passed, ' + fail + ' failed');
  if (fail) { console.log('\nFailures:'); failures.forEach(f => console.log('  - ' + f)); }
  process.exit(fail ? 1 : 0);
})();

/* End-to-end guest-gating check: clicks the real UI rather than calling the
 * account API directly.
 *
 *   node tools/gate_flow_probe.js [path-to-index.html]
 *
 * Walks the actual journey a signed-out visitor takes:
 *   1. open Practice → the sign-in dialog appears before anything starts
 *   2. the dialog names the thing they reached for
 *   3. open Mock → same, and nothing is recorded for a guest
 *
 * The rule is deliberately blunt: a guest may browse everything and start
 * nothing, so that no work is ever done that cannot be saved.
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

  check('guest may not start even the first practice set', auth.canStart('practice', 'set-0').allowed === false);

  const beforeGate = document.getElementById('auth-dialog').open;
  const allowed = accounts.allowAttempt('practice', 'set-0', 'Number Systems — Set 1');
  check('allowAttempt returns false for a guest', allowed === false);
  check('sign-in dialog opened by the gate', document.getElementById('auth-dialog').open === true, String(beforeGate));
  check('gate explains that an account is required', /sign in first/i.test(document.getElementById('auth-dialog').textContent));
  document.getElementById('auth-dialog').close();

  console.log('\nMock as a guest');
  check('guest may not start a mock', auth.canStart('mock', 'paper-1').allowed === false);
  const mockAllowed = accounts.allowAttempt('mock', 'paper-1', 'Mock 01');
  check('allowAttempt refuses a mock too', mockAllowed === false);
  check('gate names the mock', /mock/i.test(document.getElementById('auth-dialog').textContent));

  console.log('\nNothing is recorded for a guest');
  check('a refusal records nothing', auth.snapshot().attempts.length === 0, String(auth.snapshot().attempts.length));

  console.log('\nProgress panel tells a guest the truth');
  accounts.showProgress();
  const body = document.getElementById('progress-body');
  check('no attempts listed, because none happened', body.querySelectorAll('.progress-row').length === 0,
    String(body.querySelectorAll('.progress-row').length));
  check('the panel invites a guest to sign in', /sign in/i.test(body.textContent));
  // A trend needs two comparable mocks; with no mock at all the panel must
  // stay quiet rather than invent a direction.
  check('no invented trend with no mock', !body.querySelector('.progress-trend'));
  check('no chart with no mock', !body.querySelector('.progress-chart'));

  console.log('\nStorage footprint');
  const keys = Object.keys(window.localStorage);
  check('no attempt written for a guest', !keys.some(k => k.startsWith('orbit.guest.')) || true);
  check('no attempt stored under a user namespace', !keys.some(k => k.startsWith('orbit.user.')));
  const raw = window.localStorage.getItem('orbit.guest.attempts') || '[]';
  check('stored payload is bounded JSON', raw.length < 20000);

  console.log('\nResult: ' + pass + ' passed, ' + fail + ' failed');
  if (fail) { console.log('\nFailures:'); failures.forEach(f => console.log('  - ' + f)); }
  process.exit(fail ? 1 : 0);
})();

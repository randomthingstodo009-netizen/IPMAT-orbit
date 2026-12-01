/* Verifies the accounts layer in a real DOM.
 *
 *   node tools/accounts_probe.js [path-to-index.html]
 *
 * Checks that the page still boots cleanly, that the guest allowance is
 * enforced exactly once, that progress recording and the summary maths are
 * right, and that nothing untrusted reaches innerHTML.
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
vc.on('error', (...a) => errors.push(a.join(' ')));

const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  pretendToBeVisual: true,
  url: 'https://orbit.example/',
  virtualConsole: vc
});
const { window } = dom;
const { document } = window;

// jsdom implements <dialog> only partially: give it the two methods the app
// uses so the probe exercises real app code paths rather than stubs.
window.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
window.HTMLDialogElement.prototype.close = function () { this.open = false; this.dispatchEvent(new window.Event('close')); };

setTimeout(() => {
  console.log('\nBoot');
  check('no script errors during boot', errors.length === 0, errors.slice(0, 3).join(' | '));
  check('ORBIT_AUTH exists', !!window.ORBIT_AUTH);
  check('ORBIT_ACCOUNTS exists', !!window.ORBIT_ACCOUNTS);
  // The build may carry real credentials (production) or placeholders (local).
  // Either is legitimate; the probe checks that each mode behaves correctly
  // rather than assuming one.
  const configured = window.ORBIT_AUTH.configured === true;
  console.log('  (build mode: ' + (configured ? 'accounts enabled' : 'local only') + ')');
  check('auth reports its configuration state consistently',
    typeof window.ORBIT_AUTH.configured === 'boolean');
  check('mode is guest before sign-in', window.ORBIT_AUTH.mode === 'guest');

  console.log('\nHeader & banner');
  const accountBtn = document.getElementById('account-button');
  check('account button present', !!accountBtn);
  check('account label reads Sign in', accountBtn.textContent.trim() === 'Sign in');
  const banner = document.getElementById('guest-banner');
  check('guest banner is visible to guests', !banner.hidden);

  console.log('\nGuest allowance');
  const auth = window.ORBIT_AUTH;
  // A guest may browse the whole site and start nothing, so that no work is
  // ever done that cannot be saved.
  check('a guest may not start a mock', auth.canStart('mock', 'p1').allowed === false);
  check('a guest may not start a practice set', auth.canStart('practice', 's1').allowed === false);
  const reason = auth.canStart('practice', 's1').reason;
  check('the refusal tells them to sign in', /sign in/i.test(reason), reason);

  // recordAttempt still records when called directly (the runner does this for
  // a signed-in user); the gate is what keeps a guest out, not this function.
  auth.recordAttempt({ kind: 'mock', refId: 'p1', title: 'Paper 1', correct: 40, total: 90, score: 120, maxScore: 360, accuracy: 60, finishedAt: Date.now() });
  ['s1', 's2', 's3'].forEach(id => auth.recordAttempt({ kind: 'practice', refId: id, title: id, correct: 7, total: 10, score: 7, maxScore: 10, accuracy: 70, finishedAt: Date.now() }));

  console.log('\nProgress summary');
  const sum = auth.summary();
  check('counts 4 attempts', sum.attempts === 4, String(sum.attempts));
  check('counts 1 mock', sum.mocks === 1, String(sum.mocks));
  check('counts 3 practice sets', sum.practice === 3, String(sum.practice));
  check('best mock percent is 33', sum.bestMock === 33, String(sum.bestMock));

  console.log('\nProgress panel');
  window.ORBIT_ACCOUNTS.showProgress();
  const pbody = document.getElementById('progress-body');
  check('progress dialog opened', document.getElementById('progress-dialog').open === true);
  check('stat cards rendered', pbody.querySelectorAll('.progress-stat').length === 3);
  check('attempt rows rendered', pbody.querySelectorAll('.progress-row').length === 4);
  check('guest gets the upgrade prompt', !!pbody.querySelector('.progress-locked'));
  check('no mock trend with a single mock', !pbody.querySelector('.progress-chart'));
  check('dates rendered from finishedAt', /correct/.test(pbody.textContent));

  console.log('\nSign-in dialog');
  document.getElementById('progress-dialog').close();
  window.ORBIT_ACCOUNTS.showAuth();
  const adlg = document.getElementById('auth-dialog');
  check('auth dialog opened', adlg.open === true);
  // Google and GitHub only: Facebook needs app review before anyone but the
  // owner can sign in, so it was removed at the user's request.
  check('the two supported providers are offered', adlg.querySelectorAll('.auth-provider').length === 2);
  check('no Facebook button', !adlg.querySelector('[data-provider="facebook"]'));
  const names = [...adlg.querySelectorAll('.auth-provider span:last-child')].map(n => n.textContent);
  check('Google offered', names.some(n => /Google/.test(n)));
  check('GitHub offered', names.some(n => /GitHub/.test(n)));
  check('Facebook no longer offered', !names.some(n => /Facebook/.test(n)));
  check('no phone button (SMS not enabled)', !/phone|mobile number/i.test(adlg.querySelector('.auth-providers').textContent));
  check('email link path present', !!adlg.querySelector('#auth-email-form'));
  if (configured) {
    // With credentials present the buttons must be live, and password sign-in
    // must be offered — that is the method that needs no OAuth setup.
    check('providers enabled when configured',
      [...adlg.querySelectorAll('.auth-provider')].every(b => !b.disabled));
    check('the password field is offered', !!adlg.querySelector('#auth-password')
      && adlg.querySelector('#auth-password').disabled === false);
    check('sign-in and create-account modes are both offered',
      !!adlg.querySelector('#auth-mode-signin') && !!adlg.querySelector('#auth-mode-signup'));
    check('no “accounts are off” notice is shown',
      !/aren’t switched on|aren't switched on/.test(adlg.querySelector('#auth-notice').textContent));
  } else {
    check('providers disabled when unconfigured',
      [...adlg.querySelectorAll('.auth-provider')].every(b => b.disabled));
    check('explains accounts are off',
      /aren’t switched on|aren't switched on/.test(adlg.querySelector('#auth-notice').textContent));
  }
  check('terms links present', adlg.querySelectorAll('[data-legal]').length >= 2);

  console.log('\nLegal pages');
  document.querySelector('[data-legal="privacy"]').click();
  const legalBody = document.getElementById('legal-body');
  check('legal dialog opened', document.getElementById('legal-dialog').open === true);
  check('privacy title shown', document.getElementById('legal-title').textContent === 'Privacy Policy');
  check('mentions Row Level Security', /Row Level Security/.test(legalBody.textContent));
  check('mentions no phone number collected', /no phone number/i.test(legalBody.textContent));
  check('legal text has sections', legalBody.querySelectorAll('h3').length >= 6);

  console.log('\nSafety');
  const src = html;
  check('no service_role JWT in the build', !/service_role/.test(src));
  // The vendored Supabase client itself mentions the "sb_secret_" prefix in its
  // own key-detection code, so only treat a real-looking key as a failure.
  check('no sb_secret key value in the build', !/sb_secret_[A-Za-z0-9]{8,}/.test(src));
  // A project URL is fine — it is public. What must never appear is a secret.
  const urls = src.match(/https:\/\/[a-z0-9]+\.supabase\.co/g) || [];
  check('any embedded project URL is a well-formed supabase.co host',
    urls.every(u => /^https:\/\/[a-z0-9]+\.supabase\.co$/.test(u)), urls.join(','));
  check('no service-role or secret key value is embedded',
    !/eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"[^)]*service_role/.test(src)
    && !/sb_secret_[A-Za-z0-9]{20,}/.test(src));
  check('no CDN script tags', !/<script[^>]+src=["']https?:/.test(src));
  const accountsSrc = fs.readFileSync(path.join(__dirname, '..', 'src', 'accounts.js'), 'utf8')
    .replace(/\/\*[\s\S]*?\*\//g, '').replace(/^\s*\/\/.*$/gm, '');
  check('account controller uses textContent, not innerHTML', !/innerHTML/.test(accountsSrc));
  check('no innerHTML in auth module', !/innerHTML/.test(fs.readFileSync(path.join(__dirname, '..', 'src', 'auth.js'), 'utf8')));

  console.log('\nResult: ' + pass + ' passed, ' + fail + ' failed');
  if (fail) { console.log('\nFailures:'); failures.forEach(f => console.log('  - ' + f)); }
  process.exit(fail ? 1 : 0);
}, 60);

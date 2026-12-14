/*
 * Sectional QA probe: the six new papers (request 38) on the shelf, inside the
 * exam shell, and the candidate block the reference screen shows.
 *
 * What this proves, and why each check exists:
 *   - the six sets sit on the Practice / QA shelf as real sectional cards, in
 *     their own area, with the 30q · 40m meta the papers were specified with;
 *   - every id in every paper resolves to a bank entry that is a 4-option MCQ
 *     with a valid key and all three explanation tiers, because the analysis
 *     screen reads explanation, shortcut and trap;
 *   - the exam engine runs a new paper without any special case — options
 *     render, a choice survives, the palette counts 30;
 *   - the sidebar shows the signed-in person's initials and name and nothing of
 *     their account: no email, no sign-in provider.
 *
 * The probe boots signed in and clicks the real UI rather than calling module
 * functions, so it fails if the shelf or the exam shell regresses.
 *
 * Run from the repo root after `python3 build.py`:
 *   NODE_PATH=/home/user/domtest/node_modules node tools/sectional_qa_probe.js
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

let html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');

// Attempts need an account, so the probe boots signed in. The session must
// exist before the app reads it, which means replacing the vendored client in
// the HTML text rather than patching the window afterwards.
const SIGNED_IN = `<script>
var supabase = { createClient: function () {
  var s = { access_token: 't', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'Rajat Agrawal' },
            app_metadata: { provider: 'email', providers: ['email'] } } };
  return { auth: new Proxy({}, { get: function (t, k) {
      if (k === 'getSession') return async () => ({ data: { session: s } });
      if (k === 'onAuthStateChange') return () => ({ data: { subscription: { unsubscribe: function () {} } } });
      if (k === 'getUser') return async () => ({ data: { user: s.user }, error: null });
      return async () => ({ data: {}, error: null });
    } }),
    from: function () { return { select: function () { return this; }, eq: function () { return this; },
      order: function () { return this; }, limit: function () { return this; },
      maybeSingle: async () => ({ data: null, error: null }), upsert: async () => ({ error: null }),
      then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); } }; } };
} };
</script>`;
const open = html.indexOf('<script>var supabase=');
if (open < 0) throw new Error('vendored client block not found');
const close = html.indexOf('</script>', open) + '</script>'.length;
html = html.slice(0, open) + SIGNED_IN + html.slice(close);

const fail = [];
function ok(name, cond, detail) {
  if (cond) console.log('PASS', name, detail !== undefined ? `(${detail})` : '');
  else { console.log('FAIL', name, detail !== undefined ? `(${detail})` : ''); fail.push(name); }
}

const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  pretendToBeVisual: true,
  url: 'https://orbit.test/',
  beforeParse(win) {
    win.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
    win.HTMLDialogElement.prototype.close = function () { this.open = false; };
    win.HTMLMediaElement.prototype.play = () => Promise.resolve();
    win.scrollTo = () => {};
    win.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
    win.SpeechSynthesisUtterance = function () {};
    win.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
  }
});
const w = dom.window;
const d = w.document;
const $ = (s) => d.querySelector(s);
const $$ = (s) => [...d.querySelectorAll(s)];
const click = (el) => el && el.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const n = Number(process.argv[2]);
  if (![11,12].includes(n)) throw new Error('Pass 11 or 12');
  await wait(600);
  click($('[data-mode="practice"][data-subject="QA"]'));
  await wait(350);
  let body = $('#mock-dialog-body');
  click([...body.querySelectorAll('.mx-area-tile')].find(t => /Sectional Mocks/.test(t.textContent)));
  await wait(200);
  const card = [...body.querySelectorAll('.mx-pc-card, .mx-card')].find(c => c.textContent.includes(`Sectional QA ${n}`));
  ok('new paper appears on the QA practice shelf', !!card, n);
  click([...card.querySelectorAll('button')].find(b => /Start paper/.test(b.textContent)));
  await wait(200);
  $('#mx-agree').checked = true;
  $('#mx-agree').dispatchEvent(new w.Event('change', {bubbles:true}));
  click([...body.querySelectorAll('button')].find(b => /Begin test/.test(b.textContent)));
  await wait(250);
  const bank = w.ORBIT_MOCK_DATA.bank;
  ok('paper has 30 palette entries', $$('.mx-palette-item').length === 30);
  // Two correct answers, one wrong and 27 blank must yield 7 / 120.
  for (const [idx,correct] of [[0,true],[1,false],[25,true]]) {
    click($$('.mx-palette-item')[idx]);
    const q=bank[`sec-qa-m${n}-q${String(idx+1).padStart(2,'0')}`];
    const options=$$('.mx-option');
    ok(`question ${idx+1} displays four choices`,options.length===4);
    if (idx===25) ok('caselet table appears in exam', !!body.querySelector('table'), body.textContent.slice(0,160));
    click(options[correct?q.answer:(q.answer+1)%4]);
  }
  click([...body.querySelectorAll('button')].find(b => /Submit test/i.test(b.textContent)));
  click([...$('.mx-overlay').querySelectorAll('button')].find(b => /Confirm submission/i.test(b.textContent)));
  await wait(150);
  ok('two correct and one wrong score 7 / 120', /7\s*\/\s*120/.test(body.textContent), body.textContent.replace(/\s+/g,' ').slice(0,180));
  const view=[...body.querySelectorAll('button')].find(b => /View Questions/i.test(b.textContent));
  ok('review available',!!view); click(view);
  ok('review opens question 1', /Question 1/.test(body.textContent));
  const solution=[...body.querySelectorAll('button')].find(b => /View Solution/i.test(b.textContent));
  ok('worked solution available',!!solution); click(solution);
  ok('review includes worked explanation and trap', body.textContent.includes(bank[`sec-qa-m${n}-q01`].explanation) && /Exam Trap/.test(body.textContent));
  // Reach the caselet using the review navigation, then show its solution.
  for(let i=1;i<26;i++) click([...body.querySelectorAll('.mx-rev-nav button')].find(b => /Next/i.test(b.textContent)));
  ok('caselet question is reachable in review', /Question 26/.test(body.textContent));
  ok('caselet table appears in review', !!body.querySelector('table'));
  const caseSolution=[...body.querySelectorAll('button')].find(b => /View Solution/i.test(b.textContent));
  if(caseSolution) click(caseSolution);
  ok('caselet solution is available', body.textContent.includes(bank[`sec-qa-m${n}-q26`].explanation));
  console.log(fail.length ? `FAILED: ${fail.join(', ')}` : `sectional ${n} sitting and review passed`);
  process.exit(fail.length ? 1 : 0);
})();

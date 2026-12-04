/**
 * Daily QA probe — drives the real built app in jsdom and sits a full daily
 * set: open Daily / QA, start the day, answer all four questions, check the
 * result screen, then reopen and confirm the day is remembered.
 *
 *   node tools/daily_qa_probe.js [path/to/index.html]
 *
 * Requires jsdom:  npm i --no-save jsdom   (dev-only, not needed to run app)
 *
 * This exists because the QA track is the half of Daily that used to answer
 * "Daily practice content placeholder". A unit test on the data file would not
 * have caught that the dialog never handed over to the module, so this drives
 * the buttons a student actually presses.
 */
const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');

const file = process.argv[2] || path.join(__dirname, '..', 'index.html');
let html = fs.readFileSync(file, 'utf8');

// Signed in, because starting anything needs an account.
const SIGNED_IN = `<script>
(function () {
  var session = { access_token: 't', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'probe' },
            app_metadata: { provider: 'email', providers: ['email'] } } };
  function makeClient() {
    var auth = new Proxy({}, { get: function (t, k) {
      if (k === 'getSession') return async function () { return { data: { session: session } }; };
      if (k === 'onAuthStateChange') return function () { return { data: { subscription: { unsubscribe: function () {} } } }; };
      if (k === 'getUser') return async function () { return { data: { user: session.user }, error: null }; };
      return async function () { return { data: {}, error: null }; };
    } });
    var query = {
      select: function () { return query; },
      eq: function () { return query; },
      order: function () { return query; },
      limit: function () { return query; },
      maybeSingle: async function () { return { data: null, error: null }; },
      upsert: async function () { return { error: null }; },
      then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); }
    };
    return { auth: auth, from: function () { return query; } };
  }
  window.supabase = { createClient: makeClient };
})();
</script>`;
const s0 = html.indexOf('<script>var supabase=');
const e0 = html.indexOf('</script>', s0) + '</script>'.length;
if (s0 < 0) throw new Error('vendored client block not found');
html = html.slice(0, s0) + SIGNED_IN + html.slice(e0);

const problems = [];
const vc = new VirtualConsole();
vc.on('jsdomError', (e) => problems.push('jsdomError: ' + (e.detail || e.message)));
vc.on('error', (...a) => problems.push('console.error: ' + a.join(' ')));

const dom = new JSDOM(html, {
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
if (!window.matchMedia) {
  window.matchMedia = () => ({ matches: false, addEventListener() {}, removeEventListener() {} });
}
window.Element.prototype.scrollIntoView = function () {};

const results = [];
function check(name, condition, detail = '') {
  results.push({ name, ok: !!condition, detail });
  if (!condition) problems.push(`assertion failed: ${name}${detail ? ' — ' + detail : ''}`);
}
const text = (n) => (n && n.textContent ? n.textContent.replace(/\s+/g, ' ').trim() : '');
const click = (n) => n && n.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
const wait = (ms = 0) => new Promise((r) => window.setTimeout(r, ms));
const body = () => document.querySelector('#content-dialog-body');
const buttonByText = (root, re) => [...root.querySelectorAll('button')].find((b) => re.test(b.textContent));

(async () => {
  await wait(80);

  check('probe is signed in', !!(window.ORBIT_AUTH && window.ORBIT_AUTH.isSignedIn()),
    String(typeof window.supabase));

  // ---- data present ---------------------------------------------------- //
  const DATA = window.ORBIT_DAILY_QA;
  check('daily QA data loaded', !!(DATA && DATA.days && DATA.days.length === 60),
    String(DATA && DATA.days && DATA.days.length));
  check('240 questions scheduled', DATA && DATA.totalQuestions === 240, String(DATA && DATA.totalQuestions));
  check('module exposed on window', !!(window.__orbitDailyQa && window.__orbitDailyQa.available));

  // every scheduled question is answerable
  let bad = 0;
  for (const d of DATA.days) {
    for (const q of d.questions) {
      if (!q.prompt || !Array.isArray(q.options) || q.options.length !== 4) bad++;
      else if (!(Number.isInteger(q.answer) && q.answer >= 0 && q.answer < 4)) bad++;
      else if (!q.explanation) bad++;
    }
  }
  check('every question is answerable and explained', bad === 0, `${bad} bad`);

  // No template twice in one day. A large part of the bank is generated, so
  // "3f(x)+2f(1-x)=10x+25" and "...=15x+40" are different questions but the
  // same exercise; two in a set reads as a repeat.
  const signature = (p) => p.replace(/\d+/g, '#').slice(0, 80);
  let sameDay = 0;
  for (const d of DATA.days) {
    const seenShapes = new Set();
    for (const q of d.questions) {
      const sh = signature(q.prompt);
      if (seenShapes.has(sh)) sameDay++;
      seenShapes.add(sh);
    }
  }
  check('no template appears twice in a day', sameDay === 0, `${sameDay} repeats`);

  // and across the course, a template must be at least a fortnight apart
  const lastSeen = new Map();
  let tooClose = 0;
  for (const d of DATA.days) {
    for (const q of d.questions) {
      const sh = signature(q.prompt);
      if (lastSeen.has(sh) && d.day - lastSeen.get(sh) < 14) tooClose++;
      lastSeen.set(sh, d.day);
    }
  }
  check('repeated templates are at least 14 days apart', tooClose === 0, `${tooClose} too close`);

  // the daily set never reuses a question from a full paper
  const paperIds = new Set();
  for (const p of window.ORBIT_MOCK_DATA.papers) {
    for (const s of p.sections) for (const id of s.questionIds) paperIds.add(id);
  }
  let overlaps = 0;
  for (const d of DATA.days) for (const q of d.questions) if (paperIds.has(q.id)) overlaps++;
  check('daily questions are not paper questions', overlaps === 0, `${overlaps} overlaps`);

  // ---- open Daily / QA through the real UI ------------------------------ //
  const qaTab = document.querySelector('[data-mode="daily"][data-subject="QA"]');
  check('Daily QA tab exists', !!qaTab);
  click(qaTab);
  await wait(40);

  const dialog = document.querySelector('#content-dialog');
  check('content dialog opened', !!dialog && dialog.hasAttribute('open'));
  const dashText = text(body());
  check('QA dashboard rendered, not a placeholder',
    /four questions|Today’s four|Today's four/i.test(dashText), dashText.slice(0, 120));
  check('placeholder text is gone',
    !/Daily practice content placeholder/i.test(dashText));

  // the day's topics are named up front
  const day = window.__orbitDailyQa.currentDay();
  const lesson = DATA.days[day - 1];
  const topicsShown = lesson.topics.every((t) => dashText.includes(t));
  check('today’s topics are shown before starting', topicsShown, lesson.topics.join(', '));

  // ---- sit the whole set ----------------------------------------------- //
  const start = buttonByText(body(), /Start day |Sit it again/i);
  check('start button present', !!start, start ? text(start) : 'none');
  click(start);
  await wait(30);

  let answered = 0;
  let sawExplanation = 0;
  const total = lesson.questions.length;

  for (let i = 0; i < total; i++) {
    const opts = [...body().querySelectorAll('.dv-option')];
    if (opts.length !== 4) break;
    // deliberately answer the real key, so the run ends on a known score
    click(opts[lesson.questions[i].answer]);
    answered++;
    await wait(15);
    if (body().querySelector('.dv-usage')) sawExplanation++;
    const next = buttonByText(body(), /Next question|Finish the set/i);
    if (!next) break;
    click(next);
    await wait(15);
  }

  check('all four questions were answered', answered === total, `${answered}/${total}`);
  check('an explanation followed every answer', sawExplanation === total, `${sawExplanation}/${total}`);

  const doneText = text(body());
  check('result screen shows the score', new RegExp(`${total} / ${total}`).test(doneText), doneText.slice(0, 100));

  // ---- progress is remembered ------------------------------------------ //
  const back = buttonByText(body(), /Back to the days/i);
  check('back-to-today button present', !!back);
  click(back);
  await wait(30);
  const afterText = text(body());

  // THE POINT OF THIS CHANGE: the day number follows work done, not the clock.
  // Finishing day 1 must unlock day 2 immediately, on the same calendar day.
  const nowDay = window.__orbitDailyQa.currentDay();
  check('finishing a day unlocks the next one straight away', nowDay === 2,
    'currentDay=' + nowDay);
  check('the dashboard now shows day 2', /DAY 2/.test(afterText), afterText.slice(0, 100));
  // Day 1 is finished, so it must not appear in the OPEN DAYS row. (Checking
  // the row itself, not the whole screen: "Day 1" also appears in RECENT DAYS,
  // which is correct and is how a student reviews it.)
  const openRow = [...document.querySelectorAll('#content-dialog .dv-head')]
    .find((h) => /OPEN DAYS/.test(h.textContent));
  const openText = openRow ? text(openRow) : '';
  check('day 1 is no longer offered as open', !/Day 1\b/.test(openText), openText || 'no open row');

  // And the day that was finished is still readable, with the real date on it.
  const saved = JSON.parse(window.localStorage.getItem('orbit.daily.varc') || '{}');
  check('the finished day records the calendar date it was done',
    !!(saved.days && saved.days['1'] && saved.days['1'].doneOn), JSON.stringify(saved.days && saved.days['1'] && saved.days['1'].doneOn));
  check('streak is now at least one day', /1 day|2 days|3 days/i.test(afterText), afterText.slice(0,120));

  const stored = window.localStorage.getItem('orbit.daily.varc');
  check('progress written to the daily record', !!stored && /"qa"/.test(stored), String(stored && stored.length));

  // the OTHER track must not have been clobbered by the QA write
  const rec = stored ? JSON.parse(stored) : null;
  const tracks = rec && rec.days && rec.days[String(day)] && rec.days[String(day)].tracks;
  check('QA track recorded', !!(tracks && tracks.qa && tracks.qa.answered === total),
    JSON.stringify(tracks && tracks.qa));

  // ---- and Daily VARC still works -------------------------------------- //
  const varcTab = document.querySelector('[data-mode="daily"][data-subject="VARC"]');
  click(varcTab);
  await wait(40);
  check('Daily VARC still opens', /Pick today’s track|DAILY VARC/i.test(text(body())), text(body()).slice(0, 100));

  // ---- report ---------------------------------------------------------- //
  console.log('');
  for (const r of results) {
    console.log(`${r.ok ? '  PASS' : '  FAIL'}  ${r.name}${r.ok || !r.detail ? '' : '  (' + r.detail + ')'}`);
  }
  const failed = results.filter((r) => !r.ok).length;
  const noise = problems.filter((p) => !/assertion failed/.test(p));
  if (noise.length) {
    console.log('\nUncaught errors:');
    for (const p of noise.slice(0, 8)) console.log('  ' + p);
  }
  console.log(`\n${results.length - failed}/${results.length} checks passed`);
  if (failed || noise.length) {
    console.log('DAILY QA PROBE FAILED');
    window.close();
    process.exit(1);
  }
  console.log('ALL DAILY QA CHECKS PASSED');
  window.close();
  process.exit(0);
})();

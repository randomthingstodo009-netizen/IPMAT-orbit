/**
 * Daily pacing probe — proves the day number follows work done, not the clock.
 *
 *   node tools/daily_pacing_probe.js [path/to/index.html]
 *
 * The rule this guards: a student sitting on one calendar day, finishing days
 * 1, 2 and 3 back to back, must be offered day 4 — not day 1 again. And a
 * student who finishes nothing must still be on day 1 tomorrow.
 *
 * Both tracks are checked, because they share the day number and the record.
 */
const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');

const file = process.argv[2] || path.join(__dirname, '..', 'index.html');
let html = fs.readFileSync(file, 'utf8');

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
      select: function () { return query; }, eq: function () { return query; },
      order: function () { return query; }, limit: function () { return query; },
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

const results = [];
function check(name, condition, detail = '') {
  results.push({ name, ok: !!condition, detail });
}
const text = (n) => (n && n.textContent ? n.textContent.replace(/\s+/g, ' ').trim() : '');
const wait = (ms = 0) => new Promise((r) => setTimeout(r, ms));

function boot(seed) {
  const vc = new VirtualConsole();
  const problems = [];
  vc.on('jsdomError', (e) => problems.push(String(e.message).slice(0, 120)));
  const dom = new JSDOM(html, {
    runScripts: 'dangerously',
    url: 'https://orbit.test/',
    pretendToBeVisual: true,
    virtualConsole: vc,
    beforeParse(w) {
      if (seed) { try { w.localStorage.setItem('orbit.daily.varc', JSON.stringify(seed)); } catch (e) {} }
    },
  });
  const { window } = dom;
  window.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
  window.HTMLDialogElement.prototype.show = function () { this.setAttribute('open', ''); };
  window.HTMLDialogElement.prototype.close = function () {
    this.removeAttribute('open'); this.dispatchEvent(new window.Event('close'));
  };
  if (!window.matchMedia) window.matchMedia = () => ({ matches: false, addEventListener() {}, removeEventListener() {} });
  window.Element.prototype.setAttribute || 0;
  window.Element.prototype.scrollIntoView = function () {};
  return { window, problems };
}

function record(doneDays, track) {
  const days = {};
  doneDays.forEach((d) => {
    days[String(d)] = {
      tracks: { [track]: { answered: 4, correct: 3, wrong: [] } },
      doneOn: '2026-12-01',
    };
  });
  return { startedOn: '2026-12-01', days };
}

(async () => {
  // ---------- 1. nothing done: still day 1, however long it has been ----------
  {
    // startedOn is deliberately far in the past. Under the old calendar rule
    // this would be day 40; it must still be day 1.
    const { window } = boot({ startedOn: '2020-01-01', days: {} });
    await wait(150);
    const qa = window.__orbitDailyQa;
    const varc = window.__orbitDaily;
    check('a stale start date does not advance QA', qa.currentDay() === 1, 'day=' + qa.currentDay());
    check('a stale start date does not advance VARC', varc.currentDay() === 1, 'day=' + varc.currentDay());
    check('no work means no streak', qa.streak() === 0, 'streak=' + qa.streak());
    window.close();
  }

  // ---------- 2. work done unlocks the next day, same calendar day ----------
  {
    const { window } = boot(record([1], 'qa'));
    await wait(150);
    check('finishing day 1 puts QA on day 2', window.__orbitDailyQa.currentDay() === 2,
      'day=' + window.__orbitDailyQa.currentDay());
    check('the streak counts the finished day', window.__orbitDailyQa.streak() === 1,
      'streak=' + window.__orbitDailyQa.streak());
    window.close();
  }

  // ---------- 3. three finished days, all on one calendar day ----------
  {
    const { window } = boot(record([1, 2, 3], 'qa'));
    await wait(150);
    const qa = window.__orbitDailyQa;
    check('three finished days put QA on day 4', qa.currentDay() === 4, 'day=' + qa.currentDay());
    check('streak counts all three', qa.streak() === 3, 'streak=' + qa.streak());
    check('course progress counts three days done', qa.progress().done === 3,
      JSON.stringify(qa.progress()));
    window.close();
  }

  // ---------- 4. gaps do not advance the day ----------
  {
    // Day 1 done, days 2 and 3 not. The next day to offer is 2, not 4: a
    // skipped day is still waiting rather than silently jumped over.
    const { window } = boot(record([1, 3], 'qa'));
    await wait(150);
    check('a gap does not skip the day that was missed',
      window.__orbitDailyQa.currentDay() === 2,
      'day=' + window.__orbitDailyQa.currentDay());
    window.close();
  }

  // ---------- 5. VARC uses the same rule, on its own tracks ----------
  {
    const seed = {
      startedOn: '2020-01-01',
      days: { '1': { tracks: { vocabulary: { answered: 27, correct: 20, wrong: [] } }, doneOn: '2026-12-01' } },
    };
    const { window } = boot(seed);
    await wait(150);
    check('VARC advances on a finished track', window.__orbitDaily.currentDay() === 2,
      'day=' + window.__orbitDaily.currentDay());
    window.close();
  }

  // ---------- 6. finishing everything rests on the last day ----------
  {
    const all = [];
    for (let d = 1; d <= 60; d++) all.push(d);
    const { window } = boot(record(all, 'qa'));
    await wait(150);
    check('a finished course rests on the last day, not day 61',
      window.__orbitDailyQa.currentDay() === 60,
      'day=' + window.__orbitDailyQa.currentDay());
    window.close();
  }

  for (const r of results) {
    console.log(`  ${r.ok ? 'PASS' : 'FAIL'}  ${r.name}${r.ok || !r.detail ? '' : '  (' + r.detail + ')'}`);
  }
  const failed = results.filter((r) => !r.ok).length;
  console.log(`\n${results.length - failed}/${results.length} checks passed`);
  if (failed) { console.log('DAILY PACING PROBE FAILED'); process.exit(1); }
  console.log('ALL DAILY PACING CHECKS PASSED');
  process.exit(0);
})();

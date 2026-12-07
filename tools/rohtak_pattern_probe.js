/*
 * IPMAT Rohtak behaves differently from IPMAT Indore, and the library used to
 * describe both with Indore's rules.
 *
 * IIM Rohtak runs one 120-minute window with open navigation: a candidate may
 * move between Quantitative Ability, Logical Reasoning and Verbal Ability at
 * any point, and 40 minutes per section is a recommendation rather than a lock.
 * IIM Indore locks each section to a strict 40-minute block.
 *
 * This probe pins both behaviours, so a change to one exam cannot quietly
 * rewrite the other.
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

let html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');

const SIGNED_IN = `<script>
var supabase = { createClient: function () {
  var s = { access_token: 't', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'probe' },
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
{
  const s0 = html.indexOf('<script>var supabase=');
  const e0 = html.indexOf('</script>', s0) + '</script>'.length;
  html = html.slice(0, s0) + SIGNED_IN + html.slice(e0);
}

const fail = [];
function ok(name, cond, detail) {
  if (cond) console.log('PASS', name, detail !== undefined ? `(${detail})` : '');
  else { console.log('FAIL', name, detail !== undefined ? `(${detail})` : ''); fail.push(name); }
}
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

function newDom() {
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
    beforeParse(win) {
      win.matchMedia = (q) => ({ matches: /pointer:\s*coarse/.test(q) && false, media: q,
        addEventListener() {}, removeEventListener() {}, addListener() {}, removeListener() {} });
      win.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
      win.HTMLDialogElement.prototype.close = function () { this.open = false; };
      win.HTMLMediaElement.prototype.play = () => Promise.resolve();
      win.scrollTo = () => {};
      win.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      win.SpeechSynthesisUtterance = function () {};
      win.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
    },
  });
  Object.defineProperty(dom.window, 'innerWidth', { value: 1280, writable: true, configurable: true });
  Object.defineProperty(dom.window, 'innerHeight', { value: 900, writable: true, configurable: true });
  return dom.window;
}

async function openPaper(d, w, match) {
  const $ = (s) => d.querySelector(s);
  const $all = (s) => [...d.querySelectorAll(s)];
  const click = (el) => el && el.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  const btnBy = (root, re) => [...root.querySelectorAll('button')].find((b) => re.test(b.textContent));
  click($('#tab-mock'));
  await wait(40);
  click($('#mock-option'));
  await wait(90);
  const body = $('#mock-dialog-body');
  const card = $all('.mx-card').find((c) => match.test(c.textContent));
  if (!card) return null;
  click(btnBy(card, /Start paper|Start|Open|Resume/));
  await wait(90);
  const agree = $('#mx-agree');
  if (agree) { agree.checked = true; agree.dispatchEvent(new w.Event('change', { bubbles: true })); }
  click(btnBy(body, /Begin test/));
  await wait(160);
  return { $, $all, click, btnBy };
}

(async () => {
  // ---- the pattern record itself --------------------------------------- //
  const d0 = newDom();
  await wait(400);
  const DATA = d0.ORBIT_MOCK_DATA;
  const pat = DATA.patterns.rohtak;
  ok('Rohtak has no sectional lock', pat.locked === false, `locked=${pat.locked}`);
  ok('Rohtak is one 120-minute window', pat.durationMin === 120, String(pat.durationMin));
  ok('Rohtak penalises every section', pat.negative === 1, String(pat.negative));
  ok('Rohtak has no short-answer penalty to excuse', pat.negativeSA === 0, String(pat.negativeSA));
  ok('Indore stays locked, as IIM Indore runs it',
    DATA.patterns.indore.locked === true, `locked=${DATA.patterns.indore.locked}`);
  ok('the Rohtak pattern record says switching is free',
    /no sectional time limit/i.test((pat.notes || []).join(' ')),
    (pat.notes || [])[0]);

  // ---- a real Rohtak paper lets you move straight away ------------------ //
  const w1 = newDom();
  const d1 = w1.document;
  const h1 = await openPaper(d1, w1, /Rohtak 2020/i);
  ok('the Rohtak 2020 paper opens', !!h1);
  if (h1) {
    const lr = h1.$all('.mx-section-tab').find((t) => /^LR$/.test(t.textContent));
    h1.click(lr);
    await wait(120);
    ok('a Rohtak paper switches section with no notice', !h1.$('.mx-overlay'));
    const active = h1.$all('.mx-section-tab').find((t) => t.classList.contains('active'));
    ok('the switch actually happened', active && /^LR$/.test(active.textContent),
      active && active.textContent);
  }

  // ---- the partial 2019 paper says so on its card ----------------------- //
  const w3 = newDom();
  const d3 = w3.document;
  const DATA3 = d3.defaultView.ORBIT_MOCK_DATA;
  const p19 = DATA3.papers.find((x) => x.id === 'rohtak-py-2019');
  ok('the 2019 paper is in the library', !!p19);
  if (p19) {
    ok('and it is labelled partial in its title', /\(partial\)/.test(p19.title), p19.title);
    ok('and says so in its first note', /PARTIAL PAPER/.test(p19.notes[0]), p19.notes[0].slice(0, 40));
    ok('and names what was left out', /QA-01 to QA-05/.test(p19.notes.join(' ')));
    ok('it carries no figure-dependent items', !Object.keys(DATA3.bank)
      .filter((k) => k.startsWith('roh19-'))
      .some((k) => /diagram|figure shows/i.test(JSON.stringify(DATA3.bank[k]))));
  }
  const p20 = DATA3.papers.find((x) => x.id === 'rohtak-py-2020');
  ok('the 2020 paper is complete, not partial', !!p20 && !/\(partial\)/.test(p20.title),
    p20 && p20.title);
  ok('the disclaimer lists both Rohtak years',
    /2019 and 2020/.test(DATA3.disclaimer),
    DATA3.disclaimer.slice(0, 120));

  // ---- an Indore paper still explains its lock -------------------------- //
  const w2 = newDom();
  const d2 = w2.document;
  const h2 = await openPaper(d2, w2, /Indore 2025/i);
  ok('the Indore 2025 paper opens', !!h2);
  if (h2) {
    const varc = h2.$all('.mx-section-tab').find((t) => /VARC/i.test(t.textContent));
    h2.click(varc);
    await wait(120);
    const ov = h2.$('.mx-overlay');
    ok('an Indore paper still warns before switching', !!ov);
    if (ov) {
      const txt = ov.textContent;
      ok('and the notice names IPMAT Indore', /IPMAT Indore/.test(txt));
      ok('and never mentions Rohtak', !/Rohtak/.test(txt));
    }
  }

  console.log();
  if (fail.length) {
    console.log('FAILURES:', fail.join(', '));
    process.exit(1);
  }
  console.log('Rohtak and Indore keep their own rules: all checks passed');
  // The app leaves interval timers running; without this the probe never exits.
  process.exit(0);
})();

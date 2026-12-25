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
  click($('#mock-option'));
  await wait(90);
  const body = $('#mock-dialog-body');
  // Every paper this helper opens is a real one, and real papers live only on
  // the Previous Year shelf.
  const shelf = $all('.mx-cat-tab').find((t) => /^Previous Year Papers/.test(t.textContent.trim()));
  click(shelf);
  await wait(110);
  // Previous Year is two steps: the tab opens a landing menu, and the real
  // papers sit behind Full Length Papers.
  const fullRow = $all('.mx-menu-row').find((r) => /Full Length Papers/.test(r.textContent));
  if (fullRow) { click(fullRow); await wait(160); }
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
    ok('and names what was left out',
      /What is missing, and why/i.test(p19.notes.join(' ')) &&
      /boat-and-stream/i.test(p19.notes.join(' ')));
    // The 2019 paper used to be declared free of figure-dependent items. It is
    // not: the boat set brings two pie charts and a stream table, and QA-08/09
    // share a circle figure. What matters is that every figure-dependent item
    // carries its figure and is scored -- nothing is asked about a picture that
    // is not on the page.
    const figdeps = Object.keys(DATA3.bank)
      .filter((k) => k.startsWith('roh19-'))
      .filter((k) => /\bIn the figure\b|from the (two )?(pie )?charts?/i.test(
        String(DATA3.bank[k].prompt)));
    const hasFigure = (q) => {
      const f = q.figures;
      return Array.isArray(f) ? f.length > 0 : !!f;
    };
    ok('every 2019 question that reads a figure carries one',
      figdeps.every((k) => hasFigure(DATA3.bank[k]) ||
        /table/i.test(String(DATA3.bank[k].passage || ''))),
      figdeps.filter((k) => !hasFigure(DATA3.bank[k])).join(', '));
    ok('and none of them is void for want of its drawing',
      figdeps.every((k) => !DATA3.bank[k].void), figdeps.join(', '));
  }
  const p20 = DATA3.papers.find((x) => x.id === 'rohtak-py-2020');
  ok('the 2020 paper is complete, not partial', !!p20 && !/\(partial\)/.test(p20.title),
    p20 && p20.title);
  ok('the disclaimer lists both Rohtak years',
    /2019 and 2020/.test(DATA3.disclaimer),
    DATA3.disclaimer.slice(0, 120));

  // ---- a real paper is never listed among the pattern mocks ------------- //
  const w4 = newDom();
  await wait(400);            // the shell renders the catalogue trigger on boot
  const d4 = w4.document;
  const DATA4 = d4.defaultView.ORBIT_MOCK_DATA;
  const isPyp = (p) => /previous year/i.test(p.exam || '');
  // Read the rendered tabs: the data still carries patternKey 'indore' on a
  // real Indore paper, so only the listing proves the shelf split.
  const openCatalogue = async () => {
    const q = (sel) => d4.querySelector(sel);
    const all = (sel) => [...d4.querySelectorAll(sel)];
    q('#mock-option').dispatchEvent(new w4.MouseEvent('click', { bubbles: true }));
    await wait(120);
    return { all, q };
  };
  {
    const { all, q } = await openCatalogue();
    const body = q('#mock-dialog-body');
    const tabs = all('.mx-cat-tab');
    const tabTexts = tabs.map((t) => t.textContent.trim());
    // The count is derived from the data, not pinned: adding a pattern mock
    // must not require editing a probe.
    const d = globalThis.document;
    const allPapers = (() => {
      const src = require('fs').readFileSync('src/mock-data.js', 'utf8');
      const json = JSON.parse(src.slice(src.indexOf('{'), src.lastIndexOf('}') + 1)
        .replace(/^[^{]*/, '').replace(/;\s*$/, ''));
      return json.papers;
    })();
    const realTitles = allPapers.filter((p) => /20\d{2}/.test(p.title)
                                            && !/Pattern — Exam Mock/.test(p.title));
    const expected = allPapers.length - realTitles.length;
    ok('the Mock inventory excludes real papers',
      tabTexts[0] === `All Mocks (${expected})`, tabTexts[0]);
    for (const name of ['IPMAT Indore pattern', 'IPMAT Rohtak', 'JIPMAT', 'IIM Bangalore UG', 'Other IIMs']) {
      const tab = tabs.find((t) => t.textContent.includes(name));
      tab.dispatchEvent(new w4.MouseEvent('click', { bubbles: true }));
      await wait(120);
      const leaked = all('.mx-card')
        .map((c) => (c.querySelector('h3') || {}).textContent || '')
        .filter((t) => /20\d{2}/.test(t) && !/Pattern — Exam Mock/.test(t));
      ok('exam tab "' + name + '" shows no real papers', leaked.length === 0, leaked.join(', '));
    }
    // And the shelf really does carry them all.
    tabs.find((t) => /^Previous Year Papers/.test(t.textContent))
      .dispatchEvent(new w4.MouseEvent('click', { bubbles: true }));
    await wait(120);
    const fullRow = all('.mx-menu-row').find((r) => /Full Length Papers/.test(r.textContent));
    if (fullRow) { fullRow.dispatchEvent(new w4.MouseEvent('click', { bubbles: true })); await wait(160); }
    const shelfTitles = all('.mx-card')
      .map((c) => (c.querySelector('h3') || {}).textContent || '').filter(Boolean);
    ok('the Previous Year tab lists all 39 PYQ cards, including the 9-question CAT 2026 partial',
      shelfTitles.length === 39 && shelfTitles.filter((t) => /^CAT 20/.test(t)).length === 23,
      String(shelfTitles.length) + ' cards; CAT: ' + shelfTitles.filter((t) => /^CAT 20/.test(t)).length);
    // A shelf holding four exams in one flat list is how four real JIPMAT
    // papers went unread; each exam now gets its own sub-section.
    const groupHeads = all('.mx-shelf-group .mx-topic-group').map((n) => n.textContent.trim());
    ok('the shelf is split into CAT, IIM Indore, IIM Rohtak and JIPMAT',
      groupHeads.length === 4 && /CAT/.test(groupHeads[0]) && /IIM Indore/.test(groupHeads[1]) &&
      /IIM Rohtak/.test(groupHeads[2]) && /JIPMAT/.test(groupHeads[3]),
      groupHeads.join(' | '));
    const jipCards = shelfTitles.filter((t) => /JIPMAT/.test(t));
    ok('and every JIPMAT paper sits under the JIPMAT heading',
      jipCards.length === 6 && jipCards.some((t) => /JIPMAT 2024/.test(t)) &&
        jipCards.some((t) => /JIPMAT 2026/.test(t)),
      jipCards.join(', '));
    ok('including both Rohtak papers',
      shelfTitles.some((t) => /Rohtak 2019/.test(t)) && shelfTitles.some((t) => /Rohtak 2020/.test(t)),
      shelfTitles.filter((t) => /Rohtak/.test(t)).join(', '));
    // A Rohtak card must not print a clock per section: "· 40m" beside QA, LR
    // and VARC reads as Indore's three locked blocks, which Rohtak does not have.
    const rohtakLines = all('.mx-card')
      .filter((c) => /Rohtak/.test((c.querySelector('h3') || {}).textContent || ''))
      .map((c) => ((c.querySelector('.mx-sections') || {}).textContent || ''));
    ok('a Rohtak card shows no per-section clock',
      rohtakLines.length > 0 && rohtakLines.every((l) => !/\d+m\b/.test(l)),
      rohtakLines.join(' // '));
    const indoreLine = all('.mx-card')
      .filter((c) => /Indore 2025/.test((c.querySelector('h3') || {}).textContent || ''))
      .map((c) => ((c.querySelector('.mx-sections') || {}).textContent || ''))[0] || '';
    ok('an Indore card still shows its locked sections', /· 40m/.test(indoreLine), indoreLine);
    void body;
  }
  ok('the Previous Year shelf holds 39 PYQ cards, including the 9-question CAT 2026 partial',
    DATA4.papers.filter(isPyp).length === 39 &&
      DATA4.papers.filter((p) => isPyp(p) && p.patternKey === 'cat').length === 23,
    String(DATA4.papers.filter(isPyp).length));
  ok('and holds every Rohtak paper that exists',
    DATA4.papers.filter((p) => isPyp(p) && p.patternKey === 'rohtak').length === 2);

  // The static pages must label a paper by its year, never by the last word
  // of its title -- a partial paper printed "(partial)" where the year goes.
  const fs = require('fs');
  const pypPage = fs.readFileSync(
    require('path').join(__dirname, '..', 'pages', 'ipmat-previous-year-papers', 'index.html'), 'utf8');
  ok('the previous-year page names 2019, not "(partial)"',
    !/<td>\(partial\)<\/td>/.test(pypPage));
  ok('and lists both Rohtak papers by year',
    /IPMAT Rohtak 2019 \(partial\)/.test(pypPage) && /IPMAT Rohtak 2020/.test(pypPage));
  ok('and does not claim the eight Indore papers are the whole shelf',
    !/the eight IPMAT Indore papers/.test(pypPage));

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

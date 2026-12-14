/* The QA formula sheet.
 *
 * This is a content feature, so the things that can go wrong are not crashes:
 * a guest reading it without signing in, a topic that the sheet names
 * differently from the practice shelf, a formula with no worked example, a
 * topic whose AI buttons open a tutor with no context, or a header entry that
 * silently does nothing. Each is asserted below.

   Run with NODE_PATH pointing at a node_modules that holds jsdom:
     NODE_PATH=/tmp/np/node_modules node tools/formulas_probe.js
*/
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

const results = [];
function check(name, ok, detail) {
  results.push({ name, ok });
  console.log((ok ? '  ok   ' : '  FAIL ') + name + (ok || detail === undefined ? '' : ' :: ' + JSON.stringify(detail)));
}

/* The vendored Supabase client is replaced with a stub, the same way the other
   probes do it, so a signed-in boot needs no network. */
function boot({ signedIn }) {
  let html = SOURCE;
  const s0 = html.indexOf('<script>var supabase=');
  const e0 = html.indexOf('</script>', s0) + '</script>'.length;
  if (s0 < 0) throw new Error('vendored client block not found');
  html = html.slice(0, s0) + `<script>
var supabase = { createClient: function () {
  var s = { access_token: 'tok', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'granth' },
            app_metadata: { provider: 'email', providers: ['email'] } } };
  return {
    auth: new Proxy({}, { get: function (t, k) {
      if (k === 'getSession') return async () => ({ data: { session: ${signedIn ? 's' : 'null'} } });
      if (k === 'onAuthStateChange') return () => ({ data: { subscription: { unsubscribe: function () {} } } });
      if (k === 'getUser') return async () => ({ data: { user: s.user }, error: null });
      return async () => ({ data: {}, error: null });
    } }),
    from: function () { return {
      select: function () { return this; },
      eq: function () { return this; },
      order: function () { return this; },
      limit: function () { return this; },
      single: async () => ({ data: null, error: null }),
      maybeSingle: async () => ({ data: null, error: null }),
      insert: function () { return {
        select: function () { return this; },
        single: async () => ({ data: null, error: null }),
        then: function (r) { return Promise.resolve({ error: null }).then(r); }
      }; },
      upsert: async () => ({ error: null }),
      then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); }
    }; }
  };
} };
</script>` + html.slice(e0);

  return new JSDOM(html, {
    runScripts: 'dangerously',
    pretendToBeVisual: true,
    url: 'https://orbit.test/',
    beforeParse(w) {
      w.HTMLMediaElement.prototype.play = () => Promise.resolve();
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function () {};
      w.HTMLDialogElement.prototype.showModal = function () { this.open = true; this.setAttribute('open', ''); };
      // jsdom needs the page's own Event constructor here, not Node's.
      w.HTMLDialogElement.prototype.close = function () {
        this.open = false;
        this.removeAttribute('open');
        this.dispatchEvent(new w.Event('close'));
      };
      w.scrollTo = () => {};
      w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
    }
  });
}

const sleep = (ms) => new Promise(r => setTimeout(r, ms));
let failures = 0;

async function run() {
  /* ---------------------------------------------------------------- the data
     Checked from the frozen data file rather than the rendered page, so a topic
     that silently loses its formulas cannot hide behind a passing render. */
  const dataSrc = fs.readFileSync(path.join(ROOT, 'src', 'qa-formulas.js'), 'utf8');
  const sandbox = { window: {} };
  // eslint-disable-next-line no-new-func
  new Function('window', dataSrc)(sandbox.window);
  const DATA = sandbox.window.ORBIT_QA_FORMULAS;
  const practiceSrc = fs.readFileSync(path.join(ROOT, 'src', 'mock-data.js'), 'utf8');
  const pStart = practiceSrc.indexOf('{', practiceSrc.indexOf('window.ORBIT_MOCK_DATA ='));
  let depth = 0;
  let pEnd = pStart;
  for (let i = pStart; i < practiceSrc.length; i += 1) {
    if (practiceSrc[i] === '{') depth += 1;
    else if (practiceSrc[i] === '}') { depth -= 1; if (!depth) { pEnd = i + 1; break; } }
  }
  const MOCK = JSON.parse(practiceSrc.slice(pStart, pEnd));
  const qaPractice = (MOCK.practice || []).find(p => p.stream === 'QA');

  const allTopics = [];
  DATA.areas.forEach(a => a.topics.forEach(t => allTopics.push({ area: a.key, topic: t })));
  const formulaCount = allTopics.reduce((n, x) => n + x.topic.formulas.length, 0);

  check('the sheet covers every QA area', DATA.areas.length === 5, DATA.areas.map(a => a.key));
  check('the sheet holds a full bank of formulas', formulaCount >= 500, formulaCount);
  check('every formula has an explanation line', allTopics.every(x => x.topic.formulas.every(f => f.f && f.w && f.w.length > 12)),
    allTopics.filter(x => x.topic.formulas.some(f => !f.w)).map(x => x.topic.name));
  check('every formula has a worked example', allTopics.every(x => x.topic.formulas.every(f => f.ex && f.ex.length > 3)),
    allTopics.filter(x => x.topic.formulas.some(f => !f.ex)).map(x => x.topic.name));
  check('no two formulas in a topic are the same line',
    allTopics.every(x => new Set(x.topic.formulas.map(f => f.f)).size === x.topic.formulas.length),
    allTopics.filter(x => new Set(x.topic.formulas.map(f => f.f)).size !== x.topic.formulas.length).map(x => x.topic.name));
  check('no field contains raw markup',
    allTopics.every(x => x.topic.formulas.every(f => !/<\/?[a-z]/i.test(f.f + f.w + f.ex))),
    allTopics.filter(x => x.topic.formulas.some(f => /<\/?[a-z]/i.test(f.f + f.w + f.ex))).map(x => x.topic.name));

  /* The order promise: area names and topic names must match the Practice shelf
     exactly, or a student following the two side by side is misled. */
  // These two areas are collections, not topics: Sectional Mocks is whole-section
  // papers, and Topic Mocks is previous-year questions pooled by topic. Neither
  // is an area the formula sheet has a chapter for, and both sit alongside the
  // five real topic areas rather than replacing one.
  const NOT_A_TOPIC_AREA = ['Sectional Mocks', 'Topic Mocks'];
  const practiceAreas = (qaPractice.groups || []).map(g => g.group)
    .filter(g => !NOT_A_TOPIC_AREA.includes(g));
  check('the areas match the practice shelf, in order',
    JSON.stringify(DATA.areas.map(a => a.name)) === JSON.stringify(practiceAreas),
    { sheet: DATA.areas.map(a => a.name), practice: practiceAreas });

  // Topic names, from the same helper the shelf uses to label its chips.
  const TOPIC_HEAD = {
    'Divisor counts': 'Divisors & Primes', 'Cyclic powers': 'Remainders & Cyclicity',
    'HCF-LCM products': 'HCF & LCM', 'Digit sums': 'Digits & Bases', 'Two- and three-set': 'Set Counting',
    'Prime counting': 'Primes & Factorisation', 'Complements, conditioning': 'Probability',
    'Arrangements with repeats': 'Permutations & Combinations', 'Weighted means': 'Statistics & Averages',
    'Order, determinant rules': 'Matrices & Determinants', 'Composition, inverses': 'Functions & Graphs',
    'Number theory, probability': 'Multi-Topic Hybrid'
  };
  function topicKeyOf(set, groupTitle) {
    const raw = (set.subtopicGroup || '').trim();
    if (raw) {
      for (const prefix of Object.keys(TOPIC_HEAD)) if (raw.indexOf(prefix) === 0) return TOPIC_HEAD[prefix];
      const head = raw.split(' - ')[0].split(':')[0].trim();
      return head.length <= 34 ? head : head.split(',')[0].trim();
    }
    const title = (set.title || '').trim();
    return title && title !== groupTitle ? title.split(' — ')[0] : 'Mixed';
  }
  let topicMismatch = [];
  (qaPractice.groups || []).forEach(group => {
    const sheetArea = DATA.areas.find(a => a.name === group.group);
    if (!sheetArea) return;
    const shelf = new Set((group.items || []).map(s => topicKeyOf(s, group.group)));
    shelf.forEach(name => {
      // "Master Mocks" and "Mixed" are shelf constructs, not syllabus topics,
      // and the declared aggregates legitimately open the whole area.
      if (name === 'Master Mocks' || name === 'Mixed') return;
      if ((DATA.areaAggregates || []).indexOf(name) !== -1) return;
      if (!sheetArea.topics.some(t => t.name === name || (t.alias || []).indexOf(name) !== -1)) {
        topicMismatch.push(group.group + ' / ' + name);
      }
    });
  });
  check('every practice topic has a sheet topic of the same name', topicMismatch.length === 0, topicMismatch);

  /* ------------------------------------------------------------ signed out */
  {
    const dom = boot({ signedIn: false });
    await sleep(1400);
    const w = dom.window;
    const d = w.document;
    const btn = d.getElementById('formula-open');
    check('Learn offers the formula key on its QA row', !!btn && /Quantitative Ability/.test(btn.textContent),
      btn && btn.textContent);
    btn.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    await sleep(140);
    const dlg = d.getElementById('formula-dialog');
    check('a guest can open the panel', !!dlg && dlg.open === true);
    check('pressing it opens the key and not also the Learn dialog',
      d.querySelector('#content-dialog').open !== true);
    const bodyText = (d.getElementById('formula-body').textContent || '');
    check('a guest is asked to sign in, not silently shown the sheet', /Sign in to open the formula sheet/.test(bodyText));
    check('no formula text reaches the DOM for a guest', bodyText.indexOf('SI = PRT/100') === -1 && bodyText.indexOf('Heron') === -1);
    dom.window.close();
  }

  /* ------------------------------------------------------------- signed in */
  {
    const dom = boot({ signedIn: true });
    await sleep(1600);
    const w = dom.window;
    const d = w.document;
    check('the sheet registers itself', !!(w.ORBIT_FORMULAS && w.ORBIT_FORMULAS.open));

    const btn = d.getElementById('formula-open');
    btn.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    await sleep(150);
    const dlg = d.getElementById('formula-dialog');
    const body = d.getElementById('formula-body');
    check('the Learn QA row opens the key for a signed-in student', dlg.open === true);
    check('every area is offered', d.querySelectorAll('.fx-area').length === 5, d.querySelectorAll('.fx-area').length);
    check('every topic is rendered, not just the picker',
      d.querySelectorAll('.fx-card').length >= allTopics.length, d.querySelectorAll('.fx-card').length);
    check('the subtitle states the size of the bank',
      /\d+ formulas/.test(d.getElementById('formula-subtitle').textContent),
      d.getElementById('formula-subtitle').textContent);

    /* The landing screen. It is the first thing a student meets, so the things
       that make it worth reading are asserted rather than trusted: the real
       totals, an area card that says what is inside it, and a tally that
       matches the data. A card that advertises a count the sheet does not hold
       is the same fault as a wrong formula. */
    const SHEET = w.ORBIT_FORMULAS.data;
    const hero = body.querySelector('.fx-hero');
    check('the landing opens on a hero, not only a grid', !!hero);
    const heroNums = hero ? [...hero.querySelectorAll('.fx-hero-num')].map(n => n.textContent.trim()) : [];
    check('the hero states the size of the bank up front',
      heroNums.length === 3 && heroNums[0] === String(formulaCount), heroNums);
    check('the hero counts the topics and areas too',
      heroNums[1] === String(allTopics.length) && heroNums[2] === String(SHEET.areas.length), heroNums);
    check('the hero says how to read a line',
      !!hero && /worked example/i.test(hero.textContent));

    const cards = [...d.querySelectorAll('.fx-agrid .fx-area')];
    check('each area card states its own formula count',
      cards.every((card, i) => {
        const n = card.querySelector('.fx-area-count');
        const want = SHEET.areas[i].topics.reduce((n2, t2) => n2 + t2.formulas.length, 0);
        return !!n && n.textContent.trim() === String(want);
      }),
      cards.map(c => (c.querySelector('.fx-area-count') || {}).textContent));
    // Counts that add up are the point of a count; a card plus a stray topic
    // would silently pass a per-card check and still mislead.
    check('the area counts add up to the whole bank',
      cards.reduce((n, c) => n + Number((c.querySelector('.fx-area-count') || {}).textContent || 0), 0) === formulaCount);
    check('each area card names what is inside it',
      cards.every((card, i) => {
        const tags = [...card.querySelectorAll('.fx-area-tag:not(.fx-area-more)')].map(t => t.textContent.trim());
        return tags.length >= 1 && tags.every(n => SHEET.areas[i].topics.some(t2 => t2.name === n));
      }),
      cards.map(c => [...c.querySelectorAll('.fx-area-tag')].map(t => t.textContent)));
    check('a card does not hide how many topics it is missing',
      cards.every((card, i) => {
        const more = card.querySelector('.fx-area-more');
        const shown = card.querySelectorAll('.fx-area-tag:not(.fx-area-more)').length;
        const left = SHEET.areas[i].topics.length - shown;
        return left <= 0 ? !more : !!more && more.textContent.trim() === '+' + left;
      }),
      cards.map(c => (c.querySelector('.fx-area-more') || {}).textContent));
    check('each card offers a way in, named after its area',
      cards.every((card, i) => {
        const go = card.querySelector('.fx-area-go');
        return !!go && go.textContent.indexOf(SHEET.areas[i].name) !== -1;
      }));

    // The cards must lead somewhere, not just look inviting.
    check('pressing an area card opens that area', (() => {
      const before = w.location.hash;
      cards[2].dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
      return w.location.hash.indexOf('Geometry') !== -1 && before !== w.location.hash;
    })(), w.location.hash);
    w.ORBIT_FORMULAS.state.area = null;
    w.ORBIT_FORMULAS.state.topic = null;
    const home = d.querySelector('.fx-home');
    if (home) home.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));

    // A topic from the strip: the sheet must filter to that one card.
    const chip = [...d.querySelectorAll('.fx-areatab')].find(b => b.textContent === 'Arithmetic');
    chip.click();
    await sleep(80);
    const topicChip = [...d.querySelectorAll('.fx-topicchip')].find(b => /^Percentages/.test(b.textContent));
    check('a topic chip exists for Percentages', !!topicChip);
    topicChip.click();
    await sleep(80);
    check('choosing a topic shows that topic only', d.querySelectorAll('.fx-card').length === 1, d.querySelectorAll('.fx-card').length);
    check('the chosen topic is Percentages',
      /Percentages/.test((d.querySelector('.fx-card-title') || {}).textContent || ''));
    check('the formulas are listed', d.querySelectorAll('.fx-formula').length >= 20, d.querySelectorAll('.fx-formula').length);
    check('each formula row carries its example', d.querySelectorAll('.fx-formula-ex').length === d.querySelectorAll('.fx-formula').length);
    check('the URL records the topic', /#formulas\/Arithmetic\/Percentages$/ .test(w.location.hash), w.location.hash);
    check('a next-topic jump is offered', !!d.querySelector('.fx-next'));

    // The AI buttons must reach the tutor with the topic in hand.
    let openedWith = null;
    const tutorStub = w.ORBIT_TUTOR;
    const originalOpen = tutorStub && tutorStub.open;
    if (tutorStub) {
      tutorStub.open = (opts) => { openedWith = opts; };
    }
    const explain = [...d.querySelectorAll('.fx-ai-btn')].find(b => /Explain this topic/.test(b.textContent));
    check('the topic card offers an explanation button', !!explain);
    explain.click();
    await sleep(60);
    check('the explanation button opens the tutor', !!openedWith);
    check('the tutor is told the topic', !!openedWith && /Percentages/.test(openedWith.context));
    check('the tutor receives the formulas on screen',
      !!openedWith && /Successive changes/.test(openedWith.context));
    check('the question is sent, not left in the box', !!openedWith && !!openedWith.ask);

    openedWith = null;
    const examples = [...d.querySelectorAll('.fx-ai-btn')].find(b => /Give me examples/.test(b.textContent));
    examples.click();
    await sleep(60);
    check('the examples button asks for worked questions', !!openedWith && /worked examples/i.test(openedWith.ask));

    // One formula's own ask button.
    openedWith = null;
    d.querySelector('.fx-formula-ask').click();
    await sleep(60);
    check('a single formula can be asked about', !!openedWith && /exact line/.test(openedWith.context));

    if (tutorStub && originalOpen) tutorStub.open = originalOpen;

    // Search across every topic.
    const search = d.getElementById('fx-search');
    check('the sheet has a search box', !!search);
    search.value = 'alligation';
    search.dispatchEvent(new w.Event('input', { bubbles: true }));
    await sleep(100);
    check('search finds formulas by name', d.querySelectorAll('.fx-card').length >= 1, d.querySelectorAll('.fx-card').length);
    check('search says where the hits came from', /mention/.test((d.querySelector('.fx-search-summary') || {}).textContent || ''));
    search.value = '';
    search.dispatchEvent(new w.Event('input', { bubbles: true }));
    await sleep(80);

    // Closing returns to the page.
    const closeBtn = d.querySelector('#formula-dialog .close-dialog');
    closeBtn.click();
    await sleep(80);
    check('the close button closes the sheet', dlg.open === false);
    check('the page keeps its layout class off', !d.body.classList.contains('formulas-open'));

    /* The practice shelf must NOT carry the formula key. It was tried there and
       moved to its own nav option at the site owner's direction, so its absence
       is the thing to assert — otherwise the next refactor quietly puts it back
       on top of the papers. */
    w.ORBIT_FORMULAS.close();
    w.__orbitMocks.openPractice('QA');
    await sleep(250);
    const areaTile = [...d.querySelectorAll('.mx-area-tile')].find(t => /Arithmetic/.test(t.textContent));
    areaTile.click();
    await sleep(200);
    check('the practice shelf carries no formula button',
      d.querySelectorAll('.mx-practice-shelf .mx-formula-btn, .mx-formula-strip').length === 0);
    const topicChip2 = [...d.querySelectorAll('.mx-topic-chips .mx-filter')].find(b => /^Percentages/.test(b.textContent));
    topicChip2.click();
    await sleep(200);
    check('a topic chip adds no formula strip to the shelf',
      !d.querySelector('.mx-formula-strip'));
    check('no practice screen calls into the formula key',
      typeof w.ORBIT_FORMULAS.openTopic === 'function'
      && !/mx-formula/.test(d.getElementById('mock-dialog').innerHTML || ''));

    /* The way in is QA inside the Learn card — a study reference filed under
       Learn, not a sixth item in the main navigation. */
    const entry = d.getElementById('formula-open');
    check('the key is reached from the Learn card', !!entry && !!entry.closest('#learn'));
    check('the key is not a main navigation option', !d.querySelector('#main-nav [data-nav="formula-key"]'));
    check('the main navigation is back to five items',
      d.querySelectorAll('#main-nav a').length === 5,
      String(d.querySelectorAll('#main-nav a').length));

    /* The maths is set, not spelled out in ASCII. */
    w.ORBIT_FORMULAS.open({ area: 'Geometry', topic: 'Triangles & Similarity' });
    await sleep(200);
    const texCount = d.querySelectorAll('#formula-body .katex').length;
    check('formulas are typeset by KaTeX, not shown as ASCII', texCount >= 10, texCount);
    /* A third of the bank packs two or more statements into one line. Setting
       them as one paragraph of maths is what made the sheet read as a wall, so
       each statement gets its own line. Percentages entry 7 is the case that
       shows it: "Increase by r% ... Decrease by r% ..." was one run-on line. */
    w.ORBIT_FORMULAS.open({ area: 'Arithmetic', topic: 'Percentages' });
    await sleep(200);
    const rowsP = [...d.querySelectorAll('#formula-body .fx-formula')];
    const multi = rowsP.filter(r => r.querySelectorAll('.fx-formula-f').length > 1);
    check('a two-statement entry gets two lines', multi.length >= 1, multi.length);
    /* Target the entry by its text rather than by position: the first split row
       in the list is the fraction-conversion one, and asserting on position
       would make this check about row order. */
    const incdec = rowsP.find(r => /Increase/.test(r.textContent));
    const split = incdec ? [...incdec.querySelectorAll('.fx-formula-f')].map(p => p.textContent.trim()) : [];
    check('the split does not drop the second statement',
      split.length === 2 && /Increase/.test(split[0]) && /Decrease/.test(split[1]), split);

    /* A memorisation list is a grid of cells, not a comma-spliced sentence. */
    const cells = d.querySelectorAll('#formula-body .fx-mem-cell');
    check('a memorisation list is laid out as cells', cells.length >= 8, cells.length);

    /* And the area view shows one topic open, not all 161 formulas at once. */
    w.ORBIT_FORMULAS.open({ area: 'Arithmetic' });
    await sleep(250);
    const cardsAll = [...d.querySelectorAll('#formula-body .fx-card')];
    const folded = cardsAll.filter(c => c.classList.contains('is-folded'));
    const openOnes = cardsAll.filter(c => !c.classList.contains('is-folded'));
    check('the area view folds its topics instead of stacking them',
      cardsAll.length >= 5 && openOnes.length === 1 && folded.length === cardsAll.length - 1,
      { topics: cardsAll.length, open: openOnes.length, folded: folded.length });
    /* Only one topic's rows are reachable at a time. */
    const visibleRows = openOnes.reduce((n, c) => n + c.querySelectorAll('.fx-formula').length, 0);
    const allRows = cardsAll.reduce((n, c) => n + c.querySelectorAll('.fx-formula').length, 0);
    check('opening the area no longer renders every formula at once',
      visibleRows < allRows, { visibleRows, allRows });
    check('the fraction bar is a real fraction, not a slash',
      !!d.querySelector('#formula-body .katex .frac-line') || /\\frac|frac/.test(d.getElementById('formula-body').innerHTML));
    // KaTeX's own output contains no backslash-commands, so any that survive in
    // the rendered text mean a block fell back to its raw TeX.
    const shown = d.getElementById('formula-body').textContent;
    // Written as a character code so the escape cannot be misread by the shell,
    // the editor or this file's own author: 92 is a backslash.
    const backslash = String.fromCharCode(92);
    const leaks = [];
    d.querySelectorAll('#formula-body .fx-formula-f, #formula-body .fx-ex-value')
      .forEach(node => { if (node.textContent.indexOf(backslash) !== -1) leaks.push(node.textContent.slice(0, 80)); });
    check('no raw TeX leaks onto the page', leaks.length === 0, leaks.slice(0, 3));

    /* A formula that does not fit its row has to be marked so the stylesheet can
       scale it; a formula that does fit must not be, or every row shrinks to
       suit the longest one. jsdom has no layout engine, so the widths are
       stubbed for this one check: the point is that the marking is driven by
       measurement, not by a fixed list of "long" formulas. */
    const wide = d.querySelector('#formula-body .fx-tex');
    if (wide) {
      const row = wide.closest('.fx-formula-f, .fx-ex-value');
      Object.defineProperty(row, 'clientWidth', { value: 120, configurable: true });
      Object.defineProperty(wide, 'scrollWidth', { value: 240, configurable: true });
      if (row) row.dispatchEvent(new w.Event('resize'));
      w.dispatchEvent(new w.Event('resize'));
      check('a formula wider than its row is marked for scaling', wide.classList.contains('is-wide'), wide.className);
      Object.defineProperty(wide, 'scrollWidth', { value: 40, configurable: true });
      w.dispatchEvent(new w.Event('resize'));
      check('a formula that fits is not scaled', !wide.classList.contains('is-wide'), wide.className);
    } else {
      check('a formula wider than its row is marked for scaling', false, 'no .fx-tex on the page');
    }
    dom.window.close();
  }

  failures = results.filter(r => !r.ok).length;
  console.log('');
  console.log(failures
    ? 'FAILURES: ' + results.filter(r => !r.ok).map(r => r.name).join(', ')
    : (results.length + '/' + results.length + ' formula sheet checks passed'));
  process.exit(failures ? 1 : 0);
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});

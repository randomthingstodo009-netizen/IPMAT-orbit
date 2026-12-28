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
  new Function('window', fs.readFileSync(path.join(ROOT, 'src', 'qa-video-lessons.js'), 'utf8'))(sandbox.window);
  const DATA = sandbox.window.ORBIT_QA_FORMULAS;
  const VIDEO_DATA = sandbox.window.ORBIT_QA_VIDEO_LESSONS;
  const varcSandbox = { window: {} };
  new Function('window', fs.readFileSync(path.join(ROOT, 'src', 'varc-video-lessons.js'), 'utf8'))(varcSandbox.window);
  const VARC_VIDEO_DATA = varcSandbox.window.ORBIT_VARC_VIDEO_LESSONS;
  const lrdiSandbox = { window: {} };
  new Function('window', fs.readFileSync(path.join(ROOT, 'src', 'lrdi-video-lessons.js'), 'utf8'))(lrdiSandbox.window);
  const LRDI_VIDEO_DATA = lrdiSandbox.window.ORBIT_LRDI_VIDEO_LESSONS;
  const stylesSrc = fs.readFileSync(path.join(ROOT, 'src', 'styles.css'), 'utf8');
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
  const varcVideos = VARC_VIDEO_DATA.areas.flatMap(area => area.topics.flatMap(topic => topic.videos || []));
  const lrdiTopics = LRDI_VIDEO_DATA.areas.flatMap(area => area.topics || []);
  const lrdiVideos = LRDI_VIDEO_DATA.areas.flatMap(area => [area.video, ...(area.additionalVideos || []), ...area.topics.flatMap(topic => topic.videos || (topic.video ? [topic.video] : []))].filter(Boolean));
  const lrdiPractice = (MOCK.practice || []).find(p => p.stream === 'LRDI');
  const lrdiPracticeGroups = (lrdiPractice?.groups || []).map(group => group.group);

  check('the sheet covers every QA area', DATA.areas.length === 5, DATA.areas.map(a => a.key));
  const lrdiAreaKeys = LRDI_VIDEO_DATA.areas.map(area => area.key);
  check('LRDI video lessons cover DI, arrangements, LR foundations and Indore set context',
    lrdiAreaKeys.join(',') === 'data-interpretation,arrangements-and-ordering,logical-reasoning-foundations,indore-exam-context', lrdiAreaKeys);
  const requiredLrdiTopics = ['tables-and-data-reading', 'charts-and-graphs', 'caselets-and-logical-di', 'venn-and-set-di', 'data-sufficiency', 'mixed-ipmat-di-sets', 'linear-arrangements', 'circular-arrangements', 'floor-and-building-puzzles', 'ranking-sequence-scheduling', 'matrix-attribute-grids', 'blood-relations', 'calendar-reasoning', 'clock-reasoning', 'coding-decoding', 'dice-and-cubes', 'directions-distance'];
  check('LRDI catalog maps all nine Orbit LR practice families plus DI formats and set skills',
    requiredLrdiTopics.every(key => lrdiTopics.some(topic => topic.key === key))
      && ['data interpretation', 'arrangements & ranking', 'logical reasoning'].every(name => lrdiPracticeGroups.some(group => group.toLowerCase() === name)),
    { topics: lrdiTopics.map(topic => topic.key), practiceGroups: lrdiPracticeGroups });
  check('LRDI topics have relevant resources or explicitly disclose a verified coverage gap; links use supported YouTube URLs',
    lrdiTopics.every(topic => topic.key === 'data-sufficiency'
      ? (topic.videos || []).length === 0 && /No standalone IPMAT-focused/.test(topic.blurb)
      : (topic.videos || (topic.video ? [topic.video] : [])).length > 0)
      && lrdiVideos.every(video => /^https:\/\/www\.youtube\.com\/(?:watch\?v=[\w-]+|playlist\?list=[\w-]+)/.test(video.url)));
  check('LRDI solved-set recommendations disclose when they are not full concept lessons',
    /not a verified foundations course/.test(LRDI_VIDEO_DATA.areas[0].video.note)
      && /not a circular-arrangement-only lesson/.test(lrdiTopics.find(topic => topic.key === 'circular-arrangements').videos[1].note)
      && /does not establish full coverage/.test(lrdiTopics.find(topic => topic.key === 'dice-and-cubes').blurb));
  check('LRDI subtopics use a wrapping two-column card grid with readable multi-line labels on mobile',
    /\.lrdi-video-topic-chips\s*\{[^}]*display:\s*grid;[^}]*grid-template-columns:\s*repeat\(2,\s*minmax\(0,\s*1fr\)\)/s.test(stylesSrc)
      && /\.lrdi-video-topic-chips \.mx-filter\s*\{[^}]*white-space:\s*normal;[^}]*overflow-wrap:\s*anywhere;/s.test(stylesSrc)
      && /@media \(max-width: 22\.5rem\)[\s\S]*?\.lrdi-video-topic-chips \{ grid-template-columns: minmax\(0, 1fr\); \}/.test(stylesSrc));
  const varcAreaKeys = VARC_VIDEO_DATA.areas.map(area => area.key);
  check('VARC lessons cover grammar, vocabulary, RC, sentence skills, critical reasoning and marathons',
    varcAreaKeys.join(',') === 'grammar-usage,vocabulary-idioms,reading-comprehension,sentence-skills,critical-reasoning,full-section-marathons', varcAreaKeys);
  const varcTopics = VARC_VIDEO_DATA.areas.flatMap(area => area.topics || []);
  check('VARC catalog has distinct, labelled topic lessons including nouns, verbs and tenses',
    varcTopics.length >= 15 && ['nouns', 'verbs', 'verb-tenses', 'subject-verb-agreement', 'idioms-phrases', 'vocabulary-foundation', 'synonyms-antonyms', 'rc-strategy-and-practice', 'sentence-completion', 'error-spotting', 'parajumbles', 'arguments-strengthen-weaken', 'ipmat-va-pyqs']
      .every(key => varcTopics.some(topic => topic.key === key && topic.name)),
    varcTopics.map(topic => topic.key));
  check('every VARC topic has at least one verified video or playlist with dated scope notes',
    varcTopics.every(topic => Array.isArray(topic.videos) && topic.videos.length > 0
      && topic.videos.every(video => /^https:\/\/www\.youtube\.com\/(?:watch\?v=[\w-]+|playlist\?list=[\w-]+)/.test(video.url)
        && video.title && video.channel && video.duration
        && ((Number.isFinite(video.views) && Number.isFinite(video.likes) && /Stats snapshot: 18 Dec 2026/.test(video.note))
          || (/playlist/i.test(video.duration) && /Reviewed 18 Dec 2026/.test(video.note))))),
    varcTopics.filter(topic => !topic.videos || !topic.videos.length).map(topic => topic.key));
  const foundationTopics = varcTopics.filter(topic => /foundation/i.test(topic.name));
  check('general-English foundation content is explicitly labelled rather than sold as IPMAT-specific',
    foundationTopics.length >= 3 && foundationTopics.every(topic => topic.videos.some(video => /General-English foundation, not IPMAT-specific/.test(video.note))),
    foundationTopics.map(topic => topic.name));
  const findVarcTopic = key => varcTopics.find(topic => topic.key === key);
  const rcPick = findVarcTopic('rc-strategy-and-practice')?.videos?.[0];
  const synonymPick = findVarcTopic('synonyms-antonyms')?.videos?.[0];
  const jumblePick = findVarcTopic('parajumbles')?.videos?.[0];
  const vocabFoundation = findVarcTopic('vocabulary-foundation')?.videos?.[0];
  const pyqPick = findVarcTopic('ipmat-va-pyqs')?.videos?.[0];
  check('RC recommends a directly checked IPMAT-level passage lesson',
    rcPick?.url === 'https://www.youtube.com/watch?v=_1_q0c1OpSo'
      && /IPMAT-level/.test(rcPick.note) && /cluster reading/.test(rcPick.note));
  check('exam-specific vocabulary practice and general-English foundation are distinguished',
    synonymPick?.url === 'https://www.youtube.com/watch?v=Ukgq1xxbSGA'
      && /IPMAT 2027/.test(synonymPick.title) && /15 synonym and 15 antonym/.test(synonymPick.note)
      && vocabFoundation?.url === 'https://www.youtube.com/watch?v=mCrVGOoG5ps'
      && /General-English foundation, not IPMAT-specific/.test(vocabFoundation.note));
  check('parajumble pick is a focused lesson with concrete solving cues',
    jumblePick?.url === 'https://www.youtube.com/watch?v=ljco6MLlulA'
      && /opening sentences.*mandatory pairs.*pronoun links/.test(jumblePick.note));
  check('extended practice is a focused IPMAT PYQ walkthrough, not a multi-hour filler list',
    VARC_VIDEO_DATA.areas.find(area => area.key === 'full-section-marathons')?.topics.length === 1
      && pyqPick?.url === 'https://www.youtube.com/watch?v=IG5iBza1Bic'
      && /previous-year questions/.test(pyqPick.note)
      && !varcVideos.some(video => /(?:6h|7h|8h)\s*\d*m?/.test(video.duration)));
  check('engagement is explicitly contextualized rather than treated as a quality score',
    [synonymPick, jumblePick].every(video => /not a quality (?:verdict|score)/.test(video.note)));
  const arithmeticResources = DATA.areas.find(a => a.key === 'Arithmetic');
  const topicResources = arithmeticResources.topics.flatMap(t => t.videos || (t.video ? [t.video] : []));
  check('Arithmetic has one full-area link and a separate YouTube resource for every topic',
    !!arithmeticResources.video && arithmeticResources.topics.every(t => (t.video || (t.videos && t.videos.length))
      && (t.videos || [t.video]).filter(Boolean).every(v => /^https:\/\/www\.youtube\.com\/watch\?v=/.test(v.url)))
      && topicResources.length === 8,
    { topicCount: arithmeticResources.topics.length, resourceCount: topicResources.length });
  check('Percentage resource is clearly identified as rapid revision',
    /rapid revision/i.test(arithmeticResources.topics.find(t => t.key === 'Percentages').video.note));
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
    'Base relationships': 'Digits & Bases', 'Prime structure': 'Divisors & Primes',
    'Divisor counts': 'Divisors & Primes', 'Cyclic powers': 'Remainders & Cyclicity',
    'HCF-LCM products': 'HCF & LCM', 'Digit sums': 'Digits & Bases', 'Two- and three-set': 'Set Counting',
    'Prime counting': 'Primes & Factorisation', 'Complements, conditioning': 'Probability',
    'Conditioning': 'Probability',
    'Arrangements with repeats': 'Permutations & Combinations', 'Weighted means': 'Statistics & Averages',
    'Table caselet': 'Statistics & Averages',
    'Order, determinant rules': 'Matrices & Determinants', 'Determinant scaling': 'Matrices & Determinants',
    'Composition, inverses': 'Functions & Graphs', 'Composition': 'Functions & Graphs',
    'Three-set inclusion-exclusion': 'Multi-Topic Hybrid',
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
    const SHEET = w.ORBIT_FORMULAS.data;
    const cards = [...d.querySelectorAll('.fx-area-tile')];
    check('landing offers five areas in Practice order',
      cards.length === 5 && cards.every((card, i) => card.querySelector('.fx-tile-name').textContent === SHEET.areas[i].name));
    check('landing does not render hundreds of formula rows', d.querySelectorAll('.fx-formula').length === 0);
    check('the subtitle states the size of the bank',
      /\d+ formulas/.test(d.getElementById('formula-subtitle').textContent));
    check('area cards show accurate topic and formula counts', cards.every((card, i) => {
      const area = SHEET.areas[i];
      const count = area.topics.reduce((n, t) => n + t.formulas.length, 0);
      return card.querySelector('.fx-tile-count').textContent === area.topics.length + ' topics'
        && card.querySelector('.fx-tile-meta').textContent === count + ' formulas';
    }));
    cards[2].click();
    check('area card opens the selected area', /Geometry/.test(w.location.hash));
    check('area view shows the right topic cards only',
      d.querySelectorAll('.fx-topic-tile').length === SHEET.areas[2].topics.length &&
      d.querySelectorAll('.fx-formula').length === 0);
    d.querySelector('.fx-home').click();
    check('all areas returns to the picker', d.querySelectorAll('.fx-area-tile').length === 5);
    [...d.querySelectorAll('.fx-area-tile')].find(c => /Arithmetic/.test(c.textContent)).click();
    const arithmeticVideo = d.querySelector('.fx-video-resource');
    check('Arithmetic area offers the curated complete-area marathon',
      arithmeticVideo?.href === 'https://www.youtube.com/watch?v=2cApHi-CUak'
      && arithmeticVideo.target === '_blank'
      && /all 8 Arithmetic topics/i.test(arithmeticVideo.textContent));
    const otherArea = SHEET.areas.find(a => a.key === 'Geometry');
    w.ORBIT_FORMULAS.open({ area: otherArea.key });
    check('QA lesson-only links stay out of the formula picker', !d.querySelector('.fx-video-resource'));
    w.ORBIT_FORMULAS.open({ area: 'Arithmetic' });
    const topicChip = [...d.querySelectorAll('.fx-topic-tile')].find(b => /^Percentages/.test(b.textContent));
    check('a topic card exists for Percentages', !!topicChip);
    topicChip.click();
    await sleep(80);
    check('choosing a topic shows that topic only', d.querySelectorAll('.fx-card').length === 1, d.querySelectorAll('.fx-card').length);
    check('the chosen topic is Percentages',
      /Percentages/.test((d.querySelector('.fx-card-title') || {}).textContent || ''));
    const percentageResource = d.querySelector('.fx-card .fx-video-resource');
    check('Percentages shows its own separate video and rapid-revision note',
      percentageResource?.href === 'https://www.youtube.com/watch?v=a1rX9tLREPA'
      && /Rapid revision/i.test(percentageResource.textContent));
    w.ORBIT_FORMULAS.open({ area: 'Arithmetic', topic: 'AMA' });
    check('Averages, Mixtures & Alligation shows separate resources for its two subtopics',
      d.querySelectorAll('.fx-card .fx-video-resource').length === 2
      && [...d.querySelectorAll('.fx-card .fx-video-resource')].some(link => /Averages/.test(link.textContent))
      && [...d.querySelectorAll('.fx-card .fx-video-resource')].some(link => /Mixtures & Alligation/.test(link.textContent)));
    w.ORBIT_FORMULAS.open({ area: 'Arithmetic', topic: 'Percentages' });
    check('the topic renders exactly one formula at a time', d.querySelectorAll('.fx-formula').length === 1, d.querySelectorAll('.fx-formula').length);
    check('numbered tabs provide access to every formula',
      d.querySelectorAll('.fx-formula-tab').length === SHEET.areas[0].topics.find(t => t.name === 'Percentages').formulas.length);
    check('the active tab and progress indicator identify the first formula',
      d.querySelector('.fx-formula-tab[aria-selected="true"]')?.textContent === '1'
      && /Formula 1 of/.test(d.querySelector('.fx-formula-progress')?.textContent || ''));
    check('the active formula carries its worked example', d.querySelectorAll('.fx-formula-ex').length === 1);
    check('the first formula starts with Previous disabled and Next enabled',
      d.querySelector('.fx-formula-pager button:first-child')?.disabled === true
      && d.querySelector('.fx-formula-pager button:last-child')?.disabled === false);
    d.querySelector('.fx-formula-page-next').click();
    check('Next advances one formula and updates the shareable position',
      d.querySelectorAll('.fx-formula').length === 1
      && d.querySelector('.fx-formula-tab[aria-selected="true"]')?.textContent === '2'
      && /#formulas\/Arithmetic\/Percentages\/2$/.test(w.location.hash));
    d.querySelector('.fx-formula-pager button:first-child').click();
    check('Previous returns to the preceding formula',
      d.querySelector('.fx-formula-tab[aria-selected="true"]')?.textContent === '1');
    const tablist = d.querySelector('.fx-formula-tabs');
    tablist.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'ArrowRight', bubbles: true }));
    check('keyboard arrows move through the numbered tabs',
      d.querySelector('.fx-formula-tab[aria-selected="true"]')?.textContent === '2');
    d.querySelector('.fx-formula-tabs').dispatchEvent(new w.KeyboardEvent('keydown', { key: 'Home', bubbles: true }));
    check('Home returns keyboard navigation to the first formula',
      d.querySelector('.fx-formula-tab[aria-selected="true"]')?.textContent === '1');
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
    let search = d.getElementById('fx-search');
    check('the sheet has a search box', !!search);
    search.focus();
    search.value = 'all';
    search.dispatchEvent(new w.Event('input', { bubbles: true }));
    search = d.getElementById('fx-search');
    check('typing keeps search focused after results render', d.activeElement === search);
    search.value = 'alligation';
    search.dispatchEvent(new w.Event('input', { bubbles: true }));
    await sleep(100);
    check('search finds formulas by name', d.querySelectorAll('.fx-search-hit').length >= 1, d.querySelectorAll('.fx-search-hit').length);
    check('search identifies formula matches and invites a jump',
      /matching formula/.test((d.querySelector('.fx-search-summary') || {}).textContent || '')
      && /open it/i.test((d.querySelector('.fx-search-summary') || {}).textContent || ''));
    const searchHit = d.querySelector('.fx-search-hit');
    searchHit?.click();
    await sleep(80);
    check('opening a search hit lands on its selected formula',
      d.querySelectorAll('.fx-formula').length === 1
      && !!d.querySelector('.fx-formula-tab[aria-selected="true"]'));
    search = d.getElementById('fx-search');
    if (search) {
      search.value = '';
      search.dispatchEvent(new w.Event('input', { bubbles: true }));
    }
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
    check('the active formula is typeset by KaTeX, not shown as ASCII', texCount >= 1, texCount);
    /* A third of the bank packs two or more statements into one line. Setting
       them as one paragraph of maths is what made the sheet read as a wall, so
       each statement gets its own line. Percentages entry 7 is the case that
       shows it: "Increase by r% ... Decrease by r% ..." was one run-on line. */
    const percentages = SHEET.areas.find(a => a.key === 'Arithmetic').topics.find(t => t.name === 'Percentages');
    const incdecIndex = percentages.formulas.findIndex(f => /Increase/.test(f.f));
    w.ORBIT_FORMULAS.open({ area: 'Arithmetic', topic: 'Percentages', formulaIndex: incdecIndex });
    await sleep(200);
    const incdec = d.querySelector('#formula-body .fx-formula');
    const split = incdec ? [...incdec.querySelectorAll('.fx-formula-f')].map(p => p.textContent.trim()) : [];
    check('a two-statement entry gets two lines', split.length >= 2, split.length);
    check('the split does not drop the second statement',
      split.length === 2 && /Increase/.test(split[0]) && /Decrease/.test(split[1]), split);

    /* A memorisation list is a grid of cells, not a comma-spliced sentence. */
    const memTopic = SHEET.areas.flatMap(a => a.topics.map(t => ({ area: a, topic: t })))
      .find(({ topic }) => topic.formulas.some(f => /^Memorise:/.test(f.f)));
    const memIndex = memTopic ? memTopic.topic.formulas.findIndex(f => /^Memorise:/.test(f.f)) : -1;
    if (memTopic) w.ORBIT_FORMULAS.open({ area: memTopic.area.key, topic: memTopic.topic.key, formulaIndex: memIndex });
    const cells = d.querySelectorAll('#formula-body .fx-mem-cell');
    check('a memorisation list is laid out as cells', cells.length >= 4, cells.length);

    /* An area is a navigable topic grid, not a pre-expanded wall of formulas. */
    w.ORBIT_FORMULAS.open({ area: 'Arithmetic' });
    await sleep(100);
    check('the area view offers the correct topic cards',
      d.querySelectorAll('#formula-body .fx-topic-tile').length === SHEET.areas[0].topics.length);
    check('the area view does not pre-render formula rows',
      d.querySelectorAll('#formula-body .fx-formula').length === 0);
    [...d.querySelectorAll('.fx-topic-tile')].find(b => /^Percentages/.test(b.textContent)).click();
    check('a topic can return to its area from the top',
      [...d.querySelectorAll('.fx-breadcrumb button')].some(b => /Arithmetic topics/.test(b.textContent)));
    w.ORBIT_FORMULAS.close();
    w.ORBIT_FORMULAS.open();
    check('reopening Learn starts at the area picker', d.querySelectorAll('.fx-area-tile').length === 5);
    check('the last topic is offered as an optional shortcut', /Percentages/.test((d.querySelector('.fx-resume') || {}).textContent || ''));
    d.querySelector('.fx-resume').click();
    check('the shortcut restores the last topic', /Percentages/.test((d.querySelector('.fx-card-title') || {}).textContent || ''));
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

    /* The curated Arithmetic links also live in the separate Learn → QA
       lessons area, not only in the reference sheet. */
    const qaLessonsButton = d.getElementById('qa-lessons-open');
    qaLessonsButton.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    await sleep(180);
    const lessonSections = [...d.querySelectorAll('#content-dialog-body .qa-video-lessons')];
    const browser = lessonSections[0];
    check('QA lessons start with one area picker rather than five simultaneous lesson lists',
      lessonSections.length === 1 && browser?.dataset.view === 'areas'
      && browser?.querySelectorAll('.qa-video-area-tile').length === VIDEO_DATA.areas.length,
      { sections: lessonSections.length, areas: browser?.querySelectorAll('.qa-video-area-tile').length });

    const arithmeticArea = VIDEO_DATA.areas.find(area => area.key === 'Arithmetic');
    const arithmeticTile = [...browser.querySelectorAll('.qa-video-area-tile')]
      .find(tile => tile.querySelector('.mx-area-tile-name')?.textContent === arithmeticArea.name);
    arithmeticTile?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    let arithmeticSection = browser;
    const overview = [...arithmeticSection.querySelectorAll('.qa-video-resource')];
    check('choosing Arithmetic opens its overview and topic picker',
      arithmeticSection.dataset.view === 'topics' && arithmeticSection.dataset.area === 'Arithmetic'
      && arithmeticSection.querySelectorAll('.qa-video-topic-chips button').length === arithmeticArea.topics.length);
    check('Arithmetic leads with IPMAT resources and labels CAT marathons as supplementary',
      overview.length === 4
      && overview[0]?.href === 'https://www.youtube.com/playlist?list=PLxyv2AaZ_Odvel88eTOp-6f0RKmQpIlWL'
      && /IPMAT-focused/.test(overview[0].textContent)
      && overview[1]?.href === 'https://www.youtube.com/playlist?list=PLxyv2AaZ_OdtWQwfISL4yEvtj0sX-5-19'
      && /IPMAT mixed-topic practice/.test(overview[1].textContent)
      && overview[2]?.href === 'https://www.youtube.com/watch?v=2cApHi-CUak'
      && /CAT-level supplementary/.test(overview[2].textContent)
      && /Six-hour CAT-level mixed arithmetic practice/i.test(overview[2].textContent)
      && overview[3]?.href === 'https://www.youtube.com/watch?v=sjgsnLSZXLI'
      && /CAT-level supplementary/.test(overview[3].textContent)
      && /Long-form CAT revision/i.test(overview[3].textContent),
      overview.map(a => ({ href: a.href, text: a.textContent })));

    const topicChips = [...arithmeticSection.querySelectorAll('.qa-video-topic-chips button')];
    topicChips.find(button => /profit|loss/i.test(button.textContent))
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const selectedTopic = arithmeticArea.topics.find(topic => /profit|loss/i.test(topic.name));
    const selectedVideos = [...arithmeticSection.querySelectorAll('.qa-video-resource')];
    check('choosing a topic shows only that topic’s curated video cards',
      arithmeticSection.dataset.view === 'topic' && arithmeticSection.dataset.topic === selectedTopic.key
      && selectedVideos.length === (selectedTopic.videos || (selectedTopic.video ? [selectedTopic.video] : [])).length
      && selectedVideos.every(link => (selectedTopic.videos || [selectedTopic.video]).filter(Boolean)
        .some(video => link.href === new URL(video.url).href)), selectedVideos.map(link => link.href));
    check('popular full-topic lessons remain curated for mixtures and ratio',
      VIDEO_DATA.areas.some(area => area.topics.some(topic => (topic.videos || [topic.video]).filter(Boolean)
        .some(video => video.url === 'https://www.youtube.com/watch?v=888mZGb_gHk')))
      && VIDEO_DATA.areas.some(area => area.topics.some(topic => (topic.videos || [topic.video]).filter(Boolean)
        .some(video => video.url === 'https://www.youtube.com/watch?v=PQUEcVAS8yk'))));

    let allTopicLinksValid = true;
    VIDEO_DATA.areas.forEach(area => area.topics.forEach(topic => {
      const expected = (topic.videos || (topic.video ? [topic.video] : []));
      if (!expected.length || expected.some(video => !/^https:\/\/www\.youtube\.com\/watch\?v=/.test(video.url))) allTopicLinksValid = false;
    }));
    check('every area and topic retains its curated YouTube video data', allTopicLinksValid);
    const qaTopicCount = VIDEO_DATA.areas.reduce((count, area) => count + area.topics.length, 0);
    const qaTopicLessonCount = VIDEO_DATA.areas.reduce((count, area) => count + area.topics.reduce(
      (topicCount, topic) => topicCount + (topic.videos || (topic.video ? [topic.video] : [])).length, 0), 0);
    const hasRecentQuadratics = VIDEO_DATA.areas.find(area => area.name === 'Algebra')?.topics
      .find(topic => topic.name === 'Quadratics & Polynomials')?.videos
      ?.some(video => video.url === 'https://www.youtube.com/watch?v=JX_lzWofTIM');
    const hasRecentMatrices = VIDEO_DATA.areas.find(area => area.name === 'Modern Maths')?.topics
      .find(topic => topic.name === 'Matrices & Determinants')?.videos
      ?.some(video => video.url === 'https://www.youtube.com/watch?v=deDlau_gKuE');
    check('QA lessons keep all five Practice areas and video coverage for all 36 topics',
      VIDEO_DATA.areas.length === 5 && qaTopicCount === 36
      && VIDEO_DATA.areas.map(area => area.name).join('|') === 'Arithmetic|Algebra|Geometry|Number System|Modern Maths'
      && VIDEO_DATA.areas.every(area => area.topics.every(topic => (topic.videos || (topic.video ? [topic.video] : [])).length > 0))
      && qaTopicLessonCount >= 55 && hasRecentQuadratics && hasRecentMatrices,
      { areas: VIDEO_DATA.areas.map(area => area.name), topics: qaTopicCount, lessons: qaTopicLessonCount,
        hasRecentQuadratics, hasRecentMatrices });
    check('rendered overview resources link to YouTube and open safely in a new tab',
      overview.every(a => a.target === '_blank' && a.rel.includes('noopener') && a.rel.includes('noreferrer')
        && /^https:\/\/www\.youtube\.com\/(?:watch\?v=|playlist\?list=)/.test(a.href)));
    arithmeticSection.querySelector('.qa-video-back')
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const percentTopic = arithmeticArea.topics.find(topic => /percent/i.test(topic.name));
    [...arithmeticSection.querySelectorAll('.qa-video-topic-chips button')]
      .find(button => /percent/i.test(button.textContent))
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    check('the rapid-revision resource remains clearly labelled in the Percentage topic',
      [...arithmeticSection.querySelectorAll('.qa-video-resource')]
        .some(a => /rapid revision/i.test(a.textContent))
      && (percentTopic.videos || [percentTopic.video]).filter(Boolean).length > 0);
    d.querySelector('.subject-row[data-mode="learn"][data-subject="VARC"]')
      .dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    await sleep(100);
    const varcBrowser = d.querySelector('#content-dialog-body .varc-video-lessons');
    check('VARC lessons open to their own area picker, not a placeholder or QA list',
      !!varcBrowser && varcBrowser.dataset.view === 'areas'
      && varcBrowser.querySelectorAll('.varc-video-area-tile').length === VARC_VIDEO_DATA.areas.length
      && d.querySelectorAll('#content-dialog-body .qa-video-resource').length === 0);
    check('VARC picker explains that engagement counts are context, not quality scores',
      /context, not a quality score/.test(varcBrowser.textContent));
    const rcArea = VARC_VIDEO_DATA.areas.find(area => area.key === 'reading-comprehension');
    [...varcBrowser.querySelectorAll('.varc-video-area-tile')]
      .find(tile => tile.querySelector('.mx-area-tile-name')?.textContent === rcArea.name)
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    check('VARC area navigation opens its matching topic list',
      varcBrowser.dataset.view === 'topics' && varcBrowser.dataset.area === rcArea.key
      && varcBrowser.querySelectorAll('.varc-video-topic-chips button').length === rcArea.topics.length);
    [...varcBrowser.querySelectorAll('.varc-video-topic-chips button')][0]
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const rcVideo = rcArea.topics[0].videos[0];
    const renderedVarcVideo = varcBrowser.querySelector('.varc-video-resource');
    check('VARC topic selection shows its focused IPMAT-level RC lesson with dated context',
      varcBrowser.dataset.view === 'topic' && varcBrowser.dataset.topic === rcArea.topics[0].key
      && renderedVarcVideo?.href === new URL(rcVideo.url).href
      && renderedVarcVideo.target === '_blank'
      && /1,607 views/.test(renderedVarcVideo.textContent)
      && /35 likes/.test(renderedVarcVideo.textContent)
      && /54m 18s/.test(renderedVarcVideo.textContent)
      && /cluster reading/.test(renderedVarcVideo.textContent));
    varcBrowser.querySelector('.varc-video-back')
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    varcBrowser.querySelector('.varc-video-back')
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const grammarArea = VARC_VIDEO_DATA.areas.find(area => area.key === 'grammar-usage');
    [...varcBrowser.querySelectorAll('.varc-video-area-tile')]
      .find(tile => tile.querySelector('.mx-area-tile-name')?.textContent === grammarArea.name)
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const nounTopic = grammarArea.topics.find(topic => topic.key === 'nouns');
    [...varcBrowser.querySelectorAll('.varc-video-topic-chips button')]
      .find(button => button.textContent === nounTopic.name)
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const nounCards = [...varcBrowser.querySelectorAll('.varc-video-resource')];
    check('VARC Nouns topic offers distinct topic-specific and broad foundation videos with general-English labels',
      varcBrowser.dataset.topic === 'nouns' && nounTopic.videos.length === 2
      && nounCards.length === 2
      && nounCards.some(card => card.href === new URL('https://www.youtube.com/watch?v=F0ESmyMenCQ').href
        && /not IPMAT-specific/.test(card.textContent) && /8,28,906 views/.test(card.textContent))
      && nounCards.some(card => card.href === new URL('https://www.youtube.com/watch?v=v9fCKTwytJA').href
        && /2:23/.test(card.textContent) && /not IPMAT-specific/.test(card.textContent)),
      { view: varcBrowser.dataset.view, topic: varcBrowser.dataset.topic, links: nounCards.map(card => card.href) });
    varcBrowser.querySelector('.varc-video-back')
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const verbTopic = grammarArea.topics.find(topic => topic.key === 'verbs');
    [...varcBrowser.querySelectorAll('.varc-video-topic-chips button')]
      .find(button => button.textContent === verbTopic.name)
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const verbCards = [...varcBrowser.querySelectorAll('.varc-video-resource')];
    check('VARC Verbs topic offers a focused verb-pattern lesson and a clearly labelled foundation overview',
      varcBrowser.dataset.topic === 'verbs' && verbTopic.videos.length === 2
      && verbCards.length === 2
      && verbCards.some(card => card.href === new URL('https://www.youtube.com/watch?v=szb4FJHakIk').href
        && /3,65,564 views/.test(card.textContent) && /not IPMAT-specific/.test(card.textContent))
      && verbCards.some(card => card.href === new URL('https://www.youtube.com/watch?v=v9fCKTwytJA').href
        && /8:17/.test(card.textContent) && /not IPMAT-specific/.test(card.textContent)),
      { view: varcBrowser.dataset.view, topic: varcBrowser.dataset.topic, links: verbCards.map(card => card.href) });
    varcBrowser.querySelector('.varc-video-back')
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    varcBrowser.querySelector('.varc-video-back')
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const sentenceSkills = VARC_VIDEO_DATA.areas.find(area => area.key === 'sentence-skills');
    [...varcBrowser.querySelectorAll('.varc-video-area-tile')]
      .find(tile => tile.querySelector('.mx-area-tile-name')?.textContent === sentenceSkills.name)
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const sentenceCompletion = sentenceSkills.topics.find(topic => topic.key === 'sentence-completion');
    [...varcBrowser.querySelectorAll('.varc-video-topic-chips button')]
      .find(button => button.textContent === sentenceCompletion.name)
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const sentenceCompletionCard = varcBrowser.querySelector('.varc-video-resource');
    check('VARC Sentence completion topic links its verified IPMAT fill-in-the-blanks class',
      varcBrowser.dataset.topic === 'sentence-completion'
      && sentenceCompletionCard?.href === new URL(sentenceCompletion.videos[0].url).href
      && /15,316 views/.test(sentenceCompletionCard.textContent)
      && /246 likes/.test(sentenceCompletionCard.textContent)
      && /IPMAT/.test(sentenceCompletionCard.textContent),
      { view: varcBrowser.dataset.view, topic: varcBrowser.dataset.topic, href: sentenceCompletionCard?.href, text: sentenceCompletionCard?.textContent });
    d.querySelector('.subject-row[data-mode="learn"][data-subject="LRDI"]')
      .dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    await sleep(100);
    const lrdiBrowser = d.querySelector('#content-dialog-body .lrdi-video-lessons');
    check('LRDI Learn opens its own curated area picker without the stale empty-state placeholder',
      !!lrdiBrowser && lrdiBrowser.dataset.view === 'areas'
        && lrdiBrowser.querySelectorAll('.lrdi-video-area-tile').length === LRDI_VIDEO_DATA.areas.length
        && !d.querySelector('#content-dialog-body .empty-state')
        && /not as a separate LR section/.test(lrdiBrowser.textContent));
    const diArea = LRDI_VIDEO_DATA.areas.find(area => area.key === 'data-interpretation');
    [...lrdiBrowser.querySelectorAll('.lrdi-video-area-tile')]
      .find(tile => tile.querySelector('.mx-area-tile-name')?.textContent === diArea.name)
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const playlistCard = lrdiBrowser.querySelector('.lrdi-video-resource');
    check('DI overview accepts the verified solved-set playlist and opens it safely',
      lrdiBrowser.dataset.view === 'topics'
        && playlistCard?.href === new URL(diArea.video.url).href
        && playlistCard.target === '_blank'
        && playlistCard.rel.includes('noopener')
        && /100\+ IPMAT-difficulty sets/.test(playlistCard.textContent));
    const tableTopic = diArea.topics.find(topic => topic.key === 'tables-and-data-reading');
    [...lrdiBrowser.querySelectorAll('.lrdi-video-topic-chips button')]
      .find(button => button.textContent === tableTopic.name)
      ?.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    check('DI topic navigation shows focused table-set lessons rather than an unrelated area list',
      lrdiBrowser.dataset.view === 'topic' && lrdiBrowser.dataset.topic === 'tables-and-data-reading'
        && [...lrdiBrowser.querySelectorAll('.lrdi-video-resource')].some(card => /Table based DI Set/.test(card.textContent))
        && [...lrdiBrowser.querySelectorAll('.lrdi-video-resource')].every(card => card.target === '_blank'));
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

/**
 * Orbit smoke test — boots the built index.html in jsdom and drives the real UI:
 * catalogue -> instructions -> attempt (MCQ + short answer) -> save/next ->
 * palette -> submit -> results -> solution review. Fails on uncaught errors.
 *
 *   node tools/smoke_test.js [path/to/index.html]
 *
 * Requires jsdom:  npm i --no-save jsdom   (dev-only, not needed to run the app)
 */
const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');
const { TARGETS: CAT_IMPORT_TARGETS } = require('./import_cat_slot_archive.cjs');

const file = process.argv[2] || path.join(__dirname, '..', 'index.html');
let html = fs.readFileSync(file, 'utf8');

/* Starting a paper needs an account now — a guest may browse but start nothing —
   so the smoke test boots signed in. The session must exist before the app reads
   it, which means replacing the vendored client in the HTML text. */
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
    rpc: async function (name) {
      if (name !== 'get_orbit_leaderboard') return { data: null, error: new Error('unexpected RPC') };
      return { data: Array.from({ length: 12 }, (_, i) => ({ rank: i + 1, display_name: 'Scholar ' + (i + 1), points: i < 5 ? 100 - i * 10 : 0 })), error: null };
    },
    from: function () {
      var updateValues = null;
      var query = { select: function () { return query; }, eq: function () { return query; },
        order: function () { return query; }, limit: function () { return query; },
        update: function (values) { updateValues = values; return query; },
        maybeSingle: async function () { return { data: updateValues ? { display_name: updateValues.display_name } : null, error: null }; },
        upsert: async () => ({ error: null }),
        then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); } };
      return query;
    } };
} };
</script>`;
const s0 = html.indexOf('<script>var supabase=');
const e0 = html.indexOf('</script>', s0) + '</script>'.length;
if (s0 < 0) throw new Error('vendored client block not found');
html = html.slice(0, s0) + SIGNED_IN + html.slice(e0);

const problems = [];
const vc = new VirtualConsole();
vc.on('jsdomError', (e) => {
  const message = e.detail || e.message || '';
  // jsdom cannot navigate the source-reader iframe to a remote PDF; the
  // browser-facing iframe behavior is separately asserted below.
  if (/navigation to another Document/.test(message)) return;
  problems.push('jsdomError: ' + message);
});
vc.on('error', (...a) => problems.push('console.error: ' + a.join(' ')));

const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  url: 'https://orbit.test/',
  pretendToBeVisual: true,
  virtualConsole: vc,
});
const { window } = dom;
const { document } = window;

// ---- polyfills jsdom lacks ---------------------------------------------- //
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
window.HTMLElement.prototype.requestFullscreen = function () { return Promise.resolve(); };

const results = [];
function check(name, condition, detail = '') {
  results.push({ name, ok: !!condition, detail });
  if (!condition) problems.push(`assertion failed: ${name}${detail ? ' — ' + detail : ''}`);
}
const text = (n) => (n && n.textContent ? n.textContent.replace(/\s+/g, ' ').trim() : '');
const click = (n) => n && n.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
const radio = (n) => n && n.dispatchEvent(new window.Event('change', { bubbles: true }));
const buttonByText = (root, re) => [...root.querySelectorAll('button')].find((b) => re.test(b.textContent));
const wait = (ms = 0) => new Promise((r) => window.setTimeout(r, ms));
const body = () => document.querySelector('#mock-dialog-body');
const overlayButton = (re) => {
  const ov = document.querySelector('.mx-overlay');
  return ov ? buttonByText(ov, re) : null;
};

(async () => {
  await wait(60);

  const leaderboardRows = [...document.querySelectorAll('#leaderboard-list .leaderboard-row')];
  check('leaderboard renders only the top ten safe aggregate rows',
    leaderboardRows.length === 10 && text(leaderboardRows[0].querySelector('.leaderboard-name')) === 'Scholar 1'
      && text(leaderboardRows[0].querySelector('.leaderboard-points')) === '100pts'
      && text(leaderboardRows[9].querySelector('.leaderboard-name')) === 'Scholar 10'
      && text(leaderboardRows[9].querySelector('.leaderboard-points')) === '0pts'
      && document.querySelector('#leaderboard-updated').textContent.includes('refreshes hourly')
      && document.querySelector('.leaderboard-intro').textContent.includes('15-day season')
      && document.querySelector('.leaderboard-intro').textContent.includes('Dec 23 points have been restored')
      && document.querySelector('#leaderboard-list').textContent.includes('Scholar 1'));

  const validEnglishName = window.ORBIT_AUTH.validateDisplayName('Aarya Sharma').ok;
  const validHindiNames = window.ORBIT_AUTH.validateDisplayName('आकाश').ok
    && window.ORBIT_AUTH.validateDisplayName('दीपक').ok;
  const blockedEnglishName = String.fromCharCode(102, 117, 99, 107);
  const disguisedEnglishName = blockedEnglishName.split('').join('.');
  const blockedHindiName = 'चूतिया';
  check('display-name validation permits ordinary English and Hindi names and blocks abuse in both languages',
    validEnglishName && validHindiNames
      && !window.ORBIT_AUTH.validateDisplayName(blockedEnglishName).ok
      && !window.ORBIT_AUTH.validateDisplayName(disguisedEnglishName).ok
      && !window.ORBIT_AUTH.validateDisplayName(blockedHindiName).ok);
  click(document.querySelector('#account-button'));
  check('signed-in account offers a public leaderboard-name editor',
    !!document.querySelector('#display-name-form') && !document.querySelector('#auth-signedin').hidden);
  const nameInput = document.querySelector('#profile-display-name');
  nameInput.value = 'Nadia Orbit';
  document.querySelector('#display-name-form').dispatchEvent(new window.Event('submit', { bubbles: true, cancelable: true }));
  await wait(0);
  check('display-name editor saves and reflects the new account name',
    document.querySelector('#display-name-status').classList.contains('is-success')
      && document.querySelector('#account-label').textContent === 'Nadia Orbit');
  document.querySelector('#auth-dialog').close();

  // ---- theme preference ------------------------------------------------ //
  const themeToggle = document.querySelector('#theme-toggle');
  check('theme toggle is accessible and starts in light mode',
    !!themeToggle && themeToggle.getAttribute('aria-pressed') === 'false'
      && document.documentElement.dataset.theme === 'light');
  click(themeToggle);
  check('dark mode applies and persists the selected preference',
    document.documentElement.dataset.theme === 'dark'
      && window.localStorage.getItem('orbit.theme') === 'dark'
      && themeToggle.getAttribute('aria-pressed') === 'true'
      && document.querySelector('meta[name="theme-color"]').content === '#151c19');
  click(themeToggle);
  check('light mode can be restored without losing the theme control',
    document.documentElement.dataset.theme === 'light'
      && window.localStorage.getItem('orbit.theme') === 'light'
      && themeToggle.getAttribute('aria-pressed') === 'false');
  check('Percentages pilot chapter and video payload are removed',
    !document.querySelector('#percentage-chapter-open')
      && !window.ORBIT_PERCENTAGE_CHAPTER
      && !window.ORBIT_PERCENTAGE_LECTURES
      && !window.ORBIT_PERCENTAGE_AUDIO);
  const percentageFormulaTopic = window.ORBIT_QA_FORMULAS?.areas
    ?.find(area => area.key === 'Arithmetic')?.topics
    ?.find(topic => topic.key === 'Percentages');
  check('core Percentages formulas and practice content remain available',
    !!percentageFormulaTopic && Object.keys(window.ORBIT_MOCK_DATA.bank).length > 2000);

  // ---- data ------------------------------------------------------------ //
  const data = window.ORBIT_MOCK_DATA;
  check('mock data loaded', !!(data && data.papers && data.papers.length >= 13),
    String(data && data.papers && data.papers.length));
  check('bank loaded', data && Object.keys(data.bank).length > 2000, String(data && Object.keys(data.bank).length));
  const percentageFormulas = window.ORBIT_QA_FORMULAS?.areas?.find(area => area.key === 'Arithmetic')?.topics
    ?.find(topic => topic.key === 'Percentages')?.formulas || [];
  window.ORBIT_FORMULAS?.openTopic('Arithmetic', 'Percentages');
  await wait(40);
  const formulaDialog = document.querySelector('#formula-dialog');
  const renderedFormulaRows = formulaDialog?.querySelectorAll('.fx-formula').length || 0;
  check('formula topic shows one entry at a time with tabs for the full topic',
    !!formulaDialog?.open && renderedFormulaRows === 1 &&
      formulaDialog.querySelectorAll('.fx-formula-tab').length === percentageFormulas.length &&
      formulaDialog.querySelectorAll('.fx-formula-ask').length === 1,
    `${renderedFormulaRows} active formula / ${formulaDialog?.querySelectorAll('.fx-formula-tab').length} tabs`);
  const formulaScaleUp = formulaDialog?.querySelector('#formula-text-larger');
  click(formulaScaleUp);
  check('formula reading-size control increases and reports its saved scale',
    formulaDialog?.style.getPropertyValue('--formula-reading-scale') === '1.2' &&
      text(formulaDialog.querySelector('#formula-text-size')) === '120%',
    `${formulaDialog?.style.getPropertyValue('--formula-reading-scale')} / ${text(formulaDialog?.querySelector('#formula-text-size'))}`);
  const formulaFullscreen = formulaDialog?.querySelector('#formula-fullscreen');
  click(formulaFullscreen);
  const enteredFullscreen = formulaDialog?.classList.contains('is-fullscreen') &&
    formulaFullscreen?.getAttribute('aria-pressed') === 'true';
  click(formulaFullscreen);
  check('formula sheet expands to and exits a true viewport-filling dialog',
    enteredFullscreen && !formulaDialog?.classList.contains('is-fullscreen') &&
      formulaFullscreen?.getAttribute('aria-pressed') === 'false');
  click(formulaDialog?.querySelector('.close-dialog'));
  check('formula sheet closes cleanly after display controls are used', !formulaDialog?.open);
  const publicFeedback = document.querySelector('#feedback');
  check('public feedback has a form and a public wall',
    !!publicFeedback && !!publicFeedback.querySelector('#public-feedback-form') && !!publicFeedback.querySelector('#feedback-list'),
    publicFeedback ? 'section and form rendered' : 'feedback section missing');
  check('feedback gives clear public-display notice and requires consent',
    !!publicFeedback && /appear publicly here/i.test(text(publicFeedback)) &&
      !!publicFeedback.querySelector('[name="consent"][required]') &&
      !!publicFeedback.querySelector('[name="message"][maxlength="600"]'),
    publicFeedback ? text(publicFeedback.querySelector('.feedback-privacy')) : 'feedback section missing');
  check('feedback wall has a footer shortcut',
    !!document.querySelector('.site-footer a[href="#feedback"]'), 'footer Feedback link');

  let dangling = 0;
  for (const p of [...data.papers, ...data.topics]) {
    for (const s of p.sections) for (const id of s.questionIds) if (!data.bank[id]) dangling++;
  }
  check('every referenced question resolves', dangling === 0, `${dangling} dangling`);
  const qaPractice = (data.practice || []).find((p) => p.id === 'practice-QA');
  const modernGroup = qaPractice && qaPractice.groups.find((g) => g.group === 'Modern Maths');
  const modernMiniSets = modernGroup ? modernGroup.items.filter((s) => s.id.startsWith('topic-qa-mm-mini-')) : [];
  const modernMiniValid = modernMiniSets.length === 7 && modernMiniSets.every((set) =>
    set.questionCount === 3 && set.sections.length === 1 && set.sections[0].questionIds.length === 3 &&
    set.sections[0].questionIds.every((id) => !!data.bank[id] && !!data.bank[id].explanation));
  check('seven Modern Maths topic drills each contain three explained questions',
    modernMiniValid, modernMiniSets.map((set) => `${set.title}: ${set.questionCount}`).join(' | '));
  const expectedModernFullIds = [
    'topic-qa-mm-perm', 'topic-qa-mm-perm-02', 'topic-qa-mm-perm-03',
    'topic-qa-mm-prob', 'topic-qa-mm-prob-02', 'topic-qa-mm-prob-03',
    'topic-qa-mm-sets-full-01', 'topic-qa-mm-sets-full-02', 'topic-qa-mm-sets-full-03',
    'topic-qa-mm-stat', 'topic-qa-mm-stat-02', 'topic-qa-mm-stat-03',
    'topic-qa-mm-mat', 'topic-qa-mm-mat-02', 'topic-qa-mm-mat-03',
    'topic-qa-mm-di-full-01', 'topic-qa-mm-di-full-02', 'topic-qa-mm-di-full-03',
    'topic-qa-mm-fun', 'topic-qa-mm-fun-02', 'topic-qa-mm-fun-03'
  ];
  const modernFullSets = modernGroup ? modernGroup.items.filter((set) => expectedModernFullIds.includes(set.id)) : [];
  const modernFullValid = modernFullSets.length === 21 && expectedModernFullIds.every((id) => modernFullSets.some((set) => set.id === id)) &&
    modernFullSets.every((set) => {
      const ids = set.sections.flatMap((section) => section.questionIds);
      const questions = ids.map((id) => data.bank[id]);
      return set.questionCount === 25 && set.durationMin === 40 && ids.length === 25 &&
        questions.filter((q) => q && q.qtype === 'mcq').length === 20 &&
        questions.filter((q) => q && q.qtype === 'sa').length === 5 &&
        questions.every((q) => q && q.explanation);
    });
  check('seven Modern Maths topics each have three full 25-question sets (20 MCQ + 5 SA)',
    modernFullValid, `${modernFullSets.length} full sets; ${modernFullSets.reduce((n, set) => n + set.questionCount, 0)} questions`);
  const modernFullPrompts = modernFullSets.flatMap((set) => set.sections.flatMap((section) => section.questionIds))
    .map((id) => String(data.bank[id]?.prompt || '').trim().replace(/\s+/g, ' ').toLowerCase());
  check('all 525 Modern Maths full-set question stems are unique across papers',
    modernFullPrompts.length === 525 && modernFullPrompts.every(Boolean) && new Set(modernFullPrompts).size === 525,
    `${new Set(modernFullPrompts).size}/${modernFullPrompts.length} unique stems`);
  const catPyqs = data.papers.filter((p) => p.patternKey === 'cat' && /previous year/i.test(p.exam || '')
    && /^cat-pyq-(?:2018|2019|2020|2021|2022|2023|2024|2025)-slot-[1-3]$/.test(p.id || ''));
  const catOriginals = data.papers.filter((p) => p.patternKey === 'cat' && !/previous year/i.test(p.exam || ''));
  check('CAT previous-year catalogue exposes all 22 full papers for every available slot, 2018–2025',
    catPyqs.length === 22 && [2018,2019].every(year=>[1,2].every(slot=>catPyqs.some(p=>p.id===`cat-pyq-${year}-slot-${slot}`))) &&
      [2020,2021,2022,2023,2024,2025].every(year=>[1,2,3].every(slot=>catPyqs.some(p=>p.id===`cat-pyq-${year}-slot-${slot}`))),
    `${catPyqs.length} CAT previous-year papers`);
  const cat2018Slot1 = data.papers.find((p) => p.id === 'cat-pyq-2018-slot-1');
  check('CAT 2018 Slot 1 imports the full 100-question legacy paper and blocks unverified scoring',
    !!cat2018Slot1 && cat2018Slot1.questionCount === 100 && cat2018Slot1.durationMin === 180 &&
      cat2018Slot1.sections.map((s) => s.count).join('/') === '34/32/34' &&
      cat2018Slot1.keyAuditStatus === 'pending-independent-reconciliation' &&
      cat2018Slot1.sections.flatMap((s) => s.questionIds).every((id) => data.bank[id]?.void) &&
      !data.papers.some((p) => p.id === 'cat-pyq-2018-slot-1-qa-tita-extract'),
    cat2018Slot1 ? `${cat2018Slot1.questionCount} source records; key audit pending` : 'paper missing');
  const cat2018Slot2 = data.papers.find((p) => p.id === 'cat-pyq-2018-slot-2');
  check('CAT 2018 Slot 2 imports all 100 legacy-format records but blocks unverified scoring',
    !!cat2018Slot2 && cat2018Slot2.questionCount === 100 && cat2018Slot2.durationMin === 180 &&
      cat2018Slot2.sections.map((s) => s.count).join('/') === '34/32/34' &&
      cat2018Slot2.patternKey === 'cat' && cat2018Slot2.keyAuditStatus === 'pending-independent-reconciliation' &&
      cat2018Slot2.sections.flatMap((s) => s.questionIds).every((id) => data.bank[id]?.void) &&
      !data.papers.some((p) => p.id === 'cat-pyq-2018-slot-2-qa-tita-extract'),
    cat2018Slot2 ? `${cat2018Slot2.questionCount} source records; key audit pending` : 'paper missing');
  const cat2019Slot2 = data.papers.find((p) => p.id === 'cat-pyq-2019-slot-2');
  check('CAT 2019 Slot 2 imports all 100 legacy-format records but blocks unverified scoring',
    !!cat2019Slot2 && cat2019Slot2.questionCount === 100 && cat2019Slot2.durationMin === 180 &&
      cat2019Slot2.sections.map((s) => s.count).join('/') === '34/32/34' &&
      cat2019Slot2.keyAuditStatus === 'pending-independent-reconciliation' &&
      cat2019Slot2.sections.flatMap((s) => s.questionIds).every((id) => data.bank[id]?.void) &&
      !data.papers.some((p) => p.id === 'cat-pyq-2019-slot-2-qa-tita-extract'),
    cat2019Slot2 ? `${cat2019Slot2.questionCount} source records; key audit pending` : 'paper missing');
  const cat2021Full = data.papers.find((p) => p.id === 'cat-pyq-2021-slot-1');
  const cat2021Varc17 = data.bank['cat-pyq-2021-varc-17'];
  check('CAT 2021 Slot 1 restores the source-backed VARC Q17 and has all 66 questions',
    !!cat2021Full && cat2021Full.questionCount === 66 && cat2021Full.sections.find((s) => s.key === 'varc').questionIds.length === 24 &&
      !!cat2021Varc17 && cat2021Varc17.qtype === 'mcq' && cat2021Varc17.options.length === 4 &&
      cat2021Varc17.answer === 3 && /McGurk effect/i.test(cat2021Varc17.prompt),
    cat2021Full ? `${cat2021Full.questionCount} questions; VARC Q17 key=${cat2021Varc17 && cat2021Varc17.answer}` : 'CAT 2021 paper missing');
  const cat2025Papers = [1, 2, 3].map((slot) => data.papers.find((p) => p.id === `cat-pyq-2025-slot-${slot}`));
  check('CAT 2025 Slots 1–3 import 68 records each and defer all scoring pending key reconciliation',
    cat2025Papers.every((paper)=>paper && paper.questionCount===68 &&
      paper.keyAuditStatus==='pending-independent-reconciliation' && paper.sections.map(s=>s.count).join('/')==='24/22/22' &&
      paper.sections.flatMap(s=>s.questionIds).every(id=>data.bank[id]?.void && (Number.isInteger(data.bank[id].sourceAnswer)||data.bank[id].sourceAnswerText))) &&
      data.sources.some((source) => source.id === 'cat-2iim-cat-archive' && /secondary transcription/i.test(source.label)),
    cat2025Papers.map((paper) => paper ? `${paper.title}: ${paper.questionCount}` : 'missing').join(' | '));
  check('Native CAT 2026 importer is configured for all three 24/22/22 slots',
    [1,2,3].every(slot => CAT_IMPORT_TARGETS.some(([year, targetSlot, varc, dilr, qa, minutes]) =>
      year === 2026 && targetSlot === slot && varc === 24 && dilr === 22 && qa === 22 && minutes === 120)));
  const importedCatPapers = [
    ...[2018,2019].flatMap(year=>[1,2].map(slot=>data.papers.find(p=>p.id===`cat-pyq-${year}-slot-${slot}`))),
    ...[2020,2021,2022,2023,2024,2025].flatMap(year=>[1,2,3].map(slot=>data.papers.find(p=>p.id===`cat-pyq-${year}-slot-${slot}`))),
  ];
  const importedCatIds = importedCatPapers.flatMap(p=>p ? p.sections.flatMap(s=>s.questionIds) : []);
  const importedCatUnscored = importedCatIds.filter(id=>data.bank[id]?.void);
  const archiveSourceIds=Object.keys(data.bank).filter(id=>/^cat-archive-20(?:18|19|2[0-5])-s[123]-/.test(id));
  const reconciledPaperIds=new Set(['cat-pyq-2020-slot-1','cat-pyq-2021-slot-1','cat-pyq-2023-slot-1','cat-pyq-2024-slot-1']);
  check('CAT 2018–2025 all-slot archive imports 22 complete papers, 1,630 stems and all source exhibits',
    importedCatPapers.length===22 && importedCatPapers.every(Boolean) &&
      importedCatPapers.reduce((n,p)=>n+p.questionCount,0)===1630 && importedCatIds.length===1630 &&
      new Set(importedCatIds).size===1630 && importedCatIds.every(id=>data.bank[id]?.prompt && data.bank[id]?.explanation) &&
      importedCatUnscored.length===1354 && archiveSourceIds.length===1630 && archiveSourceIds.every(id=>data.bank[id]?.void) &&
      archiveSourceIds.filter(id=>Number.isInteger(data.bank[id]?.sourceAnswer)||data.bank[id]?.sourceAnswerText).length===1558 &&
      importedCatPapers.every(p=>reconciledPaperIds.has(p.id)||p.keyAuditStatus==='pending-independent-reconciliation') &&
      Object.keys(window.ORBIT_CAT_PYQ_FIGURES||{}).filter(id=>id.startsWith('cat-archive-')).length===59,
    `${importedCatPapers.length} imports; ${importedCatIds.length} questions; ${importedCatIds.length-importedCatUnscored.length} scored; ${importedCatUnscored.length} remain unscored`);
  const formulaImageQuestion=data.bank['cat-archive-2024-s2-qa-20'];
  check('CAT archive formula choices with image-only options render with their source figures',
    !!formulaImageQuestion && formulaImageQuestion.optionImages?.length===4 &&
      formulaImageQuestion.optionImages.flat().length===4 &&
      formulaImageQuestion.optionImages.flat().every(id=>window.ORBIT_CAT_PYQ_FIGURES?.[id]?.src),
    formulaImageQuestion?.optionImages?.flat().length || 0);
  const cat2020 = catPyqs.find((p) => p.id === 'cat-pyq-2020-slot-1');
  const cat2020Ids = cat2020 ? cat2020.sections.flatMap((sec) => sec.questionIds) : [];
  const cat2020Voids = cat2020Ids.filter((id) => data.bank[id].void);
  const cat2020Recovered = data.bank['cat-pyq-2020-dilr-18'];
  check('CAT 2020 paper links the answer/solution cross-check and labels it secondary',
    !!cat2020 && cat2020.sourceIds.includes('cat-careers360-exports') &&
      ['cat-apti4all-cat-2020-varc', 'cat-apti4all-cat-2020-dilr', 'cat-apti4all-cat-2020-qa'].every((id) =>
        cat2020.sourceIds.includes(id) && data.sources.some((source) => source.id === id && /secondary cross-check/i.test(source.label))),
    cat2020 ? cat2020.sourceIds.join(', ') : 'CAT 2020 paper missing');
  const cat2021 = catPyqs.find((p) => p.id === 'cat-pyq-2021-slot-1');
  check('CAT 2021 paper links all three Apti4all section key/solution cross-checks',
    !!cat2021 && ['cat-apti4all-cat-2021-varc', 'cat-apti4all-cat-2021-dilr', 'cat-apti4all-cat-2021-qa'].every((id) =>
      cat2021.sourceIds.includes(id) && data.sources.some((source) => source.id === id && /secondary cross-check/i.test(source.label))),
    cat2021 ? cat2021.sourceIds.join(', ') : 'CAT 2021 paper missing');
  for (const year of [2023, 2024]) {
    const paper = catPyqs.find((p) => p.id === `cat-pyq-${year}-slot-1`);
    check(`CAT ${year} paper links all three Apti4all section key/solution cross-checks`,
      !!paper && ['varc', 'dilr', 'qa'].every((section) => {
        const id = `cat-apti4all-cat-${year}-${section}`;
        return paper.sourceIds.includes(id) && data.sources.some((source) => source.id === id && /secondary cross-check/i.test(source.label));
      }), paper ? paper.sourceIds.join(', ') : `CAT ${year} paper missing`);
  }
  const cat2021DilrQ15 = data.bank['cat-pyq-2021-dilr-15'];
  const cat2021DilrQ20 = data.bank['cat-pyq-2021-dilr-20'];
  check('CAT 2021 DILR Q15 and Q20 restore inline MCQ choices and map their source-key values',
    !!cat2021DilrQ15 && cat2021DilrQ15.qtype === 'mcq' && !cat2021DilrQ15.answerText &&
      cat2021DilrQ15.options.join('|') === '3, 1, 1, 3|1, 2, 2, 1|1, 2, 2, 3|1, 3, 3, 1' && cat2021DilrQ15.answer === 2 &&
      !!cat2021DilrQ20 && cat2021DilrQ20.qtype === 'mcq' && !cat2021DilrQ20.answerText &&
      cat2021DilrQ20.options.join('|') === '6, 5, 7|6, 7, 5|5, 6, 7|6, 6, 6' && cat2021DilrQ20.answer === 0,
    `${cat2021DilrQ15 ? `${cat2021DilrQ15.qtype}:${cat2021DilrQ15.options.join('|')}` : 'Q15 missing'}; ${cat2021DilrQ20 ? `${cat2021DilrQ20.qtype}:${cat2021DilrQ20.options.join('|')}` : 'Q20 missing'}`);
  const cat2021DilrExpected = [
    ['01', '13.5'], ['02', '8%'], ['03', '1'], ['04', 'furniture, technology, office supply'],
    ['05', 'Dhinesh, Ezhil and Fani'], ['06', '(Bharatan, Ezhil) and (Fani, Gowtham)'], ['07', 'Dhinesh'],
    ['08', 'Fani'], ['09', '3'], ['10', '4'], ['11', 'Either 1 or 2.'],
    ['12', 'Ganga did not sell any leftover apples.'], ['13', 'Either 18 or 19 or 20 units.'], ['14', '6'],
    ['15', '1, 2, 2, 3'], ['16', '8'], ['17', 'Only Statement A'],
    ['18', 'Every issue had exactly two papers by authors from Logistics area.'],
    ['19', 'There were exactly two papers by authors from Manufacturing area in the July issue.'],
    ['20', '6, 5, 7'],
  ];
  check('CAT 2021 DILR all 20 keys have independent case solutions and worked explanations',
    cat2021DilrExpected.every(([n, expected]) => {
      const q = data.bank[`cat-pyq-2021-dilr-${n}`];
      return !!q && !q.void &&
        (q.qtype === 'sa' ? q.answerText === expected : q.options[q.answer] === expected) &&
        q.explanation && !q.explanation.startsWith('Answer key transcribed');
    }),
    cat2021DilrExpected.map(([n, expected]) => `${n}=${expected}`).join('; '));
  const cat2021NetworkPassage = data.bank['cat-pyq-2021-dilr-05'] && data.bank['cat-pyq-2021-dilr-05'].passage;
  const cat2021SmoothiePassage = data.bank['cat-pyq-2021-dilr-11'] && data.bank['cat-pyq-2021-dilr-11'].passage;
  check('CAT 2021 DILR restores dropped relationship and smoothie table data with provenance',
    !!cat2021NetworkPassage && /Amudha — 1, 1, 4/.test(cat2021NetworkPassage) &&
      /secondary-source table\/solution evidence/.test(cat2021NetworkPassage) &&
      !!cat2021SmoothiePassage && /Hour 1 — ₹23, ₹19, ₹31/.test(cat2021SmoothiePassage) &&
      /Hour 4 — ₹30, ₹27, ₹22/.test(cat2021SmoothiePassage),
    `${cat2021NetworkPassage ? cat2021NetworkPassage.slice(-120) : 'network table missing'}; ${cat2021SmoothiePassage ? cat2021SmoothiePassage.slice(-150) : 'smoothie table missing'}`);
  const cat2020Rectangle = data.bank['cat-pyq-2020-qa-22'];
  check('CAT 2020 QA rectangle option restores the OCR-lost pi denominator',
    !!cat2020Rectangle && cat2020Rectangle.options[cat2020Rectangle.answer] === '3√π(5 + 12/π)' &&
      /perimeter is 2/.test(cat2020Rectangle.explanation),
    cat2020Rectangle ? `key=${cat2020Rectangle.options[cat2020Rectangle.answer]}` : 'question missing');
  const cat2023Voting = data.bank['cat-pyq-2023-dilr-03'];
  const cat2023Ratings = data.bank['cat-pyq-2023-dilr-20'];
  check('CAT 2023 DILR removes only the confirmed page-folio debris from options',
    !!cat2023Voting && cat2023Voting.options[0] === 'Only statement A' &&
      !!cat2023Ratings && cat2023Ratings.options.join('|') === 'R3|R5|R4|R2' &&
      cat2023Ratings.options[cat2023Ratings.answer] === 'R4',
    `${cat2023Voting ? cat2023Voting.options.join('|') : 'voting question missing'}; ${cat2023Ratings ? cat2023Ratings.options.join('|') : 'ratings question missing'}`);
  const cat2023Radicals = data.bank['cat-pyq-2023-qa-02'];
  check('CAT 2023 QA restores radical choices and keys the derived 3 root 7 answer',
    !!cat2023Radicals && cat2023Radicals.options.join('|') === '3√7|4√5|3√31|2√7' &&
      cat2023Radicals.options[cat2023Radicals.answer] === '3√7',
    cat2023Radicals ? `key=${cat2023Radicals.options[cat2023Radicals.answer]}` : 'question missing');
  const cat2023Clock = data.bank['cat-pyq-2023-qa-09'];
  check('CAT 2023 QA clock item restores the sourced options and independently derived 24/11-minute key',
    !!cat2023Clock && !cat2023Clock.void && cat2023Clock.options.join('|') === '36/11|24/11|2|4' &&
      cat2023Clock.answer === 1 && /relative speed is 11\/2/.test(cat2023Clock.explanation),
    cat2023Clock ? `key=${cat2023Clock.options[cat2023Clock.answer]}; options=${cat2023Clock.options.join('|')}` : 'question missing');
  const cat2023OddPair = data.bank['cat-pyq-2023-varc-01'];
  check('CAT 2023 VARC restores the OCR-dropped initial in the postcolonial option',
    !!cat2023OddPair && cat2023OddPair.options[3] === 'Postcolonial novels : Border-crossing' &&
      cat2023OddPair.options[cat2023OddPair.answer] === 'Postcolonial novels : Border-crossing',
    cat2023OddPair ? `key=${cat2023OddPair.options[cat2023OddPair.answer]}` : 'question missing');
  const cat2023Migration = data.bank['cat-pyq-2023-varc-03'];
  check('CAT 2023 VARC migration question cleans folio debris and keys unsupported north-south claim',
    !!cat2023Migration && !/\s2$/.test(cat2023Migration.options[3]) && cat2023Migration.answer === 3,
    cat2023Migration ? `key=${cat2023Migration.options[cat2023Migration.answer]}` : 'question missing');
  const cat2023Geography = data.bank['cat-pyq-2023-varc-05'];
  check('CAT 2023 VARC Inuit/Australia key matches geographic explanation',
    !!cat2023Geography && cat2023Geography.options[cat2023Geography.answer].startsWith('how physical circumstances'),
    cat2023Geography ? `key=${cat2023Geography.options[cat2023Geography.answer]}` : 'question missing');
  const cat2023GeoExcept = data.bank['cat-pyq-2023-varc-07'];
  check('CAT 2023 VARC geographic-influences EXCEPT key distinguishes behavior from its causes',
    !!cat2023GeoExcept && cat2023GeoExcept.options[cat2023GeoExcept.answer].startsWith('belief in the central role'),
    cat2023GeoExcept ? `key=${cat2023GeoExcept.options[cat2023GeoExcept.answer]}` : 'question missing');
  const cat2023SahlinsCritique = data.bank['cat-pyq-2023-varc-10'];
  const cat2023Lozere = data.bank['cat-pyq-2023-varc-14'];
  const cat2023Colonialism = data.bank['cat-pyq-2023-varc-24'];
  check('CAT 2023 VARC option text is clean of source page-folio debris',
    !!cat2023SahlinsCritique && !/\s6$/.test(cat2023SahlinsCritique.options[3]) &&
      !!cat2023Lozere && !/\s8$/.test(cat2023Lozere.options[2]) &&
      !!cat2023Colonialism && !/\s13$/.test(cat2023Colonialism.options[3]),
    'checked VARC Q10, Q14, and Q24');
  const cat2021MayaWorldview = data.bank['cat-pyq-2021-varc-07'];
  check('CAT 2021 VARC Maya worldview key matches personhood through social and bodily needs',
    !!cat2021MayaWorldview && cat2021MayaWorldview.options[cat2021MayaWorldview.answer].startsWith('A tribe that perceives plants as person-plants') &&
      /Careers360 key selected the hunting-weapons option/.test(cat2021MayaWorldview.explanation),
    cat2021MayaWorldview ? `key=${cat2021MayaWorldview.options[cat2021MayaWorldview.answer]}` : 'question missing');
  const cat2021TeaLeastSupported = data.bank['cat-pyq-2021-varc-01'];
  check('CAT 2021 VARC tea question keys unsupported nineteenth-century claim after reconciling option order',
    !!cat2021TeaLeastSupported && !cat2021TeaLeastSupported.void && cat2021TeaLeastSupported.answer === 3 &&
      /does not say tea became Britain's leading drink/.test(cat2021TeaLeastSupported.explanation));
  const cat2021UtopiaExcept = data.bank['cat-pyq-2021-varc-11'];
  check('CAT 2021 VARC utopia EXCEPT question keys the over-categorical twins statement',
    !!cat2021UtopiaExcept && !cat2021UtopiaExcept.void && cat2021UtopiaExcept.answer === 1 &&
      /it is B\./.test(cat2021UtopiaExcept.explanation));
  const cat2021VarcExpected = [
    ['01', 'tea became the leading drink in Britain in the nineteenth century.'],
    ['02', 'had an actual beneficial effect on social interaction and society in general.'],
    ['03', 'tea drinkers lobbying for product diversity.'], ['04', 'sustainably farmed foods.'],
    ['05', 'The personhood of the incense burner and the stone chopper was a function of their usefulness to humans.'],
    ['06', 'They depicted their human healers with physical attributes of local medicinal plants.'],
    ['07', 'A tribe that perceives plants as person-plants because they form an ecosystem and are marked by needs of nutrition.'],
    ['08', 'The example adds a new layer to the nonbinary understanding of personhood by bringing in a third category that shares a similar relation with the previous two.'],
    ['09', 'Institutional surveillance of every individual to ensure his/her security and welfare.'],
    ['10', 'Utopia - Security - Homogeneity - Intentional community.'],
    ['11', 'utopian and dystopian societies are twins, the progeny of the same parents.'],
    ['12', "in More's time, there was plenty and security, so people did not need restraints that could appear unreasonable."],
    ['13', 'the former correlated self-control and future success, while the latter correlated self-control and survival advantages.'],
    ['14', 'Cuttlefish live in big groups that exhibit sociability.'],
    ['15', 'Asian shore crabs and raw prawns are simultaneously released while a live grass shrimp drawer labelled with a triangle is placed in front of the cuttlefish, to be opened after one minute.'],
    ['16', 'Intelligence in a species is impossible without sociability.'],
    ['17', 'Visual speech mismatched with auditory speech can result in the perception of an entirely different message: this illusion is known as the McGurk effect.'],
    ['18', '4'], ['19', '4312'], ['20', '2143'], ['21', '2341'], ['22', '5'],
    ['23', 'Competition has driven emerging economies, once suppliers of cheap labour, to become innovators of business models that have enabled them to move up the value chain and go global.'],
    ['24', 'Peacekeeping forces in foreign countries have tended to be aloof for valid reasons but would be more effective if they worked more closely with local communities.'],
  ];
  check('CAT 2021 VARC all 24 sourced items have worked explanations and reconciled option keys',
    cat2021VarcExpected.every(([n, expected]) => {
      const q = data.bank[`cat-pyq-2021-varc-${n}`];
      return !!q && !q.void && (q.qtype === 'sa' ? q.answerText === expected : q.options[q.answer] === expected) &&
        q.explanation && !q.explanation.startsWith('Answer key transcribed');
    }),
    `${cat2021VarcExpected.length} scored answer/explanation pairs`);
  const cat2024PlacementMusic = data.bank['cat-pyq-2024-varc-05'];
  check('CAT 2024 VARC Renaissance sentence placement keys the blank answer text after option reordering',
    !!cat2024PlacementMusic && cat2024PlacementMusic.options[cat2024PlacementMusic.answer] === 'Option 3' &&
      /blank \(3\)/.test(cat2024PlacementMusic.explanation),
    cat2024PlacementMusic ? `key=${cat2024PlacementMusic.options[cat2024PlacementMusic.answer]}` : 'question missing');
  const cat2024PlacementSilk = data.bank['cat-pyq-2024-varc-22'];
  check('CAT 2024 VARC Silk Roads sentence placement keys the blank answer text after option reordering',
    !!cat2024PlacementSilk && cat2024PlacementSilk.options[cat2024PlacementSilk.answer] === 'Option 4' &&
      /blank \(4\)/.test(cat2024PlacementSilk.explanation),
    cat2024PlacementSilk ? `key=${cat2024PlacementSilk.options[cat2024PlacementSilk.answer]}` : 'question missing');
  const cat2023VarcIds = data.papers.find((p) => p.id === 'cat-pyq-2023-slot-1').sections
    .find((s) => s.key === 'varc').questionIds;
  check('CAT 2023 VARC every scored question has a worked explanation',
    cat2023VarcIds.filter((id) => !data.bank[id].void).every((id) =>
      data.bank[id].explanation && !/^Answer key transcribed/i.test(data.bank[id].explanation)) &&
      cat2023VarcIds.filter((id) => !data.bank[id].void).length === 24,
    `${cat2023VarcIds.filter((id) => !data.bank[id].void).length} scored items`);
  const cat2024VarcIds = data.papers.find((p) => p.id === 'cat-pyq-2024-slot-1').sections
    .find((s) => s.key === 'varc').questionIds;
  check('CAT 2024 VARC all 24 scored questions have worked explanations',
    cat2024VarcIds.length === 24 && cat2024VarcIds.every((id) =>
      !data.bank[id].void && data.bank[id].explanation && !/^Answer key transcribed/i.test(data.bank[id].explanation)),
    `${cat2024VarcIds.length} explanation records`);
  const cat2020Varc = (n) => data.bank[`cat-pyq-2020-varc-${String(n).padStart(2, '0')}`];
  const cat2021Varc = (n) => data.bank[`cat-pyq-2021-varc-${String(n).padStart(2, '0')}`];
  check('CAT 2020 and 2021 VARC RC boundaries include all questions and exclude prior-passage spillover',
    cat2020Varc(1)?.passage && cat2020Varc(1).passage === cat2020Varc(5)?.passage &&
      cat2020Varc(14)?.passage === cat2020Varc(18)?.passage &&
      /Tang dynasty/.test(cat2020Varc(10)?.passage || '') &&
      !/pulse rates might have been the original settlers/i.test(cat2020Varc(10)?.passage || '') &&
      /The passage below is accompanied/.test(cat2021Varc(9)?.passage || '') &&
      !/personhood by bringing in a third category/i.test(cat2021Varc(9)?.passage || '') &&
      /The passage below is accompanied/.test(cat2021Varc(13)?.passage || '') &&
      !/restraints that could appear unreasonable/i.test(cat2021Varc(13)?.passage || '') &&
      [18, 19, 20, 21].every((n) => !cat2021Varc(n)?.passage),
    'CAT 2020 five-question RCs and CAT 2021 adjacent passages are correctly scoped');
  const catPassage = (year, section, number) => data.bank[
    `cat-pyq-${year}-${section}-${String(number).padStart(2, '0')}`
  ]?.passage;
  const sharedCatPassage = (year, section, first, last) => {
    const source = catPassage(year, section, first);
    return !!source && Array.from({ length: last - first + 1 }, (_, i) => first + i)
      .every((n) => catPassage(year, section, n) === source);
  };
  check('CAT VARC RC passage groups are shared within their verified boundaries only',
    sharedCatPassage(2020, 'varc', 1, 5) && sharedCatPassage(2020, 'varc', 6, 9) &&
      sharedCatPassage(2020, 'varc', 10, 13) && sharedCatPassage(2020, 'varc', 14, 18) &&
      sharedCatPassage(2021, 'varc', 1, 4) && sharedCatPassage(2021, 'varc', 5, 8) &&
      sharedCatPassage(2021, 'varc', 9, 12) && sharedCatPassage(2021, 'varc', 13, 16) &&
      sharedCatPassage(2023, 'varc', 1, 4) && sharedCatPassage(2023, 'varc', 5, 8) &&
      sharedCatPassage(2023, 'varc', 9, 12) && sharedCatPassage(2023, 'varc', 13, 16) &&
      sharedCatPassage(2024, 'varc', 1, 4) && sharedCatPassage(2024, 'varc', 6, 9) &&
      sharedCatPassage(2024, 'varc', 14, 17) && sharedCatPassage(2024, 'varc', 18, 21) &&
      !catPassage(2024, 'varc', 5) && !catPassage(2024, 'varc', 10) && !catPassage(2024, 'varc', 12) &&
      !catPassage(2024, 'varc', 13) && !catPassage(2024, 'varc', 22) && !catPassage(2024, 'varc', 24),
    'all declared RC ranges; self-contained 2024 VA items remain unlinked');
  check('CAT 2020–2023 DILR shared caselets and recovered exhibits reach every set question',
    sharedCatPassage(2020, 'dilr', 1, 4) && /Driver \| P1/.test(catPassage(2020, 'dilr', 1)) &&
      sharedCatPassage(2020, 'dilr', 5, 10) &&
      sharedCatPassage(2020, 'dilr', 11, 16) && /Student \| English/.test(catPassage(2020, 'dilr', 11)) &&
      sharedCatPassage(2020, 'dilr', 17, 20) && sharedCatPassage(2020, 'dilr', 21, 24) &&
      sharedCatPassage(2021, 'dilr', 1, 4) && sharedCatPassage(2021, 'dilr', 5, 10) && /Person — friends/.test(catPassage(2021, 'dilr', 5)) &&
      sharedCatPassage(2021, 'dilr', 11, 14) && /unit sale revenues/.test(catPassage(2021, 'dilr', 11)) &&
      sharedCatPassage(2021, 'dilr', 15, 20) &&
      sharedCatPassage(2023, 'dilr', 1, 5) && /Faculty members in a management school/.test(catPassage(2023, 'dilr', 1)) &&
      sharedCatPassage(2023, 'dilr', 6, 10) && sharedCatPassage(2023, 'dilr', 11, 15) &&
      sharedCatPassage(2023, 'dilr', 16, 20) && /Five restaurants, coded/.test(catPassage(2023, 'dilr', 16)) &&
      sharedCatPassage(2024, 'dilr', 1, 4) && sharedCatPassage(2024, 'dilr', 5, 9) &&
      sharedCatPassage(2024, 'dilr', 10, 14) && sharedCatPassage(2024, 'dilr', 15, 18) &&
      sharedCatPassage(2024, 'dilr', 19, 22),
    'complete shared-passage ranges; reconstructed exhibits retained');
  const cat2024StreamingIds = [14, 15, 16, 17].map((n) => `cat-pyq-2024-varc-${String(n).padStart(2, '0')}`);
  const cat2024StreamingPassage = data.bank[cat2024StreamingIds[0]]?.passage;
  check('CAT 2024 VARC streaming passage is shared only with Q14–Q17, not leaked from adjacent self-contained items',
    !data.bank['cat-pyq-2024-varc-11'].passage &&
      !data.bank['cat-pyq-2024-varc-12'].passage &&
      !data.bank['cat-pyq-2024-varc-13'].passage &&
      !!cat2024StreamingPassage && /HBO MAX/.test(cat2024StreamingPassage) &&
      /digital rights management/i.test(cat2024StreamingPassage) &&
      cat2024StreamingIds.every((id) => data.bank[id]?.passage === cat2024StreamingPassage) &&
      !data.bank['cat-pyq-2024-varc-18'].passage?.includes('HBO MAX'),
    cat2024StreamingPassage ? `${cat2024StreamingIds.length} shared RC questions; ${cat2024StreamingPassage.length} passage characters` : 'streaming passage missing');
  const cat2024DilrIds = data.papers.find((p) => p.id === 'cat-pyq-2024-slot-1').sections
    .find((s) => s.key === 'dilr').questionIds;
  check('CAT 2024 DILR all 22 scored questions have worked explanations',
    cat2024DilrIds.length === 22 && cat2024DilrIds.every((id) =>
      !data.bank[id].void && data.bank[id].explanation && !/^Answer key transcribed/i.test(data.bank[id].explanation)),
    `${cat2024DilrIds.length} explanation records`);
  const catSolvedPaperIds = [
    'cat-pyq-2018-slot-1-qa-tita-extract', 'cat-pyq-2019-slot-1-qa-tita-extract',
    'cat-pyq-2020-slot-1', 'cat-pyq-2021-slot-1', 'cat-pyq-2023-slot-1', 'cat-pyq-2024-slot-1',
  ];
  const catSolvedIds = catSolvedPaperIds.flatMap((paperId) => {
    const paper = data.papers.find((p) => p.id === paperId);
    return paper ? paper.sections.flatMap((section) => section.questionIds) : [];
  }).filter((id) => !data.bank[id].void);
  check('existing scored CAT items retain written explanations',
    catSolvedIds.length > 0 && catSolvedIds.every((id) =>
      data.bank[id].explanation && !/^Answer key transcribed/i.test(data.bank[id].explanation)),
    `${catSolvedIds.length} scored items`);
  const cat2024Election = data.bank['cat-pyq-2024-dilr-05'];
  const cat2024Quiet = data.bank['cat-pyq-2024-dilr-10'];
  const cat2024QuietQ14 = data.bank['cat-pyq-2024-dilr-14'];
  check('CAT 2024 DILR restores secondary-source election and QUIET caselets; removes stars spillover from Q14',
    !!cat2024Election && /caselet reconstructed in normalized form from the supplied CAT PYQ text export/.test(cat2024Election.passage) &&
      /20 times the sum/.test(cat2024Election.passage) &&
      [5, 6, 7, 8, 9].every((n) => data.bank[`cat-pyq-2024-dilr-${String(n).padStart(2, '0')}`].passage === cat2024Election.passage) &&
      !!cat2024Quiet && /shared QUIET tournament caselet reconstructed in normalized form from the supplied CAT PYQ text export/.test(cat2024Quiet.passage) &&
      /Round 8/.test(cat2024Quiet.passage) &&
      [10, 11, 12, 13, 14].every((n) => data.bank[`cat-pyq-2024-dilr-${String(n).padStart(2, '0')}`].passage === cat2024Quiet.passage) &&
      !!cat2024QuietQ14 && cat2024QuietQ14.prompt === 'What is the number of the team that played Team 6 in Round 3?' &&
      !cat2024QuietQ14.prompt.includes('Six web surfers'),
    cat2024QuietQ14 ? cat2024QuietQ14.prompt : 'caselet records missing');
  const cat2024QuietSchedule = [
    [[1, 2], [3, 5], [4, 6]], [[1, 5], [2, 3], [4, 6]],
    [[1, 2], [3, 4], [5, 6]], [[1, 3], [2, 6], [4, 5]],
    [[1, 4], [2, 5], [3, 6]], [[1, 6], [2, 4], [3, 5]],
    [[1, 3], [2, 6], [4, 5]], [[1, 4], [2, 5], [3, 6]],
  ];
  const quietPairCounts = new Map();
  const hasQuietPair = (roundIndex, a, b) => cat2024QuietSchedule[roundIndex]
    .some(([x, y]) => (x === a && y === b) || (x === b && y === a));
  cat2024QuietSchedule.forEach((round) => round.forEach(([a, b]) => {
    const pair = `${Math.min(a, b)}-${Math.max(a, b)}`;
    quietPairCounts.set(pair, (quietPairCounts.get(pair) || 0) + 1);
  }));
  const quietGroups = new Map([[1, 0], [5, 0], [6, 0], [2, 1], [3, 1], [4, 1]]);
  const quietCountsValid = [...quietPairCounts].every(([pair, count]) => {
    const [a, b] = pair.split('-').map(Number);
    return count === (quietGroups.get(a) === quietGroups.get(b) ? 1 : 2);
  }) && quietPairCounts.size === 15;
  check('CAT 2024 QUIET schedule satisfies all 8-round group/play-count constraints and keyed answers',
    quietCountsValid &&
      JSON.stringify(cat2024QuietSchedule[3]) === JSON.stringify(cat2024QuietSchedule[6]) &&
      JSON.stringify(cat2024QuietSchedule[4]) === JSON.stringify(cat2024QuietSchedule[7]) &&
      hasQuietPair(0, 4, 6) && hasQuietPair(1, 4, 6) && hasQuietPair(1, 1, 5) &&
      hasQuietPair(2, 3, 4) && hasQuietPair(5, 1, 6) &&
      hasQuietPair(7, 3, 6) && hasQuietPair(7, 2, 5) &&
      [10, 11, 12, 13, 14].every((n) => !!data.bank[`cat-pyq-2024-dilr-${String(n).padStart(2, '0')}`]) &&
      data.bank['cat-pyq-2024-dilr-10'].answerText === '8' &&
      data.bank['cat-pyq-2024-dilr-11'].answerText === '4' &&
      data.bank['cat-pyq-2024-dilr-12'].options[data.bank['cat-pyq-2024-dilr-12'].answer] === '5' &&
      data.bank['cat-pyq-2024-dilr-13'].answerText === '3' &&
      data.bank['cat-pyq-2024-dilr-14'].answerText === '5',
    `${quietPairCounts.size} distinct team pairings; 8 rounds`);
  const cat2024DailyLoss = data.bank['cat-pyq-2024-dilr-03'];
  check('CAT 2024 DILR daily-loss key follows the chart calculation, not a conflicting secondary answer label',
    !!cat2024DailyLoss && cat2024DailyLoss.answer === 0 && cat2024DailyLoss.options[0] === 'A' &&
      /18\.2%/.test(cat2024DailyLoss.explanation) && /answer label says B/.test(cat2024DailyLoss.explanation),
    cat2024DailyLoss ? `key=${cat2024DailyLoss.options[cat2024DailyLoss.answer]}; ${cat2024DailyLoss.explanation}` : 'question missing');
  const cat2023MultiKey = data.bank['cat-pyq-2023-dilr-07'];
  check('CAT 2023 DILR housing item accepts both IIM-accepted correct choices',
    !!cat2023MultiKey && !cat2023MultiKey.void &&
      JSON.stringify(cat2023MultiKey.answer) === '[0,2]' &&
      /Both D2 and B1 were accepted by IIM Lucknow/.test(cat2023MultiKey.explanation),
    cat2023MultiKey ? `void=${cat2023MultiKey.void}; keys=${JSON.stringify(cat2023MultiKey.answer)}` : 'question missing');
  const cat2024Margin = data.bank['cat-pyq-2024-dilr-09'];
  check('CAT 2024 DILR election margin key is independently derived across all campaign cases',
    !!cat2024Margin && cat2024Margin.options[cat2024Margin.answer] === '29%' &&
      /independently checks all campaign cases/.test(cat2024Margin.explanation),
    cat2024Margin ? `key=${cat2024Margin.options[cat2024Margin.answer]}; ${cat2024Margin.explanation}` : 'question missing');
  check('CAT 2020 DILR Q18 has the verified matching key and is scored',
    !!cat2020Recovered && !cat2020Recovered.void && cat2020Recovered.qtype === 'mcq' &&
      cat2020Recovered.answer === 1 && cat2020Recovered.options[1] === 'J',
    `answer=${cat2020Recovered && cat2020Recovered.answer}; void=${cat2020Voids.length}`);
  const cat2021DilrQ1 = data.bank['cat-pyq-2021-dilr-01'];
  const cat2021DilrSet = [1, 2, 3, 4].map((n) => data.bank[`cat-pyq-2021-dilr-${String(n).padStart(2, '0')}`]);
  check('CAT 2021 DILR sales set carries its graph and shared case text through all four questions',
    cat2021DilrSet.every((q) => q && /horizontal bars/i.test(q.passage || '') &&
      q.figures && q.figures.kind === 'cat-pyq-embedded-image' &&
      q.figures.spec.asset === 'cat2021-sales') &&
      cat2021DilrQ1.answer === 3 && cat2021DilrQ1.options[3] === '13.5',
    cat2021DilrQ1 ? `key=${cat2021DilrQ1.options[cat2021DilrQ1.answer]}; figure=${cat2021DilrQ1.figures && cat2021DilrQ1.figures.kind}` : 'question missing');
  const contaminatedTypedKeys = [
    ['cat-pyq-2020-dilr-16', '4'],
    ['cat-pyq-2021-dilr-10', '4'],
    ['cat-pyq-2021-dilr-14', '6'],
  ];
  check('CAT 2020/2021 short-answer keys stop before the next caselet',
    contaminatedTypedKeys.every(([id, answer]) => {
      const q = data.bank[id];
      return q && q.qtype === 'sa' && q.answerText === answer && !/Ten musicians|Ganga, Kaveri|A journal plans/i.test(q.answerText);
    }),
    contaminatedTypedKeys.map(([id]) => `${id}=${data.bank[id] && data.bank[id].answerText}`).join(' | '));
  const cat2021Qa1 = data.bank['cat-pyq-2021-qa-01'];
  check('CAT 2021 QA Q1 renders its rational expression with a superscript and explicit fraction',
    !!cat2021Qa1 && cat2021Qa1.prompt ===
      'f(x) = (x² + 2x − 15) / (x² − 7x − 18) is negative if and only if',
    cat2021Qa1 ? cat2021Qa1.prompt : 'question missing');
  const cat2021LogNotation = data.bank['cat-pyq-2021-qa-04'];
  check('CAT 2021 QA restores the OCR-dropped square root in the logarithm denominator',
    !!cat2021LogNotation && cat2021LogNotation.answerText === '99' &&
      cat2021LogNotation.prompt.includes('log₁₀(1 / √(1 − x²))') &&
      /source OCR flattened the square-root denominator/i.test(cat2021LogNotation.explanation) &&
      /100x=99/.test(cat2021LogNotation.explanation),
    cat2021LogNotation ? `${cat2021LogNotation.prompt} → ${cat2021LogNotation.answerText}` : 'question missing');
  const cat2024Sphere = data.bank['cat-pyq-2024-qa-06'];
  const cat2024Surd = data.bank['cat-pyq-2024-qa-08'];
  check('CAT 2024 QA restores OCR-lost radicals and independently derives the sphere volume and maximum surd form',
    !!cat2024Sphere && cat2024Sphere.answer === 1 && cat2024Sphere.options[1] === '1125π√2' &&
      /space diagonal.*450/s.test(cat2024Sphere.explanation) && /1125π√2/.test(cat2024Sphere.explanation) &&
      !!cat2024Surd && cat2024Surd.answer === 3 && cat2024Surd.options[3] === '18' &&
      /a\+b\+n values 18 and 4/i.test(cat2024Surd.explanation),
    `${cat2024Sphere ? cat2024Sphere.options.join(' | ') : 'sphere missing'}; ${cat2024Surd ? cat2024Surd.options.join(' | ') : 'surd missing'}`);
  const cat2024QaExpected = [
    ['01', '2π'], ['02', '−2/3'], ['03', '31'], ['04', '6'], ['05', '217'],
    ['06', '1125π√2'], ['07', '31'], ['08', '18'], ['09', '42'], ['10', '3'],
    ['11', '540'], ['12', '14'], ['13', '15'], ['14', '6'], ['15', '66'], ['16', '10'],
    ['17', '38'], ['18', '13.26'], ['19', '-194'], ['20', '1:80'], ['21', '12'], ['22', '4'],
  ];
  check('CAT 2024 QA all 22 answer values have worked derivations; the exponent OCR is repaired',
    cat2024QaExpected.every(([n, expected]) => {
      const q = data.bank[`cat-pyq-2024-qa-${n}`];
      return !!q && !q.void &&
        (q.qtype === 'sa' ? q.answerText === expected : q.options[q.answer] === expected) &&
        q.explanation && !q.explanation.startsWith('Answer key transcribed');
    }) && data.bank['cat-pyq-2024-qa-22'].prompt.startsWith('When 10¹⁰⁰ is divided by 7'),
    cat2024QaExpected.map(([n, expected]) => `${n}=${expected}`).join('; '));
  const cat2020QaExpected = [
    ['01', '21'], ['02', '20'], ['03', '12'], ['04', '67'], ['05', '36'], ['06', '0'],
    ['07', '90'], ['08', '6'], ['09', 'x^(7/2) / x^(2√3)'], ['10', '5544'], ['11', '1'], ['12', '20000'], ['13', '9'],
    ['14', '82'], ['15', '6'], ['16', '3'], ['17', '243'], ['18', '6π/25'], ['19', '12'],
    ['20', '46'], ['21', 'log2 (1/3)'], ['22', '3√π(5 + 12/π)'], ['23', '66'],
    ['24', '84'], ['25', '62'], ['26', '8'],
  ];
  const cat2020QaRestored = data.bank['cat-pyq-2020-qa-09'];
  check('CAT 2020 QA all 26 items have worked derivations; Q09 options are reconstructed and independently keyed',
    cat2020QaExpected.every(([n, expected]) => {
      const q = data.bank[`cat-pyq-2020-qa-${n}`];
      return !!q && !q.void && (q.qtype === 'sa' ? q.answerText === expected : q.options[q.answer] === expected) &&
        q.explanation && !q.explanation.startsWith('Answer key transcribed');
    }) && !!cat2020QaRestored && !cat2020QaRestored.void &&
      cat2020QaRestored.options.length === 4 && cat2020QaRestored.answer === 2,
    `${cat2020QaExpected.map(([n, expected]) => `${n}=${expected}`).join(', ')}; Q09=${cat2020QaRestored && cat2020QaRestored.options[cat2020QaRestored.answer]}`);
  const cat2021QaExpected = [
    ['01', '-5 < x < -2 or 3 < x < 9'], ['02', '19'], ['03', '127'], ['04', '99'],
    ['05', '13'], ['06', '2 √6'], ['07', '18'], ['08', '17'], ['09', '1000'],
    ['10', '931.72'], ['11', '200'], ['12', '32'], ['13', '47'], ['14', '120'],
    ['15', '√13'], ['16', '35'], ['17', '11 : 3'], ['18', '6119'], ['19', '7'],
    ['20', '70'], ['21', '190'], ['22', '2'],
  ];
  check('CAT 2021 QA all 22 answers have worked derivations matching the answer crosswalk',
    cat2021QaExpected.every(([n, expected]) => {
      const q = data.bank[`cat-pyq-2021-qa-${n}`];
      return !!q && (q.qtype === 'sa' ? q.answerText === expected : q.options[q.answer] === expected) &&
        q.explanation && !q.explanation.startsWith('Answer key transcribed');
    }),
    cat2021QaExpected.map(([n, expected]) => `${n}=${expected}`).join(', '));
  const cat2023QaExpected = [
    ['01', '1'], ['02', '3√7'], ['03', '15'], ['04', '10'], ['05', '3'], ['06', '2'],
    ['07', '6'], ['08', '21'], ['09', '24/11'], ['10', '26%'], ['11', '5 : 9'], ['12', '47%'], ['13', '100'],
    ['14', '27'], ['15', '972'], ['16', '20808'], ['17', '(6, 3)'], ['18', '8 : 5'],
    ['19', '2'], ['20', '738'], ['21', 'y, x, and z are in arithmetic progression'], ['22', '19'],
  ];
  const cat2023QaClock = data.bank['cat-pyq-2023-qa-09'];
  check('CAT 2023 QA all 22 items have independently worked explanations, including the restored clock choices',
    cat2023QaExpected.every(([n, expected]) => {
      const q = data.bank[`cat-pyq-2023-qa-${n}`];
      return !!q && (q.qtype === 'sa' ? q.answerText === expected : q.options[q.answer] === expected) &&
        q.explanation && !q.explanation.startsWith('Answer key transcribed');
    }) && !!cat2023QaClock && !cat2023QaClock.void && cat2023QaClock.options[cat2023QaClock.answer] === '24/11',
    `${cat2023QaExpected.map(([n, expected]) => `${n}=${expected}`).join(', ')}; Q09 key=${cat2023QaClock && cat2023QaClock.options[cat2023QaClock.answer]}`);
  const cat2021Graph = window.ORBIT_FIGURES &&
    window.ORBIT_FIGURES.render('cat-pyq-embedded-image', { asset: 'cat2021-sales' }, 'CAT 2021 Slot 1 sales graph');
  const cat2023HouseSet = [6, 7, 8, 9, 10].map((n) => data.bank[`cat-pyq-2023-dilr-${String(n).padStart(2, '0')}`]);
  check('CAT 2023 DILR housing set shows the shared layout through Q10',
    cat2023HouseSet.every((q) => q && /housing complex/i.test(q.passage || '') &&
      q.figures && q.figures.spec.asset === 'cat2023-houses'),
    cat2023HouseSet.map((q) => q && Boolean(q.passage)).join(','));
  const cat2024GraphQuestions = ['cat-pyq-2024-dilr-01', 'cat-pyq-2024-dilr-15', 'cat-pyq-2024-dilr-19'];
  const cat2024GraphAssets = ['cat2024-candlesticks', 'cat2024-stars', 'cat2024-countries'];
  check('CAT 2024 DILR chart-based sets all carry their source exhibits',
    cat2024GraphQuestions.every((id, i) => data.bank[id] && data.bank[id].figures &&
      data.bank[id].figures.spec.asset === cat2024GraphAssets[i]),
    cat2024GraphQuestions.map((id) => data.bank[id] && data.bank[id].figures && data.bank[id].figures.spec.asset).join(', '));
  const cat2025GraphQuestions = [
    ['cat-pyq-2025-slot-1-dilr-43', ['cat2025-tariff-radar', 'cat2025-tariffs']],
    ['cat-pyq-2025-slot-2-dilr-39', ['cat2025-research']],
    ['cat-pyq-2025-slot-3-dilr-34', ['cat2025-puzzle-progress']],
  ];
  check('CAT 2025 DILR chart sets carry their figures while remaining unscored',
    cat2025GraphQuestions.every(([id, assets]) => {
      const q = data.bank[id];
      const figures = Array.isArray(q && q.figures) ? q.figures : [q && q.figures];
      return q && q.void && figures.map((f) => f && f.spec.asset).join('|') === assets.join('|');
    }),
    cat2025GraphQuestions.map(([id]) => id).join(', '));
  const catFigureAssets = [
    ['cat2021-sales', 'image/png'], ['cat2023-houses', 'image/jpeg'],
    ['cat2024-candlesticks', 'image/png'], ['cat2024-stars', 'image/png'],
    ['cat2024-countries', 'image/png'], ['cat2025-tariffs', 'image/png'],
    ['cat2025-tariff-radar', 'image/png'], ['cat2025-research', 'image/png'],
    ['cat2025-puzzle-progress', 'image/png'],
  ];
  check('all restored CAT figures are accessible embedded images, not remote dependencies',
    catFigureAssets.every(([asset, mime]) => {
      const figure = window.ORBIT_FIGURES && window.ORBIT_FIGURES.render('cat-pyq-embedded-image', { asset });
      const image = figure && figure.querySelector('img');
      return image && image.src.startsWith(`data:${mime};base64,`) && image.alt.length > 20;
    }),
    catFigureAssets.map(([asset]) => asset).join(', '));
  check('CAT 2021 sales graph renders its accessibility description',
    !!cat2021Graph && !!cat2021Graph.querySelector('img') &&
      cat2021Graph.querySelector('img').src.startsWith('data:image/png;base64,') &&
      /2019 sales/i.test(cat2021Graph.querySelector('img').alt),
    cat2021Graph ? cat2021Graph.querySelector('img').src.slice(0, 30) : 'figure renderer missing');
  const cat2020Qa2 = data.bank['cat-pyq-2020-qa-02'];
  check('CAT 2020 QA Q2 keeps numeric choices instead of dropping them as page numbers',
    !!cat2020Qa2 && cat2020Qa2.options.join('|') === '0|40|10|20' && cat2020Qa2.answer === 3,
    cat2020Qa2 ? cat2020Qa2.options.join(' | ') : 'question missing');
  const cat2020Qa6 = data.bank['cat-pyq-2020-qa-06'];
  const cat2020Qa11 = data.bank['cat-pyq-2020-qa-11'];
  const cat2020Qa21 = data.bank['cat-pyq-2020-qa-21'];
  check('CAT 2020 QA restores flattened powers/fractions and explains the verified answers',
    !!cat2020Qa6 && /2ˣ \+ 2⁻ˣ = 2 − \(x − 2\)²/.test(cat2020Qa6.prompt) &&
      cat2020Qa6.options[cat2020Qa6.answer] === '0' && /cannot be equal/.test(cat2020Qa6.explanation) &&
      !!cat2020Qa11 && /\(x \+ 1\/x\)²/.test(cat2020Qa11.prompt) && cat2020Qa11.answerText === '1' &&
      /single solution x = 1/.test(cat2020Qa11.explanation) &&
      !!cat2020Qa21 && /2\^\(y² log₃ 5\) = 5\^\(log₂ 3\)/.test(cat2020Qa21.prompt) &&
      cat2020Qa21.options[cat2020Qa21.answer] === 'log2 (1/3)' && /y < 0/.test(cat2020Qa21.explanation),
    `${cat2020Qa6 ? cat2020Qa6.prompt : 'Q6 missing'}; ${cat2020Qa11 ? cat2020Qa11.prompt : 'Q11 missing'}; ${cat2020Qa21 ? cat2020Qa21.prompt : 'Q21 missing'}`);
  const cat2020Qa10 = data.bank['cat-pyq-2020-qa-10'];
  const cat2020DilrQ1 = data.bank['cat-pyq-2020-dilr-01'];
  check('CAT 2020 source page-number debris is removed from the answer choices',
    !!cat2020Qa10 && cat2020Qa10.options.join('|') === '5544|4466|4864|5050' && cat2020Qa10.answer === 0 &&
      !!cat2020DilrQ1 && cat2020DilrQ1.options.join('|') === '3.4|3.6|3.8|3.2' && cat2020DilrQ1.answer === 1,
    `${cat2020Qa10 ? cat2020Qa10.options.join('|') : 'QA Q10 missing'}; ${cat2020DilrQ1 ? cat2020DilrQ1.options.join('|') : 'DILR Q1 missing'}`);
  const cat2020DilrExpected = [
    ['01', '3.6'], ['02', '3.0'], ['03', '1700'], ['04', '1960'], ['05', '2015'],
    ['06', 'D had a contract with Y in 2019'], ['07', '3'], ['08', 'Exactly 3'],
    ['09', 'A and B only'], ['10', 'A, B, W, and X'], ['11', 'Carl'], ['12', 'Esha and Foni'],
    ['13', 'Alva and Deep'], ['14', 'Bithi and one out of Alva and Deep'], ['15', '3'], ['16', '4'],
    ['17', 'H'], ['18', 'J'], ['19', 'C and E'], ['20', 'E, F and H'], ['21', '340'],
    ['22', '10'], ['23', '150'], ['24', '325'],
  ];
  check('CAT 2020 DILR all 24 worked explanations match the content-based answer crosswalk',
    cat2020DilrExpected.every(([n, expected]) => {
      const q = data.bank[`cat-pyq-2020-dilr-${n}`];
      return !!q && (q.qtype === 'sa' ? q.answerText === expected : q.options[q.answer] === expected) &&
        q.explanation && !q.explanation.startsWith('Answer key transcribed');
    }),
    cat2020DilrExpected.map(([n, expected]) => `${n}=${expected}`).join(', '));
  check('CAT 2020 DILR Venn Q23 derives BD-only after subtracting every other B region',
    /B-only 20, AB-only 20, BC-only 20, ABC-only 40, ABD-only 30, BCD-only 10, and all-four 50/.test(
      data.bank['cat-pyq-2020-dilr-23']?.explanation || ''),
    data.bank['cat-pyq-2020-dilr-23']?.explanation || 'question missing');
  const cat2020DriverPassage = data.bank['cat-pyq-2020-dilr-01'] && data.bank['cat-pyq-2020-dilr-01'].passage;
  const cat2020MarksPassage = data.bank['cat-pyq-2020-dilr-11'] && data.bank['cat-pyq-2020-dilr-11'].passage;
  const cat2020DILRTableItems = [1, 2, 3, 4, 11, 12, 13, 14, 15, 16].map((n) => data.bank[`cat-pyq-2020-dilr-${String(n).padStart(2, '0')}`]);
  const cat2020DriverFigure = data.bank['cat-pyq-2020-dilr-01'] && data.bank['cat-pyq-2020-dilr-01'].figures;
  const cat2020MarksFigure = data.bank['cat-pyq-2020-dilr-11'] && data.bank['cat-pyq-2020-dilr-11'].figures;
  check('CAT 2020 DILR restores source-backed driver/marks grids, draws them, and independently explains all set answers',
    !!cat2020DriverPassage && /Arun \| — \| — \| — \| 4 \| — \| ₹1000/.test(cat2020DriverPassage) &&
      /secondary Apti4all table image/.test(cat2020DriverPassage) &&
      cat2020DriverFigure && cat2020DriverFigure.kind === 'data-table' &&
      cat2020DriverFigure.spec.columns[0] === 'Driver' && cat2020DriverFigure.spec.rows[0][0] === 'Arun' &&
      /secondary Apti4all source/.test(cat2020DriverFigure.spec.caption) &&
      !!cat2020MarksPassage && /Alva \| 80 \| 75 \| 70 \| 75 \| 60/.test(cat2020MarksPassage) &&
      /secondary CAT 2020 DILR table images/.test(cat2020MarksPassage) &&
      cat2020MarksFigure && cat2020MarksFigure.kind === 'data-table' &&
      cat2020MarksFigure.spec.columns[0] === 'Student' && cat2020MarksFigure.spec.rows[0].join('|') === 'Alva|80|75|70|75|60' &&
      /secondary CAT 2020 DILR source images/.test(cat2020MarksFigure.spec.caption) &&
      cat2020DILRTableItems.every((q) => q && q.explanation && !q.explanation.startsWith('Answer key transcribed')),
    `${cat2020DILRTableItems.map((q) => q && q.id).join(', ')}; driver=${cat2020DriverPassage ? cat2020DriverPassage.slice(-100) : 'missing'}; marks=${cat2020MarksPassage ? cat2020MarksPassage.slice(-100) : 'missing'}`);
  const cat2020Varc13 = data.bank['cat-pyq-2020-varc-13'];
  check('CAT 2020 VARC Tang textile question reconciles reordered source options and scores cutting a new bolt',
    !!cat2020Varc13 && !cat2020Varc13.void && cat2020Varc13.answer === 0 &&
      cat2020Varc13.options[0] === 'Cutting one-eighth of the fabric from a new bolt to pay the amount.' &&
      /Careers360 keys its A/.test(cat2020Varc13.explanation) && /Apti4all's option D/.test(cat2020Varc13.explanation),
    cat2020Varc13 ? `${cat2020Varc13.void ? 'void' : 'scored'} · ${cat2020Varc13.explanation}` : 'question missing');
  const cat2020VarcExpected = [
    ['01', 'Both prioritise individual autonomy; but the former also emphasise mutual dependence, while the latter do not do so.'],
    ['02', 'The popular perception of anarchism as espousing lawlessness and violence comes from a mainstream mistrust of collectivism.'],
    ['03', 'They are all opposed to the centralisation of power in the state.'],
    ['04', 'The new ruling class rode to power on the strength of the workers’ revolutionary anger, but then turned to oppress that very class.'],
    ['05', 'Anarchism, State, Individual, Freedom.'],
    ['06', 'The call tempo of individual immigrant male seals changed to match the average tempo of resident male seals in the host colony.'],
    ['07', 'the influx of new northern elephant seals into Año Nuevo Island would have soon made the call pulse rate of its male seals exceed that of those at Isla Guadalupe.'],
    ['08', 'The calls have transformed from exhibiting simple composition, less individual variety, and great regional variety to complex composition, great individual variety, and less regional variety.'],
    ['09', 'the male northern elephant seals of Isla Guadalupe with faster call pulse rates might have been the original settlers of the southern rookeries.'],
    ['10', 'Currency usage was similar to that of modern times.'], ['11', 'it is undergoing transformation.'],
    ['12', 'reliable transportation.'], ['13', 'Cutting one-eighth of the fabric from a new bolt to pay the amount.'], ['14', '“Bad grammar produces bad sentences.”'],
    ['15', 'Perish the thought that complete sentences necessarily need nouns and verbs!'],
    ['16', 'the primary purpose of grammar is to ensure that sentences remain simple.'],
    ['17', 'Take any vegetable, put some spices in it, and you have a dish.'],
    ['18', 'The availability of language software that will standardise the rules of grammar as an aid to writers.'],
    ['19', 'CABD'], ['20', 'Biologists have questioned the long-standing view that ‘intelligence’ is a single entity and the attempts to estimate it\'s heritability.'],
    ['21', 'ADCB'], ['22', 'Movies and televisions have led to the belief that the use of forensic phonetics in legal investigations is robust and fool proof.'],
    ['23', 'Europe has chosen to lower political and economic heterogeneity, in order to adapt itself to an emerging multi-polar world.'],
    ['24', 'ACBD'], ['25', '3'], ['26', '3'],
  ];
  check('CAT 2020 VARC all 26 items have worked derivations and source-choice mappings',
    cat2020VarcExpected.every(([n, expected]) => {
      const q = data.bank[`cat-pyq-2020-varc-${n}`];
      return !!q && !q.void && (q.qtype === 'sa' ? q.answerText === expected : q.options[q.answer] === expected) &&
        q.explanation && !q.explanation.startsWith('Answer key transcribed');
    }),
    `${cat2020VarcExpected.length} keyed answers with worked explanations`);
  const cat2020Varc26 = data.bank['cat-pyq-2020-varc-26'];
  check('CAT 2020 VARC Q26 treats five odd-one-out sentences as typed answer data',
    !!cat2020Varc26 && cat2020Varc26.qtype === 'sa' && cat2020Varc26.answerText === '3' &&
      !cat2020Varc26.void && !cat2020Varc26.options && /E\. Slave-owners/.test(cat2020Varc26.prompt),
    cat2020Varc26 ? `${cat2020Varc26.qtype} · ${cat2020Varc26.answerText}` : 'question missing');
  const cat2023DilrQ5 = data.bank['cat-pyq-2023-dilr-05'];
  check('CAT 2023 DILR Q5 ignores the next set heading as an option',
    !!cat2023DilrQ5 && cat2023DilrQ5.options.join('|') ===
      'Neither statement A nor statement B|Both statements A and B|Only statement A|Only statement B',
    cat2023DilrQ5 ? cat2023DilrQ5.options.join(' | ') : 'question missing');
  const cat2023DilrSolved = [
    ['01', 'Prof. Pakrasi and Prof. Qureshi'], ['02', '9'],
    ['03', 'Both statements A and B'], ['04', 'It was either Prof. Ramaswamy or Prof. Samuel.'],
    ['05', 'Only statement B'], ['06', '3'], ['08', 'Either 2 or 3'],
    ['09', '21'], ['10', 'E1'], ['11', '0'], ['12', '200'], ['13', '9:45am'],
    ['14', "The application process of Mahira started after Nandini's."], ['15', '2 : 05 pm'],
    ['16', '0'], ['17', '0'], ['18', '3'],
    ['19', '4'], ['20', 'R4'],
  ];
  check('CAT 2023 DILR all four sets have independently worked answers for each scored item',
    cat2023DilrSolved.every(([n, expected]) => {
      const q = data.bank[`cat-pyq-2023-dilr-${n}`];
      return !!q && !q.void &&
        (q.qtype === 'sa' ? q.answerText === expected : q.options[q.answer] === expected) &&
        q.explanation && !q.explanation.startsWith('Answer key transcribed');
    }),
    cat2023DilrSolved.map(([n, expected]) => `${n}=${expected}`).join('; '));
  const cat2023DilrPaper = data.papers.find((paper) => paper.id === 'cat-pyq-2023-slot-1');
  check('CAT 2023 DILR audit cites the additional 2IIM secondary question/exhibit source',
    !!cat2023DilrPaper && cat2023DilrPaper.sourceIds.includes('cat-2iim-cat-2023-dilr') &&
      data.sources.some((source) => source.id === 'cat-2iim-cat-2023-dilr' && /secondary source/.test(source.label)),
    cat2023DilrPaper ? cat2023DilrPaper.sourceIds.join(', ') : 'CAT 2023 paper missing');
  const catScoredMcqs = Object.values(data.bank).filter((q) =>
    /^CAT 20\d\d/.test(q.topic || '') && q.qtype === 'mcq' && !q.void);
  check('scored CAT PYQs have four or five source options and an in-range key',
    catScoredMcqs.every((q) => Array.isArray(q.options) && q.options.length >= 4 && q.options.length <= 5 &&
      q.options.every((option,i) => String(option).trim() || (q.optionImages?.[i]?.length > 0)) &&
      (Number.isInteger(q.answer) && q.answer >= 0 && q.answer < q.options.length ||
        Array.isArray(q.answer) && q.answer.length >= 2 && new Set(q.answer).size === q.answer.length &&
          q.answer.every(i => Number.isInteger(i) && i >= 0 && i < q.options.length))),
    `${catScoredMcqs.length} scored MCQs`);
  const cat2023Q5 = data.bank['cat-pyq-2023-varc-05'];
  check('CAT 2023 VARC Q5 cleanly separates its stem and keys the geography-based explanation',
    !!cat2023Q5 && cat2023Q5.answer === 1 &&
      cat2023Q5.prompt === 'The examples of the Inuit and Aboriginal Australians are offered in the passage to show:' &&
      cat2023Q5.options.length === 4 && cat2023Q5.options[3].includes('human resourcefulness') &&
      !cat2023Q5.options[3].includes('Question 6'),
    cat2023Q5 ? cat2023Q5.options.join(' | ') : 'question missing');
  const cat2023DilrQ10 = data.bank['cat-pyq-2023-dilr-10'];
  const cat2024DilrQ9 = data.bank['cat-pyq-2024-dilr-09'];
  check('CAT 2023 DILR Q10 does not absorb the next caselet',
    !!cat2023DilrQ10 && cat2023DilrQ10.options.join('|') === 'E2|F2|E1|F1',
    cat2023DilrQ10 ? cat2023DilrQ10.options.join(' | ') : 'question missing');
  check('CAT 2024 DILR Q9 has four clean percentage choices',
    !!cat2024DilrQ9 && cat2024DilrQ9.options.join('|') === '29%|26%|20%|28%',
    cat2024DilrQ9 ? cat2024DilrQ9.options.join(' | ') : 'question missing');
  const cat2024Qa2 = data.bank['cat-pyq-2024-qa-02'];
  check('CAT 2024 QA Q2 restores the flattened final fraction and preserves source choice D',
    !!cat2024Qa2 && cat2024Qa2.options.join('|') === '3/4|-3/2|3/2|−2/3' && cat2024Qa2.answer === 3 &&
      /choice D/.test(cat2024Qa2.explanation),
    cat2024Qa2 ? `${cat2024Qa2.options.join(' | ')}; answer=${cat2024Qa2.answer}` : 'question missing');
  const catMathAudit = [
    ['cat-pyq-2020-qa-09', '4096⁽⁷⁺⁴√³⁾'],
    ['cat-pyq-2023-qa-02', '√(5x + 9) + √(5x − 9)'],
    ['cat-pyq-2023-qa-04', 'logₓ(x² + 12) = 4'],
    ['cat-pyq-2023-qa-17', 'x² + y² + 4x − 6y − 3 = 0'],
    ['cat-pyq-2023-qa-21', '1/(√y + √z)'],
    ['cat-pyq-2020-qa-15', '(x² − 7x + 11)^(x² − 13x + 42)'],
    ['cat-pyq-2020-dilr-01', 'If Damodaran does not get a bonus'],
    ['cat-pyq-2020-qa-10', 'The mean of all 4 digit even natural numbers'],
    ['cat-pyq-2021-qa-04', 'log₁₀√(1 + x)'],
    ['cat-pyq-2021-qa-22', 'xₙ₊₂ = (1 + xₙ₊₁) / xₙ'],
    ['cat-pyq-2024-qa-01', '−4 ≤ x² + y²'],
    ['cat-pyq-2024-qa-05', 'aₙ = ⌊√n⌋'],
    ['cat-pyq-2024-qa-19', 'x₁₀₀'],
  ];
  const catMathOptionsOk = data.bank['cat-pyq-2020-qa-15'] &&
    data.bank['cat-pyq-2020-qa-15'].options.join('|') === '6|2|4|8' &&
    data.bank['cat-pyq-2024-qa-10'] && data.bank['cat-pyq-2024-qa-10'].options.join('|') === '1|3|1/4|1/3' &&
    data.bank['cat-pyq-2024-qa-10'].answer === 1 &&
    /choice B/.test(data.bank['cat-pyq-2024-qa-10'].explanation) &&
    data.bank['cat-pyq-2023-qa-21'] && data.bank['cat-pyq-2023-qa-21'].options.length === 4 &&
    data.bank['cat-pyq-2023-qa-21'].answer === 2;
  check('CAT 2020–2024 QA math audit renders powers, roots, indices, inequalities, and repaired choices cleanly',
    catMathAudit.every(([id, fragment]) => data.bank[id] && data.bank[id].prompt.includes(fragment)) && catMathOptionsOk,
    `${catMathAudit.map(([id, fragment]) => `${id}: ${data.bank[id] && data.bank[id].prompt.includes(fragment)}`).join('; ')}; options repaired=${Boolean(catMathOptionsOk)}`);
  const cat2025VarcQ14 = data.bank['cat-pyq-2025-slot-3-varc-14'];
  const cat2025VarcQ20 = data.bank['cat-pyq-2025-slot-3-varc-20'];
  const cat2025DilrQ33 = data.bank['cat-pyq-2025-slot-2-dilr-33'];
  const cat2025Slot2Qa47 = data.bank['cat-pyq-2025-slot-2-qa-47'];
  const cat2025Slot3Qa47 = data.bank['cat-pyq-2025-slot-3-qa-47'];
  check('CAT 2025 math questions with OCR-scrambled choice runs do not leak options into the stem',
    !!cat2025Slot2Qa47 && !!cat2025Slot3Qa47 && cat2025Slot2Qa47.void && cat2025Slot3Qa47.void &&
      /choices could not be reliably reconstructed/i.test(cat2025Slot2Qa47.prompt) &&
      /choices could not be reliably reconstructed/i.test(cat2025Slot3Qa47.prompt) &&
      !cat2025Slot2Qa47.options && !cat2025Slot3Qa47.options,
    `${cat2025Slot2Qa47 && cat2025Slot2Qa47.prompt} | ${cat2025Slot3Qa47 && cat2025Slot3Qa47.prompt}`);
  check('CAT 2025 Slot 2 DILR Q33 keeps answer choices separate from worked-table text',
    !!cat2025DilrQ33 && cat2025DilrQ33.options.join('|') === '54|60|45|80' &&
      cat2025DilrQ33.options.every((option) => !/table in explanation/i.test(option)),
    cat2025DilrQ33 ? cat2025DilrQ33.options.join(' | ') : 'question missing');
  check('CAT 2025 Slot 3 VARC Q14 stops before the next question directions',
    !!cat2025VarcQ14 && cat2025VarcQ14.options.length === 4 &&
      cat2025VarcQ14.options.every((option) => !/DIRECTIONS/i.test(option)) &&
      cat2025VarcQ14.options[3].endsWith('Quarter century'),
    cat2025VarcQ14 ? cat2025VarcQ14.options.join(' | ') : 'question missing');
  check('CAT 2025 Slot 3 VARC Q20 has only its four position choices',
    !!cat2025VarcQ20 && cat2025VarcQ20.options.join('|') === 'Option 3|Option 4|Option 1|Option 2' &&
      cat2025VarcQ20.options.every((option) => !/DIRECTIONS/i.test(option)),
    cat2025VarcQ20 ? cat2025VarcQ20.options.join(' | ') : 'question missing');
  const cat2025VarcQ15 = data.bank['cat-pyq-2025-slot-3-varc-15'];
  check('CAT 2025 Slot 3 VARC Q15 is represented as an unscored typed para-jumble',
    !!cat2025VarcQ15 && cat2025VarcQ15.qtype === 'sa' && cat2025VarcQ15.void &&
      cat2025VarcQ15.prompt.startsWith('The effigy of a candidate') &&
      /properly sequenced/i.test(cat2025VarcQ15.passage || ''),
    cat2025VarcQ15 ? `${cat2025VarcQ15.qtype}: ${cat2025VarcQ15.prompt.slice(0, 80)}` : 'question missing');
  check('original CAT-pattern mock remains separate from CAT PYQs',
    catOriginals.length > 0 && catOriginals.every((p) => !/previous year/i.test(p.exam || '')),
    catOriginals.map((p) => p.title).join(' | '));

  // ---- homepage -------------------------------------------------------- //
  check('hero renders', /A big goal/i.test(text(document.querySelector('#hero-heading'))));
  // The Mock card is three rows, not one option with a description. Assert the
  // rows a student needs, and that the card still says what it holds.
  const cardRows = [...document.querySelectorAll('.mock-menu .mock-option strong')].map(n => text(n));
  check('mock card offers Full Length, Sectional and Previous Year',
    ['Full Length', 'Sectional', 'Previous Year'].every(n => cardRows.includes(n)), cardRows.join(' | '));
  check('no "no mock content" placeholder', !/No mock content added/.test(text(document.querySelector('#mock-note'))));

  // planner round-trip
  click(document.querySelector('#exam-date-button'));
  await wait(10);
  const examDialog = document.querySelector('#exam-dialog');
  check('exam-date dialog opens', examDialog.hasAttribute('open'));
  const dateInput = document.querySelector('#exam-date');
  dateInput.value = '2027-06-15';
  document.querySelector('#exam-form').dispatchEvent(new window.Event('submit', { bubbles: true, cancelable: true }));
  await wait(10);
  check('countdown shows a number', /^\d+$/.test(text(document.querySelector('#countdown'))), text(document.querySelector('#countdown')));

  // ---- mock library ---------------------------------------------------- //
  click(document.querySelector('#mock-option'));
  await wait(30);
  const dialog = document.querySelector('#mock-dialog');
  check('mock library opens', dialog.hasAttribute('open'));
  const cards = body().querySelectorAll('.mx-card');
  // All Mocks is the pattern-mock library. The real papers sit on their own
  // Previous Year shelf and are deliberately not listed here, so this counts
  // what the tab promises rather than every paper in the bank.
  const isPyp = (p) => /previous year/i.test(p.exam || '');
  const mockPapers = data.papers.filter((p) => !isPyp(p));
  check('All Mocks shows every pattern mock and no real paper',
    cards.length === mockPapers.length && cards.length < data.papers.length,
    `${cards.length} cards, ${mockPapers.length} pattern mocks, ${data.papers.length} in the bank`);

  // ---- open an Indore paper --------------------------------------------- //
  // Every Indore paper in the library now opens on QA (SA): that is how the
  // real 2021 to 2026 papers are laid out, and the 2019 and 2020 papers are
  // adapted onto the same locked order so the runner has one shape to drive.
  // The test therefore starts on the short-answer section of a 90-question
  // paper and switches to the 30-question MCQ section by tab, which exercises
  // the section lock as well as the number pad.
  const indoreCard = [...body().querySelectorAll('.mx-card')].find((c) => {
    const secs = text(c.querySelector('.mx-sections') || c);
    return /Indore/.test(text(c)) && /^QA \(SA\) 15 /.test(secs);
  });
  check('Indore paper with a 15-item SA section present', !!indoreCard,
    [...cards].map((c) => text(c.querySelector('.mx-sections') || c)).slice(0, 4).join(' // '));
  const startPaper = indoreCard && buttonByText(indoreCard, /Start paper|Resume attempt/);
  click(startPaper);
  await wait(30);
  check('instructions screen shown', /INSTRUCTIONS/i.test(text(document.querySelector('#mock-dialog-eyebrow'))), text(document.querySelector('#mock-dialog-eyebrow')));
  check('instruction table lists sections', body().querySelectorAll('.mx-table tbody tr').length === 3, String(body().querySelectorAll('.mx-table tbody tr').length));
  const beginBtn = buttonByText(body(), /Begin test/);
  check('begin button starts disabled', beginBtn && beginBtn.disabled === true);
  document.querySelector('#mx-agree').checked = true;
  radio(document.querySelector('#mx-agree'));
  await wait(5);
  check('begin enabled after agreeing', beginBtn.disabled === false);

  // ---- attempt --------------------------------------------------------- //
  click(beginBtn);
  await wait(60);
  const prompt = text(document.querySelector('.mx-prompt'));
  check('first question rendered', prompt.length > 10, prompt.slice(0, 50));
  check('short-answer section shows a typed input', !!document.querySelector('.mx-sa-input'));
  click(themeToggle);
  const examPromptColor = window.getComputedStyle(document.querySelector('.mx-prompt')).color;
  const answerInput = document.querySelector('.mx-sa-wrap .mx-sa-input');
  check('dark exam question text stays readable on the dark question card',
    examPromptColor === 'rgb(232, 240, 232)', examPromptColor);
  check('dark exam numeric input has a readable light foreground',
    window.getComputedStyle(answerInput).color === 'rgb(242, 247, 241)');
  const numpadKey = document.querySelector('.mx-numpad-key');
  const numpadBackground = window.getComputedStyle(numpadKey).backgroundColor;
  check('dark exam keypad uses the matching dark surface palette',
    numpadBackground === 'rgb(51, 66, 56)', numpadBackground || 'no computed background');
  click(themeToggle);
  check('short-answer section shows no options', document.querySelectorAll('.mx-option input[type=radio]').length === 0,
    String(document.querySelectorAll('.mx-option input[type=radio]').length));
  check('palette lists section questions', document.querySelectorAll('.mx-palette-item').length === 15,
    String(document.querySelectorAll('.mx-palette-item').length));
  check('section timer running', /^\d\d:\d\d$/.test(text(document.querySelector('#mx-sec-timer'))), text(document.querySelector('#mx-sec-timer')));
  check('total timer running', /\d\d:\d\d/.test(text(document.querySelector('#mx-total-timer'))), text(document.querySelector('#mx-total-timer')));

  // answer question 1 on the number pad, save, confirm the palette updates
  const sa = document.querySelector('.mx-sa-input');
  sa.value = '0';
  sa.dispatchEvent(new window.Event('input', { bubbles: true }));
  await wait(5);
  const saveNext = buttonByText(document, /Save & next/);
  check('save & next present', !!saveNext);
  click(saveNext);
  await wait(30);
  check('advanced to question 2', /Question 2 of 15/.test(text(document.querySelector('.mx-question-bar'))),
    text(document.querySelector('.mx-question-bar')));
  check('palette marks answered question', document.querySelectorAll('.mx-palette-item.answered').length === 1,
    String(document.querySelectorAll('.mx-palette-item.answered').length));

  // ---- the on-screen calculator ----------------------------------------- //
  // IPMAT Indore provides a basic calculator in both the MCQ and the
  // short-answer sections. It has to be reachable from the toolbar, has to do
  // the exam's arithmetic (left to right, and % against the running total),
  // and has to survive Save & Next, which re-renders the whole question.
  const calcBtn = document.querySelector('#mx-calc-toggle');
  check('calculator button on the exam toolbar', !!calcBtn, String(!!calcBtn));
  const calcPanel = () => document.querySelector('.mx-calc');
  check('calculator starts closed', calcPanel() && !calcPanel().classList.contains('is-open'));
  click(calcBtn);
  await wait(20);
  check('calculator opens', calcPanel().classList.contains('is-open'));
  check('calculator says it is open', calcBtn.getAttribute('aria-expanded') === 'true',
    calcBtn.getAttribute('aria-expanded'));
  const calcKeys = [...calcPanel().querySelectorAll('.mx-calc-key')];
  check('calculator has the exam key set', calcKeys.length === 29, String(calcKeys.length));
  const key = (k) => calcPanel().querySelector(`[data-key="${k}"]`);
  const type = (seq) => seq.split(' ').forEach((k) => click(key(k)));
  type('2 5 0 + 1 5 % =');
  check('250 + 15% is 287.5', text(calcPanel().querySelector('.mx-calc-out')) === '287.5',
    text(calcPanel().querySelector('.mx-calc-out')));
  click(key('AC'));
  type('2 + 3 x 4 =');
  check('calculator works left to right', text(calcPanel().querySelector('.mx-calc-out')) === '20',
    text(calcPanel().querySelector('.mx-calc-out')));
  click(key('AC'));
  type('9 sqrt');
  check('square root key', text(calcPanel().querySelector('.mx-calc-out')) === '3',
    text(calcPanel().querySelector('.mx-calc-out')));
  click(key('AC'));
  type('8 MS'), click(key('C')), type('4 M+'), click(key('C')), click(key('MR'));
  check('memory store and recall', text(calcPanel().querySelector('.mx-calc-out')) === '12',
    text(calcPanel().querySelector('.mx-calc-out')));

  // ---- cross into the MCQ section -------------------------------------- //
  // The first section is locked until the student moves on; the runner asks
  // before the switch, and the MCQ section has to come up with four options.
  // The header carries the tabs twice — once for the laptop row and once for
  // the phone's — because an element cannot live in two parents and only one
  // row is ever displayed. The paper has three SECTIONS, so that is what is
  // counted, by name, not the number of tab elements in the document.
  const mockSectionTabs = [...document.querySelectorAll('.mx-section-tab')];
  const sectionNames = [...new Set(mockSectionTabs.map((t) => t.textContent.trim()))];
  check('three section tabs', sectionNames.length === 3, sectionNames.join('/'));
  click(mockSectionTabs[1]);
  await wait(20);
  const gate = document.querySelector('.mx-overlay');
  if (gate) { const go = buttonByText(gate, /Continue|Yes|Switch|Proceed/); if (go) { click(go); await wait(40); } }
  const opts = document.querySelectorAll('.mx-option input[type=radio]');
  check('four MCQ options', opts.length === 4, String(opts.length));
  check('MCQ section palette holds 30 questions', document.querySelectorAll('.mx-palette-item').length === 30,
    String(document.querySelectorAll('.mx-palette-item').length));

  // mark for review, confirm it toggles
  opts[1].click();
  click(buttonByText(document, /Mark for review/));
  await wait(30);
  check('palette marks review question',
    document.querySelectorAll('.mx-palette-item.marked, .mx-palette-item.answered-marked').length === 1,
    String(document.querySelectorAll('.mx-palette-item.marked, .mx-palette-item.answered-marked').length));

  // clear response should unmark it
  click(buttonByText(document, /Clear response/));
  await wait(30);
  const clearedBar = text(document.querySelector('.mx-question-bar'));
  check('clear response returns to an unanswered question',
    document.querySelectorAll('.mx-palette-item.visited, .mx-palette-item.not-visited').length >= 28, clearedBar);

  // ---- run the whole paper: walk the palette, answer every question -------- //
  // Whichever paper the runner actually opened, read back from the instruction
  // screen by its title rather than by a hard-coded id: the shelf is a product
  // decision and the id has already been retired once.
  const opened = text(document.querySelector('#mock-dialog-title'));
  const paper = (opened && data.papers.find((p) => p.title === opened))
    || data.papers.find((p) => p.id === 'indore-py-2019');
  const allIds = paper.sections.flatMap((s) => s.questionIds);
  let touched = 0;
  for (const qid of allIds) {
    // switch section if the question lives in another one
    const sectionIdx = paper.sections.findIndex((s) => s.questionIds.includes(qid));
    const tabs = [...document.querySelectorAll('.mx-section-tab')];
    if (tabs[sectionIdx] && !tabs[sectionIdx].classList.contains('active')) {
      click(tabs[sectionIdx]);
      await wait(20);
      const warn = document.querySelector('.mx-overlay');
      if (warn) {
        const go = buttonByText(warn, /Continue|Yes|Switch|Proceed/);
        if (go) { click(go); await wait(20); }
      }
    }
    const qi = paper.sections[sectionIdx].questionIds.indexOf(qid);
    const pill = document.querySelectorAll('.mx-palette-item')[qi];
    if (!pill) break;
    click(pill);
    await wait(6);
    const sa = document.querySelector('.mx-sa-input');
    if (sa) {
      sa.value = '0';
      sa.dispatchEvent(new window.Event('input', { bubbles: true }));
    } else {
      const r = document.querySelectorAll('.mx-option input[type=radio]')[0];
      if (r) r.click();
    }
    const next = buttonByText(document, /Save & next/);
    if (next) click(next);
    await wait(6);
    touched++;
  }
  check('walked the whole paper', touched === allIds.length, `${touched}/${allIds.length}`);
  const curSec = paper.sections[paper.sections.length - 1];
  const answeredUi = document.querySelectorAll('.mx-palette-item.answered, .mx-palette-item.answered-marked').length;
  check('palette shows answered questions in the current section', answeredUi >= curSec.questionIds.length - 2,
    `${answeredUi}/${curSec.questionIds.length} (VARC)`);

  // ---- submit ---------------------------------------------------------- //
  click(buttonByText(document, /Submit test/));
  await wait(30);
  check('submit confirmation appears', !!document.querySelector('.mx-overlay'));
  click(overlayButton(/Confirm submission/));
  await wait(120);
  check('results screen rendered', /Marks/i.test(text(body())), text(body()).slice(0, 120));

  // scoring must match an independent recomputation from the saved answers
  const attempts = JSON.parse(window.localStorage.getItem('orbit.mock.attempts') || '[]');
  const attempt = attempts[0];
  const pat = data.patterns[paper.patternKey];
  let expected = 0;
  let expectedCorrect = 0;
  let expectedPenalty = 0;
  for (const s of paper.sections) {
    for (const id of s.questionIds) {
      const q = data.bank[id];
      if (q.qtype === 'mcq') {
        if (attempt.answers[id] === undefined) continue;
        if (attempt.answers[id] === q.answer) { expected += pat.correct; expectedCorrect++; }
        else { expected -= pat.negative; expectedPenalty += pat.negative; }
      } else {
        // The no-penalty exemption belongs to a QUANT short-answer section,
        // which is the one whose declared qtype is 'sa'. A typed para jumble
        // sits in a 'mixed' section and carries -1, which this recomputation
        // used to get wrong for every Indore paper.
        const typedFree = String(s.qtype || '') === 'sa';
        const typed = String(attempt.typed[id] === undefined ? '' : attempt.typed[id]).trim();
        if (!typed) continue;
        if (typed === String(q.answerText).trim()) { expected += pat.correct; expectedCorrect++; }
        else {
          const penalty = typedFree ? (pat.negativeSA || 0) : pat.negative;
          expected -= penalty;
          expectedPenalty += penalty;
        }
      }
    }
  }
  check('attempt persisted', !!attempt && typeof attempt.score === 'number', String(attempt && attempt.score));
  check('score matches independent recomputation', attempt && Math.abs(attempt.score - expected) < 1e-9,
    `ui ${attempt && attempt.score} vs expected ${expected}`);
  check('correct count matches', attempt && attempt.correct === expectedCorrect,
    `ui ${attempt && attempt.correct} vs expected ${expectedCorrect}`);
  check('max score is 90 x 4', attempt && attempt.maxScore === 360, String(attempt && attempt.maxScore));
  check('saved negative-mark total matches the marking scheme', attempt && attempt.negativeMarks === expectedPenalty,
    `stored ${attempt && attempt.negativeMarks}; expected ${expectedPenalty}`);
  const analysisText = text(body());
  const attemptedCount = attempt.correct + attempt.wrong;
  const availableCount = attemptedCount + attempt.unattempted;
  const expectedAccuracy = attemptedCount ? Math.round(attempt.correct / attemptedCount * 100) : 0;
  check('analysis accuracy and question-picking counts come from this attempt',
    analysisText.includes(`${expectedAccuracy}%`) && analysisText.includes('Questions Attempted') &&
      analysisText.includes(`${attemptedCount} of ${availableCount}`),
    `accuracy ${expectedAccuracy}%; attempted ${attemptedCount}/${availableCount}`);
  check('analysis does not invent an ATS rank or fixed cohort size',
    !/ATS Rank|\/ 438|potentialRank|ranks/i.test(analysisText), analysisText.slice(0, 180));
  const timedRows = paper.sections.flatMap(section => section.questionIds.map((id, qi) => ({
    id, qi, label: section.short || section.label, ms: Number(attempt.questionTimeMs?.[id]) || 0
  }))).filter(row => row.ms > 0).sort((a, b) => b.ms - a.ms);
  const hottest = timedRows[0];
  check('time hotspot is derived from recorded question timing',
    analysisText.includes('Time Hotspot') &&
      (hottest ? analysisText.includes(`${hottest.label} Q${hottest.qi + 1}`) : analysisText.includes('Not recorded')),
    hottest ? `${hottest.label} Q${hottest.qi + 1} · ${hottest.ms}ms` : 'no question timing captured');
  check('negative-mark insight uses the actual penalty total',
    analysisText.includes('Negative Marks') && (expectedPenalty
      ? analysisText.includes(`${expectedPenalty} Marks`) && analysisText.includes(String(attempt.score + expectedPenalty))
      : analysisText.includes('No marks were deducted')),
    `penalty ${expectedPenalty}; score ${attempt.score}`);

  // ---- review ---------------------------------------------------------- //
  const reviewBtn = buttonByText(body(), /Review|Solutions|Answer key/);
  check('review button offered', !!reviewBtn,
    [...body().querySelectorAll('button')].map((b) => b.textContent).join(' | ').slice(0, 160));
  if (reviewBtn) {
    click(reviewBtn);
    await wait(80);
    check('review screen shows a banner', !!document.querySelector('.mx-rev-banner'), text(body()).slice(0, 80));
    // Review opens on question 1, which is now a short answer: it shows the
    // accepted answer instead of option badges.
    const firstBanner = document.querySelector('.mx-rev-banner');
    check('review of a short answer states the accepted answer',
      /Correct:/.test(text(firstBanner)) && !document.querySelector('.mx-rev-options'),
      text(firstBanner).slice(0, 90));
    // The review palette is per section, ten to fifteen pills at a time, and the
    // section is named by the badge above it.
    const revPills = [...document.querySelectorAll('.mx-rev-pal-btn')];
    check('review palette lists the current section', revPills.length === 15, String(revPills.length));
    const revSectionBadge = document.querySelector('.mx-sec-badge');
    check('review names the section being reviewed', /QA \(SA\)/.test(text(revSectionBadge)), text(revSectionBadge));

    // Step across the section boundary to the MCQ block and check that the
    // review marks options as right, wrong and not-chosen there.
    for (let i = 0; i < 15; i++) {
      const next = buttonByText(body(), /Next >/);
      if (!next || next.disabled) break;
      click(next);
      await wait(8);
    }
    await wait(30);
    const badgeCount = document.querySelectorAll('.mx-rev-opt-badge').length;
    check('review marks option states in the MCQ section', badgeCount > 0, String(badgeCount));
  }

  // ---- topic drills (home card -> Topic-wise tab) ----------------------- //
  document.querySelector('#mock-dialog').close();
  await wait(20);
  // The Sectional row opens the sectional shelf directly; there is no longer a
  // tab to select first.
  check('the Mock card offers a Sectional row', /Sectional/.test(text(document.querySelector('#tab-section'))),
    text(document.querySelector('#tab-section')));
  click(document.querySelector('#tab-section'));
  await wait(60);
  check('sectional catalogue opens', /sectional/i.test(text(document.querySelector('#mock-dialog-title')) + text(document.querySelector('#mock-dialog-eyebrow'))),
    text(document.querySelector('#mock-dialog-eyebrow')));
  // RC is not a section of the exam — it sits inside VARC — so it has no tab.
  // QA is examined in two blocks, and the block row below the tabs is what
  // makes the MCQ sectionals reachable.
  const sectionTabs = Array.from(body().querySelectorAll('.mx-stream-tab')).map((b) => text(b).split(' ')[0]);
  check('three exam sections offered', sectionTabs.join(',') === 'QA,VARC,LRDI', sectionTabs.join(','));
  const blockTabs = Array.from(body().querySelectorAll('.mx-block-tab')).map((b) => text(b).split(' ')[0]);
  check('QA splits into SA and MCQ blocks', blockTabs.join(',') === 'SA,MCQ', blockTabs.join(','));
  const sectionCard = body().querySelector('.mx-card-section');
  check('section card renders', !!sectionCard);
  // QA now has real papers, so the tab lists them instead of pointing at
  // Practice. The card must name the short-answer block and the papers must be
  // startable from here.
  check('section card describes the SA block', /short-answer block/i.test(text(sectionCard)),
    sectionCard ? text(sectionCard).slice(0, 90) : '<no card>');
  const saCards = Array.from(body().querySelectorAll('.mx-card'))
    .filter((c) => /SA Sectional/i.test(text(c)));
  // The count is checked against the bank rather than hardcoded: adding a
  // sectional is a content change, and a smoke test that has to be edited every
  // time one is added is a smoke test that will be edited wrongly. What matters
  // is that every published SA sectional is reachable from this catalogue.
  const saPublished = (data.topics || [])
    .filter((t) => t && t.kind === 'sectional' && t.subject === 'QA'
      && (t.sections || []).some((sec) => String(sec.qtype).toLowerCase() === 'sa'))
    .length;
  check('every SA sectional listed', saCards.length === saPublished,
    `${saCards.length} cards vs ${saPublished} published`);
  const startSa = saCards.length && buttonByText(saCards[0], /Start paper/);
  check('SA paper can be started', !!startSa);
  click(startSa);
  await wait(60);
  check('SA instructions shown', /INSTRUCTIONS/i.test(text(document.querySelector('#mock-dialog-eyebrow'))),
    text(document.querySelector('#mock-dialog-eyebrow')));
  const saRows = body().querySelectorAll('.mx-table tbody tr');
  check('instructions list the single SA section', saRows.length === 1, String(saRows.length));
  check('SA section is 15 questions for 60 marks',
    /15/.test(text(saRows[0])) && /60/.test(text(saRows[0])), text(saRows[0]));
  // A stream with no papers still explains where the drills live.
  click(buttonByText(body(), /Back to catalogue/i));
  await wait(60);
  const lrdiTab = Array.from(body().querySelectorAll('.mx-stream-tab'))
    .find((b) => /LRDI/.test(text(b)));
  click(lrdiTab);
  await wait(60);
  const lrdiCard = body().querySelector('.mx-card-section');
  check('empty stream points to Practice', /Practice →/.test(text(lrdiCard)),
    lrdiCard ? text(lrdiCard).slice(0, 90) : '<no card>');
  const toPractice = lrdiCard && buttonByText(lrdiCard, /Open Practice/);
  check('empty stream links to Practice', !!toPractice);
  click(toPractice);
  await wait(80);
  // Practice now opens the exam-style catalogue: area chart first.
  const practiceQaTab = Array.from(document.querySelectorAll('.mx-cat-tab'))
    .find((tab) => /^QA practice$/.test(text(tab)));
  click(practiceQaTab);
  await wait(40);
  const areas = Array.from(document.querySelectorAll('.mx-area-tile'));
  check('practice opens the area chart', areas.length >= 3, String(areas.length) + ' area tiles');
  check('practice chart lives in the mock dialog',
    /PRACTICE/.test(text(document.querySelector('#mock-dialog-eyebrow'))),
    text(document.querySelector('#mock-dialog-eyebrow')));
  const firstArea = areas[0];
  check('area tile names its topics', /\d+ topics?/.test(text(firstArea)),
    firstArea ? text(firstArea).slice(0, 60) : '<no tile>');
  click(firstArea);
  await wait(60);
  const chips = document.querySelectorAll('.mx-topic-chips .mx-filter');
  check('opening an area lists topic chips', chips.length >= 2, String(chips.length));
  check('the All chip comes first and is active', /^All \(\d+\)/.test(text(chips[0])) && chips[0].classList.contains('active'),
    text(chips[0]));
  const allCards = document.querySelectorAll('.mx-pc-card').length;
  check('All chip shows the whole area', allCards === Number((text(chips[0]).match(/\((\d+)\)/) || [])[1]),
    allCards + ' cards vs ' + text(chips[0]));
  const topicChip = Array.from(chips).find(c => !/^All \(/.test(text(c)));
  click(topicChip);
  await wait(60);
  const topicCards = document.querySelectorAll('.mx-pc-card').length;
  const topicCount = Number((text(topicChip).match(/\((\d+)\)/) || [])[1]);
  check('a topic chip narrows the shelf to that topic', topicCards === topicCount && topicCards < allCards,
    topicCards + ' cards for ' + text(topicChip) + ', area had ' + allCards);
  click(buttonByText(body(), /All QA areas/));
  await wait(40);
  const modernTile = Array.from(document.querySelectorAll('.mx-area-tile'))
    .find((tile) => /Modern Maths/.test(text(tile)));
  check('Modern Maths is available as a practice area', !!modernTile, modernTile ? text(modernTile).slice(0, 80) : 'tile missing');
  click(modernTile);
  await wait(40);
  const modernChips = Array.from(document.querySelectorAll('.mx-topic-chips .mx-filter'));
  const diChip = modernChips.find((chip) => /Data Interpretation/.test(text(chip)));
  check('Modern Maths topic chips include the table caselet drill', !!diChip,
    modernChips.map(text).join(' | '));
  click(diChip);
  await wait(40);
  check('Data Interpretation drill card is reachable from the Modern Maths shelf',
    Array.from(document.querySelectorAll('.mx-pc-card h4')).some((title) => /Data Interpretation — 3-Question Caselet/.test(text(title))),
    Array.from(document.querySelectorAll('.mx-pc-card h4')).map(text).join(' | '));
  const diFullCards = Array.from(document.querySelectorAll('.mx-pc-card h4'))
    .filter((title) => /Data Interpretation — Mock 0[123]/.test(text(title)));
  check('all three full Data Interpretation sets are reachable from the practice shelf',
    diFullCards.length === 3, diFullCards.map(text).join(' | '));

  // ---- CAT previous-year catalogue ------------------------------------ //
  document.querySelector('#mock-dialog').close();
  await wait(10);
  click(document.querySelector('#mock-option'));
  await wait(30);
  click(buttonByText(body(), /^Previous Year Papers/));
  await wait(30);
  check('Previous Year landing omits the CAT coverage inventory',
    !body().querySelector('#cat-source-papers-heading, .mx-source-status, .mx-source-note') &&
      !/CAT coverage status/i.test(text(body())));
  click(buttonByText(body(), /Full Length Papers/));
  await wait(40);
  const catGroup = body().querySelector('#prev-group-cat');
  const catCards = catGroup && catGroup.nextElementSibling;
  check('CAT has its own Previous Year group', !!catGroup, catGroup ? text(catGroup) : 'group missing');
  check('all imported CAT PYQ cards are in that group',
    !!catCards && [...catCards.querySelectorAll('.mx-card h3')].length === catPyqs.length + 1,
    catCards ? text(catCards) : 'cards missing');
  const expectedCatPaperCounts = new Map();
  for (const year of [2018, 2019]) for (const slot of [1, 2]) expectedCatPaperCounts.set(`cat-pyq-${year}-slot-${slot}`, [34, 32, 34]);
  for (const year of [2020]) for (const slot of [1, 2, 3]) expectedCatPaperCounts.set(`cat-pyq-${year}-slot-${slot}`, [26, 24, 26]);
  for (const year of [2021, 2022, 2023]) for (const slot of [1, 2, 3]) expectedCatPaperCounts.set(`cat-pyq-${year}-slot-${slot}`, [24, 20, 22]);
  for (const year of [2024, 2025]) for (const slot of [1, 2, 3]) expectedCatPaperCounts.set(`cat-pyq-${year}-slot-${slot}`, [24, 22, 22]);
  const actualCatPapers = data.papers.filter(p => expectedCatPaperCounts.has(p.id));
  const catInventoryValid = actualCatPapers.length === expectedCatPaperCounts.size &&
    [...expectedCatPaperCounts].every(([id, counts]) => {
      const paper = actualCatPapers.find(p => p.id === id);
      const want = { varc: counts[0], dilr: counts[1], qa: counts[2] };
      return !!paper && paper.questionCount === counts.reduce((sum, n) => sum + n, 0) &&
        paper.sections.length === 3 && paper.sections.every(section =>
          section.count === want[section.key] && (section.questionIds || []).length === want[section.key]);
    });
  const actualCatQuestionIds = actualCatPapers.flatMap(p => p.sections.flatMap(section => section.questionIds || []));
  check('CAT inventory has 22 complete-count interactive papers / 1,630 records for every slot from 2018–2025',
    catInventoryValid && actualCatQuestionIds.length === 1630 && new Set(actualCatQuestionIds).size === 1630 &&
      actualCatQuestionIds.every(id => !!data.bank[id]),
    `${actualCatPapers.length} papers · ${actualCatQuestionIds.length} question IDs`);
  const cat2026Partial = data.papers.find(p => p.id === 'cat-pyq-2026-slot-1-memory-partial');
  check('CAT 2026 Slot 1 is present only as the honestly labeled 9-question partial',
    !!cat2026Partial && cat2026Partial.questionCount === 9 && cat2026Partial.sections.length === 2 &&
      cat2026Partial.sections[0].count === 1 && cat2026Partial.sections[1].count === 8 &&
      /partial/i.test(cat2026Partial.title) && /not a complete paper/i.test(cat2026Partial.subtitle) &&
      ![1, 2, 3].some(slot => data.papers.some(p => p.id === `cat-pyq-2026-slot-${slot}`)),
    cat2026Partial ? `${cat2026Partial.questionCount} q · ${cat2026Partial.sections.map(s=>s.short+':'+s.count).join(', ')}` : 'partial missing');
  const cat2026ExpectedAnswers = ['48','25','324;0;540','4/5','22','1125','60','[-3,-2)∪(-2,∞)'];
  check('CAT 2026 partial has nine complete answerable records and independently worked keys',
    !!cat2026Partial && cat2026Partial.sections.flatMap(s => s.questionIds).length === 9 &&
      cat2026Partial.sections.flatMap(s => s.questionIds).every(id => {
        const q = data.bank[id];
        return !!q && !!q.prompt && !!q.explanation && !q.void &&
          (q.qtype === 'mcq' ? q.options?.length === 5 && Number.isInteger(q.answer)
            : q.qtype === 'sa' && !!q.answerText);
      }) && cat2026ExpectedAnswers.every((answer, i) =>
        data.bank[cat2026Partial.sections[1].questionIds[i]]?.answerText === answer),
    cat2026Partial ? cat2026Partial.sections.flatMap(s=>s.questionIds).map(id=>data.bank[id]?.answerText||'MCQ').join(', ') : 'partial missing');
  const catCardNodes = catCards ? [...catCards.querySelectorAll('.mx-card')] : [];
  check('CAT years 2018 through 2026 are visible in the PYQ group',
    [2018,2019,2020,2021,2022,2023,2024,2025,2026].every((year) => catCardNodes.some((card) =>
      new RegExp(`CAT ${year}`).test(text(card)))),
    catCardNodes.map((card) => text(card).slice(0, 100)).join(' | '));
  check('CAT 2025 Slots 1–3 show complete 68-question imports with score gates',
    [1,2,3].every(slot=>catCardNodes.some(card=>new RegExp(`CAT 2025 Slot ${slot}`).test(text(card))&&/68 questions/i.test(text(card))&&/key audit pending/i.test(text(card))&&!/partial/i.test(text(card)))),
    catCardNodes.filter((card) => /CAT 2025/.test(text(card))).map((card) => text(card).slice(0, 150)).join(' | '));
  const cat2018Slot1Card = catCards && [...catCards.querySelectorAll('.mx-card')]
    .find((card) => /CAT 2018 Slot 1/.test(text(card)));
  check('CAT 2018 Slot 1 appears as a full 100-record legacy paper with score gate',
    !!cat2018Slot1Card && /100 questions/.test(text(cat2018Slot1Card)) && /180 minutes/.test(text(cat2018Slot1Card)) &&
      /key audit pending/i.test(text(cat2018Slot1Card)) && !/partial/i.test(text(cat2018Slot1Card)),
    cat2018Slot1Card ? text(cat2018Slot1Card).slice(0, 220) : 'CAT 2018 Slot 1 paper missing');
  const cat2018Slot2Card = catCards && [...catCards.querySelectorAll('.mx-card')]
    .find((card) => /CAT 2018 Slot 2/.test(text(card)));
  check('CAT 2018 Slot 2 appears as a 100-record legacy source import with score gate',
    !!cat2018Slot2Card && /100 questions/.test(text(cat2018Slot2Card)) && /180 minutes/.test(text(cat2018Slot2Card)) &&
      /key audit pending/i.test(text(cat2018Slot2Card)) && !/partial/i.test(text(cat2018Slot2Card)),
    cat2018Slot2Card ? text(cat2018Slot2Card).slice(0, 220) : 'CAT 2018 Slot 2 paper missing');
  const cat2019Cards = [1, 2].map((slot) => catCards && [...catCards.querySelectorAll('.mx-card')]
    .find((card) => new RegExp(`CAT 2019 Slot ${slot}`).test(text(card))));
  check('CAT 2019 Slots 1 and 2 show 100 source records with score gates',
    cat2019Cards.every((card) => card && /100 questions/.test(text(card)) && /key audit pending/i.test(text(card)) && !/partial/i.test(text(card))),
    cat2019Cards.map((card) => card ? text(card).slice(0, 140) : 'paper card missing').join(' | '));
  check('CAT original-practice cards are not mixed into the PYQ group',
    !!catCards && !/CAT pattern mock/i.test(text(catCards)), text(catCards));

  // CAT 2025 full-slot secondary-source transcriptions remain unscored until
  // the source keys and question mappings are independently reconciled.
  const slot1Card = [...catCards.querySelectorAll('.mx-card')]
    .find((card) => /CAT 2025 Slot 1/.test(text(card)));
  check('CAT 2025 Slot 1 card is present', !!slot1Card);
  check('CAT 2025 Slots 1–3 are full 68-question imports with scoring gated pending verification',
    (()=>{
      const cards=[1,2,3].map(slot=>Array.from(document.querySelectorAll('.mx-card'))
        .find(candidate=>new RegExp(`CAT 2025 Slot ${slot}`).test(text(candidate))));
      return cards.every(card=>card&&/68 questions/i.test(text(card))&&/key audit pending/i.test(text(card))&&!/partial/i.test(text(card)));
    })(),
    [1,2,3].map(slot=>{const card=Array.from(document.querySelectorAll('.mx-card')).find(candidate=>new RegExp(`CAT 2025 Slot ${slot}`).test(text(candidate)));return card?text(card).slice(0,220):`Slot ${slot} card missing`;}).join(' | '));
  const slot1Start = slot1Card && buttonByText(slot1Card, /Start paper/);
  click(slot1Start);
  await wait(40);
  check('CAT 2025 instructions disclose unscored items', /cannot be scored/i.test(text(body())),
    text(body()).slice(0, 180));
  const catAgree = document.querySelector('#mx-agree');
  if (catAgree) { catAgree.checked = true; radio(catAgree); }
  click(buttonByText(body(), /Begin test/));
  await wait(50);
  const catPrompt = text(document.querySelector('.mx-prompt'));
  check('CAT 2025 question renders after signed-in start', catPrompt.length > 20, catPrompt.slice(0, 90));
  const catOptions = [...document.querySelectorAll('.mx-option input[type=radio]')];
  check('CAT 2025 MCQ options render', catOptions.length === 4, String(catOptions.length));
  if (catOptions[0]) catOptions[0].click();
  await wait(10);
  check('CAT 2025 answer selection is interactive', !!catOptions[0] && catOptions[0].checked);
  click(buttonByText(body(), /Save & next/));
  await wait(25);
  check('CAT 2025 answer is reflected as answered',
    document.querySelectorAll('.mx-palette-item.answered').length === 1,
    String(document.querySelectorAll('.mx-palette-item.answered').length));
  click(buttonByText(body(), /Submit test/));
  await wait(20);
  click(overlayButton(/Confirm submission/));
  await wait(90);
  const catReview = buttonByText(body(), /Review|Solutions|Answer key/);
  check('CAT 2025 result offers question review', !!catReview);
  click(catReview);
  await wait(40);
  check('CAT 2025 review explains that the source answer awaits independent verification',
    /Source answer is awaiting independent verification/i.test(text(body())), text(body()).slice(0, 180));
  const showCatSolution = buttonByText(body(), /View Solution/);
  check('CAT 2025 review offers explanation panel', !!showCatSolution);
  click(showCatSolution);
  await wait(25);
  check('CAT 2025 explanation panel renders pending-key source limitation',
    /excluded from scoring until verified/i.test(text(body())), text(body()).slice(-240));

  // CAT past-paper content must be native question records; never substitute
  // external source links or an embedded third-party PDF as the practice flow.
  document.querySelector('#mock-dialog').close();
  await wait(10);
  click(document.querySelector('#mock-option'));
  await wait(30);
  click(buttonByText(body(), /^Previous Year Papers/));
  await wait(30);
  click(buttonByText(body(), /Full Length Papers/));
  await wait(35);
  const catFilter = buttonByText(body(), /^CAT \(/);
  check('CAT PYQ shelf offers a dedicated filter for its native papers', !!catFilter);
  click(catFilter);
  await wait(35);
  const cat2026Cards = [...body().querySelectorAll('.mx-cat-2026-paper-card')];
  const cat2026Frames = [...body().querySelectorAll('iframe.mx-cat-2026-pdf-frame')];
  check('CAT shelf contains no external question links or embedded third-party PDFs',
    !body().querySelector('.mx-cat-source-panel, .mx-cat-2026-shelf') &&
      cat2026Cards.length === 0 && cat2026Frames.length === 0 &&
      ![...body().querySelectorAll('a')].some(link => /Apti4all|2IIM CAT 2026/i.test(text(link))));
  check('CAT paper cards remain native, interactive Orbit tests',
    [...body().querySelectorAll('.mx-card')].length === 23 &&
      [...body().querySelectorAll('.mx-card')].every(card => !!buttonByText(card, /Start paper/)));
  check('CAT 2026 full-paper claim is withheld while the native partial remains visible',
    /9-question CAT 2026 Slot 1 memory-based partial/.test(text(body())) &&
      ![1, 2, 3].some(slot => data.papers.some(p => p.id === `cat-pyq-2026-slot-${slot}`)));
  const cat2026PartialCard = [...body().querySelectorAll('.mx-card')]
    .find(card => /CAT 2026 Slot 1 — Memory-based recall/.test(text(card)));
  check('CAT 2026 partial card says 9 questions and exposes native test controls',
    !!cat2026PartialCard && /9 questions/.test(text(cat2026PartialCard)) &&
      !!buttonByText(cat2026PartialCard, /Start paper/));
  click(cat2026PartialCard && buttonByText(cat2026PartialCard, /Start paper/));
  await wait(35);
  check('CAT 2026 instructions disclose the partial recall and source status',
    /not the complete CAT 2026 Slot 1 paper/i.test(text(body())) && /memory-based/i.test(text(body())));
  const partialAgree = document.querySelector('#mx-agree');
  if (partialAgree) { partialAgree.checked = true; radio(partialAgree); }
  click(buttonByText(body(), /Begin test/));
  await wait(50);
  const partialPrompt = text(document.querySelector('.mx-prompt'));
  const partialOptions = [...document.querySelectorAll('.mx-option input[type=radio]')];
  check('CAT 2026 recalled VARC question and all five source options render',
    /When we encounter new situations/.test(partialPrompt) && partialOptions.length === 5,
    partialPrompt.slice(0, 100) + ` · ${partialOptions.length} options`);
  if (partialOptions[1]) partialOptions[1].click();
  click(buttonByText(body(), /Save & next/));
  await wait(20);
  const partialInput = document.querySelector('#mx-sa-input');
  if (partialInput) {
    partialInput.value = '48';
    partialInput.dispatchEvent(new window.Event('input', { bubbles: true }));
  }
  check('CAT 2026 recalled QA question accepts a typed response',
    /HCF/.test(text(document.querySelector('.mx-prompt'))) &&
      !!partialInput && partialInput.value === '48',
    `prompt=${text(document.querySelector('.mx-prompt'))}; input=${!!partialInput}; value=${partialInput?.value || ''}`);
  click(buttonByText(body(), /Save & next/));
  await wait(15);
  click(buttonByText(body(), /Submit test/));
  await wait(15);
  click(overlayButton(/Confirm submission/));
  await wait(70);
  check('CAT 2026 partial produces a scored Orbit result for the two answered, independently solved items',
    /2 correct/.test(text(body())) && /6\s*\/\s*27/.test(text(body())), text(body()).slice(0, 220));

  // ---- report ---------------------------------------------------------- //
  const failed = results.filter((r) => !r.ok);
  console.log(`\nOrbit smoke test — ${results.length - failed.length}/${results.length} checks passed`);
  for (const r of results) console.log(`  ${r.ok ? 'PASS' : 'FAIL'}  ${r.name}${r.ok ? '' : '  -> ' + r.detail}`);
  if (problems.length) {
    console.log('\nProblems:');
    for (const p of [...new Set(problems)]) console.log('  ! ' + p);
  }
  process.exit(problems.length ? 1 : 0);
})().catch((e) => {
  console.error('smoke test crashed:', e);
  process.exit(1);
});

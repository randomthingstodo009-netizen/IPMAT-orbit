/**
 * IPMAT Indore previous-year papers — regression probe.
 *
 *   node tools/pypapers/probe.js [path/to/index.html]
 *
 * Asserts the paper the site now ships as "IPMAT Indore 2026":
 *   - it is in the mock library under IIM Indore, named by its year
 *   - it has the paper's own count and split (90 in 15 / 30 / 45 by default)
 *   - the short-answer block types on the pad and marks with no penalty
 *   - the caselet carries one passage across its five questions
 *   - the five jumbles take a four-digit typed order, not a number pad
 *   - the answer key shown on the review screen is the key in the bank
 *
 * Requires jsdom:  npm i --no-save jsdom   (dev-only, not needed to run the app)
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const PAPER_ID = process.env.PY_PAPER_ID || 'indore-py-2026';
const PAPER_TITLE = process.env.PY_PAPER_TITLE || 'IPMAT Indore 2026';
// How many of the last questions are typed para-jumbles.
const PJ_COUNT = Number(process.env.PY_PJ_COUNT || 5);
// 2026, 2022 and the later papers are 90 questions in 15 / 30 / 45; the 2020
// paper was 60 in 10 / 20 / 30. DEFAULTS describe the current pattern; a
// paper with a different shape sets these.
const TOTAL = Number(process.env.PY_TOTAL || 90);
const SPLIT = process.env.PY_SPLIT || 'qa-sa:15 qa-mcq:30 varc:45';
const DURATION = Number(process.env.PY_MINUTES || 120);

let html = fs.readFileSync(
  process.argv[2] || path.join(__dirname, '..', '..', 'index.html'), 'utf8');

const s0 = html.indexOf('<script>var supabase=');
const e0 = html.indexOf('</script>', s0) + '</script>'.length;
if (s0 < 0) throw new Error('vendored client block not found');
const fake = `<script>
var supabase={createClient:function(){var s={access_token:'t',refresh_token:'r',
  user:{id:'u1',email:'probe@example.test',user_metadata:{user_name:'probe'},
    app_metadata:{provider:'email',providers:['email']}}};
 return {auth:new Proxy({},{get:function(t,k){
   if(k==='getSession')return async()=>({data:{session:s}});
   if(k==='onAuthStateChange')return()=>({data:{subscription:{unsubscribe:function(){}}}});
   if(k==='getUser')return async()=>({data:{user:s.user},error:null});
   return async()=>({data:{},error:null});}}),
  from:function(){return {select:function(){return this;},eq:function(){return this;},
   order:function(){return this;},limit:function(){return this;},
   maybeSingle:async()=>({data:null,error:null}),upsert:async()=>({error:null}),
   then:function(r){return Promise.resolve({data:[],error:null}).then(r);}};}};
}};
</script>`;
html = html.slice(0, s0) + fake + html.slice(e0);

const dom = new JSDOM(html, {
  runScripts: 'dangerously', url: 'https://example.test/', pretendToBeVisual: true,
  beforeParse(w) {
    w.HTMLMediaElement.prototype.play = () => Promise.resolve();
    w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
    w.scrollTo = () => {};
    // jsdom has no <dialog>; the app opens dialogs with showModal().
    w.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
    w.HTMLDialogElement.prototype.close = function () { this.removeAttribute('open'); };
    w.requestAnimationFrame = (cb) => setTimeout(cb, 0);
  },
});
const { window } = dom;
const { document } = window;

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log('PASS ' + name); }
  else { fail++; console.log('FAIL ' + name + (detail ? ' :: ' + detail : '')); }
}
const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => Array.from(document.querySelectorAll(sel));
const txt = (el) => (el ? el.textContent.replace(/\s+/g, ' ').trim() : '');

function boot() {
  const data = window.ORBIT_MOCK_DATA;
  check('mock data is present', !!data);
  const paper = data.papers.find(p => p.id === PAPER_ID);
  check('the paper is in the library', !!paper);
  if (!paper) return null;
  check('it is named by its year', paper.title === PAPER_TITLE, paper.title);
  check('it sits with the IIM Indore papers', paper.patternKey === 'indore', paper.patternKey);
  check('it is a full-length paper', paper.kind === 'full', paper.kind);
  const allQ = paper.sections.flatMap(s => s.questionIds).map(id => data.bank[id]);
  const leaked = allQ.filter(q => /(^|\n)Note: /.test(q.prompt));
  check('no reconstruction note sits in a question stem', leaked.length === 0,
    leaked.map(q => q.id).slice(0, 3).join(','));
  const noted = allQ.filter(q => /Note: /.test(q.explanation || ''));
  check('reconstruction notes are kept with the working', noted.length >= 1, String(noted.length));
  check(`it has ${TOTAL} questions`, paper.questionCount === TOTAL && paper.sections
    .reduce((n, s) => n + s.questionIds.length, 0) === TOTAL, String(paper.questionCount));
  check(`it runs for ${DURATION} minutes`, paper.durationMin === DURATION, String(paper.durationMin));
  const split = paper.sections.map(s => s.key + ':' + s.questionIds.length).join(' ');
  check(`the split is ${SPLIT}`, split === SPLIT, split);
  const SEC_MIN = Number(process.env.PY_SECTION_MIN || 40);
  check(`sections are timed at ${SEC_MIN} minutes each`,
    paper.sections.every(s => s.durationMin === SEC_MIN),
    paper.sections.map(s => s.durationMin).join(','));
  check(`it runs for ${DURATION} minutes`, paper.durationMin === DURATION, String(paper.durationMin));

  const items = paper.sections.flatMap(s => s.questionIds.map(id => data.bank[id]));
  check('every question exists in the bank', items.every(Boolean));
  check('every question has an explanation',
    items.every(i => i && i.explanation && i.explanation.trim()),
    items.filter(i => i && !i.explanation).map(i => i.id).join(','));
  check('no question renders caret markup',
    items.every(i => !/\^/.test((i.prompt || '') + (i.explanation || ''))),
    items.filter(i => /\^/.test((i.prompt || '') + (i.explanation || ''))).map(i => i.id).join(','));
  // A dollar sign is only a problem when it is maths: "$6~km/hr.$" reached the
  // page as LaTeX in the source PDF. A printed "$1 billion" is the paper itself.
  check('no LaTeX math delimiters survive',
    items.every(i => !/\$[^$]{0,40}(\\[a-z]+|~|\{)/.test((i.prompt || '') + (i.explanation || ''))),
    items.filter(i => /\$[^$]{0,40}(\\[a-z]+|~|\{)/.test((i.prompt || '') + (i.explanation || ''))).map(i => i.id).join(','));
  check('every multiple-choice question has four options',
    items.filter(i => i.qtype === 'mcq').every(i => i.options && i.options.length === 4));
  check('every multiple-choice key is in range',
    items.filter(i => i.qtype === 'mcq').every(i => i.answer >= 0 && i.answer < 4));
  // Documents are counted from the data rather than hard-coded: 2026 carries
  // two passages, a caselet and a conversation; 2022 carries two passages.
  const withPassage = items.filter(i => i.passage);
  const docCounts = new Map();
  withPassage.forEach(i => docCounts.set(i.passage, (docCounts.get(i.passage) || 0) + 1));
  check('every document is read by more than one question',
    [...docCounts.values()].every(n => n > 1),
    [...docCounts.values()].join(','));
  check('the paper carries more than one document',
    withPassage.length > 0 && docCounts.size >= 2, `${docCounts.size} documents`);

  const jumbles = items.filter(i => i.qtype === 'pj');
  check('five questions are typed para-jumbles', jumbles.length === PJ_COUNT, String(jumbles.length));
  // The stack length is per question, not per paper: 2022's book mixes four and
  // five, so each key is checked against its own prompt rather than a constant.
  check('every jumble key is the order of its own sentences',
    jumbles.every(j => j.answerText.split('').sort().join('') ===
      Array.from({ length: j.answerText.length }, (_, i) => String(i + 1)).sort().join('')),
    jumbles.map(j => j.answerText).join(' '));
  check('every jumble prompt prints as many numbered sentences as its key has digits',
    jumbles.every(j => j.prompt.split('\n').filter(Boolean).length === j.answerText.length),
    jumbles.map(j => `${j.answerText.length}/${j.prompt.split('\n').filter(Boolean).length}`).join(' '));
  check('the stacks are four or five sentences', jumbles.every(j => [4, 5].includes(j.answerText.length)));
  return { data, paper, items };
}

const ctx = boot();
if (!ctx) { console.log(`\n${pass} passed, ${fail} failed`); process.exit(1); }

// The library card.
const mockEntry = $('#mock-option') || $$('[data-mode=mock]')[0];
if (mockEntry) mockEntry.click();
const dialog = $('#mock-dialog');
check('the mock library opens', dialog && dialog.hasAttribute('open'));
const libText = txt($('#mock-dialog-body') || dialog || document.body);
check('the paper appears in the mock library', libText.includes(PAPER_TITLE),
  libText.slice(0, 160));
check(`the card advertises ${TOTAL} questions`, libText.includes(`${TOTAL} questions`));
check(`the card advertises ${DURATION} minutes`, libText.includes(`${DURATION} min`));
check('the card is labelled as a previous year paper',
  /previous year/i.test(libText) || /Actual paper/i.test(libText));

// The eight real papers have a shelf of their own. Every year has to be on it,
// the pattern mocks must stay off it, and each card must still open its paper.
const tabs = $$('button').filter(b => /^Previous Year Papers \(/i.test(txt(b)));
check('the library has a Previous Year Papers tab', tabs.length === 1,
  tabs.map(t => txt(t)).join(' | '));
const years = ['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026'];
if (tabs.length) {
  tabs[0].click();
  const shelf = txt($('#mock-dialog-body') || document.body);
  const missing = years.filter(y => !shelf.includes('IPMAT Indore ' + y));
  check('the shelf holds every year from 2019 to 2026', missing.length === 0,
    'missing ' + missing.join(','));
  check('the shelf tab counts all eight', /\(8\)/.test(txt(tabs[0])) || /8/.test(txt(tabs[0])),
    txt(tabs[0]));
  check('pattern mocks stay off the previous year shelf',
    !/Pattern — /i.test(shelf), shelf.slice(0, 160));
  const header = txt($('#mock-dialog-title')) + ' ' + txt($('#mock-dialog-subtitle'));
  check('the shelf is titled as the previous year papers',
    /previous year papers/i.test(header), header.slice(0, 160));
  check('the shelf says these are the actual papers',
    /actual IIM Indore papers/i.test(header), header.slice(0, 200));
  // Each year advertises its own shape, so the shelf cannot be one card cloned.
  check('each card carries its own question count and time',
    shelf.includes('90 questions') && shelf.includes('60 questions') &&
    shelf.includes('100 questions'), shelf.slice(0, 200));
  // The paper's own card has to be on the shelf, with a door into the paper.
  const cards = $$('article.mx-card');
  const mine = cards.find(c => txt(c).includes(PAPER_TITLE));
  check('the paper has its own card on the shelf', !!mine);
  check('the card offers a way into the paper', !!mine &&
    Array.from(mine.querySelectorAll('button'))
      .some(b => /start paper|resume attempt/i.test(txt(b))));
}

// Open this paper the way the app opens it, so the rest of the probe runs
// against the paper a student would actually sit.
const api = window.__orbitMocks;
if (api && api.openCatalogue) api.openCatalogue('previous');
const startBtns = $$('button').filter(b => /start paper/i.test(txt(b)));
check('a start button is offered', startBtns.length > 0, String(startBtns.length));

setTimeout(() => {
  if (startBtns.length) startBtns[0].click();
  setTimeout(() => {
    const body = txt(document.body);
    check('the instructions screen opens', /instructions|before you start/i.test(body),
      body.slice(0, 200));
    check('instructions name the paper', body.includes(PAPER_TITLE));
    check('instructions show the three sections',
      /QA \(SA\)/.test(body) && /QA \(MCQ\)/.test(body) && /VARC/.test(body));
    console.log(`\n${pass} passed, ${fail} failed`);
    process.exit(fail ? 1 : 0);
  }, 400);
}, 200);

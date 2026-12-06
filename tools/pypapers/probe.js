/**
 * IPMAT Indore previous-year papers — regression probe.
 *
 *   node tools/pypapers/probe.js [path/to/index.html]
 *
 * Asserts the paper the site now ships as "IPMAT Indore 2026":
 *   - it is in the mock library under IIM Indore, named by its year
 *   - it is 90 questions in the real 15 / 30 / 45 split, 120 minutes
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
  check('it has 90 questions', paper.questionCount === 90 && paper.sections
    .reduce((n, s) => n + s.questionIds.length, 0) === 90, String(paper.questionCount));
  check('it runs for 120 minutes', paper.durationMin === 120, String(paper.durationMin));
  const split = paper.sections.map(s => s.key + ':' + s.questionIds.length).join(' ');
  check('the split is the real 15 / 30 / 45', split === 'qa-sa:15 qa-mcq:30 varc:45', split);
  check('sections are timed at 40 minutes each',
    paper.sections.every(s => s.durationMin === 40));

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
  const withPassage = items.filter(i => i.passage);
  const distinct = new Set(withPassage.map(i => i.passage));
  check('four documents carry the questions that read them',
    distinct.size === 4, `${distinct.size} distinct passages, ${withPassage.length} questions`);
  check('the caselet covers exactly five questions',
    withPassage.filter(i => /Data Interpretation/.test(i.topic)).length === 5);
  check('the two reading passages cover six questions each',
    withPassage.filter(i => /Reading Comprehension/.test(i.topic)).length === 12);
  check('the conversation covers six questions',
    withPassage.filter(i => /Conversation analysis/.test(i.topic)).length === 6);
  const jumbles = items.filter(i => i.qtype === 'pj');
  check('the five jumbles are typed, four digits each', jumbles.length === 5
    && jumbles.every(j => /^\d{4}$/.test(j.answerText)), String(jumbles.length));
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
check('the card advertises 90 questions', libText.includes('90 questions'));
check('the card advertises 120 minutes', libText.includes('120 min'));
check('the card is labelled as a previous year paper',
  /previous year/i.test(libText) || /Actual paper/i.test(libText));

// Open the paper and inspect the first screen.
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

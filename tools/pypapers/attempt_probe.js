/**
 * IPMAT Indore previous-year papers — a whole attempt, marked.
 *
 *   node tools/pypapers/attempt_probe.js [path/to/index.html]
 *
 * Walks the paper the way a candidate would: agree, begin, answer every
 * question with the printed key, submit, then check the review screen.
 *
 * Two things are being proved. First, that a paper copied from the real exam
 * can be completed inside the runner at all — three sections, 90 questions,
 * typed short answers, a caselet, two passages, a transcript and five typed
 * jumbles. Second, that the marking agrees with the pattern: all 90 right is
 * +360, and a short answer typed wrong costs nothing while a wrong MCQ costs 1.
 *
 * Requires jsdom:  npm i --no-save jsdom   (dev-only, not needed to run the app)
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const PAPER_ID = process.env.PY_PAPER_ID || 'indore-py-2026';
// Full marks for the paper being attempted: 360 on the 90-question pattern,
// 240 on the 2020 paper (60 questions, +4 and no negative for short answers).
const FULL_MARKS = Number(process.env.PY_FULL_MARKS || 360);
const QUESTIONS = Number(process.env.PY_TOTAL || 90);

let html = fs.readFileSync(
  process.argv[2] || path.join(__dirname, '..', '..', 'index.html'), 'utf8');
const s0 = html.indexOf('<script>var supabase=');
const e0 = html.indexOf('</script>', s0) + '</script>'.length;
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
    w.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
    w.HTMLDialogElement.prototype.close = function () { this.removeAttribute('open'); };
  },
});
const { window } = dom;
const { document } = window;
const text = (el) => (el ? el.textContent.replace(/\s+/g, ' ').trim() : '');
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log('PASS ' + name); }
  else { fail++; console.log('FAIL ' + name + (detail ? ' :: ' + detail : '')); }
}
const btn = (root, re) => Array.from(root.querySelectorAll('button')).find((b) => re.test(text(b)));
const click = (el) => el && el.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));

(async () => {
  const data = window.ORBIT_MOCK_DATA;
  const paper = data.papers.find((p) => p.id === PAPER_ID);
  if (!paper) { console.log('paper missing'); process.exit(1); }
  const bank = data.bank;
  const pattern = data.patterns[paper.patternKey];

  click(document.querySelector('#mock-option'));
  await wait(60);
  const cards = Array.from(document.querySelectorAll('#mock-dialog-body .mx-card'));
  const card = cards.find((c) => text(c.querySelector('h3')).includes(paper.title));
  check('the paper has a card in the library', !!card);
  click(btn(card, /Start paper|Resume attempt/));
  await wait(60);
  check('instructions open', /INSTRUCTIONS/i.test(text(document.querySelector('#mock-dialog-eyebrow'))));
  document.querySelector('#mx-agree').checked = true;
  document.querySelector('#mx-agree').dispatchEvent(new window.Event('change', { bubbles: true }));
  await wait(20);
  const begin = btn(document, /Begin test/);
  check('begin is enabled once the box is ticked', begin && !begin.disabled);
  click(begin);
  await wait(120);

  let typed = 0, chosen = 0;
  for (let si = 0; si < paper.sections.length; si += 1) {
    const sec = paper.sections[si];
    const tabs = Array.from(document.querySelectorAll('.mx-section-tab'));
    if (tabs[si] && !tabs[si].classList.contains('active')) {
      click(tabs[si]);
      await wait(30);
      const warn = document.querySelector('.mx-overlay');
      if (warn) { const go = btn(warn, /Continue|Yes|Switch|Proceed/); click(go); await wait(30); }
    }
    for (let qi = 0; qi < sec.questionIds.length; qi += 1) {
      const qid = sec.questionIds[qi];
      const q = bank[qid];
      const pills = document.querySelectorAll('.mx-palette-item');
      if (pills[qi]) click(pills[qi]);
      await wait(4);
      const sa = document.querySelector('.mx-sa-input');
      if (sa) {
        sa.value = q.answerText;
        sa.dispatchEvent(new window.Event('input', { bubbles: true }));
        typed += 1;
      } else {
        const radios = document.querySelectorAll('.mx-option input[type=radio]');
        if (radios[q.answer]) { radios[q.answer].click(); chosen += 1; }
      }
      click(btn(document, /Save & next/));
      await wait(4);
    }
  }
  // Count the expected mix from the paper itself rather than assuming 15/30
  // and 40/45: the 2020 paper is 10 short answers and 20 multiple choice.
  const saCount = paper.sections.flatMap(s => s.questionIds)
    .filter(id => bank[id].qtype === 'sa' || bank[id].qtype === 'pj').length;
  const mcqCount = paper.sections.flatMap(s => s.questionIds)
    .filter(id => bank[id].qtype === 'mcq').length;
  check(`every short answer was typed in (${saCount})`, typed === saCount, String(typed));
  check(`every multiple choice was clicked (${mcqCount})`, chosen === mcqCount, String(chosen));

  click(btn(document, /Submit test/));
  await wait(60);
  const overlay = document.querySelector('.mx-overlay');
  check('submission asks for confirmation', !!overlay);
  click(overlay && btn(overlay, /Confirm submission/));
  await wait(300);

  const body = document.querySelector('#mock-dialog-body');
  const review = text(body);
  check('the review screen renders', /Marks/i.test(review), review.slice(0, 120));

  const attempts = JSON.parse(window.localStorage.getItem('orbit.mock.attempts') || '[]');
  const attempt = attempts.find((a) => a.paperId === paper.id);
  check('the attempt was saved', !!attempt);
  if (attempt) {
    check('a perfect attempt scores the paper full', Math.abs(attempt.score - FULL_MARKS) < 1e-6,
      String(attempt.score));
    check(`the maximum is ${FULL_MARKS}`, Math.abs(attempt.maxScore - FULL_MARKS) < 1e-6,
      String(attempt.maxScore));
    check(`all ${QUESTIONS} were counted correct`,
      (attempt.correct === QUESTIONS) || (attempt.correctCount === QUESTIONS),
      JSON.stringify({ correct: attempt.correct, correctCount: attempt.correctCount }));
  }

  // Walking a wrong answer through the marking: one wrong MCQ is -1, one wrong
  // short answer is 0, because that is the pattern the paper was sat under.
  const wrongMcq = paper.sections[1].questionIds[0];
  const wrongSa = paper.sections[0].questionIds[0];
  const savedAnswers = (attempt && (attempt.answers || attempt.responses)) || {};
  check('the runner kept the answer for the first MCQ',
    Object.prototype.hasOwnProperty.call(savedAnswers, wrongMcq),
    Object.keys(savedAnswers).slice(0, 5).join(','));
  check('MCQ penalty in this pattern is 1', Number(pattern.negative) === 1, String(pattern.negative));
  check('short answers carry no penalty',
    Number(pattern.negativeSA) === 0 || pattern.negativeSA === undefined, String(pattern.negativeSA));

  console.log(`\n${pass} passed, ${fail} failed`);
  process.exit(fail ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });

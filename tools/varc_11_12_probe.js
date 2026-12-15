/* End-to-end sit, score and review checks for VARC 11 and 12.
 * Run after build: node tools/varc_11_12_probe.js 11 (and 12).
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

let html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');

// Attempts need an account, so the probe boots signed in. The session must
// exist before the app reads it, which means replacing the vendored client in
// the HTML text rather than patching the window afterwards.
const SIGNED_IN = `<script>
var supabase = { createClient: function () {
  var s = { access_token: 't', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'Rajat Agrawal' },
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
const open = html.indexOf('<script>var supabase=');
if (open < 0) throw new Error('vendored client block not found');
const close = html.indexOf('</script>', open) + '</script>'.length;
html = html.slice(0, open) + SIGNED_IN + html.slice(close);

const fail = [];
function ok(name, cond, detail) {
  if (cond) console.log('PASS', name, detail !== undefined ? `(${detail})` : '');
  else { console.log('FAIL', name, detail !== undefined ? `(${detail})` : ''); fail.push(name); }
}

const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  pretendToBeVisual: true,
  url: 'https://orbit.test/',
  beforeParse(win) {
    win.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
    win.HTMLDialogElement.prototype.close = function () { this.open = false; };
    win.HTMLMediaElement.prototype.play = () => Promise.resolve();
    win.scrollTo = () => {};
    win.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
    win.SpeechSynthesisUtterance = function () {};
    win.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
  }
});
const w = dom.window;
const d = w.document;
const $ = (s) => d.querySelector(s);
const $$ = (s) => [...d.querySelectorAll(s)];
const click = (el) => el && el.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const n = Number(process.argv[2]);
  if (![11,12].includes(n)) throw new Error('Pass 11 or 12');
  await wait(600);
  const DATA=w.ORBIT_MOCK_DATA;
  const stream=DATA.practice.find(x=>x.stream==='VARC');
  const paper=stream.groups.flatMap(g=>g.items).find(p=>p.id===`sec-varc-indore-${n}`);
  ok('paper registered',!!paper,n);
  if(!paper) throw new Error('missing paper');
  w.__orbitMocks.openSectionalCatalogue('VARC');
  await wait(300);
  let body=$('#mock-dialog-body');
  const card=[...body.querySelectorAll('article')].find(c=>c.textContent.includes(`Sectional VARC ${n}`));
  ok('paper appears on VARC shelf',!!card,n);
  if(!card) throw new Error('paper card missing');
  click([...card.querySelectorAll('button')].find(b=>/Start paper/.test(b.textContent)));
  await wait(200);
  const agree=$('#mx-agree');
  ok('confirmation present',!!agree);
  agree.checked=true; agree.dispatchEvent(new w.Event('change',{bubbles:true}));
  click([...body.querySelectorAll('button')].find(b=>/Begin test/.test(b.textContent)));
  await wait(250);
  const ids=paper.sections[0].questionIds, bank=DATA.bank;
  ok('paper has 45 questions', $$('.mx-palette-item').length===45);
  for(const [idx,correct] of [[0,true],[1,false]]) {
    click($$('.mx-palette-item')[idx]);
    const q=bank[ids[idx]],opts=$$('.mx-option');
    ok(`MCQ ${idx+1} displays four choices`,opts.length===4);
    click(opts[correct?q.answer:(q.answer+1)%4]);
  }
  for(const [idx,correct] of [[40,true],[41,false]]) {
    click($$('.mx-palette-item')[idx]);
    const q=bank[ids[idx]],input=$('#mx-sa-input');
    ok(`typed question ${idx+1} appears`,!!input && !!$('.mx-numpad'));
    input.value=correct?q.answerText:q.traps[0];
    input.dispatchEvent(new w.Event('input',{bubbles:true}));
    ok(`typed question ${idx+1} accepts its digits`,input.value===(correct?q.answerText:q.traps[0]));
  }
  click([...body.querySelectorAll('button')].find(b=>/Submit test/i.test(b.textContent)));
  const overlay=$('.mx-overlay');
  ok('submit confirmation appears',!!overlay);
  click([...overlay.querySelectorAll('button')].find(b=>/Confirm submission/i.test(b.textContent)));
  await wait(200);
  ok('two correct and two wrong score 6 / 180', /6\s*\/\s*180/.test(body.textContent),body.textContent.replace(/\s+/g,' ').slice(0,200));
  const review=[...body.querySelectorAll('button')].find(b=>/View Questions/i.test(b.textContent));
  ok('review available',!!review); click(review);
  ok('review opens question 1',/Question 1/.test(body.textContent));
  const solution=[...body.querySelectorAll('button')].find(b=>/View Solution/i.test(b.textContent));
  ok('worked solution available',!!solution);click(solution);
  ok('review includes explanation',body.textContent.includes(bank[ids[0]].explanation));
  for(let i=0;i<40;i++) {
    const next=[...body.querySelectorAll('.mx-rev-nav button')].find(b=>/Next/i.test(b.textContent));
    if(!next) throw new Error('Review next missing at '+i);
    click(next);
  }
  ok('typed question reachable in review',/Question 41/.test(body.textContent));
  const pjSol=[...body.querySelectorAll('button')].find(b=>/View Solution/i.test(b.textContent));
  ok('typed solution offered',!!pjSol);click(pjSol);
  ok('typed solution includes correct order',body.textContent.includes(bank[ids[40]].answerText));
  console.log(fail.length ? `FAILED: ${fail.join(', ')}` : `VARC ${n} sit, marking and review passed`);
  process.exit(fail.length ? 1 : 0);
})().catch(e=>{console.error(e);process.exit(1)});

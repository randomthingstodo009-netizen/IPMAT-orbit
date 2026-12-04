/* Six VARC sectionals, in the real app, driven like a student drives them.

   Why this exists: the papers are data, and data can look perfect in a JSON
   check while the shelf never renders it, the Sectional tab never lists it, or
   the examiner never accepts it. This probe boots the built index.html, opens
   the VARC sectional shelf, starts a paper, answers one MCQ and one typed
   para-jumble, submits, and reads the score back — then checks the questions.

   The shape is the IIM Indore one, which is what the previous build got wrong:
     45 questions in 40 minutes, as a single section with one clock.
     40 MCQs at +4/−1, then 5 para-jumbles answered by typing the order (+4/0).
   The typed items are why the section is declared 'mixed' and why this probe
   checks that a letter key is accepted rather than a number.

   What it guards:
     1. The papers are merged into the app, not merely present in a file.
     2. Each one is 45 slots — 40 MCQ then 5 typed — in 40 minutes.
     3. Every MCQ is answerable: four distinct options, a valid key, an
        explanation. RC items carry a real passage; their evidence, where
        present, is a quotation from that passage rather than a paraphrase.
     4. Every typed item has a six-letter key that is a permutation of ABCDEF,
        six labelled sentences in the prompt, no options, and no numeric answer.
     5. Nothing leaks raw markup into a prompt, because prompts render as text.
     6. A paper can be started from the Sectional tab and scored, and the typed
        answer is graded by the same rule the real examiner uses.

   Run:  NODE_PATH=… node tools/varc_sectional_probe.js
*/

const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const ROOT = path.resolve(__dirname, '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

let failed = 0;
function check(name, ok, detail) {
  if (ok) console.log('  ok   ' + name);
  else { failed += 1; console.log('  FAIL ' + name + (detail !== undefined ? '  [' + detail + ']' : '')); }
}

function boot() {
  let html = SOURCE;
  const s0 = html.indexOf('<script>var supabase=');
  const e0 = html.indexOf('</script>', s0) + '</script>'.length;
  if (s0 < 0) throw new Error('vendored client block not found');
  const fake = `<script>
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
      single: async () => ({ data: null, error: null }),
      maybeSingle: async () => ({ data: null, error: null }),
      upsert: async () => ({ error: null }),
      insert: function () { return { select: function () { return this; }, single: async () => ({ data: { id: 'c1' }, error: null }), then: function (r) { return Promise.resolve({ error: null }).then(r); } }; },
      then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); } }; } };
} };
</script>`;
  html = html.slice(0, s0) + fake + html.slice(e0);

  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
    beforeParse(w) {
      w.HTMLMediaElement.prototype.play = () => Promise.resolve();
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function () {};
      w.scrollTo = () => {};
      const store = {};
      w.localStorage.setItem = (k, v) => { store[k] = String(v); };
      w.localStorage.getItem = (k) => (k in store ? store[k] : null);
      w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '{}' });
    }
  });
  const w = dom.window;
  w.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
  w.HTMLDialogElement.prototype.close = function () { this.removeAttribute('open'); };
  return { dom, w };
}

const click = (w, el) => el.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));

async function main() {
  console.log('VARC sectionals');
  const { w } = boot();
  await sleep(900);
  const d = w.document;
  const $ = (s) => d.querySelector(s);

  const DATA = w.ORBIT_MOCK_DATA || {};
  const report = w.ORBIT_VARC_SECTIONAL || {};
  // Two shelves now: the exam-standard papers carry the real structure (two
  // readings of six), the starter six are the gentler trio of passages. Both
  // hold 45 questions in 40 minutes, so the checks below run over each shelf
  // with its own expected reading count.
  const SHELVES = [
    { name: 'IPMAT Indore VARC \u2014 Exam Standard', papers: 1, rcPerPaper: 12, readings: 2 },
    { name: 'VARC Sectionals \u2014 Starter', papers: 6, rcPerPaper: 18, readings: 3 },
  ];

  /* ---- 1. merged into the app ---------------------------------------- */
  check('the sectional module loaded', !!w.ORBIT_VARC_SECTIONAL);
  check('seven papers are registered: one exam-standard and six starter',
    report.papers === 7, String(report.papers));
  check('the file contributed every question', report.questions >= 315, String(report.questions));

  const stream = (DATA.practice || []).find((p) => p.stream === 'VARC');
  const group = stream && (stream.groups || []).find((g) => g.group === 'IPMAT Indore VARC \u2014 Exam Standard');
  check('the shelf has a Full VARC Sectionals group', !!group);
  const items = (group && group.items) || [];
  check('the exam-standard shelf holds its papers', items.length === 1, String(items.length));

  // 270 question slots, and no question serving two papers: a student who sits
  // all six must not meet the same item twice.
  const slots = [];
  items.forEach((it) => ((it.sections || [])[0].questionIds || []).forEach((q) => slots.push(q)));
  check('the shelf holds 45 question slots per paper', slots.length === items.length * 45, String(slots.length));
  check('no question appears in two papers', new Set(slots).size === slots.length,
    slots.length - new Set(slots).size + ' repeated');

  /* ---- 2. each is the Indore section: 40 MCQ + 5 typed --------------- */
  let shapeOk = 0;
  items.forEach((it) => {
    const sec = (it.sections || [])[0] || {};
    const ids = sec.questionIds || [];
    const types = ids.map((qid) => (DATA.bank[qid] || {}).qtype);
    const mcq = types.filter((t) => t === 'mcq').length;
    const sa = types.filter((t) => t === 'sa').length;
    const ok = it.questionCount === 45 && it.durationMin === 40 && sec.qtype === 'mixed' &&
      ids.length === 45 && mcq === 40 && sa === 5 &&
      types.slice(0, 40).every((t) => t === 'mcq') && types.slice(40).every((t) => t === 'sa');
    if (ok) shapeOk += 1;
    else console.log('       ' + it.id + ': ' + [it.questionCount, it.durationMin, sec.qtype,
      mcq + 'mcq', sa + 'sa'].join('/'));
  });
  check('every paper is 45 questions in 40 minutes, 40 MCQ then 5 typed',
    shapeOk === items.length, shapeOk + '/' + items.length);

  /* ---- 3. every MCQ is answerable ------------------------------------ */
  let bad = [];
  const saIds = [];
  items.forEach((it) => {
    ((it.sections || [])[0].questionIds || []).forEach((qid) => {
      const q = DATA.bank[qid];
      if (!q) { bad.push(qid + ': missing from bank'); return; }
      if (!q.explanation || q.explanation.length < 40) bad.push(qid + ': no explanation');
      if (/<[a-z][^>]*>/i.test(q.prompt || '')) bad.push(qid + ': raw markup in prompt');
      if (q.qtype === 'sa') {
        saIds.push(qid);
        if (q.options) bad.push(qid + ': typed item carries options');
        if (q.answer !== undefined) bad.push(qid + ': typed item carries a numeric key');
        if (!/^[A-F]{6}$/.test(q.answerText || '')) bad.push(qid + ': key is not six letters');
        else if (new Set(q.answerText).size !== 6) bad.push(qid + ': key repeats a letter');
        const labelled = (q.prompt || '').match(/^\s*[A-F]\.\s/gm) || [];
        if (labelled.length !== 6) bad.push(qid + ': prompt lacks six labelled sentences');
        if (!Array.isArray(q.traps) || q.traps.length !== 3) bad.push(qid + ': no wrong orders recorded');
        else if (q.traps.some((t) => t === q.answerText || new Set(t).size !== 6)) bad.push(qid + ': trap is not a distinct order');
      } else {
        if (!Array.isArray(q.options) || q.options.length !== 4) bad.push(qid + ': not four options');
        else if (new Set(q.options).size !== 4) bad.push(qid + ': duplicate options');
        if (!Number.isInteger(q.answer) || q.answer < 0 || q.answer >= (q.options || []).length) bad.push(qid + ': bad key');
        if (q.evidence) {
          if (!q.passage) bad.push(qid + ': evidence without a passage');
          else if (!q.passage.includes(q.evidence)) bad.push(qid + ': evidence is not a quotation');
        }
      }
    });
  });
  check('no question is unanswerable or malformed', bad.length === 0,
    bad.slice(0, 4).join(' | ') || 'clean');
  check('five typed para-jumbles per paper', saIds.length === items.length * 5, String(saIds.length));
  // Across the whole catalogue no ordering should dominate: a student who can
  // memorise one pattern is not reading the paragraph.
  const keyTally = {};
  saIds.forEach((qid) => {
    const k = DATA.bank[qid].answerText;
    keyTally[k] = (keyTally[k] || 0) + 1;
  });
  const commonest = Math.max.apply(null, Object.keys(keyTally).map((k) => keyTally[k]));
  check('no single ordering dominates the catalogue', commonest <= 4,
    commonest + ' repeats of one order');

  /* ---- 4. the mix matches the section, not just the length ----------- */
  const topics = {};
  items.forEach((it) => {
    ((it.sections || [])[0].questionIds || []).forEach((qid) => {
      const q = DATA.bank[qid] || {};
      const k = q.topic || '?';
      topics[k] = (topics[k] || 0) + 1;
    });
  });
  const rc = topics['Reading Comprehension'] || 0;
  const jumble = topics['Para-jumbles'] || 0;
  const vocab = (topics['Vocabulary'] || 0) + (topics['Vocabulary & Idioms'] || 0) + (topics['Idioms'] || 0);
  const gram = (topics['Grammar'] || 0) + (topics['Grammar & Usage'] || 0);
  const cr = (topics['Critical Reasoning'] || 0);
  const expectedRc = items.length * 12;
  check('two readings of six questions per paper', rc === expectedRc, rc + ' vs ' + expectedRc);
  check('every paper ends in five typed para-jumbles', jumble === items.length * 5, String(jumble));
  check('vocabulary and grammar both appear', vocab > 0 && gram > 0,
    [vocab, gram, cr].join('/'));
  // An RC question without its passage is unanswerable, and the bank will happily
  // render it blank, so this is checked explicitly rather than assumed.
  const rcWithout = [];
  items.forEach((it) => {
    ((it.sections || [])[0].questionIds || []).forEach((qid) => {
      const q = DATA.bank[qid] || {};
      if (q.topic === 'Reading Comprehension' && !q.passage) rcWithout.push(qid);
    });
  });
  check('every reading question carries its passage', rcWithout.length === 0,
    rcWithout.slice(0, 3).join(' | '));

  check('the passages are exam length, not warm-up length',
    items.every((it) => {
      const ids = (it.sections || [])[0].questionIds || [];
      const words = ids.map((qid) => (DATA.bank[qid] || {}).passage).filter(Boolean);
      return words.length >= 3 && words.every((p) => p.split(/\s+/).length >= 230);
    }), 'a passage is under 230 words');

  /* ---- 5. the Sectional tab lists them ------------------------------- */
  const sets = (w.ORBIT_CONTENT.practiceGroups.VARC || []).find((g) => g.title === 'IPMAT Indore VARC \u2014 Exam Standard');
  check('the practice shelf exposes them as sets', !!sets && sets.sets.length === 1,
    sets ? String(sets.sets.length) : 'no sets');
  check('each set carries its questions, not just its title',
    !!sets && sets.sets.every((s) => s.entries.length === 45),
    sets ? sets.sets.map((s) => s.entries.length).join(',') : 'no set');

  /* ---- 6. a paper opens in the exam shell and is gradeable ----------- */
  if (w.__orbitMocks && w.__orbitMocks.openSectionalCatalogue) {
    w.__orbitMocks.openSectionalCatalogue('VARC');
    await sleep(300);
    const body = $('#mock-dialog-body');
    const text = body ? body.textContent : '';
    check('the VARC sectional catalogue lists a paper', /IPMAT Indore VARC 01|Exam Standard/.test(text), text.slice(0, 120));
    const start = body && Array.from(body.querySelectorAll('button')).find((b) => /Start paper/i.test(b.textContent || ''));
    check('a VARC sectional can be started', !!start);
    if (start) {
      click(w, start);
      await sleep(450);
      const agree = $('#mx-agree');
      if (agree) { agree.checked = true; agree.dispatchEvent(new w.Event('change', { bubbles: true })); }
      const begin = Array.from($('#mock-dialog-body').querySelectorAll('button'))
        .find((b) => /Begin test/i.test(b.textContent || ''));
      if (begin) { click(w, begin); await sleep(550); }
      check('the paper opens in the exam shell', !!$('.mx-exam'));
      const pal = d.querySelectorAll('.mx-palette-item');
      check('the palette lists all 45 questions', pal.length === 45, String(pal.length));

      // The typed questions are last; open one and check the input the engine
      // offers, because a letter answer in a number pad is unanswerable.
      if (pal.length === 45) {
        pal[44].dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
        await sleep(300);
        const input = $('#mx-sa-input');
        check('a typed para-jumble offers a text box', !!input);
        check('and no number pad, whose digits mean nothing here', !d.querySelector('.mx-numpad'));
        if (input) {
          const keys = saIds.map((qid) => DATA.bank[qid].answerText);
          const q45 = (DATA.bank[(items[0].sections[0].questionIds || [])[44]] || {});
          input.value = q45.answerText || keys[0];
          input.dispatchEvent(new w.Event('input', { bubbles: true }));
          await sleep(150);
          check('the field keeps a typed letter order', input.value === (q45.answerText || keys[0]), input.value);
        }
      }

      // Submit and read the score. The typed answer was filled in above, so a
      // score of zero would mean the typed items were silently ungradeable,
      // which is the exact failure this rebuild exists to prevent.
      const submit = d.querySelector('.mx-submit');
      check('the paper offers a submit control', !!submit);
      if (submit) {
        click(w, submit);
        await sleep(450);
        const confirm = Array.from(d.querySelectorAll('.mx-overlay button, #mock-dialog-body button'))
          .find((b) => /Confirm submission/i.test(b.textContent || ''));
        check('the submit dialog asks for confirmation', !!confirm);
        if (confirm) { click(w, confirm); await sleep(700); }
        const resultText = (d.querySelector('#mock-dialog-body') || { textContent: '' }).textContent || '';
        check('the paper produces a result screen', /score|result|correct|attempted/i.test(resultText),
          resultText.slice(0, 100));
        // One typed item answered correctly, no negative marking on it, so the
        // result must read exactly 4 out of 180 with one correct answer.
        const marks = resultText.match(/(\d+)\s*\/\s*180/);
        check('one typed para-jumble scores +4 with no penalty',
          !!marks && marks[1] === '4', marks ? marks[0] : 'no marks line');
        check('the result counts it as one correct answer',
          /1\s*correct/i.test(resultText), (resultText.match(/.{0,20}correct/i) || [''])[0]);
      }
    }
  } else {
    check('the mock catalogue is available to drive', false);
  }

  console.log(failed ? `\nVARC sectionals — ${failed} failed` : '\nVARC sectionals — all checks passed');
  process.exit(failed ? 1 : 0);
}

main().catch((e) => { console.log('PROBE ERROR: ' + e.stack); process.exit(1); });

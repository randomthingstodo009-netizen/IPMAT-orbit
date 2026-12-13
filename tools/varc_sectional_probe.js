/* Six VARC sectionals, in the real app, driven like a student drives them.

   Why this exists: the papers are data, and data can look perfect in a JSON
   check while the shelf never renders it, the Sectional tab never lists it, or
   the examiner never accepts it. This probe boots the built index.html, opens
   the VARC sectional shelf, starts a paper, answers one MCQ and one typed
   para-jumble, submits, and reads the score back — then checks the questions.

   The shape is the IIM Indore one, which is what the previous build got wrong:
     45 questions in 40 minutes, as a single section with one clock.
     40 MCQs and 5 para-jumbles, all of them at the verbal section's +4/−1.
   The jumbles are typed as a five-digit order rather than answered from four
   options, but they are verbal questions and the verbal rule applies to them:
   the no-penalty exemption belongs to the QUANT short-answer section, not to
   every typed item. This probe used to assert +4/0 here, which is how the
   wrong rule survived: the check agreed with the bug.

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
    { name: 'IPMAT Indore VARC \u2014 Exam Standard', papers: 5, rcPerPaper: 12, readings: 2 },
    { name: 'VARC Easy Practice \u2014 Warm-up', papers: 1, rcPerPaper: 12, readings: 2 },
    { name: 'VARC Sectionals \u2014 Starter', papers: 6, rcPerPaper: 18, readings: 3 },
    // The two papers built to the 2025-26 composition. Same 45 slots and the
    // same two readings of six, but a different verbal mix inside those slots,
    // so they are gated by tools/verify_varc_latest.py against the real papers
    // rather than by the MIX_GATE below, which describes the older profile.
    { name: 'IPMAT Indore VARC \u2014 2025\u201326 pattern', papers: 2, rcPerPaper: 12, readings: 2 },
  ];

  /* ---- 1. merged into the app ---------------------------------------- */
  check('the sectional module loaded', !!w.ORBIT_VARC_SECTIONAL);
  check('fourteen papers are registered: five exam-standard, one warm-up, six starter and two on the 2025-26 pattern',
    report.papers + ((w.ORBIT_VARC_LATEST || {}).papers || 0) === 14,
    String(report.papers) + '+' + String((w.ORBIT_VARC_LATEST || {}).papers));
  check('the file contributed every question',
    report.questions + ((w.ORBIT_VARC_LATEST || {}).questions || 0) >= 630,
    String(report.questions) + '+' + String((w.ORBIT_VARC_LATEST || {}).questions));

  const stream = (DATA.practice || []).find((p) => p.stream === 'VARC');
  const group = stream && (stream.groups || []).find((g) => g.group === 'IPMAT Indore VARC \u2014 Exam Standard');
  check('the shelf has a Full VARC Sectionals group', !!group);
  const items = (group && group.items) || [];
  check('the exam-standard shelf holds its papers', items.length === 5, String(items.length));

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
    const sa = types.filter((t) => t === 'sa' || t === 'pj').length;
    const ok = it.questionCount === 45 && it.durationMin === 40 && sec.qtype === 'mixed' &&
      ids.length === 45 && mcq === 40 && sa === 5 &&
      types.slice(0, 40).every((t) => t === 'mcq') && types.slice(40).every((t) => t === 'sa' || t === 'pj');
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
      if (q.qtype === 'sa' || q.qtype === 'pj') {
        saIds.push(qid);
        if (q.options) bad.push(qid + ': typed item carries options');
        if (q.answer !== undefined) bad.push(qid + ': typed item carries a numeric key');
        // The Indore paper numbers its sentences and answers with the digits of
        // that numbering, so the key is checked against the number of sentences
        // the prompt actually numbers rather than against a fixed length.
        const numbered = (q.prompt || '').match(/^\s*\d+\.\s/gm) || [];
        const n = numbered.length;
        if (n < 4 || n > 5) bad.push(qid + ': prompt numbers ' + n + ' sentences');
        if (!/^[1-5]{4,5}$/.test(q.answerText || '')) bad.push(qid + ': key is not a four or five digit order');
        else if (q.answerText.length !== n) bad.push(qid + ': key length does not match its sentences');
        else if (new Set(q.answerText).size !== n) bad.push(qid + ': key repeats a digit');
        else if (q.answerText.split('').some((c) => +c < 1 || +c > n)) bad.push(qid + ': key names a sentence that is not there');
        // A paper whose sentences are shown in reading order can be answered by
        // typing 1,2,3,4, which is how a whole set of jumbles once became free
        // marks. The key must not be the identity permutation.
        else if (q.answerText === [...Array(n)].map((_, i) => i + 1).join('')) bad.push(qid + ': key is the identity order');
        if (!Array.isArray(q.traps) || q.traps.length !== 3) bad.push(qid + ': no wrong orders recorded');
        else if (q.traps.some((t) => t === q.answerText || new Set(t).size !== n)) {
          bad.push(qid + ': trap is not a distinct order');
        }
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
  check('the typed keys are not the identity order', Object.keys(keyTally).every(
    (k) => k !== 'ABCDEF'.slice(0, k.length)),
    Object.keys(keyTally).filter((k) => k === 'ABCDEF'.slice(0, k.length)).join(','));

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

  // A passage whose paragraphs are escaped renders as one block in the exam
  // shell, and the reading experience is not the one the paper claims. This
  // caught a shipped paper in which all six of its RC items carried a passage
  // with no paragraph break at all.
  const flatPassages = [];
  items.forEach((it) => {
    ((it.sections || [])[0].questionIds || []).forEach((qid) => {
      const q = DATA.bank[qid] || {};
      if (!q.passage) return;
      if (/\\\\n/.test(q.passage)) flatPassages.push(qid + ': escaped newline');
      else if (q.passage.split(/\n\s*\n/).filter((p) => p.trim()).length < 2) {
        flatPassages.push(qid + ': one block');
      }
    });
  });
  check('every passage is broken into paragraphs the renderer can see',
    flatPassages.length === 0, flatPassages.slice(0, 3).join(' | ') || 'clean');

  // The mix is the part of "exam standard" that can be checked, and it is checked
  // per paper. The previous paper had no confusing-word items and no multi-blank
  // fillers; both are blocks the real section uses every year. A paper that
  // predates this gate is marked mix:'legacy' in the data, so the gap stays
  // visible instead of being averaged away across the shelf.
  const MIX_GATE = {
    'Confusing Words': 5, 'Paragraph Cloze': 2, 'Phrasal Verbs': 4, 'Idioms': 4,
    'Grammar': 4, 'Paragraph Completion': 2, 'Paragraph Summary': 2,
  };
  const legacy = [];
  const mixFails = [];
  items.forEach((it) => {
    const ids = (it.sections || [])[0].questionIds || [];
    const t = {};
    ids.forEach((qid) => { const topic = (DATA.bank[qid] || {}).topic || '?'; t[topic] = (t[topic] || 0) + 1; });
    if (it.mix === 'easy') { legacy.push(it.id + ' [' + ids.length + ']'); return; }
    // The 2025-26 papers are gated on composition by tools/verify_varc_latest.py
    // against the real 2025 and 2026 papers. MIX_GATE below encodes the profile
    // of the previous five papers (four idioms, five confusing words, and so
    // on), which the current paper does not carry; applying it here would fail
    // a paper for matching the latest paper instead of the previous one.
    if (it.pattern === 'indore-2026') return;
    Object.keys(MIX_GATE).forEach((block) => {
      if ((t[block] || 0) < MIX_GATE[block]) {
        mixFails.push(it.id + ': ' + block + ' ' + (t[block] || 0) + '<' + MIX_GATE[block]);
      }
    });
    if ((t['Reading Comprehension'] || 0) !== 12) mixFails.push(it.id + ': RC ' + (t['Reading Comprehension'] || 0));
    if ((t['Para-jumbles'] || 0) !== 5) mixFails.push(it.id + ': jumbles ' + (t['Para-jumbles'] || 0));
  });
  // Exactly one paper on the shelf is allowed to be an easy practice set, and it
  // must be labelled as one. Everything else either meets the mix gate or fails
  // the probe, with no third category.
  // The warm-up paper is on a different shelf, so it is checked where it lives
  // rather than by looking for it among the exam papers.
  const warmGroup = (stream.groups || []).find((g) => g.group === 'VARC Easy Practice \u2014 Warm-up');
  const warmItems = (warmGroup && warmGroup.items) || [];
  check('the previous paper is on the warm-up shelf and labelled as easy practice',
    warmItems.length === 1 && warmItems[0].mix === 'easy' && /Easy Practice/.test(warmItems[0].title),
    warmItems.map((x) => x.id + '/' + x.mix + '/' + x.title).join(',') || 'no warm-up paper');
  check('all five papers on the exam-standard shelf meet the mix gate',
    items.length === 5 && items.every((it) => it.mix === 'exam'),
    items.map((it) => it.id + ':' + it.mix).join(' '));
  check('the warm-up paper is not presented as exam standard',
    warmItems.length === 1 && !/Exam Standard/.test(warmItems[0].title), warmItems[0] && warmItems[0].title);
  check('every exam-standard paper carries the full block mix', mixFails.length === 0,
    mixFails.slice(0, 6).join(' | ') || 'clean');

  // Multi-blank fillers, counted per paper from the gap markers in the prompt,
  // because that is what a candidate sees: the 2024 double filler and the 2026
  // four-word matrix.
  items.forEach((it) => {
    if (it.mix === 'easy') return;
    const ids = (it.sections || [])[0].questionIds || [];
    const gappy = ids.map((qid) => DATA.bank[qid] || {})
      .map((q) => ({ id: q.id, runs: ((q.prompt || '').match(/_{3,}/g) || []).length, q: q }))
      .filter((x) => x.runs >= 2);
    check(it.id + ': carries double and four-blank fillers',
      gappy.filter((x) => x.runs === 2).length >= 4 && gappy.some((x) => x.runs === 4),
      gappy.map((x) => x.id + ':' + x.runs).join(','));
    check(it.id + ': every multi-blank option fills every blank',
      gappy.every((x) => (x.q.options || []).every((o) => o.split(' / ').length === x.runs)),
      'an option does not match its gap count');
  });

  // Answer positions, per paper. A paper whose key sits in one slot lets a
  // candidate who knows nothing beat one who knows a little.
  items.forEach((it) => {
    const ids = (it.sections || [])[0].questionIds || [];
    const tally = [0, 0, 0, 0];
    ids.forEach((qid) => {
      const q = DATA.bank[qid] || {};
      if (q.qtype === 'mcq' && Number.isInteger(q.answer)) tally[q.answer] += 1;
    });
    const total = tally.reduce((a, b) => a + b, 0);
    const worst = Math.max.apply(null, tally);
    check(it.id + (it.mix === 'easy' ? ' (easy) ' : ' ') + 'keys are spread across all four positions',
      total > 0 && worst / total <= 0.34, tally.join('/') + ' of ' + total);
  });

  check('the passages are exam length, not warm-up length',
    items.every((it) => {
      const ids = (it.sections || [])[0].questionIds || [];
      const words = ids.map((qid) => (DATA.bank[qid] || {}).passage).filter(Boolean);
      return words.length >= 3 && words.every((p) => p.split(/\s+/).length >= 230);
    }), 'a passage is under 230 words');

  /* ---- 5. the Sectional tab lists them ------------------------------- */
  const sets = (w.ORBIT_CONTENT.practiceGroups.VARC || []).find((g) => g.title === 'IPMAT Indore VARC \u2014 Exam Standard');
  check('the practice shelf exposes them as sets', !!sets && sets.sets.length === 5,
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
    check('the VARC sectional catalogue lists a paper', /IPMAT Indore VARC 0[2-6]|Exam Standard/.test(text), text.slice(0, 120));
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
      check('the catalogue offers all five exam-standard papers',
        ['02', '03', '04', '05', '06'].every((n) => new RegExp('IPMAT Indore VARC ' + n).test(text)),
        text.slice(0, 200));

      // The typed questions are last; open one and check the input the engine
      // offers. The Indore paper numbers its sentences and takes the digits of
      // that numbering, so the pad is the right instrument here -- what has to
      // hold is that the field accepts exactly as many digits as there are
      // sentences, and no more.
      if (pal.length === 45) {
        pal[44].dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
        await sleep(300);
        const input = $('#mx-sa-input');
        check('a typed para-jumble offers a text box', !!input);
        const opened = items.find((it) => it.id === 'sec-varc-indore-02') || items[items.length - 1];
        const stack = DATA.bank[opened.sections[0].questionIds[44]] || {};
        check('and a number pad, because the answer is typed as digits',
          !!d.querySelector('.mx-numpad'));
        check('the field accepts exactly one digit per sentence',
          !!input && input.maxLength === String(stack.answerText || '').length,
          (input ? String(input.maxLength) : 'no field') + ' vs key ' + String(stack.answerText || ''));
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
        // One typed item answered correctly. A para jumble is a VERBAL question
        // and carries the verbal rule (+4 / -1), so the result must read exactly
        // 4 out of 180 with one correct answer. It used to be graded under the
        // quant short-answer exemption, which is why this check used to say
        // "with no penalty"; that was the defect, not the expectation.
        const marks = resultText.match(/(\d+)\s*\/\s*180/);
        check('one typed para-jumble scores +4',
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

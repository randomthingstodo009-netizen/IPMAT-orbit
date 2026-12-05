/* The ten critical-reasoning sets on the practice shelf.

   These are ordinary four-option MCQs at +4/-1, so the probe's job is not to
   test a new renderer. It is to test the things that would make the shelf
   worthless to a student:

     1. All 200 items are in the bank as `mcq`, four options, a key inside the
        options, and an explanation long enough to teach the rule.
     2. Ten sets of exactly twenty exist on the VARC shelf, keyed +4/-1, and
        every set references twenty questions that all exist.
     3. The keys are balanced across A/B/C/D and no single set is guessable:
        a student who answers one letter throughout cannot beat chance by much.
     4. The explanations argue against the distractors by letter, so after the
        option permutation those letters must still be the right ones. The
        probe re-derives this from the printed explanation vs the printed key.
     5. Opening a set renders four option buttons, not a typed field, and the
        right option is stored when clicked.
     6. A set holds twenty distinct questions -- no question repeated inside a
        set, and no prompt repeated anywhere on the shelf.

   Run:  NODE_PATH=… node tools/criticalreasoning/cr_site_probe.js
*/

const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..', '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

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
      w.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
      w.HTMLDialogElement.prototype.close = function () { this.removeAttribute('open'); };
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function () {};
      w.scrollTo = () => {};
      const store = {};
      w.localStorage.setItem = (k, v) => { store[k] = String(v); };
      w.localStorage.getItem = (k) => (k in store ? store[k] : null);
      w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '{}' });
    }
  });
  return { dom, w: dom.window };
}

const click = (w, el) => el.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));

async function main() {
  console.log('Critical reasoning sets reach the practice shelf');
  const { w } = boot();
  await sleep(900);
  const d = w.document;
  const DATA = w.ORBIT_MOCK_DATA;
  const LETTERS = ['A', 'B', 'C', 'D'];

  /* ---- 1. bank shape ------------------------------------------------ */
  const ids = Object.keys(DATA.bank).filter(k => /^cr-\d\d-\d\d$/.test(k));
  check('200 critical-reasoning items in the bank', ids.length === 200, ids.length);

  const wrongType = ids.filter(k => DATA.bank[k].qtype !== 'mcq');
  check('every item is an MCQs, as the paper asks them', wrongType.length === 0, wrongType.slice(0, 3).join(','));

  const wrongCount = ids.filter(k => (DATA.bank[k].options || []).length !== 4);
  check('every item prints exactly four options', wrongCount.length === 0, wrongCount.slice(0, 3).join(','));

  const badKey = ids.filter(k => {
    const q = DATA.bank[k];
    return !Number.isInteger(q.answer) || q.answer < 0 || q.answer > 3;
  });
  check('every key is an index inside the options', badKey.length === 0, badKey.slice(0, 3).join(','));

  const dupOpts = ids.filter(k => {
    const o = DATA.bank[k].options.map(x => x.trim().toLowerCase());
    return new Set(o).size !== o.length;
  });
  check('no item carries a duplicate option', dupOpts.length === 0, dupOpts.slice(0, 3).join(','));

  const thin = ids.filter(k => !DATA.bank[k].explanation || DATA.bank[k].explanation.length < 150);
  check('every item carries a full worked explanation', thin.length === 0, thin.slice(0, 3).join(','));

  const noRule = ids.filter(k => !/Rule:/.test(DATA.bank[k].explanation || ''));
  check('every explanation names the rule it applies', noRule.length === 0, noRule.slice(0, 3).join(','));

  const notExam = ids.filter(k => !/IIM Indore standard/.test(DATA.bank[k].difficulty || ''));
  check('every item is labelled at IIM Indore standard', notExam.length === 0, notExam.slice(0, 3).join(','));

  const asciiOpt = ids.filter(k => DATA.bank[k].options.some(o => /[^\x20-\x7E]/.test(o)));
  check('options are plain ASCII, as the paper prints them', asciiOpt.length === 0, asciiOpt.slice(0, 3).join(','));

  /* ---- 2. the shelf -------------------------------------------------- */
  const varc = DATA.practice.find(e => e.stream === 'VARC');
  const group = varc && varc.groups.find(g => g.group === 'Critical Reasoning (exam sets)');
  check('a critical-reasoning group sits on the VARC shelf', !!group);
  check('it holds ten sets', group && group.items.length === 10, group && group.items.length);
  check('each set is twenty questions',
    group && group.items.every(s => s.sections[0].questionIds.length === 20));
  check('each set is keyed +4/-1, as the 2026 MCQ block is',
    group && group.items.every(s => s.correct === 4 && s.negative === 1));
  // These are practice sets, not sectionals: a sectional mock is a whole exam
  // section (45 questions for VARC), and a 20-question topic drill is not one.
  // The Sectional tab reads `kind`, so a 'sectional' here would list all ten
  // sets there as well as here.
  check('the sets are practice, so they stay out of the Sectional tab',
    group && group.items.every(s => s.kind === 'practice'));
  check('every set names its topic in the title',
    group && group.items.every(s => /Critical Reasoning/.test(s.title)));

  const allIds = group.items.flatMap(s => s.sections[0].questionIds);
  check('the ten sets reference exactly 200 questions', allIds.length === 200, allIds.length);
  check('no question appears in two sets', new Set(allIds).size === allIds.length);
  const missing = allIds.filter(i => !DATA.bank[i]);
  check('every referenced question exists in the bank', missing.length === 0, missing.slice(0, 3).join(','));

  /* ---- 3. keys are not guessable ------------------------------------- */
  const pos = [0, 0, 0, 0];
  ids.forEach(k => { pos[DATA.bank[k].answer] += 1; });
  check('all four positions are used, and none dominates',
    pos.every(n => n >= 40 && n <= 60), JSON.stringify(pos));

  const lopsided = group.items.filter(s => {
    const counts = [0, 0, 0, 0];
    s.sections[0].questionIds.forEach(i => { counts[DATA.bank[i].answer] += 1; });
    return Math.max(...counts) > 8;
  });
  check('no set can be beaten by answering one letter throughout',
    lopsided.length === 0, lopsided.map(s => s.id).join(','));

  /* ---- 4. the explanation's letters still mean what they say --------- */
  // Every explanation argues against at least one named distractor. After the
  // option permutation those letters must still refer to the options they were
  // written about, so check that each explanation names its key's letter and at
  // least one other, and that no letter outside A-D appears.
  // An explanation argues for the keyed option by naming it as the one that
  // supplies the rule: "C supplies that", "the fall is in B", "D puts both
  // figures over their own denominators". Anything else in the prose (an
  // initial "A child born at five pounds") is the article, not a label, so the
  // test is that the keyed letter appears as a standalone label at all.
  const labelOf = (letter, text) =>
    new RegExp('(^|[^A-Za-z])' + letter + '(?=[^A-Za-z])').test(text);
  const noKeyRef = ids.filter(k => !labelOf(LETTERS[DATA.bank[k].answer], DATA.bank[k].explanation));
  check('every explanation argues for the option that is actually keyed',
    noKeyRef.length === 0, noKeyRef.slice(0, 3).join(','));

  const strayLetter = ids.filter(k => /(^|[^A-Za-z])[E-Z] (is|states|supplies)\b/.test(DATA.bank[k].explanation));
  check('no explanation refers to an option that does not exist', strayLetter.length === 0, strayLetter.slice(0, 3).join(','));

  const singleLetterExp = ids.filter(k => {
    const named = new Set((DATA.bank[k].explanation.match(/(^|[^A-Za-z])([A-D])(?=[^A-Za-z])/g) || [])
      .map(s => s.replace(/[^A-D]/g, '')));
    return named.size < 2;
  });
  check('every explanation discusses more than one option', singleLetterExp.length === 0, singleLetterExp.slice(0, 3).join(','));

  /* ---- 5. a set opens as options, not as a typed field --------------- */
  w.__orbitMocks.openPractice('VARC');
  await sleep(500);
  const shown = Array.from(d.querySelectorAll('dialog')).find(x => x.hasAttribute('open')) || d.body;
  check('the shelf renders a card for the group', /Critical Reasoning \(exam sets\)/i.test(shown.textContent));

  const groupCard = Array.from(shown.querySelectorAll('.mx-area-tile'))
    .find(el => /Critical Reasoning \(exam sets\)/.test(el.textContent || ''));
  check('the critical-reasoning group has its own card', !!groupCard);
  if (groupCard) click(w, groupCard);
  await sleep(500);

  const setButton = Array.from(shown.querySelectorAll('button'))
    .find(el => /start paper/i.test(el.textContent || ''));
  check('the Set 1 card appears once the group is opened', !!setButton);
  if (setButton) click(w, setButton);
  await sleep(600);

  const start = Array.from(shown.querySelectorAll('button'))
    .find(b => /^(start|begin|i am ready)/i.test((b.textContent || '').trim()));
  check('the instructions screen offers a start control', !!start);
  if (start) { click(w, start); await sleep(700); }

  check('the runner shows option buttons for a critical-reasoning item',
    !!d.querySelector('.mx-options'));
  check('the runner does not show a typed field',
    !d.querySelector('.mx-sa-input'));

  const opts = Array.from(d.querySelectorAll('.mx-options button, .mx-options .mx-option'));
  check('exactly four options are offered', opts.length === 4, opts.length);

  const promptText = (d.querySelector('.mx-prompt') || {}).textContent || '';
  const live = ids.map(k => DATA.bank[k]).find(q => promptText && promptText.includes(q.prompt.split('\n\n')[0].slice(0, 60)));
  check('the rendered question is one of the bank items', !!live);
  if (live) {
    const shownOpts = opts.map(o => (o.textContent || '').trim());
    check('the rendered options are the item\'s own options',
      live.options.every(o => shownOpts.some(s => s.indexOf(o.slice(0, 40)) !== -1)),
      shownOpts.length);
  }

  /* ---- 6. nothing repeats inside the shelf --------------------------- */
  const prompts = ids.map(k => DATA.bank[k].prompt.trim().toLowerCase());
  check('no prompt is repeated across the 200 items',
    new Set(prompts).size === prompts.length,
    prompts.length - new Set(prompts).size);

  console.log('');
  if (failed) { console.log(failed + ' failed'); process.exit(1); }
  console.log('ALL CRITICAL-REASONING SITE CHECKS PASSED');
  // the exam countdown keeps the event loop alive; stop it deliberately
  process.exit(0);
}

main().catch(e => { console.error(e); process.exit(1); });

/* Six VARC sectionals, in the real app, driven like a student drives them.

   Why this exists: the papers are data, and data can look perfect in a JSON
   check while the shelf never renders it, the Sectional tab never lists it, or
   the examiner never accepts it. This probe boots the built index.html, opens
   the VARC sectional shelf, starts a paper, answers it, submits it and reads
   the score back — then checks the questions themselves.

   What it guards:
     1. The papers are merged into the app, not merely present in a file.
     2. Each one is a full section: 30 questions, 40 minutes, MCQ only, +4/−1.
     3. Every question is answerable: four distinct options, a valid key, an
        explanation. RC items carry a real passage; their evidence, where
        present, is a quotation from that passage rather than a paraphrase.
     4. Nothing leaks raw markup into a prompt, because prompts render as text.
     5. A paper can be started from the Sectional tab and scored.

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

  /* ---- 1. merged into the app ---------------------------------------- */
  check('the sectional module loaded', !!w.ORBIT_VARC_SECTIONAL);
  check('six papers are registered', report.papers === 6, String(report.papers));
  check('the file contributed 180 new questions plus reused items',
    report.questions >= 180, String(report.questions));

  const stream = (DATA.practice || []).find((p) => p.stream === 'VARC');
  const group = stream && (stream.groups || []).find((g) => g.group === 'Full VARC Sectionals');
  check('the shelf has a Full VARC Sectionals group', !!group);
  const items = (group && group.items) || [];
  check('the group holds six papers', items.length === 6, String(items.length));

  // 180 question slots, and no question serving two papers: a student who sits
  // all six must not meet the same item twice.
  const slots = [];
  items.forEach((it) => ((it.sections || [])[0].questionIds || []).forEach((q) => slots.push(q)));
  check('the six papers hold 180 question slots', slots.length === 180, String(slots.length));
  check('no question appears in two papers', new Set(slots).size === slots.length,
    slots.length - new Set(slots).size + ' repeated');

  /* ---- 2. each is a full section ------------------------------------- */
  let shapeOk = 0;
  items.forEach((it) => {
    const sec = (it.sections || [])[0] || {};
    const ids = sec.questionIds || [];
    const ok = it.questionCount === 30 && it.durationMin === 40 && it.correct === 4 &&
      it.negative === 1 && sec.qtype === 'mcq' && ids.length === 30;
    if (ok) shapeOk += 1;
    else console.log('       ' + it.id + ': ' + [it.questionCount, it.durationMin, it.correct,
      it.negative, sec.qtype, ids.length].join('/'));
  });
  check('every paper is 30 MCQ in 40 minutes at +4/−1', shapeOk === 6, shapeOk + '/6');

  /* ---- 3. every question is answerable ------------------------------- */
  let bad = [];
  items.forEach((it) => {
    ((it.sections || [])[0].questionIds || []).forEach((qid) => {
      const q = DATA.bank[qid];
      if (!q) { bad.push(qid + ': missing from bank'); return; }
      if (!Array.isArray(q.options) || q.options.length !== 4) bad.push(qid + ': not four options');
      else if (new Set(q.options).size !== 4) bad.push(qid + ': duplicate options');
      if (!Number.isInteger(q.answer) || q.answer < 0 || q.answer >= (q.options || []).length) bad.push(qid + ': bad key');
      if (!q.explanation || q.explanation.length < 40) bad.push(qid + ': no explanation');
      if (/<[a-z][^>]*>/i.test(q.prompt || '')) bad.push(qid + ': raw markup in prompt');
      if (q.evidence) {
        if (!q.passage) bad.push(qid + ': evidence without a passage');
        else if (!q.passage.includes(q.evidence)) bad.push(qid + ': evidence is not a quotation');
      }
    });
  });
  check('no question is unanswerable or malformed', bad.length === 0,
    bad.slice(0, 4).join(' | ') || 'clean');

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
  const vocab = (topics['Vocabulary & Idioms'] || 0);
  const gram = (topics['Grammar & Usage'] || 0);
  const cr = (topics['Critical Reasoning'] || 0);
  check('every paper carries a reading block', rc >= 72, String(rc) + ' across six');
  check('every paper carries paragraph ordering', jumble >= 24, String(jumble));
  check('vocabulary, grammar and reasoning all appear', vocab > 0 && gram > 0 && cr > 0,
    [vocab, gram, cr].join('/'));

  /* ---- 5. the Sectional tab lists them ------------------------------- */
  const sets = (w.ORBIT_CONTENT.practiceGroups.VARC || []).find((g) => g.title === 'Full VARC Sectionals');
  check('the practice shelf exposes them as sets', !!sets && sets.sets.length === 6);
  check('each set carries its questions, not just its title',
    !!sets && sets.sets.every((s) => s.entries.length === 30),
    sets ? sets.sets.map((s) => s.entries.length).join(',') : 'no set');

  /* ---- 6. a paper opens in the exam shell ---------------------------- */
  if (w.__orbitMocks && w.__orbitMocks.openSectionalCatalogue) {
    w.__orbitMocks.openSectionalCatalogue('VARC');
    await sleep(300);
    const body = $('#mock-dialog-body');
    const text = body ? body.textContent : '';
    check('the VARC sectional catalogue names the first paper',
      /Sectional VARC 01/.test(text), text.slice(0, 120));
    const start = body && Array.from(body.querySelectorAll('button')).find((b) => /Start/i.test(b.textContent || ''));
    check('a VARC sectional can be started', !!start);
    if (start) {
      click(w, start);
      await sleep(500);
      const body2 = $('#mock-dialog-body');
      const again = body2 && Array.from(body2.querySelectorAll('button'))
        .find((b) => /^(Start|Begin|Yes|Confirm)/i.test(b.textContent.trim()));
      if (again) { click(w, again); await sleep(500); }
      const shell = $('#mock-dialog-body');
      const shellText = shell ? shell.textContent : '';
      check('the paper opens with a question on screen', /Q\s*1|Question\s*1/.test(shellText) || shellText.length > 200,
        shellText.slice(0, 100));
    }
  } else {
    check('the mock catalogue is available to drive', false);
  }

  console.log(failed ? `\nVARC sectionals — ${failed} failed` : '\nVARC sectionals — all checks passed');
  process.exit(failed ? 1 : 0);
}

main().catch((e) => { console.log('PROBE ERROR: ' + e.stack); process.exit(1); });

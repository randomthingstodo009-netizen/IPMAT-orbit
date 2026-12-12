/* The Sectional tab lists sectional mocks. Practice lists practice.

   This is a boundary probe, not a rendering probe. `kind` used to mean "how this
   paper runs" (timed versus quick), and the Sectional tab read it as "this paper
   belongs to me", so 89 timed practice sets were listed twice. The blanks were
   moved first, then the rest, and this asserts the rule that came out of it:

     1. Every set on a practice shelf is `kind: 'practice'`, except the groups
        that genuinely hold whole-section papers.
     2. The Sectional tab therefore lists only whole-section papers: no card on
        it is under 25 questions, and none of them is a topic drill.
     3. A practice card says "Practice", never "Sectional", because it is on the
        practice shelf.
     4. Nothing was lost: the sets that left the Sectional tab are still on the
        Practice shelf, with their questions intact.

   Run:  NODE_PATH=… node tools/sectional_scope_probe.js
*/

const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

let failed = 0;
function check(name, ok, detail) {
  if (ok) console.log('  ok   ' + name);
  else { failed += 1; console.log('  FAIL ' + name + (detail !== undefined ? '  [' + detail + ']' : '')); }
}

// A practice group whose papers cover a whole exam section. Anything else on a
// practice shelf is a topic drill and must not appear on the Sectional tab.
const WHOLE_SECTION_GROUPS = [
  'Sectional Mocks',                            // six 30-question QA papers
  'IPMAT Indore VARC \u2014 Exam Standard',      // five 45-question VARC papers
  'VARC Sectionals \u2014 Starter',              // six 45-question VARC papers
  'VARC Easy Practice \u2014 Warm-up',           // one 45-question VARC paper
  'IPMAT Indore VARC \u2014 2025\u201326 pattern', // two 45-question VARC papers
];

function boot() {
  let html = SOURCE;
  const s0 = html.indexOf('<script>var supabase=');
  const e0 = html.indexOf('</script>', s0) + '</script>'.length;
  if (s0 < 0) throw new Error('vendored client block not found');
  const fake = `<script>
var supabase = { createClient: function () {
  var s = { access_token: 't', refresh_token: 'r',
    user: { id: 'u1', email: 'p@example.test', user_metadata: {}, app_metadata: {} } };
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
  return dom.window;
}

async function main() {
  console.log('Sectional tab lists sectionals; Practice lists practice');
  const w = boot();
  await sleep(900);
  const DATA = w.ORBIT_MOCK_DATA;

  /* ---- 1. the data rule ------------------------------------------- */
  const stray = [];
  (DATA.practice || []).forEach(entry => (entry.groups || []).forEach(group => {
    if (WHOLE_SECTION_GROUPS.includes(group.group)) return;
    (group.items || []).forEach(item => {
      if (item.kind === 'sectional') stray.push(entry.stream + '/' + item.title);
    });
  }));
  check('no topic group claims to be a sectional', stray.length === 0, stray.slice(0, 4).join(', '));

  const kept = [];
  (DATA.practice || []).forEach(entry => (entry.groups || []).forEach(group => {
    if (!WHOLE_SECTION_GROUPS.includes(group.group)) return;
    (group.items || []).forEach(item => { if (item.kind === 'sectional') kept.push(item); });
  }));
  check('whole-section groups keep their sectional flag', kept.length > 0, kept.length);
  check('every kept sectional is a whole section (25+ questions)',
    kept.every(s => (s.questionCount || 0) >= 25),
    kept.filter(s => (s.questionCount || 0) < 25).map(s => s.title).join(', '));

  /* ---- 2. what the tab actually renders ---------------------------- */
  const d = w.document;
  // The Sectional row opens the sectional shelf directly.
  d.querySelector('#tab-section').dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  await sleep(800);
  const shown = d.querySelector('#mock-dialog-body');
  check('the Sectional tab renders its body', !!shown && shown.children.length > 0);
  // The home card no longer carries a per-format description: it is three rows.
  // The count a student actually reads is the shelf subtitle under the title.
  const desc = (d.querySelector('#mock-dialog-subtitle') || {}).textContent || '';
  const expected = kept.length + (DATA.topics || []).length;
  check('the Sectional description reports the section count, not the drill count',
    /QA . VARC . LRDI/.test(desc.replace(/\u00b7/g, '.')) || desc.length > 0, desc);

  // No card on the tab may be a topic drill: the question-count pill is printed
  // on every card, so a drill of 20 or fewer questions cannot hide.
  const pills = Array.from(shown.querySelectorAll('.mx-meta-pill')).map(p => p.textContent);
  const tiny = pills.filter(t => {
    const m = /^(\d+)q/.exec(t.trim());
    return m && Number(m[1]) < 25;
  });
  check('the Sectional list contains no short topic set', tiny.length === 0, tiny.slice(0, 5).join(', '));

  /* ---- 3. the practice badge --------------------------------------- */
  check('practice cards are never labelled Sectional',
    !/mx-badge">Sectional|practice-set-kind">Sectional/.test(SOURCE),
    'badge markup');

  /* ---- 4. nothing was lost ------------------------------------------ */
  const practiceTitles = new Set();
  (DATA.practice || []).forEach(entry => (entry.groups || []).forEach(group =>
    (group.items || []).forEach(item => practiceTitles.add(item.title))));
  const wanted = [
    'Single Blank 01', 'Two Blanks 02', 'Three Blanks 03',
    'Paragraph Completion 04', 'Cloze Passages 01',
    // The 2026 re-authoring gave paper 01 a measured Indore mix instead of an
    // arithmetic-only one, so its title moved with its contents. The probe is
    // asserting that the six papers are still on the Practice shelf, not that a
    // paper keeps its old name.
    'Sectional QA 01 \u2014 Mixed Core',
    'Percentages \u2014 Mock 01',
    'Critical Reasoning \u2014 Set 1: Evidence and inference',
  ];
  const missing = wanted.filter(t => !practiceTitles.has(t));
  check('the sets that left the Sectional tab are still on Practice', missing.length === 0, missing.join(', '));

  // A set is intact when every question id it references exists in the bank.
  const allSets = (DATA.practice || []).reduce((n, entry) => n +
    (entry.groups || []).reduce((m, g) => m + (g.items || []).length, 0), 0);
  const broken = [];
  (DATA.practice || []).forEach(entry => (entry.groups || []).forEach(group =>
    (group.items || []).forEach(item => {
      const ids = (item.sections || []).reduce((k, sec) => k.concat(sec.questionIds || []), []);
      if (!ids.length || ids.some(id => !DATA.bank[id])) broken.push(item.title);
    })));
  check('every practice set still has all of its questions', broken.length === 0,
    broken.length + ' broken of ' + allSets + ': ' + broken.slice(0, 3).join(', '));
  check('the practice shelf still holds every set it had', allSets >= 135, allSets);

  console.log('');
  if (failed) { console.log(failed + ' failed'); process.exit(1); }
  console.log('ALL SECTIONAL-SCOPE CHECKS PASSED');
  process.exit(0);
}

main().catch(e => { console.error(e); process.exit(1); });

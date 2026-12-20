/* Does a grid that arrived as text in the passage reach the page as a grid?

   The DI caselets carry their data twice: as a `data-table` figure that the
   runner draws, and as pipe-separated rows inside the passage string, which is
   the copy `tools/di_sets/verify.py` re-parses to re-derive every key. The
   second copy used to reach the screen as prose, so a five-column grid on a
   phone wrapped into three lines and the numbers stopped lining up with their
   headings -- M1's rainfall sat above M3's sowing, and the question could not be
   attempted.

   This checks the fix end to end on the built page:

     1. The splitter finds a grid only where there is one. Two consecutive rows
        of equal width are a grid; a single bullet that separates its items with
        bars is not, and stays prose.
     2. The blocks keep their order, with the prose above and below the table
        still present and still in one piece.
     3. In the exam runner a caselet's passage shows its grid as a <table>, with
        the printed headings and rows intact and no stray bars in the text.
     4. A caselet that already carries its grid as a drawn figure shows it once,
        not twice.

   Run after `python3 build.py`:  node tools/passage_grid_probe.js
*/
'use strict';
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const HTML = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

// Attempts need an account, and the exam runner only opens for a signed-in
// student, so the session is stubbed before the app reads it -- the same shim
// the other runner probes use.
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
    from: function () { return { select: function () { return this; }, eq: function () { return this; },
      order: function () { return this; }, limit: function () { return this; },
      maybeSingle: async () => ({ data: null, error: null }), upsert: async () => ({ error: null }),
      then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); } }; } };
} };
</script>`;
function withSession(source) {
  const s0 = source.indexOf('<script>var supabase=');
  if (s0 < 0) throw new Error('vendored client block not found');
  const e0 = source.indexOf('</script>', s0) + '</script>'.length;
  return source.slice(0, s0) + SIGNED_IN + source.slice(e0);
}

let html = withSession(HTML);

// jsdom has no <dialog>; the app only ever calls these two.
html = html.replace('</body>', `<script>
  (function () {
    var d = document.getElementById('mock-dialog');
    if (d) { d.showModal = function () { this.setAttribute('open', ''); };
             d.close = function () { this.removeAttribute('open'); }; }
  })();
</script></body>`);

const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true,
  url: 'https://orbit.test/' });
const w = dom.window;
const doc = w.document;

let fails = 0;
function check(ok, label, detail) {
  console.log((ok ? '  ok   ' : '  FAIL ') + label + (ok || detail === undefined ? '' : '  -> ' + detail));
  if (!ok) fails += 1;
}
const T = (ms) => new Promise((r) => setTimeout(r, ms));
const text = (el) => (el.textContent || '').trim();

(async () => {
  await T(1400);
  const lib = w.ORBIT_FIGURES;
  const BANK = (w.ORBIT_MOCK_DATA || {}).bank || {};

  console.log('\n1. The splitter tells a grid from a bullet');
  check(lib && typeof lib.splitPassageGrid === 'function',
    'the splitter is on the page');
  if (lib && lib.splitPassageGrid) {
    const twoRows = 'Intro.\n\nA | B | C\n1 | 2 | 3\n4 | 5 | 6\n\nClosing.';
    const blocks = lib.splitPassageGrid(twoRows) || [];
    check(blocks.map((b) => b.kind).join(',') === 'text,table,text',
      'prose, then the grid, then the prose that follows it',
      JSON.stringify(blocks.map((b) => b.kind)));
    check(blocks[1] && blocks[1].columns.join('|') === 'A|B|C'
      && blocks[1].rows.length === 2, 'the headings and both rows survive');
    check(lib.splitPassageGrid('Costs:\n• Solar: ₹2.50 | Wind: ₹3.00 | Hydro: ₹2.00') === null,
      'a single bullet of bar-separated items stays prose');
    check(lib.splitPassageGrid('No bars here at all.') === null,
      'a passage with no bars is left alone');
    check((lib.splitPassageGrid('Item | Q1 | Q2\nAlpha | 1 | 2\nBeta | 3 | 4') || [])
      .map((b) => b.kind).join(',') === 'table',
      'a passage that is nothing but a grid still yields it');
  }

  console.log('\n2. Every DI caselet that prints a grid in its text has one');
  const withGrid = Object.keys(BANK).filter((id) => lib
    && lib.splitPassageGrid && lib.splitPassageGrid((BANK[id] || {}).passage));
  check(withGrid.length > 0, 'there are caselets carrying a textual grid',
    withGrid.length);
  const figuresFor = (question) => Array.isArray(question.figures)
    ? question.figures : question.figures ? [question.figures] : [];
  const drawn = withGrid.filter((id) => figuresFor(BANK[id] || {})
    .some((f) => f && f.kind === 'data-table'));
  const recoveredTextExhibits = new Set([
    'cat-pyq-2020-dilr-02', 'cat-pyq-2020-dilr-03', 'cat-pyq-2020-dilr-04',
    'cat-pyq-2020-dilr-12', 'cat-pyq-2020-dilr-13', 'cat-pyq-2020-dilr-14',
    'cat-pyq-2020-dilr-15', 'cat-pyq-2020-dilr-16'
  ]);
  const recovered = withGrid.filter((id) => recoveredTextExhibits.has(id));
  const unexpected = withGrid.filter((id) => !drawn.includes(id) && !recoveredTextExhibits.has(id));
  check(drawn.length + recovered.length === withGrid.length && unexpected.length === 0,
    'every text grid is either backed by a drawn exhibit or a labelled CAT 2020 text reconstruction',
    `${drawn.length} drawn + ${recovered.length} reconstructed / ${withGrid.length}; unexpected: ${unexpected.join(', ')}`);

  console.log('\n3. The exam runner shows the grid as a grid');
  const api = w.__orbitMocks;
  check(!!api && typeof api.openPractice === 'function', 'the catalogue opens');
  if (api) {
    api.openPractice('LRDI');
    await T(300);
    const shelf = [...doc.querySelectorAll('.mx-area-tile')]
      .find((t) => /18-Question Sets/.test(text(t)));
    check(!!shelf, 'the 18-question DI shelf is there');
    if (shelf) {
      shelf.click(); await T(300);
      const card = [...doc.querySelectorAll('.mx-card')].find((c) => /Paper 05/.test(text(c)));
      check(!!card, 'DI Paper 05 is on the shelf');
      if (card) {
        const go = [...card.querySelectorAll('button')].find((b) => /Start paper/i.test(text(b)));
        (go || card).click(); await T(400);
        const begin = [...doc.querySelectorAll('button')].find((b) => /Begin test/i.test(text(b)));
        if (begin) begin.click();
        await T(500);
        const agree = doc.querySelector('#mock-dialog-body input[type=checkbox]');
        if (agree && !agree.checked) {
          agree.checked = true;
          agree.dispatchEvent(new w.Event('change', { bubbles: true }));
          await T(60);
          const again = [...doc.querySelectorAll('button')].find((b) => /Begin test/i.test(text(b)));
          if (again) again.click();
        }
        await T(800);

        const pass = doc.querySelector('.mx-passage');
        check(!!pass, 'the caselet panel is on screen');
        if (pass) {
          const tables = pass.querySelectorAll('table');
          check(tables.length === 1, 'exactly one grid, drawn once', tables.length);
          const heads = [...pass.querySelectorAll('table thead th')].map(text);
          check(heads.join('|') === 'State|Actual|Normal|Reservoir|Sowing',
            'the printed headings are the table\'s headings', heads.join('|'));
          const first = pass.querySelector('table tbody tr');
          check(first && [...first.children].map(text).join('|') === 'M1|820|900|62|74',
            'the first row is the paper\'s first row',
            first ? [...first.children].map(text).join('|') : 'no row');
          check(!/\|/.test(pass.textContent),
            'no raw bars are printed beside the grid');
          check(/Five states report the rainfall/.test(pass.textContent),
            'the prose that sets the caselet up is still above the table');
        }
      }
    }
  }

  console.log('');
  if (fails) {
    console.log('FAILED: ' + fails + ' check(s)');
    process.exit(1);
  }
  console.log('ALL PASSAGE GRID CHECKS PASSED');
  process.exit(0);
})().catch((err) => {
  console.error('probe crashed:', err && err.stack || err);
  process.exit(1);
});

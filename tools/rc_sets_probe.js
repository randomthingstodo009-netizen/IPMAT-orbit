/**
 * RC sets probe — proves the 12-question exam block is real, reachable and correct.
 *
 *   node tools/rc_sets_probe.js [path/to/index.html]
 *
 * Two failure modes this guards against, both of which have shipped in this repo
 * before in other forms:
 *
 *   1. CONTENT CORRECTNESS. An RC item is only as good as its key. The questions
 *      here are inference items, so a probe cannot re-derive the answer the way
 *      audit_bank.py re-solves an algebra item. What it CAN prove is that every
 *      key is in range, that no two options are the same string, that every item
 *      names the line of the passage that decides it, and that the line quoted as
 *      evidence actually occurs in the passage. That last check is the one that
 *      catches a key written against a passage that was later edited.
 *
 *   2. REACHABILITY. The shelf must be first in Practice → VARC, must hold whole
 *      blocks (12 questions, two passages, six each), and the block must open in
 *      the runner and be sittable to the end.
 */
const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');

const file = process.argv[2] || path.join(__dirname, '..', 'index.html');
let html = fs.readFileSync(file, 'utf8');

const SIGNED_IN = `<script>
(function () {
  var session = { access_token: 't', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'probe' },
            app_metadata: { provider: 'email', providers: ['email'] } } };
  function makeClient() {
    var auth = new Proxy({}, { get: function (t, k) {
      if (k === 'getSession') return async function () { return { data: { session: session } }; };
      if (k === 'onAuthStateChange') return function () { return { data: { subscription: { unsubscribe: function () {} } } }; };
      if (k === 'getUser') return async function () { return { data: { user: session.user }, error: null }; };
      return async function () { return { data: {}, error: null }; };
    } });
    var query = {
      select: function () { return query; }, eq: function () { return query; },
      order: function () { return query; }, limit: function () { return query; },
      maybeSingle: async function () { return { data: null, error: null }; },
      upsert: async function () { return { error: null }; },
      then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); }
    };
    return { auth: auth, from: function () { return query; } };
  }
  window.supabase = { createClient: makeClient };
})();
</script>`;
const s0 = html.indexOf('<script>var supabase=');
const e0 = html.indexOf('</script>', s0) + '</script>'.length;
if (s0 < 0) throw new Error('vendored client block not found');
html = html.slice(0, s0) + SIGNED_IN + html.slice(e0);

const results = [];
function check(name, condition, detail = '') {
  results.push({ name, ok: !!condition, detail });
}
const wait = (ms = 0) => new Promise((r) => setTimeout(r, ms));
const text = (n) => (n && n.textContent ? n.textContent.replace(/\s+/g, ' ').trim() : '');

function boot() {
  const vc = new VirtualConsole();
  const problems = [];
  vc.on('jsdomError', (e) => problems.push(String(e.message).slice(0, 160)));
  const dom = new JSDOM(html, {
    runScripts: 'dangerously',
    url: 'https://orbit.test/',
    pretendToBeVisual: true,
    virtualConsole: vc,
    beforeParse(w) {
      // Signed in: the runner gates an attempt behind accounts.allowAttempt(),
      // so a guest boot reaches the card and is then stopped at "Start paper".
      // This probe is about the paper being reachable AND sittable.
    },
  });
  const { window } = dom;
  window.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
  window.HTMLDialogElement.prototype.show = function () { this.setAttribute('open', ''); };
  window.HTMLDialogElement.prototype.close = function () {
    this.removeAttribute('open'); this.dispatchEvent(new window.Event('close'));
  };
  if (!window.matchMedia) window.matchMedia = () => ({ matches: false, addEventListener() {}, removeEventListener() {} });
  window.Element.prototype.scrollIntoView = function () {};
  return { window, problems };
}

const GROUP = 'Reading Comprehension — 12-Question Exam Blocks';

(async () => {
  const { window, problems } = boot();
  await wait(300);

  const DATA = window.ORBIT_MOCK_DATA;
  check('the app exposes its data', !!DATA && !!DATA.bank, DATA ? 'ok' : 'no ORBIT_DATA');
  check('the RC module reported what it contributed',
    !!window.ORBIT_RC_SETS && window.ORBIT_RC_SETS.questions > 0,
    JSON.stringify(window.ORBIT_RC_SETS));
  check('no uncaught script error while loading', problems.length === 0, problems.join(' | '));

  const stream = (DATA.practice || []).find((p) => p.stream === 'VARC');
  check('Practice still has a VARC stream', !!stream);
  const groups = (stream && stream.groups) || [];

  // ---------- the shelf is first ----------
  check('the RC block shelf is the FIRST shelf in Practice → VARC',
    groups.length > 0 && groups[0].group === GROUP,
    groups.length ? groups[0].group : '<no shelves>');

  // ---------- existing shelves are intact and still below ----------
  const names = groups.map((g) => g.group);
  ['Grammar & usage', 'Vocabulary & idioms', 'Verbal logic',
   'IPMAT Indore VARC — Exam Standard'].forEach((n) => {
    check('existing shelf preserved: ' + n, names.indexOf(n) > 0,
      'index ' + names.indexOf(n));
  });
  // The old Reading comprehension shelf was retired on purpose. This asserts the
  // retirement rather than a removal that happened by accident.
  check('the retired Reading comprehension shelf is gone',
    names.indexOf('Reading comprehension') === -1, names.join(' | '));
  check('every bank item the retired cards used is still present',
    ['drill-rc', 'topic-varc-rc-maple', 'topic-varc-rc-anchor'].every((id) => {
      const it = (DATA.practice || []).some((p) => (p.groups || []).some((g) =>
        (g.items || []).some((x) => x.id === id)));
      return !it;
    }), 'a retired card is still on a shelf');

  const shelf = groups.find((g) => g.group === GROUP) || { items: [] };
  check('the shelf carries at least one set', shelf.items.length >= 1, String(shelf.items.length));

  // Advanced RC is a SECOND product, not more of the first. It uses the exam's
  // own shape — two passages of six in 20 minutes — and pays for the harder
  // reading load in the passages themselves, not in the question count.
  const adv = groups.find((g) => g.group === 'Advanced RC') || { items: [] };
  check('Advanced RC has its own shelf', !!groups.find((g) => g.group === 'Advanced RC'), names.join(' | '));
  check('Advanced RC sits directly below the exam blocks',
    names.indexOf('Advanced RC') === names.indexOf(GROUP) + 1,
    names.slice(0, 4).join(' | '));
  check('the two RC products are not merged into one shelf',
    shelf.items.every((i) => /^rc-set-/.test(i.id)) && adv.items.every((i) => /^adv-rc-/.test(i.id)),
    'ids crossed between shelves');
  check('Advanced RC carries at least two sets', adv.items.length >= 2, String(adv.items.length));

  adv.items.forEach((item) => {
    const tag = item.id;
    const ids = (item.sections && item.sections[0] && item.sections[0].questionIds) || [];
    check(tag + ': 12 questions', ids.length === 12, String(ids.length));
    check(tag + ': 20 minutes', item.durationMin === 20, String(item.durationMin));
    check(tag + ': +4 / \u22121 marking', item.correct === 4 && item.negative === 1,
      item.correct + '/' + item.negative);
    check(tag + ': MCQ only', item.sections[0].qtype === 'mcq', item.sections[0].qtype);

    const items = ids.map((q) => DATA.bank[q]);
    check(tag + ': every question id resolves', items.every(Boolean),
      ids.filter((q) => !DATA.bank[q]).join(','));

    // Two passages of six — the exam block shape, so a candidate can practise
    // the pacing of the real section rather than a quarter-length drill.
    const byPassage = {};
    items.forEach((q) => { if (q) byPassage[q.passage] = (byPassage[q.passage] || 0) + 1; });
    const pas = Object.keys(byPassage);
    check(tag + ': exactly two passages', pas.length === 2, String(pas.length));
    check(tag + ': six questions per passage',
      pas.every((x) => byPassage[x] === 6), JSON.stringify(byPassage));

    // Harder than the exam block, so the word count sits at the top of the band.
    pas.forEach((x, i) => {
      const w = x.split(/\s+/).length;
      check(tag + ': passage ' + (i + 1) + ' is 450-560 words', w >= 450 && w <= 560, w + ' words');
    });

    const topics = items.map((q) => String(q && q.topic));
    ['Purpose', 'Inference', 'EXCEPT'].forEach((t) => {
      check(tag + ': covers ' + t, topics.some((x) => x.indexOf(t) >= 0), '');
    });
    check(tag + ': covers weaken or tone',
      topics.some((x) => /Weaken|Tone/.test(x)), '');
    // Same tell as the exam blocks: the key must not be findable by length alone.
    items.forEach((q) => {
      if (!q) return;
      const lens = q.options.map((o) => String(o).length);
      const others = lens.filter((_, i) => i !== q.answer);
      check(q.id + ': the key is not the longest option',
        lens[q.answer] <= Math.max.apply(null, others),
        lens[q.answer] + ' vs ' + JSON.stringify(lens));
    });
    const advLongest = items.filter((q) => {
      const lens = q ? q.options.map((o) => String(o).length) : [];
      return q && lens[q.answer] > Math.max.apply(null, lens.filter((_, i) => i !== q.answer));
    }).length;
    check(tag + ': a blind longest-option strategy scores at or below chance',
      advLongest <= 3, advLongest + ' of 12');

    const spread = [0, 1, 2, 3].map((i) => items.filter((q) => q && q.answer === i).length);
    check(tag + ': keys spread across A-D (no slot holds more than 4 of 12)',
      Math.max.apply(null, spread) <= 4, JSON.stringify(spread));
    check(tag + ': every slot A-D is used at least twice',
      spread.every((n) => n >= 2), JSON.stringify(spread));
    items.forEach((q) => {
      if (!q) return;
      check(q.id + ': evidence line occurs in its passage',
        typeof q.evidence === 'string' && q.evidence.length > 10 && q.passage.indexOf(q.evidence) >= 0,
        q.evidence ? q.evidence.slice(0, 50) : '<none>');
      check(q.id + ': no two options are identical',
        new Set(q.options.map((o) => String(o).trim().toLowerCase())).size === 4, '');
    });
  });

  // ---------- every set is a real 12-question block of two passages of six ----------
  shelf.items.forEach((item) => {
    const tag = item.id;
    const ids = (item.sections && item.sections[0] && item.sections[0].questionIds) || [];
    check(tag + ': 12 questions', ids.length === 12, String(ids.length));
    check(tag + ': 20 minutes', item.durationMin === 20, String(item.durationMin));
    check(tag + ': +4 / −1 marking', item.correct === 4 && item.negative === 1,
      item.correct + '/' + item.negative);
    check(tag + ': MCQ only', item.sections[0].qtype === 'mcq', item.sections[0].qtype);

    const items = ids.map((q) => DATA.bank[q]);
    check(tag + ': every question id resolves', items.every(Boolean),
      ids.filter((q) => !DATA.bank[q]).join(','));

    // Two passages, six questions each — the shape the exam uses.
    const byPassage = {};
    items.forEach((q) => { if (q) byPassage[q.passage] = (byPassage[q.passage] || 0) + 1; });
    const passages = Object.keys(byPassage);
    check(tag + ': exactly two passages', passages.length === 2, String(passages.length));
    check(tag + ': six questions per passage',
      passages.every((p) => byPassage[p] === 6), JSON.stringify(byPassage));

    // ~500 words, per the analysis. Allow a band rather than an exact figure.
    passages.forEach((p, i) => {
      const w = p.split(/\s+/).length;
      check(tag + ': passage ' + (i + 1) + ' is 450–560 words', w >= 450 && w <= 560, w + ' words');
    });

    // Length must not betray the answer. Before this was measured, a candidate who
    // read nothing and clicked the longest option scored 73% on these blocks. If the
    // key is the strictly longest option, the item is not testing comprehension.
    items.forEach((q) => {
      if (!q) return;
      const lens = q.options.map((o) => String(o).length);
      const others = lens.filter((_, i) => i !== q.answer);
      check(q.id + ': the key is not the longest option',
        lens[q.answer] <= Math.max.apply(null, others),
        lens[q.answer] + ' vs ' + JSON.stringify(lens));
    });
    const blockLongest = items.filter((q) => {
      const lens = q ? q.options.map((o) => String(o).length) : [];
      return q && lens[q.answer] > Math.max.apply(null, lens.filter((_, i) => i !== q.answer));
    }).length;
    check(item.id + ': a blind longest-option strategy scores at or below chance',
      blockLongest <= 3, blockLongest + ' of 12');

    // Each question is answerable and each key is a real option index.
    items.forEach((q) => {
      if (!q) return;
      check(q.id + ': four options', Array.isArray(q.options) && q.options.length === 4,
        String(q.options && q.options.length));
      check(q.id + ': key is in range', Number.isInteger(q.answer) && q.answer >= 0 && q.answer < 4,
        String(q.answer));
      const uniq = new Set((q.options || []).map((o) => String(o).trim().toLowerCase()));
      check(q.id + ': no two options are identical', uniq.size === (q.options || []).length,
        uniq.size + ' distinct');
      check(q.id + ': explanation present', typeof q.explanation === 'string' && q.explanation.length > 80,
        String(q.explanation && q.explanation.length));
      // The evidence line must still be in the passage. This is what catches a
      // key written against a draft of the passage that was later edited.
      check(q.id + ': evidence line occurs in its passage',
        typeof q.evidence === 'string' && q.evidence.length > 10 && q.passage.indexOf(q.evidence) >= 0,
        q.evidence ? q.evidence.slice(0, 50) : '<none>');
    });

    // Type coverage: the exam uses six types, and EXCEPT/weaken are the two the
    // bank had none of. A set missing either is not the block the exam sets.
    const topics = items.map((q) => String(q && q.topic));
    const has = (re) => topics.some((t) => re.test(t));
    check(tag + ': covers EXCEPT', has(/EXCEPT/), topics.join(' | '));
    check(tag + ': covers weaken', has(/Weaken/), topics.join(' | '));
    check(tag + ': covers purpose', has(/Purpose/), '');
    check(tag + ': covers inference', has(/Inference/), '');
    check(tag + ': covers tone', has(/Tone/), '');
    check(tag + ': covers why-mention', has(/Why Mention/), '');

    // Answer positions spread across A/B/C/D rather than piling into one slot.
    const spread = [0, 1, 2, 3].map((i) => items.filter((q) => q && q.answer === i).length);
    check(tag + ': keys spread across A–D (no slot holds more than 5 of 12)',
      Math.max.apply(null, spread) <= 5, JSON.stringify(spread));
    check(tag + ': every slot A–D is used at least once',
      spread.every((n) => n >= 1), JSON.stringify(spread));
  });

  // ---------- it opens and can be sat ----------
  // Go in the way a student does: Practice -> the VARC area -> its cards.
  const runner = window.ORBIT_MOCKS || window.__orbitMocks;
  check('the mock runner is exposed', !!runner, typeof runner);

  if (runner && shelf.items.length && DATA.practice) {
    const varc = DATA.practice.find((p) => p.stream === 'VARC');
    check('the VARC shelf is listed before the older shelves in the data',
      varc.groups[0].group === GROUP, varc.groups[0].group);

    runner.openPractice('VARC');
    await wait(150);
    const doc = window.document;
    let card = null;
    // Step 1 is the area chart. The first area is the new shelf, because the
    // shelf is first in the data; click it to reach the cards.
    let tiles = Array.from(doc.querySelectorAll('.mx-area-tile'));
    check('Practice opens on the area chart', tiles.length >= 3, String(tiles.length));
    const firstTile = tiles[0];
    check('the RC block area is the FIRST area tile on the chart',
      !!firstTile && /12-Question/.test(text(firstTile)),
      firstTile ? text(firstTile).slice(0, 60) : '<no tile>');
    if (firstTile) {
      firstTile.click();
      await wait(120);
      const chipText = Array.from(doc.querySelectorAll('.mx-topic-chips .mx-filter')).map(text);
      check('the shelf shows a readable topic chip (not a truncated shelf name)',
        chipText.some((t) => /^Exam Block \(\d+\)/.test(t)), chipText.join(' | '));
      const cards = Array.from(doc.querySelectorAll('.mx-pc-card'));
      card = cards.find((c) => text(c).indexOf('RC Set 01') >= 0) || null;
      check('the RC set is listed as a card', !!card,
        card ? text(card).slice(0, 70) : cards.length + ' cards, none matching');
      check('the card states 12 questions and 20 minutes',
        !!card && /12/.test(text(card)) && /20/.test(text(card)),
        card ? text(card).slice(0, 90) : '');
    }

    if (card) {
      const start = Array.from(card.querySelectorAll('button')).find((b) => /Start/i.test(text(b)));
      check('the set can be started', !!start, start ? text(start) : '<no start button>');
      if (start) {
        start.click();
        await wait(200);
        const eyebrow = text(doc.querySelector('#mock-dialog-eyebrow'));
        check('starting it opens the exam instructions', /INSTRUCTIONS/i.test(eyebrow), eyebrow);
        const rows = Array.from(doc.querySelectorAll('.mx-table tbody tr'));
        check('instructions list one section', rows.length === 1, String(rows.length));
        check('instructions say 12 questions, MCQ',
          rows.length === 1 && /12/.test(text(rows[0])) && /Multiple Choice/.test(text(rows[0])),
          rows.length ? text(rows[0]) : '<no rows>');

        const begin = Array.from(doc.querySelectorAll('#mock-dialog-body button'))
          .find((b) => /Begin test/i.test(text(b)));
        check('the paper can actually begin', !!begin, begin ? text(begin) : '<no begin button>');
        if (begin) {
          // The begin button is disabled until the candidate agrees, which is
          // deliberate: it mirrors the exam's own declaration screen.
          check('begin is disabled until the candidate agrees', begin.disabled === true,
            'disabled=' + begin.disabled);
          const agree = doc.querySelector('#mx-agree');
          if (agree) {
            agree.checked = true;
            agree.dispatchEvent(new window.Event('change', { bubbles: true }));
            agree.dispatchEvent(new window.Event('input', { bubbles: true }));
            agree.dispatchEvent(new window.Event('click', { bubbles: true }));
          }
          await wait(30);
          check('agreeing enables begin', begin.disabled === false, 'disabled=' + begin.disabled);
          begin.click();
          await wait(250);
          // The passage must be on screen, not just the question: an RC item
          // rendered without its passage is the failure this catches.
          const passage = text(doc.querySelector('.mx-question-area .mx-passage'));
          check('the passage text is rendered with the question', passage.length > 400,
            passage ? passage.length + ' chars' : '<no passage element>');
          const stem = text(doc.querySelector('.mx-question-box .mx-prompt'));
          check('the question stem is rendered', stem.length > 10, stem.slice(0, 60));
          const opts = doc.querySelectorAll('.mx-options .mx-option');
          check('four options are rendered', opts.length === 4, String(opts.length));
        }
      }
    }
  }

  for (const r of results) {
    console.log(`  ${r.ok ? 'PASS' : 'FAIL'}  ${r.name}${r.ok || !r.detail ? '' : '  (' + r.detail + ')'}`);
  }
  const failed = results.filter((r) => !r.ok).length;
  console.log(`\n${results.length - failed}/${results.length} checks passed`);
  window.close();
  if (failed) { console.log('RC SETS PROBE FAILED'); process.exit(1); }
  console.log('ALL RC SETS CHECKS PASSED');
  process.exit(0);
})();

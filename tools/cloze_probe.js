/**
 * Cloze passage probe.
 *
 *   node tools/cloze_probe.js [path/to/index.html]
 *
 * The cloze shelf has one failure mode no reader can catch by eye across 25
 * passages of 100 words, and one that matters more than any formatting question:
 *
 *   1. THE GAP IS NOT ACTUALLY A PASSAGE-LEVEL DECISION. If every option's
 *      words can be picked by looking at one sentence, the item is a triple
 *      sentence blank wearing a passage around it. This probe cannot judge
 *      meaning, so it checks the things that are mechanical: three gaps, four
 *      semicolon triples, no word repeated down a column (which lets a
 *      candidate fill one gap without reading the other two), and a passage
 *      long enough to be a passage rather than a sentence.
 *
 *   2. THE EXPLANATION POINTS AT THE WRONG OPTION. Options are permuted for
 *      answer spread, so prose that names distractors by letter has to be
 *      translated. Getting this wrong is worse than having no explanation,
 *      because a candidate trusts it.
 */
'use strict';
const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');

const file = process.argv[2] || path.join(__dirname, '..', 'index.html');
const html = fs.readFileSync(file, 'utf8');

const results = [];
function check(name, cond, detail = '') { results.push({ name, ok: !!cond, detail }); }

const vc = new VirtualConsole();
const problems = [];
vc.on('jsdomError', (e) => problems.push(String(e.message).slice(0, 160)));
const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  url: 'https://orbit.test/',
  pretendToBeVisual: true,
  virtualConsole: vc,
  beforeParse(w) {
    w.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
    w.HTMLDialogElement.prototype.close = function () { this.removeAttribute('open'); this.dispatchEvent(new w.Event('close')); };
    if (!w.matchMedia) w.matchMedia = () => ({ matches: false, addEventListener() {}, removeEventListener() {} });
    w.Element.prototype.scrollIntoView = function () {};
  },
});

setTimeout(() => {
  const w = dom.window;
  const DATA = w.ORBIT_MOCK_DATA;

  check('no uncaught script error while loading', problems.length === 0, problems.join(' | '));
  check('the cloze module reported what it contributed',
    !!w.ORBIT_CLOZE && w.ORBIT_CLOZE.questions === 25, JSON.stringify(w.ORBIT_CLOZE));

  const stream = (DATA.practice || []).find((p) => p.stream === 'VARC');
  const groups = (stream && stream.groups) || [];
  const shelf = groups.find((g) => g.group === 'Cloze Passages');
  check('the cloze shelf exists', !!shelf, groups.map((g) => g.group).join(' | '));
  if (!shelf) { finish(); return; }

  check('the shelf carries one set', shelf.items.length === 1, String(shelf.items.length));
  check('the shelf sits below the fill-blank shelf',
    groups.findIndex((g) => g.group === 'Cloze Passages') > groups.findIndex((g) => g.group === 'Fill in the Blanks'));

  const item = shelf.items[0];
  const tag = item.id;
  const ids = (item.sections && item.sections[0] && item.sections[0].questionIds) || [];
  check(tag + ': 25 questions', ids.length === 25, String(ids.length));
  check(tag + ': every id resolves', ids.every((k) => DATA.bank[k]), ids.filter((k) => !DATA.bank[k]).join(','));
  check(tag + ': no id collides with another shelf',
    ids.every((k) => (DATA.bank[k].topic || '').indexOf('Cloze') !== -1),
    ids.filter((k) => (DATA.bank[k].topic || '').indexOf('Cloze') === -1).join(','));

  const items = ids.map((k) => DATA.bank[k]).filter(Boolean);

  items.forEach((q) => {
    check(q.id + ': exactly three gaps', (q.prompt.match(/____/g) || []).length === 3,
      String((q.prompt.match(/____/g) || []).length));
    check(q.id + ': four options', q.options.length === 4, String(q.options.length));
    check(q.id + ': no duplicate options', new Set(q.options.map((o) => o.toLowerCase())).size === 4);
    check(q.id + ': key in range', Number.isInteger(q.answer) && q.answer >= 0 && q.answer < 4);
    check(q.id + ': every option is a semicolon triple',
      q.options.every((o) => o.split(';').length === 3),
      q.options.map((o) => o.split(';').length).join(','));
    check(q.id + ': no empty slot inside a triple',
      !q.options.some((o) => o.split(';').some((x) => !x.trim())));
    for (let slot = 0; slot < 3; slot++) {
      const col = q.options.map((o) => o.split(';')[slot].trim().toLowerCase());
      check(q.id + ': slot ' + (slot + 1) + ' has four different words',
        new Set(col).size === 4, col.join(' / '));
    }
    // A cloze passage is a passage: the stem instruction plus at least 90 words.
    const words = (q.prompt.split(/\n\n/)[1] || '').split(/\s+/).filter(Boolean).length;
    check(q.id + ': the passage is at least 90 words', words >= 90, words + ' words');
    check(q.id + ': the stem tells the candidate it is a combination',
      /in order/i.test(q.prompt.split(/\n\n/)[0]), q.prompt.split(/\n\n/)[0].slice(0, 60));
    check(q.id + ': explanation present', (q.explanation || '').length > 300, String((q.explanation || '').length));
    check(q.id + ': names the signal', /Signal:/.test(q.explanation || ''));
    check(q.id + ': names why each rival fails', /Why the others fail:/.test(q.explanation || ''));
    const lens = q.options.map((o) => o.length);
    const others = lens.filter((_, i) => i !== q.answer);
    check(q.id + ': the key is not the longest option',
      lens[q.answer] <= Math.max.apply(null, others), JSON.stringify(lens));
  });

  // Letters in the prose must name the options they were written for.
  let lettered = 0;
  let faults = 0;
  items.forEach((q) => {
    const m = (q.explanation || '').match(/^Why the others fail: (.*)$/m);
    if (!m) { faults++; return; }
    const letters = (m[1].match(/\(([a-d])\)/g) || []).map((x) => x.slice(1, 2));
    if (letters.length === 0) { faults++; return; }
    lettered++;
    if (new Set(letters).size !== letters.length) faults++;
    if (letters.includes('abcd'[q.answer])) faults++;
  });
  check(tag + ': every explanation names its distractors by letter', lettered === 25, lettered + ' of 25');
  check(tag + ': explanations point at the options they name', faults === 0, faults + ' faulty');

  const spread = [0, 1, 2, 3].map((i) => items.filter((q) => q.answer === i).length);
  check(tag + ': keys spread across A-D', Math.max.apply(null, spread) <= 8, JSON.stringify(spread));
  check(tag + ': every slot used', spread.every((n) => n >= 3), JSON.stringify(spread));
  const blind = items.filter((q) => {
    const L = q.options.map((o) => o.length);
    return L[q.answer] > Math.max.apply(null, L.filter((_, i) => i !== q.answer));
  }).length;
  check(tag + ': a blind longest-option strategy scores at or below chance', blind <= 6, blind + ' of 25');

  finish();
  function finish() {
    const failed = results.filter((r) => !r.ok);
    results.forEach((r) => { if (!r.ok) console.log('  FAIL  ' + r.name + (r.detail ? '  [' + r.detail + ']' : '')); });
    console.log('  ' + (results.length - failed.length) + '/' + results.length + ' checks passed');
    try { dom.window.close(); } catch (e) { /* already torn down */ }
    if (failed.length) { console.log('CLOZE PROBE FAILED'); process.exit(1); }
    console.log('ALL CLOZE CHECKS PASSED');
    process.exit(0);
  }
}, 500);

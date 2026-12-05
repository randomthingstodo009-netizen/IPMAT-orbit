/**
 * Fill-in-the-blanks probe.
 *
 *   node tools/fill_blank_probe.js [path/to/index.html]
 *
 * The blank items have two failure modes a reader cannot spot by eye across 50
 * items, and this probe exists for both:
 *
 *   1. THE ANSWER IS FINDABLE WITHOUT READING. If the key is the longest option,
 *      a candidate who reads nothing scores well above chance. The RC blocks
 *      shipped with that defect once; it is checked here from the start.
 *
 *   2. THE ITEM IS NOT THE SHAPE IT CLAIMS. A single-blank item must have exactly
 *      one gap; a two-blank item must have exactly two and every option must
 *      supply both halves, separated by a semicolon. A two-blank item whose
 *      options are single words is a single-blank item wearing a label.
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
  check('the fill-blank module reported what it contributed',
    !!w.ORBIT_FILL_BLANKS && w.ORBIT_FILL_BLANKS.questions > 0, JSON.stringify(w.ORBIT_FILL_BLANKS));

  const stream = (DATA.practice || []).find((p) => p.stream === 'VARC');
  const groups = (stream && stream.groups) || [];
  const shelf = groups.find((g) => g.group === 'Fill in the Blanks');
  check('the shelf exists', !!shelf, groups.map((g) => g.group).join(' | '));
  if (!shelf) { finish(); return; }

  check('the shelf carries two sets', shelf.items.length === 2, String(shelf.items.length));
  check('the shelf sits below the RC shelves',
    groups.findIndex((g) => g.group === 'Fill in the Blanks') > groups.findIndex((g) => /Advanced RC/.test(g.group)));

  shelf.items.forEach((item, idx) => {
    const tag = item.id;
    const ids = (item.sections && item.sections[0] && item.sections[0].questionIds) || [];
    const blanks = idx === 0 ? 1 : 2;
    check(tag + ': 25 questions', ids.length === 25, String(ids.length));
    check(tag + ': every id resolves', ids.every((k) => DATA.bank[k]), ids.filter((k) => !DATA.bank[k]).join(','));
    const items = ids.map((k) => DATA.bank[k]).filter(Boolean);

    items.forEach((q) => {
      const gaps = (q.prompt.match(/____/g) || []).length;
      check(q.id + ': has ' + blanks + ' blank(s)', gaps === blanks, String(gaps));
      check(q.id + ': four options', q.options.length === 4, String(q.options.length));
      check(q.id + ': no duplicate options',
        new Set(q.options.map((o) => o.toLowerCase())).size === 4);
      check(q.id + ': key in range', Number.isInteger(q.answer) && q.answer >= 0 && q.answer < 4);
      check(q.id + ': explanation present', (q.explanation || '').length > 120, String((q.explanation || '').length));
      check(q.id + ': names the signal', /Signal:/.test(q.explanation || ''));
      if (blanks === 2) {
        const paired = q.options.filter((o) => o.includes(';')).length;
        check(q.id + ': every option supplies both halves', paired === 4, paired + ' of 4');
      }
      const lens = q.options.map((o) => o.length);
      const others = lens.filter((_, i) => i !== q.answer);
      check(q.id + ': the key is not the longest option',
        lens[q.answer] <= Math.max.apply(null, others), JSON.stringify(lens));
    });

    const spread = [0, 1, 2, 3].map((i) => items.filter((q) => q.answer === i).length);
    check(tag + ': keys spread across A-D', Math.max.apply(null, spread) <= 8, JSON.stringify(spread));
    check(tag + ': every slot used', spread.every((n) => n >= 3), JSON.stringify(spread));
    const blind = items.filter((q) => {
      const L = q.options.map((o) => o.length);
      return L[q.answer] > Math.max.apply(null, L.filter((_, i) => i !== q.answer));
    }).length;
    check(tag + ': a blind longest-option strategy scores at or below chance', blind <= 6, blind + ' of 25');
  });

  finish();
  function finish() {
    const failed = results.filter((r) => !r.ok);
    results.forEach((r) => { if (!r.ok) console.log('  FAIL  ' + r.name + (r.detail ? '  [' + r.detail + ']' : '')); });
    console.log('  ' + (results.length - failed.length) + '/' + results.length + ' checks passed');
    try { dom.window.close(); } catch (e) { /* already torn down */ }
    if (failed.length) { console.log('FILL BLANK PROBE FAILED'); process.exit(1); }
    console.log('ALL FILL BLANK CHECKS PASSED');
    process.exit(0);
  }
}, 400);

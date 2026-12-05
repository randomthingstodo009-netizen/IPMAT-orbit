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

  check('the shelf carries four sets', shelf.items.length === 4, String(shelf.items.length));
  check('the shelf sits below the RC shelves',
    groups.findIndex((g) => g.group === 'Fill in the Blanks') > groups.findIndex((g) => /Advanced RC/.test(g.group)));

  check('the fill-blank module for steps 3 and 4 reported what it contributed',
    !!w.ORBIT_FILL_BLANKS_2 && w.ORBIT_FILL_BLANKS_2.questions === 50,
    JSON.stringify(w.ORBIT_FILL_BLANKS_2));
  check('the two modules did not collide on ids',
    !!w.ORBIT_FILL_BLANKS && !!w.ORBIT_FILL_BLANKS_2 &&
    w.ORBIT_FILL_BLANKS.questions === 50 && w.ORBIT_FILL_BLANKS_2.questions === 50,
    JSON.stringify([w.ORBIT_FILL_BLANKS, w.ORBIT_FILL_BLANKS_2]));

  const SHAPE = {
    'fill-blank-01': { blanks: 1, mode: 'sentence' },
    'fill-blank-02': { blanks: 2, mode: 'sentence' },
    'fill-blank-03': { blanks: 3, mode: 'sentence' },
    'fill-blank-04': { blanks: 1, mode: 'paragraph' },
  };
  check('the shelf sets are in step order',
    shelf.items.map((it) => it.id).join(',') === Object.keys(SHAPE).join(','),
    shelf.items.map((it) => it.id).join(','));

  shelf.items.forEach((item) => {
    const tag = item.id;
    const ids = (item.sections && item.sections[0] && item.sections[0].questionIds) || [];
    const shape = SHAPE[tag] || { blanks: 0, mode: '?' };
    const blanks = shape.blanks;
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
      if (blanks === 3) {
        // The 2026 paper's Section E prints every option as a semicolon triple,
        // one word per gap in order. An option with two or four parts is a
        // different item shape wearing the label.
        const triples = q.options.filter((o) => o.split(';').length === 3).length;
        check(q.id + ': every option is a semicolon triple', triples === 4, triples + ' of 4');
        const empty = q.options.some((o) => o.split(';').some((x) => !x.trim()));
        check(q.id + ': no empty slot inside a triple', !empty);
        // a word repeated down a column lets a guesser fill one gap by itself
        for (let slot = 0; slot < 3; slot++) {
          const col = q.options.map((o) => o.split(';')[slot].trim().toLowerCase());
          check(q.id + ': slot ' + (slot + 1) + ' has four different words',
            new Set(col).size === 4, col.join(' / '));
        }
      }
      if (shape.mode === 'paragraph') {
        // A paragraph-completion stem is a paragraph, not a sentence, and its
        // options are whole sentences that must be able to close.
        const words = (q.prompt.match(/[A-Za-z'-]+/g) || []).length;
        check(q.id + ': the stem is a paragraph, not a sentence', words >= 60, words + ' words');
        check(q.id + ': every option is a complete sentence',
          q.options.every((o) => /\.$/.test(o.trim())), q.options.map((o) => /\.$/.test(o.trim())).join(','));
        check(q.id + ': options are sentences, not fragments',
          q.options.every((o) => o.trim().split(/\s+/).length >= 6),
          q.options.map((o) => o.trim().split(/\s+/).length).join(','));
      }
      const lens = q.options.map((o) => o.length);
      const others = lens.filter((_, i) => i !== q.answer);
      check(q.id + ': the key is not the longest option',
        lens[q.answer] <= Math.max.apply(null, others), JSON.stringify(lens));
    });

    // Every explanation names its distractors by letter. If the letters do not
    // match the printed order, the explanation teaches the wrong thing - which
    // is worse than having none, because a candidate trusts it.
    // Steps 1 and 2 shipped without letters in the prose; they argue from the
    // words themselves, which is legitimate. Where letters ARE used they must
    // be right, so the audit counts only the items that use them.
    let letterFaults = 0;
    let lettered = 0;
    items.forEach((q) => {
      const m = (q.explanation || '').match(/^Why the others fail: (.*)$/m);
      if (!m) return;
      const letters = (m[1].match(/\(([a-d])\)/g) || []).map((x) => x.slice(1, 2));
      if (letters.length === 0) return;
      lettered++;
      if (new Set(letters).size !== letters.length) letterFaults++;
      if (letters.includes('abcd'[q.answer])) letterFaults++;
    });
    check(tag + ': explanations point at the options they actually name', letterFaults === 0,
      letterFaults + ' faulty of ' + lettered + ' lettered');
    if (tag === 'fill-blank-03' || tag === 'fill-blank-04') {
      check(tag + ': every explanation names its distractors by letter', lettered === 25,
        lettered + ' of 25');
    }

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

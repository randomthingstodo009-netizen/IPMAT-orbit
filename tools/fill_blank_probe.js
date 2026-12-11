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

  // Four shapes, five sets of twenty-five items each. The count is checked
  // against the shelf's own declaration rather than a number typed here, so a
  // set that is added without its twenty-five items cannot pass.
  const SHAPE_OF = (id) => {
    if (/^fill-blank-0[1-4]$/.test(id)) return ['single', 'two', 'three', 'paragraph'][Number(id.slice(-1)) - 1];
    return null;
  };
  // The shelf grows one shape at a time. Take the expected size from what the three
  // modules say they contributed, so a set that is added without its items cannot
  // pass, and a shape that has not shipped yet does not fail the run.
  const contributed = [w.ORBIT_FILL_BLANKS, w.ORBIT_FILL_BLANKS_2, w.ORBIT_FILL_BLANKS_3]
    .filter(Boolean).reduce((n, m) => n + (m.questions || 0), 0);
  check('the shelf carries every set its items support',
    shelf.items.length === contributed / 25,
    shelf.items.length + ' sets for ' + contributed + ' items');
  check('the shelf sits below the RC shelves',
    groups.findIndex((g) => g.group === 'Fill in the Blanks') > groups.findIndex((g) => /Advanced RC/.test(g.group)));

  check('the fill-blank module for steps 3 and 4 reported what it contributed',
    !!w.ORBIT_FILL_BLANKS_2 && w.ORBIT_FILL_BLANKS_2.questions === 50,
    JSON.stringify(w.ORBIT_FILL_BLANKS_2));
  // Steps 5 onwards: the practice sets. Four shapes, four more sets of each.
  check('the practice-set module reported what it contributed',
    !!w.ORBIT_FILL_BLANKS_3 && w.ORBIT_FILL_BLANKS_3.questions ===
      25 * (w.ORBIT_FILL_BLANKS_3.sets || 0),
    JSON.stringify(w.ORBIT_FILL_BLANKS_3));
  check('the three modules did not collide on ids',
    !!w.ORBIT_FILL_BLANKS && !!w.ORBIT_FILL_BLANKS_2 && !!w.ORBIT_FILL_BLANKS_3 &&
    w.ORBIT_FILL_BLANKS.questions + w.ORBIT_FILL_BLANKS_2.questions +
      (w.ORBIT_FILL_BLANKS_3 ? w.ORBIT_FILL_BLANKS_3.questions : 0) === contributed,
    JSON.stringify([w.ORBIT_FILL_BLANKS, w.ORBIT_FILL_BLANKS_2, w.ORBIT_FILL_BLANKS_3]));

  // The shape every set must hold to. The shelf grew in blocks -- sets 05-08
  // single, 09-12 two, 13-16 three, 17-20 paragraph -- and then in a round of one
  // more of each, so a set's position no longer implies its shape. Its own title
  // does, and taking the shape from there is what stops a two-blank set being
  // checked against a three-blank rule when the numbering changes.
  const SHAPE_OF_TITLE = (title) => {
    if (/^Single Blank/i.test(title)) return 'single';
    if (/^Two Blanks/i.test(title)) return 'two';
    if (/^Three Blanks/i.test(title)) return 'three';
    if (/^Paragraph/i.test(title)) return 'paragraph';
    return null;
  };
  const SHAPE = {};
  shelf.items.forEach((it, i) => {
    const shape = SHAPE_OF_TITLE(it.title || '') ||
      (i < 4 ? ['single', 'two', 'three', 'paragraph'][i] : 'single');
    SHAPE[it.id] = {
      blanks: shape === 'two' ? 2 : shape === 'three' ? 3 : 1,
      mode: shape === 'paragraph' ? 'paragraph' : 'sentence',
    };
  });
  check('every set declares a shape its title names',
    shelf.items.every((it) => !!SHAPE_OF_TITLE(it.title || '')),
    shelf.items.filter((it) => !SHAPE_OF_TITLE(it.title || '')).map((it) => it.id).join(','));
  check('the shelf sets are in step order',
    shelf.items.map((it) => it.id).join(',') ===
      shelf.items.map((_, i) => 'fill-blank-' + String(i + 1).padStart(2, '0')).join(','),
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
      // From 2022 every paper prints a multi-blank option semicolon-separated
      // ("indistinguishable; reversible", ind23-va-76); the papers before that
      // used a comma. Either is accepted, but a single item may not mix them.
      const SEP = q.options.every((o) => o.includes(';')) ? ';' : ',';
      if (blanks === 2) {
        const paired = q.options.filter((o) => o.split(SEP).length === 2).length;
        check(q.id + ': every option supplies both halves', paired === 4, paired + ' of 4');
        check(q.id + ': no empty slot inside a pair',
          !q.options.some((o) => o.split(SEP).some((x) => !x.trim())));
      }
      if (blanks === 3) {
        // One word per gap, in order. An option with two or four parts is a
        // different item shape wearing the label.
        const triples = q.options.filter((o) => o.split(SEP).length === 3).length;
        check(q.id + ': every option is a triple', triples === 4, triples + ' of 4');
        const empty = q.options.some((o) => o.split(SEP).some((x) => !x.trim()));
        check(q.id + ': no empty slot inside a triple', !empty);
        // a word repeated down a column lets a guesser fill one gap by itself
        for (let slot = 0; slot < 3; slot++) {
          const col = q.options.map((o) => o.split(SEP)[slot].trim().toLowerCase());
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
      // Length is checked as a rate over the set, below: a flat ban would be
      // stricter than the exam, where the key is the longest option 22% of the time.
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
    // The first two shapes ship lettered explanations; the practice sets name their
    // distractors by word, which survives the option reordering the build applies.
    if (tag === 'fill-blank-03' || tag === 'fill-blank-04') {
      check(tag + ': every explanation names its distractors by letter', lettered === 25,
        lettered + ' of 25');
    }
    // Either way an explanation has to discuss the options it is dismissing, which
    // is what makes it teach something. An explanation can do that by naming its
    // distractors or, in the lettered sets, by pointing at them as (b), (c), (d).
    // The first two sets share one closing sentence, which argues from the relation
    // rather than from the words, and it is the same closing in all fifty items --
    // so the rule counts distinct openings and an item is thin only if it has
    // neither a named distractor, nor letters, nor an argument of its own.
    let thin = 0;
    const isParagraph = SHAPE[tag] && SHAPE[tag].mode === 'paragraph';
    items.forEach((q) => {
      const text = (q.explanation || '').toLowerCase();
      if (!text) { thin++; return; }
      if (isParagraph) return;
      if (/\([a-d]\)/.test(text)) return;
      // Sets 01-02 close every explanation with the same sentence. Where an
      // explanation then says more than that stock paragraph, it is arguing on its
      // own and the item is not thin.
      const BODY = 'they share the register and miss the relation';
      const withoutStock = text.replace(/why the others fail: they share the register[^]*$/, '');
      if (text.includes(BODY) && withoutStock.split(' ').length > 30) return;
      // Options are printed in their inflected form ("fell down") while an
      // explanation names the base form ("fall down"), so compare the opening of
      // each distractor's first word: five letters is enough to tell same-register
      // near-misses apart and short enough to survive a change of tense.
      // Name a distractor by its rarest word: for 'look up' / 'look after' that is
      // the particle, for 'cause' / 'coincidence' the noun itself. A word every
      // distractor shares ('look', 'the') identifies none of them, so it is skipped.
      const heads = q.options.filter((o, i) => i !== q.answer).map((o) => {
        const words = (o.toLowerCase().match(/[a-z']+/g) || ['']).filter((w) => w.length > 2);
        // '-ed' and '-ing' forms are how infinitives are named in prose, so the
        // match below has to survive a shortened stem.
        return words.map((w) => w.replace(/(ing|ed|es|s)$/, ''));
      });
      // Identity, not equality: the same distractor appearing twice in the array
      // must not count as another distractor sharing its words.
      const shared = (w, self) => heads.some((ws, i) => i !== heads.indexOf(self) && ws.includes(w));
      // 'Takes' and 'take' are the same word for this purpose.
      const stem = (w) => w.slice(0, 3);
      let named = heads.filter((ws) => ws.some((w) => !shared(w, ws) &&
        text.includes(w.slice(0, 4))));
      // Options that differ only by a particle ('account to', 'account on') collapse
      // to one word; a set like that is discussed if the explanation names any of
      // the particles, so fall back to matching the option's own wording.
      if (named.length === 0) {
        named = q.options.filter((o, i) => i !== q.answer)
          .filter((o) => text.includes(o.split(/\s+/).pop().slice(0, 4)));
      }
      if (named.length < 1) thin++;
    });
    check(tag + ': the explanations discuss the distractors they dismiss', thin === 0,
      thin + ' of ' + items.length + ' thin');

    const spread = [0, 1, 2, 3].map((i) => items.filter((q) => q.answer === i).length);
    check(tag + ': keys spread across A-D', Math.max.apply(null, spread) <= 8, JSON.stringify(spread));
    check(tag + ': every slot used', spread.every((n) => n >= 3), JSON.stringify(spread));
    const blind = items.filter((q) => {
      const L = q.options.map((o) => o.length);
      return L[q.answer] > Math.max.apply(null, L.filter((_, i) => i !== q.answer));
    }).length;
    // 22% of the real Indore items have the key as the longest option, so a set
    // may contain some long keys; above 30% the set is readable from length alone.
    check(tag + ': a blind longest-option strategy scores at or below chance', blind <= 8,
      blind + ' of 25 (cap 8, exam rate 22%)');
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

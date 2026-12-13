#!/usr/bin/env node
/*
 * The twelve VARC sectionals written before the 2025-26 pattern.
 *
 * tools/varc_sectional_probe.js declares four shelves and uses none of them: it
 * resolves the Exam Standard group by name and runs its checks over that group
 * only, so the Starter shelf (mock 01-06) is never opened and never sat. (An
 * earlier version of this comment said the Starter shelf was "walked by
 * nothing", which was wrong: tools/sectional_scope_probe.js and
 * tools/practice_not_sectional.py both iterate that group. What neither does is
 * look at a single word of its copy, which is where all three defects lived.)
 *
 * That gap is how three defects survived in twelve published papers:
 *
 *   1. Every note promised the five typed para-jumbles at "+4/0". They are
 *      marked +4/-1. The engine is right and the notes were wrong: a typed
 *      answer is exempt only in a section that declares qtype 'sa', and every
 *      paper here declares 'mixed'. Sitting a paper and typing five wrong
 *      orders scores -5, which this probe reproduces rather than trusts.
 *   2. The difficulty label said "MCQ only" on twelve papers that each hold
 *      five typed questions.
 *   3. Twenty-five of the sixty typed jumbles -- all of them in mocks 02-06 --
 *      carried a one-line "Exam Trap" in place of an explanation. The gate that
 *      does read every paper (varc_sectional_probe.js, on the shelf it walks)
 *      asked only for an explanation of 40 characters, which these passed.
 *
 * The papers are NOT retuned to the 2025-26 composition. They are the previous
 * pattern deliberately, kept as harder-than-required vocabulary practice, and
 * this probe asserts the one thing that would be dishonest about them: a claim
 * in the copy that the engine does not honour.
 *
 *   node tools/varc_old_sectionals_probe.js
 */
'use strict';

const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

const OLD_IDS = [
  'sec-varc-indore-02', 'sec-varc-indore-03', 'sec-varc-indore-04',
  'sec-varc-indore-05', 'sec-varc-indore-06', 'sec-varc-indore-a1',
  'sec-varc-mock-01', 'sec-varc-mock-02', 'sec-varc-mock-03',
  'sec-varc-mock-04', 'sec-varc-mock-05', 'sec-varc-mock-06'
];

let failed = 0;
let checks = 0;
function check(name, ok, detail) {
  checks += 1;
  if (ok) console.log('  ok   ' + name);
  else {
    failed += 1;
    console.log('  FAIL ' + name + (detail !== undefined ? '  [' + detail + ']' : ''));
  }
}

// The signed-in stub is read out of tools/smoke_test.js rather than retyped.
// A hand-copied version of it is easy to break and breaks silently: the page
// then boots as a guest, and a guest may start no paper, so the whole
// start-a-paper half of this probe fails for a reason that has nothing to do
// with the content. This is the idiom typed_marking_probe.js uses.
const SMOKE = fs.readFileSync(path.join(ROOT, 'tools', 'smoke_test.js'), 'utf8');
const _a = SMOKE.indexOf('const SIGNED_IN = `');
const _b = SMOKE.indexOf('</script>`;', _a) + '</script>`;'.length;
if (_a < 0) throw new Error('SIGNED_IN block not found in smoke_test.js');
// Under 'use strict' a `var` inside eval() dies with the eval, so give the
// block its own function scope and hand the value back instead.
const SIGNED_IN = new Function(
  SMOKE.slice(_a, _b) + '\nreturn SIGNED_IN;')();

function boot() {
  let html = SOURCE;
  const s0 = html.indexOf('<script>var supabase=');
  if (s0 < 0) throw new Error('vendored client block not found');
  const e0 = html.indexOf('</script>', s0) + '</script>'.length;
  html = html.slice(0, s0) + SIGNED_IN + html.slice(e0);

  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
    beforeParse(w) {
      w.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
      w.HTMLDialogElement.prototype.close = function () { this.removeAttribute('open'); };
      w.HTMLMediaElement.prototype.play = () => Promise.resolve();
      w.scrollTo = () => {};
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function () {};
      const store = {};
      w.localStorage.setItem = (k, v) => { store[k] = String(v); };
      w.localStorage.getItem = (k) => (k in store ? store[k] : null);
      w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '{}' });
    }
  });
  const w = dom.window;
  return { dom, w };
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function findPapers(w) {
  const DATA = w.ORBIT_MOCK_DATA || {};
  const stream = (DATA.practice || []).find((p) => p.stream === 'VARC') || { groups: [] };
  const found = new Map();
  (stream.groups || []).forEach((g) => (g.items || []).forEach((it) => {
    if (Array.isArray(it.sections)) found.set(it.id, it);
  }));
  return found;
}

async function main() {
  console.log('VARC sectionals — the twelve written before the 2025-26 pattern');
  const { dom, w } = boot();
  const DATA = w.ORBIT_MOCK_DATA || {};
  const bank = DATA.bank || {};
  const papers = findPapers(w);

  for (let i = 0; i < 60; i += 1) {
    const a = w.ORBIT_AUTH;
    if (a && a.isSignedIn && a.isSignedIn()) break;
    await sleep(100);
  }
  check('the page boots and registers the VARC practice stream',
    !!(w.ORBIT_MOCK_DATA && w.ORBIT_MOCK_DATA.practice));
  check('all twelve older sectionals are in the catalogue',
    OLD_IDS.every((id) => papers.has(id)),
    OLD_IDS.filter((id) => !papers.has(id)).join(',') || 'none missing');

  const rule = w.__orbitTypedMarking;
  check('the shipped marking rule is available to ask', typeof rule === 'function');

  const withTyped = [];
  let badMarkingCopy = [];
  let badDifficulty = [];
  let badMarking = [];
  let shortExpl = [];

  OLD_IDS.forEach((id) => {
    const p = papers.get(id);
    if (!p) return;
    const sec = p.sections[0] || {};
    const ids = sec.questionIds || [];
    const typed = ids.map((qid) => bank[qid]).filter((q) => q && (q.qtype === 'sa' || q.qtype === 'pj'));

    if (typed.length) withTyped.push({ p, typed });

    // 1. The copy must not promise a marking the engine does not give.
    //    Any "+4/0", "no negative marking", "+4 / 0" on a typed item is a lie
    //    while the section declares 'mixed'.
    const note = String(p.note || '');
    const claimsFreeTyped =
      /\+4\s*\/\s*0\b/.test(note) ||
      /\+4\/0\b/.test(note) ||
      /typed[^.]*no negative/i.test(note) ||
      /no negative[^.]*typed/i.test(note);
    const exempts = rule ? rule(p, sec.key) === true : false;
    if (claimsFreeTyped && !exempts) {
      badMarkingCopy.push(id + ': ' + note.slice(0, 70));
    }
    // And the converse: never claim a penalty the engine does not apply.
    if (!claimsFreeTyped && exempts && typed.length) {
      badMarkingCopy.push(id + ' (exempt but copy says penalised)');
    }

    // 2. The label must not call a paper with typed questions MCQ-only. The
    //    reverse is not asserted: "exam standard" without the word 'typed' is
    //    vague rather than false, and a gate should fail on false.
    const diff = String(p.difficulty || '');
    if (typed.length && /MCQ only|MCQ-only/i.test(diff)) badDifficulty.push(id + ': ' + diff);

    // 3. Marking is +4/-1 on every question, typed included.
    if (!(p.correct === 4 && p.negative === 1)) {
      badMarking.push(id + ': ' + p.correct + '/' + p.negative);
    }

    // 4. Every typed jumble explains itself in full -- and, harder to get
    //    right, explains ITSELF and not a neighbouring item. A first pass at
    //    rewriting these produced 25 plausible explanations of which 16 cited
    //    an "Order:" that was not the key and 18 answered a "Why not" order the
    //    item does not list. The first version of this gate passed all of them,
    //    because it only asked whether the words "Why not" appeared. So the
    //    order and the wrong order are both read back and compared with the
    //    item's own data.
    typed.forEach((q) => {
      const e = String(q.explanation || '');
      // The real Indore explanation is not sectioned. It walks the order and
      // accounts for every sentence, which is what makes the key derivable
      // rather than assertable: 31 of the 34 real jumbles name every sentence
      // number, and none of them letters a sentence. Both of those are checked,
      // because a narration that letters the stack is the misfire this rewrite
      // existed to remove -- and it is invisible if only the key is checked.
      const n = (String(q.prompt || '').match(/^\s*\d+\.\s/gm) || []).length;
      const numbered = new Set((e.match(/\b([1-9])\b/g) || []).map(Number));
      const okShape = n >= 4 && numbered.size >= n - 1 && !/\bSentence [A-F]\b/.test(e);
      if (!okShape || e.length < 300) shortExpl.push(q.id + ' (' + e.length + ')');
      const norm = (s) => String(s || '').replace(/-/g, '');
      // The order the solution claims to have arrived at must be the key.
      // Conditional, because the older papers state the order in prose ("E then
      // draws the consequence") rather than as a list; where a list IS given,
      // it has to be right, which is the error a rewrite actually makes.
      const order = e.match(/Order: ([A-F](?:-?[A-F]){3,5})\./);
      if (order && norm(order[1]) !== norm(q.answerText)) {
        shortExpl.push(q.id + ' solves to ' + norm(order[1]) + ' but the key is ' + q.answerText);
      }
      // A wrong order the explanation argues against must be one the item
      // actually offers, or the analysis is of a question nobody is asked.
      const why = e.match(/Why not ([A-F](?:-?[A-F]){3,5})\?/);
      if (why && Array.isArray(q.traps) && !q.traps.map(norm).includes(norm(why[1]))) {
        shortExpl.push(q.id + ' rules out ' + norm(why[1]) + ', which is not one of its traps');
      }
      // The explanation must not name a different item's key as its own.
      if (/Exam Trap:/.test(e) && /Why not /.test(e)) {
        shortExpl.push(q.id + ' carries two conflicting analyses');
      }
    });
  });

  check('the twelve papers hold typed questions to check', withTyped.length === 12, withTyped.length);
  check('no note promises a free wrong typed answer',
    badMarkingCopy.length === 0, badMarkingCopy.slice(0, 3).join(' | '));
  check('no paper is labelled MCQ-only while holding typed questions',
    badDifficulty.length === 0, badDifficulty.slice(0, 3).join(' | '));
  check('every paper is marked +4 / -1', badMarking.length === 0,
    badMarking.slice(0, 3).join(' | '));
  check('every typed jumble carries a full explanation',
    shortExpl.length === 0, shortExpl.slice(0, 4).join(' | '));

  // 5. The card, which is where the lie was most visible. Every VARC card used
  //    to print "MCQ +4 / -1 · SA +4 / 0" because the renderer inferred an
  //    exemption from the section's qtype, and 'mixed' only says a section HAS
  //    typed questions. A card that promises +4/0 while the engine charges -1
  //    is the defect a student actually reads, so it is checked in the DOM and
  //    not only in the data. All fourteen VARC papers are checked here, the two
  //    new ones included, since they shipped with the same claim.
  {
    const hooks = w.__orbitMocks || {};
    if (typeof hooks.openSectionalCatalogue === 'function') {
      hooks.openSectionalCatalogue('VARC');
      await sleep(500);
      const body = w.document.querySelector('#mock-dialog-body');
      const cards = body ? Array.from(body.querySelectorAll('article.mx-card')) : [];
      // Only paper cards carry a meta row; the shelf's own intro card does not,
      // and it is not a paper that can be started.
      const varcCards = cards.filter((c) => c.querySelector('.mx-meta')
        && /VARC/i.test(c.textContent || ''));
      check('the sectional catalogue renders the VARC cards', varcCards.length >= 12, varcCards.length);
      const lying = varcCards.filter((c) => /SA: *\+4 *\/ *0|\+4 *\/ *0/.test(
        (c.querySelector('.mx-meta') || {}).textContent || ''))
        .map((c) => ((c.querySelector('h3') || {}).textContent || '').trim());
      check('no VARC card advertises a free wrong typed answer',
        lying.length === 0, lying.join(' | '));
      const silent = varcCards.filter((c) => !/\+4 *\/ *−1|\+4 *\/ *-1/.test(
        (c.querySelector('.mx-meta') || {}).textContent || ''))
        .map((c) => ((c.querySelector('h3') || {}).textContent || '').trim());
      check('every VARC card states the -1 the paper actually charges',
        silent.length === 0, silent.join(' | '));
    }
  }

  // 6. The engine's answer, reproduced rather than assumed: sit one older paper
  //    and type five wrong orders. The score must be -5, not 0.
  const target = withTyped.find((x) => x.p.id === 'sec-varc-mock-02') || withTyped[0];
  if (target) {
    const hooks = w.__orbitMocks || {};
    const $ = (s) => w.document.querySelector(s);
    if (typeof hooks.openSectionalCatalogue === 'function') {
      hooks.openSectionalCatalogue('VARC');
      await sleep(400);
      const body = $('#mock-dialog-body');
      const cards = body ? Array.from(body.querySelectorAll('article')) : [];
      const card = cards.find((c) => c.textContent.includes('Sectional VARC 02'))
        || cards.find((c) => c.textContent.includes(target.p.title.replace(/^IPMAT Indore VARC /, 'Sectional VARC ')));
      const start = card && Array.from(card.querySelectorAll('button'))
        .find((b) => /Start paper/i.test(b.textContent || ''));
      check('an older paper has its own start control', !!start, target.p.id);
      if (start) {
        start.click();
        await sleep(500);
        const agree = $('#mx-agree');
        if (agree) {
          agree.checked = true;
          agree.dispatchEvent(new w.Event('change', { bubbles: true }));
        }
        const begin = body && Array.from(body.querySelectorAll('button'))
          .find((b) => /Begin test/i.test(b.textContent || ''));
        if (begin) { begin.click(); await sleep(700); }

        const pal = w.document.querySelectorAll('.mx-palette-item');
        check('the older paper opens with all 45 questions', pal.length === 45, pal.length);

        const paper = findPapers(w).get(target.p.id);
        const ids = paper.sections[0].questionIds;
        let typedAnswered = 0;
        for (const qid of ids) {
          const q = bank[qid];
          if (!q || (q.qtype !== 'sa' && q.qtype !== 'pj')) continue;
          const idx = ids.indexOf(qid);
          pal[idx].dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
          await sleep(220);
          const input = $('#mx-sa-input');
          if (!input) continue;
          // A listed trap is by definition a wrong order.
          input.value = (q.traps && q.traps[0]) || 'ABCDEF';
          input.dispatchEvent(new w.Event('input', { bubbles: true }));
          await sleep(100);
          typedAnswered += 1;
        }
        check('five typed answers could be typed', typedAnswered === 5, typedAnswered);

        const submit = Array.from(w.document.querySelectorAll('button'))
          .find((b) => /Submit test/i.test(b.textContent || ''));
        if (submit) {
          submit.click();
          await sleep(400);
          const conf = Array.from(w.document.querySelectorAll('button'))
            .find((b) => /Confirm submission/i.test(b.textContent || ''));
          if (conf) { conf.click(); await sleep(1600); }
        }
        const txt = w.document.body.textContent || '';
        const m = txt.match(/Score\s*(-?\d+)/i);
        check('five wrong typed orders cost -5, which is what the notes now say',
          !!m && m[1] === '-5', m ? m[1] : 'score not found');
      }
    } else {
      check('the app exposes the sectional catalogue', false);
    }
  }

  console.log('');
  if (failed) {
    console.log(`VARC older sectionals — ${failed} of ${checks} checks failed`);
    process.exitCode = 1;
  } else {
    console.log(`VARC older sectionals — all ${checks} checks passed`);
  }
  dom.window.close();
  process.exit(failed ? 1 : 0);
}

main().catch((e) => { console.error(e); process.exitCode = 1; });

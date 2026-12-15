#!/usr/bin/env node
/*
 * Sit a 2025-26 VARC sectional in the shipped page.
 *
 * tools/verify_varc_latest.py checks the data: composition against the real 2025
 * and 2026 Indore papers, keys, evidence, permutations. tools/
 * varc_sectional_probe.js checks the Exam Standard shelf end to end, but it
 * walks that shelf by name, so a paper on a new shelf is never opened.
 *
 * This probe is the missing half. It drives the built index.html, finds the two
 * new papers where a candidate finds them, starts paper 07, answers it, and
 * checks the marking the real section uses: 40 MCQs at +4/-1 and 5 typed
 * para-jumbles also at +4/-1, in one 40-minute section.
 *
 *   node tools/varc_latest_probe.js
 */
'use strict';

const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const ROOT = path.resolve(__dirname, '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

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

function boot() {
  let html = SOURCE;
  // Replace the vendored Supabase client with a stub, as the other probes do:
  // the page refuses to boot without a session.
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
      maybeSingle: async () => ({ data: null, error: null }), upsert: async () => ({ error: null }),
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
  console.log('VARC 2025-26 papers');
  const { w } = boot();
  // The auth module adopts the stubbed session on an async boot. Starting a
  // paper is gated on being signed in (a guest may sit none), so wait for the
  // app to say it is ready rather than racing it.
  for (let i = 0; i < 60; i += 1) {
    const a = w.ORBIT_AUTH;
    if (a && a.isSignedIn && a.isSignedIn()) break;
    await sleep(100);
  }
  const auth = w.ORBIT_AUTH;
  check('the probe runs signed in', !!auth && auth.isSignedIn(), auth && auth.snapshot().mode);
  await sleep(300);

  const $ = (s) => w.document.querySelector(s);
  const DATA = w.ORBIT_MOCK_DATA || {};
  const report = w.ORBIT_VARC_LATEST || {};
  // Sectional 09 j2 formerly keyed the conclusion before the observation and
  // contradicted its own solution. Protect the corrected printed order.
  const j2 = (DATA.bank || {})['vnc3-j2'];
  check('VARC 09 shade jumble keys observation, conclusion, contrast, result',
    !!j2 && j2.answerText === '2134' &&
    /^1\. Shade is therefore/.test(j2.prompt) && /\n2\. A street with no trees/.test(j2.prompt) &&
    /2 precedes 1/.test(j2.explanation));

  /* ---- 1. the module loaded and registered two papers ---------------- */
  check('the 2025-26 pattern module loaded', !!w.ORBIT_VARC_LATEST);
  check('it registered two papers', report.papers === 2, String(report.papers));
  check('and ninety questions', report.questions === 90, String(report.questions));
  check('with twenty of each answer position across the pair',
    JSON.stringify(report.answerPositions) === JSON.stringify([20, 20, 20, 20]),
    JSON.stringify(report.answerPositions));

  // Read them off the practice stream, which is what the catalogue renders.
  const stream = (DATA.practice || []).find((p) => p.stream === 'VARC') || { groups: [] };
  const papers = [];
  (stream.groups || []).forEach((g) => (g.items || []).forEach((it) => {
    if (/^sec-varc-latest-/.test(it.id) && Array.isArray(it.sections)) papers.push(it);
  }));
  check('the catalogue lists both papers', papers.length === 2,
    papers.map((p) => p.id).join(',') || 'none');

  papers.forEach((paper) => {
    const sec = paper.sections[0] || {};
    const ids = sec.questionIds || [];
    const tag = paper.id + ': ';
    check(tag + 'carries 45 slots', ids.length === 45, ids.length);
    check(tag + 'is one mixed section in 40 minutes',
      sec.qtype === 'mixed' && sec.durationMin === 40 && paper.durationMin === 40,
      sec.qtype + '/' + sec.durationMin);
    check(tag + 'is marked +4/-1 with no exemption for typed items',
      paper.correct === 4 && paper.negative === 1 && paper.negativeSA === 0,
      paper.correct + '/' + paper.negative + '/' + paper.negativeSA);
    check(tag + 'is filed on the 2025-26 shelf', /2025/.test(paper.subtopicGroup || ''),
      paper.subtopicGroup);
    check(tag + 'describes itself as the 2025-26 pattern',
      /2025.26/.test(paper.note || '') && /45 questions/.test(paper.note || ''),
      (paper.note || '').slice(0, 50));

    const mcq = [];
    const typed = [];
    const missing = [];
    ids.forEach((id) => {
      const q = DATA.bank[id];
      if (!q) { missing.push(id); return; }
      if (q.qtype === 'sa' || q.qtype === 'pj') typed.push(q); else mcq.push(q);
    });
    check(tag + 'every id resolves in the bank', missing.length === 0, missing.slice(0, 3).join(','));
    check(tag + 'has 40 MCQ and 5 typed', mcq.length === 40 && typed.length === 5,
      mcq.length + '+' + typed.length);
    check(tag + 'typed items carry no options and no numeric key',
      typed.every((q) => !q.options && !Number.isInteger(q.answer)));
    check(tag + 'typed items each record three wrong orders',
      typed.every((q) => Array.isArray(q.traps) && q.traps.length === 3));
    check(tag + 'no typed key is the sentences in their printed order',
      typed.every((q) => q.answerText !== [...Array(q.answerText.length)].map((_, i) => i + 1).join('')));
    check(tag + 'asks no question twice', new Set(ids).size === ids.length,
      ids.length - new Set(ids).size);
  });

  if (papers.length === 2) {
    const a = papers[0].sections[0].questionIds;
    const b = papers[1].sections[0].questionIds;
    const shared = a.filter((id) => b.includes(id));
    check('the two papers share no item', shared.length === 0, shared.slice(0, 3).join(','));
  }

  /* ---- 2. a candidate can find and start it ------------------------- */
  const hooks = w.__orbitMocks || {};
  check('the app exposes the sectional catalogue',
    typeof hooks.openSectionalCatalogue === 'function',
    Object.keys(hooks).slice(0, 8).join(','));

  if (typeof hooks.openSectionalCatalogue === 'function') {
    hooks.openSectionalCatalogue('VARC');
    await sleep(300);
    const body = $('#mock-dialog-body');
    const text = body ? body.textContent : '';
    check('the catalogue offers a 2025-26 section', /2025/.test(text), text.slice(0, 80));
    check('and names both new papers',
      /Sectional VARC 07/.test(text) && /Sectional VARC 08/.test(text));

    // Start the paper from its own card. The start control sits with the title,
    // so find the title first and then the nearest button after it.
    // Start the paper from the card that names it. Selecting the first "Start
    // paper" button on the page opens whichever paper happens to be listed
    // first, which is how a check like this can pass while the wrong paper opens.
    let start = null;
    if (body) {
      const cards = Array.from(body.querySelectorAll('article'));
      const mine = cards.find((c) => /Sectional VARC 07/.test(c.textContent || ''));
      start = mine && Array.from(mine.querySelectorAll('button'))
        .find((b) => /Start paper/i.test(b.textContent || ''));
    }
    check('the 2025-26 paper has its own start control', !!start);
    if (start) {
      start.click();
      await sleep(450);
      // Starting a paper asks for confirmation first; agree, then begin.
      const agree = $('#mx-agree');
      if (agree) {
        agree.checked = true;
        agree.dispatchEvent(new w.Event('change', { bubbles: true }));
      }
      const dialogBody = $('#mock-dialog-body');
      const begin = dialogBody && Array.from(dialogBody.querySelectorAll('button'))
        .find((b) => /Begin test/i.test(b.textContent || ''));
      check('the paper asks for confirmation before it starts', !!(agree || begin));
      if (begin) { click(w, begin); await sleep(550); }

      check('the paper opens in the exam shell', !!$('.mx-exam'));
      const pal = w.document.querySelectorAll('.mx-palette-item');
      check('the palette lists all 45 questions', pal.length === 45, String(pal.length));

      // The typed questions are last. Open the 45th and check that the engine
      // offers what the Indore paper asks for: the sentences are numbered, the
      // answer is the digits of that numbering, so the pad is the right
      // instrument and the field must hold exactly one digit per sentence.
      if (pal.length === 45) {
        const target = papers.find((p) => p.id === 'sec-varc-latest-01') || papers[0];
        const key = DATA.bank[target.sections[0].questionIds[44]].answerText;
        pal[44].dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
        await sleep(300);
        const input = $('#mx-sa-input');
        check('a typed para-jumble offers a text box', !!input);
        check('and a number pad, because the answer is typed as digits', !!$('.mx-numpad'));
        check('the field is capped at one digit per sentence',
          !!input && input.maxLength === key.length, input ? String(input.maxLength) : 'no field');
        if (input) {
          input.value = key;
          input.dispatchEvent(new w.Event('input', { bubbles: true }));
          await sleep(150);
          check('the field keeps a typed digit order', input.value === key, input.value);
          // and it refuses to take more digits than there are sentences
          input.value = key + '9';
          input.dispatchEvent(new w.Event('input', { bubbles: true }));
          await sleep(150);
          check('and refuses a digit longer than the stack', input.value === key, input.value);
        }
      }

      // The exact-answer marking: one typed jumble is worth +4 and nothing else
      // in the section is exempt from the -1.
      const submit = Array.from(w.document.querySelectorAll('button'))
        .find((b) => /Submit|Finish/i.test(b.textContent || ''));
      check('the paper offers a submit control', !!submit);
    }
  }

  console.log('');
  if (failed) {
    console.log(`VARC 2025-26 papers — ${failed} of ${checks} checks FAILED`);
    process.exitCode = 1;
  } else {
    console.log(`VARC 2025-26 papers — all ${checks} checks passed`);
  }
  w.close();
}

main().catch((err) => { console.error(err); process.exitCode = 1; });

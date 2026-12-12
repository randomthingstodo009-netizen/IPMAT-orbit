/*
 * What a typed answer is worth, on every kind of paper Orbit ships.
 *
 * The rule: Indore exempts QUANT short answers from negative marking and does
 * not exempt anything else. A para jumble is typed rather than answered from
 * four options, but it is a verbal question, and the verbal section has one
 * mark scheme (+4 / -1). The app used to key the exemption to the QUESTION TYPE,
 * so every typed item was exempt -- which meant five questions of every Indore
 * paper could be typed wrong for free, and the on-screen hint said so out loud.
 *
 * The fix cannot be checked on one paper, because the two kinds of section that
 * hold typed questions declare different things:
 *
 *   full mock      qa-sa  qtype 'sa'     expert +4      -> typed is exempt
 *                  varc   qtype 'mixed'  five typed     -> typed carries -1
 *   SA sectional   main   qtype 'sa'     fifteen typed  -> typed is exempt
 *   VARC sectional main   qtype 'mixed'  five typed     -> typed carries -1
 *
 * A key-name rule ('starts with qa-sa') gets the SA sectional wrong, and a
 * section-count rule gets a full mock wrong. This probe asserts each of the
 * three, plus that the copy of the function inlined into index.html agrees with
 * the one in src/mocks.js, since the pre-app shell ships its own.
 *
 *   node tools/typed_marking_probe.js
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
let html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

// The signed-in stub is pasted verbatim from tools/smoke_test.js rather than
// retyped: a hand-copied version of it had a `</script>` inside a template
// literal, which closes the outer block and throws before the page even boots.
const SMOKE = fs.readFileSync(path.join(ROOT, 'tools', 'smoke_test.js'), 'utf8');
const _a = SMOKE.indexOf('const SIGNED_IN = `');
const _b = SMOKE.indexOf('</script>`;', _a) + '</script>`;'.length;
eval(SMOKE.slice(_a, _b).replace('const SIGNED_IN', 'var SIGNED_IN'));
const s0 = html.indexOf('<script>var supabase=');
if (s0 < 0) throw new Error('vendored client block not found');
const e0 = html.indexOf('</script>', s0) + '</script>'.length;
html = html.slice(0, s0) + SIGNED_IN + html.slice(e0);

let failed = 0;
function check(name, ok, detail) {
  console.log((ok ? '  ok   ' : '  FAIL ') + name + (detail !== undefined ? ` (${detail})` : ''));
  if (!ok) failed += 1;
}

const dom = new JSDOM(html, {
  runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
  beforeParse(win) {
    win.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
    win.HTMLDialogElement.prototype.close = function () { this.open = false; };
    win.HTMLMediaElement.prototype.play = () => Promise.resolve();
    win.scrollTo = () => {};
    win.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
    win.SpeechSynthesisUtterance = function () {};
    win.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
  },
});
const w = dom.window;

setTimeout(() => {
  try {
    const DATA = w.ORBIT_MOCK_DATA;
    const rule = w.__orbitTypedMarking;
    check('the marking rule is exposed for inspection', typeof rule === 'function');
    if (typeof rule !== 'function') { finish(); return; }

    // ---- 1. the four sections Orbit ships, asked directly --------------- 
    const mock = DATA.papers.find(p => p.id === 'indore-exam-05');
    check('a full mock exists', !!mock, mock && mock.title);
    const saBlock = mock.sections.find(s => s.key === 'qa-sa');
    const varcBlock = mock.sections.find(s => s.key === 'varc');
    check('the quant short-answer block exempts a typed answer',
      rule(mock, saBlock.key) === true);
    check('the verbal block does NOT exempt a typed answer',
      rule(mock, varcBlock.key) === false);
    check('the verbal block really holds typed questions',
      varcBlock.qtype === 'mixed', varcBlock.qtype);

    // The SA sectional is the paper a key-name rule breaks: one section, called
    // 'main', declared 'sa'.
    const saPaper = DATA.topics.find(p => p.id === 'indore-sa-01');
    check('an SA sectional exists', !!saPaper, saPaper && saPaper.title);
    check('its section is called main, not qa-sa',
      saPaper.sections[0].key === 'main', saPaper.sections[0].key);
    check('a quant short-answer sectional still exempts a typed answer',
      rule(saPaper, saPaper.sections[0].key) === true);

    // The VARC sectional is the mirror image: one section, called 'main',
    // declared 'mixed'. Typed items here carry the penalty.
    const varcPaper = w.ORBIT_CONTENT && w.ORBIT_CONTENT.practiceGroups
      ? null : null;
    const varcSecs = collectVarcSectionals(w);
    check('a VARC sectional exists', varcSecs.length > 0, varcSecs.length);
    if (varcSecs.length) {
      const p = varcSecs[0];
      check('its section is also called main', p.sections[0].key === 'main');
      check('a VARC sectional does NOT exempt its typed jumbles',
        rule(p, p.sections[0].key) === false, p.sections[0].qtype);
    }

    // ---- 2. the copy inlined into the shell agrees ----------------------
    // `build.py` inlines src/mocks.js, but the pre-app shell carries its own
    // copy of this rule; two copies that disagree is how a marking rule rots.
    const inline = (html.match(/function typedIsFree\s*\(/g) || []).length;
    check('exactly one typedIsFree ships in the built page', inline === 1, inline);
    const sourceCopy = (fs.readFileSync(path.join(ROOT, 'src', 'mocks.js'), 'utf8')
      .match(/function typedIsFree\s*\(/g) || []).length;
    check('and the source has exactly one', sourceCopy === 1, sourceCopy);

    // ---- 3. what the candidate is told -------------------------------
    const hintWrong = /no negative marking for a wrong order/i;
    check('the built page no longer promises a free wrong jumble',
      !hintWrong.test(html));
    check('the smoke test models the same rule',
      /String\(s\.qtype \|\| ''\) === 'sa'/.test(
        fs.readFileSync(path.join(ROOT, 'tools', 'smoke_test.js'), 'utf8')));

    finish();
  } catch (err) {
    console.error(err);
    process.exitCode = 1;
    dom.window.close();
  }
}, 2500);

function collectVarcSectionals(win) {
  const out = [];
  const walk = (o) => {
    if (!o || typeof o !== 'object') return;
    if (Array.isArray(o)) { o.forEach(walk); return; }
    if (typeof o.id === 'string' && /^sec-varc/.test(o.id) && Array.isArray(o.sections)) {
      out.push(o);
    }
    for (const k in o) walk(o[k]);
  };
  walk(win.ORBIT_MOCK_DATA);
  return out;
}

function finish() {
  if (failed) {
    console.log(`\nTyped marking — ${failed} failed`);
    process.exitCode = 1;
  } else {
    console.log('\nTyped marking — all checks passed');
  }
  dom.window.close();
}

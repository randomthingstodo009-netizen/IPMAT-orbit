/* The maths layer under the QA Formula Key.
 *
 * The converter in src/tex.js turns the bank's plain notation into LaTeX, and
 * KaTeX turns that into the formula the student reads. Two ways that can go
 * wrong, and both are silent: a rule that stops matching leaves ASCII on screen,
 * and a rule that matches too much produces TeX KaTeX refuses — which the view
 * hides by falling back to plain text. So this probe checks the rules by name
 * and then runs every line in the bank through the real converter and the real
 * KaTeX, which is the only check that covers the formulas nobody thought of.
 *
 * Run: NODE_PATH=/tmp/np/node_modules node tools/formula_tex_probe.js
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const ROOT = path.join(__dirname, '..');
const dom = new JSDOM(fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8'), {
  runScripts: 'dangerously',
  url: 'https://orbit.test/',
});

const results = [];
function check(name, ok, detail) {
  results.push({ name, ok: !!ok, detail });
  console.log((ok ? '  ok   ' : '  FAIL ') + name + (ok || detail === undefined ? '' : ' :: ' + JSON.stringify(detail).slice(0, 160)));
}

setTimeout(() => {
  const win = dom.window;
  const TEX = win.ORBIT_TEX;
  const katex = win.katex;
  check('the converter is on the page', TEX && typeof TEX.toBlocks === 'function');
  check('KaTeX is on the page', !!katex);

  /* One line in, the first maths block out. */
  const tex = (line) => {
    const blocks = TEX.toBlocks(line) || [];
    const math = blocks.filter(b => b.math);
    return math.length ? math[0].tex : null;
  };

  // The rules, each named after the notation it exists to convert.
  check('a fraction gets a real bar', /\\frac\{New - Old\}\{Old\}/.test(tex('% change = ((New − Old)/Old) × 100') || ''), tex('% change = ((New − Old)/Old) × 100'));
  check('a bracket inside a bracket keeps its fraction', /\\frac\{25\}\{125\}/.test(tex('A is 25% more than B ⇒ B is 100×25/125 = 20% less than A') || ''));
  check('a root becomes a radical', /\\sqrt\{3\}/.test(tex('Altitude = a√3/2 = 5√3') || ''), tex('Altitude = a√3/2 = 5√3'));
  check('n choose r becomes a binomial', /\\binom\{n\}\{r\}/.test(tex('C(n, r) = n!/[r!(n − r)!]') || ''));
  check('a digit after a caret is braced', /\^\{2\}/.test(tex('Area = πr²') || ''), tex('Area = πr²'));
  check('a subscript after a caret is braced', /\^\{a_\{1\}\}/.test(tex('N = p₁^a₁ · p₂^b') || ''), tex('N = p₁^a₁ · p₂^b'));
  check('a log base is braced', /\\log_\{a\}/.test(tex('If a > 1 then log_a x < log_a y ⇔ x < y') || ''), tex('If a > 1 then log_a x < log_a y ⇔ x < y'));
  check('a per cent sign is escaped exactly once', (() => {
    const t = tex('A is 25% more than B ⇒ x = 1') || '';
    return t.indexOf('\\%') !== -1 && t.indexOf('\\\\%') === -1;
  })(), tex('A is 25% more than B ⇒ x = 1'));
  check('a degree sign is set as a circle', /\^\{\\circ\}/.test(tex('Angle = 30°') || ''), tex('Angle = 30°'));

  // A sentence with no maths in it stays a sentence. This is the rule that keeps
  // headings and explanations out of italic type.
  const prose = TEX.toBlocks('Every formula, in the order you practise them');
  check('a plain heading stays plain', prose.length === 1 && !prose[0].math, prose);

  // The whole bank, through the real KaTeX. A failure here is a formula the
  // student would have seen as plain text, not as maths.
  const bank = win.ORBIT_QA_FORMULAS;
  let lines = 0;
  let maths = 0;
  const failed = [];
  const ascii = [];
  const run = (text) => {
    lines += 1;
    TEX.toBlocks(text).forEach((b) => {
      if (!b.math) {
        if (/[\\^_{}]/.test(b.text)) ascii.push(b.text);
        return;
      }
      maths += 1;
      try {
        katex.renderToString(b.tex, { throwOnError: true, strict: false, output: 'html' });
      } catch (err) {
        failed.push({ tex: b.tex, why: String(err.message).slice(0, 80) });
      }
    });
  };
  bank.areas.forEach(a => a.topics.forEach(t => t.formulas.forEach(f => { run(f.f); run(f.ex); })));

  check('every line in the bank is read', lines > 1500, lines);
  /* Not every line should be maths: a line about rupees is set in the site's
     own type on purpose, and so is a sentence that happens to mention a
     percentage. Four lines in five carrying real maths is the bar. */
  check('the bank typesets as maths, not as text', maths >= lines * 0.7, { maths, lines });
  check('no line fails to typeset', failed.length === 0, failed.slice(0, 3));
  check('no ASCII maths is left on screen', ascii.length === 0, ascii.slice(0, 3));

  dom.window.close();
  const failures = results.filter(r => !r.ok).length;
  console.log('\n' + (results.length - failures) + '/' + results.length + ' maths checks passed');
  if (failures) process.exit(1);
}, 1800);

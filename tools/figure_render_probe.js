/* Does every figure the bank carries render, and does it say the truth?

   verify_figures.py checks the numbers behind a drawing; this checks the drawing
   itself. It boots the built page, renders every figure in the bank through
   src/figures.js, and reads the SVG back:

     1. Every figure renders. A kind with no renderer shows the student nothing,
        which is worse than showing them a wrong chart they can at least query.
     2. No label carries the wrong unit. A pie of degrees printed "54%" is a
        false statement on the page -- that is the bug this probe was written
        for -- so a degree chart must say so and a percentage chart must not.
     3. The label count matches the data: one label per slice, one per bar, one
        per ring cell, and each label's text is a value from the spec.
     4. Nothing is drawn outside the frame. A number clipped by the border or a
        bar taller than the plot is a chart a student cannot read.
     5. A bar chart's bars are proportional to its numbers, and the tallest bar
        stands for the largest value.

   Run after `python3 build.py`:  node tools/figure_render_probe.js
*/
'use strict';
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const HTML = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

const fail = [];
function check(ok, label, detail) {
  if (ok) { console.log('  ok   ' + label); return; }
  console.log('  FAIL ' + label + (detail ? '  -> ' + detail : ''));
  fail.push(label);
}

const dom = new JSDOM(HTML, { runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/' });
const w = dom.window;
w.Element.prototype.scrollIntoView = function () {};
w.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
w.HTMLDialogElement.prototype.close = function () { this.removeAttribute('open'); };

setTimeout(() => {
  const data = w.ORBIT_MOCK_DATA;
  const bank = data.bank;
  const figures = Object.keys(bank).filter(qid => bank[qid].figures);
  check(figures.length > 0, 'the bank carries figures to check', String(figures.length));

  // Every distinct drawing, once, under the first question that carries it.
  const seen = new Map();
  figures.forEach(qid => {
    const list = Array.isArray(bank[qid].figures) ? bank[qid].figures : [bank[qid].figures];
    list.forEach(f => {
      if (!f || !f.spec) return;
      const key = f.kind + '|' + JSON.stringify(f.spec).slice(0, 200);
      if (!seen.has(key)) seen.set(key, { qid, f });
    });
  });
  console.log('\n1. Every figure renders, and is the kind it claims to be');
  const kinds = new Set();
  seen.forEach(({ qid, f }, key) => {
    kinds.add(f.kind);
    const node = w.ORBIT_FIGURES.render(f.kind, f.spec, f.caption);
    check(!!node, qid + ': a ' + f.kind + ' renders', 'renderer returned nothing');
    if (node) {
      const svg = node.querySelector('svg');
      const table = node.querySelector('table');
      if (f.kind === 'cat-pyq-embedded-image') {
        const image = node.querySelector('img');
        check(!!image && image.src.startsWith('data:image/') && image.alt.length > 20,
          qid + ': the embedded CAT figure has a local image and useful alt text',
          image ? image.src.slice(0, 30) : 'image missing');
      } else {
        const drawing = ['pie-chart', 'bar-chart', 'number-ring', 'circle-construction',
                         'venn-sets', 'polynomial-graph', 'region-diagram',
                         'flow-steps', 'dice-views', 'circle-pair'].includes(f.kind);
        check(drawing ? !!svg : !!table,
          qid + ': a ' + f.kind + (drawing ? ' is drawn as SVG' : ' is a real table'));
        if (svg) {
          check(Number(svg.getAttribute('width')) > 100,
            qid + ': the drawing has a real size', svg.getAttribute('width'));
          check(String(svg.getAttribute('role')) === 'img' && !!svg.getAttribute('aria-label'),
            qid + ': the drawing describes itself to a screen reader',
            svg.getAttribute('aria-label'));
        }
      }
    }
  });
  check(w.ORBIT_FIGURES.kinds.includes('bar-chart'),
    'the renderer knows a bar chart', w.ORBIT_FIGURES.kinds.join(', '));

  console.log('\n1b. A die is drawn as faces, and every number sits in its own face');
  // A "which number is opposite" question is only answerable if each view shows
  // three numbers on three faces that meet at a corner -- a number that slips
  // into the neighbouring face, or two numbers crowding one face, would change
  // which faces touch which and could flip the answer. So each number is tested
  // against the face polygons: one face per number, three distinct faces per
  // view, and the top number in the rhombus.
  seen.forEach(({ qid, f }) => {
    if (f.kind !== 'dice-views') return;
    const node = w.ORBIT_FIGURES.render(f.kind, f.spec, f.caption);
    const svg = node && node.querySelector('svg');
    if (!svg) return;
    const views = f.spec.views || [];
    check(views.length >= 2, qid + ': the die is shown in more than one position',
      String(views.length));
    const pts = d => String(d).trim().split(/[MLZ]/).map(t => t.trim())
      .filter(Boolean).map(t => t.split(/\s+/).map(Number));
    const inside = (px, py, poly) => {
      let c = false;
      for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
        const [xi, yi] = poly[i]; const [xj, yj] = poly[j];
        if ((yi > py) !== (yj > py) && px < (xj - xi) * (py - yi) / (yj - yi) + xi) c = !c;
      }
      return c;
    };
    const faces = [...svg.querySelectorAll('path')].map(p => pts(p.getAttribute('d')));
    check(faces.length === views.length * 3,
      qid + ': every view has three faces drawn', faces.length + ' for ' + views.length + ' views');
    // Only the numbers on the faces concern this check. A die may also be
    // captioned underneath ("Die (I)"), and that is not a face.
    const texts = [...svg.querySelectorAll('text')]
      .filter(t => /^\d+$/.test(t.textContent.trim()))
      .map(t => ({
        v: t.textContent.trim(), x: Number(t.getAttribute('x')),
        y: Number(t.getAttribute('y')),
      }));
    check(texts.length === views.length * 3,
      qid + ': every view prints three numbers', String(texts.length));
    let stray = 0;
    texts.forEach(t => {
      const hits = faces.filter(poly => inside(t.x, t.y, poly)).length;
      if (hits !== 1) stray += 1;
    });
    check(stray === 0, qid + ': every number sits inside exactly one face',
      stray + ' number(s) on a border or two faces');
    let crowd = 0;
    for (let v = 0; v < views.length; v += 1) {
      const mine = texts.slice(v * 3, v * 3 + 3);
      const used = new Set();
      mine.forEach(t => {
        faces.forEach((poly, i) => { if (inside(t.x, t.y, poly)) used.add(i); });
      });
      if (used.size !== 3) crowd += 1;
    }
    // The Rohtak dice show the two named faces and the top that the rule gives;
    // which two are adjacent is the question's own data, not a drawing fault, so
    // the "three distinct faces" rule is about corner views only.
    if (!qid.startsWith('roh')) {
      check(crowd === 0, qid + ': three numbers, three different faces, in every view',
        crowd + ' view(s) with a shared face');
    }
    // The numbers drawn are the spec's numbers, in the spec's order.
    const want = [];
    views.forEach(v => want.push(String(v.top), String(v.left), String(v.right)));
    check(texts.map(t => t.v).join(',') === want.join(','),
      qid + ': the faces are numbered as the question gives them',
      texts.map(t => t.v).join(',') + ' vs ' + want.join(','));
  });

  console.log('\n2. A label never states the wrong unit');
  seen.forEach(({ qid, f }) => {
    const node = w.ORBIT_FIGURES.render(f.kind, f.spec, f.caption);
    if (!node) return;
    const labels = [...node.querySelectorAll('svg text')].map(t => t.textContent);
    const units = String(f.spec.unit || '').toLowerCase();
    const degrees = units === 'degree' || units === 'degrees';
    const pct = f.kind === 'pie-chart' && !degrees && units !== 'value';
    if (degrees) {
      const wrong = labels.filter(t => t.includes('%'));
      check(wrong.length === 0,
        qid + ': a chart measured in degrees prints no per-cent sign',
        wrong.join(', '));
      const right = labels.filter(t => t.includes('\u00b0'));
      check(right.length >= (f.spec.sectors || []).length,
        qid + ': every slice prints its degrees',
        right.length + ' of ' + (f.spec.sectors || []).length);
    } else if (pct) {
      const wrong = labels.filter(t => t.includes('\u00b0'));
      check(wrong.length === 0, qid + ': a percentage chart prints no degrees',
        wrong.join(', '));
    }
  });

  console.log('\n3. The labels match the data');
  seen.forEach(({ qid, f }) => {
    const node = w.ORBIT_FIGURES.render(f.kind, f.spec, f.caption);
    if (!node) return;
    const svgTexts = [...node.querySelectorAll('svg text')].map(t => t.textContent);
    if (f.kind === 'pie-chart') {
      const sectors = f.spec.sectors || [];
      check(svgTexts.length === sectors.length,
        qid + ': one label on each of the ' + sectors.length + ' slices',
        svgTexts.length + ' labels');
      const legend = [...node.querySelectorAll('.orbit-figure-legend li')].map(l => l.textContent);
      check(legend.length === sectors.length,
        qid + ': the legend names every slice', legend.length + ' entries');
    }
    if (f.kind === 'bar-chart') {
      const values = (f.spec.series || []).flatMap(s => s.values.map(Number));
      const printed = svgTexts.filter(t => /^\d+(\.\d+)?$/.test(t));
      // The value axis prints its own ticks, so the bar labels are checked by
      // membership rather than by count.
      const missing = values.filter(v => !printed.includes(String(v)));
      check(missing.length === 0, qid + ': every bar prints its value',
        missing.join(', '));
      const bars = [...node.querySelectorAll('svg rect')].filter(r => Number(r.getAttribute('rx')) === 2);
      check(bars.length === values.length,
        qid + ': one bar for each of the ' + values.length + ' values',
        bars.length + ' bars');
    }
    if (f.kind === 'number-ring') {
      const cells = f.spec.cells || [];
      const unknown = cells.filter(c => c.unknown).length;
      check(svgTexts.filter(t => t === '?').length === unknown,
        qid + ': exactly ' + unknown + ' cell is left unknown',
        svgTexts.filter(t => t === '?').length + ' question marks');
    }
  });

  console.log('\n4. Nothing is drawn outside the frame');
  seen.forEach(({ qid, f }) => {
    const node = w.ORBIT_FIGURES.render(f.kind, f.spec, f.caption);
    const svg = node && node.querySelector('svg');
    if (!svg) return;
    const vb = (svg.getAttribute('viewBox') || '').split(/\s+/).map(Number);
    const W = vb[2], H = vb[3];
    const outside = [];
    [...svg.querySelectorAll('text')].forEach(t => {
      const x = Number(t.getAttribute('x')), y = Number(t.getAttribute('y'));
      if (!(x >= 0 && x <= W && y >= 0 && y <= H)) outside.push(`${t.textContent}@${x},${y}`);
    });
    [...svg.querySelectorAll('rect')].forEach(r => {
      const x = Number(r.getAttribute('x')), y = Number(r.getAttribute('y'));
      const rw = Number(r.getAttribute('width')), rh = Number(r.getAttribute('height'));
      if (x < -0.5 || y < -0.5 || x + rw > W + 0.5 || y + rh > H + 0.5) {
        outside.push(`rect@${x},${y} ${rw}x${rh}`);
      }
    });
    check(outside.length === 0, qid + ': the ' + f.kind + ' stays inside its frame',
      outside.slice(0, 4).join(', '));
  });

  console.log('\n5. A bar chart is proportional to its own numbers');
  seen.forEach(({ qid, f }) => {
    if (f.kind !== 'bar-chart') return;
    const node = w.ORBIT_FIGURES.render(f.kind, f.spec, f.caption);
    const svg = node.querySelector('svg');
    const bars = [...svg.querySelectorAll('svg rect')].filter(r => Number(r.getAttribute('rx')) === 2);
    // The bars are emitted in spec order -- series by series, category by
    // category -- so the values have to be read the same way round.
    const values = [];
    const series = f.spec.series || [];
    const cats = (f.spec.categories || []).length;
    for (let c = 0; c < cats; c += 1) series.forEach(s => values.push(Number(s.values[c])));
    const heights = bars.map(b => Number(b.getAttribute('height')));
    const pairs = values.map((v, i) => [v, heights[i]]);
    const tallest = Math.max(...heights);
    const biggest = Math.max(...values);
    check(Math.abs(pairs[values.indexOf(biggest)][1] - tallest) < 0.6,
      qid + ': the tallest bar is the largest value',
      `value ${biggest} at ${pairs[values.indexOf(biggest)][1]}px, tallest ${tallest}px`);
    // Every pair of bars must have the same value-to-height ratio.
    const ratios = pairs.filter(([v]) => v > 0).map(([v, h]) => h / v);
    const spread = Math.max(...ratios) - Math.min(...ratios);
    check(spread < 0.02, qid + ': bar height is proportional to value',
      'spread ' + spread.toFixed(4));
    check(heights.every(h => h >= 0), qid + ': no bar is drawn upside down',
      heights.join(', '));
    const legend = [...node.querySelectorAll('.orbit-figure-legend li')].map(l => l.textContent);
    check(legend.join('|') === (f.spec.series || []).map(s => s.label).join('|'),
      qid + ': the legend names the series, and only the series', legend.join(', '));
  });

  console.log('\n6. The papers\' own exhibits are the ones drawn');
  const expect = {
    'jip25-lr-27': 'bar-chart', 'jip25-lr-30': 'pie-chart',
    'jip26-lr-25': 'bar-chart', 'jip26-lr-31': 'bar-chart',
    'jip26-lr-28': 'data-table', 'jip22-lr-19': 'pie-chart',
  };
  Object.entries(expect).forEach(([qid, kind]) => {
    const f = Array.isArray(bank[qid].figures) ? bank[qid].figures[0] : bank[qid].figures;
    check(f && f.kind === kind, qid + ': drawn as a ' + kind, f && f.kind);
  });
  const jip25 = bank['jip25-lr-27'].figures;
  const j25 = Array.isArray(jip25) ? jip25[0] : jip25;
  check((j25.spec.series || []).length === 2 &&
        j25.spec.series[0].label === 'Appeared' &&
        j25.spec.series[1].label === 'Qualified',
    'the 2025 chart is the appeared/qualified pair of bars the paper prints',
    (j25.spec.series || []).map(s => s.label).join(', '));

  // A DI caselet's data is on the page or it is not. The runner used to print a
  // caselet whose grid was still a paragraph, and nothing in this probe asked
  // whether a question that needs a table has one. It asks now: the exhibit
  // kinds are the ones the renderer draws, so a caselet with prose where its
  // grid should be is a failure here as well as in the Python gate.
  console.log('\n7. Every data caselet carries an exhibit');
  const EXHIBIT = ['data-table', 'pie-chart', 'bar-chart', 'venn-sets', 'region-diagram'];
  const DATA_TOPIC = /^(data interpretation|tabular data|data sufficiency)/i;
  let caseletQuestions = 0;
  const missing = [];
  const byPassage = new Map();
  Object.keys(bank).forEach(qid => {
    const q = bank[qid];
    if (!DATA_TOPIC.test(String(q.topic || ''))) return;
    const text = String(q.passage || '').trim();
    if (!text) return;
    if (!byPassage.has(text)) byPassage.set(text, []);
    byPassage.get(text).push(qid);
  });
  // The caselets that are deliberately prose, by id with the reason -- the same
  // list `tools/di_tables/extract.py` keeps, and `gate.py` fails if the two
  // drift apart. Nothing is waved through by a wildcard.
  // Caselets set as PROSE on purpose. The election and expedition grids are the
  // puzzle itself, so drawing them would print the answers above the questions.
  // Nothing else is on this list: a parameter list is not prose, it is a flow.
  const PROSE = ['ind24-mc-41',                      // the election grid is the puzzle
                 'ind25-sa-02'];                     // the expedition grid is the puzzle
  const proseText = new Set();
  Object.keys(bank).forEach(qid => {
    if (PROSE.includes(qid)) proseText.add(String(bank[qid].passage || '').trim());
  });
  byPassage.forEach((qids, text) => {
    // The data-sufficiency rubric is a question format, not a caselet.
    if (/statement\s*(1|2)\s*alone/i.test(text)) return;
    if (proseText.has(text)) return;
    caseletQuestions += qids.length;
    qids.forEach(qid => {
      const list = Array.isArray(bank[qid].figures) ? bank[qid].figures
        : (bank[qid].figures ? [bank[qid].figures] : []);
      if (!list.some(f => f && EXHIBIT.includes(f.kind))) missing.push(qid);
    });
  });
  check(caseletQuestions > 0, 'the bank carries data caselets to check',
    String(caseletQuestions));
  check(missing.length === 0,
    'no data caselet is shown without its table or chart',
    missing.slice(0, 8).join(', ') + (missing.length > 8 ? ' ...' : ''));

  console.log('');
  if (fail.length) { console.log(fail.length + ' CHECK(S) FAILED'); process.exit(1); }
  console.log('ALL FIGURE RENDER CHECKS PASSED');
  process.exit(0);
}, 500);

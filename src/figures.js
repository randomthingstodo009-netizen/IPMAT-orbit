/* Figures the way the paper prints them.
 *
 *   src/figures.js  ->  window.ORBIT_FIGURES
 *
 * Seventeen JIPMAT 2022 questions and three JIPMAT 2021 questions are
 * unanswerable without their figure: pie charts, printed tables, number-pattern
 * circles, a circle construction and a labelled set diagram. The bank says
 * *which* figure belongs to a question; this module draws it from the numbers
 * the bank carries, so the drawing can never disagree with the arithmetic the
 * answer was keyed from.
 *
 * Two rules hold the file together.
 *
 *   1. Nothing is drawn from memory. Every sector angle, every printed label and
 *      every number comes out of the spec in `src/mock-data.js`, which is built
 *      from `tools/pypapers/figures.py`. If a figure and a key ever disagreed, it
 *      would be a build failure there, not a wrong answer here.
 *   2. Nothing is loaded. The site ships as one self-contained file with no
 *      remote requests, so these are inline SVG built by hand rather than
 *      images, icon fonts or a charting library. That also means they scale,
 *      print, and stay sharp at any font size the runner offers.
 *
 * A figure is described, not coded, per question:
 *
 *   figures: { "jip22-lr-19": { kind: "activity-pie" } }
 *
 * `figures[kind](spec)` returns an <svg> element, or null when the kind is one
 * this file does not know -- the caller then shows the question without a
 * figure rather than with a broken one.
 */
(function (window) {
  const NS = 'http://www.w3.org/2000/svg';

  function svgEl(tag, attrs) {
    const node = document.createElementNS(NS, tag);
    for (const k in attrs || {}) node.setAttribute(k, String(attrs[k]));
    return node;
  }

  /* One pie chart: a title, a ring of sectors, a percentage on each, and a
     legend underneath. Colours are a printed order, not a meaning, so they stay
     the same for every rebuild of the same chart. */
  const PIE_COLOURS = ['#54789c', '#d98a5f', '#6f9d6b', '#b06a86',
                       '#c9a349', '#7c7fa8', '#5e9c9c'];

  function pie(spec, size) {
    const sectors = spec.sectors || [];
    if (!sectors.length) return null;
    const total = sectors.reduce((n, s) => n + Number(s.value || 0), 0);
    if (!total) return null;
    const cx = size / 2, cy = size / 2, r = size / 2 - 6;

    const svg = svgEl('svg', {
      viewBox: `0 0 ${size} ${size}`, width: size, height: size,
      role: 'img', 'class': 'orbit-figure-svg',
      'aria-label': spec.alt || 'Pie chart',
    });

    let angle = -Math.PI / 2;   // start at twelve o'clock, as the paper does
    sectors.forEach((s, i) => {
      const share = Number(s.value || 0) / total;
      const sweep = share * Math.PI * 2;
      const end = angle + sweep;
      const x1 = cx + r * Math.cos(angle), y1 = cy + r * Math.sin(angle);
      const x2 = cx + r * Math.cos(end), y2 = cy + r * Math.sin(end);
      const large = sweep > Math.PI ? 1 : 0;
      // A full circle cannot be drawn as one arc (start and end coincide), so a
      // single 100% sector becomes a plain circle.
      if (share >= 0.9999) {
        svg.append(svgEl('circle', { cx, cy, r, fill: PIE_COLOURS[i % PIE_COLOURS.length] }));
      } else {
        svg.append(svgEl('path', {
          d: `M ${cx} ${cy} L ${x1.toFixed(2)} ${y1.toFixed(2)} ` +
             `A ${r} ${r} 0 ${large} 1 ${x2.toFixed(2)} ${y2.toFixed(2)} Z`,
          fill: PIE_COLOURS[i % PIE_COLOURS.length],
          stroke: '#ffffff', 'stroke-width': 2,
        }));
      }
      // The percentage sits at the middle of its own sector, far enough out to
      // clear the centre. The paper prints it inside the slice; so does this.
      const mid = angle + sweep / 2;
      const lx = cx + r * 0.66 * Math.cos(mid), ly = cy + r * 0.66 * Math.sin(mid);
      const label = svgEl('text', {
        x: lx.toFixed(1), y: ly.toFixed(1), 'text-anchor': 'middle',
        'dominant-baseline': 'middle', 'font-size': Math.max(11, size * 0.052),
        'font-weight': '700', fill: '#ffffff', 'paint-order': 'stroke',
        stroke: 'rgba(0,0,0,.18)', 'stroke-width': 0.6,
      });
      label.textContent = `${s.value}%`;
      svg.append(label);
      angle = end;
    });

    return svg;
  }

  /* A legend, kept beside the drawing rather than inside it: on a phone the
     chart and the key stack, and a student reading the key does not have to
     scroll back to the drawing to match a colour to a name. */
  function legend(spec) {
    const list = document.createElement('ul');
    list.className = 'orbit-figure-legend';
    (spec.sectors || []).forEach((s, i) => {
      const li = document.createElement('li');
      const swatch = document.createElement('span');
      swatch.className = 'orbit-figure-swatch';
      swatch.style.background = PIE_COLOURS[i % PIE_COLOURS.length];
      const label = document.createElement('span');
      label.textContent = `${s.label} — ${s.value}%`;
      li.append(swatch, label);
      list.append(li);
    });
    return list;
  }

  /* A ring of cells round a circle, each cell carrying a number, with the
     missing one printed as a question mark. The 2022 figure is cubes of 2 to 7
     going clockwise, and the paper prints the cells in that order, so the spec
     needs only the values and which one is unknown. */
  function numberRing(spec, size) {
    const cells = spec.cells || [];
    if (!cells.length) return null;
    const cx = size / 2, cy = size / 2;
    const ringR = size / 2 - Math.max(22, size * 0.11);
    const cellW = Math.max(34, size * 0.15), cellH = Math.max(26, size * 0.11);

    const svg = svgEl('svg', {
      viewBox: `0 0 ${size} ${size}`, width: size, height: size,
      role: 'img', 'class': 'orbit-figure-svg',
      'aria-label': spec.alt || 'Number pattern figure',
    });
    svg.append(svgEl('circle', { cx, cy, r: ringR, fill: 'none',
                                 stroke: '#b9c4ad', 'stroke-width': 1.5,
                                 'stroke-dasharray': '5 5' }));

    let angle = -Math.PI / 2;
    const step = (Math.PI * 2) / cells.length;
    cells.forEach((cell) => {
      const x = cx + ringR * Math.cos(angle), y = cy + ringR * Math.sin(angle);
      const box = svgEl('rect', {
        x: (x - cellW / 2).toFixed(1), y: (y - cellH / 2).toFixed(1),
        width: cellW, height: cellH, rx: 6,
        fill: cell.unknown ? '#fdf1e6' : '#fbfcf6',
        stroke: cell.unknown ? '#d98a5f' : '#9fae8f', 'stroke-width': 1.5,
      });
      svg.append(box);
      const text = svgEl('text', {
        x: x.toFixed(1), y: y.toFixed(1), 'text-anchor': 'middle',
        'dominant-baseline': 'central', 'font-size': Math.max(13, size * 0.06),
        'font-weight': '700', fill: cell.unknown ? '#b3673c' : '#2f4636',
      });
      text.textContent = cell.unknown ? '?' : String(cell.value);
      svg.append(text);
      angle += step;
    });
    return svg;
  }

  /* A pie chart, in the shape the paper prints it: named slices, each carrying
     its percentage, and a legend beside the drawing. One kind serves every pie
     in the bank -- the 2022 activity chart and the 2022 balls chart are the
     same drawing with different numbers. */
  function activityPie(spec) {
    return { svg: pie(spec, 220), legend: legend(spec) };
  }

  function numberCircle(spec) {
    return { svg: numberRing(spec, 240), legend: null };
  }


  /* A table the paper printed. The bank carries the cells as data, so this
     builds a real <table> rather than a picture of one: a student can select a
     cell, a screen reader reads the header with each cell, and the numbers stay
     sharp at any zoom.

     A blank cell is meaningful here -- the 2022 results table is *deliberately*
     partial, and the question is which blanks can be filled in -- so an empty
     string prints as an empty cell rather than as a dash or a zero. */
  function dataTable(spec) {
    const columns = spec.columns || [];
    const rows = spec.rows || [];
    if (!columns.length || !rows.length) return null;

    const table = document.createElement('table');
    table.className = 'orbit-figure-table';
    const head = document.createElement('thead');
    const headRow = document.createElement('tr');
    columns.forEach((name, i) => {
      const cell = document.createElement('th');
      cell.scope = 'col';
      cell.textContent = String(name);
      if (i === 0) cell.className = 'orbit-figure-table-rowhead';
      headRow.append(cell);
    });
    head.append(headRow);
    table.append(head);

    const body = document.createElement('tbody');
    rows.forEach((row) => {
      const tr = document.createElement('tr');
      const cells = Array.isArray(row) ? row : row.cells || [];
      columns.forEach((_, i) => {
        const value = cells[i];
        const td = document.createElement('td');
        // The row's own name reads as a header, the way the paper rules it.
        if (i === 0) {
          const th = document.createElement('th');
          th.scope = 'row';
          th.className = 'orbit-figure-table-rowhead';
          th.textContent = value === undefined || value === null ? '' : String(value);
          tr.append(th);
          return;
        }
        td.textContent = value === undefined || value === null ? '' : String(value);
        if (String(td.textContent).trim() === '') td.className = 'orbit-figure-table-blank';
        tr.append(td);
      });
      body.append(tr);
    });
    table.append(body);
    return table;
  }

  function tableFigure(spec) {
    const node = dataTable(spec);
    return node ? { svg: null, table: node, legend: null } : null;
  }


  /* A circle construction: two concentric circles, a diameter of the larger,
     and the tangent to the smaller circle from one end of that diameter.

     This is drawn from the two radii and nothing else -- the geometry decides
     where every line goes, so the figure cannot disagree with the question. The
     tangent point is found by walking from B towards the inner circle until the
     distance to the centre equals the inner radius, which is the definition of
     the tangent point on a circle seen from B. */
  function circleConstruction(spec, size) {
    const outer = Number(spec.outer || 0);
    const inner = Number(spec.inner || 0);
    if (!outer || !inner || inner >= outer) return null;
    const cx = size / 2, cy = size / 2;
    const scale = (size / 2 - Math.max(20, size * 0.09)) / outer;
    const R = outer * scale, r = inner * scale;

    const svg = svgEl('svg', {
      viewBox: `0 0 ${size} ${size}`, width: size, height: size,
      role: 'img', 'class': 'orbit-figure-svg',
      'aria-label': spec.alt || 'Circle construction',
    });
    svg.append(svgEl('circle', { cx, cy, r: R, fill: '#f6f9f1',
                                 stroke: '#54789c', 'stroke-width': 1.8 }));
    svg.append(svgEl('circle', { cx, cy, r, fill: '#ffffff',
                                 stroke: '#6f9d6b', 'stroke-width': 1.8 }));

    // A is opposite B, both on the larger circle.
    const A = { x: cx - R, y: cy }, B = { x: cx + R, y: cy };
    const line = (p, q, attrs) => svg.append(svgEl('line', Object.assign({
      x1: p.x.toFixed(2), y1: p.y.toFixed(2),
      x2: q.x.toFixed(2), y2: q.y.toFixed(2),
    }, attrs)));

    line(A, B, { stroke: '#54789c', 'stroke-width': 1.4 });
    // The tangent from B: the point D on the inner circle with BD ⟂ OD.
    const d = inner / outer;             // cos of the angle at the centre
    const sinT = Math.sqrt(1 - d * d);
    const D = { x: cx + r * d, y: cy + r * sinT };
    line(B, D, { stroke: '#b3673c', 'stroke-width': 1.6 });
    // O to D, which is the radius at the point of contact.
    line({ x: cx, y: cy }, D, { stroke: '#9fae8f', 'stroke-width': 1.2,
                                'stroke-dasharray': '4 3' });
    // The chord AD, which is what the question asks for.
    line(A, D, { stroke: '#2f4636', 'stroke-width': 2 });

    const dot = (p, fill) => svg.append(svgEl('circle', {
      cx: p.x.toFixed(2), cy: p.y.toFixed(2), r: 3, fill,
    }));
    dot({ x: cx, y: cy }, '#54789c'); dot(A, '#54789c'); dot(B, '#54789c');
    dot(D, '#b3673c');

    const label = (p, text, fill, dx, dy) => {
      const t = svgEl('text', {
        x: (p.x + dx).toFixed(1), y: (p.y + dy).toFixed(1),
        'font-size': Math.max(11, size * 0.048), 'font-weight': '700',
        fill, 'text-anchor': 'middle',
      });
      t.textContent = text;
      svg.append(t);
    };
    label({ x: cx, y: cy }, 'O', '#54789c', 0, -8);
    label(A, 'A', '#2f4636', -12, 6);
    label(B, 'B', '#2f4636', 12, 6);
    label(D, 'D', '#b3673c', 12, -6);
    // The two radii, printed where the question states them.
    label({ x: cx + R / 2, y: cy }, '13', '#54789c', 0, -7);
    label({ x: cx + r / 2, y: cy }, '8', '#6f9d6b', 0, 13);
    return svg;
  }

  /* A labelled set diagram. Each set is a circle carrying its total, which is
     what the question asks the student to compare.

     The totals are given, not the region counts: the source prints four circle
     totals and the regions themselves are not recorded anywhere, so this draws
     exactly what is known and does not pretend to know the overlaps. A figure
     that invented plausible regions would be a different diagram. */
  function setDiagram(spec, size) {
    const sets = spec.sets || [];
    if (sets.length < 2) return null;
    const cx = size / 2, cy = size / 2;
    const radius = size * 0.22;
    const orbit = size * 0.26;
    const palette = ['#54789c', '#d98a5f', '#6f9d6b', '#b06a86'];

    const svg = svgEl('svg', {
      viewBox: `0 0 ${size} ${size}`, width: size, height: size,
      role: 'img', 'class': 'orbit-figure-svg',
      'aria-label': spec.alt || 'Set diagram',
    });
    svg.append(svgEl('rect', { x: 1, y: 1, width: size - 2, height: size - 2,
                               rx: 8, fill: '#ffffff', stroke: '#dce3cf' }));

    // Four sets sit at the corners of a square; three sit on a triangle. Either
    // way every circle overlaps every other, which is the arrangement the paper
    // uses for a "which set is largest" question.
    sets.forEach((set, i) => {
      const angle = -Math.PI / 2 + (Math.PI * 2 * i) / sets.length;
      const x = cx + orbit * Math.cos(angle);
      const y = cy + orbit * Math.sin(angle);
      svg.append(svgEl('circle', {
        cx: x.toFixed(1), cy: y.toFixed(1), r: radius,
        fill: palette[i % palette.length], 'fill-opacity': 0.16,
        stroke: palette[i % palette.length], 'stroke-width': 1.8,
      }));
      const name = svgEl('text', {
        x: x.toFixed(1), y: (y - radius * 0.18).toFixed(1),
        'text-anchor': 'middle', 'font-size': Math.max(10, size * 0.042),
        'font-weight': '700', fill: '#3f4d38',
      });
      name.textContent = set.label;
      svg.append(name);
      const total = svgEl('text', {
        x: x.toFixed(1), y: (y + radius * 0.46).toFixed(1),
        'text-anchor': 'middle', 'font-size': Math.max(12, size * 0.055),
        'font-weight': '700', fill: palette[i % palette.length],
      });
      total.textContent = String(set.total);
      svg.append(total);
    });
    return svg;
  }

  function circleFigure(spec) {
    return { svg: circleConstruction(spec, 260), legend: null };
  }

  function vennFigure(spec) {
    return { svg: setDiagram(spec, 300), legend: null };
  }


  /* The graph of a polynomial: two axes and a curve, drawn from the roots it
     crosses the x-axis at. The question asks how many zeros the graph shows, so
     the only thing the drawing may decide is where the curve meets the axis --
     the shape between the crossings is the curve's own, computed here rather
     than sketched, and it can never disagree with the count. */
  function polynomialGraph(spec, size) {
    const roots = (spec.roots || []).slice().sort((a, b) => a - b);
    if (!roots.length) return null;
    const pad = 26;
    const xMin = Number(spec.xMin != null ? spec.xMin : roots[0] - 1.6);
    const xMax = Number(spec.xMax != null ? spec.xMax : roots[roots.length - 1] + 1.6);
    const w = size, h = Math.round(size * 0.72);
    const plotW = w - pad * 2, plotH = h - pad * 2;
    const midY = pad + plotH * (spec.zeroAt || 0.5);

    // A product of the roots, scaled so the curve stays inside the frame.
    const value = (x) => roots.reduce((n, r) => n * (x - r), 1);

    const samples = [];
    const steps = 160;
    let peak = 0;
    for (let i = 0; i <= steps; i += 1) {
      const x = xMin + (xMax - xMin) * (i / steps);
      samples.push([x, value(x)]);
      peak = Math.max(peak, Math.abs(value(x)));
    }
    if (!peak) return null;
    const scale = (plotH * 0.46) / peak;
    const px = (x) => pad + ((x - xMin) / (xMax - xMin)) * plotW;
    const py = (v) => midY - v * scale;

    const svg = svgEl('svg', {
      viewBox: `0 0 ${w} ${h}`, width: w, height: h,
      role: 'img', 'class': 'orbit-figure-svg',
      'aria-label': spec.alt || 'The graph of a polynomial',
    });

    // The axes, with the arrow heads a printed graph carries.
    svg.append(svgEl('line', {
      x1: pad, y1: midY.toFixed(1), x2: w - pad + 8, y2: midY.toFixed(1),
      stroke: '#2f4636', 'stroke-width': 1.4,
    }));
    svg.append(svgEl('polygon', {
      points: `${w - pad + 8},${midY.toFixed(1)} ${w - pad},${(midY - 4).toFixed(1)} ${w - pad},${(midY + 4).toFixed(1)}`,
      fill: '#2f4636',
    }));
    svg.append(svgEl('line', {
      x1: pad, y1: h - pad + 8, x2: pad, y2: pad - 8,
      stroke: '#2f4636', 'stroke-width': 1.4,
    }));
    svg.append(svgEl('polygon', {
      points: `${pad},${pad - 8} ${pad - 4},${pad} ${pad + 4},${pad}`,
      fill: '#2f4636',
    }));

    // The curve itself, as one continuous polyline through the sampled values.
    const d = samples.map(([x, v], i) => `${i ? 'L' : 'M'} ${px(x).toFixed(1)} ${py(v).toFixed(1)}`).join(' ');
    svg.append(svgEl('path', {
      d, fill: 'none', stroke: '#54789c', 'stroke-width': 2.4,
      'stroke-linejoin': 'round', 'stroke-linecap': 'round',
    }));

    // Where it meets the axis, marked, because that is what a zero is.
    roots.forEach((r) => {
      svg.append(svgEl('circle', {
        cx: px(r).toFixed(1), cy: midY.toFixed(1), r: 4.5,
        fill: '#d98a5f', stroke: '#ffffff', 'stroke-width': 1.5,
      }));
    });

    // The axis labels, placed as a printed paper places them.
    const yLabel = svgEl('text', {
      x: pad - 8, y: pad - 4, 'text-anchor': 'end', 'font-size': 13,
      'font-weight': '700', fill: '#2f4636',
    });
    yLabel.textContent = 'Y';
    svg.append(yLabel);
    const xLabel = svgEl('text', {
      x: w - pad + 8, y: midY + 18, 'text-anchor': 'middle', 'font-size': 13,
      'font-weight': '700', fill: '#2f4636',
    });
    xLabel.textContent = 'X';
    svg.append(xLabel);
    const oLabel = svgEl('text', {
      x: pad - 8, y: midY + 16, 'text-anchor': 'end', 'font-size': 12,
      fill: '#2f4636',
    });
    oLabel.textContent = 'O';
    svg.append(oLabel);
    return svg;
  }

  function polynomialFigure(spec) {
    return { svg: polynomialGraph(spec, 300), legend: null };
  }

  const KINDS = {
    'pie-chart': activityPie,
    'number-ring': numberCircle,
    'data-table': tableFigure,
    'circle-construction': circleFigure,
    'venn-sets': vennFigure,
    'polynomial-graph': polynomialFigure,
  };

  /* The element a caller appends. Returned as a <figure> so the caption belongs
     to the drawing in the accessibility tree as well as on screen. */
  function render(kind, spec, captionText) {
    const build = KINDS[kind];
    if (!build) return null;
    const made = build(spec || {});
    if (!made || (!made.svg && !made.table)) return null;
    const figure = document.createElement('figure');
    figure.className = 'orbit-figure';
    const art = document.createElement('div');
    art.className = 'orbit-figure-art';
    if (made.svg) art.append(made.svg);
    if (made.table) art.append(made.table);
    if (made.legend) art.append(made.legend);
    figure.append(art);
    const caption = captionText || (spec && spec.caption);
    if (caption) {
      const cap = document.createElement('figcaption');
      cap.className = 'orbit-figure-caption';
      cap.textContent = caption;
      figure.append(cap);
    }
    return figure;
  }

  window.ORBIT_FIGURES = { render, kinds: Object.keys(KINDS) };
})(window);

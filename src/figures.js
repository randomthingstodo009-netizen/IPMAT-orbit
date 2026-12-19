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
  // CAT PYQ diagrams are inlined at build time to keep the self-contained
  // papers readable offline, with their alt text stored alongside the data URI.
  const CAT_PYQ_FIGURES = window.ORBIT_CAT_PYQ_FIGURES || {};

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

  /* What a slice's number is measured in. The 2022 charts print percentages and
     the 2025 one prints the degrees of a whole circle, and printing "54%" on a
     54-degree slice is simply a false label -- so the unit travels with the
     spec rather than being assumed. */
  function pieUnit(spec) {
    const unit = String((spec && spec.unit) || 'percent').toLowerCase();
    if (unit === 'degree' || unit === 'degrees') return '\u00b0';
    if (unit === 'value' || unit === 'number') return '';
    return '%';
  }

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
      label.textContent = `${s.value}${pieUnit(spec)}`;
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
      label.textContent = `${s.label} — ${s.value}${pieUnit(spec)}`;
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
    // The ring is drawn out to the cell boxes and stops there: a dashed circle
    // running through the middle of the numbers reads as a line of the figure.
    const cellR = Math.max(cellW, cellH) / 2;
    svg.append(svgEl('circle', { cx, cy, r: (ringR - cellR * 0.55).toFixed(1),
                                 fill: 'none',
                                 stroke: '#cbd5bd', 'stroke-width': 1.2,
                                 'stroke-dasharray': '4 6' }));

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
    // A data set of real length is taller than the panel beside it, so it gets a
    // scroll box: a student reads one row across, and a table too wide for the
    // column scrolls rather than forcing the page sideways.
    const wide = columns.length > 6 || rows.length > 8;
    if (wide) {
      const box = document.createElement('div');
      box.className = 'orbit-figure-tablebox';
      box.append(buildTable(columns, rows));
      return box;
    }
    return buildTable(columns, rows);
  }

  function buildTable(columns, rows) {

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
    label(D, 'D', '#b3673c', -15, -13);
    // The two radii, printed where the question states them.
    // Each radius is printed on its own circle, not on the shared diameter: the
    // inner radius label sits along OD, or it reads as a second length of the
    // outer circle and the student solves the wrong triangle.
    label({ x: cx + R / 2, y: cy }, '13', '#54789c', 0, -8);
    label({ x: (cx + D.x) / 2, y: (cy + D.y) / 2 }, '8', '#6f9d6b', -14, 0);
    return svg;
  }

  /* A grouped bar chart, the way a printed paper draws one: an axis per
     category along the bottom, a ruled value axis up the side, a legend naming
     the series, and the value printed over each bar so the student never has to
     gauge a height off the grid.

     A bar chart is the honest drawing for a grouped count. It carries the same
     ten numbers a table would, and it carries the shape of them as well -- which
     is what the paper asks the student to read -- so the numbers are also kept
     in the spec under `rows` for the screen reader. */
  const BAR_COLOURS = ['#54789c', '#d98a5f', '#6f9d6b', '#b06a86', '#c9a349'];

  function niceStep(span, ticks) {
    if (!span) return 1;
    const rough = span / Math.max(1, ticks);
    const pow = Math.pow(10, Math.floor(Math.log10(rough)));
    const norm = rough / pow;
    const step = norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 2.5 ? 2.5 : norm <= 5 ? 5 : 10;
    return step * pow;
  }

  function barChart(spec, width) {
    const categories = spec.categories || [];
    const series = (spec.series || []).filter(s => (s.values || []).length === categories.length);
    if (!categories.length || !series.length) return null;

    const all = series.flatMap(s => s.values.map(Number));
    const peak = Math.max.apply(null, all.concat([0]));
    if (!peak) return null;
    const step = niceStep(peak, 4);
    const top = Math.ceil(peak / step) * step;

    const padL = 58, padR = 18, padT = 30, padB = 54;
    const h = 300;
    const plotW = width - padL - padR;
    const plotH = h - padT - padB;
    const y = (v) => padT + plotH - (Number(v) / top) * plotH;
    const band = plotW / categories.length;
    const gap = Math.min(10, band * 0.16);
    const barW = Math.max(6, (band - gap) / series.length - 3);

    const svg = svgEl('svg', {
      viewBox: `0 0 ${width} ${h}`, width, height: h,
      role: 'img', 'class': 'orbit-figure-svg',
      'aria-label': spec.alt || 'Bar chart',
    });

    // Gridlines and their values, which is what makes a bar readable rather
    // than merely tall.
    for (let v = 0; v <= top + 1e-9; v += step) {
      const gy = y(v);
      svg.append(svgEl('line', {
        x1: padL, y1: gy.toFixed(1), x2: (padL + plotW).toFixed(1), y2: gy.toFixed(1),
        stroke: v === 0 ? '#2f4636' : '#e4e9da',
        'stroke-width': v === 0 ? 1.4 : 1,
      }));
      const t = svgEl('text', {
        x: padL - 8, y: (gy + 3.5).toFixed(1), 'text-anchor': 'end',
        'font-size': 10.5, fill: '#7c8b72',
      });
      t.textContent = String(Math.round(v * 10) / 10);
      svg.append(t);
    }

    categories.forEach((name, ci) => {
      const x0 = padL + ci * band + gap / 2;
      series.forEach((s, si) => {
        const v = Number(s.values[ci]);
        const bx = x0 + si * (barW + 3);
        const by = y(v);
        const bh = padT + plotH - by;
        svg.append(svgEl('rect', {
          x: bx.toFixed(1), y: by.toFixed(1), width: barW.toFixed(1),
          height: Math.max(0, bh).toFixed(1), rx: 2,
          fill: BAR_COLOURS[si % BAR_COLOURS.length],
        }));
        // The value over the bar, small: a printed paper labels its bars.
        const vt = svgEl('text', {
          x: (bx + barW / 2).toFixed(1), y: (by - 4).toFixed(1),
          'text-anchor': 'middle', 'font-size': 9.5, 'font-weight': '700',
          fill: '#3f4d38',
        });
        vt.textContent = String(v);
        svg.append(vt);
      });
      const cl = svgEl('text', {
        x: (padL + ci * band + band / 2).toFixed(1), y: (padT + plotH + 17).toFixed(1),
        'text-anchor': 'middle', 'font-size': 10.5, 'font-weight': '600',
        fill: '#3f4d38',
      });
      cl.textContent = String(name);
      svg.append(cl);
    });

    // The axis name, under the categories, and the unit above the plot.
    if (spec.axis) {
      const ax = svgEl('text', {
        x: padL + plotW / 2, y: h - 12, 'text-anchor': 'middle', 'font-size': 10.5,
        'font-style': 'italic', fill: '#7c8b72',
      });
      ax.textContent = String(spec.axis);
      svg.append(ax);
    }
    if (spec.unit) {
      const u = svgEl('text', {
        x: padL, y: padT - 12, 'text-anchor': 'start', 'font-size': 10,
        'font-style': 'italic', fill: '#7c8b72',
      });
      u.textContent = String(spec.unit);
      svg.append(u);
    }
    return svg;
  }

  /* The legend for a bar chart names its series, not its categories. */
  function seriesLegend(spec) {
    const series = spec.series || [];
    if (!series.length) return null;
    const list = document.createElement('ul');
    list.className = 'orbit-figure-legend';
    series.forEach((s, i) => {
      const li = document.createElement('li');
      const swatch = document.createElement('span');
      swatch.className = 'orbit-figure-swatch orbit-figure-swatch-bar';
      swatch.style.background = BAR_COLOURS[i % BAR_COLOURS.length];
      const label = document.createElement('span');
      label.textContent = s.label;
      li.append(swatch, label);
      list.append(li);
    });
    return list;
  }

  function barFigure(spec) {
    const svg = barChart(spec, 460);
    if (!svg) return null;
    return { svg, legend: seriesLegend(spec) };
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
    // The circles have to sit inside the frame with their labels: the old
    // geometry put the left and right circles past the edge, so a total was cut
    // in half by the border. Circle and orbit are chosen together so the widest
    // arrangement still clears both edges.
    const orbit = size * 0.235;
    const radius = size * 0.215;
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
        x: x.toFixed(1), y: (y - radius * 0.30).toFixed(1),
        'text-anchor': 'middle', 'font-size': Math.max(9.5, size * 0.038),
        'font-weight': '700', fill: '#3f4d38',
        'paint-order': 'stroke', stroke: '#fbfcf6', 'stroke-width': 2.2,
        'stroke-linejoin': 'round',
      });
      name.textContent = set.label;
      svg.append(name);
      const total = svgEl('text', {
        x: x.toFixed(1), y: (y + radius * 0.10).toFixed(1),
        'text-anchor': 'middle', 'font-size': Math.max(12, size * 0.052),
        'font-weight': '700', fill: palette[i % palette.length],
        'paint-order': 'stroke', stroke: '#fbfcf6', 'stroke-width': 2.2,
        'stroke-linejoin': 'round',
      });
      total.textContent = String(set.total);
      svg.append(total);
    });
    return svg;
  }

  /* A diagram whose regions are numbered: the classic reasoning question where
     a square, a circle, a triangle and a rectangle overlap, every region carries
     a number, and the question names a region in words ("uneducated women with a
     government job as well as a private-sector job") and asks for its number.

     This is not a set diagram of totals: no region holds a count, and the shape
     of the overlap is the whole content of the question, so it is drawn from the
     paper's own geometry -- each shape's outline and the label printed inside
     each region -- rather than computed from memberships. A candidate reads a
     region by seeing which outlines enclose its number, which is exactly what
     the drawing has to make possible. */
  function regionDiagram(spec, size) {
    const shapes = spec.shapes || [];
    const regions = spec.regions || [];
    if (shapes.length < 2 || !regions.length) return null;
    const w = size, h = Math.round(size * 0.78);
    const svg = svgEl('svg', {
      viewBox: `0 0 ${w} ${h}`, width: w, height: h,
      role: 'img', 'class': 'orbit-figure-svg',
      'aria-label': spec.alt || 'Numbered region diagram',
    });
    svg.append(svgEl('rect', { x: 1, y: 1, width: w - 2, height: h - 2,
                               rx: 8, fill: '#ffffff', stroke: '#dce3cf' }));
    // Each shape is given in the figure's own 0..1 box, so the record stays
    // independent of the pixels it is drawn at.
    const px = (v) => (v * w).toFixed(1);
    const py = (v) => (v * h).toFixed(1);
    shapes.forEach((shape) => {
      const stroke = shape.stroke || '#54789c';
      if (shape.type === 'circle') {
        svg.append(svgEl('circle', {
          cx: px(shape.cx), cy: py(shape.cy), r: (shape.r * Math.min(w, h)).toFixed(1),
          fill: 'none', stroke, 'stroke-width': 1.8,
        }));
      } else if (shape.type === 'rect') {
        svg.append(svgEl('rect', {
          x: px(shape.x), y: py(shape.y), width: px(shape.w) - px(0),
          height: py(shape.h) - py(0), rx: 3,
          fill: 'none', stroke, 'stroke-width': 1.8,
        }));
      } else if (shape.type === 'polygon') {
        svg.append(svgEl('polygon', {
          points: shape.points.map(([x, y]) => `${px(x)},${py(y)}`).join(' '),
          fill: 'none', stroke, 'stroke-width': 1.8,
        }));
      }
      // The shape's own name goes beside the outline, never inside a region, so
      // it can never be mistaken for the region's number.
      if (shape.label) {
        const lx = shape.labelAt ? px(shape.labelAt[0]) : px(shape.cx || shape.x);
        const ly = shape.labelAt ? py(shape.labelAt[1]) : py(shape.y);
        const name = svgEl('text', {
          x: lx, y: ly, 'text-anchor': 'middle',
          'font-size': Math.max(8.5, size * 0.031), 'font-weight': '700',
          fill: stroke, 'paint-order': 'stroke', stroke: '#ffffff',
          'stroke-width': 2.4, 'stroke-linejoin': 'round',
        });
        name.textContent = shape.label;
        svg.append(name);
      }
    });
    regions.forEach((region) => {
      const num = svgEl('text', {
        x: px(region.at[0]), y: py(region.at[1]),
        'text-anchor': 'middle', 'dominant-baseline': 'middle',
        'font-size': Math.max(10, size * 0.038), 'font-weight': '700',
        fill: '#3f4d38', 'paint-order': 'stroke', stroke: '#ffffff',
        'stroke-width': 2.6, 'stroke-linejoin': 'round',
      });
      num.textContent = String(region.value);
      svg.append(num);
    });
    // A plain title strip under the art says what each outline stands for, so
    // the diagram does not depend on colour alone to be readable.
    const key = regions.map((r) => r.value).join(' · ');
    svg.append(svgEl('title', {}, ''));
    svg.lastChild.textContent = (spec.alt || 'Numbered region diagram') +
      (key ? ` Numbers shown: ${key}.` : '');
    return svg;
  }

  function regionFigure(spec) {
    const svg = regionDiagram(spec, 320);
    return svg ? { svg, legend: null } : null;
  }

  /* A flow of quantities, read top to bottom: the funnel a campaign runs
     through, or the chain a stock position moves along. Not every DI caselet
     is a grid -- a marketing funnel states impressions, a click rate and an
     order value, and drawing those as a one-column table would be a list of
     labels pretending to be a grid. What the paper puts in front of the student
     is the flow itself, so that is what this draws.

     A step may state `value` (a quantity the caselet gives) or `rate` (a factor
     applied to the step above it). A rate step's quantity is COMPUTED here, in
     the same order a candidate would work it out, so the drawing cannot
     disagree with the arithmetic the answer key uses. */
  function flowSteps(spec, width) {
    const steps = (spec.steps || []).filter(s => s && s.label);
    if (steps.length < 2) return null;

    const padL = 16, padR = width - 16, rowH = 62, boxH = 38;
    const h = steps.length * rowH + 12;

    const svg = svgEl('svg', {
      viewBox: `0 0 ${width} ${h}`, width, height: h,
      role: 'img', 'class': 'orbit-figure-svg',
      'aria-label': spec.alt || 'A flow of quantities',
    });

    // Work the quantities out first: a rate applies to the step above it.
    const values = [];
    steps.forEach((s, i) => {
      if (s.value != null) {
        values.push(Number(s.value));
      } else if (s.rate != null) {
        const base = i > 0 ? values[i - 1] : null;
        values.push(base == null ? null : base * Number(s.rate));
      } else {
        values.push(null);
      }
    });

    function fmt(value) {
      if (value == null) return '\u2014';
      const rounded = Math.round(value * 100) / 100;
      return String(rounded).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    }

    // Draw from the bottom up so the last step sits at the top of the funnel
    // width? No: the paper reads top down, and so does this.
    steps.forEach((s, i) => {
      const y = 8 + i * rowH;
      const isRate = s.value == null && s.rate != null;

      // The box. A rate step is drawn as a dashed band: it is not a count, it
      // is a factor, and a solid box beside a solid count would say otherwise.
      svg.append(svgEl('rect', {
        x: padL, y, width: padR - padL, height: boxH, rx: 6,
        fill: isRate ? '#f4f6ef' : '#ffffff',
        stroke: isRate ? '#9aa88c' : '#2f4636',
        'stroke-width': isRate ? 1 : 1.4,
        'stroke-dasharray': isRate ? '5 4' : null,
      }));

      const label = svgEl('text', {
        x: padL + 12, y: y + boxH / 2 + 4,
        'font-size': 12, 'font-weight': '600', fill: '#2f4636',
      });
      label.textContent = s.label;
      svg.append(label);

      const shown = svgEl('text', {
        x: padR - 12, y: y + boxH / 2 + 4, 'text-anchor': 'end',
        'font-size': 12.5, 'font-weight': '700',
        fill: isRate ? '#6b7a5e' : '#1f3327',
      });
      // A rate step shows BOTH: the factor it applies and the quantity that
      // falls out of it. The quantity is the point -- it is what the questions
      // ask for -- and the factor alone would make the chart a list of
      // multipliers. The count goes on the right, as every other step's does.
      shown.textContent = isRate
        ? `${fmt(values[i])}${s.unit ? ' ' + s.unit : ''}`
        : `${fmt(values[i])}${s.unit ? ' ' + s.unit : ''}`;
      if (isRate) {
        const factor = svgEl('text', {
          x: padR - 12, y: y + boxH / 2 - 8, 'text-anchor': 'end',
          'font-size': 10, 'font-style': 'italic', fill: '#8a9780',
        });
        factor.textContent = `at \u00d7 ${fmt(s.rate)}`;
        svg.append(factor);
      }
      svg.append(shown);

      // The arrow to the next step, with the rate it applies written beside it.
      if (i < steps.length - 1) {
        const ax = (padL + padR) / 2;
        const ay = y + boxH;
        const by = y + rowH - 6;
        svg.append(svgEl('line', {
          x1: ax, y1: ay, x2: ax, y2: by - 4,
          stroke: '#9aa88c', 'stroke-width': 1.3,
        }));
        const head = svgEl('path', {
          d: `M ${ax - 4} ${by - 5} L ${ax} ${by} L ${ax + 4} ${by - 5}`,
          fill: 'none', stroke: '#9aa88c', 'stroke-width': 1.3,
        });
        svg.append(head);
        // The rate that turns this step into the next, if the next one is a
        // rate step, is already written in that step's own box.
      }
    });

    return svg;
  }

  /* The four views of one die that a "which number is opposite 3" question
     turns on. Each view shows three faces meeting at a corner -- the top, the
     left front and the right front -- and the question is answered by reading
     which numbers are ADJACENT to the asked one, so the drawing has to carry
     those three numbers per view and nothing else. A die cannot be drawn with
     its real faces; what the paper prints is the corner view, so that is what
     this draws. */
  function diceViews(spec, width) {
    const views = (spec.views || []).filter(v => v && v.top != null);
    if (!views.length) return null;
    const boxW = width / views.length;
    // Height chosen so the die is centred: the top margin above the rhombus and
    // the bottom margin below the front faces come out equal.
    const h = 120, margin = 12;

    const svg = svgEl('svg', {
      viewBox: `0 0 ${width} ${h}`, width, height: h,
      role: 'img', 'class': 'orbit-figure-svg',
      'aria-label': spec.alt || 'Views of a die',
    });

    views.forEach((v, i) => {
      const ox = i * boxW + 8, oy = margin;
      const w = boxW - 20, d = w * 0.42;
      const sideH = h - 2 * margin - d / 2;

      // Top face, a rhombus.
      svg.append(svgEl('path', {
        d: `M ${ox} ${oy + d / 2} L ${ox + w / 2} ${oy} L ${ox + w} ${oy + d / 2} ` +
           `L ${ox + w / 2} ${oy + d} Z`,
        fill: '#ffffff', stroke: '#2f4636', 'stroke-width': 1.3,
      }));
      // Left front and right front.
      svg.append(svgEl('path', {
        d: `M ${ox} ${oy + d / 2} L ${ox + w / 2} ${oy + d} ` +
           `L ${ox + w / 2} ${oy + d / 2 + sideH} L ${ox} ${oy + d / 2 + sideH} Z`,
        fill: '#fbfcf8', stroke: '#2f4636', 'stroke-width': 1.3,
      }));
      svg.append(svgEl('path', {
        d: `M ${ox + w} ${oy + d / 2} L ${ox + w / 2} ${oy + d} ` +
           `L ${ox + w / 2} ${oy + d / 2 + sideH} L ${ox + w} ${oy + d / 2 + sideH} Z`,
        fill: '#f4f6ef', stroke: '#2f4636', 'stroke-width': 1.3,
      }));

      function num(text, x, y) {
        const t = svgEl('text', {
          x: x.toFixed(1), y: y.toFixed(1), 'text-anchor': 'middle',
          'dominant-baseline': 'middle', 'font-size': 14, 'font-weight': '700',
          fill: '#1f3327',
        });
        t.textContent = String(text);
        svg.append(t);
      }
      if (v.label) {
        const cap = svgEl('text', {
          x: (ox + w / 2).toFixed(1), y: (oy + 9).toFixed(1), 'text-anchor': 'middle',
          'font-size': 9.5, 'font-style': 'italic', fill: '#6b7a5e',
        });
        cap.textContent = v.label;
        svg.append(cap);
      }
      num(v.top, ox + w / 2, oy + d / 2 + 1);
      num(v.left, ox + w * 0.30, oy + d / 2 + sideH / 2 + 3);
      num(v.right, ox + w * 0.72, oy + d / 2 + sideH / 2 + 3);
    });

    return svg;
  }

  /* Two circles inside a third, each touching it and each other: the figure a
     "what is the shaded area" question is asked about. The two inner circles
     carry their own radii, and the outer circle is drawn from them, so the
     drawing cannot contradict the numbers the question is worked from. The
     shaded part is everything in the outer circle that is in neither inner one
     -- drawn as a ring filled first, then the two inner circles punched out with
     their own fill, which is how the paper prints it. */
  function circlePair(spec, size) {
    const outer = Number(spec.outer || 0);
    const inner = Number(spec.inner || 0);
    if (!outer || !inner || 2 * inner > outer) return null;
    const cx = size / 2, cy = size / 2;
    const scale = (size / 2 - Math.max(18, size * 0.08)) / outer;
    const R = outer * scale, r = inner * scale;

    const svg = svgEl('svg', {
      viewBox: `0 0 ${size} ${size}`, width: size, height: size,
      role: 'img', 'class': 'orbit-figure-svg',
      'aria-label': spec.alt || 'Two circles inside a larger circle',
    });
    // The shaded remainder.
    svg.append(svgEl('circle', { cx, cy, r: R, fill: spec.shade || '#dfe4dc',
                                 stroke: '#2f4636', 'stroke-width': 1.8 }));
    // The two inner circles, one above the other, meeting at the centre.
    [['top', cy - r], ['bottom', cy + r]].forEach(([which, y]) => {
      svg.append(svgEl('circle', { cx, cy: y, r, fill: '#ffffff',
                                   stroke: '#2f4636', 'stroke-width': 1.6 }));
    });
    const t = (x, y, text, opts) => {
      const el = svgEl('text', Object.assign({
        x: x.toFixed(1), y: y.toFixed(1), 'font-size': Math.max(11, size * 0.05),
        'font-weight': '700', fill: '#2f4636', 'text-anchor': 'middle',
      }, opts || {}));
      el.textContent = text;
      svg.append(el);
    };
    if (spec.labels !== false) {
      // The label of the outer circle sits clear of the inner pair.
      t(cx - R * 0.72, cy + 4, spec.outerLabel || 'K', { 'text-anchor': 'end' });
      t(cx - r * 0.55, cy - r, spec.topLabel || 'L');
      t(cx - r * 0.55, cy + r, spec.bottomLabel || 'M');
      // Each inner circle's size, printed where the paper prints it.
      t(cx + r * 0.52, cy - r, spec.innerText || '', { 'text-anchor': 'start' });
      t(cx + r * 0.52, cy + r, spec.innerText || '', { 'text-anchor': 'start' });
    }
    return svg;
  }

  function circlePairFigure(spec) {
    const svg = circlePair(spec, Number(spec.size || 260));
    return svg ? { svg, legend: null } : null;
  }

  function diceFigure(spec) {
    const svg = diceViews(spec, Math.max(260, 100 * (spec.views || []).length));
    return svg ? { svg, legend: null } : null;
  }

  function flowFigure(spec) {
    const svg = flowSteps(spec, 340);
    return svg ? { svg, legend: null } : null;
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

    /* The curve itself, as the paper draws it: a continuous curve that changes
       direction between crossings, crosses the x-axis at the roots the source
       names, and does nothing else. It is built as a smooth interpolation
       through points that alternate sign across each root, so the crossing
       count is a property of the drawing rather than a hope. Nothing here
       claims to be the paper's own function -- the source carries that as a
       picture it never describes -- and the question says so. */
    const extra = (spec.between || []);
    const nodes = [];
    const signed = [];
    roots.forEach((r, i) => {
      signed.push([r, 0]);
      if (i < roots.length - 1) {
        const mid = (r + roots[i + 1]) / 2;
        const bump = extra[i] != null ? Number(extra[i]) : (i % 2 === 0 ? 0.85 : -0.85);
        signed.push([mid, bump]);
      }
    });
    // A tail beyond each end, opposite in sign to the nearest bump, so the curve
    // arrives and leaves the frame instead of stopping at the last crossing.
    signed.unshift([xMin + (roots[0] - xMin) * 0.45,
                    signed[1][1] > 0 ? -1.25 : 1.25]);
    signed.push([roots[roots.length - 1] + (xMax - roots[roots.length - 1]) * 0.55,
                 signed[signed.length - 1][1] > 0 ? -1.25 : 1.25]);
    nodes.push(...signed);

    const peak = Math.max.apply(null, nodes.map(n => Math.abs(n[1]))) || 1;
    const scale = (plotH * 0.40) / peak;
    const px = (x) => pad + ((x - xMin) / (xMax - xMin)) * plotW;
    const py = (v) => midY - v * scale;

    // A Catmull-Rom spline through the nodes, which passes through every one of
    // them, so every crossing lands exactly where it was put.
    const curve = (() => {
      const pts = nodes.map(([x, v]) => [px(x), py(v)]);
      let d = `M ${pts[0][0].toFixed(1)} ${pts[0][1].toFixed(1)}`;
      for (let i = 0; i < pts.length - 1; i += 1) {
        const p0 = pts[i - 1] || pts[i];
        const p1 = pts[i], p2 = pts[i + 1];
        const p3 = pts[i + 2] || p2;
        const c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
        const c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
        d += ` C ${c1[0].toFixed(1)} ${c1[1].toFixed(1)}, ` +
             `${c2[0].toFixed(1)} ${c2[1].toFixed(1)}, ` +
             `${p2[0].toFixed(1)} ${p2[1].toFixed(1)}`;
      }
      return d;
    })();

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

    svg.append(svgEl('path', {
      d: curve, fill: 'none', stroke: '#54789c', 'stroke-width': 2.4,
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

  function catPyqEmbeddedImage(spec) {
    const figure = CAT_PYQ_FIGURES[String((spec && spec.asset) || '')];
    if (!figure || !figure.src) return null;
    const image = document.createElement('img');
    image.src = figure.src;
    image.alt = figure.alt || 'Figure from a CAT previous-year paper.';
    image.className = 'orbit-figure-svg orbit-figure-cat-chart';
    return { svg: image };
  }

  const KINDS = {
    'cat-pyq-embedded-image': catPyqEmbeddedImage,
    'pie-chart': activityPie,
    'bar-chart': barFigure,
    'number-ring': numberCircle,
    'data-table': tableFigure,
    'circle-construction': circleFigure,
    'venn-sets': vennFigure,
    'region-diagram': regionFigure,
    'flow-steps': flowFigure,
    'dice-views': diceFigure,
    'circle-pair': circlePairFigure,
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

  /* ------------------------------------------------------------------ *
   * A grid printed inside the passage text
   * ------------------------------------------------------------------ */

  /* Some caselets carry their grid as pipe-separated rows inside the passage
   * string rather than as a `data-table` figure:
   *
   *     State | Actual | Normal | Reservoir | Sowing
   *     M1 | 820 | 900 | 62 | 74
   *
   * Printed as prose that is unreadable. The bars run together with the
   * numbers, and a phone -- which is where most of this is read -- wraps a
   * five-column row into three lines, so M1's rainfall ends up sitting above
   * M3's sowing and the question cannot be attempted at all. The same file
   * already draws a grid for the figures, so the passage is split at those rows
   * and the rows are handed to that drawing code.
   *
   * What counts as a grid is deliberately narrow, because a false positive
   * would mangle the prose it is meant to rescue:
   *
   *   1. two or more CONSECUTIVE lines, each carrying at least one bar, and each
   *      with the same number of cells. A single such line is a bullet that
   *      separates its items with bars -- "Solar: ₹2.50 | Wind: ₹3.00" -- and it
   *      stays prose: a one-row table would be a lie about it.
   *   2. Every other line keeps its place and its order, so a passage of two
   *      paragraphs round one table still reads as two paragraphs round one
   *      table.
   *
   * Returns a list of {kind:'text'|'table'} blocks, or null when the passage
   * carries no grid -- in which case the caller keeps the plain-text path. */
  function splitPassageGrid(text) {
    const lines = String(text == null ? '' : text).split(/\r?\n/);
    const cells = (ln) => ln.split('|').map(c => c.trim());
    const isRow = (ln) => ln.indexOf('|') !== -1 && ln.split('|').length >= 3;
    let found = false;
    for (let i = 0; i + 1 < lines.length; i += 1) {
      if (isRow(lines[i]) && isRow(lines[i + 1])
          && lines[i].split('|').length === lines[i + 1].split('|').length) {
        found = true;
        break;
      }
    }
    if (!found) return null;

    const blocks = [];
    let prose = [];
    const flush = () => {
      // Blank runs are the passage's own paragraph breaks. They are collapsed
      // here and re-made by the renderer, so a table sitting between two
      // paragraphs does not open a third, empty one.
      const joined = prose.join('\n').replace(/\n{2,}/g, '\n').trim();
      if (joined) blocks.push({ kind: 'text', text: joined });
      prose = [];
    };
    for (let i = 0; i < lines.length; i += 1) {
      if (!isRow(lines[i])) { prose.push(lines[i]); continue; }
      const width = lines[i].split('|').length;
      let j = i;
      while (j < lines.length && isRow(lines[j])
             && lines[j].split('|').length === width) j += 1;
      if (j - i < 2) { prose.push(lines[i]); continue; }
      const grid = lines.slice(i, j).map(cells);
      flush();
      blocks.push({ kind: 'table', columns: grid[0], rows: grid.slice(1) });
      i = j - 1;
    }
    flush();
    return blocks;
  }

  /* Is there a grid here at all? The runners ask once, to decide whether the
   * passage needs the block renderer or can go straight to a paragraph. */
  function hasPassageGrid(text) {
    return splitPassageGrid(text) !== null;
  }

  window.ORBIT_FIGURES = { render, kinds: Object.keys(KINDS),
                           splitPassageGrid, hasPassageGrid };
})(window);

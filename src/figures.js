/* Figures the way the paper prints them.
 *
 *   src/figures.js  ->  window.ORBIT_FIGURES
 *
 * Three JIPMAT 2022 questions are unanswerable without their figure: a
 * percentage pie chart of activity participation, and two number-pattern
 * circles (a ring of shaded sectors, and a cube chain). The bank says *which*
 * figure belongs to a question; this module draws it from the numbers the bank
 * carries, so the drawing can never disagree with the arithmetic the answer was
 * keyed from.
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

  /* The activity chart, in the shape the paper prints it: five named slices of
     a pie, total 40 students. Kept as one named kind so the caller does not
     have to know which primitive a given question needs. */
  function activityPie(spec) {
    return { svg: pie(spec, 220), legend: legend(spec) };
  }

  function numberCircle(spec) {
    return { svg: numberRing(spec, 240), legend: null };
  }

  const KINDS = {
    'activity-pie': activityPie,
    'number-ring': numberCircle,
  };

  /* The element a caller appends. Returned as a <figure> so the caption belongs
     to the drawing in the accessibility tree as well as on screen. */
  function render(kind, spec, captionText) {
    const build = KINDS[kind];
    if (!build) return null;
    const made = build(spec || {});
    if (!made || !made.svg) return null;
    const figure = document.createElement('figure');
    figure.className = 'orbit-figure';
    const art = document.createElement('div');
    art.className = 'orbit-figure-art';
    art.append(made.svg);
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

/* Orbit on-screen calculator — the basic calculator IPMAT Indore provides inside
 * the exam, not a scientific one.
 *
 * The real window has + − × ÷, %, √, 1/x, the four memory keys (MC, MR, MS,
 * M+/M−), a sign change, a backspace, C/AC and =. It has no sin, cos, log or
 * power key, and the keyboard is disabled: every entry is a click, exactly as
 * it is at the exam centre.
 *
 * Two deliberate departures from a desk calculator, both to match the exam:
 *
 *   - pressing an operator evaluates the pending operation, so 2 + 3 × 4 gives
 *     20 rather than 14. The real calculator works left to right like this, and
 *     a student practising for the exam should meet the same behaviour.
 *   - % is evaluated against the running total, the way the real one does
 *     (250 + 15 % = 287.5), rather than being read as a plain /100.
 *
 * Exposed as window.ORBIT_CALC = { mount(container, options) } returning
 * { open, close, toggle, isOpen, destroy }.
 */
window.ORBIT_CALC = (function () {
  'use strict';

  var MAX_DIGITS = 14;

  /* Format a number the way the exam window does: no exponent for ordinary
   * sizes, trailing zeros trimmed, and a readable sign. Very large or very
   * small values fall back to exponential notation so the display never
   * overflows its window. */
  function fmt(n) {
    if (!isFinite(n)) return 'Error';
    if (n === 0) return '0';
    var abs = Math.abs(n);
    if (abs >= 1e15 || (abs < 1e-9 && abs > 0)) {
      return n.toExponential(8).replace(/\.?0+e/, 'e');
    }
    var rounded = Math.round(n * 1e10) / 1e10;
    if (Number.isInteger(rounded)) return String(rounded);
    var s = String(rounded);
    if (s.indexOf('e') !== -1) return s;
    if (s.length > MAX_DIGITS + 2) s = rounded.toPrecision(MAX_DIGITS).replace(/\.?0+$/, '');
    return s;
  }

  // Group the integer part with Indian-style separators? The exam calculator
  // prints plain digits, so this stays plain but adds thin grouping only for
  // readability of long results — off by default to match the real window.
  function group(s) { return s; }

  function engine() {
    var state = {
      display: '0',      // what the screen shows
      entry: '',         // digits typed since the last operator ('' = not typing)
      pending: null,     // { value, op } waiting for the next number
      lastOp: null,      // for repeat-equals
      lastRight: null,
      memory: 0,
      memorySet: false,
      error: false
    };
    var KEYS = null;

    function currentValue() {
      if (state.entry !== '') return parseFloat(state.entry);
      return parseFloat(state.display);
    }

    function setDisplay(v) {
      state.display = v;
      state.entry = '';
    }

    function apply(a, op, b) {
      switch (op) {
        case '+': return a + b;
        case '-': return a - b;
        case 'x': return a * b;
        case '/': return b === 0 ? NaN : a / b;
        default: return b;
      }
    }

    function collapse() {
      // Fold the pending operation into the display, left to right.
      if (state.pending && state.entry !== '') {
        var result = apply(state.pending.value, state.pending.op, currentValue());
        if (!isFinite(result)) { state.error = true; setDisplay('Error'); }
        else setDisplay(fmt(result));
        state.pending = null;
      } else if (state.entry !== '') {
        setDisplay(state.entry);
      }
      return parseFloat(state.display);
    }

    function press(key) {
      if (state.error && key !== 'AC' && key !== 'C' && key !== 'CE') {
        // Any key after an error clears it, as on the real device.
        state.error = false;
        setDisplay('0');
      }
      if (/^[0-9]$/.test(key)) {
        if (state.entry === '0') state.entry = key;
        else if (state.entry.replace(/[-.]/g, '').length < MAX_DIGITS) state.entry += key;
        else return;
        state.display = state.entry;
        return;
      }
      if (key === '.') {
        if (state.entry === '') state.entry = '0.';
        else if (state.entry.indexOf('.') === -1) state.entry += '.';
        state.display = state.entry;
        return;
      }
      if (key === 'AC' || key === 'C') {
        state.display = '0'; state.entry = ''; state.pending = null;
        state.lastOp = null; state.lastRight = null; state.error = false;
        if (key === 'AC') { state.memory = 0; state.memorySet = false; }
        return;
      }
      if (key === 'CE') {
        state.display = '0'; state.entry = ''; state.error = false;
        return;
      }
      if (key === 'back') {
        if (state.entry !== '') {
          state.entry = state.entry.slice(0, -1);
          state.display = state.entry === '' ? '0' : state.entry;
        }
        return;
      }
      if (key === '+/-') {
        if (state.entry !== '') {
          state.entry = state.entry.charAt(0) === '-' ? state.entry.slice(1) : '-' + state.entry;
          state.display = state.entry;
        } else {
          var v = currentValue();
          setDisplay(fmt(-v));
        }
        return;
      }
      if (key === 'sqrt') {
        var s = key === 'sqrt' ? (state.entry !== '' ? currentValue() : currentValue()) : 0;
        if (s < 0) { state.error = true; setDisplay('Error'); return; }
        setDisplay(fmt(Math.sqrt(s)));
        return;
      }
      if (key === '1/x') {
        var r = currentValue();
        if (r === 0) { state.error = true; setDisplay('Error'); return; }
        setDisplay(fmt(1 / r));
        return;
      }
      if (key === '%') {
        // Against the running total, matching the exam calculator:
        //   250 + 15 %  -> 287.5      200 x 20 %  -> 40
        var base = state.pending ? state.pending.value : currentValue();
        var pct = currentValue();
        var computed;
        if (state.pending && (state.pending.op === '+' || state.pending.op === '-')) {
          computed = base * pct / 100;
        } else if (state.pending && (state.pending.op === 'x' || state.pending.op === '/')) {
          computed = pct / 100;
        } else {
          computed = pct / 100;
        }
        if (state.pending && (state.pending.op === 'x' || state.pending.op === '/')) {
          // Keep the operator pending and replace the operand.
          state.display = fmt(computed);
          state.entry = String(computed);
        } else {
          setDisplay(fmt(computed));
          state.entry = String(computed);
        }
        return;
      }
      if (key === 'MS' || key === 'MR' || key === 'M+' || key === 'M-' || key === 'MC') {
        if (key === 'MC') {
          state.memory = 0; state.memorySet = false;
          return;
        }
        if (key === 'MS') {
          state.memory = currentValue(); state.memorySet = true;
          setDisplay(fmt(state.memory));
          return;
        }
        if (key === 'MR') {
          if (!state.memorySet) return;
          state.entry = String(state.memory);
          state.display = fmt(state.memory);
          return;
        }
        var mop = key === 'M+' ? '+' : '-';
        if (!state.memorySet) { state.memory = 0; state.memorySet = true; }
        state.memory = apply(state.memory, mop, currentValue());
        // The real memory keys do not disturb the display; neither does this.
        return;
      }
      if (key === '=') {
        if (state.pending) {
          var right = currentValue();
          var out = apply(state.pending.value, state.pending.op, right);
          state.lastOp = state.pending.op;
          state.lastRight = right;
          state.pending = null;
          if (!isFinite(out)) { state.error = true; setDisplay('Error'); return; }
          setDisplay(fmt(out));
          return;
        }
        if (state.lastOp !== null) {
          var again = apply(currentValue(), state.lastOp, state.lastRight);
          if (!isFinite(again)) { state.error = true; setDisplay('Error'); return; }
          setDisplay(fmt(again));
          return;
        }
        setDisplay(fmt(currentValue()));
        return;
      }
      if (key === '+' || key === '-' || key === 'x' || key === '/') {
        if (state.pending && state.entry !== '') {
          var folded = apply(state.pending.value, state.pending.op, currentValue());
          if (!isFinite(folded)) { state.error = true; setDisplay('Error'); state.pending = null; return; }
          setDisplay(fmt(folded));
        } else if (state.entry !== '') {
          setDisplay(state.entry);
        }
        state.pending = { value: parseFloat(state.display), op: key };
        state.entry = '';
        state.lastOp = null;
        return;
      }
    }

    return { state: state, press: press, fmt: fmt };
  }

  var LAYOUT = [
    { id: 'MC', label: 'MC', group: 'mem' },
    { id: 'MR', label: 'MR', group: 'mem' },
    { id: 'M+', label: 'M+', group: 'mem' },
    { id: 'M-', label: 'M-', group: 'mem' },
    { id: 'MS', label: 'MS', group: 'mem' },
    { id: 'CE', label: 'CE', group: 'clear' },
    { id: 'C', label: 'C', group: 'clear' },
    { id: 'AC', label: 'AC', group: 'clear' },
    { id: 'back', label: '\u232b', group: 'clear', aria: 'Backspace' },
    { id: '%', label: '%', group: 'op' },
    { id: 'sqrt', label: '\u221a', group: 'op', aria: 'Square root' },
    { id: '1/x', label: '1/x', group: 'op' },
    { id: '7', label: '7', group: 'digit' },
    { id: '8', label: '8', group: 'digit' },
    { id: '9', label: '9', group: 'digit' },
    { id: '/', label: '\u00f7', group: 'op', aria: 'Divide' },
    { id: '4', label: '4', group: 'digit' },
    { id: '5', label: '5', group: 'digit' },
    { id: '6', label: '6', group: 'digit' },
    { id: 'x', label: '\u00d7', group: 'op', aria: 'Multiply' },
    { id: '1', label: '1', group: 'digit' },
    { id: '2', label: '2', group: 'digit' },
    { id: '3', label: '3', group: 'digit' },
    { id: '-', label: '\u2212', group: 'op', aria: 'Subtract' },
    { id: '0', label: '0', group: 'digit' },
    { id: '.', label: '.', group: 'digit' },
    { id: '+/-', label: '+/\u2212', group: 'digit', aria: 'Change sign' },
    { id: '+', label: '+', group: 'op', aria: 'Add' },
    { id: '=', label: '=', group: 'eq', wide: true }
  ];

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined && text !== null) e.textContent = text;
    return e;
  }

  function mount(container, options) {
    options = options || {};
    var bus = options.bus || null;
    var eng = engine();
    var open = false;

    var panel = el('div', 'mx-calc');
    panel.setAttribute('role', 'dialog');
    panel.setAttribute('aria-label', 'Calculator');
    panel.setAttribute('aria-modal', 'false');

    var head = el('div', 'mx-calc-head');
    var title = el('span', 'mx-calc-title', 'Calculator');
    var memLamp = el('span', 'mx-calc-lamp', 'M');
    memLamp.title = 'A value is stored in memory';
    var closeBtn = el('button', 'mx-calc-close', '\u2715');
    closeBtn.type = 'button';
    closeBtn.setAttribute('aria-label', 'Close calculator');
    head.append(title, memLamp, closeBtn);

    var screen = el('div', 'mx-calc-screen');
    screen.setAttribute('role', 'status');
    screen.setAttribute('aria-live', 'polite');
    var memLine = el('span', 'mx-calc-memline', '');
    var out = el('span', 'mx-calc-out', '0');
    screen.append(memLine, out);

    var grid = el('div', 'mx-calc-keys');
    grid.setAttribute('role', 'group');
    grid.setAttribute('aria-label', 'Calculator keys');

    var buttons = {};
    LAYOUT.forEach(function (k) {
      var b = el('button', 'mx-calc-key mx-calc-' + k.group + (k.wide ? ' mx-calc-wide' : ''), k.label);
      b.type = 'button';
      b.dataset.key = k.id;
      b.setAttribute('aria-label', k.aria || k.label);
      b.addEventListener('click', function (ev) {
        ev.preventDefault();
        fire(k.id);
      });
      buttons[k.id] = b;
      grid.append(b);
    });

    panel.append(head, screen, grid);

    function refresh() {
      out.textContent = group(eng.state.display);
      out.classList.toggle('is-error', eng.state.display === 'Error');
      memLamp.classList.toggle('on', !!eng.state.memorySet);
      memLine.textContent = eng.state.memorySet ? 'M ' + fmt(eng.state.memory) : '';
      // Highlight the operator that is waiting, as the real window does.
      ['+', '-', 'x', '/'].forEach(function (op) {
        if (buttons[op]) buttons[op].classList.toggle('pending', !!eng.state.pending && eng.state.pending.op === op);
      });
    }

    function fire(key) {
      eng.press(key);
      refresh();
      if (bus && bus.emit) bus.emit('calc_key', { key: key });
    }

    closeBtn.addEventListener('click', function () {
      api.close();
      // Tell the runner so the toolbar button stops looking pressed. A custom
      // event keeps the calculator free of any knowledge of the exam shell.
      panel.dispatchEvent(new CustomEvent('mx-calc-close', { bubbles: true }));
    });

    // Keyboard support is deliberately NOT wired to the number pad: at the exam
    // centre the keyboard is disabled. The display is still readable by a
    // screen reader through the live region above.

    var api = {
      panel: panel,
      isOpen: function () { return open; },
      open: function () {
        open = true;
        panel.classList.add('is-open');
        panel.setAttribute('aria-hidden', 'false');
        if (bus && bus.emit) bus.emit('open_calculator', {});
        return api;
      },
      close: function () {
        open = false;
        panel.classList.remove('is-open');
        panel.setAttribute('aria-hidden', 'true');
        return api;
      },
      toggle: function () { return open ? api.close() : api.open(); },
      press: fire,
      value: function () { return eng.state.display; },
      clearMemory: function () { eng.state.memory = 0; eng.state.memorySet = false; refresh(); },
      reset: function () { fire('AC'); },
      destroy: function () { if (panel.parentNode) panel.parentNode.removeChild(panel); }
    };

    if (container) container.append(panel);
    panel.setAttribute('aria-hidden', 'true');
    refresh();
    return api;
  }

  return { mount: mount, format: fmt, LAYOUT: LAYOUT };
})();

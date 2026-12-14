/* Orbit — plain notation to LaTeX.
 *
 * The formula bank is authored in ordinary notation (a/b, √, x², ⁿCᵣ) because
 * that is what makes it readable in the source, searchable as text, and usable
 * as the context for the tutor. On screen it has to be set properly: a fraction
 * drawn with a real bar, a radical drawn with a real sign.
 *
 * So rather than hand-writing TeX for seven hundred lines — where one typo per
 * line is a rendering bug the reader sees — this converts the notation the bank
 * already uses, mechanically, and lets KaTeX do the typesetting. If a line
 * fails to convert or fails to parse, the caller falls back to the plain text,
 * so the worst case is a line that looks like it did before, never a blank or a
 * red error message.
 *
 * The rules below are deliberately narrow. They only match notation the bank
 * actually uses, and every one of them is asserted in tools/formula_tex_probe.js.
 */
(function () {
  'use strict';

  const root = window;

  // Superscript and subscript characters, mapped to their TeX forms.
  const SUP = {
    '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6',
    '⁷': '7', '⁸': '8', '⁹': '9', 'ⁿ': 'n', 'ᵏ': 'k', '⁺': '+', '⁻': '-',
    'ᵐ': 'm', 'ᵃ': 'a', 'ᵇ': 'b', 'ᶜ': 'c', 'ᵈ': 'd', 'ᵉ': 'e', 'ᶠ': 'f',
    'ᵍ': 'g', 'ʰ': 'h', 'ⁱ': 'i', 'ʲ': 'j', 'ᵒ': 'o', 'ᵖ': 'p', 'ʳ': 'r',
    'ˢ': 's', 'ᵗ': 't', 'ᵘ': 'u', 'ᵛ': 'v', 'ʷ': 'w', 'ˣ': 'x', 'ʸ': 'y',
  };
  const SUB = {
    '₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4', '₅': '5', '₆': '6',
    '₇': '7', '₈': '8', '₉': '9', 'ₙ': 'n', 'ᵣ': 'r', 'ᵢ': 'i', 'ⱼ': 'j',
    'ₖ': 'k', 'ₘ': 'm', 'ₚ': 'p', 'ₐ': 'a', 'ₓ': 'x', '₀': '0',
    // Bracketed subscripts: C₍ₙ₋ᵣ₎ is the bank's way of writing C(n − r).
    '₍': '(', '₎': ')', '₋': '-', '₊': '+',
  };

  const GREEK = {
    'π': '\\pi ', 'θ': '\\theta ', 'α': '\\alpha ', 'β': '\\beta ',
    'γ': '\\gamma ', 'δ': '\\delta ', 'Δ': '\\Delta ', 'λ': '\\lambda ',
    'μ': '\\mu ', 'σ': '\\sigma ', 'Σ': '\\Sigma ', 'φ': '\\varphi ',
    'ω': '\\omega ', '∞': '\\infty ',
  };

  const OPS = {
    '×': ' \\times ', '·': ' \\cdot ', '÷': ' \\div ', '−': '-', '–': '-',
    '≥': ' \\ge ', '≤': ' \\le ', '≠': ' \\ne ', '≈': ' \\approx ',
    '±': ' \\pm ', '⇒': ' \\Rightarrow ', '⇔': ' \\Leftrightarrow ',
    '→': ' \\to ', '…': ' \\ldots ', '°': '^{\\circ}',
    '∠': '\\angle ', '△': '\\triangle ', '∥': ' \\parallel ',
    '⊥': ' \\perp ', '∪': ' \\cup ', '∩': ' \\cap ', '∈': ' \\in ',
    /* Brackets used as a count rather than a binomial: the ceiling of d(N)/2
       is a common one, and an unconverted ⌈ would fall out of the maths face. */
    '⌈': '\\lceil ', '⌉': '\\rceil ', '⌊': '\\lfloor ', '⌋': '\\rfloor ',
    '∴': ' \\therefore ', '∵': ' \\because ',
    /* A prime is a mark on the preceding symbol, not a character: P(E′) has to
       be P(E)' or KaTeX leaves the raw U+2032 pinned to whatever font it finds,
       and A′ as A'. The em dash is prose punctuation that now lands inside
       \text{}, where an undeclared symbol is dropped from the line. */
    '′': "^{\\prime}", '″': "^{\\prime\\prime}",
    '—': '\\text{---}', '–': '--',
  };

  /* Split a string on a top-level separator, ignoring anything inside brackets.
     Needed so "a/(b + c) + d" is not cut at the wrong slash. */
  function splitTop(text, separator) {
    const parts = [];
    let depth = 0;
    let current = '';
    for (let i = 0; i < text.length; i += 1) {
      const ch = text[i];
      if ('([{'.includes(ch)) depth += 1;
      else if (')]}'.includes(ch)) depth -= 1;
      if (ch === separator && depth === 0) {
        parts.push(current);
        current = '';
        continue;
      }
      current += ch;
    }
    parts.push(current);
    return parts;
  }

  /* A numerator or denominator that needs braces: more than one token, or a
     bracketed group. "\frac{ab}{c + d}" is right; "\frac{abc}{d}" is also fine,
     so only the spaces and operators really force braces. */
  function group(text) {
    const t = text.trim();
    if (!t) return '';
    return '{' + t + '}';
  }

  /* Currencies and words stay upright rather than being set as variables. */
  function protectWords(text) {
    let out = text;
    out = out.replace(/₹\s?([0-9][0-9,]*(?:\.[0-9]+)?)/g, '\\text{₹}$1');
    out = out.replace(/([0-9])\s?₹/g, '$1\\text{ ₹}');
    out = out.replace(/([0-9])%/g, '$1\\%');
    out = out.replace(/½/g, '\\frac{1}{2}');
    out = out.replace(/¼/g, '\\frac{1}{4}');
    out = out.replace(/¾/g, '\\frac{3}{4}');
    out = out.replace(/⅓/g, '\\frac{1}{3}');
    out = out.replace(/⅔/g, '\\frac{2}{3}');
    out = out.replace(/⅛/g, '\\frac{1}{8}'); out = out.replace(/⅜/g, '\\frac{3}{8}');
    out = out.replace(/⅝/g, '\\frac{5}{8}'); out = out.replace(/⅞/g, '\\frac{7}{8}');
    out = out.replace(/⅙/g, '\\frac{1}{6}'); out = out.replace(/⅚/g, '\\frac{5}{6}');
    out = out.replace(/⅖/g, '\\frac{2}{5}'); out = out.replace(/⅗/g, '\\frac{3}{5}');
    out = out.replace(/⅘/g, '\\frac{4}{5}');
    out = out.replace(/∛/g, '\\sqrt[3]');
    out = out.replace(/\bper cent\b/g, '\\text{ per cent}');
    out = out.replace(/\bkm\/h\b/g, '\\text{km/h}');
    out = out.replace(/\bm\/s\b/g, '\\text{m/s}');
    return out;
  }

  /* One pass over the raw notation: unicode maths to commands. */
  function symbols(text) {
    let out = '';
    for (let i = 0; i < text.length; i += 1) {
      const ch = text[i];
      if (SUP[ch]) {
        let run = '';
        let j = i;
        while (j < text.length && SUP[text[j]]) { run += SUP[text[j]]; j += 1; }
        out += '^{' + run + '}';
        i = j - 1;
        continue;
      }
      if (SUB[ch]) {
        let run = '';
        let j = i;
        while (j < text.length && SUB[text[j]]) { run += SUB[text[j]]; j += 1; }
        // A bracket inside the run is kept, and the whole run is one subscript.
        out += '_{' + run.replace(/\(/g, '').replace(/\)/g, '') + '}';
        i = j - 1;
        continue;
      }
      if (GREEK[ch]) { out += GREEK[ch]; continue; }
      if (OPS[ch]) { out += OPS[ch]; continue; }
      out += ch;
    }
    return out;
  }

  /* log_a x — a bare subscript letter or digit after an underscore takes the
     brace that KaTeX wants, and a two-letter base takes both letters. */
  function subscripts(text) {
    return text.replace(/_([A-Za-z0-9])(?![A-Za-z0-9{])/g, '_{$1}');
  }

  /* a^(expr) and a^digit already read as TeX powers once the caret is braced. */
  function powers(text) {
    return text.replace(/\^\(([^()]*(?:\([^()]*\)[^()]*)*)\)/g, '^{$1}');
  }

  /* A bare symbol after a caret takes its own subscripts with it:
     p1^a1 has to become p_{1}^{a_{1}}, because ^{a}_{1} is a double
     subscript and KaTeX refuses it. Anything already braced is left alone. */
  function exponents(text) {
    return text.replace(/\^([A-Za-z0-9])((?:[_^]\{[^}]*\})*)/g, (m, base, tail) => '^{' + base + tail + '}');
  }

  /* Square roots: √(balanced) or √ followed by a single token. */
  function roots(text) {
    let out = text;
    for (let guard = 0; guard < 12; guard += 1) {
      const at = out.indexOf('√');
      if (at === -1) break;
      let end = at + 1;
      if (out[end] === '(' || out[end] === '[') {
        const open = out[end];
        const close = open === '(' ? ')' : ']';
        let depth = 0;
        let i = end;
        for (; i < out.length; i += 1) {
          if (out[i] === open) depth += 1;
          else if (out[i] === close) {
            depth -= 1;
            if (!depth) { i += 1; break; }
          }
        }
        const inner = out.slice(end + 1, i - 1);
        out = out.slice(0, at) + '\\sqrt{' + inner + '}' + out.slice(i);
      } else {
        // √3, √a, √2r — take the number, or one letter with any exponents.
        const m = /^[0-9]+(\.[0-9]+)?|^[A-Za-z](_[A-Za-z0-9]+|\^\{[^}]*\})*/.exec(out.slice(end));
        const tok = m ? m[0] : '';
        out = out.slice(0, at) + '\\sqrt{' + tok + '}' + out.slice(end + tok.length);
      }
    }
    return out;
  }

  /* n-choose-r and n-permute-r, which the bank writes as ⁿCᵣ / C(n, r). */
  function combinations(text) {
    let out = text;
    out = out.replace(/\^\{n\}C_\{r\}/g, '\\binom{n}{r}');
    out = out.replace(/\^\{([A-Za-z0-9]+)\}C_\{([A-Za-z0-9]+)\}/g, '\\binom{$1}{$2}');
    out = out.replace(/\^\{([A-Za-z0-9+]+)\}C_\{([^}]*)\}/g, '\\binom{$1}{$2}');
    out = out.replace(/\^\{([A-Za-z0-9]+)\}P_\{([A-Za-z0-9]+)\}/g, '{}^{$1}P_{$2}');
    out = out.replace(/\^\{([A-Za-z0-9]+)\}P_\{([A-Za-z0-9]+)\}/g, '{}^{$1}P_{$2}');
    out = out.replace(/([A-Za-z0-9])P_\{([A-Za-z0-9+ -]+)\}/g, '{}^{$1}P_{$2}');
    out = out.replace(/\bC\(([^,()]+),\s*([^()]+)\)/g, '\\binom{$1}{$2}');
    out = out.replace(/\bP\(([^,()]+),\s*([^()]+)\)/g, '{}^{$1}P_{$2}');
    return out;
  }

  /* log_a b, log₂ x, ln x. */
  function logs(text) {
    let out = text;
    out = out.replace(/\blog_\{([^}]+)\}/g, '\\log_{$1}');
    out = out.replace(/\blog([0-9])/g, '\\log_{$1}');
    out = out.replace(/\blog_([a-z])\s/g, '\\log_{$1} ');
    out = out.replace(/\bln\b/g, '\\ln');
    out = out.replace(/\bdet\b/g, '\\det');
    out = out.replace(/\bmax\b/g, '\\max');
    out = out.replace(/\bmin\b/g, '\\min');
    out = out.replace(/\bsin\b/g, '\\sin');
    out = out.replace(/\bcos\b/g, '\\cos');
    out = out.replace(/\btan\b/g, '\\tan');
    out = out.replace(/\bcot\b/g, '\\cot');
    out = out.replace(/\bsec\b/g, '\\sec');
    out = out.replace(/\bcosec\b/g, '\\csc');
    return out;
  }

  /* a/b to \frac.
     Conservative on purpose: only a compact token either side of a top-level
     slash is converted, so "rate R/2, periods 2T" is left alone rather than
     swallowed into a fraction with half a sentence in the denominator. Brackets
     count as one token, which is what makes ab/(a + b) work. */
  /* An operand of a slash. `\text{...}` counts as one: the prose pass runs
     before this one, so "((New − Old)/Old)" arrives with its words already
     wrapped, and a token rule that did not accept a text group would stop
     drawing the fraction — which is exactly what happened when the prose pass
     was widened. */
  const OPERAND = String.raw`(?:\\text{[^{}]+}|\([^()]*\)|[A-Za-z0-9.]+(?:\^\{[^}]*\}|_\{[^}]*\}|\^[0-9]|_[A-Za-z0-9])*)`;
  const LEFT_TOKEN = new RegExp('(' + OPERAND + ')$');
  const RIGHT_TOKEN = new RegExp('^(' + OPERAND + ')');

  function fractions(text) {
    let out = text;
    for (let guard = 0; guard < 40; guard += 1) {
      // The rightmost top-level slash is the innermost one, so converting there
      // first keeps every later index valid.
      let depth = 0;
      let at = -1;
      for (let i = 0; i < out.length; i += 1) {
        const ch = out[i];
        if ('([{'.includes(ch)) depth += 1;
        else if (')]}'.includes(ch)) depth -= 1;
        else if (ch === '/' && depth === 0) at = i;
      }
      if (at === -1) break;
      const left = out.slice(0, at);
      const right = out.slice(at + 1);
      const lm = LEFT_TOKEN.exec(left);
      const rm = RIGHT_TOKEN.exec(right);
      if (!lm || !rm) break;
      const num = lm[1];
      const den = rm[1];
      // A lone digit or letter is fine; anything with an operator is grouped.
      const numTex = fractions(num.startsWith('(') && num.endsWith(')') ? num.slice(1, -1) : num);
      const denTex = fractions(den.startsWith('(') && den.endsWith(')') ? den.slice(1, -1) : den);
      out = left.slice(0, left.length - num.length)
        + '\\frac{' + numTex + '}{' + denTex + '}'
        + right.slice(den.length);
    }
    // Then the same treatment inside every bracketed group, so (1 + R/100)
    // becomes a bracket containing a fraction rather than a stray slash.
    for (let guard = 0; guard < 20; guard += 1) {
      /* The group may hold one level of brackets of its own: ((New - Old)/Old)
         is as common as ((a + b)/c), and a pattern that forbade any bracket
         inside left both of them with a bare slash. */
      const m = /\(((?:[^()]|\([^()]*\))*\/[^()]*)\)/.exec(out);
      if (!m) break;
      out = out.slice(0, m.index) + '(' + fractions(m[1]) + ')' + out.slice(m.index + m[0].length);
    }
    return out;
  }

  /* Whole words the bank uses that must not be set in italic maths. */
  const KEEP = [
    'Area', 'Volume', 'Perimeter', 'Circumference', 'Diagonal', 'Side', 'Radius',
    'Height', 'Base', 'Profit', 'Loss', 'Discount', 'Interest', 'Amount', 'Sum',
    'Product', 'Roots', 'Slope', 'Line', 'Circle', 'Speed', 'Time', 'Distance',
    'Work', 'Rate', 'Average', 'Mean', 'Median', 'Mode', 'Range', 'Variance',
    'HCF', 'LCM', 'MOD', 'NPV', 'AP', 'GP', 'HP', 'AM', 'GM', 'HM', 'CI', 'SI',
    'SP', 'CP', 'MP', 'CI', 'TITA', 'or', 'and', 'if', 'then', 'for', 'each',
    'every', 'with', 'same', 'all', 'only', 'gives', 'leaves', 'is', 'are',
    'the', 'of', 'a', 'an', 'in', 'to', 'by', 'at', 'on', 'as',
  ];

  /* Everything the bank can carry that is really a sentence rather than an
     expression. Those are set as \text so they stay readable.

     TeX discards a literal space in maths mode, so ANY run of two or more plain
     words left outside \text{} is printed glued together. This used to protect
     runs of three words or more, which let the short ones through: "Increase by
     r% ⇒ multiply by …" was rendered "Increasebyr%⇒multiplyby", and 273 of the
     799 formula lines in the bank lost their spacing that way. Two words are
     enough to be damaged, so two is the threshold.

     The word "times" inside \times is the reason this cannot be a plain regex
     over the finished TeX: it would wrap the command itself. Commands and
     already-set \text groups are lifted out before the prose pass and put back
     afterwards, so only real prose is touched. */
  function sentences(text) {
    const saved = [];
    const stash = (m) => {
      saved.push(m);
      return '\u0001' + (saved.length - 1) + '\u0001';
    };
    // Existing \text{} groups first, so their contents are not re-wrapped.
    let work = text.replace(/\\text\{[^{}]*\}/g, stash);
    // Then every other command, by name.
    work = work.replace(/\\[A-Za-z]+/g, stash);
    /* Words are prose even on their own, because a single word left in maths
       mode loses the space in front of it: "Price × Consumption" printed as
       "Price×Consumption", and "(New − Old)/Old" as "(New−Old)/Old". A single
       letter is a variable and belongs in maths italics (r, n, x, a), so the
       rule protects runs of two or more letters — which is also what keeps
       "y" and "d" in a coordinate formula set as variables. */
    work = work.replace(/([A-Za-z][A-Za-z'’]+(?:\s+[A-Za-z][A-Za-z'’]+)*)/g,
      (m) => '\\text{' + m + '}');
    /* A digit may sit inside a word ("log_a", "x2") but must not be swallowed
       by the run above; \text{} of a digit is read as the digit in prose type,
       which is what a student expects in "Population after n years". */
    // Put the commands and text groups back.
    return work.replace(/\u0001(\d+)\u0001/g, (m, i) => saved[Number(i)]);
  }

  /* Is this line an expression or a sentence? A line carrying more than three
     ordinary words is prose that happens to contain a formula, and setting the
     whole thing in maths italics would look worse than the plain text. Those
     lines keep their plain text, which is also how the search index sees them. */
  function mathsLike(text) {
    const words = text.match(/[A-Za-z][A-Za-z'’]{2,}/g) || [];
    const ordinary = words.filter(w => KEEP.indexOf(w) === -1
      && !/^(sin|cos|tan|cot|sec|cosec|log|ln|det|max|min|lim|frac|sqrt|text)$/.test(w));
    /* A line that states an equation or an implication is worth typesetting
       even when it carries a sentence's worth of words, because sentences()
       sets every run of plain words upright inside the maths. A line without
       an equals sign gets the stricter ceiling, which keeps headings and
       asides in the site's own type. */
    const limit = /[=⇒→≡⇔<>≥≤]/.test(text) ? 6 : 3;
    return ordinary.length <= limit;
  }

  /* Split a line at the punctuation that separates one statement from another,
     keeping the separator with the text so nothing is lost on screen. */
  function segments(line) {
    const out = [];
    let current = '';
    let depth = 0;
    for (let i = 0; i < line.length; i += 1) {
      const ch = line[i];
      if ('([{'.includes(ch)) depth += 1;
      else if (')]}'.includes(ch)) depth -= 1;
      current += ch;
      if (depth === 0 && (ch === ';' || ch === ':')) {
        out.push(current);
        current = '';
      }
    }
    if (current) out.push(current);
    return out;
  }

  /* One segment to TeX, or null if it should stay as plain text. */
  function segmentTex(piece) {
    let text = piece.trim().replace(/[;:]\s*$/, '').trim();
    if (!text) return null;
    // A segment with no maths in it is a heading or a clause, not a formula.
    if (!/[=±×÷√^/²³⁴⁵⁶⁷⁸⁹<>≡⇔≥≤]/.test(text)) return null;
    // Rupee amounts are set in the site's own font, not in maths italics.
    if (text.indexOf('₹') !== -1) return null;
    if (!mathsLike(text)) return null;

    text = protectWords(text);
    text = symbols(text);
    text = powers(text);
    text = subscripts(text);
    text = exponents(text);
    text = roots(text);
    text = combinations(text);
    text = logs(text);
    text = text.replace(/\bmod\b/g, '\\bmod ');
    // Every per cent sign, not only the ones after a digit. An unescaped % is a
    // TeX comment, which silently deletes the rest of the line — the single
    // worst thing this converter could do.
    // protectWords has already escaped the per cent signs that follow a digit,
    // so this pass must skip those or it would write \\% — a TeX line break
    // followed by an escaped per cent — instead of \%.
    text = text.replace(/(^|[^\\])%/g, '$1\\%');
    // n!/[r!(n − r)!] — a factorial over a bracketed product.
    text = text.replace(/([A-Za-z0-9!]+)\s*\/\s*\[([^\]]+)\]/g, '\\frac{$1}{$2}');
    text = sentences(text);
    text = fractions(text);
    if (/\\frac\{\}|\{\}|\\text\{\}/.test(text)) return null;
    return text;
  }

  /* The entry point. Returns the line as a list of blocks, each either
     { math: true, tex } or { math: false, text }. A line with no maths at all
     comes back as a single text block, so the caller always has something to
     show and never has to special-case the failure. */
  function toBlocks(source) {
    if (!source) return [];
    const line = String(source);
    const pieces = segments(line);
    const blocks = [];
    pieces.forEach(piece => {
      const tex = segmentTex(piece);
      const trimmed = piece.trim();
      // Keep the separator that closed the previous statement, if any.
      const tail = /[;:]$/.test(trimmed) ? trimmed.slice(-1) : '';
      const body = tail ? trimmed.slice(0, -1).trim() : trimmed;
      if (tex) {
        blocks.push({ math: true, tex: segmentTex(body) || tex });
      } else {
        blocks.push({ math: false, text: (body || '').trim() });
      }
      if (tail) blocks.push({ math: false, text: tail });
    });
    return blocks.filter(b => (b.math ? b.tex : b.text));
  }

  function toTex(source) {
    const blocks = toBlocks(source);
    if (!blocks.some(b => b.math)) return { ok: false, tex: '' };
    return { ok: true, blocks };
  }

  root.ORBIT_TEX = { toTex, toBlocks, _internals: { segments, segmentTex, symbols, fractions } };
})();

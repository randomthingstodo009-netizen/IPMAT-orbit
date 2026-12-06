"""Convert the caret-and-sqrt shorthand in a paper module to what the site renders.

The site prints plain text: nothing is typeset, so `x^2` reaches the student as
three literal characters. Every existing question in the bank writes `x²` and
`√3` instead, and this script brings a new paper's text in line with that.

    python3 tools/pypapers/plainmath.py tools/pypapers/indore2026.py

It rewrites the file in place and prints the number of substitutions. Run it
before tools/pypapers/build.py, which refuses caret markup.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

SUP = str.maketrans("0123456789xn+-()iabk", "⁰¹²³⁴⁵⁶⁷⁸⁹ˣⁿ⁺⁻⁽⁾ⁱᵃᵇᵏ")


def superscript(expr: str) -> str:
    if all(c in "0123456789xn+-()iabk" for c in expr):
        return expr.translate(SUP)
    return None


def fix_powers(text: str) -> str:
    # a^{n} or a^n or a^(n-1): only simple exponents become superscripts.
    out = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch != "^":
            out.append(ch)
            i += 1
            continue
        rest = text[i + 1:]
        m = re.match(r"\{([^{}]*)\}", rest)
        if m:
            expr, span = m.group(1), m.end()
        else:
            m2 = re.match(r"\(([^()]*)\)", rest)
            if m2:
                expr, span = m2.group(1), m2.end()
            else:
                m3 = re.match(r"-?\w+", rest)
                if not m3:
                    out.append(ch)
                    i += 1
                    continue
                expr, span = m3.group(0), m3.end()
        sup = superscript(expr)
        if sup is None:
            out.append(ch)
            i += 1
            continue
        out.append(sup)
        i += 1 + span
    return "".join(out)


def fix_sqrt(text: str) -> str:
    """sqrt(x) -> √x, and sqrt(a + b) keeps its brackets: √(a + b)."""
    out = []
    i = 0
    while True:
        j = text.find("sqrt(", i)
        if j < 0:
            out.append(text[i:])
            break
        out.append(text[i:j])
        depth, k = 0, j + 4
        while k < len(text):
            if text[k] == "(":
                depth += 1
            elif text[k] == ")":
                depth -= 1
                if depth == 0:
                    break
            k += 1
        inner = text[j + 5:k]
        simple = re.fullmatch(r"[\w.²³⁴⁵⁶⁷⁸⁹]+", inner or "")
        out.append("√" + (inner if simple else "(" + inner + ")"))
        i = k + 1
    return "".join(out)


def main():
    path = Path(sys.argv[1])
    src = path.read_text(encoding="utf-8")
    before = src
    src = fix_powers(src)
    src = fix_sqrt(src)
    path.write_text(src, encoding="utf-8")
    changed = sum(1 for a, b in zip(before.splitlines(), src.splitlines()) if a != b)
    print(f"{path}: {changed} line(s) rewritten")
    if "^" in src:
        print("warning: a caret survived:", [l for l in src.splitlines() if "^" in l][:3])


if __name__ == "__main__":
    main()

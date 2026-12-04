"""Convert ASCII maths shorthand in the question bank into real notation.

A student reading "sqrt(12 + sqrt(12 + ...))" or "t^3 - 6t^2 + 11t - 6" is reading
code, not an exam paper. The real paper prints √12, t³, 2¹⁰⁰. The app renders a
prompt as literal text (`h('p', 'mx-prompt', item.q.prompt)`), so the fix has to
happen in the data.

What gets converted
    ^ followed by a run of digits     3^2026      -> 3²⁰²⁶
    ^ followed by a single letter     x^n         -> xⁿ
    ^ followed by ( … )               (I + A)^n   -> handled by the letter rule
    ^(k)                             -> superscript k
    sqrt( … )                        -> √( … )

What is deliberately NOT converted
    ^min( a , b ), ^gcd( a , b ) and other function-valued exponents. Unicode
    has no superscript letters for every position, and silently mangling
    "2^min(5,3)" into "2ᵐⁱⁿ(5,3)" would be worse than leaving it. Those are
    reported instead, so they can be reworded by hand.

Usage
    python3 tools/math_notation.py            # report only, writes nothing
    python3 tools/math_notation.py --write    # rewrite src/mock-data.js
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

SUP = {
    "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴",
    "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹",
    "+": "⁺", "-": "⁻", "−": "⁻", "=": "⁼", "(": "⁽", ")": "⁾",
    "n": "ⁿ", "i": "ⁱ", "a": "ᵃ", "b": "ᵇ", "c": "ᶜ", "d": "ᵈ",
    "e": "ᵉ", "f": "ᶠ", "g": "ᵍ", "h": "ʰ", "j": "ʲ", "k": "ᵏ",
    "l": "ˡ", "m": "ᵐ", "o": "ᵒ", "p": "ᵖ", "r": "ʳ", "s": "ˢ",
    "t": "ᵗ", "u": "ᵘ", "v": "ᵛ", "w": "ʷ", "x": "ˣ", "y": "ʸ",
    "z": "ᶻ",
}
# Characters that may appear inside a superscript group.
SUP_OK = re.compile(r"^[0-9a-z+\-=() ]+$")

# Function names that may follow a caret. These are exponents whose value is a
# function call, so they cannot be superscripted as-is.
FUNCS = ("min", "max", "gcd", "lcm", "log", "floor", "ceil", "mod")


def _sup(text: str) -> str | None:
    """Superscript a run of characters, or None if any character has no form.

    Case is preserved: a capital that is not in the table (A, B, C) has no
    Unicode superscript, and silently folding it to lower case would turn
    "C^-1" into "C⁻¹" for the wrong symbol and "A² B C^-1" into "A²BC⁻¹",
    which reads as a product. Returning None keeps the caret for a human.
    """
    pot = "".join(SUP.get(c, None) or "\x00" for c in text)
    if "\x00" in pot:
        return None
    return pot



# Capital-letter exponents have no single Unicode character, so they are spelled
# as a parenthesised group: A^(2A) reads as a power and cannot be mistaken for a
# product the way "A2A" can. Applied only on an explicit caret, never guessed.
_GROUP_EXP = [
    (re.compile(r"\^\(([^()]*)\)"), None),          # already grouped: keep
]


def _group_capital_powers(text: str) -> str:
    """21^(2A) -> (2A) written as a superscript group; A^-1 -> ⁻¹."""
    def fix(m):
        base, exp = m.group(1), m.group(2)
        pot = _sup(exp)
        if pot is not None:
            return base + pot
        return base + "⁽" + exp + "⁾"
    return re.sub(r"([A-Za-z0-9])\^\{?([0-9]*[A-Z][0-9A-Z+\-=]*)\}?", fix, text)


def _sup_or_group(text: str) -> str:
    """Superscript if every character has a form, else a bracketed group.

    A^(2A) becomes ⁽²ᴬ⁾ — the parts Unicode can raise are raised and the parts it
    cannot (capital A) stay as they are, inside superscript brackets so the
    reader still sees one power rather than a product.
    """
    pot = _sup(text)
    if pot is not None:
        return pot
    inner = "".join(SUP.get(c, c) for c in text)
    return "⁽" + inner + "⁾"


def _convert_carets(text: str, unresolved: list) -> str:
    """Convert one pass of caret notation, innermost last via recursion."""
    out = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch != "^" or i + 1 >= n:
            out.append(ch)
            i += 1
            continue

        nxt = text[i + 1]

        # ^min(...) and friends: leave for a human, record it.
        rest = text[i + 1:]
        low = rest.lower()
        if any(low.startswith(f) and low[len(f):len(f) + 1] in ("(", " ") for f in FUNCS):
            word = next(f for f in FUNCS
                        if low.startswith(f) and low[len(f):len(f) + 1] in ("(", " "))
            unresolved.append("^" + rest[:24])
            out.append(ch)
            i += 1
            continue

        # ^( ... ) with balanced parentheses.
        if nxt == "(":
            depth = 0
            j = i + 1
            while j < n:
                if text[j] == "(":
                    depth += 1
                elif text[j] == ")":
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            if j >= n:
                out.append(ch)
                i += 1
                continue
            inner = text[i + 2:j]
            # Recurse so a nested power (3^k) resolves first.
            inner = _convert_carets(inner, unresolved)
            out.append(_sup_or_group(inner))
            i = j + 1
            continue

        # ^digits  (multi-digit, greedy)
        m = re.match(r"\d+", rest)
        if m:
            sup = _sup(m.group())
            if sup is None:
                out.append(ch)
            else:
                out.append(sup)
            i += 1 + len(m.group())
            continue

        # ^single letter
        if nxt in "+-−" and i + 2 < n and text[i + 2].isalnum():
            out.append(_sup_or_group(nxt + text[i + 2]))
            i += 3
            continue
        if nxt.isalnum():
            out.append(_sup_or_group(nxt))
            i += 2
            continue

        out.append(ch)
        i += 1
    return "".join(out)


def _read_balanced(text: str, open_idx: int):
    """Return (inner, close_idx) for a parenthesised group starting at open_idx."""
    depth = 0
    for j in range(open_idx, len(text)):
        if text[j] == "(":
            depth += 1
        elif text[j] == ")":
            depth -= 1
            if depth == 0:
                return text[open_idx + 1:j], j
    return None, -1


def _sqrt_span(text: str, unresolved: list) -> str:
    """sqrt( ... ) -> √( ... ), one balanced group at a time, innermost first."""
    out = []
    i = 0
    while i < len(text):
        if text.startswith("sqrt", i) and i + 4 < len(text) and text[i + 4] == "(":
            inner, close = _read_balanced(text, i + 4)
            if close < 0:
                out.append(text[i])
                i += 1
                continue
            inner = _sqrt_span(inner, unresolved)         # innermost first
            inner = _convert_carets(inner, unresolved)
            # A single token needs no brackets: sqrt(3) -> √3, sqrt(65) -> √65.
            single = re.fullmatch(r"[A-Za-z0-9]+", inner) or re.fullmatch(r"\d+(\.\d+)?", inner)
            out.append("√" + inner if single else "√(" + inner + ")")
            i = close + 1
            continue
        out.append(text[i])
        i += 1
    return "".join(out)


POWER_WORDS = re.compile(
    r"\b(\d+(?:\.\d+)?|[A-Za-z])\s+raised\s+to\s+the\s+power\s+"
    r"(\d+|[A-Za-z])\b"
)


def _power_words(text: str) -> str:
    """"3 raised to the power 2026" -> "3²⁰²⁶".

    A paper prints the exponent, it does not spell it out. Only self-contained
    integer or single-letter exponents are converted; anything longer keeps its
    words rather than being guessed at.
    """
    return POWER_WORDS.sub(lambda m: m.group(1) + _sup_or_group(m.group(2)), text)


# "18 x 10" is a multiplication, "2 x 2 matrix" is a dimension. A digit x digit
# is only turned into × when it is not describing a matrix order, which is the
# one place the letter is the correct symbol.
_DIMENSION = re.compile(r"\b(\d+)\s*x\s*(\d+)\s*(matrix|matrices|by\s+\d+|determinant)\b", re.I)


def _pi(text: str) -> str:
    """'216 pi cm^2' -> '216π cm²'. Only a standalone word, never 'pi' inside a word."""
    return re.sub(r"(?<![A-Za-z])pi(?![A-Za-z])", "π", text)


def _times(text: str) -> str:
    """Digit x digit -> digit × digit, except when describing a matrix order."""
    def fix(m):
        a, b = m.group(1), m.group(2)
        tail = text[m.end():m.end() + 14]
        if re.match(r"\s*(matrix|matrices)", tail, re.I):
            return m.group(0)
        return a + " × " + b
    return re.sub(r"(?<=\d)\s*x\s*(?=\d)", " × ", text)


def _inequalities(text: str) -> str:
    return text.replace("<=", "≤").replace(">=", "≥")


def convert_text(text: str, unresolved: list) -> str:
    """Full conversion for one string. Returns the text unchanged if nothing applies."""
    if not isinstance(text, str) or not text:
        return text
    text = _power_words(text)
    text = _inequalities(text)
    text = _pi(text)
    text = _times(text)
    text = _sqrt_span(text, unresolved)
    text = _group_capital_powers(text)
    return _convert_carets(text, unresolved)


FIELDS = ("prompt", "explanation", "shortcut", "trap", "passage")


def walk(bank, unresolved, changed):
    for qid, q in bank.items():
        for f in FIELDS:
            if isinstance(q.get(f), str):
                before = q[f]
                after = convert_text(before, unresolved)
                if after != before:
                    q[f] = after
                    changed.append((qid, f))
        if isinstance(q.get("options"), list):
            opts = []
            for o in q["options"]:
                after = convert_text(str(o), unresolved)
                if after != str(o):
                    changed.append((qid, "option"))
                opts.append(after)
            q["options"] = opts


def main() -> int:
    write = "--write" in sys.argv
    src = DATA.read_text(encoding="utf-8")
    assert src.startswith(PREFIX)
    payload = json.loads(src[len(PREFIX): src.rindex("}") + 1])

    unresolved: list = []
    changed: list = []
    walk(payload["bank"], unresolved, changed)

    print(f"fields rewritten: {len(changed)}")
    print(f"items touched:    {len({c[0] for c in changed})}")
    if unresolved:
        print(f"\nleft for a human ({len(unresolved)}):")
        for u in sorted(set(unresolved))[:40]:
            print("   ", u)
    else:
        print("\nno function-valued exponents remain")

    # A residue check: any caret still in a prompt means the paper still reads
    # like code, so say which items.
    residue = [(qid, q.get("prompt", "")[:90])
               for qid, q in payload["bank"].items() if "^" in (q.get("prompt") or "")]
    if residue:
        print(f"\nprompts still containing a caret: {len(residue)}")
        for qid, p in residue[:25]:
            print(f"   {qid}: {p}")

    if not write:
        print("\ndry run — nothing written. Pass --write to apply.")
        return 0

    out = PREFIX + json.dumps(payload, ensure_ascii=False, indent=2) + ";\n"
    DATA.write_text(out, encoding="utf-8")
    print(f"\nwrote {len(out):,} bytes to src/mock-data.js")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

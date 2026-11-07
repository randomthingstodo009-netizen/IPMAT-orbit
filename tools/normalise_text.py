"""Normalises the typography of prompts and options in src/mock-data.js.

Only presentational defects are touched — the mathematics is unchanged:

  "4x + (5)y = 13"      -> "4x + 5y = 13"
  "3x + (-2)y = 27"     -> "3x - 2y = 27"
  "x² − 4x + -45 < 0"   -> "x² − 4x − 45 < 0"
  "x + (16 / x)"        -> "x + 16/x"

Run with --dry-run first; it prints every before/after pair it would write.
"""
from __future__ import annotations

import argparse
import json
import re

DATA_PATH = "src/mock-data.js"
MINUS = "\u2212"

# "(-2)"-style parenthesised signs, only when followed by a variable or digit
PAREN_SIGN = re.compile(r"([+%s-])\s*\(\s*([%s-])\s*(\d+(?:\.\d+)?)\s*\)\s*([a-zA-Z])" % (MINUS, MINUS))
# "(5)y" -> "5y", but only inside an expression — a leading "(1)" or "(2)" is a
# statement label in data-sufficiency questions and must be preserved.
PAREN_NUM_VAR = re.compile(r"(?<=[+−=<>=] )\(\s*(\d+(?:\.\d+)?)\s*\)\s*([a-zA-Z])")
# "+ -45" -> "- 45" (a plus immediately followed by a signed number)
PLUS_MINUS = re.compile(r"\+\s*([%s-])\s*(\d)" % MINUS)
# "(16 / x)" -> "16/x"
PAREN_FRACTION = re.compile(r"(?<![a-zA-Z])\(\s*(\d+(?:\.\d+)?)\s*/\s*([a-zA-Z])\s*\)")
# collapse the spaces the substitutions leave behind
SPACES = re.compile(r"(?<=[^\s\n])[ \t]{2,}(?=[^\s\n])")


def normalise(text: str) -> str:
    if not text:
        return text
    before = text

    def paren_sign(m):
        lead, sign, num, var = m.groups()
        sign = "-" if sign in ("-", MINUS) else "+"
        lead = "-" if lead in ("-", MINUS) else lead
        if lead == "+" and sign == "-":
            return f"- {num}{var}"
        if lead == "+":
            return f"+ {num}{var}"
        return f"{lead} {num}{var}" if lead in "+-" else f"{sign} {num}{var}"

    text = PAREN_SIGN.sub(paren_sign, text)
    text = PAREN_NUM_VAR.sub(lambda m: f"{m.group(1)}{m.group(2)}", text)
    text = PLUS_MINUS.sub(lambda m: MINUS + " " + m.group(2), text)
    text = PAREN_FRACTION.sub(lambda m: f"{m.group(1)}/{m.group(2)}", text)
    text = text.replace("+ " + MINUS, MINUS + " ").replace("+ -", "- ")
    # "− -4x" (a minus sign followed by a negative coefficient) reads as subtraction
    text = re.sub(r"%s\s*%s\s*(\d)" % (MINUS, MINUS), MINUS + " " + r"\1", text)
    text = re.sub(r"%s\s*-\s*(\d)" % MINUS, MINUS + " " + r"\1", text)
    text = SPACES.sub(" ", text)
    return text if text != before else before


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    src = open(DATA_PATH, encoding="utf-8").read()
    payload = json.loads(src[src.index("{"): src.rindex("}") + 1])
    bank = payload["bank"]

    changed = 0
    for qid, q in bank.items():
        for field in ("prompt", "passage"):
            old = q.get(field)
            if not old:
                continue
            new = normalise(old)
            if new != old:
                changed += 1
                if args.dry_run:
                    print(f"{qid} [{field}]\n  - {old[:160]}\n  + {new[:160]}")
                q[field] = new
        opts = q.get("options") or []
        new_opts = [normalise(o) for o in opts]
        if new_opts != opts:
            changed += 1
            q["options"] = new_opts

    print(f"{changed} fields normalised")
    if args.dry_run:
        return
    head = src[: src.index("{")]
    tail = src[src.rindex("}") + 1:]
    open(DATA_PATH, "w", encoding="utf-8").write(
        head + json.dumps(payload, ensure_ascii=False, indent=2) + tail
    )
    print(f"wrote {DATA_PATH}")


if __name__ == "__main__":
    main()

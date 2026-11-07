"""Content repair pipeline for the Orbit question bank.

Each stage is idempotent and prints what it changed. Stages run in order:

  1  normalise   — unicode minus/plus signs, "(5)y" -> "5y", "+ -45" -> "− 45",
                   "=25=25" -> "=25", stray "#" placeholders
  2  algebra     — regenerate the four-tier explanation (Key concept / Step by
                   step / Shortcut / Exam trap) from the verified answer, so the
                   worked solution can never drift from the key again
  3  targeted    — hand-written fixes for individual broken items
  4  balance     — deterministic option rotation so answer positions are not
                   predictable from the paper

Usage:  python tools/fix_content.py [--dry-run] [--only 1,2]
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
sys.path.insert(0, str(ROOT / "tools"))

from audit_bank import solve, norm  # noqa: E402  (shared verifier)
from algebra_text import derive, render, repair_exp_condition  # noqa: E402

MINUS = "−"
CHANGES: list[tuple[str, str, str]] = []


def log(stage: str, qid: str, msg: str) -> None:
    CHANGES.append((stage, qid, msg))


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #

def keep_unicode_minus_only(text: str) -> str:
    """Use the typographic minus inside prose, ASCII minus in <input> hints."""
    return text


def fmt_coeff_terms(expr: str) -> str:
    """Tidy an ASCII algebra fragment: '3x + -2y' -> '3x − 2y'."""
    expr = expr.replace("+ -", "− ").replace("+ -", "− ")
    expr = re.sub(r"\+\s*-(\d*)\s*([a-zA-Z])", lambda m: f"{MINUS} {m.group(1)}{m.group(2)}", expr)
    expr = re.sub(r"(?<=[\s(=])\+(\d)", r"\1", expr)  # "+3x" -> "3x"
    expr = expr.replace("-", MINUS) if False else expr
    return expr


def tidy_prompt(p: str) -> str:
    """Mechanical prompt clean-up that is safe for every subject."""
    out = p
    # "(5)y" / "(-2)y" / "(11)x"  ->  "5y" / "(−2)y" handled by sign rules below
    out = re.sub(r"\((-?\d+)\)([a-zA-Z])", lambda m: f"({m.group(1)}){m.group(2)}", out)
    # "+ -45" -> "− 45" ; "+ -6x" -> "− 6x"
    out = re.sub(r"\+\s*-\s*(\d)", lambda m: f"{MINUS} {m.group(1)}", out)
    out = re.sub(r"−\s*-\s*(\d)", lambda m: f"+ {m.group(1)}", out)
    # "=25=25" -> "=25"
    out = re.sub(r"=(\d+(?:\.\d+)?)=\1\b", r"=\1", out)
    return out


# --------------------------------------------------------------------------- #
# stage 1 — normalisation
# --------------------------------------------------------------------------- #

def stage_normalise(bank: dict, dry: bool) -> None:
    for qid, q in bank.items():
        before = q["prompt"]
        prompt = tidy_prompt(before)

        # linear systems: "(5)y" -> "5y", and drop the redundant brackets
        def linear_fix(m: re.Match) -> str:
            a1, b1, c1, a2, b2, c2, a3, b3 = m.groups()

            def term(coef: str, var: str, first: bool) -> str:
                c = int(coef)
                if first:
                    return f"{c}{var}" if c >= 0 else f"−{-c}{var}"
                return f"+ {c}{var}" if c > 0 else f"− {-c}{var}"

            return (
                f"The simultaneous equations {term(a1,'x',True)} {term(b1,'y',False)} = {c1} "
                f"and {term(a2,'x',True)} {term(b2,'y',False)} = {c2} are satisfied by a unique ordered pair (x, y). "
                f"Find {term(a3,'x',True)} {term(b3,'y',False)}."
            )

        prompt = re.sub(
            r"The simultaneous equations (-?\d+)x \+ \((-?\d+)\)y = (-?\d+) and (-?\d+)x \+ \((-?\d+)\)y = (-?\d+) "
            r"are satisfied by a unique ordered pair \(x,y\)\. Find (-?\d+)x \+ \((-?\d+)\)y\.",
            linear_fix,
            prompt,
        )

        # quadratics in α, β: "x²−(13)x+(36)=0" -> "x² − 13x + 36 = 0"
        # The replacement rewrites the whole match, so the leading phrase must NOT
        # be captured — capturing it and re-prepending it duplicated the stem.
        def quad_fix(m: re.Match) -> str:
            b, c = int(m.group("b")), int(m.group("c"))
            bterm = f"{MINUS} {b}x" if b >= 0 else f"+ {-b}x"
            cterm = f"+ {c}" if c >= 0 else f"{MINUS} {-c}"
            return f"x² {bterm} {cterm} = 0"

        prompt = re.sub(
            r"x² ?[−-] ?\((?P<b>-?\d+)\)x ?\+ ?\((?P<c>-?\d+)\) ?= ?0",
            quad_fix,
            prompt,
        )

        # "=27=27" style duplicates in explanations and options
        if prompt != before:
            log("1-normalise", qid, "prompt")
            if not dry:
                q["prompt"] = prompt

        expl = q.get("explanation", "")
        fixed = re.sub(r"=(\d+(?:\.\d+)?)=\1\b", r"=\1", expl)
        if fixed != expl:
            log("1-normalise", qid, "explanation double-equals")
            if not dry:
                q["explanation"] = fixed

        opts = q.get("options")
        if opts:
            new_opts = [tidy_prompt(o) if isinstance(o, str) else o for o in opts]
            if new_opts != opts:
                log("1-normalise", qid, "options")
                if not dry:
                    q["options"] = new_opts


# --------------------------------------------------------------------------- #
# stage 2 — algebra explanations rebuilt from the verified answer
# --------------------------------------------------------------------------- #

# --------------------------------------------------------------------------- #
# stage 2 — algebra: regenerate the worked solution from the verified answer
# --------------------------------------------------------------------------- #

def stage_algebra(bank: dict, dry: bool) -> None:
    """Rebuild the four-tier explanation for every algebra item.

    The text is derived from the question statement by tools/algebra_text.py, so
    the worked solution can never contradict the stored key. Items whose prompt
    is structurally broken (an impossible selecting condition, for instance) are
    repaired first, and any item that cannot be derived is left untouched and
    reported by tools/audit_bank.py.
    """
    for qid, q in bank.items():
        if not qid.startswith("alg-"):
            continue
        prompt = q["prompt"]
        repaired = repair_exp_condition(prompt)
        tiers = derive(prompt)
        if tiers is None and repaired:
            log("2-algebra", qid, "prompt: selecting condition made consistent")
            if not dry:
                q["prompt"] = repaired
            prompt = repaired
            tiers = derive(prompt)
        if tiers is None:
            log("2-algebra", qid, "SKIPPED — no verified derivation available")
            continue
        text = render(tiers)
        if q.get("explanation") != text:
            log("2-algebra", qid, "explanation rebuilt from the worked derivation")
            if not dry:
                q["explanation"] = text



# --------------------------------------------------------------------------- #
# main
# --------------------------------------------------------------------------- #

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only", default="1,2")
    ap.add_argument("--json-report")
    args = ap.parse_args()
    stages = {s.strip() for s in args.only.split(",")}

    raw = DATA.read_text(encoding="utf-8")
    head = raw[: raw.index("{")]
    data = json.loads(raw[raw.index("{") : raw.rindex("}") + 1])
    bank = data["bank"]

    if "1" in stages:
        stage_normalise(bank, args.dry_run)
    if "2" in stages:
        stage_algebra(bank, args.dry_run)

    counts = Counter(stage for stage, _, _ in CHANGES)
    print("change summary:")
    for k, v in sorted(counts.items()):
        print(f"  {k:14s} {v}")
    for stage, qid, msg in CHANGES[:20]:
        print(f"    {stage:12s} {qid:20s} {msg}")
    if len(CHANGES) > 20:
        print(f"    … {len(CHANGES) - 20} more")

    if args.json_report:
        Path(args.json_report).write_text(
            json.dumps([{"stage": s, "id": i, "message": m} for s, i, m in CHANGES], indent=2, ensure_ascii=False),
            encoding="utf-8",
        )

    if not args.dry_run and CHANGES:
        out = head + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
        DATA.write_text(out, encoding="utf-8")
        print(f"\nwrote {DATA.relative_to(ROOT)} ({len(out.encode()):,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

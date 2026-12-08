"""Independent verifier for the rewritten practice sets.

Two different jobs, and the second one is the one that matters.

Structural checks catch the mechanical mistakes: a set of 30 that comes back as
29, four options where the fourth repeats the first, a short-answer in the MCQ
block, a missing tier in an explanation.

Arithmetic checks catch the mistakes that actually ship. Every short-answer
stem is parsed back out of its own prompt text and the answer is re-derived
from scratch, by code that shares nothing with the module under test. This is
what found the bug in `lin_part1.py`: a prompt saying "sum 9, sum of squares
53" carrying the answer 7 when the difference is 5. A builder that computes its
own answers will still be wrong whenever the *prompt* and the *computation*
disagree about what was asked, and only a re-read of the prompt notices that.

Usage:
    python3 tools/practice_rewrite/verify.py            # every module
    python3 tools/practice_rewrite/verify.py quad       # one module
"""
from __future__ import annotations

import importlib
import math
import re
import sys
from fractions import Fraction

HERE = __file__.rsplit("/", 1)[0]
if HERE not in sys.path:
    sys.path.insert(0, HERE)

TIERS = ("Key Concept:", "Step-by-Step Solution:", "Shortcut:", "Exam Trap:")

# Modules that expose mock01()/mock02(). Grep this line to see what is done.
MODULES = ["lin_part1", "quad", "ineq", "log", "seq", "fun", "drills", "master",
           "geo_tri", "geo_cir", "geo_poly", "geo_coord", "geo_m2", "geo_m3", "geo_trig", "geo_master"]

failures: list[str] = []


def fail(where: str, msg: str) -> None:
    failures.append(f"{where}: {msg}")


# --------------------------------------------------------------------------- #
# structural
# --------------------------------------------------------------------------- #
def check_structure(name: str, items: list[dict], want_items: int = 30,
                    want_sa: int = 5) -> None:
    if len(items) != want_items:
        fail(name, f"has {len(items)} items, want {want_items}")
    ids = [i["id"] for i in items]
    if len(set(ids)) != len(ids):
        dupes = sorted({x for x in ids if ids.count(x) > 1})
        fail(name, f"duplicate ids {dupes}")
    sa = [i for i in items if i["qtype"] == "sa"]
    if len(sa) != want_sa:
        fail(name, f"has {len(sa)} short answers, want {want_sa}")

    for it in items:
        qid = it["id"]
        for field in ("topic", "prompt", "section", "difficulty"):
            if not it.get(field):
                fail(qid, f"missing {field}")
        if it["qtype"] == "mcq":
            opts = it["options"]
            if len(opts) != 4:
                fail(qid, f"has {len(opts)} options")
            if len({str(o).strip() for o in opts}) != len(opts):
                fail(qid, f"repeated option in {opts}")
            ans = it["answer"]
            if not isinstance(ans, int) or not 0 <= ans < len(opts):
                fail(qid, f"answer index {ans!r} out of range")
            if "answerText" in it:
                fail(qid, "mcq carries answerText")
        else:
            if "options" in it or "answer" in it:
                fail(qid, "short answer carries options/answer index")
            if not str(it.get("answerText", "")).strip():
                fail(qid, "short answer has no answerText")

        expl = it.get("explanation", "")
        for tier in TIERS:
            if tier not in expl:
                fail(qid, f"explanation missing {tier}")
        # A short answer must not promise a choice, and an mcq must not answer
        # in prose that contradicts its key.
        if it["qtype"] == "mcq" and re.search(r"option index", expl, re.I):
            fail(qid, "explanation refers to an option index instead of the value")


# --------------------------------------------------------------------------- #
# arithmetic: re-derive every short answer from its prompt
# --------------------------------------------------------------------------- #
def num(text: str) -> float:
    return float(text)


def close(got, want) -> bool:
    try:
        return abs(float(got) - float(want)) < 1e-9
    except (TypeError, ValueError):
        return str(got).strip() == str(want).strip()


# The per-topic hand-written re-derivations that used to live here have been
# replaced by solver.py, which re-reads every printed stem - short answer and
# multiple choice alike - and is shared with the build gate. Keeping a second,
# partial copy here only created two places for a rule to go missing: the
# inequalities paper failed this check purely because the copy had not been
# taught its shapes, while the solver had.


def check_solver(name: str, items: list[dict]) -> None:
    """Re-solve every printed stem, ignoring the builder's escape hatch.

    kit._validate already refuses a bad key at build time, but PRACTICE_SKIP_SOLVER
    can be set during authoring, so this pass is the one that always runs.
    """
    import solver
    for it in items:
        qid = it["id"]
        try:
            truth = solver.resolve(it["prompt"])
        except solver.Unknown:
            fail(qid, f"no solver rule for stem: {it['prompt'][:90]}")
            continue
        if truth is None:
            fail(qid, f"stem is degenerate (no unique answer): {it['prompt'][:90]}")
            continue
        printed = it["answerText"] if it["qtype"] == "sa" else it["options"][it["answer"]]
        if not solver.matches(printed, truth):
            fail(qid, f"key {printed!r} but the stem gives {truth!r}")
        if it["qtype"] == "mcq":
            for i, opt in enumerate(it["options"]):
                if i != it["answer"] and solver.matches(opt, truth):
                    fail(qid, f"distractor {opt!r} also equals the true answer {truth!r}")


def shape(prompt: str) -> str:
    """A stem signature: digits collapsed, so 'x^2 - 7x' and 'x^2 - 9x' match."""
    return re.sub(r"\d+", "#", prompt)


def check_shapes(name: str, items: list[dict], seen_elsewhere: dict[str, str]) -> None:
    """No stem shape may dominate a paper, and no prompt may repeat verbatim.

    Two different rules, because two different things are wrong.

    A shape used three or four times inside one paper is a template family -
    the exact defect these sets shipped with, eight variants of one stem. Two
    is the cap: enough to test the same skill from two angles, not enough to
    reduce the paper to pattern-matching.

    Across papers, the same shape with fresh numbers is *correct*: that is what
    a second paper is for. What is not acceptable is the identical prompt, or
    the identical prompt with one digit swapped, which turns paper 2 into a
    memory test on paper 1.
    """
    counts: dict[str, int] = {}
    for it in items:
        sig = shape(it["prompt"])
        counts[sig] = counts.get(sig, 0) + 1
        exact = it["prompt"]
        if exact in seen_elsewhere:
            fail(it["id"], f"same stem as {seen_elsewhere[exact]}")
        else:
            seen_elsewhere[exact] = it["id"]
    for sig, n in counts.items():
        if n > 2:
            fail(name, f"stem shape used {n} times: {sig[:70]}")


# --------------------------------------------------------------------------- #
def main(argv: list[str]) -> int:
    mods = argv[1:] or MODULES
    total = 0
    seen: dict[str, str] = {}
    for name in mods:
        mod = importlib.import_module(name)
        # A module builds one paper per registered paper; the master mock is a
        # single cumulative paper, not a pair, and says so with PAPERS = 1.
        for suffix in ("01", "02")[:(getattr(mod, "PAPERS", 2))]:
            fn = getattr(mod, "mock" + suffix, None)
            if fn is None:
                fail(name, f"no mock{suffix}()")
                continue
            items, builder = fn()
            label = f"{name}.mock{suffix}"
            total += len(items)
            want_items, want_sa = getattr(mod, "EXPECT", (30, 5))
            check_structure(label, items, want_items, want_sa)
            check_solver(label, items)
            check_shapes(label, items, seen)
            filler = getattr(builder, "filler", None)
            if filler:
                fail(label, f"{filler} options came from the perturbation fallback")
            print(f"{label}: {len(items)} items, "
                  f"{sum(1 for i in items if i['qtype']=='sa')} SA, "
                  f"fallback options {filler}")

    print(f"\n{total} items checked")
    if failures:
        print(f"{len(failures)} FAILURES")
        for f in failures:
            print("  -", f)
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

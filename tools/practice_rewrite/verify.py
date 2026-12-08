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
MODULES = ["lin_part1", "quad"]

failures: list[str] = []


def fail(where: str, msg: str) -> None:
    failures.append(f"{where}: {msg}")


# --------------------------------------------------------------------------- #
# structural
# --------------------------------------------------------------------------- #
def check_structure(name: str, items: list[dict]) -> None:
    if len(items) != 30:
        fail(name, f"has {len(items)} items, want 30")
    ids = [i["id"] for i in items]
    if len(set(ids)) != len(ids):
        dupes = sorted({x for x in ids if ids.count(x) > 1})
        fail(name, f"duplicate ids {dupes}")
    sa = [i for i in items if i["qtype"] == "sa"]
    if len(sa) != 5:
        fail(name, f"has {len(sa)} short answers, want 5")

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


def check_short_answers(name: str, items: list[dict]) -> None:
    """Each branch re-reads the prompt. Written as explicit shapes so that a
    prompt which changes wording without changing the answer is caught rather
    than silently skipped."""
    for it in items:
        if it["qtype"] != "sa":
            continue
        p = it["prompt"]
        ans = it["answerText"]
        qid = it["id"]
        seen = False

        # "roots of x^2 - Sx + P = 0, find a^2 + b^2"
        m = re.search(r"roots of x\^2 - (\d+)x \+ (\d+) = 0, find a\^2 \+ b\^2", p)
        if m:
            seen = True
            S, P_ = int(m.group(1)), int(m.group(2))
            if not close(ans, S * S - 2 * P_):
                fail(qid, f"a^2+b^2 for sum {S} product {P_} is {S*S-2*P_}, got {ans}")

        # "discriminant of x^2 - Sx + C = 0"
        m = re.search(r"discriminant of x\^2 - (\d+)x \+ (\d+) = 0", p)
        if m:
            seen = True
            S, C = int(m.group(1)), int(m.group(2))
            if not close(ans, S * S - 4 * C):
                fail(qid, f"discriminant of sum {S} const {C} is {S*S-4*C}, got {ans}")

        # "cubic x^3 - Tx^2 + ... has 1 as a root, sum of the other two"
        m = re.search(r"x\^3 - (\d+)x\^2.*has 1 as a root", p)
        if m:
            seen = True
            T = int(m.group(1))
            if not close(ans, T - 1):
                fail(qid, f"cubic total {T} minus root 1 is {T-1}, got {ans}")

        # "roots of a monic quadratic sum to S, coefficient of x"
        m = re.search(r"monic quadratic in x sum to (\d+)", p)
        if m:
            seen = True
            S = int(m.group(1))
            if not close(ans, -S):
                fail(qid, f"coefficient for root sum {S} is {-S}, got {ans}")

        # "x + 1/x = m, find x^2 + 1/x^2"
        m = re.search(r"x \+ 1/x = (-?\d+), find x\^2 \+ 1/x\^2", p)
        if m:
            seen = True
            M = int(m.group(1))
            if not close(ans, M * M - 2):
                fail(qid, f"x^2+1/x^2 for {M} is {M*M-2}, got {ans}")

        # --- linear block (lin_part1) --- #
        # "Find x + y, given Ax + By = C and Dx + Ey = F"
        m = re.search(
            r"Find x \+ y, given (\d+)x \+ (\d+)y = (\d+) and (\d+)x \+ (\d+)y = (\d+)", p
        )
        if m:
            seen = True
            a, b_, c, d, e, f = map(int, m.groups())
            det = a * e - b_ * d
            x = (c * e - b_ * f) / det
            y = (a * f - c * d) / det
            if not close(ans, x + y):
                fail(qid, f"x+y is {x+y:g}, got {ans}")

        # "How many positive-integer ordered pairs satisfy Ax + By = C"
        m = re.search(r"How many positive-integer ordered pairs \(x, y\) satisfy (\d+)x \+ (\d+)y = (\d+)", p)
        if m:
            seen = True
            A, B, C = map(int, m.groups())
            count = sum(1 for y in range(1, C // B + 1) if (C - B * y) % A == 0 and C - B * y > 0)
            if not close(ans, count):
                fail(qid, f"{count} pairs solve {A}x+{B}y={C}, got {ans}")

        # "sum S, sum of squares Q, positive difference"
        m = re.search(r"sum (\d+) and the sum of their squares is (\d+)", p)
        if m:
            seen = True
            S, Q = int(m.group(1)), int(m.group(2))
            disc = 2 * Q - S * S          # (a-b)^2
            if disc < 0 or math.isqrt(disc) ** 2 != disc:
                fail(qid, f"sum {S} squares {Q} has no integral difference")
            else:
                if not close(ans, math.isqrt(disc)):
                    fail(qid, f"difference for sum {S} squares {Q} is {math.isqrt(disc)}, got {ans}")

        # "two-digit number, digits sum S, equals reverse plus D"
        m = re.search(r"digits summing to (\d+) and equals the reversed number plus (\d+)", p)
        if m:
            seen = True
            S, D = int(m.group(1)), int(m.group(2))
            t = D // 9                      # tens - units
            tens = (S + t) // 2
            units = S - tens
            if not close(ans, 10 * tens + units):
                fail(qid, f"number is {10*tens+units}, got {ans}")

        # "system ... Find z" -- solved by real elimination, no assumed pattern
        m = re.search(
            r"x \+ y \+ z = (\d+), x \+ (\d+)y \+ (\d+)z = (\d+) and x \+ (\d+)y \+ (\d+)z = (\d+)", p
        )
        if m:
            seen = True
            S, b2, c2, T, b3, c3, U = map(int, m.groups())
            A = [[1, 1, 1], [1, b2, c2], [1, b3, c3]]
            rhs = [S, T, U]
            # 3x3 Cramer / elimination on the augmented matrix
            for col in range(3):
                piv = next((r for r in range(col, 3) if A[r][col]), None)
                if piv is None:
                    fail(qid, "system is singular")
                    break
                A[col], A[piv] = A[piv], A[col]
                rhs[col], rhs[piv] = rhs[piv], rhs[col]
                for r in range(col + 1, 3):
                    f = A[r][col] / A[col][col]
                    for c in range(3):
                        A[r][c] -= f * A[col][c]
                    rhs[r] -= f * rhs[col]
            else:
                zs = [0.0, 0.0, 0.0]
                for r in (2, 1, 0):
                    acc = rhs[r] - sum(A[r][c] * zs[c] for c in range(3))
                    zs[r] = acc / A[r][r]
                if not close(ans, zs[2]):
                    fail(qid, f"elimination gives z={zs[2]:g}, got {ans}")

        # ticket revenue, two tiers
        m = re.search(r"cost (\d+) and (\d+)\. (\d+) tickets are sold for (\d+)", p)
        if m:
            seen = True
            cheap, dear, n, total = map(int, m.groups())
            got = Fraction(total - cheap * n, dear - cheap)
            if not close(ans, float(got)):
                fail(qid, f"dear tickets is {got}, got {ans}")

        if not seen:
            fail(qid, f"verifier has no rule for prompt: {p[:80]}")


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
        for suffix in ("01", "02"):
            fn = getattr(mod, "mock" + suffix, None)
            if fn is None:
                fail(name, f"no mock{suffix}()")
                continue
            items, builder = fn()
            label = f"{name}.mock{suffix}"
            total += len(items)
            check_structure(label, items)
            check_short_answers(label, items)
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

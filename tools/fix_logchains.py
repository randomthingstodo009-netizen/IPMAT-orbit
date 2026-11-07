"""Rebuild the alg-log m1/m2 chain items (q01-q05) and repair the
exp-substitution threshold items (q11-q15).

Defects fixed here:

  * chain items ended in logarithms of 60-80 digit arguments, and the options
    never contained the telescoped product (8/10/6/12 offered against a true
    value of 32), so no option could be correct;
  * exp-substitution items selected a root with a strict inequality placed
    exactly at one of the two roots ("t > 4" when the roots are 2 and 4), so no
    admissible value existed.

Both families are regenerated from exact integer arithmetic.
"""
from __future__ import annotations

import json
import sys

DATA_PATH = "src/mock-data.js"
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def sup(n: int) -> str:
    return str(n).translate(SUP)


# --------------------------------------------------------------------------- #
# chains: base a, exponents p q r s  ->  product p·q·r·s
# --------------------------------------------------------------------------- #
# (id, base, exponents p q r s) — arguments are kept under 10^7 so the chain
# can actually be evaluated by hand after the first factor is reduced.
CHAINS = [
    ("alg-log-m1-q01", 2, 2, 2, 2, 2),   # 16,  last argument 65,536
    ("alg-log-m1-q02", 3, 2, 2, 2, 2),   # 16
    ("alg-log-m1-q03", 2, 2, 2, 2, 3),   # 24,  16,777,216
    ("alg-log-m1-q04", 3, 2, 2, 3, 2),   # 24
    ("alg-log-m1-q05", 5, 2, 2, 2, 2),   # 16
    ("alg-log-m2-q01", 2, 2, 2, 2, 4),   # 32
    ("alg-log-m2-q02", 3, 2, 2, 3, 2),   # 24
    ("alg-log-m2-q03", 7, 2, 2, 2, 2),   # 16
    ("alg-log-m2-q04", 5, 2, 2, 3, 2),   # 24
    ("alg-log-m2-q05", 3, 2, 2, 2, 3),   # 24
]


def chain(qid, a, p, q, r, s):
    value = p * q * r * s
    b1, b2, b3 = a ** p, a ** (p * q), a ** (p * q * r)
    arg = a ** (p * q * r * s)
    prompt = f"Evaluate log_{a}({b1}) × log_{b1}({b2}) × log_{b2}({b3}) × log_{b3}({arg})."
    explanation = (
        "Key Concept: log_u(v)·log_v(w) = log_u(w); a chain of logarithms telescopes into a single "
        f"logarithm to the first base, here log_{a}({arg}).\n"
        "Step-by-Step Solution: "
        f"log_{a}({b1}) = {p} since {a}{sup(p)} = {b1}; "
        f"log_{b1}({b2}) = {q} since {b1}{sup(q)} = {b2}; "
        f"log_{b2}({b3}) = {r} since {b2}{sup(r)} = {b3}; "
        f"log_{b3}({arg}) = {s} since {b3}{sup(s)} = {arg}. "
        f"Product = {p} × {q} × {r} × {s} = {value}.\n"
        f"Shortcut: Multiply the four exponents: {p} × {q} × {r} × {s} = {value}.\n"
        "Exam Trap: Adding the exponents instead of multiplying them."
    )
    options = [value, value - 2, value // 2 if value % 2 == 0 else value + 4, value + 4]
    seen, opts = [], []
    for o in options:
        if o > 0 and o not in seen:
            seen.append(o)
            opts.append(str(o))
    while len(opts) < 4:
        for extra in (value + 6, value - 4, value + 8):
            if extra > 0 and str(extra) not in opts and len(opts) < 4:
                opts.append(str(extra))
    return qid, {
        "prompt": prompt,
        "options": opts,
        "answer": opts.index(str(value)),
        "explanation": explanation,
    }


# --------------------------------------------------------------------------- #
# exp substitution: t² − b·t + c = 0, roots r1 < r2, keep the larger root
# --------------------------------------------------------------------------- #
SUBS = [
    ("alg-log-m1-q11", 6, 8),
    ("alg-log-m1-q12", 8, 15),
    ("alg-log-m1-q13", 12, 35),
    ("alg-log-m1-q14", 16, 63),
    ("alg-log-m1-q15", 24, 143),
    ("alg-log-m2-q11", 8, 15),
    ("alg-log-m2-q12", 10, 24),
    ("alg-log-m2-q13", 14, 48),
    ("alg-log-m2-q14", 18, 80),
    ("alg-log-m2-q15", 22, 120),
]


def sub(qid, b, c):
    roots = [r for r in range(1, 200) if r * r - b * r + c == 0]
    assert len(roots) == 2, (qid, b, c, roots)
    r1, r2 = roots
    bound = r2 - 1
    prompt = f"Let t = 2ˣ. If 2⁽²ˣ⁾ − {b}·2ˣ + {c} = 0 and 2ˣ > {bound}, find 2ˣ."
    explanation = (
        "Key Concept: Substituting t = 2ˣ (t > 0) turns the exponential equation into a quadratic in t.\n"
        "Step-by-Step Solution: "
        f"t² − {b}t + {c} = 0 factorises as (t − {r1})(t − {r2}) = 0, so t = {r1} or t = {r2}. "
        f"The extra condition is 2ˣ > {bound}; since {r1} ≤ {bound} and {r2} > {bound}, "
        f"only t = {r2} is admissible, so 2ˣ = {r2}.\n"
        f"Shortcut: Both roots are positive and the bound sits between them, so take the larger root {r2}.\n"
        "Exam Trap: Taking the smaller root, which the inequality excludes."
    )
    distractors = [r2 + 2, r1, r2 + 4]
    opts = [str(r2)] + [str(d) for d in distractors if d != r2]
    while len(opts) < 4:
        for extra in (r2 - 2, r2 + 6):
            if str(extra) not in opts and len(opts) < 4:
                opts.append(str(extra))
    return qid, {"prompt": prompt, "options": opts, "answer": opts.index(str(r2)),
                 "explanation": explanation}


def main():
    dry = "--dry-run" in sys.argv
    src = open(DATA_PATH, encoding="utf-8").read()
    payload = json.loads(src[src.index("{"): src.rindex("}") + 1])
    bank = payload["bank"]

    patches = [chain(*c) for c in CHAINS] + [sub(*s) for s in SUBS]
    for qid, patch in patches:
        q = bank[qid]
        q.update(patch)
        assert q["options"][q["answer"]] == str(
            int(q["options"][q["answer"]])
        ), qid
    print(f"patched {len(patches)} log items")

    if dry:
        return
    head = src[: src.index("{")]
    tail = src[src.rindex("}") + 1:]
    body = json.dumps(payload, ensure_ascii=False, indent=2)
    open(DATA_PATH, "w", encoding="utf-8").write(head + body + tail)
    print(f"wrote {DATA_PATH}")


if __name__ == "__main__":
    main()

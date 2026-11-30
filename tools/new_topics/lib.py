"""Shared helpers for the Number System and Modern Maths topic sets.

Every numeric answer in these sets is *computed* here rather than typed into a
prompt, so a key can never drift away from its question. The item constructors
take the computed value and the distractors and handle option placement, so
answer positions stay spread out instead of clustering on one letter.
"""

import math
import random
import re
from fractions import Fraction

# --------------------------------------------------------------------------- #
# Number theory
# --------------------------------------------------------------------------- #


def factorize(n):
    """{prime: exponent} for n > 0."""
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def num_divisors(n):
    total = 1
    for e in factorize(n).values():
        total *= e + 1
    return total


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def sum_divisors(n):
    """Sum of all positive divisors, from the multiplicative formula."""
    total = 1
    for p, e in factorize(n).items():
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total


def phi(n):
    result = n
    for p in factorize(n):
        result = result // p * (p - 1)
    return result


def lcm(a, b):
    return a * b // math.gcd(a, b)


def legendre(n, p):
    """Exponent of prime p in n!."""
    total = 0
    while n:
        n //= p
        total += n
    return total


def trailing_zeros(n):
    return legendre(n, 5)


def decimal(n):
    """Nicely group an Indian-style large number: 1234567 -> '12,34,567'."""
    s = str(n)
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts) + "," + tail


# --------------------------------------------------------------------------- #
# Option placement
# --------------------------------------------------------------------------- #

SENTINEL = object()
COLLECT_PROBLEMS = []
COLLECTING = False

_SLOT_CYCLE = [0, 2, 1, 3, 3, 1, 2, 0]


def slot_for(index):
    """Answer position for the index-th MCQ of a set.

    Cycled from a fixed pattern so each set of 25 MCQs lands near 6/6/6/7 on
    A/B/C/D, and so the pattern does not visibly repeat every four questions.
    """
    return _SLOT_CYCLE[index % len(_SLOT_CYCLE)]


def order(correct, distractors, qid, slot=None):
    """Place the key and report where it landed.

    The position is either supplied by the caller (so a whole set can be
    balanced) or derived from a stable hash of the question id. Either way it is
    deterministic, so a rebuild is byte-reproducible, and adding a question does
    not reshuffle the ones before it.
    """
    assert len(distractors) == 3, f"{qid}: need exactly 3 distractors"
    opts = [str(correct)] + [str(d) for d in distractors]
    if len(set(opts)) != 4:
        if COLLECTING:
            COLLECT_PROBLEMS.append(f"{qid}: duplicate options {opts}")
        else:
            raise ValueError(f"{qid}: duplicate options {opts}")
        # Keep building so one report lists every collision in the file.
        opts = [str(correct)] + [f"{d}*" for d in distractors]
        if len(set(opts)) != 4:
            opts = [f"{o}#{i}" for i, o in enumerate(opts)]

    if slot is None:
        import hashlib
        digest = hashlib.sha256(qid.encode()).hexdigest()
        slot = int(digest, 16) % 4
    slot %= 4

    rest = [o for o in opts if o != str(correct)]
    random.Random(qid + ":shuffle").shuffle(rest)
    out = rest[:slot] + [str(correct)] + rest[slot:]
    return out, slot


def explain(concept, steps, shortcut, trap):
    """The 4-tier explanation every Orbit item carries."""
    for name, part in (("concept", concept), ("steps", steps),
                       ("shortcut", shortcut), ("trap", trap)):
        if not part or not str(part).strip():
            if COLLECTING:
                COLLECT_PROBLEMS.append(f"explanation tier {name!r} is empty")
                part = "missing"
            else:
                raise ValueError(f"explanation tier {name!r} is empty")
    return (
        f"Key Concept: {concept.strip()}\n"
        f"Step-by-Step Solution: {steps.strip()}\n"
        f"Shortcut: {shortcut.strip()}\n"
        f"Exam Trap: {trap.strip()}"
    )


def mcq(qid, topic, prompt, correct, distractors, concept, steps, shortcut, trap, slot=None):
    options, answer = order(correct, distractors, qid, slot)
    return {
        "id": qid,
        "topic": topic,
        "qtype": "mcq",
        "prompt": prompt,
        "options": options,
        "answer": answer,
        "explanation": explain(concept, steps, shortcut, trap),
        "section": "QA",
        "difficulty": "IIM Indore focus · Advanced",
    }


def sa(qid, topic, prompt, answer_text, concept, steps, shortcut, trap):
    text = str(answer_text).strip()
    if not text:
        raise ValueError(f"{qid}: empty answerText")
    return {
        "id": qid,
        "topic": topic,
        "qtype": "sa",
        "prompt": prompt,
        "answerText": text,
        "explanation": explain(concept, steps, shortcut, trap),
        "section": "QA",
        "difficulty": "IIM Indore focus · Advanced",
    }


# --------------------------------------------------------------------------- #
# Combinatorics helpers used by the Modern Maths sets
# --------------------------------------------------------------------------- #


def nCr(n, r):
    return math.comb(n, r)


def nPr(n, r):
    return math.factorial(n) // math.factorial(n - r)


def frac(numerator, denominator):
    f = Fraction(numerator, denominator)
    if f.denominator == 1:
        return str(f.numerator)
    return f"{f.numerator}/{f.denominator}"


def pct(x, places=2):
    """A percentage, trimmed of trailing zeros."""
    value = round(x * 100, places)
    if value == int(value):
        return f"{int(value)}%"
    return f"{value}%"


# --------------------------------------------------------------------------- #
# Quality gates
# --------------------------------------------------------------------------- #


def skeleton(prompt):
    s = re.sub(r"[-−–]?\d[\d,\.]*", "#", prompt)
    return re.sub(r"\s+", " ", s).strip().lower()


def check_items(items, existing_skeletons, existing_ids):
    """Raise unless every item is well formed and no skeleton piles up.

    A family of four or more items sharing one numeric skeleton is the point
    where a set starts to feel like one question with the numbers changed, so
    that is refused here rather than discovered in review.
    """
    problems = []
    seen = {}
    for it in items:
        qid = it["id"]
        if qid in existing_ids:
            problems.append(f"id collision: {qid}")
        if it["qtype"] == "mcq":
            if len(it["options"]) != 4:
                problems.append(f"{qid}: {len(it['options'])} options")
            if len({str(o).strip().lower() for o in it["options"]}) != 4:
                problems.append(f"{qid}: duplicate options")
            if not 0 <= it["answer"] < 4:
                problems.append(f"{qid}: answer index {it['answer']}")
        elif it["qtype"] == "sa":
            if not it.get("answerText"):
                problems.append(f"{qid}: no answerText")
        else:
            problems.append(f"{qid}: bad qtype")
        if not it.get("prompt"):
            problems.append(f"{qid}: no prompt")
        for tier in ("Key Concept:", "Step-by-Step Solution:", "Shortcut:", "Exam Trap:"):
            if tier not in it["explanation"]:
                problems.append(f"{qid}: explanation missing {tier}")
        sk = skeleton(it["prompt"])
        if sk in existing_skeletons:
            problems.append(f"{qid}: reuses an existing prompt skeleton")
        seen.setdefault(sk, []).append(qid)

    families = {k: v for k, v in seen.items() if len(v) >= 4}
    for sk, ids in families.items():
        problems.append(f"skeleton shared by {len(ids)} new items: {sk[:70]} -> {ids}")

    if problems:
        raise SystemExit("ITEM PROBLEMS\n  " + "\n  ".join(problems))
    return len(seen)

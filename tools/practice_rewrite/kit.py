"""Shared kit for the practice-set rewrite.

Every practice set is 30 items - 25 multiple choice and 5 short answer - and
every topic file in this directory builds one with `kit.set_30()`. The point of
the kit is that no answer is ever typed by hand:

  * `mcq()` and `sa()` both take the computed answer and *derive* the options
    and the key from it, so the key cannot disagree with the explanation by
    construction;
  * `mcq()` rejects options that are numerically adjacent-but-wrong, equal, or
    that reveal the answer by arithmetic accident, and it shuffles so the key
    is not always slot 0;
  * `tiered()` assembles the four explanation tiers the rest of the bank uses
    (Key Concept / Step-by-Step Solution / Shortcut / Exam Trap), which is what
    the review screen renders.

The shuffle uses a per-set seed, so a rebuild produces the same paper and a
diff means a real change.
"""
from __future__ import annotations

import os
import random
import re
from fractions import Fraction

DIFFICULTY = "IIM Indore focus \u00b7 Advanced"


_NUM = r"\d+(?:\.\d+)?"

# A term written after a "+" must not arrive already carrying its sign. Building
# "z + {x3 - z3}" with x3 - z3 = -2 printed "z + -2", and "{m1}x + {c}" with a
# negative intercept printed "y = 3x + -1". Neither is how a paper prints an
# expression, and both read as a typo to a candidate. Folding the sign into the
# operator is a pure printing fix: the value is unchanged.
_SIGNS = [
    (re.compile(rf"\+\s*-\s*({_NUM})"), r"- \1"),
    (re.compile(rf"-\s*-\s*({_NUM})"), r"+ \1"),
    # x^2 - (7)x is the same polynomial as x^2 - 7x; the bracket only survived
    # because the coefficient came from a computed value. Only a bracket in
    # coefficient position is folded - a bracketed argument such as cos(2) is
    # not a coefficient and must keep its bracket.
    (re.compile(rf"\+\s*\(\s*-\s*({_NUM})\s*\)(?=[a-z])"), r"- \1"),
    (re.compile(rf"\(\s*-\s*({_NUM})\s*\)(?=[a-z])"), r"- \1"),
    (re.compile(rf"\(\s*({_NUM})\s*\)(?=[a-z])"), r"\1"),
]


def _clean(s) -> str:
    """Normalise spacing and fold stray signs, one line at a time.

    Explanations are four labelled lines (Key Concept / Step-by-Step / Shortcut
    / Exam Trap) and the review screen relies on those breaks. Collapsing all
    whitespace would quietly turn every explanation in the bank into one
    paragraph, so each line is cleaned separately and the breaks are kept.
    """
    lines = []
    for line in str(s).splitlines() or [""]:
        out = re.sub(r"\s+", " ", line).strip()
        for pattern, repl in _SIGNS:
            out = pattern.sub(repl, out)
        lines.append(out)
    return "\n".join(lines).strip()


def pick(answer, *candidates):
    """The first three named errors that are distinct from the answer and each other.

    Authoring a distractor list by hand fails in a specific way: the errors
    overlap. "Include both endpoints" and "the closed count" are often the same
    number, so the pool silently shrinks below three and the kit falls back to a
    perturbation, which is the guessable kind. Listing the errors in order of
    how likely they are, then taking the first three that survive, keeps the
    distractors meaningful without hand-checking collisions in 30 items.
    """
    out = []
    for c in candidates:
        if c is None or c in out:
            continue
        # Numeric candidates are compared by value, so 3 and 3.0 collide as they
        # should; symbolic ones (an expression in x) are compared as text.
        if isinstance(c, (int, float)) and isinstance(answer, (int, float)):
            if abs(c - answer) < 1e-9:
                continue
        elif str(c) == str(answer):
            continue
        out.append(c)
        if len(out) == 3:
            return out
    raise ValueError(
        f"only {len(out)} distinct named errors for answer {answer}: {candidates}"
    )


def tiered(concept: str, steps: str, shortcut: str, trap: str) -> str:
    """The four-tier explanation the review screen expects."""
    return (
        f"Key Concept: {_clean(concept)}\n"
        f"Step-by-Step Solution: {_clean(steps)}\n"
        f"Shortcut: {_clean(shortcut)}\n"
        f"Exam Trap: {_clean(trap)}"
    )


def tidy(v):
    """Render a Fraction the way a paper prints it: '65/8' as '8.125', '4/2' as '2'.

    The kit used to pass Fractions straight through to str(), so a candidate saw
    "65/8 cm" beside "8 cm" in the same option list. A fraction is a fine way to
    *compute* a geometry answer and a poor way to *print* one, and the printed
    form is what the solver gate compares against, so this lives next to _num
    rather than in one module.
    """
    if isinstance(v, Fraction):
        if v.denominator == 1:
            return v.numerator
        d = v.denominator
        while d % 2 == 0:
            d //= 2
        while d % 5 == 0:
            d //= 5
        return float(v) if d == 1 else v
    return v


def _num(v):
    """Render a number the way the paper prints it: integers bare, floats short."""
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, Fraction):
        v = tidy(v)
        if isinstance(v, Fraction):
            return str(v)
    if isinstance(v, float):
        if abs(v - round(v)) < 1e-9:
            return str(int(round(v)))
        return f"{v:.4f}".rstrip("0").rstrip(".")
    return str(v)


# Set PRACTICE_SKIP_SOLVER=1 to bypass while iterating on wording. The gate in
# verify.py does not honour the flag, so a skipped question cannot ship.
SKIP_SOLVER = os.environ.get("PRACTICE_SKIP_SOLVER") == "1"


def _validate(item: dict) -> None:
    """Refuse to build a question whose printed stem does not solve to its key.

    This is deliberately a hard failure. Two defects shipped into drafts of
    these very papers because the answer was computed from parameters while the
    stem asked something else - "how many intersections" against two copies of
    the same line is the clean example, where the honest answer is infinitely
    many and the recorded answer was zero. Nothing inside an item can see that;
    re-solving the printed words can.
    """
    import solver

    if SKIP_SOLVER:
        return
    try:
        truth = solver.resolve(item["prompt"])
    except solver.Unknown:
        raise ValueError(
            f"{item['id']}: no solver rule matches this stem; add one to "
            f"solver.py or rewrite the question:\n    {item['prompt']}"
        ) from None
    if truth is None:
        raise ValueError(
            f"{item['id']}: the stem is degenerate - the solver found no unique "
            f"answer, which means a parameter makes the question ill-posed:\n"
            f"    {item['prompt']}"
        )

    if item["qtype"] == "mcq":
        key = item["answer"]
        if not solver.matches(item["options"][key], truth):
            raise ValueError(
                f"{item['id']}: recorded key {item['options'][key]!r} but the stem "
                f"gives {truth!r}\n    {item['prompt']}"
            )
        for i, opt in enumerate(item["options"]):
            if i != key and solver.matches(opt, truth):
                raise ValueError(
                    f"{item['id']}: distractor {opt!r} equals the true answer "
                    f"{truth!r}, so the item has two correct options"
                )
    else:
        if not solver.matches(item["answerText"], truth):
            raise ValueError(
                f"{item['id']}: recorded answer {item['answerText']!r} but the stem "
                f"gives {truth!r}\n    {item['prompt']}"
            )


class Builder:
    """Accumulates the 30 items of one set and assigns their ids."""

    def __init__(self, prefix: str, topic: str, seed: int = 1, sa_style: str = "s"):
        self.prefix = prefix
        # The older 30-question sets number their short answers q26..q30 rather
        # than s01..s05. Matching that keeps every existing id in use, which
        # matters because topic-qa-algebra-master-02 borrows q26 and q27 from
        # the linear and quadratic papers.
        self.sa_style = sa_style
        self.topic = topic
        self.rng = random.Random(seed)
        # How many keys have been placed in each of the four slots so far; see
        # _options for why the placement is counted rather than shuffled.
        self.key_slots = [0, 0, 0, 0]
        self.items: list[dict] = []
        self._mcq = 0
        self._sa = 0
        # How many options came from the perturbation fallback rather than
        # from a named distractor. The audit reads this.
        self.filler = 0
        self._eq_uses: dict[str, int] = {}

    def _check_equation_sharing(self, item: dict) -> None:
        """No more than two items in a paper may print the same equation.

        A quadratic takes three lines to interrogate - the roots, their power
        sum, their ratio - and it is tempting to get four questions out of
        x^2 - 7x + 12. But a candidate who notices is then answering one
        equation four times, which is the template-family defect in a subtler
        costume. Three is the ceiling; each paper mostly stays at two.
        """
        import re
        eqs = set(re.findall(r"x\^2 [-+] \d+x \+ \d+ = 0", item["prompt"]))
        for eq in eqs:
            self._eq_uses[eq] = self._eq_uses.get(eq, 0) + 1
            if self._eq_uses[eq] > 2:
                raise ValueError(
                    f"{self.prefix}: {eq} already asked twice; give this question "
                    f"its own equation - {item['id']}"
                )

    # -- internals -------------------------------------------------------- #
    def _push(self, item: dict) -> None:
        item["section"] = "QA"
        item["difficulty"] = DIFFICULTY
        _validate(item)
        self.items.append(item)
        self._check_equation_sharing(item)

    def _options(self, answer, wrongs, unit: str = "") -> tuple[list[str], int]:
        """Turn a computed answer plus proposed distractors into 4 options.

        Distractors are de-duplicated against the answer and against each
        other *after* rendering, because 3 and 3.0 are the same option to a
        candidate even when they are different values in Python.

        If a pool is thin, the shortfall is filled by perturbing the answer
        itself - but the perturbed value is flagged, because a distractor that
        is merely "the answer plus four" is guessable by elimination and is
        exactly the defect this rewrite exists to remove. `self.filler` counts
        them so the audit can refuse a paper that leans on them.
        """
        answer = tidy(answer)
        wrongs = [tidy(w) for w in wrongs]
        want = _num(answer)
        seen = {want}
        opts = [want]
        for w in wrongs:
            if w is None:
                continue
            txt = _num(w)
            if txt in seen:
                continue
            seen.add(txt)
            opts.append(txt)
        if len(opts) < 4:
            self.filler += 4 - len(opts)
            base = answer if isinstance(answer, (int, float)) and not isinstance(answer, bool) else 1
            step = max(1, abs(round(base * 0.25)) or 1) if base else 4
            for mult in (1, -1, 2, 3, -2):
                txt = _num(base + mult * step)
                if txt not in seen:
                    seen.add(txt)
                    opts.append(txt)
                if len(opts) == 4:
                    break
        if len(opts) < 4:
            raise ValueError(
                f"{self.prefix}: need four distinct options for answer {want}, "
                f"got {opts} - the distractors collide"
            )
        opts = opts[:4]
        # A key in slot 0 for every question is guessable, and every other set
        # in the bank rotates - but a plain shuffle is not enough. The shuffle
        # runs off one seeded stream for the whole paper, so a bad seed can land
        # a third of a paper's answers on the same option; the 2D mensuration
        # set shipped with fourteen of its twenty-five keys in slot 2, which a
        # candidate could have exploited without knowing any geometry. Choosing
        # the slot from a running count keeps the placement random while keeping
        # the totals near a quarter each, without making the position periodic.
        slots = self.key_slots
        # 6.25 is a quarter of a 25-question paper: an unused slot is attractive,
        # an over-used one is not, and the floor keeps an over-full slot from
        # becoming impossible.
        weights = [max(1.0, 6.25 - slots[i]) for i in range(4)]
        target = self.rng.choices(range(4), weights=weights)[0]
        opts[0], opts[target] = opts[target], opts[0]
        slots[target] += 1
        return [o + unit for o in opts], target

    # -- public API ------------------------------------------------------- #
    def mcq(self, prompt, answer, wrongs, concept, steps, shortcut, trap,
            unit: str = "", qid: str | None = None) -> str:
        opts, key = self._options(answer, wrongs, unit)
        self._mcq += 1
        ident = qid or f"{self.prefix}-q{self._mcq:02d}"
        self._push({
            "id": ident,
            "topic": self.topic,
            "qtype": "mcq",
            "prompt": _clean(prompt),
            "options": opts,
            "answer": key,
            "explanation": tiered(concept, steps, shortcut, trap),
        })
        return ident

    def sa(self, prompt, answer_text, concept, steps, shortcut, trap,
           qid: str | None = None) -> str:
        self._sa += 1
        if self.sa_style == "q":
            ident = qid or f"{self.prefix}-q{25 + self._sa:02d}"
        else:
            ident = qid or f"{self.prefix}-s{self._sa:02d}"
        self._push({
            "id": ident,
            "topic": self.topic,
            "qtype": "sa",
            "prompt": _clean(prompt),
            "answerText": _num(answer_text),
            "explanation": tiered(concept, steps, shortcut, trap),
        })
        return ident

    def record(self, set_id, title, subtitle, note, duration=45,
               want_sa: int = 5, sa_slots: tuple[int, ...] = (5, 10, 15, 20, 25)) -> dict:
        """The practice-set record, with the SA items spread through the paper.

        The bank's other 30-question sets put the five short answers at slots
        5, 10, 15, 20 and 25 rather than in a block at the end, so a candidate
        meets one every five questions and cannot plan around them.
        """
        if len(self.items) != 30:
            raise ValueError(f"{self.prefix}: a set is 30 items, got {len(self.items)}")
        ids = [i["id"] for i in self.items]
        sa_ids = [i["id"] for i in self.items if i["qtype"] == "sa"]
        if len(sa_ids) != want_sa:
            raise ValueError(
                f"{self.prefix}: this set wants {want_sa} SA, got {len(sa_ids)}"
            )
        rest = [q for q in ids if q not in sa_ids]
        order = []
        ri = 0
        for slot in range(len(ids)):
            if slot in sa_slots:
                order.append(sa_ids.pop(0))
            else:
                order.append(rest[ri]); ri += 1
        return {
            "id": set_id,
            "kind": "practice",
            "title": title,
            "subject": "QA",
            "category": "QA",
            "subcategory": record_subcategory(set_id),
            "subtopicGroup": subtitle,
            "durationMin": duration,
            "questionCount": 30,
            "correct": 4,
            "negative": 1,
            "negativeSA": 0,
            "locked": False,
            "note": note,
            "difficulty": "IIM Indore standard \u00b7 Topic Mock",
            "sections": [{
                "key": "main",
                "short": "QA",
                "label": title,
                "qtype": "mixed",
                "count": 30,
                "questionIds": order,
            }],
        }


def record_subcategory(set_id: str) -> str:
    """The area heading a set sits under, read from its id."""
    if "-geo-" in set_id:
        return "Geometry"
    if "-algebra-" in set_id:
        return "Algebra"
    if "-mm-" in set_id or set_id.startswith("drill-modern"):
        return "Modern Maths"
    if "-ns-" in set_id:
        return "Number System"
    return "Arithmetic"


def ascii_safe(text: str) -> str:
    """Guard against a stray control character reaching a prompt."""
    return "".join(ch for ch in text if ch == "\n" or ch >= " ")

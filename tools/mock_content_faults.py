"""Catch mock items whose *content* contradicts itself, not its shape.

Why this file exists
--------------------
Every other gate counts things: how many items, how many minutes, whether the key
index is spread across the four options, whether the options are distinct
strings. An audit of the fourteen authored mocks (the `*-py-*` previous-year
papers and the LRDI topic shelves are out of scope) found four faults that
passed all of those gates and were still unanswerable or wrong:

1. **Options in the wrong units.** `ind2-mcq-08` asked for the probability that
   exactly one of two independent events occurs and offered `7.2 hours`,
   `8.0 hours`, `9.2 hours` and `10.29 hours`. Nothing in the item is malformed
   -- four distinct strings, a key inside range, an explanation of respectable
   length. It is simply not the question being asked: a stale repair in
   `tools/item_fixes.py` had put back the options of the tank-filling item it
   replaced.

2. **An explanation for a different question.** `ind2-mcq-06` asked how many
   ways five people fill seven seats with a named pair *not* adjacent, keyed
   2520 (the total, not the answer of 1800), and explained a stars-and-bars
   count of handing out books. `ind2-mcq-05` explained a matrix problem for an
   item about an inequality.

3. **An explanation that points at the wrong option.** `ind6-varc-01` ends "That
   is option B" while the key is A. The key text and the quoted text were both
   correct and only the label was stale: `balance_positions` rotates each option
   list to spread the keys across A-D, and the label had been written before the
   rotation. Eleven items in Mock 06 shipped this way, and Mock 05, Mock 04,
   Mock 03 and jipmat-02 carried the same fault.

4. **An override that replaces a correct question.** Faults 1 and 2 both trace
   to `tools/item_fixes.py` being applied *after* the Indore generator: a repair
   written against the old text of an id keeps overwriting whatever text the id
   carries now. So the last check is the mechanism itself.

What is deliberately not checked
---------------------------------
Prose. An RC answer, a critical-reasoning assumption and a grammar option carry
no numbers or letters to cross-check, and a heuristic that tries -- "does the
explanation share a content word with the stem" -- flags 142 of 1260 correct
items. Each check below is therefore limited to a signature that is impossible
to satisfy by accident, and is verified to report zero on the repaired bank.

Two candidate checks were written and then dropped because they measured a
storage format rather than a fault. The first demanded a `trap` field on every
item: jipmat-02 predates that field and names the same mistake in a trailing
"Trap:" line, and 92 of its 100 items do name one in one form or the other, so
the 100-item "blanket gap" was an artefact of where the text lives. The second
demanded a distractor be named by value: a choice item asks which of four is
correct and has no numeric distractor to name at all.

Run with no arguments to audit; exit status is 1 on any fault.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

# The mocks this project authored. Previous-year papers (`*-py-*`) reproduce a
# real paper and the LRDI topic shelves are their own corpus, so both are outside
# this gate's brief, exactly as they were outside the audit that produced it.
AUTHORED = (
    "dbe-01",
    "iimb-ug-01", "iimb-ug-02", "iimb-ug-03",
    "indore-exam-05", "indore-exam-06", "indore-exam-07", "indore-exam-08",
    "indore-exam-09", "indore-exam-10", "indore-exam-11", "indore-exam-12",
    "indore-exam-13",
    "indore-exam-14",
    "jipmat-01", "jipmat-02",
    "kozhikode-01",
    "rohtak-04", "rohtak-05", "rohtak-06",
)

# A unit an option can carry, and the words in the question that would license
# it. Deliberately narrow: a licence word that merely *might* appear would switch
# the check off, and its whole value is that it is hard to satisfy by accident.
# Note that a grammar item quoting "within ninety days" in all four options would
# trip this, so the unit checks only run on items whose options are numeric.
UNIT_LICENCES = {
    "hours": ("hour", "hours", "hourly"),
    "minutes": ("minute", "minutes"),
    "days": ("day", "days", "daily"),
    "weeks": ("week", "weeks", "weekly"),
    "months": ("month", "months", "monthly"),
    "years": ("year", "years", "annual", "annually"),
    "litres": ("litre", "litres", "liter", "liters"),
    "kg": ("kg", "kilogram", "kilograms"),
    "km": ("km", "kilometre", "kilometres", "kilometer", "kilometers"),
}

# Sentences that assert an option is the correct one. A bare "B is too strong"
# is a *distractor* commentary and is legitimate; "That is option B" is a claim
# about the answer and is only legitimate when B is the key.
ASSERTS_KEY = (
    re.compile(r"\bthat is (?:option|choice)\s+([A-D])\b", re.IGNORECASE),
    re.compile(r"\bwhich is (?:exactly|precisely)?\s*(?:option|choice)\s+([A-D])\b",
               re.IGNORECASE),
    re.compile(r"\b(?:option|choice)\s+([A-D])\s+(?:is|gives|states)\s+"
               r"(?:the\s+)?(?:correct|right|answer|key)\b", re.IGNORECASE),
    re.compile(r"\boption\s+([A-D])\s+precisely\b", re.IGNORECASE),
)

# A stale explanation announces its own answer. Both forms below name the answer
# rather than an intermediate step: "Answer = 36" and "the mean is 25".
# The number after "the answer is" can be a fraction, and reading only its
# numerator wrongly accuses a correct explanation. That is what happened to
# ind9-mcq-16, whose key is 16/3: the pattern captured 16, compared it against
# the four option values (5.33, 1.07, 2.67 and 0.36), found no match and
# reported a stale explanation. Both patterns therefore capture the whole
# numeric token, fraction included, and the caller parses it with `value_of`.
NUMBER = r"-?\d+(?:\.\d+)?(?:\s*/\s*\d+)?"
CONCLUDES = (
    re.compile(r"\b(?:the\s+)?answer\s*(?:is|=)\s*[^\d\-]{0,8}"
               r"(" + NUMBER + r")(?!(?:st|nd|rd|th)\b)", re.IGNORECASE),
    # "the answer is the 6th member of the cycle, which is 1" announces 1, not 6:
    # the digit that follows "is" can be an ordinal or a list position, so any
    # word may intervene and only a standalone number counts.
    re.compile(r"\b(?:the\s+)?answer\s+(?:is|=)\s+(?:[a-z][a-z\s,]*?\s)?"
               r"(?<![\d.])" + NUMBER + r"\s*\.?\s*$", re.IGNORECASE),
)


def load():
    raw = DATA.read_text(encoding="utf-8")
    return json.loads(raw[len(PREFIX): raw.rindex("}") + 1])


def _clean(text: str) -> str:
    return (text or "").replace("\u2212", "-").replace("\u2013", "-")


def value_of(option: str):
    """The number an option states, or None for a word option.

    Handles a bare number, a percentage, an Indian-grouped rupee amount, a
    fraction and a number with a trailing unit. Returning None for "Cannot be
    determined" is what keeps the numeric checks off prose items.
    """
    text = _clean(str(option)).strip().replace(",", "").replace("\u20b9", "")
    text = text.replace(" ", "").rstrip(".")
    if not text:
        return None
    if text.endswith("%"):
        text = text[:-1]
    # "7.2 hours" is a number carrying a unit. Strip a trailing unit word, or
    # every numeric option in a unit-mismatch item would read as non-numeric and
    # the check that exists to find exactly that fault would skip the item.
    for unit in UNIT_LICENCES:
        if text.lower().endswith(unit):
            text = text[: -len(unit)]
            break
    frac = re.fullmatch(r"(-?\d+)/(\d+)", text)
    if frac:
        if int(frac.group(2)) == 0:
            return None
        return int(frac.group(1)) / int(frac.group(2))
    num = re.fullmatch(r"(-?\d+(?:\.\d+)?)", text)
    if num:
        return float(num.group(1))
    return None


def numeric_options(item):
    options = item.get("options") or []
    values = [value_of(o) for o in options]
    return values, sum(1 for v in values if v is not None)


def check_unit_mismatch(pid, qid, item, faults):
    """Three or more *numeric* options are in a unit the question never mentions."""
    values, numeric = numeric_options(item)
    if len(item.get("options") or []) != 4 or numeric < 3:
        return
    options = item["options"]
    context = _clean((item.get("prompt") or "") + " "
                     + (item.get("passage") or "")).lower()
    for unit, licences in UNIT_LICENCES.items():
        carrying = sum(1 for o in options
                       if re.search(r"\b" + re.escape(unit) + r"\b", str(o).lower()))
        if carrying < 3:
            continue
        if any(re.search(r"\b" + re.escape(w) + r"\b", context) for w in licences):
            continue
        faults.append(
            f"{pid} {qid}: {carrying} of 4 options are in {unit!r} and the question "
            f"never mentions that unit, so the options cannot answer it: {options}")


def check_conclusion_is_an_option(pid, qid, item, faults):
    """An explanation that announces an answer must announce one of the options."""
    values, numeric = numeric_options(item)
    if len(item.get("options") or []) != 4 or numeric < 3:
        return
    explanation = _clean(item.get("explanation") or "")
    announced = []
    for pattern in CONCLUDES:
        for m in pattern.finditer(explanation):
            # The token can be a fraction ("16/3"), so parse it the way options
            # are parsed rather than with float().
            token = m.group(1) if m.groups() else m.group(0)
            value = value_of(token)
            if value is None:
                digits = re.search(NUMBER, token)
                value = value_of(digits.group(0)) if digits else None
            if value is not None:
                announced.append(value)
    if not announced:
        return
    stated = {v for v in values if v is not None}
    if any(abs(a - v) < 1e-6 for a in announced for v in stated):
        return
    # A percentage key is stored as e.g. 25 but printed as "25%", and a rupee key
    # as 38 printed as "₹38"; both are already covered by value_of. What is left
    # is a genuine disagreement.
    faults.append(
        f"{pid} {qid}: the explanation announces {announced[-1]:g} but no option "
        f"holds that value, so the working does not reach the key: {item['options']}")


def check_option_letters(pid, qid, item, faults):
    """An explanation must not tell the reader that a non-key option is correct.

    Options are rotated for balance, so a letter written before that rotation
    points at whichever option now sits in that slot.
    """
    explanation = item.get("explanation") or ""
    for pattern in ASSERTS_KEY:
        for match in pattern.finditer(explanation):
            letter = match.group(1).upper()
            if "ABCD".index(letter) != item.get("answer"):
                faults.append(
                    f"{pid} {qid}: the explanation says {match.group(0)!r}, but the "
                    f"key is option {'ABCD'[item.get('answer', 0)]}")


def check_overrides(faults):
    """An item_fixes entry that rewrites an already-correct prompt is a fork."""
    sys.path.insert(0, str(ROOT / "tools"))
    try:
        from item_fixes import FIXES, FIXES_LATE  # noqa: E402
    except ImportError as exc:      # pragma: no cover - import guard
        faults.append(f"cannot import item_fixes: {exc}")
        return
    bank = load()["bank"]
    merged = dict(FIXES)
    merged.update(FIXES_LATE)
    for qid, fix in merged.items():
        item = bank.get(qid)
        if item is None or "prompt" not in fix:
            continue
        if (fix["prompt"] or "").strip() != (item.get("prompt") or "").strip():
            faults.append(
                f"item_fixes {qid}: the override states a different prompt from "
                f"the one the item carries, so applying it would replace a "
                f"correct question with the one the override was written for")


CHECKS = (
    check_unit_mismatch,
    check_conclusion_is_an_option,
    check_option_letters,
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbose", action="store_true")
    ap.parse_args()

    data = load()
    bank = data["bank"]
    papers = {p["id"]: p for p in data["papers"]}

    faults, seen = [], set()
    for pid in AUTHORED:
        paper = papers.get(pid)
        if paper is None:
            faults.append(f"{pid}: named as an authored mock but absent from the bank")
            continue
        for section in paper.get("sections", []):
            for qid in section.get("questionIds", []):
                if qid in seen:
                    continue
                seen.add(qid)
                item = bank.get(qid)
                if item is None:
                    faults.append(f"{pid} {qid}: paper references a missing question")
                    continue
                for check in CHECKS:
                    check(pid, qid, item, faults)

    check_overrides(faults)

    if faults:
        print(f"FAIL: {len(faults)} content fault(s) across {len(seen)} authored items\n")
        for fault in faults:
            print("  " + fault)
        return 1
    print(f"OK: {len(seen)} authored items pass the unit, conclusion and "
          f"option-letter checks, and no item_fixes override forks a live prompt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Tighten the sampled standalone MCQ in Indore Exam Mock 03.

The original adjacent-pair item was a one-rule block count. This replacement
adds a distinct end-seat restriction and is applied by the paper builder so a
regeneration cannot quietly restore the simpler version.
"""
from __future__ import annotations

REPLACEMENTS = {
    "ind1-mcq-06": {
        "topic": "Permutations & Combinations",
        "difficulty": "Moderate",
        "prompt": (
            "Seven distinct people, including A, B and C, are to be seated in "
            "11 seats in a row; four seats will be empty. A and B must sit in "
            "consecutive seats, while C must occupy neither end seat. How many "
            "seatings are possible?"
        ),
        "options": ["241920", "302400", "120960", "272160"],
        "answer": 0,
        "explanation": (
            "First count all seatings with A and B consecutive: their block has "
            "10 possible positions and 2 internal orders, while the other five "
            "people fill five of the remaining nine seats in P(9,5)=15120 ways. "
            "This gives 10 x 2 x 15120 = 302400. Now subtract cases where C is "
            "at an end. Choose the end (2 ways); the A-B block has 9 adjacent "
            "positions that avoid that end and 2 internal orders; the other four "
            "people fill four of the remaining eight seats in P(8,4)=1680 ways. "
            "There are 2 x 9 x 2 x 1680 = 60480 such cases. The required count "
            "is 302400 - 60480 = 241920."
        ),
        "shortcut": (
            "Count the adjacent-pair arrangements first, then remove the cases "
            "in which C occupies either end."
        ),
        "trap": (
            "302400 ignores the end-seat restriction; subtracting only one end "
            "or forgetting the pair's two orders gives a different count."
        ),
    },
}


def apply(items: list[dict], paper: int) -> None:
    """Apply only to the stable question ID in Mock 03."""
    if paper != 1:
        return
    by_id = {item.get("id"): item for item in items}
    for qid, replacement in REPLACEMENTS.items():
        if qid not in by_id:
            raise SystemExit(f"Mock 03 MCQ replacement target is missing: {qid}")
        by_id[qid].update(replacement)

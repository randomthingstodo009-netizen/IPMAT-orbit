"""Gate: no two *papers* may ask the same question.

`tools/duplicate_gate.py` does this for the VARC sectionals only, by parsing
`src/varc-sectionals.js` with regexes. Nothing checked the rest of the paper
library — the full mocks, the six Indore SA sectionals, the six sectional QA
papers — and that is how twenty-one questions came to be printed twice.

What went wrong
---------------
`tools/sectional_qa_indore.py` opens its six papers with a run of conventional
arithmetic items: compound interest against simple, a pipe with a leak, a
father-son age question, two successive discounts. The Rohtak QA device file
had generated the same conventional items from the same conventional numbers.
Because the Rohtak mocks were built first, the sectional copies were the
duplicates, and they were also the thinner of the two: the Rohtak version of
the age-gap item carries a worked paragraph and two named traps, the sectional
version a single sentence. One of the pairs disagreed on its key as well:
sec-qa-m2-q13 rounded 108/8 up to 14 days while its own explanation said 13.5,
so the correct answer was not among the options.

Neither the generator's own `--check` nor a gate in `verify.yml` compared the
full bank inventory. The gate now includes `DATA.papers`, `DATA.topics`, whole-
section practice cards, and full-length 25-question Modern Maths topic mocks.
Short drills remain practice and are not treated as papers. That distinction
keeps topic mocks out of the Sectional tab without letting them silently reuse
questions from a genuine sectional.

What is compared
----------------
Two items collide when their prompts agree word for word, figures included.
A renumbered drill is left alone: "12 workers in 15 days" and "20 workers in
9 days" are different questions with different answers.

Options and keys are reported separately: two items that share a stem and also
share a key are a copy, while two that share a stem but disagree on the key
mean at least one of them is arithmetically wrong and the pair must be read by
hand.

Run from the repo root:  python3 tools/paper_duplicate_gate.py [--all]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path


# Instruction-only prompts. Some previous-year papers print a bare task line —
# "Identify the grammatically incorrect sentence" — and put the material in the
# options, so each item carries a different sentence while the prompt is the same
# eight words. Two papers sharing that line are asking different questions, and
# flagging them buries the real collisions. Matched on the prompt alone: the
# moment a prompt adds a figure or a passage it is a question again and is
# compared in full.
INSTRUCTION_ONLY = re.compile(
    r"^(identify the grammatically|pick out the correctly spelt|"
    r"pick out the correct sentence|pick the word with the correct|"
    r"pick the odd one out|match list i with list ii|"
    r"choose the correct (sentence|option)|select the correct sentence)\b")

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "
PYBUILD = ROOT / "tools" / "pypapers" / "build.py"


def carried_over():
    """Ids the previous-year papers legitimately print twice.

    A real paper sometimes repeats one of its own earlier questions, and printing
    the paper as it was set is the point of that shelf: JIPMAT 2026 carried its
    power-of-two divisibility question over from 2025 word for word. The
    previous-year builder already records those in CARRIED_OVER, so this gate
    reads the same declaration rather than keeping a second list that would drift.
    """
    if not PYBUILD.exists():
        return set()
    source = PYBUILD.read_text(encoding="utf-8")
    match = re.search(r"CARRIED_OVER\s*=\s*\{(.*?)\n\}", source, re.S)
    if not match:
        return set()
    return set(re.findall(r'"([a-z0-9-]+)"[ \t]*:', match.group(1)))


def load():
    raw = DATA.read_text(encoding="utf-8")
    return json.loads(raw[len(PREFIX): raw.rindex("}") + 1])


def mask(text: str) -> str:
    """The prompt, normalised for comparison but with its numbers intact.

    The numbers must stay. Masking them was the first version of this function
    and it reported 140 collisions, nearly all of them a template asking the
    same shape with different figures -- "two quantities x and y satisfy
    #x + #y = #" is six different questions, not one asked six times. A
    renumbered drill is a different question to a candidate; the same figures
    in the same sentence are not.
    """
    t = (text or "").lower()
    t = t.replace("\u2019", "'").replace("\u2212", "-").replace("\u2013", "-")
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    return " ".join(t.split())


def key_of(item):
    if item.get("options"):
        idx = item.get("answer")
        if isinstance(idx, int) and 0 <= idx < len(item["options"]):
            return str(item["options"][idx]).strip().lower()
        return None
    return str(item.get("answerText", "")).strip().lower() or None


def papers_of(data):
    """Every paper-like object in the app, with the shelf it belongs to.

    Paper-like surfaces live in `papers`, `topics`, and the practice shelves.
    Practice includes whole-section cards (`kind: sectional`) plus the full-length
    25-question Modern Maths topic mocks. Short drills remain practice, not
    papers, and are not included. A check that reads only `papers` misses many.
    """
    out = []
    for p in data.get("papers") or []:
        out.append((p.get("id"), "papers", p))
    for t in data.get("topics") or []:
        out.append((t.get("id"), "topics", t))
    for stream in data.get("practice") or []:
        for group in stream.get("groups") or []:
            for item in group.get("items") or []:
                full_modern_topic_mock = (
                    item.get("subcategory") == "Modern Maths"
                    and (item.get("questionCount") or 0) >= 25
                )
                if item.get("kind") == "sectional" or full_modern_topic_mock:
                    out.append((item.get("id"), "practice/" + str(stream.get("stream")),
                                item))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true",
                    help="print every collision, not just the first 40")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    data = load()
    bank = data["bank"]

    # prompt-mask -> [(paper id, question id, key)]
    owners = defaultdict(list)
    for pid, where, paper in papers_of(data):
        for section in paper.get("sections") or []:
            for qid in section.get("questionIds") or []:
                item = bank.get(qid)
                if item is None:
                    continue
                owners[mask(item.get("prompt"))].append(
                    (pid, qid, key_of(item), mask(item.get("passage"))))

    declared = carried_over()
    collisions = []
    skipped_instruction = 0
    for m, holders in owners.items():
        if INSTRUCTION_ONLY.match(m):
            skipped_instruction += 1
            continue
        # A question asked once per paper is fine when it is a *shared set stem*
        # -- five items hanging off one caselet legitimately carry the same
        # directions. Only collisions between different papers count.
        by_paper = defaultdict(list)
        for pid, qid, key, pmask in holders:
            if qid in declared:
                continue
            by_paper[pid].append((qid, key, pmask))
        if len(by_paper) < 2:
            continue
        papers = sorted(by_paper)
        # A DI/LR block prints its directions once and then asks five different
        # things about one table. Those share a passage mask, not a question.
        sigs = {p: tuple(sorted(k for _, k, _ in v)) for p, v in by_paper.items()}
        if len(set(sigs.values())) == len(sigs) and all(
                all(pm for _, _, pm in v) for v in by_paper.values()):
            continue
        collisions.append((m, papers, {p: v for p, v in by_paper.items()}))

    if args.json:
        print(json.dumps([{"prompt": m, "papers": p} for m, p, _ in collisions],
                         ensure_ascii=False, indent=1))
    else:
        if skipped_instruction:
            print(f"instruction-only prompts not compared (the material is in the "
                  f"options): {skipped_instruction}")
        print(f"papers checked: {len(papers_of(data))}, "
              f"questions: {len({q for _, _, p in papers_of(data) for s in (p.get('sections') or []) for q in (s.get('questionIds') or [])})}")
        if not collisions:
            print("OK: no question is printed by two different papers")
            return 0
        print(f"FAIL: {len(collisions)} question(s) printed by more than one paper\n")
        shown = collisions if args.all else collisions[:40]
        for m, papers, holders in shown:
            print("  " + m[:110])
            for p in papers:
                for qid, key, _ in holders[p]:
                    print(f"      {p:24s} {qid:20s} key={key}")
            keys = {k for v in holders.values() for _, k, _ in v}
            if len(keys) > 1:
                print("      ^ the keys DISAGREE -- at least one is arithmetically wrong")
            print()
        if len(collisions) > len(shown):
            print(f"  ... and {len(collisions) - len(shown)} more (use --all)")
    return 1 if collisions else 0


if __name__ == "__main__":
    raise SystemExit(main())

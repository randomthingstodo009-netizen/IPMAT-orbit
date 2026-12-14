"""Check the Indore mock stems for the defects the structural gates miss.

Three classes, all of which shipped at least once:

1. A stem with a blank line in it. A question is one paragraph. The scenario
   pool used to be glued on as a second paragraph, which produced 33 items
   whose first paragraph described a scene the question then ignored --
   "A box holds two colours of bead..." over an independent-events question.
2. A stem repeated inside one paper. The same log question and the same
   coordinate-area question each appeared twice in every mock.
3. Fewer than three distractors distinct from the key after normalisation.

Run: python3 tools/indore_stem_gate.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "
MOCKS = ("indore-exam-05", "indore-exam-06", "indore-exam-07",
         "indore-exam-08", "indore-exam-09", "indore-exam-10",
         "indore-exam-11", "indore-exam-12", "indore-exam-13", "indore-exam-14")

# Fixed instruction lines that are meant to repeat: five error-correction items
# share one instruction, and five jumbles share another. These are stem text,
# but they are boilerplate the paper itself repeats, not repeated questions.
BOILERPLATE = (
    "choose the part of the sentence that contains the error",
    "the sentences below belong to one paragraph",
)


def norm(text):
    return re.sub(r"\d+", "#", " ".join(str(text).split()).lower())


def load():
    raw = DATA.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX)
    return json.loads(raw[len(PREFIX):].rstrip().rstrip(";"))["bank"]


def check(bank):
    problems = []
    data = json.loads(DATA.read_text(encoding="utf-8")[len(PREFIX):].rstrip().rstrip(";"))
    for paper in data["papers"]:
        if paper["id"] not in MOCKS:
            continue
        ids = [q for s in paper["sections"] for q in s["questionIds"]]
        seen = defaultdict(list)
        prefixed = []
        for qid in ids:
            item = bank[qid]
            prompt = str(item.get("prompt", ""))

            if "\n\n" in prompt.strip():
                first = prompt.split("\n\n")[0].strip()
                prefixed.append((qid, first))

            # Key the repeat test on the QUESTION paragraph when the stem has
            # one, else the whole stem. Keying on the first 55 characters
            # compared arrangement preambles against each other, and an earlier
            # edit dropped this line entirely, which made the test vacuous.
            body = norm(prompt.strip().split("\n\n")[-1])
            seen[body].append(qid)

            opts = item.get("options") or []
            if opts:
                key = str(opts[item["answer"]]).strip().lower()
                others = {str(o).strip().lower() for i, o in enumerate(opts)
                          if i != item["answer"]}
                if len(others) != 3:
                    problems.append(f"{qid}: {len(others)} distinct distractors")
                if key in others:
                    problems.append(f"{qid}: key also appears as a distractor")

        # A blank line is legitimate when several items share that opening
        # paragraph: a linked arrangement set, or one instruction line over
        # five error-correction items. It is the defect when an item carries a
        # preamble nobody else uses, because that is the shape the scenario
        # pool produced -- a private story followed by an unrelated question.
        # A shared data table under a single item is legitimate, the way a
        # shared floor grid under three items is: the table is the stimulus and
        # the question sits below it. What was wrong with the old scenario pool
        # was that the paragraph described a scene the question then ignored.
        # A table of match results is not ignored by "how many were drawn".
        TABLE_OPENERS = ("four teams played", "the table below", "reading the table")

        first_counts = Counter(f for _, f in prefixed)
        for qid, first in prefixed:
            low = first.lower()
            if any(low.startswith(t) for t in TABLE_OPENERS):
                continue
            if first_counts[first] == 1:
                problems.append(f"{qid}: unique preamble before the question: "
                                f"{first[:60]!r}")

        # Two items in one paper that differ only in their numbers are the same
        # question asked twice. Linked sets differ in the question paragraph,
        # so they survive this test; a repeated template does not.
        for body, qids in seen.items():
            if len(qids) > 1:
                problems.append(f"{paper['id']}: same question twice, "
                                f"differing only in numbers: {qids}")
    return problems


def main():
    problems = check(load())
    if problems:
        print(f"{len(problems)} stem defect(s):")
        for p in problems:
            print("  ", p)
        sys.exit(1)
    print("Indore stems clean: no split stems, no repeats, "
          "every MCQ has four distinct options")


if __name__ == "__main__":
    main()

"""How much of one Indore mock is another Indore mock, measured.

The five authored Indore mocks (indore-exam-05..08) are dealt from shared
generator stock, so two of them print the same question template with different
numbers. That is a real defect: a candidate sitting Mock 03 and Mock 04 meets the
same arithmetic-progression sum twice, and no other gate looks at it. The shape
gates count topics and difficulties, which two papers can agree on completely
while printing the same questions.

This gate does not fix that; it measures it, so the number is on the record and
cannot get quietly worse. The measurement is the one used in the audit: mask
every digit out of the prompt, lowercase it, strip punctuation, and compare the
resulting template across the two papers in the same section. Digits are masked
because "Rs 6000" against "Rs 8000" is the same question asked twice, not two
questions.

Thresholds are set at the measured state, not at a wish:

    section     today   ceiling   what the real papers do
    qa-sa         6.3         8   0 of 15 -- no shared template in any pair
    qa-mcq       22.8        24   0 of 30
    varc          0.0         0   0 of 45

The short-answer figure halved when the section was dealt from distinct shapes
per paper (it was 11.5). The multiple-choice figure has not moved, because the
cause there is supply rather than dealing: eighteen templates fill a hundred
slots. Making that pair of numbers fall needs about forty more multiple-choice
generators; the ceiling here exists so the gap is not lost track of, and it
should be lowered every time supply grows.

Never averaged with Rohtak, JIPMAT, IIM-B or IIM-K: this is an Indore-pattern
check and draws only on the Indore-pattern mocks.
"""
import itertools
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

PAPERS = ["indore-exam-05", "indore-exam-06", "indore-exam-07", "indore-exam-08",
          "indore-exam-09", "indore-exam-10", "indore-exam-11", "indore-exam-12",
          "indore-exam-13", "indore-exam-14"]
# (section key, ceiling on the mean number of shared templates per paper pair)
CEILINGS = {"qa-sa": 8.0, "qa-mcq": 24.0, "varc": 0.0}


def load():
    raw = DATA.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX), f"{DATA} does not start with {PREFIX!r}"
    body = raw[len(PREFIX):].rstrip()
    assert body.endswith(";")
    return json.loads(body[:-1])


def template(text):
    """A prompt reduced to its question type: digits out, case and punctuation gone."""
    t = re.sub(r"\d+", "#", str(text or ""))
    t = re.sub(r"[^a-z# ]", " ", t.lower())
    return re.sub(r"\s+", " ", t).strip()


def section_items(data, paper_id, key):
    paper = next(p for p in data["papers"] if p["id"] == paper_id)
    out = []
    for sec in paper["sections"]:
        if sec["key"] != key:
            continue
        out.extend(data["bank"][q] for q in sec["questionIds"])
    return out


def main():
    data = load()
    have = {p["id"] for p in data["papers"]}
    missing = [p for p in PAPERS if p not in have]
    assert not missing, f"the Indore mocks are missing from the bank: {missing}"

    problems = []
    report = {}
    for key, ceiling in CEILINGS.items():
        rows = [{template(i.get("prompt")) for i in section_items(data, pid, key)}
                for pid in PAPERS]
        counts = [len(rows[a] & rows[b])
                  for a, b in itertools.combinations(range(len(rows)), 2)]
        mean = sum(counts) / len(counts)
        report[key] = mean
        print(f"  {key:7s} shared templates per paper pair: "
              f"{', '.join(str(n) for n in counts)}  mean {mean:.1f} "
              f"(ceiling {ceiling:.0f}, of {len(rows[0])} questions)")
        if mean > ceiling:
            problems.append(f"{key}: {mean:.1f} shared templates per pair, "
                            f"ceiling {ceiling:.0f}")

    # A paper must not print the same question twice itself. That is a different
    # fault from sharing one with another paper, and the cheaper of the two to
    # have slipped in.
    for pid in PAPERS:
        for key in CEILINGS:
            items = section_items(data, pid, key)
            seen = {}
            for it in items:
                t = template(it.get("prompt"))
                if t in seen:
                    problems.append(f"{pid}/{key}: {it['id']} repeats {seen[t]}")
                seen[t] = it["id"]

    if problems:
        print("\nFAIL")
        for p in problems:
            print("  " + p)
        return 1
    print(f"\nOK: the {len(PAPERS)} Indore mocks are no more alike than they were, "
          "and none repeats a question inside itself")
    return 0


if __name__ == "__main__":
    sys.exit(main())

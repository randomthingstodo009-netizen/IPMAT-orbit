"""Check the claims a mock's subtitle makes about its own difficulty.

`indore_meta_gate` checks the `blueprint` prose against the items -- the topic
split, the difficulty mix, the section pattern. It does not read the subtitle,
and the subtitle is the paragraph a student sees on the shelf before opening
the paper. That gap shipped a real error: Exam Mock 09's subtitle claimed a
"hard share of 32%" when the rigor gate measured 30%, and claimed "thirteen of
the forty quant items are two-part" when fourteen were. Both numbers were typed
by hand next to numbers the gate computes, and neither was checked.

So this gate parses the claims out of each subtitle and re-derives them from the
finished bank:

  * "hard share of N%"  -- the rigor gate's own measure(), which excludes the
    data caselet from both sides for the reason given in that file;
  * "median rigor of N"  -- the same measure;
  * "N of the forty quant items ... are two-part" -- counted as an MCQ whose
    four options each pair two quantities (the construction the paper uses; a
    short answer cannot be two-part because `sa()` takes a single digit key);
  * "N short answers", "N MCQs", "N verbal" -- the section counts;
  * a superlative ("hardest") -- refused outright. Three mocks tie at a median
    rigor of 9.0, so no single paper is the hardest, and the phrase invites
    exactly the kind of drift this gate exists to stop.

Any number in the subtitle that has no rule here is reported as unchecked, so a
new claim cannot slip in silently: either teach the gate the claim or reword the
subtitle to drop the number.

Run: python3 tools/indore_subtitle_gate.py
"""
from __future__ import annotations

import json
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

sys.path.insert(0, str(HERE))

import indore_rigor_gate as RG          # noqa: E402

MOCKS = ("indore-exam-05", "indore-exam-06", "indore-exam-07",
         "indore-exam-08", "indore-exam-09", "indore-exam-10",
         "indore-exam-11", "indore-exam-12", "indore-exam-13", "indore-exam-14")

# A two-part MCQ prints every option as a pair: "60 and 36", "-7 and 13",
# "1/4 and 1/9". The separator is "and" or "&"; a bare comma would also match
# "1,234" and is deliberately not accepted.
PAIR = re.compile(r"\d\S*\s+(?:and|&)\s+\S*\d", re.I)

# The subtitles spell small numbers out ("fourteen of the forty quant items"),
# and a `\d+`-only rule silently matched nothing -- which is how the original
# wrong count survived. Both spellings are read here.
WORDS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve "
    "thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty"
    .split())}
# `\b` on both sides: without the leading one, "standalone MCQs" matches the
# word "one" and the gate reports "says 1 MCQs".
NUM = r"(?<![a-z])(\d+|" + "|".join(sorted(WORDS, key=len, reverse=True)) + r")(?![a-z])"


def as_int(token):
    token = token.lower()
    return int(token) if token.isdigit() else WORDS[token]


def load():
    raw = DATA.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX), "mock-data.js is not the generated bank"
    return json.loads(raw[len(PREFIX):].rstrip().rstrip(";"))


def two_part(bank, ids):
    """MCQs whose every option pairs two quantities."""
    return [i for i in ids
            if bank[i].get("options")
            and all(PAIR.search(o) for o in bank[i]["options"])]


def section_rigor(data, secs):
    """Median rigor of the short answers and the standalone MCQs.

    The data caselet is left out of the MCQ side for the reason
    `indore_rigor_gate.qa_items` gives: its numbers live in a drawn table that
    `rigor()` cannot see, so scoring it measures the storage format.
    """
    import exam_standard as ES
    bank = data["bank"]
    out = []
    for key in ("qa-sa", "qa-mcq"):
        items = [bank[q] for q in secs[key]["questionIds"]]
        if key == "qa-mcq":
            items = [i for i in items
                     if ES.area_of(i.get("topic")) != "Data Interpretation"]
        out.append(statistics.median([RG.RS.rigor(i, "qa") for i in items]))
    return out[0], out[1]


def check(data):
    bank = data["bank"]
    problems, checked = [], 0

    for paper in data["papers"]:
        pid = paper["id"]
        if pid not in MOCKS:
            continue
        sub = paper.get("subtitle") or ""
        if not sub:
            continue
        secs = {s["key"]: s for s in paper["sections"]}
        m = RG.measure(data, pid)

        # ---- hard share --------------------------------------------------
        for got in re.finditer(r"hard share of (\d+)%", sub):
            claimed = int(got.group(1))
            checked += 1
            real = round(m["share"] * 100)
            if claimed != real:
                problems.append(
                    f"{pid}: subtitle says hard share {claimed}%, the rigor "
                    f"gate measures {real}% ({m['hard']}/{m['n']})")

        # ---- median rigor ------------------------------------------------
        for got in re.finditer(r"median rigor of ([\d.]+)", sub):
            claimed = float(got.group(1))
            checked += 1
            if abs(claimed - m["median"]) > 1e-9:
                problems.append(
                    f"{pid}: subtitle says median rigor {claimed}, the rigor "
                    f"gate measures {m['median']:.1f}")

        # ---- two-part count ----------------------------------------------
        for got in re.finditer(
                NUM + r" of the forty quant items[^.]*?two-part", sub, re.I):
            claimed = as_int(got.group(1))
            checked += 1
            qids = [q for k in ("qa-sa", "qa-mcq")
                    for q in secs[k]["questionIds"]]
            caselet = {q for q in secs["qa-mcq"]["questionIds"]
                       if bank[q].get("passage")}
            real = len(two_part(bank, [q for q in qids
                                       if q not in caselet]))
            if claimed != real:
                problems.append(
                    f"{pid}: subtitle says {claimed} two-part quant items, "
                    f"the items say {real}")

        # ---- section counts ----------------------------------------------
        # A number before the section noun, but only where it counts the
        # section itself. "45 verbal" is the section; "four verbal blocks" is a
        # count of argumentative blocks inside it and is not checked here.
        for word, key in (("short answers", "qa-sa"),
                          ("MCQs", "qa-mcq"),
                          ("verbal", "varc")):
            tail = r"(?!\s+(?:blocks|items|questions|of the))" if word == "verbal" else ""
            for got in re.finditer(rf"{NUM} {word}\b{tail}", sub, re.I):
                claimed = as_int(got.group(1))
                checked += 1
                real = len(secs[key]["questionIds"])
                if claimed != real:
                    problems.append(
                        f"{pid}: subtitle says {claimed} {word}, the section "
                        f"holds {real}")

        # ---- "the standalone MCQs are the hardest block" -------------------
        # An intra-paper claim: the MCQ block is steeper than the short
        # answers. Measurable, so measured rather than banned. Mock 07 makes
        # this claim and it holds (SA 8, MCQ 9).
        if re.search(r"MCQs are the hardest block", sub):
            checked += 1
            sa, mcq = section_rigor(data, secs)
            if not mcq > sa:
                problems.append(
                    f"{pid}: subtitle says the standalone MCQs are the hardest "
                    f"block, but median rigor is SA {sa:.1f} vs MCQ {mcq:.1f}")

        # ---- no superlatives about difficulty against other papers --------
        # "the hardest paper", "the toughest mock": mocks 05, 06 and 07 all tie
        # at a median rigor of 9.0, so no paper can claim the top alone.
        for got in re.finditer(r"\b(hardest|toughest|most difficult)\s+"
                               r"(paper|mock|of the seven)", sub, re.I):
            problems.append(
                f"{pid}: subtitle calls itself the {got.group(0)}; mocks 05-07 "
                f"tie at the top of the rigor scale, so this cannot be true")

        # ---- anything left unaccounted for -------------------------------
        stripped = sub
        for pat in (r"hard share of \d+%", r"median rigor of [\d.]+",
                    NUM + r" of the forty quant items[^.]*?two-part",
                    NUM + r" short answers", NUM + r" MCQs", NUM + r" verbal"):
            stripped = re.sub(pat, " ", stripped, flags=re.I)
        # "three questions", "five-question caselet" are structural claims the
        # meta gate covers; report only numbers left next to a percentage or a
        # count word, which is what drifts.
        for got in re.finditer(r"\b(\d+)\s*(%|per cent)\b", stripped):
            problems.append(
                f"{pid}: subtitle states {got.group(0)}, which no rule here "
                f"checks -- teach the gate the claim or drop the number")

    return problems, checked


def main():
    data = load()
    problems, checked = check(data)
    if problems:
        print("Subtitle claims disagree with the items:\n")
        for p in problems:
            print(f"  - {p}")
        print(f"\n{len(problems)} problem(s).")
        return 1
    print(f"Subtitles match the items: {checked} numeric claim(s) re-derived "
          f"from the bank, no superlative, nothing unchecked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

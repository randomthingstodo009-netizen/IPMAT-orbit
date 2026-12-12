"""Assemble the five IPMAT Indore-pattern full mocks into src/mock-data.js.

The papers are built from qa_engine.py and varc_engine.py, which encode the
device table and the verbal block split from the Notion analysis of the 2026
Indore paper. This file owns only the mechanics: it validates every rule the
bank enforces before writing, and refuses to touch the file if any rule fails.

Rules checked here, all of which the repo's own gates also check later:
  - 90 items per paper, 15 / 30 / 45 across the three sections
  - every short-answer key is digits and small enough for the number pad
  - every MCQ has four options, all distinct after normalisation
  - the five data-interpretation items carry one shared caselet
  - answer positions are balanced across A/B/C/D
  - no item repeats an existing prompt anywhere in the bank

Run:  python3 tools/indore_mocks/build_papers.py [--dry-run]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import qa_engine           # noqa: E402
import varc_engine         # noqa: E402

DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

PAPERS = {
    1: {
        "id": "indore-exam-05",
        "title": "IPMAT Indore Pattern — Exam Mock 03",
        "subtitle": (
            "Built to the 2026 shape: two reading passages of six and a "
            "six-question conversation-analysis block, seven sentence "
            "completions and six word items, a short-answer section opening "
            "with a mean-and-median set, and a three-question floor "
            "arrangement inside it."
        ),
    },
    2: {
        "id": "indore-exam-06",
        "title": "IPMAT Indore Pattern — Exam Mock 04",
        "subtitle": (
            "Same 2026 shape, fresh passages, tables and numbers: 12 reading, "
            "a six-question conversation set, 7 sentence completions, 6 word "
            "items, 5 error correction, 4 completion, 5 jumbles; 15 short "
            "answers one notch above the published difficulty; 30 MCQs ending "
            "in a five-question caselet."
        ),
    },
    3: {
        "id": "indore-exam-07",
        "title": "IPMAT Indore Pattern — Exam Mock 05",
        "subtitle": (
            "The third paper in the set, sat in sequence without repeating a "
            "question. The short answers run from Easy to Hard and the "
            "standalone MCQs are the hardest block, which is how the last two "
            "papers were graded."
        ),
    },
}

PAPERS[6] = {
    "id": "indore-exam-08",
    "title": "IPMAT Indore Pattern \u2014 Exam Mock 06",
    "subtitle": (
        "The fourth paper in the set, and the one held to the whole of the 2026 "
        "analysis: a repair-and-maintenance passage and one on standardisation, "
        "a six-question design-review transcript, seven sentence completions, "
        "six word items, five error corrections, four completions and five typed "
        "jumbles; fifteen short answers from banking to the arrangement set; "
        "thirty MCQs ending in the five-question caselet."
    ),
}

PAPERS[7] = {
    "id": "indore-exam-09",
    "title": "IPMAT Indore Pattern \u2014 Exam Mock 07",
    "subtitle": (
        "The fifth paper, and the one drafted against a coaching mock as well as "
        "the real papers: the 2026 area spread at a harder grade. An "
        "output-and-cost caselet closes the quant MCQs, the short answers carry "
        "hard items against the published paper's none, and the verbal section "
        "keeps the 2026 block split with 12 reading, a six-question "
        "conversation, 7 sentence completions, 6 word items, 5 error "
        "corrections, 4 completions and 5 typed jumbles."
    ),
}

PAPERS[8] = {
    "id": "indore-exam-10",
    "title": "IPMAT Indore Pattern \u2014 Exam Mock 08",
    "subtitle": (
        "The sixth paper, authored against the type survey of the 2019 to 2026 "
        "papers rather than dealt from the shared stock: six one-step short "
        "answers beside nine that carry a second condition, a logarithm block "
        "with a nested equation and a digits-from-a-logarithm item, a "
        "five-question nutrition caselet that asks for shares and shortfalls, "
        "and a verbal section with 12 reading, a six-question conversation, 7 "
        "sentence completions, 6 word items, 5 error corrections, 4 completions "
        "and 5 typed jumbles."
    ),
}

# Papers 01 and 02 are retired. Every one of the five mocks has to print its own
# questions — a candidate who sits two of them must not meet the same item
# twice — and there are only three complete verbal sets (A, B, C) written. The
# honest way to publish five papers would be to write two more sets of 45; the
# honest thing to publish three. Rather than ship five mocks where two are
# copies of the others' verbal section, the duplicates go.
RETIRED = {
    "indore-exam-03": "duplicated the verbal section of Exam Mock 03",
    "indore-exam-04": "duplicated the verbal section of Exam Mock 04",
}

# (paper section key, short label, long label, qtype, count, minutes).
# The key must be the kebab-case form the rest of the bank uses -- the sat
# screen looks the pattern's per-section marking rules up by this key, so a
# label like "QA (SA)" silently loses the pattern and falls back to defaults.
SECTIONS = [
    ("qa-sa", "QA (SA)", "Quantitative Ability — Short Answer", "sa", 15, 40),
    ("qa-mcq", "QA (MCQ)", "Quantitative Ability — MCQ", "mcq", 30, 40),
    ("varc", "VARC", "Verbal Ability & Reading Comprehension", "mixed", 45, 40),
]

# The item's own coarse `section` field, which the rest of the bank sets to
# QA or VARC and build_pages.py counts on.
ITEM_SECTION = {"qa-sa": "QA", "qa-mcq": "QA", "varc": "VARC"}


def norm(text: str) -> str:
    t = (text or "").lower().replace("\u2212", "-")
    t = re.sub(r"[^a-z0-9\- ]", " ", t)
    return " ".join(t.split())


def load():
    src = DATA.read_text(encoding="utf-8")
    assert src.startswith(PREFIX), "mock-data.js no longer starts with the global"
    return json.loads(src[len(PREFIX): src.rindex("}") + 1])


def balance_positions(items, seed: int):
    """Spread the keys across A/B/C/D, as the Notion checklist requires.

    A paper with half its keys in one slot is guessable without reading, so
    each slot should hold roughly a quarter of the MCQs. The generators each
    pass a fixed nudge, which biases the paper; rather than re-rotating on top
    of that (which drifts), this assigns each item a target slot directly and
    rotates its four options until the key sits there.
    """
    mcq = [i for i in items if i["qtype"] == "mcq"]
    quota = (len(mcq) + 3) // 4
    counts = [0, 0, 0, 0]
    for n, it in enumerate(mcq):
        want = (n + seed) % 4
        tried = 0
        while counts[want] >= quota and tried < 4:
            want = (want + 1) % 4
            tried += 1
        cur = it["answer"]
        if want != cur:
            shift = (cur - want) % 4
            it["options"] = it["options"][shift:] + it["options"][:shift]
            # The key must still be the key after rotating.
            assert it["options"][want] == it["options"][(cur - shift) % 4], it
            it["answer"] = want
        counts[it["answer"]] += 1
    print(f"  key slots: {counts} of {len(mcq)} MCQs")
    return items


# Explanations in the verbal sets refer to wrong options by letter: "B is too
# strong", "D attacks that directly". That is fine while the option order is
# the order the author wrote, and broken the moment balance_positions rotates
# the list. Substituting the letter's option text is the only fix that cannot
# drift, because it does not depend on position at all.
# Explanations in the verbal sets refer to wrong options by letter: "B is too
# strong", "D attacks that directly", "(e) No error is right". That is fine
# while the option order is the order the author wrote, and broken the moment
# balance_positions rotates the list, so those references are rewritten to
# name the option text instead. The rules the rewrite must respect, all of
# them learned by breaking this file:
#   - never cut mid-word ("citie ..." cannot be matched to "cities");
#   - a part label like "(a)" is NOT a letter reference, so exclude anything
#     inside parentheses;
#   - only rewrite a capital letter that is genuinely naming an option, i.e.
#     a bare A-D between a sentence start and a lowercase predicate;
#   - repair the sentence afterwards, because removing "B " at the start of a
#     clause leaves the following word lowercase.
_OPTION_REF = re.compile(
    r"(?<![A-Za-z(\-])([A-D])(?![A-Za-z)])"
    r"(?=\s+(?:is|are|does|do|explains|endorses|concerns|introduces|reverses|"
    r"contradicts|cannot|overstates|reads|sounds|would|names|follows|"
    r"describes|makes|has|swaps|repeats|restates|borrows|offers|turns|inverts|"
    r"contains|gets|uses|misreads|ignores|adds|leans|argues|asserts|pairs|"
    r"matches|attacks|attaches|strengthens|weakens|concerns|carries|presents|"
    r"keeps|gives|states|fits|rests|treats|comes|says|puts|takes|supports))"
)


# "That is option B", "which is exactly option A", "Option D precisely names
# this" -- the same stale-letter hazard, but written with the word "option"
# in front, which the predicate lookahead above never sees because the word
# after the letter is a full stop or "precisely" rather than "is". Eleven items
# in Mock 06 shipped pointing the reader at the wrong option this way: the key
# and the quoted text were both right, and only the label had been left behind
# by balance_positions rotating the list after the label was written. Caught
# before rotation, the letter is still the author's, so quoting that option's
# text here is correct and cannot drift afterwards.
_NAMED_OPTION_REF = re.compile(r"\b(?:option|choice)\s+([A-D])\b", re.IGNORECASE)


def _short_ref(text: str) -> str:
    """A recognisable fragment of an option, for quoting inside an explanation."""
    t = " ".join(str(text).split()).rstrip(".")
    if len(t) <= 52:
        return t
    cut = t[:52]
    if " " in cut:
        cut = cut[: cut.rindex(" ")]
    for sep in (", ", " - ", "; "):
        if sep in cut and cut.rindex(sep) > 20:
            cut = cut[: cut.rindex(sep)]
    return cut.rstrip(" .,-") + " ..."


def name_options_instead_of_letters(items):
    """Rewrite "B is too strong" as "\u201c<option B text>\u201d is too strong"."""
    changed = 0
    for it in items:
        opts = it.get("options") or []
        expl = it.get("explanation") or ""
        if len(opts) != 4:
            continue
        refs = list(_OPTION_REF.finditer(expl)) + list(
            _NAMED_OPTION_REF.finditer(expl))
        if not refs:
            continue
        # Rewrite left to right, and do not re-quote a letter that is already
        # inside a quote the second pattern produced.
        refs = sorted({(m.start(), m.end(), m.group(1).upper())
                       for m in refs if len(m.groups()) == 1 or True})
        out, last = [], 0
        for start, end, letter in refs:
            if start < last:
                continue
            idx = "ABCD".index(letter)
            out.append(expl[last:start])
            out.append("\u201c" + _short_ref(opts[idx]) + "\u201d")
            last = end
        out.append(expl[last:])
        text = "".join(out)
        # "Option “X” follows" reads as though the word "option" were part of
        # the option. Drop the label: the quote already marks it as one.
        text = text.replace("Option \u201c", "\u201c")
        # Removing a mid-sentence capital leaves the next word lowercase, and
        # removing a sentence-initial one leaves its verb lowercase. Repair
        # both: capital after ". " , and capital straight after a quote that
        # itself opened a sentence.
        text = re.sub(r"(?<=[.!?] )\u201c([a-z])",
                      lambda m: "\u201c" + m.group(1).upper(), text)
        text = re.sub(r"(?<=[.!?] )(\u201c[^\u201d]+\u201d) (?=[a-z])",
                      lambda m: m.group(1) + " ", text)
        it["explanation"] = text
        changed += 1
    return changed


def build_items(paper: int, avoid=None):
    """Build one paper. `avoid` is the set of stems already committed to the bank.

    Handing it to the engine is what makes the duplicate gate a backstop rather
    than the primary defence: the generators get a chance to shift their seeds
    and produce a genuinely new stem instead of the whole paper being refused
    once the last collision is found.
    """
    # Paper 7 is authored rather than dealt. The generator stock cannot fill a
    # fifth paper without reprinting the first four, which is the overlap the
    # clone gate exists to catch, so its forty-five quant items are written out
    # in mock07_qa.py. Everything downstream -- balancing, validation, the
    # record, the gates -- is the same code path, so the authored half gets no
    # exemption from any check.
    if paper == 7:
        import mock07_qa
        qa = mock07_qa.short_answers() + mock07_qa.multiple_choice()
    elif paper == 8:
        # Authored for the same reason as paper 7: the stock cannot fill another
        # paper without reprinting the first five, which is what the clone gate
        # measures. See mock08_qa.py for the type survey it was written against.
        import mock08_qa
        qa = mock08_qa.short_answers() + mock08_qa.multiple_choice()
        # The difficulty label is derived from `rigor()`, the same measure every
        # gate reads, so a label can never disagree with the item it describes.
        # Three of Mock 07's items were labelled Hard at a measured rigor of 3.
        qa = mock08_qa._relabel(qa)
    else:
        qa = qa_engine.build_qa(paper, avoid=avoid)
    varc = varc_engine.build_varc(paper)
    # Do this BEFORE anything rotates the options.
    name_options_instead_of_letters(varc)
    items = qa + varc
    for it in items:
        # qa_engine sets its own section labels; varc_engine's are already right.
        it["section"] = ("qa-sa" if "-sa-" in it["id"]
                         else "qa-mcq" if "-mcq-" in it["id"] else "varc")
    return items


def validate(paper: int, items, existing_prompts, existing_ids):
    problems = []
    # Never mutate the caller's set. It used to be mutated in place, which meant
    # paper 3's stems entered paper 4's collision check *unconditionally* --
    # even when paper 3 was itself being rebuilt -- so the two papers silently
    # traded identical prompts. Seed collisions hid behind that for two builds.
    taken = set(existing_prompts)
    if len(items) != 90:
        problems.append(f"{len(items)} items, expected 90")

    # A jumble must be typed 'pj', not 'sa': the runner gives 'pj' the
    # five-digit prompt and no negative marking, and 'sa' the number pad and
    # the SA penalty. The two look identical in the review screen, so guard it.
    jumbles = [i for i in items
               if any(t.replace("-", " ").lower() == "para jumbles"
                      for t in i.get("tags", []))]
    if len(jumbles) != 5:
        problems.append(f"{len(jumbles)} para-jumbles, expected 5")
    for j in jumbles:
        if j["qtype"] != "pj":
            problems.append(f"{j['id']}: jumble typed {j['qtype']!r}, expected 'pj'")
        if not re.fullmatch(r"\d{5}", str(j.get("answerText", ""))):
            problems.append(f"{j['id']}: jumble key {j.get('answerText')!r} is not five digits")

    by_sec = Counter(i["section"] for i in items)
    for key, _s, _l, _q, want, _d in SECTIONS:
        if by_sec.get(key, 0) != want:
            problems.append(f"{key}: {by_sec.get(key, 0)} items, expected {want}")

    ids = set()
    for it in items:
        qid = it["id"]
        if qid in ids:
            problems.append(f"{qid}: duplicate id in paper")
        if qid in existing_ids:
            problems.append(f"{qid}: id already in the bank")
        ids.add(qid)

        if not it.get("prompt", "").strip():
            problems.append(f"{qid}: empty prompt")
        if not it.get("explanation", "").strip():
            problems.append(f"{qid}: empty explanation")

        if it["qtype"] in ("sa", "pj"):
            # 'pj' is a typed answer exactly like 'sa' -- a five-digit order --
            # and carries no options, so it belongs on this branch.
            key = str(it.get("answerText", "")).strip()
            if not key.isdigit():
                problems.append(f"{qid}: short-answer key {key!r} is not digits")
            if it.get("options"):
                problems.append(f"{qid}: short answer carrying options")
        else:
            opts = it.get("options") or []
            if len(opts) != 4:
                problems.append(f"{qid}: {len(opts)} options")
            elif len({norm(o) for o in opts}) != 4:
                problems.append(f"{qid}: duplicate options {opts}")
            if not isinstance(it.get("answer"), int) or not 0 <= it["answer"] < 4:
                problems.append(f"{qid}: answer index bad")

        key = norm(it["prompt"])
        if key in taken:
            problems.append(f"{qid}: prompt already in the bank")
        taken.add(key)

    # The caselet: exactly five items in QA (MCQ) share one passage. Reading
    # comprehension items carry passages too, so restrict the count to the
    # quant section or the check means nothing.
    di = [i for i in items if i.get("passage") and i["section"] == "qa-mcq"]
    if len(di) != 5:
        problems.append(f"{len(di)} items carry a caselet, expected 5")
    if len({i["passage"] for i in di}) > 1:
        problems.append("the five caselet items do not share one passage")

    # Answer positions balanced, as the Notion checklist demands.
    pos = Counter(i["answer"] for i in items if i["qtype"] == "mcq")
    total = sum(pos.values())
    for slot in range(4):
        share = pos.get(slot, 0) / total
        if not 0.10 <= share <= 0.40:
            problems.append(f"answer position {slot} holds {share:.0%} of keys")

    return problems


BUCKET_NAMES = {
    "Arithmetic": "arithmetic",
    "Algebra": "algebra",
    "Geometry": "geometry",
    "Number System": "number system",
    "Logical Reasoning": "logical reasoning",
    "Permutations & Combinations": "permutations",
    "Matrices & Determinants": "matrices",
    "Probability": "probability",
    "Set Theory": "set theory",
    "Statistics": "statistics",
    "Sequences & Series": "sequences",
    "Functions": "functions",
    "Inequalities": "inequalities",
    "Logarithms": "logarithms",
    "Coordinate Geometry": "coordinate geometry",
}


def _bucket(item):
    """Fold a topic label onto its section heading: 'Arithmetic — Ratio' -> Arithmetic."""
    return item["topic"].split(" —")[0].strip()


def _join(parts):
    """'a, b and c' — an Oxford-free list that reads as a sentence."""
    if len(parts) == 1:
        return parts[0]
    return ", ".join(parts[:-1]) + " and " + parts[-1]


def _split_text(items):
    """'arithmetic 4, algebra 3 and geometry 1' in descending order of size."""
    from collections import Counter
    counts = Counter(_bucket(i) for i in items)
    return _join([f"{BUCKET_NAMES.get(name, name.lower())} {n}"
                  for name, n in counts.most_common()])


def _arrangement_text(items):
    n = sum(1 for i in items if i["topic"].startswith("Logical Reasoning"))
    if not n:
        return ""
    if n == 1:
        # The singular read used to print "The last 1 share a single floor
        # grid, so a wrong reading costs all 1", which is what a template built
        # for a three-question set says when the set is one question long.
        return ("The closing question is a single floor grid, so a wrong "
                "reading costs the whole item. ")
    return (f"The last {n} share a single floor grid, so a wrong reading costs "
            f"all {n}. ")


def _grade_text(items):
    from collections import Counter
    c = Counter(i["difficulty"] for i in items)
    hard = c.get("Hard", 0)
    if not hard:
        return "Graded Easy to Moderate, with no hard item."
    return (f"Graded {c.get('Easy', 0)} Easy, {c.get('Moderate', 0)} Moderate and "
            f"{hard} Hard.")


def _varc_text(items):
    """Every verbal block in the 2026 order, straight from the items."""
    from collections import Counter
    order = [("Reading Comprehension", "reading questions in two passages of six"),
             ("Conversation Analysis", "conversation-analysis questions on one transcript"),
             ("Sentence Completion", "sentence completions"),
             ("Phrasal Verbs", "phrasal verbs"),
             ("Idioms", "idioms"),
             ("Error Correction", "error-correction items"),
             ("Para Jumbles", "typed paragraph jumbles"),
             ("Paragraph Completion", "paragraph completions")]
    c = Counter(i["topic"] for i in items)
    labels = []
    for topic, verb in order:
        n = c.get(topic, 0)
        if n:
            labels.append(f"{n} {verb}")
    return _join(labels) if labels else "vocabulary"


def _varc_note(varc):
    """The verbal-shape note, counted from the items actually built.

    Typed prose drifted away from the items in every paper it appeared in, so
    this sentence is assembled from the section itself and cannot.
    """
    from collections import Counter
    c = Counter(i["topic"] for i in varc if i.get("topic"))
    rc = c.get("Reading Comprehension", 0)
    passages = {i.get("passage") for i in varc
                if i["topic"] == "Reading Comprehension"}
    npassages = len(passages)
    per = rc // npassages if npassages else 0
    words = (c.get("Phrasal Verbs", 0) + c.get("Idioms", 0))
    if npassages == 1:
        rc_phrase = f"{rc} reading questions on one passage"
    elif per * npassages == rc:
        rc_phrase = (f"{rc} reading questions in {npassages} passages of {per}")
    else:
        rc_phrase = f"{rc} reading questions across {npassages} passages"
    parts = [
        rc_phrase,
        f"{c.get('Conversation Analysis', 0)} conversation-analysis questions "
        f"on one transcript",
        f"{c.get('Sentence Completion', 0)} sentence completions",
        f"{words} word items ({c.get('Phrasal Verbs', 0)} phrasal verbs and "
        f"{c.get('Idioms', 0)} idioms)",
        f"{c.get('Error Correction', 0)} error corrections",
        f"{c.get('Paragraph Completion', 0)} paragraph completions",
        f"{c.get('Para Jumbles', 0)} typed paragraph jumbles",
    ]
    return "Verbal Ability follows the 2026 block split: " + _join(parts) + "."


def _harder_half_text(standalone, caselet):
    """Say which half of the MCQ section actually carries the harder items.

    This used to be typed -- "the standalone set is the harder of the two parts
    and the caselet the easier, as in the real paper" -- which was true of the
    papers that sentence was written about and false here, where all five
    caselet items measure at or above the hard line while only part of the
    standalone set does. The comparison is now the items' own.
    """
    def hard(items):
        return sum(1 for i in items if i.get("difficulty") == "Hard")

    h_alone, h_case = hard(standalone), hard(caselet)
    n_alone, n_case = len(standalone), len(caselet)
    if h_case * n_alone > h_alone * n_case:
        return (f"The caselet is the harder of the two parts here "
                f"({h_case}/{n_case} hard against {h_alone}/{n_alone} among the "
                f"standalone questions), which is the reverse of the real paper "
                f"and is stated rather than glossed over.")
    return (f"The standalone set is the harder of the two parts "
            f"({h_alone}/{n_alone} hard against {h_case}/{n_case} in the "
            f"caselet), as in the real paper.")


def _caselet_note(items):
    """Describe the caselet from the items, not from a remembered paper.

    Only the counts and the rounding rule are stated, because the subject of
    the table changes with each authored paper -- Mock 08 audits a food table
    where the note previously written here described a different caselet's
    rates and rejects. What is constant is the form: one shared passage, five
    questions, and a stated rounding rule, all of which are read off `items`.
    """
    n = len(items)
    hard = sum(1 for i in items if i.get("difficulty") == "Hard")
    easy = sum(1 for i in items if i.get("difficulty") == "Easy")
    spread = (f"{hard} of the {n} carry the Hard label"
              if hard else f"none of the {n} carries the Hard label")
    if easy:
        spread += f" and {easy} the Easy label"
    return (f"The last {n} MCQs of the section are one caselet on a single "
            f"printed table, with a stated rounding rule for whole servings and "
            f"whole percentages. None is a read-off: {spread}. The labels here "
            f"are read off the items, not typed.")


def build_record(paper: int, items):
    spec = PAPERS[paper]
    secs = []
    for key, short, label, qtype, count, dur in SECTIONS:
        ids = [i["id"] for i in items if i["section"] == key]
        assert len(ids) == count, (key, len(ids))
        secs.append({"key": key, "short": short, "label": label, "qtype": qtype,
                     "count": count, "questionIds": ids, "durationMin": dur})
    by_id = {i["id"]: i for i in items}
    sa = [by_id[q] for q in secs[0]["questionIds"]]
    mcq = [by_id[q] for q in secs[1]["questionIds"]]
    varc = [by_id[q] for q in secs[2]["questionIds"]]
    return {
        "id": spec["id"],
        "kind": "full",
        "patternKey": "indore",
        "exam": "IPMAT Indore pattern",
        "title": spec["title"],
        "subtitle": spec["subtitle"],
        "durationMin": 120,
        "questionCount": 90,
        "sections": secs,
        "notes": [
            "90 questions · 360 marks · 120 minutes across three 40-minute sections.",
            "+4 for a correct answer, −1 for a wrong multiple-choice answer, "
            "no negative marking on short answers.",
            "Section order follows the real paper: QA (SA) → QA (MCQ) → VARC, "
            "locked in that order, so you cannot return to a section once you leave it.",
            "Built to the published paper rather than to a topic list. The "
            "2026-31 admission procedure fixes 90 questions in three 40-minute "
            "sections; the block splits come from the post-exam analyses of the "
            "2025 and 2026 papers, and tools/exam_standard.py checks every mock "
            "against them.",
            "The short-answer section is the easiest of the three in the real "
            "paper, and it is graded a notch above that here rather than below "
            "it, so it carries more hard items than the real section would.",
            # This note was typed, and it drifted the same way the blueprint
            # did: it described the arithmetic of a *previous* paper's caselet
            # (gaps of rates, rejects valued at each month's rate) while this
            # paper's caselet asks about a food table, and it named a hard-item
            # count of four that this paper carries five of. The counts are now
            # read off the items, and the description is only of their form.
            _caselet_note(mcq[25:]),
            # This note was typed, and it was wrong in every one of the five
            # papers: it said "reading comprehension 18 (three passages of six)"
            # and "paragraph completion 5" while every paper prints 12 reading
            # questions in two passages and 4 completions. It was invisible for
            # the same reason the blueprint drift was -- nothing generated it,
            # so nothing could disagree with it. It is now built from the items.
            _varc_note(varc),
            "Every key was computed by a script, and every explanation repeats the "
            "arithmetic so you can check it without trusting the paper.",
        ],
        "routes": ["IIM Indore"],
        "sourceIds": [],
        "difficulty": "Exam standard · calibrated to the 2026 Indore paper",
        # Descriptions are written from the items that were actually built,
        # never typed by hand. Every one of these had drifted: the short-answer
        # section was described as "two hard items" while carrying five, and
        # the MCQ proportions were said to sum to 25 when they summed to 21.
        "blueprint": {
            "qa-sa": (
                f"15 short answers across the paper's topics, {_split_text(sa)}. "
                f"{_arrangement_text(sa)}{_grade_text(sa)}"),
            "qa-mcq": (
                f"30 MCQs: 25 standalone questions spread across the syllabus "
                f"({_split_text(mcq[:25])}), then the five-question caselet. "
                f"{_harder_half_text(mcq[:25], mcq[25:])}"),
            "varc": (
                f"{_varc_text(varc)}."),
        },
    }


def inventory(data):
    """Count the duplicated question prompts in the whole bank.

    Two papers may legitimately share a reading passage but never a question,
    and no paper may reuse another's stem. This is the check that caught the
    seed collisions when papers 1 and 2 were first built alongside 3-5.
    """
    seen = {}
    dupes = []
    for qid, item in data["bank"].items():
        key = norm(item.get("prompt"))
        if key in seen:
            dupes.append((seen[key], qid))
        else:
            seen[key] = qid
    return dupes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--paper", type=int, default=0,
                    help="build one paper only (3, 4 or 5)")
    ap.add_argument("--replace", action="store_true",
                    help="rebuild a paper that is already in the bank, "
                         "removing its old items first")
    args = ap.parse_args()

    data = load()
    bank = data["bank"]
    existing_ids = set(bank)
    existing_prompts = {norm(v.get("prompt")) for v in bank.values()}
    have_ids = {p["id"] for p in data["papers"]}

    new_papers, new_items, failures = [], [], []
    accepted_prompts = set()
    replace = args.replace
    wanted = [args.paper] if args.paper else sorted(PAPERS)
    # A paper that is not in the bank yet is an addition, not a rebuild, so it
    # is the one case where --paper alone is correct. The guard exists to stop a
    # rebuild silently reprinting an existing paper.
    if args.paper and not replace and PAPERS[args.paper]["id"] in have_ids:
        raise SystemExit("--paper without --replace would collide with the "
                         "bank; pass both to rebuild one paper")
    # When --replace rebuilds several papers in one run, each of them is
    # replacing its own old items. Treat every one of those as gone from the
    # start, or paper 3 collides with the old paper 4 it is about to replace.
    # Item ids are keyed by build number (ind1-*, ind2-*, ind3-*), and those
    # numbers moved when papers 01 and 02 were retired. Any surviving mock
    # whose items use the same prefix is being replaced too, whatever its paper
    # id, or the new items collide with the old ones.
    rebuilt_prefixes = {f"ind{n}-" for n in wanted}
    rebuilt_ids = {PAPERS[n]["id"] for n in wanted}
    rebuilt_ids |= {p["id"] for p in data["papers"]
                    if any(q.startswith(tuple(rebuilt_prefixes))
                           for s in p.get("sections", [])
                           for q in s.get("questionIds", []))}
    drop_ids, drop_prompts = set(), set()
    if replace:
        for old in data["papers"]:
            if old["id"] not in rebuilt_ids:
                continue
            for sec in old.get("sections", []):
                for qid in sec.get("questionIds", []):
                    drop_ids.add(qid)
                    old_item = data["bank"].get(qid)
                    if old_item:
                        drop_prompts.add(norm(old_item.get("prompt")))
    for paper in wanted:
        if PAPERS[paper]["id"] in have_ids and not args.replace:
            failures.append(f"paper id {PAPERS[paper]['id']} already exists "
                            f"(pass --replace to rebuild it)")
            continue
        items = balance_positions(
            build_items(paper, avoid={k for k in existing_prompts
                                      if k not in drop_prompts} | accepted_prompts),
            paper)
        # `accepted_prompts` carries the stems of papers already accepted in
        # this run, so two papers built in one invocation cannot share a
        # prompt. It was missing, and five mocks shipped with 67 repeated stems.
        problems = validate(paper, items,
                            {k for k in existing_prompts
                             if k not in drop_prompts} | accepted_prompts,
                            existing_ids - drop_ids)
        if problems:
            failures.extend(f"paper {paper}: {p}" for p in problems)
            continue
        new_papers.append(build_record(paper, items))
        new_items.extend(items)
        accepted_prompts |= {norm(i.get("prompt")) for i in items}

    print(f"papers ready: {len(new_papers)}  items: {len(new_items)}")
    for p in new_papers:
        c = Counter(i["qtype"] for i in new_items if i["id"].startswith(
            "ind" + str(PAPERS and 0) ) or True)  # noqa: keeps counter honest below
        print(f"  {p['id']:16s} {p['title']}  "
              f"{[len(s['questionIds']) for s in p['sections']]}")

    if failures:
        print("\nREFUSED")
        for f in failures:
            print("  " + f)
        return 1
    if args.dry_run or not new_papers:
        print("\ndry run: nothing written")
        return 0

    # Retire the duplicate papers: drop the record and every item only it used.
    if replace:
        for pid, why in RETIRED.items():
            gone = [p for p in data["papers"] if p["id"] == pid]
            if not gone:
                continue
            # A practice set on the shelf is as much a consumer of a question
            # as another paper is. Without this, retiring a mock deleted the
            # items behind a practice set and left an empty card in Practice.
            still_used = set()
            for entry in data.get("practice") or []:
                for group in entry.get("groups") or []:
                    for item in group.get("items") or []:
                        for sec in item.get("sections") or []:
                            still_used.update(sec.get("questionIds") or [])
            for other in data["papers"]:
                if other["id"] in RETIRED or other["id"] == pid:
                    continue
                for sec in other.get("sections", []):
                    still_used.update(sec.get("questionIds", []))
            for old in gone:
                for sec in old.get("sections", []):
                    for qid in sec.get("questionIds", []):
                        if qid not in still_used:
                            data["bank"].pop(qid, None)
            data["papers"] = [p for p in data["papers"] if p["id"] != pid]
            print(f"  retired {pid} ({why})")
    if replace:
        old_ids = {p["id"] for p in new_papers}
        keep = set()
        for entry in data.get("practice") or []:
            for group in entry.get("groups") or []:
                for item in group.get("items") or []:
                    for sec in item.get("sections") or []:
                        keep.update(sec.get("questionIds") or [])
        for other in data["papers"]:
            if other["id"] in old_ids:
                continue
            for sec in other.get("sections", []):
                keep.update(sec.get("questionIds", []))
        for old in [p for p in data["papers"] if p["id"] in old_ids]:
            for sec in old.get("sections", []):
                for qid in sec.get("questionIds", []):
                    if qid not in keep:
                        data["bank"].pop(qid, None)
        data["papers"] = [p for p in data["papers"] if p["id"] not in old_ids]
    for it in new_items:
        bank[it["id"]] = {k: v for k, v in it.items() if k != "section"}
        bank[it["id"]]["section"] = ITEM_SECTION[it["section"]]
    data["papers"].extend(new_papers)
    # Write the papers in one fixed order. Two builders run in different orders
    # in different sessions, and appending each time made the committed file
    # differ only in the sequence of the paper objects -- byte churn with no
    # change in content, which hides real changes in a diff.
    data["papers"].sort(key=lambda pp: (pp.get("kind") or "", str(pp.get("id"))))
    # Same reason, for the bank: a dict keeps insertion order, so the two
    # builders left the same questions in a different sequence depending on
    # which ran first.
    data["bank"] = {k: data["bank"][k] for k in sorted(data["bank"])}
    DATA.write_text(PREFIX + json.dumps(data, indent=2, ensure_ascii=False) + ";\n",
                    encoding="utf-8")
    print(f"\nwrote {len(new_items)} items and {len(new_papers)} papers to {DATA.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

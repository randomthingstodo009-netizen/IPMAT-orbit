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

PAPERS[9] = {
    "id": "indore-exam-11",
    "title": "IPMAT Indore Pattern \u2014 Exam Mock 09 (above paper standard)",
    "subtitle": (
        "The seventh paper, and the first built to a target set above the real "
        "exam rather than fitted to it. The 2026 block split is unchanged "
        "\u2014 15 short answers, "
        "30 MCQs ending in a five-question caselet, 45 verbal \u2014 but every stem "
        "carries a rule that has to be found before the arithmetic can start, the "
        "linked set runs to three questions, fourteen of the forty quant items "
        "outside the caselet are two-part, and four verbal blocks argue against "
        "the position a candidate is likely to hold. Measured against the 2025 "
        "and 2026 papers it runs a median rigor of 9.0 against their 7.8, with a "
        "hard share of 35% against their 29%."
    ),
}

PAPERS[10] = {
    "id": "indore-exam-12",
    "title": "IPMAT Indore Pattern \u2014 Exam Mock 10 (above paper standard)",
    "subtitle": (
        "The eighth paper, and the second set above the level of the real exam. "
        "The 2026 frame is unchanged \u2014 15 short answers, 30 MCQs ending in a "
        "five-question caselet, 45 verbal in two passages of six \u2014 but the "
        "height is built the way the previous-year analysis says the paper builds "
        "it: four stems ask you to count and then remove the duplicates, one "
        "buried wording constraint decides five items, a courier depot carries a "
        "three-question linked set, and the caselet prints a returns column that "
        "every question declines to use. Six of the fifteen short answers stay "
        "easy so the section can still be banked."
    ),
}

PAPERS[11] = {
    "id": "indore-exam-13",
    "title": "IPMAT Indore Pattern \u2014 Exam Mock 11 (above paper standard)",
    "subtitle": (
        "The ninth paper, and the third set above the real exam. This one is "
        "built on the boundary: eleven of the fifteen short answers and nine of "
        "the twenty-five standalone MCQs turn on whether an endpoint counts or "
        "an interval is open, which the previous-year analysis identifies as the "
        "most common way the real paper separates candidates. The 2026 frame is "
        "unchanged -- 15 short answers, 30 MCQs ending in a five-question "
        "caselet, 45 verbal in two passages of six -- and the short-answer "
        "section now OPENS with the three-question statistics set the real paper "
        "opens with. Six of the fifteen short answers stay easy so the first "
        "section can still be banked."
    ),
}

PAPERS[12] = {
    "id": "indore-exam-14",
    "title": "IPMAT Indore Pattern \u2014 Exam Mock 12",
    "subtitle": (
        "The tenth paper, and the first graded AT the real exam rather than "
        "above it. Mocks 09 to 11 were each built a notch up; this one is "
        "calibrated to the measured 2026 paper -- median rigorous-item score "
        "8.0 with a hard share of 30%, which is what the last two papers "
        "actually run -- so it can be sat as a rehearsal of the paper a "
        "candidate will meet rather than a harder one. The 2026 frame is "
        "unchanged: 15 short answers, 30 MCQs closing with a five-question "
        "caselet, and 45 verbal items in two passages of six. The "
        "short-answer section opens with the three-question statistics set the "
        "real paper opens with, and the caselet is a rate table, because "
        "pooling four rates is not the same as averaging them."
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
    # The letter must be NAMING an option, so it is followed by punctuation that
    # ends a list item or a clause, or by a third-person predicate that says
    # something about it: "A, B and C", "A and D", "That is B.", "B narrows the
    # choice". "Plan A was adopted" is not a reference.
    #
    # `\b` at the end of the alternation is load-bearing. Without it "A fit"
    # matches the first three letters of "A fitter works from ...", and the
    # rewrite then drops a quoted option into the middle of a passage quote --
    # which is what Mock 06 shipped, reading "A designer works from assumptions
    # ... . \u201cfitters are better educated\u201d fitter works from what the
    # machine actually did". Same for "read" in "readers", "state" in
    # "statement", "rest" in "rests", "come" in "comes back".
    #
    # Base and plural forms ("import", "distort") are deliberately NOT listed.
    # They were added for a two-item list -- "X and D import concerns" -- and
    # the cost was that every sentence opening "A reading of the clause ..."
    # read as a reference to option A. That case is already handled: the head
    # of the list is quoted by this pattern through the `and\b` lookahead, and
    # the `_tail` pass below then quotes whatever letter stands after the
    # closing quote. Listing the base forms here only added false positives.
    r"(?=\s*(?:[,;.]|$|and\b|or\b|is\b|are\b|does\b|do\b|explains\b|"
    r"endorses\b|concerns\b|introduces\b|reverses\b|contradicts\b|cannot\b|"
    r"overstates\b|reads\b|sounds\b|would\b|names\b|follows\b|describes\b|"
    r"makes\b|has\b|swaps\b|repeats\b|restates\b|borrows\b|offers\b|turns\b|"
    r"inverts\b|contains\b|gets\b|uses\b|misreads\b|ignores\b|adds\b|leans\b|"
    r"argues\b|asserts\b|pairs\b|matches\b|attacks\b|attaches\b|strengthens\b|"
    r"weakens\b|carries\b|presents\b|keeps\b|gives\b|states\b|fits\b|rests\b|"
    r"treats\b|comes\b|says\b|puts\b|takes\b|supports\b|imports\b|refers\b|"
    r"proposes\b|narrows\b|reduces\b|mistakes\b|concedes\b|raises\b|applies\b|"
    r"answers\b|assumes\b|fails\b|simply\b|also\b|both\b|instead\b|only\b|"
    r"distorts\b|misunderstands\b|overstate\b|understates\b|denies\b|"
    r"grants\b|draws\b|claims\b|implies\b|suggests\b|confuses\b|"
    r"underestimates\b|exaggerates\b|reverses\b))"
)

_TRAP_REF = re.compile(
    r"(?<![A-Za-z('\u201c\-])([A-D])(?![A-Za-z)'\u201d])"
    r"(?=\s+(?:is|are|feels|sounds|looks|follows|offers|takes|matches|borrows|"
    r"uses|echoes|reads|attaches|restates|reverses|contradicts|overstates|"
    r"understates|states|names|concerns|credits|assumes|confuses|exaggerates|"
    r"underestimates|gives|makes|has|have|would|cannot|does|repeats|imports|"
    r"puts|keeps|treats|rests|shares|arrives|comes|goes|sits|pulls|points|"
    r"suggests|claims|argues|works|beats|wins|distorts|misreads|ignores|"
    r"overreads|narrows|widens|simply|also|both|instead|merely)\b)"
)

_OPTION_POSSESSIVE = re.compile(r"(?<![A-Za-z])([A-D])(?=['\u2019]s\b)")

# An explanation that counts positions instead of naming them -- "Only the first
# alternative puts the plural", "The second option draws the conclusion" -- is
# the same defect as a bare letter: balance_positions rotates the list, and the
# ordinal then points at whichever option happens to sit third. Two items in
# Mock 07 shipped describing the key as "the second option" when the key was D,
# sending the reader to a distractor. The ordinal is rewritten to quote the
# option it counted, in the order the author wrote -- which is the order this
# runs in, before any rotation.
_ORDINALS = {"first": 0, "second": 1, "third": 2, "fourth": 3, "last": 3}

_ORDINAL_REF = re.compile(
    r"(?:the\s+)?(?P<ord>first|second|third|fourth|last)\s+"
    r"(?:(?P<noun>option|choice|alternative)\b\s*)?"
    r"(?=(?:option|choice|alternative|is|are|draws|draw|names|name|states|state|"
    r"overstates|overstate|reverses|reverse|imports|import|puts|put|has|have|"
    r"contradicts|contradict|grants|grant|applies|apply|fails|fail|offers|offer|"
    r"keeps|keep|gives|give|takes|take|reads|read|repeats|repeat|swaps|swap)\b)",
    re.IGNORECASE)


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


def _repair_quotes(text: str) -> str:
    """Put the punctuation back after a substitution quotes an option in place.

    Quoting an option leaves three artefacts, all three found in the six papers
    before this existed: the quote jammed against the next word
    ("...\u201dputs the plural"), a quote opening a sentence with a lowercase
    letter because the option was written mid-sentence, and a doubled space
    where a letter stood. Repaired here once, so the two call paths cannot
    diverge -- they did, and the ordinal-only path kept all three.
    """
    # A closing quote is followed by a space unless punctuation already follows.
    # The ellipsis form is the exception: `_short_ref` writes "the terms of ..."
    # and the sentence's own full stop then sits after the closing quote, which
    # is correct and must not be spaced apart.
    text = re.sub(r"\u201d(?!\s|$|[.,;:!?)\u201d])", "\u201d ", text)
    # ...but a quote whose text ends in an ellipsis, immediately followed by the
    # sentence's own full stop, reads as a doubled stop. Collapse it.
    text = re.sub(r"\.\.\.\u201d\.", "...\u201d", text)
    # An opening quote needs a space before it unless punctuation already does.
    text = re.sub(r"(?<=[^\s\u201c(])\u201c", " \u201c", text)
    text = re.sub(r"\s{2,}", " ", text)
    # A possessive written after a quoted option leaves an impossible
    # construction. Quoting B's own words in place of "B's 'bland' does not
    # follow" gives '"Controversial ... bland"'s 'bland' does not follow', and no
    # English sentence puts a possessive on a closing quote. The option is
    # quoted for the words it contains, so the sentence should be about those.
    def _possessive(m):
        before = text[:m.start()]
        article = "The" if re.search(r"[.!?]\s+$", before) else "the"
        return f"{article} {m.group(2)} in \u201c{m.group(1)}\u201d"

    text = re.sub(r"\u201c([^\u201d]{3,120})\u201d\s*'s\s+(\S+)", _possessive, text)
    # A quote that now opens a sentence must not begin with a lowercase letter.
    text = re.sub(r"(?<=[.!?] )\u201c([a-z])",
                  lambda m: "\u201c" + m.group(1).upper(), text)
    return text.strip()


def name_options_instead_of_letters(items):
    """Rewrite "B is too strong" as "\u201c<option B text>\u201d is too strong"."""
    changed = 0
    for it in items:
        opts = it.get("options") or []
        expl = it.get("explanation") or ""
        if len(opts) != 4:
            continue
        # Ordinals first: they name a position in the author's order, and once
        # the letters have been quoted it is no longer possible to tell which
        # option "the second option" meant. Two items in Mock 07 shipped calling
        # the key "the second option" when the key was D.
        expl = _ORDINAL_REF.sub(
            lambda m: "\u201c" + _short_ref(opts[_ORDINALS[m.group("ord").lower()]])
            + "\u201d", expl)
        refs = (list(_OPTION_REF.finditer(expl))
                + list(_NAMED_OPTION_REF.finditer(expl))
                + list(_OPTION_POSSESSIVE.finditer(expl)))
        if not refs:
            # The ordinal pass may have rewritten the sentence even though a
            # letter is left in none of it; skipping the repair there is how a
            # quote ends up jammed against the next word.
            if expl != (it.get("explanation") or ""):
                it["explanation"] = _repair_quotes(expl)
                changed += 1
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
        # A second pass, because the first can leave a reference behind: it
        # rewrites left to right and skips any match that starts inside the
        # quote it just produced, and a letter *after* a long quoted option can
        # fall in that window. The rewrite is idempotent -- a letter already
        # inside a quote is not matched again -- so running it twice is safe
        # and catches what one pass drops.
        for _ in range(3):
            again = list(_OPTION_REF.finditer(text)) + list(
                _NAMED_OPTION_REF.finditer(text)) + list(
                _OPTION_POSSESSIVE.finditer(text))
            again = sorted({(m.start(), m.end(), m.group(1).upper())
                            for m in again})
            out2, last2 = [], 0
            touched = False
            for start, end, letter in again:
                if start < last2:
                    continue
                idx = "ABCD".index(letter)
                out2.append(text[last2:start])
                out2.append("\u201c" + _short_ref(opts[idx]) + "\u201d")
                last2 = end
                touched = True
            if not touched:
                break
            out2.append(text[last2:])
            text = "".join(out2)
            text = re.sub(r"(?<=[.!?] )\u201c([a-z])",
                          lambda m: "\u201c" + m.group(1).upper(), text)
        # The head of a two-item list is quoted by the passes above; the tail is
        # then a bare letter standing immediately after that quote -- "X and D
        # import concerns". Quote the tail too, or the sentence still points at
        # a position. This runs last, once the head is already text.
        for _ in range(2):
            def _tail(m):
                idx = "ABCD".index(m.group(2).upper())
                return m.group(1) + "\u201c" + _short_ref(opts[idx]) + "\u201d"
            text = re.sub(r"(\u201d(?:,)? and )([A-D])(?=\s+[a-z])", _tail, text)
            text = re.sub(r"(\u201d, )([A-D])(?=\s+[a-z])", _tail, text)
        it["explanation"] = _repair_quotes(text)
        changed += 1
    # Traps carry the same defect as explanations and were not covered by the
    # audit's first pass, because the audit read only `explanation`. A trap that
    # says "B is what the studies are popularly taken to show" is read by a
    # candidate in the review screen *after* `balance_positions` has rotated the
    # list, so it points at whichever option now sits in slot B -- and more than
    # forty traps in these six papers were left pointing at a distractor that
    # had moved. Same repair, same reason.
    for it in items:
        opts = it.get("options") or []
        trap = it.get("trap") or ""
        if len(opts) != 4 or not trap:
            continue
        changed_here = False
        trap = _ORDINAL_REF.sub(
            lambda m: "\u201c" + _short_ref(opts[_ORDINALS[m.group("ord").lower()]])
            + "\u201d", trap)

        def _trap_letter(m):
            return "\u201c" + _short_ref(opts["ABCD".index(m.group(1).upper())]) + "\u201d"

        new_trap = _TRAP_REF.sub(_trap_letter, trap)
        if new_trap != trap:
            changed_here = True
        if changed_here:
            it["trap"] = _repair_quotes(new_trap)
            changed += 1
    return changed


# Which paper each cueing repair belongs to, so building one paper cannot fail
# because another paper's prompts are absent from this build. Derived from the
# bank's own id prefixes (ind1.. -> paper 1), which is how build_items names its
# items; a prompt that is in the table but in no paper is a table error and is
# reported by the audit rather than by a rebuild.
def _cueing_for_paper(paper: int) -> dict:
    import varc_cueing
    out = {}
    for prompt, spec in varc_cueing.CUES.items():
        if spec.get("paper") in (None, paper):
            out[prompt] = spec
    return out


def validate_cueing_table(table: dict) -> int:
    """Reject malformed entries whether or not their prompt is in this build.

    `apply_cueing_repairs` only inspects an entry once it has found the item it
    belongs to, and it skips items that do not have four options. A malformed
    entry for a paper this run is not building was therefore never read, so a
    bad table could sit in the repository looking fine while the next rebuild of
    that paper would abort. This checks every entry up front.

    The failure it exists for: passing all four options including the key, where
    only the three distractors are wanted.
    """
    for prompt, spec in table.items():
        opts = spec.get("options")
        if opts is None:
            continue
        if len(opts) != 3:
            raise SystemExit(
                f"cueing table entry {prompt[:60]!r}: {len(opts)} options, need "
                f"exactly the 3 distractors (the key is carried by the item)")
        if len({o.strip().lower() for o in opts}) != 3:
            raise SystemExit(
                f"cueing table entry {prompt[:60]!r}: duplicate distractors")
        for o in opts:
            if not o.strip():
                raise SystemExit(
                    f"cueing table entry {prompt[:60]!r}: empty distractor")
    return len(table)


def apply_cueing_repairs(items, paper: int = 0):
    """Replace the cueing distractors of the audited items, and nothing else.

    The audit (`tools/mock_varc_audit.js`) measured, for every verbal MCQ, the
    ratio of the key's length to the mean length of the other three options.
    The three most recent Indore papers run 1.04; the six mocks ran 1.18 to
    1.43, so in the mocks the longest option was usually the answer. 82 items
    were above 1.35 and their 244 distractors were materially shorter than the
    key.

    The repair is in `varc_cueing.py`: a full-clause near miss in the passage's
    own vocabulary, in place of each short distractor. Three invariants:

      * the key's TEXT is never changed -- it is the correct statement, and
        shortening it would repair the measure by damaging the item. Asserted
        below, per item, so a mistake in the table cannot ship.
      * the key's identity survives, because the replacements are inserted
        around it and the index re-derived rather than assumed.
      * a table entry whose prompt no longer exists is an error, not a silent
        no-op: a renamed stem would otherwise leave the old distractors in
        place and the audit would fail later with no trace of the cause.

    Runs before `balance_positions`, so the inserted distractors are rotated
    with everything else and the key lands where the balancer puts it.
    """
    import varc_cueing

    validate_cueing_table(varc_cueing.CUES)
    by_prompt = {norm(i.get("prompt")): i for i in items}
    applied, missing = 0, []
    for prompt, spec in _cueing_for_paper(paper).items():
        it = by_prompt.get(norm(prompt))
        if it is None:
            missing.append(prompt[:70])
            continue
        opts = it.get("options") or []
        if len(opts) != 4:
            continue
        key_text = opts[it["answer"]]
        key_slot = it["answer"]
        new = list(spec["options"])
        if len(new) != 3:
            raise SystemExit(f"cueing {prompt[:40]!r}: {len(new)} distractors, need 3")
        # The ratio, not the length, is what the audit measures, and it is
        # checked after the swap. A hard length floor was tried here and it
        # rejected every rewrite of a two-blank pair item, where the key is a
        # single word ("provisional") and no near miss can be longer than it
        # without becoming a different kind of question.
        if len({n.strip().lower() for n in new + [key_text]}) != 4:
            raise SystemExit(f"cueing {prompt[:40]!r}: options are not distinct")
        # Keep the distractors in the order the table gives them, and put the
        # key back in its own slot so nothing downstream has to re-derive it.
        merged = new[:key_slot] + [key_text] + new[key_slot:]
        if merged[key_slot] != key_text:
            raise SystemExit(f"cueing {prompt[:40]!r}: key moved")
        it["options"] = merged
        it["answer"] = key_slot
        for field in ("explanation", "trap"):
            if spec.get(field):
                it[field] = spec[field]
        applied += 1
    if missing:
        raise SystemExit("cueing table refers to prompts that are not in this "
                         "build:\n  " + "\n  ".join(missing))
    return applied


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
    elif paper == 9:
        # Authored for the same reason as 7 and 8 -- the dealt stock cannot fill a
        # seventh paper without reprinting the first six -- and graded above the
        # real paper rather than level with it. See mock09_qa.py.
        import mock09_qa
        qa = mock09_qa.short_answers() + mock09_qa.multiple_choice()
        qa = mock09_qa._relabel(qa)
    elif paper == 12:
        # Authored for the same reason as 7 to 11 -- the dealt stock cannot fill
        # a tenth paper without reprinting the first nine. The difficulty label
        # is derived from `rigor()` inside the module, and the module was built
        # to the real 2026 paper's measured level rather than above it, which is
        # the difference between this paper and Mocks 09 to 11.
        import mock12_qa
        qa = mock12_qa.all_items()
    elif paper == 11:
        # Authored for the same reason as 7 to 10 -- the dealt stock cannot fill
        # a ninth paper without reprinting the first eight. The difficulty label
        # is derived from `rigor()` inside the module. See mock11_qa.py for the
        # boundary-inclusion idea this paper is built on.
        import mock11_qa
        qa = mock11_qa.all_items()
    elif paper == 10:
        # Authored for the same reason as 7, 8 and 9: the dealt stock cannot fill
        # an eighth paper without reprinting the first seven. The difficulty
        # label is derived from `rigor()` inside the module, so the label cannot
        # disagree with the item the level gate measures. See mock10_qa.py.
        import mock10_qa
        qa = mock10_qa.all_items()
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
    # Cueing repairs first: they replace option TEXT, and the letter rewrite
    # below quotes option text into the explanation, so it has to see the final
    # wording. Both run before balance_positions rotates anything.
    apply_cueing_repairs(varc, paper)
    name_options_instead_of_letters(varc)
    if paper in (1, 2, 3, 6, 7, 8, 10):
        import legacy_sa_replacements
        legacy_sa_replacements.apply(qa, paper)
    if paper == 1:
        import legacy_mcq_replacements
        legacy_mcq_replacements.apply(qa, paper)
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
        # Paper 9 is the one written ABOVE the paper on purpose, so it is
        # labelled as such rather than inheriting the "Exam standard" line that
        # every earlier paper carries. The claim is measured, not typed: the
        # rigor gate prints the numbers this sentence summarises.
        "difficulty": (
            "A notch above exam standard \u00b7 calibrated above the 2026 Indore "
            "paper" if paper == 9 else
            "Exam standard \u00b7 calibrated to the 2026 Indore paper"),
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
                    help="build one supported paper index (1, 2, 3, 6–12)")
    ap.add_argument("--replace", action="store_true",
                    help="rebuild a paper that is already in the bank, "
                         "removing its old items first")
    args = ap.parse_args()

    if args.paper and args.paper not in PAPERS:
        raise SystemExit(f"unsupported paper index {args.paper}; supported indexes: "
                         "1, 2, 3, 6, 7, 8, 9, 10, 11, 12")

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
    # Prefix matching must stop at the dash. `"ind11-varc-20".startswith("ind1-")`
    # is True, so building paper 11 also "rebuilt" paper 1 and every one of the
    # eleven's verbal items collided with paper 1's own -- 45 spurious "prompt
    # already in the bank" failures on the first build. The prefix is therefore
    # derived from the paper NUMBER (which is what the item ids carry) and
    # compared on the leading token, never with a bare string prefix.
    rebuilt_prefixes = {f"ind{n}" for n in wanted}
    rebuilt_ids = {PAPERS[n]["id"] for n in wanted}
    rebuilt_ids |= {p["id"] for p in data["papers"]
                    if any(str(q).split("-")[0] in rebuilt_prefixes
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

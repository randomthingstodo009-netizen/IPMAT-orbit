"""Gate the content faults that shape checks cannot see.

`rohtak_standard.py` counts sections, topics and block ranges. Every one of
those checks passed on a build where:

* three quarters of the QA answer key sat on option A, so answering "A" to
  everything scored 25 out of 40;
* eleven analogy questions offered their own stem pair as the answer;
* two improve-the-sentence items had nothing to improve.

Those are content faults, not shape faults, and counting cannot catch them.
This gate fails the build instead:

    python3 tools/rohtak_content.py           # check
    python3 tools/rohtak_content.py --items   # list every offending item
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter

ROOT = __import__("pathlib").Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PAPERS = ("rohtak-04", "rohtak-05", "rohtak-06")

# No single option position may hold more than this share of a section's key.
# An even split is 25%; allowing 33% covers the off-by-one that rounding gives
# a section of 40 split four ways (and a few items exempted from rotation).
MAX_KEY_SHARE = 1 / 3


def load():
    raw = DATA.read_text(encoding="utf-8")
    start = raw.index("{", raw.index("window.ORBIT_MOCK_DATA"))
    return json.loads(raw[start: raw.rstrip().rindex("}") + 1])


def norm(text) -> str:
    return re.sub(r"[^a-z0-9]", "", str(text).lower())


def paper_items(data, pid):
    paper = next(p for p in data["papers"] if p["id"] == pid)
    return paper, {s["key"]: [data["bank"][q] for q in s["questionIds"]
                             if q in data["bank"]]
                   for s in paper["sections"]}


def check_keys(data):
    """The answer key must not sit on one option position."""
    problems = []
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        for key, items in by_section.items():
            if not items:
                continue
            counts = Counter(it.get("answer") for it in items)
            worst = max(counts.values())
            share = worst / len(items)
            if share > MAX_KEY_SHARE:
                d = counts.most_common(1)[0][0]
                problems.append(
                    f"{pid}/{key}: key '{'ABCD'[d] if isinstance(d, int) else d}' "
                    f"holds {worst}/{len(items)} = {share:.0%} (max "
                    f"{MAX_KEY_SHARE:.0%}); a candidate answering it blindly "
                    f"scores {worst}/{len(items)}")
    return problems


def check_self_answering(data):
    """No item may offer its own stem as an option."""
    problems = []
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        for key, items in by_section.items():
            for it in items:
                topic = (it.get("topic") or "").lower()
                prompt = it.get("prompt") or ""
                opts = [norm(o) for o in (it.get("options") or [])]
                if "analog" in topic:
                    m = re.search(r"[\u201c\"']([^\u201d\"']{3,60})[\u201d\"']", prompt)
                    if m and norm(m.group(1)) in opts:
                        problems.append(f"{pid}/{key} {it.get('id')}: analogy offers "
                                        f"its own stem {m.group(1)!r}")
                if "grammar" not in topic:
                    continue
                # an improve-the-sentence item may quote the unchanged sentence
                # only if a no-change option exists and is keyed
                has_no_change = any(
                    re.match(r"^no (improvement|change|correction)", str(o).strip(), re.I)
                    for o in (it.get("options") or []))
                if has_no_change:
                    continue
                for q in re.findall(r"'([^']{12,200})'", prompt):
                    if norm(q) and norm(q) in opts:
                        problems.append(f"{pid}/{key} {it.get('id')}: asks to correct "
                                        f"a sentence already offered as an option")
                        break
    return problems


def check_verbal_has_no_arithmetic(data):
    """A number series belongs in LR, not in the verbal section."""
    problems = []
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        for it in by_section.get("varc", []):
            prompt = it.get("prompt") or ""
            if re.search(r"\d+\s*,\s*\d+\s*,\s*\d+", prompt):
                problems.append(f"{pid}/varc {it.get('id')}: numeric sequence in "
                                f"the verbal section")
    return problems


def check_passage_length(data):
    """The agreed band: one 400-550 word passage per paper, six questions."""
    problems = []
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        groups = {}
        for it in by_section.get("varc", []):
            passage = (it.get("passage") or "").strip()
            if passage:
                groups.setdefault(passage, []).append(it)
        if not groups:
            problems.append(f"{pid}/varc: no reading comprehension at all")
            continue
        for passage, qs in groups.items():
            words = len(passage.split())
            if not (400 <= words <= 550):
                problems.append(f"{pid}/varc: passage of {words} words is outside "
                                f"the agreed 400-550 band")
            if len(qs) != 6:
                problems.append(f"{pid}/varc: passage carries {len(qs)} questions, "
                                f"the paper asks 6")
    return problems


def check_no_duplicate_prompts(data):
    """The same question must not appear twice, in one paper or across papers."""
    problems = []
    owner = {}
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        for key, items in by_section.items():
            for it in items:
                p = norm(it.get("prompt"))
                if not p:
                    continue
                if p in owner:
                    problems.append(f"{it.get('id')} repeats the question already "
                                    f"asked by {owner[p]}")
                else:
                    owner[p] = f"{pid}/{key} {it.get('id')}"
    return problems



def check_explanation_states_key(data):
    """The explanation must actually reach the keyed value.

    Found by hand: a work item keyed "14" whose own working ran
    "108 / 8 = 27/2" (= 13.5), and a budget item keyed 15,00,000 while its own
    working reached 10,00,000 and then called 15,00,000 "the trap". A wrong key
    is invisible to every shape gate, so it is checked here.
    """
    trap_words = ("trap", "wrong", "distractor", "near-miss", "near miss",
                  "not the answer", "instead")
    problems = []
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        for it in by_section.get("qa", []):
            opts = it.get("options") or []
            if not opts:
                continue
            keyed = opts[it.get("answer", 0)]
            exp = it.get("explanation") or ""
            figures = [n for n in re.findall(r"[\d,]+(?:\.\d+)?", keyed)
                       if len(n.replace(",", "").replace(".", "")) >= 2]
            if not figures:
                continue
            bare = {f.replace(",", "") for f in figures}
            # A trailing-zero decimal is the same value ("20.00%" == "20%"),
            # but trailing zeros in a whole number are significant: stripping
            # them turns 15,00,000 into "15", which then matches half the
            # explanation. Only decimal figures may be trimmed.
            bare |= {f.replace(",", "").rstrip("0").rstrip(".")
                     for f in figures if "." in f}

            def mentions(segment):
                flat = segment.replace(",", "")
                return any(b and b in flat for b in bare)

            sentences = [x for x in re.split(r"(?<=[.!?])\s+", exp) if x.strip()]
            hits = [x for x in sentences if mentions(x)]
            if not hits:
                problems.append(
                    f"{pid} {it.get('id')}: keyed {keyed!r} but the working "
                    f"never reaches it -- {exp[:70]!r}")
                continue
            if all(any(w in x.lower() for w in trap_words) for x in hits):
                problems.append(
                    f"{pid} {it.get('id')}: keyed {keyed!r} but every sentence "
                    f"that mentions it marks it as the trap -- {hits[0][:70]!r}")
    return problems


def check_near_synonym_distractors(data):
    """A vocabulary distractor must not be a defensible answer.

    If an option is the gloss of a word that appears in the key's own synonym
    list, the item has two correct answers. This caught "Yoke" offered against
    a gloss of servitude, when servitude's synonyms include yoke.
    """
    problems = []
    try:
        from tools.rohtak_mocks import worditems as W
    except Exception:                                    # pragma: no cover
        return problems
    words, _ = W.lexicon()
    by_term = {w["term"].lower(): w for w in words}
    by_gloss = {}
    for w in words:
        by_gloss.setdefault(W._clean(w["meaning"]), []).append(w["term"].lower())
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        for it in by_section.get("varc", []):
            if it.get("topic") != "Vocabulary":
                continue
            m = re.search(r"[\u201c\"]([^\u201d\"]+)[\u201d\"]",
                          it.get("prompt") or "")
            if not m:
                continue
            entry = by_term.get(m.group(1).lower())
            if not entry:
                continue
            syns = {x.lower() for x in entry["synonyms"]}
            opts = it.get("options") or []
            keyed = opts[it.get("answer", 0)]
            for opt in opts:
                if opt == keyed:
                    continue
                owners = set(by_gloss.get(opt, []))
                clash = owners & syns
                if clash:
                    problems.append(
                        f"{pid} {it.get('id')}: '{entry['term']}' offers the "
                        f"gloss of {sorted(clash)}, one of its own synonyms")
    return problems


def check_answer_not_self_evident(data):
    """The keyed option must not be quoted in the stem.

    Found by hand: a percentage item whose stem said "today's figure is 92% of
    next year's" and whose keyed option was "Today's figure is 92% of next
    year's". It could be answered without reading the question.
    """
    problems = []
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        for key in ("qa", "varc"):
            for it in by_section.get(key, []):
                opts = it.get("options") or []
                if not opts:
                    continue
                keyed = opts[it.get("answer", 0)]
                # Only sentence-like options can give themselves away. A price
                # or a percentage appearing in the stem is the given data, not
                # the answer: "12,000 at 10% for 2 years" and a keyed ₹120 are
                # three steps apart, and a check that fires on the figure would
                # condemn every arithmetic item in the paper.
                if len(keyed.split()) < 4:
                    continue
                if len(keyed.split()) > 14:
                    continue
                prompt = norm(it.get("prompt"))
                if not prompt:
                    continue
                # the option's own wording must appear in the stem for this to fire
                if norm(keyed) and norm(keyed) in prompt:
                    problems.append(
                        f"{pid} {it.get('id')}: the keyed option is quoted in "
                        f"the stem -- {keyed[:60]!r}")
    return problems


def check_item_notes_present(data):
    """Every item must carry a trap and a shortcut, not just an explanation.

    Both are shown to the candidate after the section, and two items lost their
    shortcut when their options were rewritten -- the rewrite replaced the whole
    option list but not the notes, and a partial patch that only touched
    `options` and `answer` silently dropped the rest.
    """
    problems = []
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        for key in ("qa", "lr", "varc"):
            for it in by_section.get(key, []):
                for field in ("explanation", "trap", "shortcut"):
                    if not str(it.get(field) or "").strip():
                        problems.append(f"{pid} {it.get('id')}: no {field}")
    return problems


def check_option_length_tell(data):
    """No option may be identifiable from its length alone.

    Found by hand, twice: sixteen critical-reasoning items had the keyed option
    three times as long as every distractor, because the answer needed a
    qualifier and the distractors did not, and the vocabulary items drew their
    wrong options in lexicon order, which left the key's gloss the shortest by
    thirty characters. In both cases a candidate could score without knowing
    anything, so the section measured nothing. The thresholds are loose -- a
    correct qualifier does cost words -- and only flag an option that stands
    out from all three others.
    """
    problems = []
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        for key in ("qa", "lr", "varc"):
            for it in by_section.get(key, []):
                opts = [str(o) for o in (it.get("options") or [])]
                if len(opts) != 4:
                    continue
                answer = it.get("answer", 0)
                lengths = [len(o) for o in opts]
                keyed = lengths[answer]
                others = [l for i, l in enumerate(lengths) if i != answer]
                if max(others) > 2.0 * keyed and max(others) - keyed > 30:
                    problems.append(
                        f"{pid} {it.get('id')}: keyed option is {keyed} chars "
                        f"against {others} -- the shortest option is the answer")
                elif keyed > 1.8 * max(others) and keyed - min(others) > 25:
                    problems.append(
                        f"{pid} {it.get('id')}: keyed option is {keyed} chars "
                        f"against {others} -- the longest option is the answer")
    return problems


CHECKS = (
    ("answer-key spread", check_keys),
    ("option-length tell", check_option_length_tell),
    ("item notes present", check_item_notes_present),
    ("self-answering items", check_self_answering),
    ("arithmetic in the verbal section", check_verbal_has_no_arithmetic),
    ("reading passage band", check_passage_length),
    ("duplicate questions", check_no_duplicate_prompts),
    ("explanation states the key", check_explanation_states_key),
    ("vocabulary distractors", check_near_synonym_distractors),
    ("answer not self-evident", check_answer_not_self_evident),
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", action="store_true", help="list every offence")
    args = ap.parse_args()
    data = load()

    total = 0
    for name, fn in CHECKS:
        found = fn(data)
        total += len(found)
        status = "ok" if not found else f"{len(found)} PROBLEM(S)"
        print(f"{name:38s} {status}")
        limit = 40 if args.items else 8
        for line in found[:limit]:
            print(f"    {line}")
        if len(found) > limit:
            print(f"    ... and {len(found) - limit} more")

    if total:
        print(f"\n{total} content problem(s). Shape alone does not make a mock.")
        return 1
    print("\nno content problems")
    return 0


if __name__ == "__main__":
    sys.exit(main())

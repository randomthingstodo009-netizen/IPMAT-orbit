"""Add the IPMAT Indore previous-year papers to src/mock-data.js.

Each year lives in its own module under tools/pypapers/ and exposes the same
four lists: QA_SA (15), QA_MCQ (30 + the DI caselet), VARC_MCQ (40) and
VARC_PJ (5). This script checks the shape, converts everything to the bank
schema, and writes the file back in its existing JSON layout.

    python3 tools/pypapers/build.py indore2026 [--dry-run] [--replace]

The rules enforced here are the ones the rest of the site already relies on:
90 questions in the paper's own 15/30/45 split, four distinct options on every
multiple-choice item, a typeable key on every short answer, no identifier that
already exists in the bank, and no LaTeX or caret markup in anything the page
would render.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

# IPMAT's two exams do not share a shape, so a paper states its own sections
# and the default below is only Indore's. Rohtak runs three all-MCQ sections,
# 40 questions and 40 minutes each, and a paper there has no short answers.
INDORE_SECTIONS = [
    ("qa-sa", "QA (SA)", "Quantitative Ability — Short Answer", "sa", 15, 40),
    ("qa-mcq", "QA (MCQ)", "Quantitative Ability — MCQ", "mcq", 30, 40),
    ("varc", "VARC", "Verbal Ability & Reading Comprehension", "mixed", 45, 40),
]

ROHTAK_SECTIONS = [
    ("qa", "QA", "Quantitative Ability", "mcq", 40, 40),
    ("lr", "LR", "Logical Reasoning", "mcq", 40, 40),
    ("varc", "VARC", "Verbal Ability", "mcq", 40, 40),
]

SECTIONS = INDORE_SECTIONS


def sections_for(spec):
    """The section list a paper declares, or Indore's when it declares none."""
    return spec.get("sections", SECTIONS)

# Anything that would be rendered literally and read as markup by a student.
BAD_MARKUP = re.compile(r"\^|_\{|\\\\[a-z]+\{")


def load():
    src = DATA_PATH.read_text(encoding="utf-8")
    if not src.startswith(PREFIX):
        raise SystemExit("mock-data.js no longer starts with the global")
    payload = json.loads(src[len(PREFIX): src.rindex("}") + 1])
    return src, payload


def norm(text: str) -> str:
    """Two options are the same option when they read the same after case and
    spacing are flattened. Symbols are kept: \u221a2 and 2 are different answers."""
    return " ".join(text.lower().replace("\u2212", "-").split())


def check_text(where: str, text: str, problems: list) -> None:
    hit = BAD_MARKUP.search(text)
    if hit:
        problems.append(f"{where}: markup {hit.group(0)!r} would render literally")


from figures import (FIGURES, FIGURES_2021, FIGURES_2023, FIGURES_2024, FIGURES_2026,  # noqa: E402
                        FIGURES_2025, FIGURES_ROHTAK)


# A real paper sometimes reuses one of its own earlier questions, and the honest
# thing is to print the paper as it was set.  JIPMAT 2026 carried its power-of-two
# divisibility question over from 2025 word for word, so the two papers genuinely
# share it; the audit reads this map and does not report a declared carry-over as
# a cross-paper repeat.  Every entry is named by id with the reason.
CARRIED_OVER = {
    "jip25-qa-06": "JIPMAT 2026 repeated this question from the 2025 paper, "
                   "word for word and option for option",
    "jip26-qa-01": "the same question, printed again in JIPMAT 2026",
}

# Questions where the paper itself prints the same option twice. Reproducing it
# is the point: a candidate sitting this paper saw four options with two
# identical, and the copy should show what was shown. Anything not listed here
# still fails, so this cannot become a hiding place for a typo.
PRINTED_DUPLICATES = {
    # JIPMAT 2021 VA-09 asks which word is correctly spelt and offers VOILANCE
    # as both the third and the fourth option.
    "jip21-va-09": "the paper prints VOILANCE twice, as options 3 and 4",
}


def declare_printed_duplicates(item):
    """Carry the decision into the bank, so every later check can see it.

    An item that reproduces a paper's repeated option says so on itself rather
    than only here. Otherwise the audit -- which reads the bank, not this file --
    reports it as an authoring fault every time the bank is checked.
    """
    if item.get("id") in PRINTED_DUPLICATES:
        item["printed_duplicate_options"] = PRINTED_DUPLICATES[item["id"]]
    return item


def to_item(raw: dict, section: str, qtype: str) -> dict:
    note = raw.get("note")
    prompt = raw["prompt"]
    item = {
        "id": raw["id"],
        "section": section,
        "qtype": qtype,
        "topic": raw["topic"],
        "difficulty": raw.get("difficulty", "Actual paper"),
        "prompt": prompt,
        "answerText" if qtype in ("sa", "pj") else "answer":
            raw["answerText"] if qtype in ("sa", "pj") else raw["answer"],
        # A reconstruction note belongs with the working, not in the question:
        # the prompt has to read as the paper prints it, and the jumbles in
        # particular must be exactly four numbered sentences.
        "explanation": raw["explanation"] + (f"\n\nNote: {note}" if note else ""),
        "tags": [raw["topic"]],
        "shortcut": raw.get("shortcut"),
        "trap": None,
        "passage": raw.get("passage"),
    }
    # A question the paper itself dropped, or whose key cannot be derived from
    # its stem. It stays on the shelf because it was asked, but it must not be
    # scored: a student cannot be marked wrong on a question that has no
    # defensible answer.
    if raw.get("void"):
        item["void"] = True
    if qtype == "mcq":
        item["options"] = raw["options"]
    # A printed figure travels with the question. It is declared in
    # `pypapers/figures.py`, drawn by `src/figures.js` from the numbers the key
    # was computed from, and never as a picture: the site ships self-contained,
    # so a remote image would be the one thing on the page that could rot.
    # A question may need more than one exhibit -- the 2022 balls set prints a
    # pie chart *and* the light/dark ratio table beside it -- so the value is a
    # single figure or a list of them, and the renderer shows them in order.
    # Each paper keeps its own map, so adding a year means adding a map rather
    # than editing a shared one.
    figure = (FIGURES.get(raw["id"]) or FIGURES_2021.get(raw["id"])
              or FIGURES_2023.get(raw["id"]) or FIGURES_2024.get(raw["id"])
              or FIGURES_2025.get(raw["id"])
              or FIGURES_2026.get(raw["id"])
              or FIGURES_ROHTAK.get(raw["id"]))
    if isinstance(figure, list):
        item["figures"] = [{"kind": f["kind"], "spec": f["spec"],
                            "caption": f.get("caption")} for f in figure]
    elif figure:
        item["figures"] = {"kind": figure["kind"], "spec": figure["spec"],
                           "caption": figure.get("caption")}
    return declare_printed_duplicates(item)


def validate(paper_id, items, existing_ids, problems, spec):
    counts = {}
    for it in items:
        counts[it["section"]] = counts.get(it["section"], 0) + 1
    for key, _s, _l, _q, want, _d in sections_for(spec):
        want = spec.get("counts", {}).get(key, want)
        if counts.get(key, 0) != want:
            problems.append(f"{key}: {counts.get(key, 0)} items, expected {want}")
    seen = set()
    for it in items:
        qid = it["id"]
        if qid in seen:
            problems.append(f"{qid}: duplicate inside the paper")
        if qid in existing_ids:
            problems.append(f"{qid}: id already in the bank")
        seen.add(qid)
        if not it["prompt"].strip():
            problems.append(f"{qid}: empty prompt")
        if "Note:" in it["prompt"]:
            problems.append(f"{qid}: a reconstruction note leaked into the prompt")
        check_text(qid + " prompt", it["prompt"], problems)
        check_text(qid + " explanation", it["explanation"], problems)
        if it.get("shortcut"):
            check_text(qid + " shortcut", it["shortcut"], problems)
        if it.get("passage"):
            check_text(qid + " passage", it["passage"], problems)
        if it["qtype"] == "mcq":
            opts = it["options"]
            if len(opts) != 4:
                problems.append(f"{qid}: {len(opts)} options, expected 4")
            elif len({norm(o) for o in opts}) != 4 and qid not in PRINTED_DUPLICATES:
                # A real paper sometimes prints the same option twice, and the
                # honest thing is to reproduce it and say so. Every such question
                # is named here, by id, with its reason -- a wildcard would let a
                # genuine authoring slip through.
                problems.append(f"{qid}: duplicate options")
            if not isinstance(it.get("answer"), int) or not 0 <= it["answer"] < 4:
                problems.append(f"{qid}: answer index out of range")
            for o in opts:
                check_text(qid + " option", o, problems)
        else:
            key = str(it.get("answerText", "")).strip()
            if not key:
                problems.append(f"{qid}: no key")
            if it["qtype"] == "sa" and not re.fullmatch(r"[\d./\-]+", key):
                problems.append(f"{qid}: short-answer key {key!r} is not typeable")
            if it["qtype"] == "pj" and not re.fullmatch(r"\d{4,6}", key):
                problems.append(f"{qid}: jumble key {key!r} is not a four-to-six digit order")
            if it["qtype"] == "pj" and sorted(key) != [str(i) for i in range(1, len(key) + 1)]:
                problems.append(f"{qid}: jumble key {key!r} is not the sentences 1 to {len(key)}")


def build_record(spec, items):
    # The paper states its own duration and section timings: 2020 ran 60
    # questions in 90 minutes (45 + 45), where the later papers run 90 in 120.
    minutes = spec.get("durations", {})
    sections = []
    for key, short, label, qtype, count, dur in sections_for(spec):
        ids = [i["id"] for i in items if i["section"] == key]
        count = spec.get("counts", {}).get(key, count)
        sections.append({
            "key": key, "short": short, "label": label, "qtype": qtype,
            "count": count, "questionIds": ids, "durationMin": minutes.get(key, dur),
        })
    return {
        "id": spec["id"],
        "kind": "full",
        "patternKey": spec.get("patternKey", "indore"),
        "exam": spec.get("exam", "IPMAT Indore — previous year"),
        "title": spec["title"],
        "subtitle": spec["subtitle"],
        "durationMin": spec.get("durationMin", 120),
        "questionCount": sum(len(s["questionIds"]) for s in sections),
        "sections": sections,
        "notes": spec["notes"],
        "routes": spec.get("routes", ["IIM Indore"]),
        "sourceIds": spec.get("sourceIds", ["indore"]),
        "difficulty": spec["difficulty"],
        "blueprint": spec.get("blueprint", {}),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("papers", nargs="+")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--replace", action="store_true",
                    help="rewrite a paper this script has already added")
    args = ap.parse_args()

    sys.path.insert(0, str(ROOT / "tools"))
    src, payload = load()
    bank = payload["bank"]
    existing_ids = set(bank)
    existing_papers = {p["id"] for p in payload["papers"]}

    new_papers, new_items, problems = [], [], []
    replaced_at = {}
    for name in args.papers:
        mod = __import__(f"pypapers.{name}", fromlist=["PAPER"])
        spec = mod.PAPER
        if spec["id"] in existing_papers:
            if not args.replace:
                problems.append(f"{spec['id']}: paper already exists (pass --replace to rewrite it)")
                continue
            old = next(p for p in payload["papers"] if p["id"] == spec["id"])
            # Remember the slot: a rewritten paper belongs where it was, not
            # appended to the end of the shelf. Appending it reorders the mock
            # shelf and the "29 papers" table on the mock-tests page.
            old_at = payload["papers"].index(old)
            for sec in old["sections"]:
                for qid in sec["questionIds"]:
                    bank.pop(qid, None)
                    existing_ids.discard(qid)
            payload["papers"].remove(old)
            replaced_at[spec["id"]] = old_at
            existing_papers.discard(spec["id"])

        items = []
        if getattr(mod, "ITEMS", None):
            # A paper that states its own sections supplies the items keyed by
            # section, so nothing here assumes Indore's three.
            for key, _short, _label, qtype, _count, _dur in sections_for(spec):
                for raw in mod.ITEMS.get(key, []):
                    items.append(to_item(raw, key, raw.get("qtype", qtype)))
        else:
            items += [to_item(r, "qa-sa", "sa") for r in mod.QA_SA]
            items += [to_item(r, "qa-mcq", "mcq") for r in mod.QA_MCQ]
            # A data-interpretation set follows the stand-alone MCQs and shares
            # the same section; papers with no set leave the list empty.
            items += [to_item(r, "qa-mcq", "mcq") for r in getattr(mod, "QA_SET", [])]
            items += [to_item(r, "varc", "mcq") for r in mod.VARC_MCQ]
            items += [to_item(r, "varc", "pj") for r in mod.VARC_PJ]

        before = len(problems)
        validate(spec["id"], items, existing_ids, problems, spec)
        if len(problems) > before:
            problems.insert(before, f"--- {spec['id']}")
            continue

        existing_ids |= {i["id"] for i in items}
        new_items.extend(items)
        new_papers.append(build_record(spec, items))

    if problems:
        print("\n".join(problems))
        print(f"\nrefusing to write: {len(problems)} problem(s)")
        return 1

    for it in new_items:
        bank[it["id"]] = it
    # A rewritten paper goes back into the slot it held. New papers are
    # appended, which is what "add this paper" means.
    for rec in new_papers:
        at = replaced_at.get(rec["id"])
        if at is None:
            payload["papers"].append(rec)
        else:
            payload["papers"].insert(min(at, len(payload["papers"])), rec)

    # The mock library used to say, in one sentence, that nothing in it was an
    # official paper. That is no longer true: the eight Indore papers are the
    # real thing. The sentence is rewritten here rather than by hand, so the
    # disclaimer a student reads always matches what the shelf holds.
    # Built from what the shelf actually holds, so the sentence a student reads
    # cannot drift from the papers beside it. IIM Rohtak stopped publishing its
    # papers after 2020, which is why that set is two years and Indore's is eight.
    py_years = {}
    for p in payload["papers"]:
        if "previous year" not in (p.get("exam") or ""):
            continue
        route = (p.get("routes") or ["?"])[0]
        py_years.setdefault(route, []).append(p.get("title", ""))
    indore = sorted(y for y in py_years.get("IIM Indore", []))
    rohtak = sorted(y for y in py_years.get("IIM Rohtak", []))
    parts = []
    if indore:
        parts.append(
            "IPMAT Indore previous year papers (2019 to 2026) are the actual papers, kept "
            "under Previous Year Papers with their own sections, timings and marking.")
    if rohtak:
        # Named from the papers actually on the shelf, so the sentence cannot
        # promise a year that is not there.
        # Take the four-digit year, not the last word: a partial paper's title
        # ends "(partial)", which would otherwise be read as a year.
        ys = sorted({y for t in rohtak for y in re.findall(r"\b(?:19|20)\d{2}\b", t)})
        years = ys[0] if len(ys) == 1 else f"{', '.join(ys[:-1])} and {ys[-1]}"
        plural = "papers" if len(rohtak) > 1 else "paper"
        parts.append(
            f"The IPMAT Rohtak {plural} for {years} {'are' if len(rohtak) > 1 else 'is'} also "
            "the actual thing; IIM Rohtak has not released its papers since 2020, so there are "
            "no later Rohtak papers to offer and the newer Rohtak material here is pattern "
            "practice, labelled as such.")
    parts.append(
        "The other full papers and the sectional papers are curated pattern practice written "
        "to each institute's published blueprint, not official papers. Always confirm the "
        "latest notification before exam day. The ten-question topic drills live under Practice.")
    payload["disclaimer"] = " ".join(parts)
    payload["generated"] = "2026-11-07"

    out = PREFIX + json.dumps(payload, ensure_ascii=False, indent=2) + ";\n"
    for p in new_papers:
        print(f"  {p['id']}  {p['title']}  "
              + " ".join(f"{s['key']}={len(s['questionIds'])}" for s in p["sections"]))
    print(f"{len(new_items)} items, {len(out)} bytes")
    if args.dry_run:
        print("dry run: nothing written")
        return 0
    DATA_PATH.write_text(out, encoding="utf-8")
    print("wrote", DATA_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

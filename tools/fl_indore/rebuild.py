"""Build the Indore paper list from the modules under tools/fl_indore.

The paper list used to be assembled by hand, paper by paper, with the same
serialisation written four different times. This module states the list in one
place, in the order the library shows it, and rebuild.py does the writing.

Order: exam-standard pattern mocks first (newest first), then the real
previous-year papers, which the pypapers builder appends separately.

A module is included here only if its paper is up to exam standard. The rule is
the one the real 2019-2026 papers set:

  verbal   12 comprehension questions over three passages of 300-555 words,
           300-350 other items, and five typed para-jumbles;
  quant    a data-interpretation caselet of five in the MCQ block;
  keys     every short-answer key typeable on the exam's number pad;
  answer   no two questions sharing a prompt shape, and no duplicate.

Anything that fails that rule stays out of the library until it is rewritten.
"""
from __future__ import annotations

from fl_indore import p3, p4

# Newest first: Exam Mock 02, then Exam Mock 01. A module listed here must pass
# every rule below before rebuild.py will write the bank.
PAPERS = [p4.PAPER, p3.PAPER]


# ---------------------------------------------------------------- house rules
# What "up to exam standard" means, measured against the 2019-2026 papers
# rather than against taste. Every check below is one the real papers pass.

import re as _re
from collections import Counter as _Counter

PROMPT_FLOOR = 19               # shortest standalone verbal item in any real paper
PASSAGE_BAND = (300, 555)       # real passages run 300 to 555 words
RC_PER_PAPER = 12               # real papers: two or three passages, 12 comprehension items
PJ_PER_PAPER = 5                # five typed jumbles, in every paper from 2021 on
DI_PER_PAPER = 5                # one data-interpretation caselet of five


def _words(text):
    return len((text or "").split())


def check_paper(paper, items, existing_ids):
    """Every reason this paper must not ship, in the words the fix would use."""
    bad = []
    if len(items) != 90:
        bad.append(f"{len(items)} questions, not 90")
    counts = _Counter(i["section"] for i in items)
    for key, want in (("qa-sa", 15), ("qa-mcq", 30), ("varc", 45)):
        if counts.get(key, 0) != want:
            bad.append(f"{key}: {counts.get(key, 0)} questions, expected {want}")

    # A paper cut from another paper fails here: an id can only mean one thing.
    ids = [i["id"] for i in items]
    for qid, n in _Counter(ids).items():
        if n > 1:
            bad.append(f"{qid}: used twice")
        if qid in existing_ids:
            bad.append(f"{qid}: id already in the bank")

    for it in items:
        qid = it["id"]
        if not (it.get("explanation") or "").strip():
            bad.append(f"{qid}: no worked solution")
        if it["qtype"] == "mcq":
            opts = it.get("options") or []
            if len(opts) != 4:
                bad.append(f"{qid}: {len(opts)} options")
            if not isinstance(it.get("answer"), int) or not 0 <= it["answer"] < 4:
                bad.append(f"{qid}: key out of range")
        else:
            key = str(it.get("answerText", "")).strip()
            if it["qtype"] == "sa" and not _re.fullmatch(r"[\d./\-]+", key):
                bad.append(f"{qid}: short-answer key {key!r} is not typeable")
        # A prompt or solution that renders caret markup or LaTeX is not shippable.
        for field in ("prompt", "explanation", "shortcut"):
            text = it.get(field) or ""
            if "^" in text or _re.search(r"\\[a-z]+\{", text):
                bad.append(f"{qid}: {field} contains markup that would print literally")

    verbal = [i for i in items if i["section"] == "varc"]
    # A comprehension item is one read off a shared document; the conversation
    # set also carries a transcript, so it is not comprehension.
    def is_comprehension(i):
        return bool(i.get("passage")) and i["qtype"] == "mcq" and "conversation" not in i["topic"].lower()
    rc = [i for i in verbal if is_comprehension(i)]
    pj = [i for i in verbal if i["qtype"] == "pj"]
    if len(rc) != RC_PER_PAPER:
        bad.append(f"verbal has {len(rc)} comprehension questions, the real papers have {RC_PER_PAPER}")
    if len(pj) != PJ_PER_PAPER:
        bad.append(f"verbal has {len(pj)} typed para-jumbles, the real papers have {PJ_PER_PAPER}")
    passages = {i["passage"] for i in rc}
    for text in passages:
        low, high = PASSAGE_BAND
        if not low <= _words(text) <= high:
            bad.append(f"a comprehension passage runs {_words(text)} words, real passages run {low}-{high}")
    # The standalone items are short by nature. What the real papers do not have
    # is an item so thin it can be answered without reading anything, so the floor
    # is the real floor (19 words) rather than a target invented here.
    for it in verbal:
        if it["qtype"] != "pj" and not it.get("passage"):
            if _words(it["prompt"]) < PROMPT_FLOOR:
                bad.append(f"{it['id']}: verbal prompt runs {_words(it['prompt'])} words, "
                           f"below the {PROMPT_FLOOR}-word floor every real item clears")

    di = [i for i in items if i["section"] == "qa-mcq" and i.get("passage")]
    if len(di) != DI_PER_PAPER:
        bad.append(f"quant has {len(di)} caselet questions, the real papers have {DI_PER_PAPER}")
    return bad


def write_bank(payload, path=None):
    """Serialise the bank and papers exactly as the app loads them."""
    import json as _json
    from pathlib import Path as _Path
    target = _Path(path) if path else _Path(__file__).resolve().parents[2] / "src" / "mock-data.js"
    target.write_text("window.ORBIT_MOCK_DATA = " + _json.dumps(payload, ensure_ascii=False, indent=2) + ";\n",
                      encoding="utf-8")
    return target


def replace_papers(payload, modules, existing_ids=None):
    """Swap the listed papers for what their modules now say.

    The paper record and every question under it are replaced together, so an
    edited module can never leave half of its old questions in the bank.
    """
    problems = []
    ids = set(existing_ids if existing_ids is not None else payload["bank"])
    for spec in modules:
        old = next((p for p in payload["papers"] if p["id"] == spec.PAPER["id"]), None)
        if old:
            for sec in old["sections"]:
                for qid in sec["questionIds"]:
                    ids.discard(qid)
        bad = check_paper(spec.PAPER, spec.ITEMS, ids)
        bad += check_stated_key({"items": spec.ITEMS})
        if bad:
            problems.extend(f"{spec.PAPER['id']}: {p}" for p in bad)
            continue
        ids |= {i["id"] for i in spec.ITEMS}
    if problems:
        return problems

    for spec in modules:
        paper = spec.PAPER
        old = next((p for p in payload["papers"] if p["id"] == paper["id"]), None)
        if old:
            for sec in old["sections"]:
                for qid in sec["questionIds"]:
                    payload["bank"].pop(qid, None)
            payload["papers"].remove(old)
        sections = []
        for key, short, label, qtype, count, dur in (
                ("qa-sa", "QA (SA)", "Quantitative Ability \u2014 Short Answer", "sa", 15, 40),
                ("qa-mcq", "QA (MCQ)", "Quantitative Ability \u2014 MCQ", "mcq", 30, 40),
                ("varc", "VARC", "Verbal Ability & Reading Comprehension", "mixed", 45, 40)):
            qids = [i["id"] for i in spec.ITEMS if i["section"] == key]
            sections.append({"key": key, "short": short, "label": label, "qtype": qtype,
                             "count": count, "questionIds": qids, "durationMin": dur})
        payload["bank"].update({i["id"]: dict(i) for i in spec.ITEMS})
        payload["papers"].append({
            "id": paper["id"], "kind": "full", "patternKey": "indore",
            "exam": "IPMAT Indore pattern", "title": paper["title"],
            "subtitle": paper["subtitle"], "durationMin": 120,
            "questionCount": sum(len(s["questionIds"]) for s in sections),
            "sections": sections, "notes": paper["notes"], "routes": ["IIM Indore"],
            "sourceIds": paper["sourceIds"], "difficulty": paper["difficulty"],
            "blueprint": paper["blueprint"],
        })
    return []


def check_stated_key(paper):
    """The answer printed at the end of an explanation must be the stored key.

    A wrong key is the one error a student cannot detect: the explanation will
    read correctly and the option marked right will be a different one. So the
    two copies of the answer are compared, but only when the explanation names
    its answer unambiguously. Explanations paraphrase options all the time
    ("the third option", "15 1/4 days"), so an answer that matches no option
    exactly is treated as a paraphrase and skipped rather than guessed at.
    """
    ordinals = {"first": 0, "second": 1, "third": 2, "fourth": 3, "fifth": 4}
    bad = []
    for q in paper["items"]:
        expl = q.get("explanation") or ""
        found = _re.findall(r"Answer:\s*([^\n]+)", expl, flags=_re.I)
        if not found:
            continue
        stated = found[-1].strip().rstrip(".")
        if q["qtype"] in ("sa", "pj"):
            key = str(q.get("answerText", "")).strip()
            if stated.replace(" ", "") != key.replace(" ", ""):
                bad.append(f"{q['id']}: explanation answers {stated!r}, key is {key!r}")
            continue
        options = q.get("options") or []
        if not options:
            continue
        # An ordinal ("the third option") or a letter ("(b)") names one slot.
        low = stated.lower()
        slot = None
        m = _re.match(r"^the (first|second|third|fourth|fifth) option", low)
        if m:
            slot = ordinals[m.group(1)]
        else:
            # "(b)" names an option only when an option is literally labelled
            # "(b)". In a sentence-correction item it names a part of the
            # sentence, and the options are the shuffled parts themselves.
            m = _re.match(r"^\(([a-e])\)", low)
            if m:
                label = "(" + m.group(1) + ")"
                matches = [i for i, opt in enumerate(options) if opt.strip().lower().startswith(label)]
                if len(matches) == 1:
                    slot = matches[0]
        if slot is not None:
            if slot != q["answer"]:
                bad.append(f"{q['id']}: explanation names option {slot + 1}, key is {q['answer'] + 1}")
            continue
        # Otherwise look for an option the stated answer quotes. Signs are kept,
        # because "3x + y - 9 = 0" and "3x + y + 9 = 0" differ only in one of
        # them and would otherwise normalise to the same string.
        norm = lambda t: _re.sub(r"\s+", "", t.lower().replace("\u2212", "-"))
        n_stated = norm(stated)
        if not n_stated:
            continue
        exact = [i for i, opt in enumerate(options) if norm(opt) == n_stated]
        if len(exact) == 1:
            if exact[0] != q["answer"]:
                bad.append(f"{q['id']}: explanation answers {options[exact[0]]!r}, "
                           f"key is {options[q['answer']]!r}")
            continue
        if len(n_stated) < 3:
            continue
        hits = [i for i, opt in enumerate(options)
                if norm(opt) and (norm(opt).startswith(n_stated) or n_stated.startswith(norm(opt)))]
        if len(hits) == 1 and hits[0] != q["answer"]:
            bad.append(f"{q['id']}: explanation answers {options[hits[0]]!r}, "
                       f"key is {options[q['answer']]!r}")
    return bad


# ---------------------------------------------------------------- shelf rules
# Two rules about the practice shelf that a retirement can break without any
# paper-level check noticing. Both were broken by a real retirement, so they
# are checked here rather than left to review.

DRILL_SIZE = 10


def check_shelf(payload):
    """Rules over the practice shelf as a whole.

    A set may share questions with another set - the shelf has always done
    that, because a drill and a topic set cover the same topic - but it may
    never point at a question that is not in the bank, and a drill may never
    advertise more questions, or more minutes, than it holds.
    """
    bad = []
    bank = payload["bank"]
    seen_ids = set()
    for entry in payload["practice"]:
        for group in entry.get("groups", []):
            for item in group.get("items", []):
                if item["id"] in seen_ids:
                    bad.append(f"{item['id']}: appears twice on the shelf")
                seen_ids.add(item["id"])
                held = 0
                for sec in item["sections"]:
                    ids = sec.get("questionIds") or []
                    held += len(ids)
                    dangling = [q for q in ids if q not in bank]
                    if dangling:
                        bad.append(f"{item['id']}: {len(dangling)} question(s) not in the bank, "
                                   f"first {dangling[0]}")
                    if sec.get("count") != len(ids):
                        bad.append(f"{item['id']}: section '{sec.get('key')}' says "
                                   f"{sec.get('count')} questions, holds {len(ids)}")
                if item.get("questionCount") != held:
                    bad.append(f"{item['id']}: card says {item.get('questionCount')} questions, "
                               f"holds {held}")
                if item["id"].startswith("drill-") and held != DRILL_SIZE:
                    bad.append(f"{item['id']}: drill holds {held} questions, a drill is "
                               f"{DRILL_SIZE}")
                if item["id"].startswith("drill-") and item.get("durationMin", 0) and held \
                        and item["durationMin"] / held > 2.5:
                    bad.append(f"{item['id']}: {item['durationMin']} minutes for {held} "
                               f"questions budgets more than 2.5 minutes each")
    return bad


def check_shelf_or_exit(payload, path=None):
    """Run the shelf rules and refuse to write the bank if any fails."""
    problems = check_shelf(payload)
    if problems:
        raise SystemExit("\n".join(problems))
    return write_bank(payload, path)

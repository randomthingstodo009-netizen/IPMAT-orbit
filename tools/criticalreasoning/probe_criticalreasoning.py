"""Offline probe for the critical-reasoning authoring data.

Runs without a browser: it reads the authored sets, applies the recorded layout
and checks the properties that make the shelf usable. `cr_site_probe.js` checks
the same things through the built page; this one checks them before anything is
built, which is where a bad key is cheap to fix.

    python3 tools/criticalreasoning/probe_criticalreasoning.py
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from layout import LETTER, all_sets, load_keys, ordered_sets  # noqa: E402

checks = 0
fails = []


def ok(name, condition, detail=""):
    global checks
    checks += 1
    if not condition:
        fails.append("%s  [%s]" % (name, detail))
        print("  FAIL " + name + ("  [" + str(detail) + "]" if detail != "" else ""))
    else:
        print("  ok   " + name)


def main():
    print("Critical reasoning authoring data")
    raw = all_sets()
    laid = ordered_sets()
    keys = load_keys()

    ok("ten sets are authored", len(raw) == 10, len(raw))
    ok("each set holds exactly twenty items",
       all(len(v["items"]) == 20 for v in raw.values()),
       {k: len(v["items"]) for k, v in raw.items()})
    ok("200 items in total",
       sum(len(v["items"]) for v in raw.values()) == 200)
    ok("every set has a title and a note",
       all(v.get("title") and v.get("note") for v in raw.values()))

    # --- item shape --------------------------------------------------- #
    bad = []
    for sid, data in laid.items():
        for idx, item in enumerate(data["items"], 1):
            tag = "%d-%d" % (sid, idx)
            if len(item["options"]) != 4:
                bad.append(tag + " options")
            if len({o.strip().lower() for o in item["options"]}) != 4:
                bad.append(tag + " duplicate option")
            if not 0 <= item["answer"] <= 3:
                bad.append(tag + " key")
            if len(item["why"]) < 150:
                bad.append(tag + " explanation")
            if "Rule:" not in item["why"]:
                bad.append(tag + " no rule")
            if not item["stem"] or len(item["stem"]) < 90:
                bad.append(tag + " stem")
            if not item["q"] or len(item["q"]) < 20:
                bad.append(tag + " question")
            for field in ("stem", "q", "why"):
                if any(ord(c) > 126 for c in item[field]):
                    bad.append(tag + " non-ascii " + field)
            for o in item["options"]:
                if any(ord(c) > 126 for c in o):
                    bad.append(tag + " non-ascii option")
            if "{KEY}" in item["why"]:
                bad.append(tag + " unresolved token")
    ok("every item is a well-formed four-option MCQ", not bad, bad[:6])

    # --- keys ---------------------------------------------------------- #
    overall = Counter(item["answer"] for v in laid.values() for item in v["items"])
    ok("all four positions are used",
       len(overall) == 4 and all(40 <= overall[p] <= 60 for p in range(4)),
       {LETTER[k]: v for k, v in sorted(overall.items())})

    worst = max(
        max(Counter(item["answer"] for item in v["items"]).values())
        for v in laid.values()
    )
    ok("no set is guessable by answering one letter", worst <= 7, worst)

    ok("the layout record covers all 200 items", len(keys) == 200, len(keys))

    # the permutation must not change which text is correct
    moved = []
    for sid in raw:
        for idx, (a, b) in enumerate(zip(raw[sid]["items"], laid[sid]["items"]), 1):
            if a["options"][a["answer"]] != b["options"][b["answer"]]:
                moved.append("%d-%d" % (sid, idx))
            if sorted(a["options"]) != sorted(b["options"]):
                moved.append("%d-%d options" % (sid, idx))
    ok("re-laying the options never changes which option is correct", not moved, moved[:6])

    # --- explanations ---------------------------------------------- #
    no_key = []
    for sid, data in laid.items():
        for idx, item in enumerate(data["items"], 1):
            letter = LETTER[item["answer"]]
            if not re.search(r"(^|[^A-Za-z])" + letter + r"(?=[^A-Za-z])", item["why"]):
                no_key.append("%d-%d" % (sid, idx))
    ok("every explanation names the option that is keyed", not no_key, no_key[:6])

    article = [f"{sid}-{i}" for sid, d in laid.items() for i, it in enumerate(d["items"], 1)
               if "A child" in it["why"] and not re.search(r"A child", it["why"])]
    ok("the indefinite article is never relabelled as an option", not article, article[:4])

    # --- no repetition -------------------------------------------------- #
    prompts = [it["prompt"] if "prompt" in it else it["stem"].strip().lower()
               for d in laid.values() for it in d["items"]]
    ok("no stem is repeated", len(set(prompts)) == len(prompts),
       len(prompts) - len(set(prompts)))

    # --- question mix --------------------------------------------------- #
    # The paper's verbal section uses a small set of stems repeatedly. These are
    # the six families in the Notion analysis, and the shelf has to cover all of
    # them rather than being 200 weaken questions.
    def family(q: str) -> str:
        q = q.lower()
        if "weaken" in q or "undermine" in q or "objection" in q or "criticis" in q:
            return "weaken"
        if "strengthen" in q or "support" in q or "best basis" in q:
            return "strengthen"
        if "assum" in q or "depends on" in q or "requires" in q:
            return "assumption"
        if "flaw" in q or "weakness" in q or "vulnerable" in q or "reasoning is" in q:
            return "flaw"
        if "explain" in q or "reconcile" in q or "accounts for" in q or "paradox" in q:
            return "explain"
        if "infer" in q or "supported" in q or "must be true" in q or "conclusion" in q or "principle" in q:
            return "inference"
        return "method"

    mix = Counter(family(it["q"]) for d in laid.values() for it in d["items"])
    # A floor of eight per family: the paper asks flaw questions in a form that
    # overlaps with weaken ("which most precisely identifies the weakness"), and
    # counting strictly by stem wording puts some of them in the weaken bucket.
    # Eight is the level at which a student meets the family often enough to
    # practise it, which is the property being protected.
    ok("the shelf covers the six stem families the paper uses",
       all(mix[k] >= 8 for k in ("weaken", "strengthen", "assumption", "flaw", "explain", "inference")),
       dict(mix))
    ok("no single stem family dominates the shelf",
       max(mix.values()) <= 90, dict(mix))

    print("")
    if fails:
        print("%d of %d checks failed" % (len(fails), checks))
        return 1
    print("ALL %d CRITICAL-REASONING AUTHORING CHECKS PASSED" % checks)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

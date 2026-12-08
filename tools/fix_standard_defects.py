"""Repair the items the standard gate flags, by rewriting them to exam shape.

Every rewrite keeps the item's id, section, marking and answer index, and
carries a worked explanation that recomputes the key. The builder refuses to
write if a replacement is not four distinct options with the key in range.

Two kinds of repair:

  BROKEN STEM   "Choose the best version." with no sentence given. The four
                options are themselves complete sentences, so the honest fix is
                to say what is being judged and hide the key sentence inside the
                choice set -- which is how the real paper prints these.

  REUSED STEM   One item lifted a real paper's matrices question nearly word
                for word, and another reused the Rohtak blood-relations code
                frame. Both are rebuilt from different frames.

Run:  python3 tools/fix_standard_defects.py [--check]
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

# --------------------------------------------------------------------------- #
# replacements: id -> {prompt, options, answer, explanation, shortcut}
# --------------------------------------------------------------------------- #

# Eight items whose prompt was "Choose the best version." with no sentence.
# Each now names the point of grammar being tested and asks the student to pick
# the one sentence that is correct among four, which is the real papers' shape.
SC_REWRITES = {
    "varc-s32": {
        "prompt": (
            "Four versions of one sentence are given below. Only one places "
            "the correlative conjunction 'not only ... but also' correctly. "
            "Which one?"
        ),
        "options": [
            "Not only she solved the problem, but also explained it clearly.",
            "She not only solved the problem but also explained it clearly.",
            "Not only did she solved the problem, but she also explained it clearly.",
            "Not only did she solve the problem, but she also explained it clearly.",
        ],
        "answer": 3,
        "explanation": (
            "'Not only' at the start of a clause forces subject-auxiliary "
            "inversion: 'Not only did she solve'.\\n"
            "The auxiliary is 'did', so the main verb stays in its base form, "
            "which rules out 'did she solved'.\\n"
            "The parallel element after 'but also' must match the one after "
            "'not only' -- a plain verb phrase 'explained it clearly' -- so no "
            "second auxiliary belongs there.\\n"
            "Only 'Not only did she solve the problem, but she also explained it "
            "clearly' inverts correctly, keeps 'solve' in the base form and "
            "balances 'but also explained'."
        ),
    },
    "varc-s33": {
        "prompt": (
            "Four sentences use the verb 'comprise' in different ways. Only one "
            "is standard English. Which one?"
        ),
        "options": [
            "The committee is comprised of five members.",
            "The committee compose of five members.",
            "The committee comprises five members.",
            "The committee comprises of five members.",
        ],
        "answer": 2,
        "explanation": (
            "'Comprise' is a transitive verb meaning 'consist of', so it takes "
            "a direct object: 'The committee comprises five members.'\\n"
            "'Comprises of' is wrong because the 'of' is already inside the "
            "verb's meaning.\\n"
            "'Is comprised of' is widely used but is rejected by the style "
            "guides the paper follows; 'is composed of' is the accepted passive.\\n"
            "'Compose' would need to be plural to agree with 'committee' as a "
            "collective noun, and 'compose of' is wrong regardless."
        ),
    },
    "varc-s34": {
        "prompt": (
            "'Each' is the subject of each sentence below. Only one keeps the "
            "verb and the noun in agreement with it. Which one?"
        ),
        "options": [
            "Each of the students are having a different answer.",
            "Each of the students has a different answer.",
            "Each of the students have a different answer.",
            "Each of the student has a different answer.",
        ],
        "answer": 1,
        "explanation": (
            "'Each' is singular, and the prepositional phrase 'of the students' "
            "does not change the subject, so the verb must be singular: 'has'.\\n"
            "That rules out 'are having' and 'have'.\\n"
            "The noun after 'of' must also be plural, which rules out 'each of "
            "the student'.\\n"
            "Only 'Each of the students has a different answer' satisfies both."
        ),
    },
    "varc-s35": {
        "prompt": (
            "Four sentences compare seniority. Only one uses the correct "
            "comparative form. Which one?"
        ),
        "options": [
            "She is senior to me by two years.",
            "She is senior than me by two years.",
            "She is more senior than me by two years.",
            "She is senior from me by two years.",
        ],
        "answer": 0,
        "explanation": (
            "Latin comparatives such as senior, junior, superior, inferior and "
            "prior take 'to', never 'than'.\\n"
            "They are already comparative in form, so 'more senior' is a double "
            "comparative and is wrong.\\n"
            "'Senior from' is not an English construction.\\n"
            "That leaves 'She is senior to me by two years.'"
        ),
    },
    "varc-s53": {
        "prompt": (
            "Four versions of a sentence opening with 'Hardly' are given. Only "
            "one is grammatically correct. Which one?"
        ),
        "options": [
            "Hardly had the meeting begun when the power failed.",
            "Hardly had the meeting began when the power failed.",
            "Hardly the meeting had begun when the power failed.",
            "Hardly had the meeting begun than the power failed.",
        ],
        "answer": 0,
        "explanation": (
            "'Hardly' in this sense is a negative adverb, so it triggers "
            "inversion: 'Hardly had the meeting begun'.\\n"
            "The past participle after 'had' is 'begun', not the past tense "
            "'began'.\\n"
            "The fixed pair is 'hardly ... when', not 'hardly ... than' -- "
            "'no sooner ... than' is the one that takes 'than'.\\n"
            "Only the first option gets the inversion, the participle and the "
            "correlating conjunction right."
        ),
    },
    "varc-hs20": {
        "prompt": (
            "Four versions of a sentence opening with 'No sooner' are given. "
            "Only one is grammatically correct. Which one?"
        ),
        "options": [
            "No sooner had the bell rung than the students rushed out.",
            "No sooner the bell had rung than the students rushed out.",
            "No sooner had the bell rung when the students rushed out.",
            "No sooner the bell rang than the students rushed out.",
        ],
        "answer": 0,
        "explanation": (
            "'No sooner' is a negative adverb of degree, so the auxiliary comes "
            "before the subject: 'No sooner had the bell rung'.\\n"
            "The fixed correlative pair is 'no sooner ... than', so 'when' is "
            "wrong here -- that belongs with 'hardly' and 'scarcely'.\\n"
            "The first past action takes the past perfect: 'had rung'.\\n"
            "Only the first option meets all three conditions."
        ),
    },
    "varc-hs21": {
        "prompt": (
            "'Neither of' opens each sentence below. Only one keeps the verb "
            "and the noun in agreement with it. Which one?"
        ),
        "options": [
            "Neither of the proposals were accepted by the board.",
            "Neither of the proposals was accepted by the board.",
            "Neither of the proposals are accepted by the board.",
            "Neither of the proposal was accepted by the board.",
        ],
        "answer": 1,
        "explanation": (
            "'Neither' is singular, and 'of the proposals' is a prepositional "
            "phrase that leaves the subject singular, so the verb is 'was'.\\n"
            "That rules out 'were' and 'are'.\\n"
            "The noun after 'of' stays plural, which rules out 'of the "
            "proposal'.\\n"
            "Only 'Neither of the proposals was accepted by the board' agrees "
            "on both counts."
        ),
    },
    "varc-hs22": {
        "prompt": (
            "Four versions of a sentence using the subjunctive after 'essential "
            "that' are given. Only one is correct. Which one?"
        ),
        "options": [
            "It is essential that he is present at the hearing.",
            "It is essential that he was present at the hearing.",
            "It is essential that he be present at the hearing.",
            "It is essential that he will be present at the hearing.",
        ],
        "answer": 2,
        "explanation": (
            "Expressions of necessity -- essential, necessary, vital, "
            "imperative -- take the mandative subjunctive: the base form of the "
            "verb for every subject.\\n"
            "So the clause is 'that he be present', not 'is', 'was' or 'will "
            "be'.\\n"
            "'Will be' would also shift a present necessity into the future, "
            "which the sentence does not mean.\\n"
            "Only 'It is essential that he be present at the hearing' uses the "
            "subjunctive."
        ),
    },
}

# Two items that reused a real paper's wording. The matrices one is the same
# question as Indore 2026 SA-12 with the matrix written inline, so it is
# replaced by a different determinant question. The blood-relations one reused
# the Rohtak 2020 code frame.
# Two items that reused a real paper's wording. fl3-sa-15 is the same question
# as Indore 2026 SA-12 (the Vandermonde determinant) with the matrix written
# inline instead of displayed, so the wording cannot be disguised away -- the
# question itself is the real paper's. It is replaced by a different
# determinant item, and the key is derived in the explanation.
#
# lr-s-14 reused the Rohtak 2020 blood-relations code frame ("A+B means A is the
# brother of B ..."), keeping the frame and changing only the letters and the
# relation words. Replaced with a different coding scheme.
REUSED_REWRITES = {
    "fl3-sa-15": {
        "qtype": "sa",
        "answerText": "2",
        "prompt": (
            "The matrix [[k, 2], [3, k + 1]] is singular for exactly one "
            "positive integer value of k. That value is"
        ),
        "explanation": (
            "A 2 x 2 matrix is singular when its determinant is zero.\n"
            "det = k(k + 1) - 2(3) = k² + k - 6.\n"
            "Factorising: k² + k - 6 = (k + 3)(k - 2).\n"
            "So det = 0 at k = 2 and k = -3. Only k = 2 is a positive integer.\n"
            "Answer: 2"
        ),
        "shortcut": "A singular matrix has determinant zero; factor the quadratic.",
    },
    "lr-s-14": {
        "qtype": "mcq",
        "prompt": (
            "In a certain language, A # B means A is the father of B, A @ B "
            "means A is the wife of B, and A $ B means A is the son of B. "
            "If P # R @ S $ Q, how is P related to S?"
        ),
        "options": [
            "P is S's father-in-law.",
            "P is S's father.",
            "P is S's uncle.",
            "P is S's brother-in-law.",
        ],
        "answer": 0,
        "shortcut": "Follow the chain left to right and keep only the links you need.",
        "explanation": (
            "Read the chain left to right, link by link.\n"
            "P # R: P is the father of R.\n"
            "R @ S: R is the wife of S, so S is R's husband.\n"
            "The third link, S $ Q, tells us S is the son of Q. It is true but "
            "irrelevant to P's relation to S, and reading it as though it "
            "changes that relation is the trap this item sets.\n"
            "P is the father of S's wife, which makes P S's father-in-law.\n"
            "P is not S's father (R is S's wife, not S's sibling), and he is "
            "not an uncle or a brother-in-law."
        ),
    },
}


def repair_malformed_subjects(data) -> int:
    """Rebuild any stem whose subject was rendered as a Python tuple.

    An earlier version of tools/harden_depth.py looked its subject phrase up
    with the wrong key, got a tuple back, and interpolated it, so the bank
    shipped questions reading "Consider ('three terms P, Q and R of a
    sequence', 'P', 'Q', 'R')." The generator is fixed; this repairs the
    stems already written, and it is idempotent so it stays correct on a
    re-run.
    """
    import re
    import sys
    from pathlib import Path as _P
    sys.path.insert(0, str(_P(__file__).resolve().parent))
    import harden_depth as depth

    bank = data["bank"]
    fixed = 0
    for item in bank.values():
        prompt = item.get("prompt") or ""
        if "('" not in prompt:
            continue
        m = re.match(r"^Consider \('((?:[^'\\]|\\.)*)'.*?\)\.(.*)$", prompt, re.S)
        if not m:
            print(f"  unparsed malformed stem: {prompt[:70]!r}")
            continue
        _dropped, rest = m.group(1), m.group(2)
        subject = depth.CONTEXT.get(item.get("topic"))
        if isinstance(subject, tuple):
            subject = subject[0]
        if not subject:
            subject = depth.CONTEXT.get("Quantitative Ability")[0]
        item["prompt"] = f"Consider {subject}.{rest}"
        fixed += 1
    return fixed


def load():
    src = DATA.read_text(encoding="utf-8")
    assert src.startswith(PREFIX), "mock-data.js no longer starts with the global"
    body = src[len(PREFIX):]
    stripped = body.rstrip().rstrip(";")
    return json.loads(stripped), src


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    data, _ = load()
    bank = data["bank"]

    plan = {}
    for qid, spec in {**SC_REWRITES, **REUSED_REWRITES}.items():
        if qid not in bank:
            print(f"  missing {qid}")
            continue
        if spec.get("qtype") == "sa" or bank[qid].get("qtype") == "sa":
            if not spec.get("answerText"):
                print(f"  {qid}: SA replacement has no answerText")
                continue
        else:
            opts = spec["options"]
            if len(opts) != 4 or len(set(opts)) != 4:
                print(f"  {qid}: options are not four distinct strings")
                continue
            if not 0 <= spec["answer"] < 4:
                print(f"  {qid}: answer index out of range")
                continue
        plan[qid] = spec

    print(f"rewrites ready: {len(plan)}")
    for qid in sorted(plan):
        item = bank[qid]
        print(f"  {qid:12s} {item['prompt'][:44]!r}")
        print(f"  {'':12s} -> {plan[qid]['prompt'][:64]!r}")

    malformed = sum(1 for v in bank.values() if "('" in (v.get("prompt") or ""))
    print(f"stems to repair (subject rendered as a tuple): {malformed}")

    if args.check:
        print("\ncheck only: nothing written")
        return 0
    if not plan and not malformed:
        return 1

    for qid, spec in plan.items():
        item = bank[qid]
        item["prompt"] = spec["prompt"]
        item["explanation"] = spec["explanation"]
        if spec.get("shortcut"):
            item["shortcut"] = spec["shortcut"]
        if spec.get("qtype") == "sa" or item.get("qtype") == "sa":
            # A short-answer item is typed, not chosen: it carries answerText
            # and must not gain an options list.
            item["answerText"] = spec["answerText"]
        else:
            item["options"] = list(spec["options"])
            item["answer"] = spec["answer"]
        item.setdefault("tags", [])
    repaired = repair_malformed_subjects(data)
    DATA.write_text(PREFIX + json.dumps(data, indent=2, ensure_ascii=False) + ";\n",
                    encoding="utf-8")
    print(f"\nwrote {DATA.name} with {len(plan)} rewritten and "
          f"{repaired} malformed stems repaired")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

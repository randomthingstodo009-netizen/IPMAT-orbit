"""Hold every pattern-mock question to the real papers.

Two independent tests, because they fail differently:

  FORMAT     the shape of the question against what the exams actually set.
             A prompt built from a formula-plug template reads as practice
             filler even when its numbers are right.

  OVERLAP    how close the wording sits to a question that has appeared on a
             real paper. Scored with token-set Jaccard and a shared-phrase
             test, because a light disguise keeps most of the wording.

Nothing here rewrites content. It reports, by paper and by section, so the
rewrite can be aimed rather than guessed at.

Run:  python3 tools/standard_gate.py            # summary
      python3 tools/standard_gate.py --items    # every failing item
      python3 tools/standard_gate.py --json f   # machine-readable
"""
from __future__ import annotations

import argparse
import json
import sys
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"

# A question counts as the same question as a real one at this overlap.
OVERLAP_JACCARD = 0.62
# A run of this many consecutive content words, shared with a real question,
# is a reused phrase rather than a shared topic.
PHRASE_RUN = 8

STOP = set("""
a an the of to in on at for from with by and or but if then than that this
these those is are was were be been being it its as into over under about
which who whom whose when where why how what all any both each few more most
other some such no nor not only own same so too very can will just should now
find value following question questions answer options option correct
""".split())


def load() -> dict:
    raw = DATA.read_text(encoding="utf-8")
    return json.loads(raw[raw.index("{") : raw.rindex("}") + 1])


def words(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9]+", (text or "").lower()) if w not in STOP]


def content_set(text: str) -> set[str]:
    return set(words(text))


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def longest_run(a: list[str], b: list[str]) -> int:
    """Longest run of consecutive shared words (Rabin-Karp style, short inputs)."""
    if not a or not b:
        return 0
    best = 0
    bset = defaultdict(list)
    for i, w in enumerate(b):
        bset[w].append(i)
    for i, w in enumerate(a):
        for j in bset.get(w, ()):  # start a candidate run here
            n = 0
            while i + n < len(a) and j + n < len(b) and a[i + n] == b[j + n]:
                n += 1
            best = max(best, n)
    return best


# --------------------------------------------------------------------------- #
# the standard: every question on a real paper
# --------------------------------------------------------------------------- #

def real_questions(data: dict):
    out = []
    for paper in data["papers"]:
        if "previous year" not in (paper.get("exam") or "").lower():
            continue
        for sec in paper["sections"]:
            for qid in sec.get("questionIds") or []:
                item = data["bank"].get(qid)
                if not item:
                    continue
                out.append({
                    "id": qid,
                    "paper": paper["title"],
                    "section": sec.get("key"),
                    "subject": (item.get("topic") or ""),
                    "prompt": item.get("prompt") or "",
                    "passage": item.get("passage") or "",
                })
    return out


def mock_questions(data: dict):
    out = []
    for paper in data["papers"]:
        if "previous year" in (paper.get("exam") or "").lower():
            continue
        for sec in paper["sections"]:
            for qid in sec.get("questionIds") or []:
                item = data["bank"].get(qid)
                if not item:
                    continue
                out.append({
                    "id": qid,
                    "paper": paper["title"],
                    "paperId": paper["id"],
                    "section": sec.get("key"),
                    "topic": item.get("topic") or "",
                    "qtype": item.get("qtype"),
                    "prompt": item.get("prompt") or "",
                    "passage": item.get("passage") or "",
                })
    return out


# --------------------------------------------------------------------------- #
# FORMAT: the shapes the exams actually set
# --------------------------------------------------------------------------- #

# A prompt that hands over no task. These are genuine defects, not style: the
# student is asked to "choose the best version" of a sentence that was never
# given. The real papers only say this above an underlined portion.
NO_TASK_MARKERS = [
    (r"^choose the best version\.?$", "asks for 'the best version' of no given sentence"),
]

# A prompt that is a drill rather than an exam question: recite a definition,
# state a rule, plug one number into one formula.
DRILL_MARKERS = [
    (r"\bwhat is the formula\b", "asks for a formula to recite"),
    (r"\bdefine\b", "asks for a definition"),
    (r"\bstate the\b", "asks a textbook 'state the' question"),
    (r"\bsimplify the following expression\b", "bare simplification drill"),
]

# Topics where a one-line prompt is the real paper's own format and must not be
# flagged. Measured from the real papers, not assumed: RC sub-questions have a
# median of 11 words, DI caselets 18, and the puzzle parts 3 to 8, because the
# passage or the clue set carries the rest of the question.
CONTEXT_CARRIED = {
    "reading comprehension", "data interpretation", "logical reasoning",
    "analytical reasoning", "seating arrangement", "linear arrangement",
    "circular arrangement", "floor puzzle", "stack puzzle", "series",
    "analogy", "odd one out", "ranking", "scheduling", "routes",
    "truth-tellers", "decision making", "optimization", "venn", "set theory",
    "data sufficiency", "error spotting", "grammar", "sentence correction",
    "idioms", "idioms & phrases", "vocabulary", "vocabulary in context",
    "word usage", "parallel rows", "matrix scheduling", "conference scheduling",
    "puzzle", "arrangement",
}


def _has_source_sentence(prompt: str) -> bool:
    """True when the prompt itself carries language to judge.

    'Identify the incorrect sentence' followed by four sentences is the real
    exam format and needs no source line. 'Choose the best version' does.
    """
    return bool(re.search(r"[\u2018'\"].{15,}[\u2019'\"]", prompt)) or \
        len(re.findall(r"[A-Za-z]+", prompt)) > 14


def _instruction_text(prompt: str) -> str:
    """The part of a prompt that is instruction, not the material to work on.

    A para-jumble prints six numbered sentences followed by one line asking
    for their order. Those sentences are the question's content, and a sentence
    that happens to contain "define" -- 'The two properties that define the
    category are technological' -- was being read as the prompt asking for a
    definition, which failed the build on an item that is a perfectly good
    jumble. Anything from the first numbered line onward is material.
    """
    # Keep the lines that are not numbered material. The instruction can sit
    # before the sentences or after them, and in a jumble it sits after, so
    # collecting only the lines up to the first numbered one returned the whole
    # prompt and the marker still matched.
    kept = [ln for ln in prompt.splitlines()
            if not re.match(r"^\s*\d+[.)]\s", ln)]
    return "\n".join(kept)


def format_flags(item: dict) -> list[str]:
    prompt = item["prompt"]
    text = prompt.lower().strip()
    # Drill markers describe what the prompt asks the candidate to do, so they
    # are matched against the instruction only.
    instruction = _instruction_text(prompt).lower()
    flags = []

    for pattern, why in NO_TASK_MARKERS:
        if re.search(pattern, text) and not _has_source_sentence(prompt):
            flags.append(why)
    for pattern, why in DRILL_MARKERS:
        if re.search(pattern, instruction):
            flags.append(why)

    if re.search(r"\b(?:hence|so|therefore)\s+the\s+answer\s+is\b", text) or \
            re.search(r"\bthe\s+answer\s+is\s+[\d\u2212\-]?\d*\s*[.)]?\s*$", text):
        flags.append("prompt contains its own solution")

    # A quant item whose whole stem is one short number-free line, with no
    # passage to carry the data, is a formula plug-in. Topic labels are too
    # unreliable to trust here -- the Rohtak papers file grammar and analogy
    # items under a plain "Verbal Ability" -- so the test reads the shape:
    # items whose answer choices are sentences, notation, or word pairs are
    # carried by those choices and are not drills.
    topic = (item.get("topic") or "").lower()
    if not item["passage"] and item["qtype"] == "mcq" and topic not in CONTEXT_CARRIED:
        n_words = len(re.findall(r"[a-z]+", text))
        n_numbers = len(re.findall(r"\d+(?:\.\d+)?", text))
        n_colons = prompt.count(":")
        if n_words <= 8 and n_numbers == 0 and not _choices_carry(prompt, item):
            flags.append("one-line prompt with no numbers and no data")

    return flags


def _choices_carry(prompt: str, item: dict) -> bool:
    """True when the options, not the stem, hold what is being judged.

    'Identify the grammatically correct sentence:' and 'A : B ::' are complete
    questions whose content lives in the four choices. The real papers print
    them exactly this way.
    """
    opts = item.get("options") or []
    if not opts:
        return True
    if "::" in prompt or prompt.rstrip().endswith(":"):
        return True
    # Options long enough to be full sentences, or algebraic expressions.
    long_opts = sum(1 for o in opts if len(re.findall(r"[A-Za-z]+", str(o))) >= 5)
    if long_opts >= 3:
        return True
    if any(re.search(r"[=^∫∑√]", str(o)) for o in opts):
        return True
    return False


# --------------------------------------------------------------------------- #
# CALIBRATION: mocks must sit above the real papers, not at or below them
# --------------------------------------------------------------------------- #

# Measured from the ten real papers, not chosen: median stem 24 words, 75th
# percentile 38, 47% of items run to 25 words or more, and 0.18 explicit
# conditions per item. A mock is meant to be a little harder than the exam it
# prepares for, so every floor below sits above the real figure.
# Total reading load (prompt + passage). The earlier figures here -- 24 words,
# 47% -- were prompt-only and therefore wrong: they scored a caselet whose data
# sits in the passage as a short question. These are measured, and the target is
# the real profile with a genuine buffer, not a number chosen to be passable.
REAL_PROFILE = {"median": 35, "p75": 76, "multi_step_pct": 66, "conditions": 0.19}
TARGET_PROFILE = {"median": 38, "p75": 82, "multi_step_pct": 70, "conditions": 0.24}

CONDITION_MARKERS = [
    r"\bunless\b", r"\bat least\b", r"\bat most\b", r"\bmaximum\b",
    r"\bminimum\b", r"\bboth\b", r"\bif and only if\b", r"\binteger\b",
    r"\bnot\b", r"\bexcept\b", r"\bconsecutive\b", r"\bdistinct\b",
    r"\bexactly\b", r"\bremaining\b", r"\bproportion\b",
]


def profile(items) -> dict:
    # Total reading load, not just the stem. 44% of mock items and 22% of real
    # ones push their data into a passage, so a prompt-only count made the mocks
    # look far shorter than they are: it scored a fifty-word caselet as an
    # eight-word question. The passage is part of what the student reads.
    def load(i):
        text = (i.get("prompt") or "") + " " + (i.get("passage") or "")
        return len(re.findall(r"[a-z]+", text.lower()))
    lengths = sorted(load(i) for i in items)
    n = max(1, len(lengths))
    conds = sum(
        sum(1 for m in CONDITION_MARKERS if re.search(m, (i["prompt"] or "").lower()))
        for i in items
    )
    return {
        "n": len(lengths),
        "median": lengths[n // 2] if lengths else 0,
        "p75": lengths[int(n * 0.75)] if lengths else 0,
        "multi_step_pct": round(100 * sum(1 for x in lengths if x >= 25) / n),
        "with_passage_pct": round(100 * sum(1 for i in items if i.get("passage")) / n),
        "conditions": round(conds / n, 2),
    }


def calibration_report(data: dict) -> dict:
    """Print the calibration table and return the figures behind the verdict."""
    reals = [q for q in real_questions(data)]
    mocks = mock_questions(data)
    real_mcq = [q for q in reals if data["bank"][q["id"]].get("qtype") == "mcq"]
    mock_mcq = [data["bank"][m["id"]] for m in mocks
                if data["bank"][m["id"]].get("qtype") == "mcq"]

    rp, mp = profile(real_mcq), profile(mock_mcq)
    print()
    print("calibration (MCQ only, counting prompt and passage together)")
    print(f"  {'':10s} {'median':>7s} {'p75':>5s} {'>=25w':>7s} {'conds':>6s} {'passage':>8s}")
    print(f"  {'real':10s} {rp['median']:7d} {rp['p75']:5d} {rp['multi_step_pct']:6d}% "
          f"{rp['conditions']:6.2f} {rp['with_passage_pct']:7d}%")
    print(f"  {'mock now':10s} {mp['median']:7d} {mp['p75']:5d} {mp['multi_step_pct']:6d}% "
          f"{mp['conditions']:6.2f} {mp['with_passage_pct']:7d}%")
    print(f"  {'target':10s} {TARGET_PROFILE['median']:7d} {TARGET_PROFILE['p75']:5d} "
          f"{TARGET_PROFILE['multi_step_pct']:6d}% {TARGET_PROFILE['conditions']:6.2f}")
    above_real = mp["median"] >= rp["median"] and \
        mp["multi_step_pct"] >= rp["multi_step_pct"] and \
        mp["conditions"] >= rp["conditions"]
    at_target = mp["median"] >= TARGET_PROFILE["median"] and \
        mp["multi_step_pct"] >= TARGET_PROFILE["multi_step_pct"]
    if at_target:
        verdict = "at the target: a little harder than the real papers"
    elif above_real:
        verdict = "above the real papers but short of the target buffer"
    else:
        verdict = "below the real papers -- rewrite needed"
    print(f"  -> mocks are {verdict}")
    # Where the median sits is a whole-paper property and cannot be read off
    # one item. It is reported so the gap stays visible, not hidden behind a
    # per-item pass.
    gap = rp["median"] - mp["median"]
    if gap > 0:
        print(f"     median gap to the real papers: {gap} words per item")

    # per paper, so the rewrite can be aimed
    print()
    print(f"  {'paper':44s} {'median':>6s} {'>=25w':>6s} {'verdict':>10s}")
    by_paper = defaultdict(list)
    for m in mocks:
        item = data["bank"][m["id"]]
        if item.get("qtype") == "mcq":
            by_paper[m["paper"]].append(item)
    for paper, items in sorted(by_paper.items()):
        pr = profile(items)
        if pr["median"] >= TARGET_PROFILE["median"]:
            state = "at target"
        elif pr["median"] >= rp["median"]:
            state = "above real"
        else:
            state = "below real"
        print(f"  {paper:44s} {pr['median']:6d} {pr['multi_step_pct']:5d}% {state:>10s}")

    return {"real": rp, "mock": mp, "above_real": above_real,
            "at_target": at_target, "below_real": not above_real}


# --------------------------------------------------------------------------- #
# main
# --------------------------------------------------------------------------- #

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", action="store_true", help="list every flagged item")
    ap.add_argument("--json", help="write full findings as JSON")
    ap.add_argument("--assert-real", action="store_true",
                    help="exit non-zero unless the mocks are tougher than the real papers")
    ap.add_argument("--calibration", action="store_true",
                    help="compare the mocks' difficulty profile with the real papers")
    args = ap.parse_args()

    data = load()
    reals = real_questions(data)
    mocks = mock_questions(data)

    real_sets = [(r, content_set(r["prompt"])) for r in reals]
    real_words = [(r, words(r["prompt"])) for r in reals]

    findings = []
    for m in mocks:
        mset = content_set(m["prompt"])
        mwords = words(m["prompt"])

        # Only a prompt with enough substance can be a reuse: two one-line
        # items share most of their tokens by chance, which read as a 0.75
        # match against a matrices question.
        enough_text = len(mwords) >= 12
        best_j, best_r = 0.0, None
        if enough_text:
            for r, rset in real_sets:
                j = jaccard(mset, rset)
                if j > best_j:
                    best_j, best_r = j, r

        best_run, run_r = 0, None
        for r, rw in real_words:
            run = longest_run(mwords, rw)
            if run > best_run:
                best_run, run_r = run, r

        flags = format_flags(m)
        reused = best_j >= OVERLAP_JACCARD or best_run >= PHRASE_RUN
        if reused:
            flags.append("wording reused from a real paper")

        if flags:
            findings.append({
                "id": m["id"], "paper": m["paper"], "section": m["section"],
                "topic": m["topic"], "flags": flags,
                "jaccard": round(best_j, 3),
                "phrase_run": best_run,
                "closest": (best_r or {}).get("id"),
                "closest_paper": (best_r or {}).get("paper"),
                "prompt": m["prompt"][:160],
            })

    by_paper = defaultdict(lambda: [0, 0])
    for m in mocks:
        by_paper[m["paper"]][1] += 1
    for f in findings:
        by_paper[f["paper"]][0] += 1

    print(f"real-paper questions used as the standard: {len(reals)}")
    print(f"pattern-mock questions checked:            {len(mocks)}")
    print(f"flagged:                                   {len(findings)}"
          f"  ({100 * len(findings) / max(1, len(mocks)):.0f}%)")
    print()
    print(f"{'paper':46s} {'flagged':>8s} {'of':>5s}")
    for paper, (bad, total) in sorted(by_paper.items()):
        mark = '  <-- ' + str(bad) if bad else ''
        print(f"  {paper:44s} {bad:8d} {total:5d}{mark}")

    reasons = Counter(r for f in findings for r in f["flags"])
    if reasons:
        print()
        print("why:")
        for why, n in reasons.most_common():
            print(f"  {n:4d}  {why}")

    if args.items:
        print()
        for f in sorted(findings, key=lambda x: (x["paper"], x["id"])):
            print(f"{f['id']:18s} {','.join(f['flags'])[:56]:58s} j={f['jaccard']:.2f} "
                  f"run={f['phrase_run']:2d} ~{f['closest']}  {f['prompt'][:60]}")

    figures = None
    if args.calibration or args.assert_real:
        figures = calibration_report(data)

    if args.assert_real and figures and not figures["above_real"]:
        print()
        print("  the mocks must be tougher than the real papers", file=sys.stderr)
        print(f"  real {figures['real']}", file=sys.stderr)
        print(f"  mock {figures['mock']}", file=sys.stderr)
        return 1

    if args.json:
        Path(args.json).write_text(json.dumps(findings, indent=1))
        print(f"\nwrote {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

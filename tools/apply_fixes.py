"""Applies tools/item_fixes.py to src/mock-data.js.

Re-run safe: every fix is written by id, so applying twice changes nothing.
Run with --dry-run to see the diff summary without touching the file.
"""
from __future__ import annotations

import argparse
import json
import sys

sys.path.insert(0, "tools")

from item_fixes import FIXES  # noqa: E402


def _duplicate_keys() -> list:
    """Ids defined more than once in item_fixes.py.

    A dict literal keeps the last value silently, so a correction that set only
    `options` and `answer` was invisible to any reader grepping the file, and a
    later entry setting only `answer` quietly undid a balanced option list. That
    cost an afternoon, so the file is scanned before anything is written.
    """
    import ast
    src = open("tools/item_fixes.py", encoding="utf-8").read()
    seen, dups = set(), []
    for node in ast.walk(ast.parse(src)):
        if isinstance(node, ast.Dict) and len(node.keys) > 20:
            for k in node.keys:
                if isinstance(k, ast.Constant) and isinstance(k.value, str):
                    if k.value in seen:
                        dups.append(k.value)
                    seen.add(k.value)
    return sorted(set(dups))

DATA_PATH = "src/mock-data.js"


def load():
    src = open(DATA_PATH, encoding="utf-8").read()
    start = src.index("{")
    payload = json.loads(src[start: src.rindex("}") + 1])
    return src, payload


def save(src, payload):
    head = src[: src.index("{")]
    tail = src[src.rindex("}") + 1:]
    text = json.dumps(payload, ensure_ascii=False, indent=2)
    open(DATA_PATH, "w", encoding="utf-8").write(head + text + tail)


def option_index(options, value):
    for i, opt in enumerate(options):
        if opt.strip() == value.strip():
            return i
    raise ValueError(f"{value!r} is not among {options}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    dups = _duplicate_keys()
    if dups:
        print(f"item_fixes.py defines {len(dups)} id(s) twice: {dups[:6]}")
        print("refusing to run: the later entry would silently win")
        sys.exit(1)

    src, payload = load()
    bank = payload["bank"]
    changed, missing, problems = [], [], []

    for qid, patch in FIXES.items():
        q = bank.get(qid)
        if q is None:
            missing.append(qid)
            continue
        before = json.dumps(q, sort_keys=True, ensure_ascii=False)

        if "passage" in patch:
            q["passage"] = patch["passage"]
        if "prompt" in patch:
            q["prompt"] = patch["prompt"]
        if "explanation" in patch:
            q["explanation"] = patch["explanation"]
        # trap and shortcut were not handled at all, so every FIXES entry that
        # carried only those two keys applied as a silent no-op and the item
        # kept whatever it had.
        if "trap" in patch:
            q["trap"] = patch["trap"]
        if "shortcut" in patch:
            q["shortcut"] = patch["shortcut"]
        if "answerText" in patch:
            q["answerText"] = patch["answerText"]
        if "options" in patch:
            q["options"] = list(patch["options"])
        if "answer" in patch:
            value = patch["answer"]
            if isinstance(value, int):
                q["answer"] = value
            else:
                opts = q.get("options") or []
                if not opts:
                    problems.append(f"{qid}: has an answer but no options")
                else:
                    try:
                        q["answer"] = option_index(opts, value)
                    except ValueError as exc:
                        problems.append(f"{qid}: {exc}")

        # every MCQ must have a key that exists and a full option set
        if q.get("qtype") == "mcq":
            opts = q.get("options") or []
            if len(opts) != 4:
                problems.append(f"{qid}: {len(opts)} options")
            if len(set(o.strip() for o in opts)) != len(opts):
                problems.append(f"{qid}: duplicate options {opts}")
            if not (isinstance(q.get("answer"), int) and 0 <= q["answer"] < len(opts)):
                problems.append(f"{qid}: bad answer index {q.get('answer')}")

        if json.dumps(q, sort_keys=True, ensure_ascii=False) != before:
            changed.append(qid)

    print(f"fixes: {len(FIXES)}  changed: {len(changed)}  missing: {len(missing)}  problems: {len(problems)}")
    for m in missing:
        print("  MISSING", m)
    for p in problems:
        print("  PROBLEM", p)

    if args.dry_run:
        return
    if problems:
        print("refusing to write while problems remain")
        sys.exit(1)
    save(src, payload)
    print(f"wrote {DATA_PATH}")


if __name__ == "__main__":
    main()

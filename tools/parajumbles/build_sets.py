#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the five IPMAT-Indore-style paragraph-jumble sets as plain text.

Format follows IPMAT Indore 2026 Q86-Q90 exactly (see README.md):

  * four sentences per item, numbered 1-4 on screen in scrambled order
  * the answer is the order TYPED as four digits -- no options are printed
  * the key is derived from the scramble permutation, never typed by hand

The explanations get the same treatment: why_tokens stores them against the
CORRECT order with {0}..{3} tokens, and they are rendered here against the
displayed numbers, so prose and key cannot drift apart.
"""

import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_S = {}
for _mod in ("sets_01_05", "sets_06_10"):
    _S.update(_load(_mod, HERE / ("%s.py" % _mod)).SETS)
SETS = _S
_W = {}
for _mod in ("why_tokens", "why_tokens_06_10"):
    _W.update(_load(_mod, HERE / ("%s.py" % _mod)).WHY)
WHY = _W

HEADER = """IPMAT INDORE — PARAGRAPH JUMBLES — SET {sid} OF 10
{topic}
{subtitle}

INSTRUCTIONS
The four sentences numbered 1, 2, 3 and 4 below, when properly sequenced,
form a coherent paragraph. Decide the correct order and TYPE the sequence as
four digits in the answer box, for example 3142. Do not enter spaces, commas
or the sentence numbers in any other format.

There are no options. +4 for a correct sequence, and no penalty for a wrong
one, as on the paper.

{count} questions. Suggested time: {mins} minutes.

{divider}
"""


def key_of(p):
    """Displayed number, in correct order. p[i] is the correct index shown at
    position i+1, so displayed number of correct sentence c is p.index(c)+1."""
    return "".join(str(p.index(c) + 1) for c in range(4))


def render_why(template, p):
    """Map {0}..{3} (correct-order positions) to displayed numbers.

    str.format cannot be used here: {0} is read as a positional field, so the
    tokens are substituted directly instead.
    """
    return re.sub(r"\{(\d)\}", lambda m: str(p.index(int(m.group(1))) + 1),
                  template)


def render_set(sid):
    st = SETS[sid]
    n = len(st["items"])
    out = [HEADER.format(
        sid=sid, topic=st["title"].upper(), subtitle=st["subtitle"],
        count=n, mins=8, divider="=" * 74)]

    keys = []
    for i, it in enumerate(st["items"], 1):
        c, p = it["correct"], it["p"]
        key = key_of(p)
        keys.append(key)
        why = render_why(WHY[sid][i - 1], p)

        out.append("Q%d" % i)
        out.append("")
        for j in range(4):
            out.append("  %d. %s" % (j + 1, c[p[j]]))
        out.append("")
        out.append("  Your answer:  ____")
        out.append("")
        out.append("  " + "-" * 70)
        out.append("  Answer: %s" % key)
        out.append("  Why: %s" % why)
        out.append("")

    out.append("=" * 74)
    out.append("ANSWER KEY — SET %d" % sid)
    out.append("")
    for i, k in enumerate(keys, 1):
        out.append("  Q%-3d %s" % (i, k))
    out.append("")
    out.append("  %d of %d correct = %d marks." % (n, n, n * 4))
    out.append("")
    return "\n".join(out), keys


def main():
    outdir = HERE / "output"
    outdir.mkdir(exist_ok=True)
    allkeys = {}
    for sid in sorted(SETS):
        text, keys = render_set(sid)
        path = outdir / ("PARAGRAPH_JUMBLES_SET_%02d.txt" % sid)
        path.write_text(text, encoding="utf-8")
        allkeys[sid] = keys
        print("wrote %s  (%d questions)" % (path.name, len(keys)))

    # one combined file, for uploading as a single document
    combined = []
    combined.append("IPMAT INDORE — PARAGRAPH JUMBLES")
    combined.append("Ten sets of ten, 100 questions, with keys and explanations")
    combined.append("")
    combined.append("Format: type the four-digit order. No options are given, as on")
    combined.append("IPMAT Indore 2026 Q86-Q90.")
    combined.append("")
    combined.append("CONTENTS")
    for sid in sorted(SETS):
        combined.append("  Set %d  %s  —  %s" % (sid, SETS[sid]["title"],
                                                 SETS[sid]["subtitle"]))
    combined.append("")
    for sid in sorted(SETS):
        text, _ = render_set(sid)
        combined.append(text)
        combined.append("\n\n")
    cpath = outdir / "PARAGRAPH_JUMBLES_ALL_SETS.txt"
    cpath.write_text("\n".join(combined), encoding="utf-8")
    print("wrote %s" % cpath.name)

    # machine-readable key sheet, used by the probe
    import json
    kpath = HERE / "keys.json"
    kpath.write_text(json.dumps(allkeys, indent=2), encoding="utf-8")
    print("wrote keys.json")


if __name__ == "__main__":
    main()

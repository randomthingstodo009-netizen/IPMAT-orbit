# -*- coding: utf-8 -*-
"""Content-duplication gate for the VARC practice modules.

`duplicate_gate.py` guards the sectional papers by id. This one guards the
practice shelves by *content*, because the risk there is different: a new shelf
can pass every format probe and still be a reworded version of something a
candidate has already drilled. With 1,045 items in the bank, an author cannot
hold that in his head.

Two tests, both deliberately blunt, and both scoped to avoid crying wolf:

  1. QUESTION-ID COLLISION. Any id that one module writes into `DATA.bank` and
     another module also writes is a real fault: the loader skips an id that is
     already present (`if (DATA.bank[qid]) continue;`), so a collision silently
     drops an item and a shelf ends up one question short of its stated count.
     Only `BANK["..."]` keys count. The stream object is deliberately shared -
     every module falls back to `id: 'varc'` when the VARC stream is absent - so
     counting that would report two faults that are not faults.

  2. CROSS-MODULE SENTENCE REUSE. An eight-word-plus sentence that appears
     verbatim in two *different* modules is either a copy-paste or a template
     leak. Repeats *inside* one module are not flagged, because they are
     structure rather than reuse: an RC set attaches one passage to six
     questions, and every blank item opens with the same instruction.

Run: python3 tools/cloze_gate.py
Exit code 1 on any finding.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')

FILES = [
    'varc-fill-blanks.js',
    'varc-fill-blanks-2.js',
    'varc-cloze.js',
    'varc-rc-advanced.js',
    'varc-sectionals.js',
]

# Stems that are instructions rather than content, and so may repeat freely.
BOILERPLATE = re.compile(
    r'^(choose|select|pick|which|the following|read the passage|answer the)',
    re.I,
)


def load(name):
    path = os.path.join(SRC, name)
    if not os.path.exists(path):
        return None
    with open(path, encoding='utf-8') as fh:
        return fh.read()


def bank_ids(text):
    """Ids this module writes into the shared bank."""
    return set(re.findall(r'BANK\[\s*[\'"]([A-Za-z0-9][A-Za-z0-9\-_]*)[\'"]\s*\]', text))


def sentences(text):
    """Eight-word-plus sentences from item stems and passages.

    Scoped to `prompt:` and `passage:` literals. The explanation fields carry
    shared scaffolding on purpose ("Why the others fail: they share the register
    and miss the relation"), which is a house style rather than reuse, and
    flagging it would train the author to ignore this gate.
    """
    out = []
    for lit in re.findall(r'(?:prompt|passage):\s*"((?:[^"\\]|\\.){40,})"', text):
        for s in re.split(r'(?<=[.!?])\s+', lit):
            words = s.split()
            if len(words) >= 8:
                clean = ' '.join(re.sub(r'[^a-z0-9 ]', '', w.lower()) for w in words)
                if BOILERPLATE.match(clean):
                    continue
                out.append(clean)
    return out


def main():
    problems = []
    modules = {}
    for name in FILES:
        text = load(name)
        if text is not None:
            modules[name] = text

    owners = {}
    for name, text in modules.items():
        for qid in bank_ids(text):
            if qid in owners:
                problems.append('id collides: %s in %s and %s' % (qid, owners[qid], name))
            else:
                owners[qid] = name

    seen = {}
    for name, text in modules.items():
        for s in sentences(text):
            first = seen.get(s)
            if first is None:
                seen[s] = name
            elif first != name:
                problems.append('sentence reused across %s and %s: %s'
                                % (first, name, s[:70] + '...'))

    print('modules scanned: %d' % len(modules))
    print('bank ids seen: %d' % len(owners))
    if problems:
        print('\nPROBLEMS (%d)' % len(problems))
        for p in problems[:40]:
            print('  ' + p)
        return 1
    print('no bank-id collision, no sentence reused across modules')
    return 0


if __name__ == '__main__':
    sys.exit(main())

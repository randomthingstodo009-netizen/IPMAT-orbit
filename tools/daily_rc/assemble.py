#!/usr/bin/env python3
"""Collect the Daily RC banks into tools/daily_rc/passages.json.

Each bank_xN.py exposes PASSAGES, a list of passages. This script imports them
in order, validates every one (four options, a valid answer index, a written
explanation, five questions, a reasonable length), and writes the single JSON
file the course generator reads.

Usage:  python3 tools/daily_rc/assemble.py
"""

from pathlib import Path
import importlib.util
import json
import re
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE / 'passages.json'

MIN_WORDS = 380
MAX_WORDS = 620
WANT_QUESTIONS = 5
TYPES = {'main-idea', 'inference', 'tone', 'detail', 'application', 'assumption'}


def banks():
    files = sorted(HERE.glob('bank_*.py'))
    if not files:
        raise SystemExit('no bank_*.py files found')
    for path in files:
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        yield path.name, getattr(module, 'PASSAGES', [])


def check_one(p, where):
    problems = []
    if not p.get('passage') or not isinstance(p['passage'], list):
        problems.append('no passage paragraphs')
        return problems
    words = len(re.findall(r"[A-Za-z'\-]+", ' '.join(p['passage'])))
    if not (MIN_WORDS <= words <= MAX_WORDS):
        problems.append(f'{words} words, wanted {MIN_WORDS}-{MAX_WORDS}')
    qs = p.get('questions') or []
    if len(qs) != WANT_QUESTIONS:
        problems.append(f'{len(qs)} questions, wanted {WANT_QUESTIONS}')
    for i, q in enumerate(qs, 1):
        if q.get('type') not in TYPES:
            problems.append(f'q{i}: unknown type {q.get("type")!r}')
        opts = q.get('options') or []
        if len(opts) != 4:
            problems.append(f'q{i}: {len(opts)} options')
        if len({o.strip().lower() for o in opts}) != len(opts):
            problems.append(f'q{i}: duplicate options')
        if not isinstance(q.get('answer'), int) or not 0 <= q['answer'] < 4:
            problems.append(f'q{i}: bad answer index {q.get("answer")!r}')
        if len((q.get('why') or '').strip()) < 40:
            problems.append(f'q{i}: explanation too short')
        if not (q.get('q') or '').strip():
            problems.append(f'q{i}: empty stem')
    return [f'{where}: {x}' for x in problems]


def main():
    collected = []
    problems = []
    for name, passages in banks():
        for p in passages:
            problems += check_one(p, f'{name}/{p.get("id")}')
            collected.append(p)

    ids = [p.get('id') for p in collected]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        problems.append(f'duplicate ids: {sorted(dupes)}')

    if problems:
        print('Daily RC bank has problems:', file=sys.stderr)
        for line in problems:
            print('  ' + line, file=sys.stderr)
        raise SystemExit(1)

    OUT.write_text(json.dumps(collected, ensure_ascii=False, indent=1) + '\n')
    words = sum(len(re.findall(r"[A-Za-z'\-]+", ' '.join(p['passage']))) for p in collected)
    print(f'{len(collected)} passages, {len(collected) * WANT_QUESTIONS} questions, '
          f'{words:,} words of prose -> {OUT.relative_to(HERE.parent.parent)}')


if __name__ == '__main__':
    main()

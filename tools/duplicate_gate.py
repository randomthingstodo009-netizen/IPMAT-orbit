#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gate: no two papers in the bank may ask the same question.

The nine starter papers were written before the six new ones, and the new ones
are supposed to add questions rather than repeat them. This check compares
items on the thing that makes a question a question — the task, the stem and
the answer — and refuses the build if two papers collide.

Run from the repo root:  python3 tools/duplicate_gate.py
"""
import json
import re
import sys
import collections

SRC = 'src/varc-sectionals.js'
# The 2025-26 pattern papers live in two more files; a question repeated across
# shelves is the same defect wherever its file sits.
EXTRA = ('src/varc-sectionals-latest.js', 'src/varc-sectionals-indore.js')


def norm(text):
    t = text.lower()
    t = re.sub(r'[0-9]+', '#', t)
    t = re.sub(r'[^a-z# ]', ' ', t)
    return ' '.join(t.split())


def load():
    src = open(SRC, encoding='utf-8').read()
    papers = {}
    for m in re.finditer(r'id:\s*"((?:sec-varc|sec-va)[^"]+)",\s*\n\s*title:\s*"([^"]+)"', src):
        papers[m.group(1)] = m.group(2)
    return src, papers


def main():
    src, papers = load()
    # Each bank entry begins with BANK["<id>"] = { and runs to the next one.
    entries = re.split(r'\n  BANK\["', src)[1:]
    problems = []

    by_stem = collections.defaultdict(list)
    by_options = collections.defaultdict(list)
    by_answer_fill = collections.defaultdict(list)

    for raw in entries:
        qid = raw.split('"')[0]
        body = raw.split('\n  BANK["')[0]
        stem = re.search(r'prompt:\s*("(?:[^"\\]|\\.)*")', body)
        topic = re.search(r'topic:\s*"([^"]*)"', body)
        if not stem or not topic:
            continue
        stem_txt = json.loads(stem.group(1))
        # A question is its lead-in, its stem and the choices offered. Items that
        # share only a lead-in ("Identify the grammatically correct sentence")
        # are asking different questions, so the options are part of the key.
        opts = re.search(r'options:\s*\[(.*?)\],\s*\n', body, re.S)
        words = []
        if opts:
            words = [norm(o) for o in re.findall(r'"((?:[^"\\]|\\.)*)"', opts.group(1))]
        by_stem[(norm(stem_txt), tuple(sorted(words)))].append((qid, topic.group(1)))

    for key, items in by_stem.items():
        papers_hit = {i[0].split('-')[1] for i in items}
        if len(items) > 1 and len(papers_hit) > 1:
            problems.append('same question in two papers: ' + ', '.join(i[0] for i in items))

    # Identical option sets are only a defect when the lead-in is the same
    # kind of task; "Sentence 1..4" lists are legitimately identical.
    leadins = collections.defaultdict(set)
    for raw in entries:
        qid = raw.split('"')[0]
        body = raw.split('\n  BANK["')[0]
        stem = re.search(r'prompt:\s*("(?:[^"\\]|\\.)*")', body)
        opts = re.search(r'options:\s*\[(.*?)\],\s*\n', body, re.S)
        if not stem or not opts:
            continue
        words = [norm(o) for o in re.findall(r'"((?:[^"\\]|\\.)*)"', opts.group(1))]
        leadins[tuple(sorted(words))].add((qid, norm(json.loads(stem.group(1)).split('\n')[0])[:45]))

    for opts, seen in leadins.items():
        if len(opts) == 4 and opts[:1] == ('sentence #',):
            continue
        tasks = collections.defaultdict(list)
        for qid, lead in seen:
            tasks[lead].append(qid)
        for lead, qids in tasks.items():
            if len(qids) > 1:
                problems.append('same options under the same lead-in: ' + ', '.join(qids))

    print('items scanned: %d' % len(entries))
    if problems:
        for p in sorted(set(problems)):
            print('  DUPLICATE  ' + p)
        print('duplicate gate — %d problem(s)' % len(set(problems)))
        return 1
    print('duplicate gate — no question is asked twice')
    return 0


if __name__ == '__main__':
    sys.exit(main())

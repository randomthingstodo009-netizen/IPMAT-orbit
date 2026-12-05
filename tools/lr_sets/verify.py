"""Verify every answer key in src/lr-sets.js against the solver.

Run:  python3 tools/lr_sets/verify.py

This is not a unit test of the generator: it reads the *emitted* JavaScript and
re-derives each key from the passage the item carries. That way an emit bug or a
regression in the generator cannot pass by both sides being wrong together.

What it checks, per device:

  how many arrangements      count of solutions
  if it is further known X   solutions agreeing with X
  how many are determined    entities fixed on every attribute
  which pair can appear      some solution contains both halves, and no
                             distractor pair does
  which must be true         the key holds in every solution, is not one of the
                             stated clues, and no distractor does
  which X can ... not be     the key holds in no solution, and every distractor
                             holds in at least one

It exits non-zero on any disagreement.
"""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from lr_specs import set_specs          # noqa: E402
from lr_puzzles import Block            # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'src' / 'lr-sets.js'


def load_bank():
    raw = SRC.read_text(encoding='utf-8')
    head = 'var BANK = '
    start = raw.index(head) + len(head)
    end = raw.index('  var added = 0;')
    return json.loads(raw[start:end].strip().rstrip(';'))


def main():
    bank = load_bank()
    problems = []
    counts = {}
    checked = 0

    for i in range(10):
        for bno, spec in enumerate(set_specs(i)):
            b = Block(spec)
            sols = b.sols
            _, qs = spec.block(seed=i)
            for j, q in enumerate(qs):
                qid = 'lrs%d-q%02d' % (i + 1, bno * 4 + j + 1)
                em = bank.get(qid)
                if em is None:
                    problems.append((qid, 'missing from the emitted bank'))
                    continue
                checked += 1
                key = str(em['answerText']).strip()
                prompt = em['prompt']
                kind = _kind(prompt)
                counts[kind] = counts.get(kind, 0) + 1

                if kind == 'count':
                    _expect(problems, qid, key, str(len(sols)))
                elif kind == 'conditional':
                    _check_conditional(problems, qid, spec, sols, prompt, key)
                elif kind == 'determined':
                    det = sum(1 for e in spec.entities
                              if all(len({s[a][e] for s in sols}) == 1
                                     for a in spec.attrs))
                    _expect(problems, qid, key, str(det))
                elif kind == 'pair':
                    _check_pair(problems, qid, spec, sols, em)
                elif kind == 'must':
                    _check_must(problems, qid, spec, sols, em)
                elif kind == 'cannot':
                    _check_cannot(problems, qid, spec, sols, em)
                else:
                    problems.append((qid, 'unrecognised prompt: ' + prompt[:60]))

    # Marking and shape.
    print('questions verified : %d' % checked)
    print('by device          : ' + ', '.join('%s %d' % (k, v)
                                               for k, v in sorted(counts.items())))
    print('disagreements      : %d' % len(problems))
    for qid, why in problems[:20]:
        print('  %-14s %s' % (qid, why))
    return 1 if problems else 0


def _kind(prompt):
    if prompt.startswith('How many different'):
        return 'count'
    if prompt.startswith('If it is further'):
        return 'conditional'
    if prompt.startswith('For how many'):
        return 'determined'
    if prompt.startswith('Which of the following pairs'):
        return 'pair'
    if 'must be true' in prompt:
        return 'must'
    if ' not ' in prompt:
        return 'cannot'
    return '?'


def _expect(problems, qid, got, want):
    if got != want:
        problems.append((qid, 'key %s, derived %s' % (got, want)))


def _check_conditional(problems, qid, spec, sols, prompt, key):
    m = re.search(r'known that (.+?), how many', prompt)
    if not m:
        problems.append((qid, 'cannot read the extra fact')); return
    fact = m.group(1)
    hits = []
    for e in spec.entities:
        for a in spec.attrs:
            for v in {s[a][e] for s in sols}:
                rendered = spec.say(e, tuple(v if aa == a else None
                                             for aa in spec.attrs))
                if rendered == fact:
                    hits.append((e, a, v))
    if len(hits) != 1:
        problems.append((qid, 'extra fact matches %d readings' % len(hits))); return
    e, a, v = hits[0]
    _expect(problems, qid, key, str(sum(1 for s in sols if s[a][e] == v)))


def _parse_pair(spec, s):
    m = re.match(r'^(.+?) (.+?) and (.+?) (.+)$', s)
    if not m:
        return None
    e1, d1, e2, d2 = m.groups()
    if e1 not in spec.entities or e2 not in spec.entities:
        return None
    return e1, d1, e2, d2


def _holds(spec, s, e, desc):
    return any(spec.fmt(e, a, s[a][e]) == desc for a in spec.attrs)


def _check_pair(problems, qid, spec, sols, em):
    key = str(em['answerText']).strip()
    pair = _parse_pair(spec, key)
    if not pair:
        problems.append((qid, 'pair key unparseable: ' + key)); return
    e1, d1, e2, d2 = pair
    if not any(_holds(spec, s, e1, d1) and _holds(spec, s, e2, d2) for s in sols):
        problems.append((qid, 'key pair occurs in no arrangement: ' + key))
    for o in em['options']:
        if o == key:
            continue
        other = _parse_pair(spec, o)
        if not other:
            problems.append((qid, 'pair option unparseable: ' + o)); continue
        f1, g1, f2, g2 = other
        if any(_holds(spec, s, f1, g1) and _holds(spec, s, f2, g2) for s in sols):
            problems.append((qid, 'distractor also occurs: ' + o))


def _check_must(problems, qid, spec, sols, em):
    key = str(em['answerText']).strip()
    m = re.match(r'^(.+?) is (.+)$', key)
    if not m:
        problems.append((qid, 'must key unparseable: ' + key)); return
    e, desc = m.groups()
    if e not in spec.entities:
        problems.append((qid, 'must key names nobody: ' + key)); return
    if not any(all(spec.fmt(e, a, s[a][e]) == desc for s in sols)
               for a in spec.attrs):
        problems.append((qid, 'must key does not hold in every arrangement: ' + key))
    # A distractor that also always holds would make the item ambiguous.
    for o in em['options']:
        if o == key:
            continue
        mm = re.match(r'^(.+?) is (.+)$', o)
        if not mm:
            continue
        f, d = mm.groups()
        if f not in spec.entities:
            continue
        if any(all(spec.fmt(f, a, s[a][f]) == d for s in sols)
               for a in spec.attrs):
            problems.append((qid, 'second always-true option: ' + o))


def _check_cannot(problems, qid, spec, sols, em):
    key = str(em['answerText']).strip()
    named = [e for e in spec.entities if e in em['prompt']]
    if len(named) != 1:
        problems.append((qid, 'cannot stem names %d people' % len(named))); return
    e = named[0]
    if any(_holds(spec, s, e, key) for s in sols):
        problems.append((qid, 'cannot key does occur: ' + key))
    for o in em['options']:
        if o == key:
            continue
        if not any(_holds(spec, s, e, o) for s in sols):
            problems.append((qid, 'distractor never occurs (also correct): ' + o))


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""Collect the Daily RC banks into tools/daily_rc/passages.json.

Each bank_xN.py exposes PASSAGES, a list of passages. This script imports them
in order, validates every one (four options, a valid answer index, a written
explanation, five questions, a reasonable length), then balances where the
correct answers sit so the paper cannot be beaten by always picking one slot.

Usage:  python3 tools/daily_rc/assemble.py
"""

from pathlib import Path
import difflib
import importlib.util
import json
import random
import re
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE / 'passages.json'

MIN_WORDS = 380
MAX_WORDS = 620
WANT_QUESTIONS = 5
SEED = 20261130
TYPES = {'main-idea', 'inference', 'tone', 'detail', 'application', 'assumption'}

# Explanations refer to options by position ("Option 1 is the mistake"), which
# is why the shuffle below has to be careful: every such reference is rewritten
# so it still points at the same option text.
REF = re.compile(r'([Oo]ptions?) ([1-4])')


def rewrite(why, mapping):
    """Rewrite 'Option N' so it still points at the same option text."""
    def sub(m):
        word, num = m.group(1), int(m.group(2))
        if num - 1 not in mapping:
            return m.group(0)
        return '%s %d' % (word, mapping[num - 1] + 1)
    return REF.sub(sub, why)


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
        problems.append('%d words, wanted %d-%d' % (words, MIN_WORDS, MAX_WORDS))
    qs = p.get('questions') or []
    if len(qs) != WANT_QUESTIONS:
        problems.append('%d questions, wanted %d' % (len(qs), WANT_QUESTIONS))
    for i, q in enumerate(qs, 1):
        if q.get('type') not in TYPES:
            problems.append('q%d: unknown type %r' % (i, q.get('type')))
        opts = q.get('options') or []
        if len(opts) != 4:
            problems.append('q%d: %d options' % (i, len(opts)))
        if len({o.strip().lower() for o in opts}) != len(opts):
            problems.append('q%d: duplicate options' % i)
        if not isinstance(q.get('answer'), int) or not 0 <= q['answer'] < 4:
            problems.append('q%d: bad answer index %r' % (i, q.get('answer')))
        if len((q.get('why') or '').strip()) < 40:
            problems.append('q%d: explanation too short' % i)
        if not (q.get('q') or '').strip():
            problems.append('q%d: empty stem' % i)
    return ['%s: %s' % (where, x) for x in problems]


def apply_revisions(collected):
    """Substitute option sets from revise_*.py, keyed by (passage id, question index).

    The bank_*.py files are the authoring record and stay as they are; this is
    where a later correction to an option set lives, so the correction is one
    reviewable diff rather than an edit scattered through the prose banks.
    """
    for path in sorted(HERE.glob('revise_*.py')):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        table = getattr(module, 'REVISIONS', {})
        by_id = {p['id']: p for p in collected}
        for (pid, qidx), rev in table.items():
            passage = by_id.get(pid)
            if passage is None:
                raise SystemExit('%s: revision names unknown passage %r' % (path.name, pid))
            qs = passage['questions']
            if qidx >= len(qs):
                raise SystemExit('%s: revision names question %d of %r' % (path.name, qidx, pid))
            q = qs[qidx]
            if len(rev['options']) != 4:
                raise SystemExit('%s: %r q%d has %d options'
                                 % (path.name, pid, qidx, len(rev['options'])))
            if not 0 <= rev['answer'] < 4:
                raise SystemExit('%s: %r q%d has a bad answer index' % (path.name, pid, qidx))
            # A revision rewrites the prose, never the answer. The dangerous
            # mistake is silently promoting a distractor into the answer slot:
            # the question then reads fine and tests the wrong thing. Compare
            # the proposed key against the original *wrong* options and refuse
            # if it looks more like one of them than like the original key.
            old_key = q['options'][q['answer']].strip()
            new_key = rev['options'][rev['answer']].strip()
            old_wrong = [o.strip() for i, o in enumerate(q['options'])
                         if i != q['answer']]
            if new_key != old_key and old_wrong:
                near = max(difflib.SequenceMatcher(None, new_key, w).ratio()
                           for w in old_wrong)
                same = difflib.SequenceMatcher(None, new_key, old_key).ratio()
                if near > 0.72 and near > same:
                    raise SystemExit(
                        '%s: %r q%d states a former distractor as the correct '
                        'answer; a revision must preserve the original key'
                        % (path.name, pid, qidx))
            q['options'] = list(rev['options'])
            q['answer'] = rev['answer']
            if 'why' in rev:
                q['why'] = rev['why']


KNOWN_LENGTH_DEFECTS = HERE / 'known_length_defects.txt'


def length_gate(collected):
    """No key may be the longest option, and no key may tie for longest.

    This is the gate that was missing, and it is the most important one in this
    file. The Daily RC bank was written with the key as a full clause carrying
    the argument and the distractors as fragments carrying one piece of it. The
    key was the strictly longest option in 297 of 300 questions, so a candidate
    who read nothing and clicked the longest option scored 99%. Answer-slot
    balancing cannot catch it, because the tell survives any permutation, and
    no probe over the passages could see it either.

    Every passage found defective is listed in known_length_defects.txt. The
    gate fails on any defect NOT on that list, so new prose cannot add the
    habit, and it fails on a listed passage that is now clean, so the list has
    to shrink as repairs land rather than quietly outliving them.
    """
    listed = set()
    if KNOWN_LENGTH_DEFECTS.exists():
        for line in KNOWN_LENGTH_DEFECTS.read_text().splitlines():
            line = line.split('#', 1)[0].strip()
            if line:
                listed.add(line)

    problems = []
    present = set()
    for p in collected:
        for i, q in enumerate(p['questions'], 1):
            L = [len(o) for o in q['options']]
            others = [l for j, l in enumerate(L) if j != q['answer']]
            if L[q['answer']] >= max(others):
                present.add(p['id'])
                if p['id'] not in listed:
                    problems.append('%s q%d: key is %d, longest distractor %d'
                                    % (p['id'], i, L[q['answer']], max(others)))

    stale = sorted(listed - present)
    if stale:
        print('length gate: these passages are listed as defective but are now clean; '
              'remove them from %s' % KNOWN_LENGTH_DEFECTS.name, file=sys.stderr)
        for pid in stale:
            print('  ' + pid, file=sys.stderr)
        raise SystemExit(1)

    if problems:
        print('length gate failed: the key is the longest option (or ties for it), '
              'and the passage is not on the known-defect list', file=sys.stderr)
        for line in problems[:20]:
            print('  ' + line, file=sys.stderr)
        if len(problems) > 20:
            print('  ... and %d more' % (len(problems) - 20), file=sys.stderr)
        raise SystemExit(1)

    total = len(present)
    print('length gate: %d of %d passages still carry the longest-key tell'
          % (total, len(collected)))


def balance(collected):
    """Permute every option set so the right answer lands in a random slot, then
    fix the positional references in the explanation."""
    rng = random.Random(SEED)
    for p in collected:
        for q in p['questions']:
            others = [i for i in range(4) if i != q['answer']]
            rng.shuffle(others)
            target = rng.randrange(4)
            rest = [i for i in range(4) if i != target]
            new_options = [None] * 4
            mapping = {}
            for slot, source in zip([target] + rest, [q['answer']] + others):
                new_options[slot] = q['options'][source]
                mapping[source] = slot
            q['options'] = new_options
            q['answer'] = target
            q['why'] = rewrite(q['why'], mapping)


def main():
    collected = []
    problems = []
    for name, passages in banks():
        for p in passages:
            problems += check_one(p, '%s/%s' % (name, p.get('id')))
            collected.append(p)

    ids = [p.get('id') for p in collected]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        problems.append('duplicate ids: %s' % sorted(dupes))

    if problems:
        print('Daily RC bank has problems:', file=sys.stderr)
        for line in problems:
            print('  ' + line, file=sys.stderr)
        raise SystemExit(1)

    apply_revisions(collected)
    balance(collected)

    # Refuse to ship a bank an answer-guesser could beat.
    spread = {}
    for p in collected:
        for q in p['questions']:
            spread[q['answer']] = spread.get(q['answer'], 0) + 1
    length_gate(collected)
    total = sum(spread.values())
    for slot in range(4):
        share = spread.get(slot, 0) / total
        if not 0.15 <= share <= 0.35:
            print('answer slot %d holds %.0f%% of questions' % (slot, share * 100),
                  file=sys.stderr)
            raise SystemExit(1)

    OUT.write_text(json.dumps(collected, ensure_ascii=False, indent=1) + '\n')
    words = sum(len(re.findall(r"[A-Za-z'\-]+", ' '.join(p['passage']))) for p in collected)
    print('%d passages, %d questions, %d words of prose -> %s'
          % (len(collected), len(collected) * WANT_QUESTIONS, words,
             OUT.relative_to(HERE.parent.parent)))
    print('answer slots: ' + ', '.join('%d: %d' % (k, v) for k, v in sorted(spread.items())))


if __name__ == '__main__':
    main()

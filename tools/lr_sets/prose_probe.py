"""Fail if the LR shelf ships prose a candidate can see is broken.

The key verifier proves every answer is right; it cannot see a sentence that is
wrong. The LR shelf is 250 questions of generated English, and almost every
wording fault found by hand in this audit was invisible to the existing gates:

  * "Bhavna takes on the second floor ... on the first floor never occurs" --
    a formatter's output ("on the second floor") plugged into a sentence that
    already had a verb.
  * "Gita is Chennai", "Jaya is not Tamil" -- a bare-valued attribute given a
    plain copula, because the passage renderer and `Spec.say()` had drifted
    apart and only one of them knew about the verb table.
  * "Bhavna is on on the second floor", "Vidya be in Finance" -- the
    preposition supplied twice, and an infinitive used as a finite verb.
  * "Which of the following rooms can Uday not live in?" emitted as a TYPED
    question, with the options stripped: it asks a candidate to choose from a
    list that is not there.

Each of those is a pattern, so each becomes a check here. The point is not that
these exact sentences are banned -- it is that a generator with 250 questions
and no prose gate ships this class of fault indefinitely.

    python3 tools/lr_sets/prose_probe.py
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import verify  # noqa: E402  (reuses the bank loader)

FIELDS = ('prompt', 'passage', 'explanation', 'shortcut', 'trap', 'direction')

BARE_VALUES = ('Delhi', 'Mumbai', 'Kolkata', 'Chennai', 'Pune',
               'Hindi', 'Marathi', 'Bengali', 'Tamil', 'Urdu')

CHECKS = [
    # The formatter already carries the preposition, so a verb that also carries
    # one doubles it: "is on on the second floor", "lives in in seat 4".
    ('a preposition supplied twice',
     r'\b(?:is|are|was|were|be|lives|lived|sits|sat)\s+'
     r'(?:on on|in in|to to|from from|at at)\b'),

    # An infinitive used as a finite verb: "Vidya be in Finance", "Bhavna be
    # seen on Wednesday". "can Bhavna be on?" is correct English -- a modal
    # takes the infinitive -- so the modal has to be excluded, and it sits
    # BEFORE the name rather than before "be".
    ('an infinitive where a finite verb belongs',
     r'(?:\b(?:is|are|was|were|and|;|,)\s+be\s+\w+'
     r'|(?<!can )(?<!could )(?<!will )(?<!would )(?<!should )(?<!may )'
     r'(?<!might )(?<!must )(?<!does )(?<!did )'
     r'\b[A-Z][a-z]+\s+be\s+(?:in|on|from|seen|delivered)\b)'),

    # A bare-valued attribute given a plain copula: "Gita is Chennai".
    ('a bare value after a copula',
     r'\b(?:is|is not|are|are not)\s+(?:%s)\b' % '|'.join(BARE_VALUES)),

    # do-support: "Jaya speaks not Hindi".
    ('a negated verb without do-support', r'\bspeaks not\b|\blives not\b'),

    # A formatted phrase used as a direct object.
    ('a formatted phrase used as an object', r'\btakes (?:on|in|from)\b'),

    # A stem that promises something the item does not carry.
    ('a promise of a complete list', r'complete list'),

    # Whitespace and punctuation, which every generator gets wrong once.
    ('a double space', r'[^\n]  [^\n]'),
    # An ellipsis is deliberate ("... and 9 more"), so only a lone full stop
    # counts. The digit guard leaves ordinals and decimals alone.
    ('a space before punctuation',
     r'\s(?:[,;:](?!\d)|\.(?!\.\.)|\?(?!\d))'),
    ('empty brackets', r'\(\s*\)|\[\s*\]'),
]


def blob(em):
    parts = [str(em.get(f, '')) for f in FIELDS]
    parts.extend(str(o) for o in (em.get('options') or []))
    return '\n'.join(p for p in parts if p)


def main():
    bank = verify.load_bank()
    problems = []

    for qid in sorted(bank):
        em = bank[qid]
        text = blob(em)

        for name, pattern in CHECKS:
            for m in re.finditer(pattern, text):
                frag = text[max(0, m.start() - 45):m.end() + 25]
                problems.append((qid, name, frag.replace('\n', ' | ')))

        # A "which of the following" stem offers a list. A typed item has no
        # list, so the pair is unanswerable -- and two such items did ship.
        if (em.get('qtype') != 'mcq'
                and 'which of the following' in str(em.get('prompt', '')).lower()):
            problems.append((qid, 'typed item promising options',
                             str(em.get('prompt'))[:70]))

        # A multiple-choice item must carry exactly four distinct options, and
        # the printed key must be one of them.
        if em.get('qtype') == 'mcq':
            opts = em.get('options') or []
            if len(opts) != 4:
                problems.append((qid, 'mcq with %d options' % len(opts), ''))
            elif len(set(opts)) != 4:
                problems.append((qid, 'duplicate options', str(opts)))
            elif opts[em.get('answer')] != em.get('answerText'):
                problems.append((qid, 'option list does not match the key',
                                 str(opts)))

        # The prompt must end like a question and start with a capital.
        p = str(em.get('prompt', ''))
        if not p.endswith(('?', '.')):
            problems.append((qid, 'prompt does not end like a question', p[-40:]))
        if p[:1].islower():
            problems.append((qid, 'prompt starts lower case', p[:40]))

    if problems:
        print('FAIL: %d prose problem(s) in the LR shelf' % len(problems))
        seen = {}
        for qid, name, frag in problems:
            seen.setdefault(name, []).append((qid, frag))
        for name, items in seen.items():
            print('\n  %s  (%d)' % (name, len(items)))
            for qid, frag in items[:6]:
                print('    %-12s %s' % (qid, frag.strip()[:120]))
            if len(items) > 6:
                print('    ... and %d more' % (len(items) - 6))
        return 1

    print('prose probe clean: %d questions, %d patterns, 0 problems'
          % (len(bank), len(CHECKS)))
    return 0


if __name__ == '__main__':
    sys.exit(main())

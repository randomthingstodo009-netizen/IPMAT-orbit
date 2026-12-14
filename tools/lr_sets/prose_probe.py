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

# "one survives" / "one remains" are verbs in the singular, not nouns that
# should be plural-less, so a regex alone cannot tell them apart.
_PLURAL_VERBS = {'survives', 'remains', 'exists', 'holds', 'occurs', 'counts',
                 'appears', 'follows', 'matches', 'differs', 'fits', 'works',
                 'comes', 'goes', 'does', 'is', 'was', 'has', 'governs'}

# A count of one takes a singular noun: "12 edges with 1 non-corner cubes" is
# the fault this check exists for. Three things make it awkward as a regex:
#
#   * the noun can be hyphenated, so "[a-z]+s" alone misses it;
#   * "one of them lives" is correct English, and a phrase matcher that reaches
#     past "of" flags the whole shelf (it did: 246 hits);
#   * "one survives" and "one remains" are verbs, not nouns.
#
# So the check reads the word straight after the count, skips "of" and the
# plural verbs, and then looks at the following word for the plural head noun.
_ONE_THEN_NOUN = r'\b(?:1|one)\s+((?:[a-z]+-)*)([a-z]+)\b'
_PLURAL_VERBS = {'survives', 'remains', 'exists', 'holds', 'occurs', 'counts',
                 'appears', 'follows', 'matches', 'differs', 'fits', 'works',
                 'comes', 'goes', 'does', 'is', 'was', 'has', 'governs',
                 'less', 'plus', 'minus'}
# A count of one is followed by its noun. These words can follow "one" without
# being that noun: determiners ("asks for one the clues imply"), prepositions
# ("reading one arrangement as the arrangement"), and units of measurement
# ("cut into 1 cm cubes", where the head noun is "cubes" but the count applies
# to centimetres, not to cubes).
_NOT_A_HEAD_NOUN = {'the', 'a', 'an', 'this', 'that', 'these', 'those', 'which',
                    'who', 'whom', 'whose', 'it', 'its', 'his', 'her', 'their',
                    'our', 'my', 'your', 'each', 'every',
                    'as', 'of', 'in', 'on', 'at', 'to', 'for', 'with', 'by',
                    'from', 'into', 'than', 'and', 'or', 'but', 'is', 'was',
                    'cm', 'mm', 'm', 'km', 'kg', 'g', 'ml', 'l', 'hour', 'day'}


class _OnePlural:
    """A falsy-looking match object: only the span is used by the caller."""

    def __init__(self, start, end):
        self._start, self._end = start, end

    def start(self):
        return self._start

    def end(self):
        return self._end


def _one_plural(text):
    """Yield a count of one followed by a plural head noun."""
    for m in re.finditer(_ONE_THEN_NOUN, text, re.I):
        head = m.group(2).lower()
        if head in _PLURAL_VERBS or head in _NOT_A_HEAD_NOUN:
            continue
        after = re.match(r'\s*([a-z]+)', text[m.end():])
        if not after:
            continue
        word = after.group(1).lower()
        # The word after the head is the head noun only when it is a noun
        # phrase that belongs to the same count. "reading one arrangement as
        # the arrangement" has a preposition there and then a determiner, so
        # the plural belongs to a different phrase entirely.
        if word in _NOT_A_HEAD_NOUN or word in _PLURAL_VERBS:
            continue
        if not word.endswith('s') or word.endswith('ss'):
            continue
        yield _OnePlural(m.start(), m.end() + after.start(1) + len(word))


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

    # Number and noun have to agree: "12 edges with 1 non-corner cubes each".
    # The noun can be hyphenated or multi-word, which is why the simple
    # "[a-z]+s" version of this check missed the one this audit shipped.
    # "one survives" is a verb, not a noun, so those are excluded below.
    ('a count of one followed by a plural noun', _one_plural),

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
            # A check is either a regular expression or a callable that yields
            # matches, for the rules too grammatical to express as one pattern.
            matches = (pattern(text) if callable(pattern)
                       else re.finditer(pattern, text))
            for m in matches:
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

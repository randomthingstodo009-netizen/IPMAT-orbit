"""Question devices for the Coding–Decoding shelf.

Every question is built the same way round: a cipher is stated, a known word is
run through it, and the candidate is asked to run the inverse. The key is the
word that went in, so an inverse that disagrees with its cipher cannot produce a
question at all -- `Cipher.round_trips` is asserted before an item is built.

Distractors are the specific slips: applying the cipher instead of its inverse
(the commonest mistake of all), moving by one term too few in a positional code,
and reversing when the cipher did not.
"""

import code_model as C

WORDS = [
    'TABLE', 'HOUSE', 'PLANT', 'CLOUD', 'STONE', 'BRAIN', 'CHAIR', 'FIELD',
    'GRAPE', 'HONEY', 'LEMON', 'MONEY', 'NIGHT', 'OCEAN', 'PIANO', 'QUEEN',
    'RIVER', 'SHEEP', 'TIGER', 'UNCLE', 'VOICE', 'WATER', 'YOUTH', 'ZEBRA',
]


def mcq(prompt, correct, wrongs, explanation, shortcut, trap, tags):
    opts = []
    for o in [correct] + list(wrongs):
        if o not in opts:
            opts.append(o)
    assert len(opts) == 4, 'need 4 distinct options, got %r for %r' % (opts, prompt)
    k = sum(ord(c) * (i + 1) for i, c in enumerate(prompt)) % 4
    if k:
        opts = opts[k:] + opts[:k]
    return {'qtype': 'mcq', 'prompt': prompt, 'options': opts,
            'answer': opts.index(correct), 'explanation': explanation,
            'shortcut': shortcut, 'trap': trap, 'tags': tags}


def _try(fn, *args):
    """A candidate distractor, or None when the cipher cannot produce it.

    Some ciphers are partial: a keyboard code has no neighbour for a letter at
    the end of a row, so asking it to decode one raises. A *distractor* must
    never be able to fail an item, so each candidate is attempted and dropped if
    the cipher refuses it.
    """
    try:
        out = fn(*args)
    except (AssertionError, ValueError, IndexError):
        return None
    return out if out and out.isalpha() and out.isupper() else None


def _shift_variants(cipher, text):
    """The same text one shift out, in each direction, for the alphabet ciphers."""
    if cipher.kind not in ('shift', 'reverse'):
        return []
    k = cipher.params['k']
    out = []
    for delta in (1, -1):
        alt = C.shift(k + delta)
        if cipher.kind == 'reverse':
            out.append(alt.encode(text[::-1]))
        else:
            out.append(alt.encode(text))
    return out


def encode_item(cipher, example_word, ask_word):
    """'In a certain code, X is written as Y. How is W written?'

    One cipher, two words through it: the example shows the rule and the question
    applies it. The key is `cipher.encode(ask_word)`, computed -- and since the
    example went through the same function, a wrong rule cannot make the example
    fit.
    """
    assert cipher.round_trips(example_word), \
        'cipher is not invertible on %r' % example_word
    assert cipher.round_trips(ask_word), \
        'cipher is not invertible on %r' % ask_word
    assert example_word != ask_word, 'the example and the question are one word'
    correct = cipher.encode(ask_word)
    wrongs = [
        # the classic slip: decoding when the question asks for encoding
        _try(cipher.decode, cipher.encode(ask_word)),
        _try(cipher.decode, ask_word),
        ask_word[::-1],
    ]
    for alt in _shift_variants(cipher, ask_word):
        wrongs.append(_try(lambda w: w, alt))
    # The example word is a giveaway, not a distractor: it is printed in the
    # prompt, so a candidate can see it is not the answer without decoding
    # anything. It is excluded from the choices.
    excluded = {correct, example_word, cipher.encode(example_word)}
    uniq = []
    for w in wrongs:
        if w and w not in excluded and w.isalpha() and w not in uniq:
            uniq.append(w)
    if len(uniq) < 3:
        # A cipher with no shift variants (position, keyboard) needs the rest
        # from the word itself. A wrong answer is still a word the rule could
        # plausibly have produced, never a random string.
        for w in (_try(cipher.encode, ask_word[::-1]), ask_word,
                  _try(cipher.decode, correct), correct[::-1]):
            if w and w not in excluded and w.isalpha() and w not in uniq:
                uniq.append(w)
    return mcq(
        'In a certain code language, %s is written as %s. How is %s written in '
        'that code?' % (example_word, cipher.encode(example_word), ask_word),
        correct, uniq[:3],
        'The code works by %s. Applying that rule to %s gives %s.'
        % (cipher.describe, ask_word, correct),
        'Read the rule off the example, then apply it to the new word. Do not '
        'try to remember the example; the rule is what transfers.',
        'Applying the rule in the wrong direction. The example shows plain to '
        'code, so the question is answered the same way round.',
        ['DEDUCE'])


def decode_to_plain_item(cipher, word):
    """The inverse direction: 'if X is written as Y in that code, what is Z?'

    Here the question *is* the inverse, so the key is the plain word and the
    distractors are the ways of forgetting to undo.
    """
    assert cipher.round_trips(word)
    code = cipher.encode(word)
    correct = word
    cands = [
        _try(cipher.encode, word),            # coded it again
        _try(cipher.decode, correct),         # undid it twice
        _try(cipher.decode, code),            # never left the code
        correct[::-1],
    ]
    uniq = []
    for w in cands:
        if w and w != correct and w.isalpha() and w not in uniq:
            uniq.append(w)
    for w in (code, correct[::-1]):
        if len(uniq) >= 3:
            break
        if w not in uniq and w != correct:
            uniq.append(w)
    return mcq(
        'In a certain code language, %s is written as %s. What does the word %s '
        'stand for in that code?' % (word, code, code),
        correct, uniq[:3],
        'The code works by %s. Reversing the rule on %s gives %s.'
        % (cipher.describe, code, correct),
        'The example gives the rule; the new word runs it backwards. Keep the two '
        'directions apart.',
        'Applying the rule a second time in the same direction instead of undoing '
        'it.',
        ['DEDUCE'])


def digit_item(cipher, number, other):
    """A number code: each digit moved the same number of places."""
    assert cipher.kind == 'digits'
    code = cipher.encode(number)
    return mcq(
        'In a certain code, the number %s is written as %s. How is %s written in '
        'that code?' % (number, code, other),
        cipher.encode(other),
        [cipher.decode(other), number, cipher.encode(other)[::-1]],
        'The code works by %s. Applying that rule to %s gives %s.'
        % (cipher.describe, other, cipher.encode(other)),
        'Read one digit at a time; the rule never carries between digits.',
        'Carrying between digits as in ordinary addition. Each digit is coded on '
        'its own, and 0 follows 9 rather than stopping.',
        ['COUNT'])


def letter_value_item(word):
    """A=1 ... Z=26 for each letter, joined."""
    return mcq(
        'In a certain code, each letter is replaced by its position in the '
        'alphabet, so that A is 1 and Z is 26. How is the word %s written in that '
        'code?' % word,
        C.letter_value(word),
        [C.letter_value(word[::-1]),
         '-'.join(str(int(x) + 1) for x in C.letter_value(word).split('-')),
         str(C.value_of(word))],
        'Each letter is replaced by its alphabet position: %s. Joined in order '
        'that gives %s.'
        % (', '.join('%s is %d' % (c, C.ALPHA[c]) for c in word),
           C.letter_value(word)),
        'Learn the few that are asked: A=1, E=5, J=10, N=14, S=19, T=20, Z=26.',
        'Adding the positions instead of writing each one out. The sum is a '
        'different question.',
        ['COUNT'])


def value_sum_item(word):
    """The sum of the letters' positions -- the papers' other letter-value shape."""
    return mcq(
        'If A is 1, B is 2 and so on up to Z as 26, what is the sum of the values '
        'of the letters in the word %s?' % word,
        str(C.value_of(word)),
        [str(C.value_of(word) - C.ALPHA[word[-1]]),
         str(C.value_of(word) + 1),
         C.letter_value(word)],
        'The letters are worth %s, and their sum is %d.'
        % (' + '.join(str(C.ALPHA[c]) for c in word), C.value_of(word)),
        'Add the positions in the order they come; no rearrangement is needed.',
        'Writing out the positions as a code instead of adding them, which '
        'answers the other letter-value question.',
        ['COUNT'])

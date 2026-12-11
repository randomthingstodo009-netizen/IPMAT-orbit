"""Coding–decoding, with the key derived from the cipher rather than written.

The papers set four cipher shapes, and each is a *function* here, so a question
is answered by running the function that is described in the prompt:

    shift       every letter moved k places along the alphabet
    position    each letter moved by its own position in the word
    reverse     the word reversed, then shifted by a fixed amount
    keyboard    letters replaced by the one beside them on the keyboard row

The principle that matters: `encode()` is the cipher and `decode()` is its
inverse, and a question is built by encoding a *known* word and asking the
candidate to decode it. The answer is therefore the word that went in, not a
word typed beside the question, and an inverse that disagrees with its cipher
cannot produce a question at all.

The same shape covers number coding (a digit substitution) and letter-value
coding (A=1 ... Z=26), which the papers mix into the same blocks.
"""

LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
ALPHA = {c: i for i, c in enumerate(LETTERS, start=1)}

# The keyboard rows, as a cipher that replaces a letter by its right neighbour.
KEY_ROWS = ['QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM']


class Cipher:
    """A named pair (encode, decode) over upper-case words."""

    def __init__(self, kind, encode, decode, describe, params=None):
        self.kind = kind
        self._encode = encode
        self._decode = decode
        self.describe = describe
        self.params = params or {}

    # A digit code's output is digits, so the sanity test is per cipher rather
    # than "must be letters" for all of them.
    _ALPHABET_TEST = {'digits': str.isdigit}

    def encode(self, word):
        out = self._encode(word.upper())
        test = self._ALPHABET_TEST.get(self.kind, str.isalpha)
        assert test(out), '%s cipher produced %r for %r' % (self.kind, out, word)
        return out

    def decode(self, word):
        out = self._decode(word.upper())
        test = self._ALPHABET_TEST.get(self.kind, str.isalpha)
        assert test(out), '%s inverse produced %r for %r' % (self.kind, out, word)
        return out

    def round_trips(self, word):
        """The cipher and its inverse must be inverses, or nothing here is usable.

        Returns False rather than raising when the cipher cannot encode the word
        at all -- a keyboard code has no neighbour for a letter at the end of a
        row, and "this word is unusable here" is an answer to the question, not a
        crash in the middle of building a paper.
        """
        try:
            return self.decode(self.encode(word)) == word.upper()
        except (AssertionError, ValueError, IndexError):
            return False


# ==========================================================================
# the four ciphers
# ==========================================================================
def shift(k):
    def enc(w):
        return ''.join(LETTERS[(LETTERS.index(c) + k) % 26] for c in w)

    def dec(w):
        return ''.join(LETTERS[(LETTERS.index(c) - k) % 26] for c in w)

    return Cipher('shift', enc, dec,
                  'each letter is moved %d place%s forward in the alphabet'
                  % (k, '' if k == 1 else 's'), {'k': k})


def positional(step=1, start=0):
    """Each letter is moved by its own position in the word (1st by 1, 2nd by 2...)."""
    def enc(w):
        return ''.join(LETTERS[(LETTERS.index(c) + (i + 1) * step) % 26]
                       for i, c in enumerate(w))

    def dec(w):
        return ''.join(LETTERS[(LETTERS.index(c) - (i + 1) * step) % 26]
                       for i, c in enumerate(w))

    return Cipher('position', enc, dec,
                  'each letter is moved forward by its own position in the word '
                  '(the first by 1, the second by 2, and so on)',
                  {'step': step})


def reverse_shift(k):
    """The word is written backwards, then every letter is moved k places."""
    base = shift(k)

    def enc(w):
        return base.encode(w[::-1])

    def dec(w):
        return base.decode(w)[::-1]

    return Cipher('reverse', enc, dec,
                  'the word is written backwards and then each letter is moved '
                  '%d place%s forward' % (k, '' if k == 1 else 's'), {'k': k})


def keyboard(direction='right'):
    """Each letter is replaced by its neighbour on the same keyboard row."""
    def enc(w):
        out = []
        for c in w:
            for row in KEY_ROWS:
                if c in row:
                    i = row.index(c)
                    j = i + 1 if direction == 'right' else i - 1
                    assert 0 <= j < len(row), \
                        'no %s neighbour for %s' % (direction, c)
                    out.append(row[j])
                    break
            else:
                raise AssertionError('%s is not on the keyboard' % c)
        return ''.join(out)

    def dec(w):
        out = []
        for c in w:
            for row in KEY_ROWS:
                if c in row:
                    i = row.index(c)
                    j = i - 1 if direction == 'right' else i + 1
                    assert 0 <= j < len(row), \
                        'no %s neighbour for %s' % (direction, c)
                    out.append(row[j])
                    break
            else:
                raise AssertionError('%s is not on the keyboard' % c)
        return ''.join(out)

    return Cipher('keyboard', enc, dec,
                  'each letter is replaced by the letter immediately to its '
                  '%s on the keyboard' % direction, {'direction': direction})


# ==========================================================================
# number and letter-value codings
# ==========================================================================
def digit_shift(k):
    """Each digit is moved k places round the digits, 0 following 9."""
    def enc(n):
        assert n.isdigit()
        return ''.join(str((int(d) + k) % 10) for d in n)

    def dec(n):
        assert n.isdigit()
        return ''.join(str((int(d) - k) % 10) for d in n)

    return Cipher('digits', enc, dec,
                  'each digit is moved %d place%s forward, with 0 following 9'
                  % (k, '' if k == 1 else 's'), {'k': k})


def letter_value(word):
    """A=1, B=2 ... Z=26, joined by hyphens: the papers' number-for-letter code."""
    return '-'.join(str(ALPHA[c]) for c in word.upper())


def value_of(word):
    """Sum of letter values -- the second half of a letter-value question."""
    return sum(ALPHA[c] for c in word.upper())

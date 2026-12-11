"""Independent re-derivation of every Coding–Decoding key.

No cipher is imported. The verifier reads the example out of each printed prompt
and *works out which kind of code it is* -- a fixed letter shift, a positional
shift, a reversal plus a shift, or a keyboard neighbour -- by testing each
reading against every letter of the example. It then applies the rule it found
to the word being asked about, and compares with the key.

The point is that the verifier has to *identify the cipher*, not be told it. If
the generator mislabelled a code, or drifted from the example it printed, the
verifier would find a rule that fits the example but not the answer.

    python3 tools/lrdi_topics/verify_code.py
"""

import re
import sys

LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
ALPHA = {c: i for i, c in enumerate(LETTERS, start=1)}
KEY_ROWS = ['QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM']

PAIR = re.compile(r'In a certain code language, ([A-Z]+) is written as ([A-Z]+)\.')


# ==========================================================================
# the four families, re-implemented here from scratch
# ==========================================================================
def shift_amount(word, code):
    """k if code is every letter of word moved k places, else None."""
    if len(word) != len(code):
        return None
    k = (LETTERS.index(code[0]) - LETTERS.index(word[0])) % 26
    if all(LETTERS[(LETTERS.index(a) + k) % 26] == b for a, b in zip(word, code)):
        return k
    return None


def positional_step(word, code):
    """s if code moves the nth letter by n*s places, else None."""
    if len(word) != len(code):
        return None
    diffs = []
    for i, (a, b) in enumerate(zip(word, code)):
        diffs.append(((LETTERS.index(b) - LETTERS.index(a)) % 26, i + 1))
    # every (diff, position) pair must satisfy diff = position * s (mod 26)
    for s in range(1, 26):
        if all((i + 1) * s % 26 == d for d, i in [(d, p - 1) for d, p in diffs]):
            return s
    return None


def reverse_shift_amount(word, code):
    """k if code is word reversed then shifted k, else None."""
    return shift_amount(word[::-1], code)


def keyboard_step(word, code, direction):
    """True if every letter of code is the neighbour of word's letter."""
    if len(word) != len(code):
        return False
    for a, b in zip(word, code):
        found = False
        for row in KEY_ROWS:
            if a in row:
                i = row.index(a)
                j = i + 1 if direction == 'right' else i - 1
                if 0 <= j < len(row) and row[j] == b:
                    found = True
                break
        if not found:
            return False
    return True


def identify(word, code):
    """The rule that turns `word` into `code`, as (kind, param), or None.

    Order matters: a positional code can look like a plain shift when the word is
    one letter long, so the more specific readings are tested first. A keyboard
    code is checked last because it fits only the letters that sit together on a
    row.
    """
    # the reversal has to be recognised before a plain shift: "AB" -> "BA" is
    # both a reversal with no shift and a shift of 25 with a reversal of nothing
    k_rev = reverse_shift_amount(word, code)
    if k_rev is not None and word != word[::-1]:
        return ('reverse', k_rev)
    k = shift_amount(word, code)
    if k is not None:
        return ('shift', k)
    s = positional_step(word, code)
    if s is not None:
        return ('position', s)
    for d in ('right', 'left'):
        if keyboard_step(word, code, d):
            return ('keyboard', d)
    return None


def apply_rule(rule, word, reverse=False):
    """Encode `word` by the rule, or decode it when `reverse` is set."""
    kind, param = rule
    if kind == 'shift':
        k = -param if reverse else param
        return ''.join(LETTERS[(LETTERS.index(c) + k) % 26] for c in word)
    if kind == 'reverse':
        k = -param if reverse else param
        w = word[::-1] if not reverse else word
        out = ''.join(LETTERS[(LETTERS.index(c) + k) % 26] for c in w)
        return out if not reverse else out[::-1]
    if kind == 'position':
        sign = -1 if reverse else 1
        return ''.join(LETTERS[(LETTERS.index(c) + sign * (i + 1) * param) % 26]
                       for i, c in enumerate(word))
    if kind == 'keyboard':
        # reversing a keyboard code means stepping the other way
        step = (-1 if param == 'right' else 1) if reverse else \
               (1 if param == 'right' else -1)
        out = []
        for c in word:
            for row in KEY_ROWS:
                if c in row:
                    out.append(row[row.index(c) + step])
                    break
        return ''.join(out)
    raise AssertionError(kind)


# ==========================================================================
def check_items(items):
    bad, handled = [], 0
    for q in items:
        p = q['prompt']
        key = q['options'][q['answer']]

        # ---- letter-value questions are their own family
        m = re.search(r'each letter is replaced by its position in the alphabet.*?'
                      r'the word ([A-Z]+) written', p)
        if m:
            handled += 1
            want = '-'.join(str(ALPHA[c]) for c in m.group(1))
            if key != want:
                bad.append((p, key, want))
            continue

        m = re.search(r'sum of the values of the letters in the word ([A-Z]+)\?', p)
        if m:
            handled += 1
            want = str(sum(ALPHA[c] for c in m.group(1)))
            if key != want:
                bad.append((p, key, want))
            continue

        # ---- digit codes
        m = re.search(r'the number (\d+) is written as (\d+)\. How is (\d+) '
                      r'written', p)
        if m:
            handled += 1
            src, coded, ask = m.group(1), m.group(2), m.group(3)
            k = (int(coded[0]) - int(src[0])) % 10
            if any((int(b) - int(a)) % 10 != k for a, b in zip(src, coded)):
                bad.append((p, key, 'the digits do not share one step'))
                continue
            want = ''.join(str((int(d) + k) % 10) for d in ask)
            if key != want:
                bad.append((p, key, want))
            continue

        # ---- the alphabet codes, all built on one example
        m = PAIR.search(p)
        if not m:
            continue
        handled += 1
        word, code = m.group(1), m.group(2)
        rule = identify(word, code)
        if not rule:
            bad.append((p, key, 'no rule explains the example'))
            continue

        ask = re.search(r'How is ([A-Z]+) written', p)
        if ask:
            want = apply_rule(rule, ask.group(1))
        else:
            back = re.search(r'What does the word ([A-Z]+) stand for', p)
            if not back:
                bad.append((p, key, 'prompt not recognised'))
                continue
            want = apply_rule(rule, back.group(1), reverse=True)
        if key != want:
            bad.append((p, key, want))
    return handled, bad


if __name__ == '__main__':
    sys.path.insert(0, __file__.rsplit('/', 1)[0])
    import code_sets

    items = [q for p in code_sets.PAPERS for b in p['blocks'] for q in b[1]]
    handled, bad = check_items(items)
    if handled != len(items):
        print('FAIL: %d of %d items were not recognised by any check'
              % (len(items) - handled, len(items)))
        for q in items:
            if check_items([q])[0] == 0:
                print('   ', q['prompt'][:90])
        sys.exit(1)
    print('checked %d coding items, %d disagreements' % (len(items), len(bad)))
    for prompt, key, want in bad:
        print(' !!', prompt[:90])
        print('    key:', key, '| independent:', want)
    sys.exit(1 if bad else 0)

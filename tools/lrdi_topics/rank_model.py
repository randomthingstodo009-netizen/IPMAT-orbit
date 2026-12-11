"""Ranking and number/letter sequences, with keys derived from a rule.

Two models, both built so the answer is a *query* rather than a number typed
beside the question:

Rank in a row
    A row of n people has exactly one invariant: a person who is p-th from one
    end is n-p+1-th from the other, so `p + q - 1 == n` for the two ranks. Every
    ranking question in the papers is that identity asked in a different order --
    find n from the two ranks, find the far rank from n and the near one, count
    the people between two ranks, or work out what a swap does. `Row` refuses to
    exist unless the ranks it is handed agree with the invariant, so an
    inconsistent question cannot be built, let alone keyed.

Sequences
    A series is generated from its rule, not listed. `next_term` is the rule
    evaluated at n+1, `wrong_term` is the one place a generator was told to
    misbehave, and `nth` is the rule at n. A distractor is then the *rule applied
    wrongly* -- the step used once instead of twice, the difference instead of
    the ratio -- which is the mistake the papers are testing for.

Both refuse what a paper would not print: a rank pair that contradicts its row,
a series whose terms are not whole numbers, a letter series that runs off the
alphabet when the papers would wrap.
"""

import math


# ==========================================================================
# rank in a row
# ==========================================================================
class Row:
    """A row of `n` people; ranks are 1-based from either end."""

    def __init__(self, n):
        assert isinstance(n, int) and n >= 2, 'a row needs at least two people'
        self.n = n

    # -- the one invariant, used in both directions ----------------------
    def from_other_end(self, rank):
        """p-th from one end is (n - p + 1)-th from the other."""
        assert 1 <= rank <= self.n, 'rank %d is not in a row of %d' % (rank, self.n)
        return self.n - rank + 1

    def total(self, rank_a, rank_b):
        """Two ranks of the same person, from opposite ends -> the row length."""
        assert self.from_other_end(rank_a) == rank_b, \
            'ranks %d and %d do not describe one person in a row of %d' \
            % (rank_a, rank_b, self.n)
        return rank_a + rank_b - 1

    def between(self, left_a, left_b):
        """How many people stand strictly between two ranks from the left."""
        assert 1 <= left_a <= self.n and 1 <= left_b <= self.n
        return abs(left_b - left_a) - 1

    def after_swap(self, own_left, other_left):
        """Where `self` ends up when the two of them exchange places.

        The papers' version gives the *new* rank and asks for the row length:
        "after they interchange, A is 20th from the left" plus "B is 15th from
        the right" is enough, because A now stands where B stood.
        """
        assert own_left != other_left
        return other_left

    def consistency_ok(self, rank_a, rank_b):
        try:
            return self.total(rank_a, rank_b) == self.n
        except AssertionError:
            return False


# ==========================================================================
# sequences
# ==========================================================================
class Sequence:
    """A series generated from a rule, so every term is derived.

    `kind` names the rule so a solution can say *why* the next term is what it
    is. `rule(k)` returns the k-th term, 1-based -- there is no list to fall out
    of step with the rule.
    """

    def __init__(self, kind, rule, size, describe, next_wrong=None):
        self.kind = kind
        self.rule = rule
        self.size = size              # how many terms the question prints
        self.describe = describe      # plain words: what the rule does
        self.next_wrong = next_wrong  # deliberate error, for "find the wrong term"
        self.terms = [rule(k) for k in range(1, size + 1)]
        for t in self.terms:
            assert isinstance(t, (int, str)), 'term %r is not printable' % (t,)

    def nth(self, k):
        return self.rule(k)

    def next(self):
        return self.rule(self.size + 1)

    def printed(self):
        return ', '.join(str(t) for t in self.terms)


def arithmetic(a, d, size=6):
    """a, a+d, a+2d, ..."""
    return Sequence(
        'arithmetic', lambda k: a + (k - 1) * d, size,
        'a constant difference of %d' % d,
        # the mistake is adding the difference once more to the last term
        next_wrong=lambda: a + size * d + d)


def geometric(a, r, size=5):
    """a, ar, ar^2, ... -- whole numbers only, as the papers print them."""
    terms = [a * r ** k for k in range(size + 1)]
    assert all(isinstance(t, int) for t in terms), 'geometric series not integral'
    return Sequence(
        'geometric', lambda k: a * r ** (k - 1), size,
        'each term multiplied by %d' % r,
        next_wrong=lambda: a * r ** size * r)


def squares(a, c, size=6):
    """a + 1^2 + c, a + 2^2 + c, ... (the 'add consecutive squares' series)."""
    return Sequence(
        'squares', lambda k: a + k * k + c, size,
        'add 1 squared, then 2 squared, then 3 squared, and so on',
        next_wrong=lambda: a + (size + 1) * (size + 1) + c + 1)


def alternating(first, second, size=6):
    """Two arithmetic series interleaved: odd places from one, even from the other.

    This is the series most often got wrong, because a reader who assumes a
    single difference sees two answers and picks the wrong one.
    """
    assert first[1] != second[1], 'the two strands must differ'
    def rule(k):
        n = (k + 1) // 2           # 1, 1, 2, 2, 3, 3, ...
        return first[0] + (n - 1) * first[1] if k % 2 else \
               second[0] + (n - 1) * second[1]
    return Sequence(
        'alternating', rule, size,
        'two series interleaved: one runs %d, %d, %d and the other %d, %d, %d'
        % (first[0], first[0] + first[1], first[0] + 2 * first[1],
           second[0], second[0] + second[1], second[0] + 2 * second[1]),
        next_wrong=lambda: rule(size) + first[1])


def repair_candidates(printed):
    """Interior positions whose term, if replaced, would let one rule fit all.

    Used only to refuse an ambiguous "wrong term" item. It deliberately tries a
    *narrow* set of rules -- the five families the shelf prints -- so the test
    cannot be satisfied by a contrived reading a candidate would never take.
    """
    out = []
    for i in range(1, len(printed) - 1):
        rest = [t for j, t in enumerate(printed) if j != i]
        if _fits_family(printed, i, rest):
            out.append(i)
    return out


def _blocks(idx):
    """Maximal runs of consecutive honest indices."""
    out, cur = [], [idx[0]]
    for j in idx[1:]:
        if j == cur[-1] + 1:
            cur.append(j)
        else:
            out.append(cur)
            cur = [j]
    out.append(cur)
    return out


def _fits_family(printed, i, rest):
    """Does one of the shelf's rule kinds generate the run with only `i` wrong?

    Parameters are fitted on a *consecutive* run of honest terms and then
    evaluated at absolute positions. Fitting across the hole is what broke an
    earlier version: a difference spanning two positions has twice the step, and
    a second difference spanning a hole is not a second difference at all.
    """
    n = len(printed)
    if not all(isinstance(t, int) for t in printed) or len(rest) < 3:
        return False
    idx = [j for j in range(n) if j != i]
    blocks = _blocks(idx)

    def confirms(pred):
        zeros = [j for j in range(n) if j != i]
        return all(pred[j] == printed[j] for j in zeros) and pred[i] != printed[i]

    # arithmetic: a constant step over one consecutive block
    for b in blocks:
        if len(b) >= 3:
            d = (printed[b[-1]] - printed[b[0]]) // (b[-1] - b[0])
            if (printed[b[-1]] - printed[b[0]]) == d * (b[-1] - b[0]):
                pred = [printed[b[0]] + (j - b[0]) * d for j in range(n)]
                if confirms(pred):
                    return True

    # geometric: a constant ratio between neighbouring honest terms
    for j in range(n - 1):
        if j == i or j + 1 == i:
            continue
        if printed[j] == 0 or printed[j + 1] % printed[j]:
            continue
        r = printed[j + 1] // printed[j]
        if r == 1:
            continue
        pred = [printed[j] * r ** (k - j) for k in range(n)]
        if confirms(pred):
            return True

    # square-stepped: three consecutive honest terms fix a quadratic
    for b in blocks:
        if len(b) >= 3:
            k0, k1, k2 = b[0], b[1], b[2]
            y0, y1, y2 = printed[k0], printed[k1], printed[k2]
            a2 = (y2 - 2 * y1 + y0) // 2
            if y2 - 2 * y1 + y0 != 2 * a2:
                continue
            b2num = (y1 - y0) - a2 * (k1 * k1 - k0 * k0)
            if b2num % (k1 - k0):
                continue
            b2 = b2num // (k1 - k0)
            c2 = y0 - a2 * k0 * k0 - b2 * k0
            pred = [a2 * k * k + b2 * k + c2 for k in range(n)]
            if confirms(pred):
                return True

    # two strands, each with its own step (needs 3 honest places per strand)
    # The strand containing the hole has one place fewer, so requiring three
    # honest places on *both* strands would reject the very case this test
    # exists for. Two places fix a step; the whole run then confirms it.
    odd = [(j, printed[j]) for j in idx if j % 2 == 0]
    even = [(j, printed[j]) for j in idx if j % 2 == 1]
    # An "interleaved" reading is a real alternative only when *both* strands
    # are genuinely constrained. Two points define a step, so a strand with two
    # honest places can always be made to fit -- that is what made a plain
    # arithmetic run look ambiguous at two different positions. Three honest
    # places on each strand is what it takes to call one of them a rule.
    if len(odd) >= 3 and len(even) >= 3:
        po = _uniform_step(odd)
        pe = _uniform_step(even)
        if po is not None and pe is not None:
            pred = []
            for k in range(n):
                if k % 2 == 0:
                    pred.append(printed[odd[0][0]] + ((k - odd[0][0]) // 2) * po)
                else:
                    pred.append(printed[even[0][0]] + ((k - even[0][0]) // 2) * pe)
            if confirms(pred):
                return True
    return False


def _has_adjacent_pair(pairs):
    return any(pairs[k + 1][0] - pairs[k][0] == 2 for k in range(len(pairs) - 1))


def _uniform_step(pairs):
    steps = set()
    for k in range(len(pairs) - 1):
        gap = (pairs[k + 1][0] - pairs[k][0]) // 2
        if gap == 0:
            return None
        if (pairs[k + 1][1] - pairs[k][1]) % gap:
            return None
        steps.add((pairs[k + 1][1] - pairs[k][1]) // gap)
    return steps.pop() if len(steps) == 1 else None


def wrong_term_is_unique(seq, position):
    """True when exactly the chosen position breaks the printed run.

    A geometric run printed with five terms can be repaired at two different
    positions -- 2, 6, 18, 1458, 162 is fixed by making the 4th term 54, but a
    candidate who re-reads the 3rd and 2nd terms as a two-strand run can defend
    a second answer. Two defensible answers is a broken item, so it is refused
    here rather than printed.
    """
    printed = list(seq.terms)
    printed[position - 1] = seq.next_wrong() or (printed[position - 1] + 1)
    if printed[position - 1] == seq.terms[position - 1]:
        return False
    return repair_candidates(printed) == [position - 1]


LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def letter_series(start, step, size=5, wrap=False):
    """Letters advancing by `step` in the alphabet, e.g. C, F, I, L, O."""
    i0 = LETTERS.index(start)
    span = (size) * abs(step)
    assert wrap or i0 + span < 26, \
        'letter series starting at %s with step %d runs off the alphabet' \
        % (start, step)
    def rule(k):
        i = i0 + (k - 1) * step
        # The papers print letter series that stay inside the alphabet; one that
        # wraps back to A is a different (and unfair) question, so it is refused
        # rather than emitted.
        assert 0 <= i < 26, 'letter series runs past Z at term %d' % k
        return LETTERS[i]
    return Sequence(
        'letters', rule, size,
        'each letter is %d place%s further along the alphabet than the one '
        'before it' % (abs(step), '' if abs(step) == 1 else 's'),
        next_wrong=lambda: LETTERS[(i0 + size * step + 1) % 26])


# ==========================================================================
def divide_evenly(n, parts):
    """Split n into `parts` whole numbers, or refuse -- used by the row items."""
    assert parts > 0 and n % parts == 0, '%d does not split into %d' % (n, parts)
    return n // parts


def is_whole(x):
    return isinstance(x, int) or (isinstance(x, float) and x.is_integer())


def sqrt_whole(n):
    r = math.isqrt(n)
    assert r * r == n, '%d is not a perfect square' % n
    return r

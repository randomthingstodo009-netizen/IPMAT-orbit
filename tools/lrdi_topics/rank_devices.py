"""Question devices for the Ranking & Sequence shelf.

Every key is a call on `rank_model`: a rank identity in the row, or the rule of
the series that generated it. Nothing is typed.

The distractor rule for this shelf is the same one used on Blood Relations and
Directions: a wrong option is the *specific slip* the item invites, not a random
number. On a rank item that is off-by-one (forgetting that the person is counted
once, not twice); on a series it is the rule applied wrongly -- the step used
once instead of twice, or a single difference assumed where two strands
interleave.
"""

import rank_model as M


def mcq(prompt, correct, wrongs, explanation, shortcut, trap, tags):
    opts = []
    for o in [correct] + list(wrongs):
        if o not in opts:
            opts.append(o)
    assert len(opts) == 4, 'need 4 distinct options, got %r' % (opts,)
    k = sum(ord(c) * (i + 1) for i, c in enumerate(prompt)) % 4
    if k:
        opts = opts[k:] + opts[:k]
    return {'qtype': 'mcq', 'prompt': prompt, 'options': opts,
            'answer': opts.index(correct), 'explanation': explanation,
            'shortcut': shortcut, 'trap': trap, 'tags': tags}


def ordinal(n):
    """"23rd", not "23th". A rank item is read as English, so the suffix matters."""
    n = int(n)
    if 10 <= n % 100 <= 20:
        suffix = 'th'
    else:
        suffix = {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')
    return '%d%s' % (n, suffix)


def _n(x):
    return str(x)


def _pad(correct, cands, need=3):
    """Keep the distinct numeric distractors, then top up from nearby values.

    Hand-picked wrong answers collide more often than they look: on a 40-person
    row, "p + q" and "n + 1" are the same number. Rather than hope every device
    picked three that differ, they are filtered here and topped up with the
    nearest unused integers, which are the answers a slip actually lands on.
    """
    out = []
    for c in cands:
        if c != correct and c not in out:
            out.append(c)
    step = 1
    while len(out) < need:
        for c in (correct - step, correct + step):
            if c != correct and c not in out and c >= 0:
                out.append(c)
            if len(out) == need:
                break
        step += 1
    return out[:need]


# ==========================================================================
# ranks
# ==========================================================================
def rank_total_item(n, rank_left, rank_right):
    """'p-th from the left and q-th from the right -- how many in the row?'"""
    row = M.Row(n)
    assert row.from_other_end(rank_left) == rank_right, \
        '%d and %d do not describe one person in a row of %d' \
        % (rank_left, rank_right, n)
    total = row.total(rank_left, rank_right)
    assert total == n
    return mcq(
        'In a row of people, a student is %s from the left end and %s from the '
        'right end. How many people are in the row?'
        % (ordinal(rank_left), ordinal(rank_right)),
        _n(total),
        [_n(w) for w in _pad(total, [total - 1, total + 1,
                                    rank_left + rank_right])],
        'One person is counted twice, once in each rank, so the row is '
        '%d + %d - 1 = %d people.' % (rank_left, rank_right, total),
        'Add the two ranks and subtract one. The person is in both counts.',
        'Adding the ranks without removing the double count gives %d, which is '
        'one more person than the row holds.' % (rank_left + rank_right),
        ['COUNT'])


def rank_far_item(n, rank_left):
    """'p-th from the left in a row of n -- which from the right?'"""
    row = M.Row(n)
    far = row.from_other_end(rank_left)
    return mcq(
        'In a row of %d people, a student is %s from the left end. What is that '
        'student\'s position from the right end?'
        % (n, ordinal(rank_left)),
        _n(far),
        [_n(w) for w in _pad(far, [far + 1, far - 1, n - rank_left])],
        'The two ranks of one person always add up to one more than the row: '
        '%d = %d + %d - 1. So the rank from the right is %d - %d + 1 = %d.'
        % (n, rank_left, far, n, rank_left, far),
        'rank from the other end = total - rank from this end + 1.',
        'Subtracting the rank from the row and stopping there leaves out the '
        'person themself, so the answer is one too small.',
        ['COUNT'])


def rank_between_item(n, left_a, left_b):
    """'how many stand between the people at ranks p and q?'"""
    row = M.Row(n)
    lo, hi = sorted((left_a, left_b))
    between = row.between(lo, hi)
    assert between >= 0
    return mcq(
        'In a row of %d people, one student occupies the %s place from the left '
        'and another the %s place from the left. How many people stand between '
        'them?' % (n, ordinal(lo), ordinal(hi)),
        _n(between),
        [_n(w) for w in _pad(between, [between + 1, between + 2, hi - lo])],
        'The people between them occupy the places %d to %d, which is '
        '%d - %d - 1 = %d people.' % (lo + 1, hi - 1, hi, lo, between),
        'Between two ranks is the difference minus one: neither end person counts.',
        'Subtracting the ranks counts the two people themselves as part of the gap.',
        ['COUNT'])


def rank_swap_item(total, rank_a_left, rank_b_right):
    """A and B exchange places; A is then found at a stated rank from the left.

    After the swap A stands where B stood, so A's new rank from the left *is*
    B's rank from the left. B's rank from the right was given, so the row length
    is the rank identity applied to B.

    The first student's own rank must be a different seat from B's, or the two
    are standing in the same place and the "swap" changed nothing. An earlier
    version of this device built exactly that degenerate item -- and it was built
    from the answer, so p + q - 1 came out right while describing one person as
    two. The refusal below is what stops it coming back.
    """
    b_left = total - rank_b_right + 1
    assert rank_a_left != b_left, \
        'ranks %d and %d are the same seat in a row of %d: nothing to swap' \
        % (rank_a_left, rank_b_right, total)
    new_left_a = b_left
    row = M.Row(total)
    assert row.from_other_end(b_left) == rank_b_right
    return mcq(
        'In a row of people, a student is %s from the left end and another is '
        '%s from the right end. The two exchange places, and the first student '
        'is now %s from the left end. How many people are in the row?'
        % (ordinal(rank_a_left), ordinal(rank_b_right), ordinal(new_left_a)),
        _n(total),
        [_n(w) for w in _pad(total, [total - 1, total + 1,
                                     rank_a_left + new_left_a])],
        'After the exchange the first student stands exactly where the second '
        'stood, so the new rank from the left (%s) is the second student\'s rank '
        'from the left. That student is also %s from the right, so the row is '
        '%d + %d - 1 = %d.'
        % (ordinal(new_left_a), ordinal(rank_b_right),
           new_left_a, rank_b_right, total),
        'A swap tells you the other person\'s rank, not the row. Once you know '
        'both ranks of one person, the row is their sum minus one.',
        'Using the first student\'s own rank. The swap moved them, so the rank '
        'given for "now" belongs to the second student\'s old place.',
        ['DEDUCE'])


def rank_middle_item(n):
    """'who is in the middle of an odd row?' -- the two ranks agree there."""
    row = M.Row(n)
    assert n % 2 == 1, 'a middle seat needs an odd row'
    middle = (n + 1) // 2
    assert row.from_other_end(middle) == middle
    return mcq(
        'In a row of %d people, one student is %s from either end. What is that '
        'student\'s position from the left end?'
        % (n, ordinal(middle)),
        _n(middle),
        [_n(w) for w in _pad(middle, [middle - 1, middle + 1, (n // 2)])],
        'The student\'s rank is the same from both ends, so %d - r + 1 = r, which '
        'gives r = (%d + 1) / 2 = %d.' % (n, n, middle),
        'In an odd row the middle place is (n + 1) / 2 from either end.',
        'Halving the row drops the extra person. The middle place of an odd row '
        'is (n + 1) / 2, not n / 2.',
        ['COUNT'])


# ==========================================================================
# series
# ==========================================================================
def series_next_item(seq):
    """'what comes next?' -- the rule evaluated one place further on."""
    correct = str(seq.next())

    if seq.kind == 'letters':
        step = ord(seq.terms[-1]) - ord(seq.terms[-2])
        cands = [chr(ord(seq.terms[-1]) + step + 1),
                 chr(ord(seq.terms[-1]) + step - 1),
                 seq.terms[-1], seq.terms[-2]]
        wrongs = []
        for c in cands:
            if c != correct and c not in wrongs and 'A' <= c <= 'Z':
                wrongs.append(c)
        k = 1
        while len(wrongs) < 3:
            for c in (chr(ord(correct[0]) - k), chr(ord(correct[0]) + k)):
                if c != correct and c not in wrongs and 'A' <= c <= 'Z':
                    wrongs.append(c)
                if len(wrongs) == 3:
                    break
            k += 1
        return mcq(
            'What comes next in the series %s?' % seq.printed(),
            correct, wrongs[:3],
            'The series works by %s. Applying that rule once more gives %s.'
            % (seq.describe, correct),
            'Write out the letter positions as numbers. Once the step is '
            'constant the series is arithmetic in the alphabet.',
            'Extending the last gap when the gaps are themselves changing. The '
            'rule is what has to hold, not the most recent step.',
            ['DEDUCE'])

    last_two_gap = seq.terms[-1] - seq.terms[-2]
    cands = [seq.terms[-1] + last_two_gap]                  # repeat the last step
    if seq.kind == 'geometric':
        cands += [seq.terms[-1] * 2, seq.terms[-1] + seq.terms[-2]]
    elif seq.kind == 'squares':
        cands += [seq.terms[-1] + 2 * last_two_gap]
    elif seq.kind == 'alternating':
        cands += [seq.terms[-1] + (seq.terms[-1] - seq.terms[-3]),
                  seq.terms[-1] + (seq.terms[-2] - seq.terms[-4])]
    else:
        cands += [seq.terms[-1] + 2 * last_two_gap]
    return mcq(
        'What comes next in the series %s?' % seq.printed(),
        correct,
        [_n(w) for w in _pad(seq.next(), cands)],
        'The series works by %s. Applying that rule once more gives %s.'
        % (seq.describe, correct),
        'Write the differences between neighbouring terms. If they are constant '
        'the series is arithmetic; if not, look at the second differences or two '
        'interleaved strands.',
        'Extending the last gap when the gaps are themselves changing. The rule '
        'is what has to hold, not the most recent step.',
        ['DEDUCE'])


def series_nth_item(seq, k):
    """'which term is the k-th?' -- the rule at k, not the list at k."""
    assert k > seq.size, 'the k-th term must not be one already printed'
    correct = str(seq.nth(k))

    if seq.kind == 'letters':
        step = ord(seq.terms[-1]) - ord(seq.terms[-2])
        cands = [chr(ord(correct[0]) - step), chr(ord(correct[0]) + step),
                 seq.terms[-1], seq.terms[0]]
        wrongs = []
        for c in cands:
            if c != correct and c not in wrongs and 'A' <= c <= 'Z':
                wrongs.append(c)
        j = 1
        while len(wrongs) < 3:
            for c in (chr(ord(correct[0]) - j), chr(ord(correct[0]) + j)):
                if c != correct and c not in wrongs and 'A' <= c <= 'Z':
                    wrongs.append(c)
                if len(wrongs) == 3:
                    break
            j += 1
        return mcq(
            'The first %d terms of a series are %s, and the same rule continues. '
            'What is the %s term?' % (seq.size, seq.printed(), ordinal(k)),
            correct, wrongs[:3],
            'The series works by %s, so the %s term is %s.'
            % (seq.describe, ordinal(k), correct),
            'Find the rule once, then step straight to the position. Counting '
            'letter by letter costs time under a clock.',
            'Carrying on the last gap. In a changing series the gap at the end '
            'is not the gap at the start.',
            ['COUNT'])

    correct_i = seq.nth(k)
    gap = seq.terms[-1] - seq.terms[-2]
    return mcq(
        'The first %d terms of a series are %s, and the same rule continues. What '
        'is the %s term?' % (seq.size, seq.printed(), ordinal(k)),
        _n(correct_i),
        [_n(w) for w in _pad(correct_i, [correct_i - gap, correct_i + gap,
                                         seq.terms[-1] + gap * (k - seq.size)])],
        'The series works by %s, so the %s term is %s.'
        % (seq.describe, ordinal(k), correct_i),
        'Find the rule once, then substitute the position. Counting forward term '
        'by term works but costs time under a clock.',
        'Carrying on the last gap. In a changing series the gap at the end is '
        'not the gap at the start.',
        ['COUNT'])


def series_wrong_term_item(seq, position):
    """'one term is wrong; which?' -- the term replaced against the rule.

    The item is only built when the broken term is the *only* one that can be
    read as wrong. An alternating run with its break in the middle strand leaves
    the other strand with two honest places, and two points fit any step -- so
    two different positions become defensible and the item has no single answer.
    That is refused here rather than printed.
    """
    assert 1 < position < seq.size, 'never the first or last term'
    assert M.wrong_term_is_unique(seq, position), \
        'the wrong term in %r is not the only defensible one' % seq.printed()
    truth = seq.terms[position - 1]
    bad_value = seq.next_wrong() or (truth + 1)
    assert bad_value != truth, 'the wrong term is not wrong'
    printed_terms = list(seq.terms)
    printed_terms[position - 1] = bad_value
    printed = ', '.join(str(t) for t in printed_terms)
    # The best distractor is the value the rule actually predicts at that
    # position: a reader who finds the break but trusts the printed term still
    # has to choose between the two. The rest are the neighbouring printed terms,
    # never the two ends, which no setter ever breaks.
    wrongs = []
    for v in [str(truth)] + [str(printed_terms[i]) for i in (position - 2, position)]:
        if v != str(bad_value) and v not in wrongs:
            wrongs.append(v)
    for i in (seq.size - 1, 0):
        if len(wrongs) >= 3:
            break
        v = str(printed_terms[i])
        if v != str(bad_value) and v not in wrongs:
            wrongs.append(v)
    return mcq(
        'One term in the series %s is wrong and the rest follow one rule. Which '
        'term is wrong?' % printed,
        str(bad_value), wrongs[:3],
        'The rule is %s. Read against that rule the %s term should be %s, so %s '
        'is the odd one out.'
        % (seq.describe, ordinal(position), truth, bad_value),
        'Test the rule on the first three terms, then check every term against '
        'it. The first break is the wrong term.',
        'Judging by the ends. The first and last terms are the least likely to be '
        'the typo, because the setter rewrote a middle term to break the rule.',
        ['DEDUCE'])


def series_letter_halfway_item(seq):
    """'how many letters along is the series at the k-th term?'

    A letter series cannot carry the wrong-term question (there is no arithmetic
    for a uniqueness test to check) and it already has a "next" and a "which
    term" question, so its third shape is the position of a named letter: the
    step is known, so the term is (target - start) / step + 1.
    """
    assert seq.kind == 'letters'
    target = seq.terms[1]
    step = ord(seq.terms[1]) - ord(seq.terms[0])
    # find the first term past the printed run that the step can reach
    k = seq.size + 1
    while True:
        try:
            term = seq.nth(k)
        except AssertionError:
            k -= 1
            term = seq.nth(k)
            break
        k += 1
    correct = k
    wrongs = _pad(correct, [correct - 1, correct + 1, seq.size])
    return mcq(
        'A series begins %s, and each letter is %d place%s further along the '
        'alphabet than the one before it. At which term does the series reach '
        '%s?' % (seq.printed(), abs(step), '' if abs(step) == 1 else 's', term),
        str(correct),
        [str(w) for w in wrongs],
        'From %s to %s is %d alphabet places, and the series moves %d place%s at '
        'a time, so it arrives %d step%s after the first term: term %d.'
        % (seq.terms[0], term, ord(term) - ord(seq.terms[0]), abs(step),
           '' if abs(step) == 1 else 's',
           (ord(term) - ord(seq.terms[0])) // abs(step),
           '' if (ord(term) - ord(seq.terms[0])) // abs(step) == 1 else 's',
           correct),
        'Count places, not letters: A to C is two places and the second term.',
        'Counting the starting letter as term zero, which makes every answer one '
        'short.',
        ['COUNT'])

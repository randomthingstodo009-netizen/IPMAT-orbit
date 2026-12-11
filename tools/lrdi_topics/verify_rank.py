"""Independent re-derivation of every Ranking & Sequence key.

Neither `rank_model` nor the devices are imported. The rank identities are
re-derived from the numbers in the printed sentence, and each series is re-read
from its printed terms: the verifier decides for itself whether the terms are
arithmetic, geometric, square-stepped, two interleaved strands or letters, and
then computes the answer. If the generator and the verifier agree on the rule as
well as the answer, the rule is almost certainly the intended one -- a wrong rule
that happens to give the same next term would still have to agree on the distant
term and on which term breaks the run.

    python3 tools/lrdi_topics/verify_rank.py
"""

import re
import sys

# ==========================================================================
# ranks
# ==========================================================================
# A rank as the papers print it: "18th", "21st", "32nd".
ORD = r'\d+(?:st|nd|rd|th)'
# The same, capturing the number.
ORDN = r'(?P<n%d>\d+)(?:st|nd|rd|th)'


def _ord(k):
    """A rank pattern whose group is named, so a pattern can hold several."""
    return r'(?P<n%d>\d+)(?:st|nd|rd|th)' % k


def check_ranks(items):
    handled, bad = 0, []
    for q in items:
        p = q['prompt']
        key = q['options'][q['answer']]

        # ---- a swap, tried before the both-ends shape because it starts the same
        m = re.search(r'is ' + _ord(1) + r' from the left end and another is ' +
                      _ord(2) + r' from the right end\. The two exchange '
                      r'places, and the first student is now ' + _ord(3) +
                      r' from the left end\. How many people', p)
        if m:
            # the first student now stands where the second stood, so the second
            # student's rank from the left is the given new rank
            new_left, b_right = int(m.group('n3')), int(m.group('n2'))
            want = new_left + b_right - 1
            handled += 1
            if key != str(want):
                bad.append((p, key, str(want)))
            continue

        # ---- both ranks of one person -> the row length
        m = re.search(r'is ' + _ord(1) + r' from the left end and ' + _ord(2) +
                      r' from the right end\. How many people', p)
        if m:
            want = int(m.group('n1')) + int(m.group('n2')) - 1
            handled += 1
            if key != str(want):
                bad.append((p, key, str(want)))
            continue

        # ---- one rank and the row -> the rank from the other end
        m = re.search(r'In a row of (?P<n>\d+) people, a student is ' + _ord(1) +
                      r' from the left end\. What is that', p)
        if m:
            n, r = int(m.group('n')), int(m.group('n1'))
            want = n - r + 1
            handled += 1
            if key != str(want):
                bad.append((p, key, str(want)))
            continue

        # ---- the gap between two people
        m = re.search(r'occupies the ' + _ord(1) + r' place from the left and '
                      r'another the ' + _ord(2) + r' place from the left\. How '
                      r'many people stand between', p)
        if m:
            a, b = int(m.group('n1')), int(m.group('n2'))
            want = abs(b - a) - 1
            handled += 1
            if key != str(want):
                bad.append((p, key, str(want)))
            continue

        # ---- the middle of an odd row
        m = re.search(r'In a row of (?P<n>\d+) people, one student is ' + _ord(1) +
                      r' from either end', p)
        if m:
            n, r = int(m.group('n')), int(m.group('n1'))
            want = (n + 1) // 2
            handled += 1
            if n % 2 == 0 or r != want:
                bad.append((p, key, 'inconsistent middle for n=%d' % n))
            elif key != str(want):
                bad.append((p, key, str(want)))
            continue

        # not a rank item -- the series checks own this one
    return handled, bad


# ==========================================================================
# series
# ==========================================================================
def parse_terms(text):
    """Read the printed series back out, as ints or as letters."""
    raw = [t.strip() for t in text.split(',') if t.strip()]
    if all(len(t) == 1 and t.isalpha() for t in raw):
        return raw
    try:
        return [int(t) for t in raw]
    except ValueError:
        return None


def is_arithmetic(seq, step_must=2):
    gaps = [b - a for a, b in zip(seq, seq[1:])]
    return len(gaps) >= step_must and len(set(gaps)) == 1


def is_geometric(seq):
    if any(t == 0 for t in seq[:-1]):
        return False
    ratios = {seq[i + 1] / seq[i] for i in range(len(seq) - 1)}
    return len(ratios) == 1 and next(iter(ratios)) != 1


def is_square_stepped(seq):
    """Second differences all 2 -- the 'add 1^2, 2^2, 3^2' family."""
    d1 = [b - a for a, b in zip(seq, seq[1:])]
    d2 = [b - a for a, b in zip(d1, d1[1:])]
    return len(d2) >= 2 and len(set(d2)) == 1 and d2[0] == 2


def letter_step(seq):
    pos = [ord(c) - 65 for c in seq]
    gaps = [b - a for a, b in zip(pos, pos[1:])]
    return gaps[0] if len(set(gaps)) == 1 else None


def split_alternating(seq):
    odd, even = seq[::2], seq[1::2]
    if len(odd) >= 3 and len(even) >= 2 and is_arithmetic(odd) and is_arithmetic(even):
        return odd, even
    return None


def classify(seq):
    """Return (kind, params) for the printed terms, or None if no rule fits."""
    if all(isinstance(t, str) for t in seq):
        step = letter_step(seq)
        return ('letters', step) if step else None
    if is_arithmetic(seq):
        return ('arithmetic', seq[1] - seq[0])
    if is_geometric(seq):
        return ('geometric', seq[1] // seq[0])
    alt = split_alternating(seq)
    if alt:
        return ('alternating', (alt[0][1] - alt[0][0], alt[1][1] - alt[1][0]))
    if is_square_stepped(seq):
        return ('squares', None)
    alt = split_alternating(seq)
    return None


def extend(seq, kind, params, k):
    """The term at 1-based position k, from the rule the verifier found."""
    if kind == 'arithmetic':
        return seq[0] + (k - 1) * params
    if kind == 'geometric':
        return seq[0] * params ** (k - 1)
    if kind == 'alternating':
        # params are the steps between *successive places of the same parity*:
        # the 1st, 3rd, 5th ... terms advance by params[0] each time they are
        # visited, and the 2nd, 4th, 6th by params[1].
        odd_first, even_first = seq[0], seq[1]
        n = (k + 1) // 2
        return odd_first + (n - 1) * params[0] if k % 2 else \
               even_first + (n - 1) * params[1]
    if kind == 'squares':
        # first difference is 3, second difference is 2 -> a*k^2 + b*k + c
        # solve from the first three terms
        y1, y2, y3 = seq[0], seq[1], seq[2]
        a = (y3 - 2 * y2 + y1) // 2
        b = y2 - y1 - 3 * a
        c = y1 - a - b
        return a * k * k + b * k + c
    if kind == 'letters':
        return chr(ord(seq[0]) + (k - 1) * params)
    raise AssertionError(kind)


def _strand_step(pairs):
    """The step between successive visits to one parity strand.

    A strand's places are two indices apart, so a difference that spans four
    indices covers two visits. Dividing by the *visit* count rather than the
    index distance is what lets the strand survive the hole the wrong term leaves
    in the other strand.
    """
    steps = set()
    for j in range(len(pairs) - 1):
        d = pairs[j + 1][1] - pairs[j][1]
        visits = (pairs[j + 1][0] - pairs[j][0]) // 2
        if not visits or d % visits:
            return None
        steps.add(d // visits)
    return steps.pop() if len(steps) == 1 else None


def _stride(pairs):
    """The common raw difference between successive pairs of the same parity.

    Unlike `_gap`, this does not divide by the index distance: an odd strand at
    indices 0, 2, 4 has a stride of (third - first), which is the step `extend`
    applies each time the strand is visited.
    """
    steps = {pairs[j + 1][1] - pairs[j][1] for j in range(len(pairs) - 1)}
    return steps.pop() if len(steps) == 1 else None


def _gap(pairs):
    """The common per-position step across (index, term) pairs, or None.

    The pairs may straddle the hole left by `skip`, so a step of 12 across two
    positions is the same rule as a step of 6 across one. Each step is divided by
    its index distance *before* being compared, or the hole looks like a
    disagreement.
    """
    steps = set()
    for j in range(len(pairs) - 1):
        d = pairs[j + 1][1] - pairs[j][1]
        n = pairs[j + 1][0] - pairs[j][0]
        if not n or d % n:
            return None
        steps.add(d // n)
    return steps.pop() if len(steps) == 1 else None


def _fits(printed, rule, skip):
    """Does `rule` generate every term except position `skip`?"""
    for j, term in enumerate(printed):
        if j == skip:
            continue
        got = extend(printed, rule[0], rule[1], j + 1)
        if got != term:
            return False
    return True


def _candidate_rules(printed, skip):
    """Every rule family the shelf uses, parameterised from the untouched terms."""
    rest = [(j, t) for j, t in enumerate(printed) if j != skip]
    out = []
    if all(isinstance(t, int) for t in printed):
        d = _gap(rest)
        if d is not None:
            out.append(('arithmetic', d))
        # geometric: collect the ratio across each *consecutive* pair, skipping
        # any pair the hole separates, because a ratio needs neighbours
        ratios = []
        for j in range(len(rest) - 1):
            if rest[j + 1][0] - rest[j][0] != 1:
                continue
            t0, t1 = rest[j][1], rest[j + 1][1]
            if t0 == 0 or t1 % t0:
                ratios = []
                break
            ratios.append(t1 // t0)
        if ratios and len(set(ratios)) == 1 and ratios[0] != 1:
            out.append(('geometric', ratios[0]))
        odd = [(j, t) for j, t in rest if j % 2 == 0]
        even = [(j, t) for j, t in rest if j % 2 == 1]
        # _gap divides by the index distance, so over odd places (indices 0, 2,
        # 4) it returns the step between successive odd places -- the convention
        # `extend` expects.
        # The strand containing the hole has one fewer term, and the stride read
        # across the hole is meaningless (5, 21, 17 has no step). So the rule is
        # carried by the *clean* strand: its stride is known, and the other
        # strand's first term anchors the rest of that strand.
        # Both strands must be genuinely constrained: two honest points on a
        # strand define a step trivially, so allowing that made a plain
        # arithmetic run look repairable at two positions.
        po, pe = _strand_step(odd), _strand_step(even)
        if po is not None and pe is not None and len(odd) >= 3 and len(even) >= 3:
            out.append(('alternating', (po, pe)))
        # square-stepped: a constant second difference across the untouched terms
        second = [(rest[j][0], rest[j + 1][1] - rest[j][1])
                  for j in range(len(rest) - 1)]
        if len(second) >= 2:
            out.append(('squares', None))
    else:
        d = _gap([(j, ord(t) - 65) for j, t in rest])
        if d:
            out.append(('letters', d))
    return out


def infer_rule(printed, skip):
    """The rule that generates the run with only `skip` wrong, or None.

    Candidate families are tried and each is *verified against the whole run*
    rather than assumed: three untouched terms can look arithmetic, geometric
    and square-stepped at once, and only one of those will also predict the rest
    of the terms. Verification is what chooses between them.
    """
    for rule in _candidate_rules(printed, skip):
        if _fits(printed, rule, skip):
            return rule
    return None


def _repairable(printed, i):
    """Does one rule generate the whole run with only position i wrong?"""
    rule = infer_rule(printed, i)
    if not rule:
        return False
    for j, term in enumerate(printed):
        want = extend(printed, rule[0], rule[1], j + 1)
        if j == i:
            if want == term:
                return False       # the "wrong" term is not wrong
        elif want != term:
            return False
    return True


def check_series(items):
    handled, bad = 0, []
    for q in items:
        p = q['prompt']
        key = q['options'][q['answer']]

        # ---- next term
        m = re.search(r'What comes next in the series ([^.]+)\?', p)
        if m:
            seq = parse_terms(m.group(1))
            if not seq:
                bad.append((p, key, 'terms unreadable'))
                continue
            rule = classify(seq)
            if not rule:
                bad.append((p, key, 'no single rule fits the printed terms'))
                continue
            handled += 1
            want = str(extend(seq, rule[0], rule[1], len(seq) + 1))
            if key != want:
                bad.append((p, key, want))
            continue

        # ---- a distant term
        m = re.search(r'The first (\d+) terms of a series are ([^,]+(?:, [^,]+)*), '
                      r'and the same rule continues\. What is the (\d+)(?:st|nd|rd|th) '
                      r'term\?', p)
        if m:
            n, body, k = int(m.group(1)), m.group(2), int(m.group(3))
            seq = parse_terms(body)
            if not seq or len(seq) != n:
                bad.append((p, key, 'printed %r terms, said %d' % (seq, n)))
                continue
            rule = classify(seq)
            if not rule:
                bad.append((p, key, 'no single rule fits'))
                continue
            if k <= n:
                bad.append((p, key, 'asks for a term it already printed'))
                continue
            handled += 1
            want = str(extend(seq, rule[0], rule[1], k))
            if key != want:
                bad.append((p, key, want))
            continue

        # ---- at which term does a letter series reach a named letter
        m = re.search(r'A series begins ([A-Z](?:, [A-Z])*), and each letter is '
                      r'(\d+) places? further along the alphabet than the one '
                      r'before it\. At which term does the series reach ([A-Z])\?', p)
        if m:
            letters = [t.strip() for t in m.group(1).split(',')]
            pos = [ord(c) - ord(letters[0]) for c in letters]
            step = pos[1] if len(pos) > 1 else None
            # the verifier reads the step from the letters, not from the number
            # the prompt quotes, so a prompt that lies about its own step fails
            if step != int(m.group(2)):
                bad.append((p, key, 'the stated step is not the letters\' step'))
                continue
            gap = ord(m.group(3)) - ord(letters[0])
            if step == 0 or gap % step:
                bad.append((p, key, 'the named letter is not on the series'))
                continue
            want = gap // step + 1
            handled += 1
            if key != str(want):
                bad.append((p, key, str(want)))
            continue

        # ---- the wrong term
        #
        # Removal is the wrong test: dropping a term shifts every later position,
        # so an arithmetic run can never be repaired that way and the check
        # reports "no single term breaks the rule" for a perfectly good item.
        # The right test fits the rule at each interior position, using the terms
        # before it, and asks which single position disagrees with its own rule.
        m = re.search(r'One term in the series ([^.]+?) is wrong', p)
        if m:
            printed = parse_terms(m.group(1))
            if not printed:
                bad.append((p, key, 'terms unreadable'))
                continue
            suspects = []
            for i in range(1, len(printed) - 1):
                if _repairable(printed, i):
                    suspects.append(i)
            handled += 1
            if len(suspects) != 1:
                bad.append((p, key, '%d positions can be repaired by one rule: %r'
                            % (len(suspects), suspects)))
            elif key != str(printed[suspects[0]]):
                bad.append((p, key, str(printed[suspects[0]])))
            continue

        # not a series item -- the rank checks own this one
    return handled, bad


# ==========================================================================
if __name__ == '__main__':
    sys.path.insert(0, __file__.rsplit('/', 1)[0])
    import rank_sets

    all_items = [q for p in rank_sets.PAPERS for b in p['blocks'] for q in b[1]]

    # Every item must be *recognised* by exactly one checker. An item no check
    # matches passes silently, which is how two letter-position questions went
    # unverified the first time this file was written -- a green run that proved
    # nothing.
    uncovered = []
    for q in all_items:
        h1, _ = check_ranks([q])
        h2, _ = check_series([q])
        if h1 + h2 != 1:
            uncovered.append(q)
    if uncovered:
        print('FAIL: %d items no checker recognises' % len(uncovered))
        for q in uncovered[:5]:
            print('   ', q['prompt'][:90])
        sys.exit(1)

    _, bad_ranks = check_ranks(all_items)
    _, bad_series = check_series(all_items)
    bad = bad_ranks + bad_series
    ranks = sum(1 for q in all_items if 'row' in q['prompt'] or 'end' in q['prompt'])
    print('checked %d ranking items (%d rank, %d series), %d disagreements'
          % (len(all_items), ranks, len(all_items) - ranks, len(bad)))
    for prompt, key, want in bad:
        print(' !!', prompt[:90])
        print('    key:', key, '| independent:', want)
    sys.exit(1 if bad else 0)

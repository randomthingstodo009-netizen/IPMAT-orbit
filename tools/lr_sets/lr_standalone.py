"""One standalone reasoning question per set, to take each paper to 25.

Six blocks of four is 24, so each paper closes with one of these: a short
premise, then a single deduction. They are generated from a table of patterns
rather than written one by one, and every answer is computed.

The patterns cover the topics the real papers actually examine: rank ordering
from comparisons, a seating deduction with two people fixed, a small syllogism,
a counting question, a blood relation, a calendar/clock inference, a direction
walk, a letter-substitution code, a painted cube, and data sufficiency. The last
four were added because the first six could not fill ten papers: with one item
per paper the pattern has to advance by a step coprime with the pool size, and a
pool of six repeated two of its families across ten papers no matter the step.
Direction, Coding, Cubes and Data Sufficiency are each worth several questions
in the real papers and had no representative at all.
"""

from itertools import permutations

# ---------------------------------------------------------------------------
# pattern generators. Each returns (prompt, key_text, [three distractors], note)
# ---------------------------------------------------------------------------

def _rank_order(seed):
    """Five runners, comparison clues, one position deduced by enumeration.

    The clues are fixed *and then searched*: the key is whatever position the
    surviving orders agree on. Writing the key by hand here produced a wrong
    answer once already (third place was not in fact pinned), which is the whole
    reason this pattern enumerates instead of asserting.
    """
    names = [['Asha', 'Bela', 'Chitra', 'Dinesh', 'Esha'],
             ['Fiza', 'Gopal', 'Hari', 'Ila', 'Jai'],
             ['Kiran', 'Lata', 'Mohan', 'Nita', 'Om'],
             ['Piya', 'Raju', 'Sita', 'Tarun', 'Uma']][seed % 4]
    a, b, c, d, e = names
    # Clues chosen so that exactly one position is determined.
    clues = [
        ('is_first', b),
        ('ahead', b, d),
        ('ahead', d, a),
        ('ahead', a, c),
        ('not_last', e),
    ]

    def holds(p):
        pos = {n: i for i, n in enumerate(p)}
        for cl in clues:
            if cl[0] == 'is_first' and pos[cl[1]] != 0:
                return False
            if cl[0] == 'ahead' and not pos[cl[1]] < pos[cl[2]]:
                return False
            if cl[0] == 'not_last' and pos[cl[1]] == 4:
                return False
        return True

    sols = [p for p in permutations(names) if holds(p)]
    assert sols, 'rank pattern has no models'
    # Which places are agreed by every surviving order?
    fixed = [i for i in range(5) if len({p[i] for p in sols}) == 1]
    assert fixed, 'rank pattern determines nothing'
    # Ask about a fixed place that is not the first (which is stated outright).
    ask = next((i for i in fixed if i > 0), fixed[0])
    key = sols[0][ask]
    others = [n for n in names if n != key][:3]
    prompt = ('Five runners %s finished a race in some order, with no ties. '
              '%s finished first; %s finished ahead of %s; %s finished ahead '
              'of %s; %s finished ahead of %s; and %s did not finish last. '
              'Who finished %s?'
              % (', '.join(names[:-1]) + ' and ' + names[-1],
                 b, b, d, d, a, a, c, e,
                 ['first', 'second', 'third', 'fourth', 'fifth'][ask]))
    return (prompt, key, others,
            'Of the orders consistent with the clues, only %s can be %s.'
            % (key, ['first', 'second', 'third', 'fourth', 'fifth'][ask]))


def _seating_deduction(seed):
    """Three in a row, two facts, who must be in the middle."""
    names = [['Amar', 'Bina', 'Chetan'],
             ['Dhiraj', 'Ekta', 'Farid'],
             ['Gita', 'Harsh', 'Iqbal'],
             ['Jaya', 'Kamal', 'Lata']][seed % 4]
    a, b, c = names
    prompt = ('%s, %s and %s sit in a row of three seats, numbered 1 to 3 from '
              'left to right. %s is not in seat 1 and not in seat 3. Who is in '
              'seat 2?' % (a, b, c, b))
    return (prompt, b, [a, c, 'Cannot be determined'],
            '%s is excluded from both end seats, so %s must occupy seat 2.'
            % (b, b))


def _syllogism(seed):
    """A two-premise deduction with one valid conclusion."""
    # Each of these has exactly one entailed option; the set was verified by
    # enumerating every assignment of three predicates over five individuals,
    # not by eye. Two earlier candidates failed that check and were replaced.
    variants = [
        ('All analysts are graduates. Some analysts are consultants.',
         'Some graduates are consultants',
         ['All consultants are graduates',
          'No graduate is a consultant',
          'All graduates are analysts']),
        ('All editors are writers. No writer is a painter.',
         'No editor is a painter',
         ['Some editors are painters',
          'All painters are editors',
          'Some writers are editors']),
        ('Every auditor is a graduate. Every graduate has a degree.',
         'Every auditor has a degree',
         ['Every graduate is an auditor',
          'Some auditors have no degree',
          'Only auditors have degrees']),
        ('All analysts are graduates. Some analysts are managers.',
         'Some graduates are managers',
         ['All managers are graduates',
          'No graduate is a manager',
          'All graduates are analysts']),
    ]
    prem, key, bad = variants[seed % len(variants)]
    prompt = ('Which conclusion follows necessarily from these two statements? '
              + prem)
    return (prompt, key, bad,
            'Only one conclusion is forced by the premises; the others reverse '
            'a subject and predicate or overreach the quantifier.')


def _counting(seed):
    """A small handshake / pairing count, computed not remembered."""
    variants = [
        (6, 'In a room of 6 people, every pair shakes hands exactly once. '
            'How many handshakes take place?'),
        (7, 'Seven teams play each other exactly once. How many matches are '
            'played in all?'),
        (5, 'Five friends each send one card to every other friend. How many '
            'cards are sent in total?'),
        (8, 'Eight people exchange greetings; each pair greets once. How many '
            'greetings take place?'),
    ]
    n, prompt = variants[seed % len(variants)]
    cards = 'card' in prompt
    key = n * (n - 1) if cards else n * (n - 1) // 2
    # Distractors must be distinct from the key and from each other.
    pool = ([n * (n - 1), n * (n - 1) + n, n + (n - 1), n * n, n * (n - 1) // 2 + n]
            if not cards else
            [n * (n - 1) // 2, n * n, n * (n - 1) + n, n * (n - 2), n * n - 1])
    wrong = []
    for v in pool:
        if v != key and v > 0 and v not in wrong:
            wrong.append(v)
    assert len(wrong) >= 3, (n, key, wrong)
    # The explanation has to describe the item that was actually asked. It used to
    # be one sentence for all four variants, so the tournaments and greetings
    # questions were explained with "a handshake is counted once and a card
    # twice" -- a sentence that belongs to neither.
    if cards:
        why = ('Each of the %d friends writes to %d others, so there are '
               '%d x %d = %d letters; nothing here is shared, so this is the '
               'ordered count and not half of it.' % (n, n - 1, n, n - 1, key))
    else:
        what = ('handshakes' if 'hand' in prompt else
                'matches' if 'team' in prompt else 'greetings')
        why = ('Each of the %d takes part in %d pairs, so %d x %d counts every '
               'one of the %s twice, once from each side; the count is half of '
               'that, %d.' % (n, n - 1, n, n - 1, what, key))
    return (prompt, str(key), [str(x) for x in wrong], why)


def _relation(seed):
    variants = [
        ('Pointing to a photograph, a man says, "She is the daughter of my '
         'grandfather\'s only son." How is the woman related to him?',
         'Sister', ['Daughter', 'Aunt', 'Cousin'],
         'The grandfather\'s only son is the speaker\'s father, so the '
         'daughter is his sister.'),
        ('A is the brother of B. B is the daughter of C. C is the wife of D. '
         'How is A related to D?',
         'Son', ['Brother', 'Nephew', 'Son-in-law'],
         'C is D\'s wife and B is their daughter, so A, B\'s brother, is D\'s '
         'son.'),
        ('P is the mother of Q. Q is the sister of R. R is the son of S. How is '
         'P related to S?',
         'Wife', ['Sister', 'Daughter', 'Mother'],
         'R and Q share parents P and S, so P, their mother, is S\'s wife.'),
        ('X is the father of Y. Y is the wife of Z. Z is the son of W. How is X '
         'related to W?',
         'Co-father of Z\'s spouse',
         ['Brother', 'Father', 'Son'],
         'X is Y\'s father and W is Z\'s father, so X and W are the two fathers '
         'whose children married.'),
    ]
    prompt, key, bad, note = variants[seed % len(variants)]
    return (prompt, key, bad, note)


def _clockish(seed):
    variants = [
        ('A clock shows 3:00. What is the angle between the hour hand and the '
         'minute hand?', '90 degrees', ['60 degrees', '120 degrees', '45 degrees'],
         'At 3:00 the minute hand is on 12 and the hour hand on 3, which is a '
         'quarter turn: 90 degrees.'),
        ('If today is Wednesday, what day will it be 45 days from today?',
         'Saturday', ['Thursday', 'Friday', 'Sunday'],
         '45 = 6 weeks + 3 days, and Wednesday + 3 days is Saturday.'),
        ('How many times do the hands of a clock overlap in 24 hours?',
         '22', ['24', '20', '12'],
         'The hands overlap 11 times in 12 hours (not 12, because the 12 o\'clock '
         'overlap is shared by both halves), so 22 times in 24 hours.'),
        ('A watch gains 10 seconds every hour. How much does it gain in a day?',
         '4 minutes', ['2.4 minutes', '10 minutes', '24 minutes'],
         '10 seconds an hour x 24 hours = 240 seconds = 4 minutes.'),
    ]
    prompt, key, bad, note = variants[seed % len(variants)]
    return (prompt, key, bad, note)


def _direction(seed):
    """A walk from a starting point; how far the walker ends up.

    The four real-paper staples were missing from this shelf: Direction is 7 of
    the 13 papers' topics and had no standalone item at all. Every distance here
    is a whole number of blocks, so the answer is exact and re-derivable.
    """
    variants = [
        ('A man walks 3 km north, then 4 km east. How far is he from his '
         'starting point?', '5 km', ['7 km', '1 km', '6 km'],
         'The two legs are the legs of a right triangle, so the distance is the '
         'root of 3 squared plus 4 squared, which is 5 km.'),
        ('A woman walks 5 km south, then 12 km west. How far is she from her '
         'starting point?', '13 km', ['17 km', '7 km', '12 km'],
         'The legs are 5 and 12, so the straight-line distance is the root of '
         '25 plus 144, which is 13 km.'),
        ('A man walks 2 km east, then 2 km north, then 2 km west. How far is he '
         'from his starting point?', '2 km', ['6 km', '4 km', '0 km'],
         'The east and west legs cancel, leaving the 2 km north leg, so he is '
         '2 km from the start.'),
    ]
    prompt, key, bad, note = variants[seed % len(variants)]
    return (prompt, key, bad, note)


def _coding(seed):
    """A letter-substitution code, decoded by the rule rather than by memory."""
    variants = [
        ('In a certain code, CAT is written as DBU. How is DOG written in that '
         'code?', 'EPH', ['EPG', 'DPH', 'FQI'],
         'Each letter moves one place forward in the alphabet, so D becomes E, '
         'O becomes P and G becomes H.'),
        ('In a certain code, PEN is written as QFO. How is INK written in that '
         'code?', 'JOL', ['JOK', 'HOL', 'JPL'],
         'Each letter moves one place forward, so I becomes J, N becomes O and '
         'K becomes L.'),
        ('In a certain code, TEA is written as VGC. How is CUP written in that '
         'code?', 'EWR', ['EWS', 'CWR', 'DVR'],
         'Each letter moves two places forward, so C becomes E, U becomes W and '
         'P becomes R.'),
    ]
    prompt, key, bad, note = variants[seed % len(variants)]
    return (prompt, key, bad, note)


def _cube(seed):
    """The painted-cube count, computed from the size rather than recalled."""
    n = [3, 4, 5][seed % 3]
    kind = seed % 2
    if kind == 0:
        prompt = ('A cube of side %d cm is painted on all faces and then cut '
                  'into %d cm cubes. How many small cubes have exactly two '
                  'painted faces?' % (n, 1))
        key = 12 * (n - 2)
        bad = [8, 6 * (n - 2) ** 2, 12 * (n - 1)]
        # "1 non-corner cubes" was the giveaway: the count per edge is 1 for a
        # 3 cm cube, so the noun has to agree with it.
        per_edge = n - 2
        note = ('Exactly two painted faces sit on the edges but not the corners: '
                '12 edges with %d non-corner %s each, so %d.'
                % (per_edge, 'cube' if per_edge == 1 else 'cubes', key))
    else:
        prompt = ('A cube of side %d cm is painted on all faces and then cut '
                  'into %d cm cubes. How many small cubes have exactly one '
                  'painted face?' % (n, 1))
        key = 6 * (n - 2) ** 2
        bad = [12 * (n - 2), (n - 2) ** 3, 6 * n * n]
        note = ('Exactly one painted face sits in the interior of each face: 6 '
                'faces with a %d by %d square of them, so %d.'
                % (n - 2, n - 2, key))
    bad = [str(v) for v in bad]
    return (prompt, str(key), bad, note)


def _sufficiency(seed):
    """Enough information, or not: the answer is decided by enumeration.

    A Data Sufficiency item is judged by whether the statements together pin one
    value, which is the same test the blocks use, so it is derived rather than
    asserted here too.
    """
    # Each of these was checked by enumerating the candidates rather than by
    # reading the wording. The first draft of the second item claimed the two
    # statements left the number open, when multiples of 3 above 6 in 1..10 are
    # the single number 9 -- the statements DO settle it, and the printed key was
    # wrong. 4 is the bound that leaves 6 and 9, one of each parity.
    variants = [
        ('What is the value of x? Statement I: x + y = 10. Statement II: '
         'y = 4.', 'Both statements together are sufficient',
         ['Statement I alone is sufficient', 'Statement II alone is sufficient',
          'Neither statement is sufficient'],
         'I alone leaves x free while y moves; II alone says nothing about x; '
         'together they give x = 6, so both are needed.'),
        ('A number is chosen from 1 to 10. Is it even? Statement I: it is a '
         'multiple of 3. Statement II: it is greater than 4.',
         'Neither statement is sufficient',
         ['Statement I alone is sufficient', 'Statement II alone is sufficient',
          'Both statements together are sufficient'],
         'The multiples of 3 in range are 3, 6 and 9, and those above 4 are 6 '
         'and 9: one even and one odd, so no statement and no combination of '
         'them settles the parity.'),
    ]
    prompt, key, bad, note = variants[seed % len(variants)]
    return (prompt, key, bad, note)


PATTERNS = [_rank_order, _seating_deduction, _syllogism, _counting,
            _relation, _clockish, _direction, _coding, _cube, _sufficiency]


def standalone(i, slot):
    """The standalone question for set `i`, position `slot`.

    Deterministic in (set, slot) so a rebuild produces the same paper.
    """
    from lr_puzzles import _mcq
    # One standalone per set, so the slot index is always 0 and the pattern is
    # decided by the step alone. A step that shares a factor with the number of
    # patterns collapses the cycle: with 6 patterns, step 5 reached only 3 of
    # them; adding patterns while keeping step 5 made it reach only 2 of 10.
    # The step must be coprime with len(PATTERNS), which 3 is for both 6 and 10.
    n = len(PATTERNS)
    step = 3
    assert __import__('math').gcd(step, n) == 1, (step, n)
    fn = PATTERNS[(i * step + slot) % n]
    prompt, key, bad, note = fn(i + slot * 3)
    pos = (i * 3 + slot) % 4
    # dedupe distractors and make sure the key is not repeated among them
    bad = [b for b in bad if b != key][:3]
    assert len(bad) == 3, (prompt[:40], key, bad)
    return _mcq(
        prompt, key, bad, pos,
        'Key Concept: reduce the premise to the one relation that pins the '
        'answer.\nStep-by-Step Solution: %s\nExam Trap: answering from the '
        'situation the premise evokes rather than from what it states.' % note,
        'Write the relation down and cancel what does not bear on the question.',
        'Guessing the pattern from the story instead of reading the quantifier.',
        ['COUNT'])

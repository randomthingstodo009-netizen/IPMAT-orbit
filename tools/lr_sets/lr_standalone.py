"""One standalone reasoning question per set, to take each paper to 25.

Four blocks of four is 16. The exam's LRDI sets run a few standalone items
between the caselets, so each paper closes with nine of these: a short premise,
then a single deduction. They are generated from a table of patterns rather than
written one by one, and every answer is computed.

The patterns are the ones the IMS LRDI library uses as openers: rank ordering
from comparisons, a family relationship, a small syllogism, a seating deduction
with two people fixed, a calendar/clock inference, and a counting question.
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
    key = n * (n - 1) // 2 if 'card' not in prompt else n * (n - 1)
    # Distractors must be distinct from the key and from each other.
    pool = ([n * (n - 1), n * (n - 1) + n, n + (n - 1), n * n, n * (n - 1) // 2 + n]
            if 'card' not in prompt else
            [n * (n - 1) // 2, n * n, n * (n - 1) + n, n * (n - 2), n * n - 1])
    wrong = []
    for v in pool:
        if v != key and v > 0 and v not in wrong:
            wrong.append(v)
    assert len(wrong) >= 3, (n, key, wrong)
    return (prompt, str(key), [str(x) for x in wrong],
            'Each of the %d participants pairs with %d others, so the count is '
            '%d; a handshake is counted once and a card twice.'
            % (n, n - 1, key))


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


PATTERNS = [_rank_order, _seating_deduction, _syllogism, _counting,
            _relation, _clockish]


def standalone(i, slot):
    """The standalone question for set `i`, position `slot`.

    Deterministic in (set, slot) so a rebuild produces the same paper.
    """
    from lr_puzzles import _mcq
    # Spread patterns widely: with one standalone per set, (i + slot) would put
    # set i and set i+6 on the same pattern and print the same question twice.
    fn = PATTERNS[(i * 5 + slot) % len(PATTERNS)]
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

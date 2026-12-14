"""The 40 LR blocks: 10 sets x 4 specs (plus a standalone block per set).

Every spec here is a puzzle *shape*, not a recollection of a paper. The shapes
come from the IMS LRDI library in Drive (Arrangment ML 1-8, Arrangement ML 2-6,
Complex Arrangements / Grid 1-5, Scheduling, Games and Tournamanet, Venn
Diagram, Condition and Grouping): floors, a row, a circle, delivery pairs,
schedules, machines/rooms tables, tournaments, grouping, Venn counts.

Names, places, values and questions are all new. Nothing is copied from a
source: the *device* is reused, the instance is not.
"""

from lr_puzzles import Spec

# ---------------------------------------------------------------------------
# name pools - kept short and initial-distinct so passages read cleanly
# ---------------------------------------------------------------------------
SET_NAMES = [
    ['Aarav', 'Bhavna', 'Chetan', 'Dhruv', 'Esha', 'Farhan'],      # S01
    ['Gita', 'Harish', 'Ishan', 'Jaya', 'Kabir', 'Lata'],          # S02
    ['Manav', 'Nisha', 'Omkar', 'Priya', 'Qadir', 'Rhea'],         # S03
    ['Sahil', 'Tara', 'Uday', 'Vidya', 'Wasim', 'Yash'],           # S04
    ['Zara', 'Anil', 'Bina', 'Charu', 'Dev', 'Ekta'],              # S05
    ['Firoz', 'Gauri', 'Hemant', 'Ira', 'Jatin', 'Kavya'],         # S06
    ['Lakshmi', 'Mihir', 'Neel', 'Ojas', 'Pallavi', 'Rohan'],      # S07
    ['Sana', 'Tarun', 'Uma', 'Varun', 'Yamini', 'Zubin'],          # S08
    ['Aditi', 'Bipin', 'Chandan', 'Dinesh', 'Elina', 'Farida'],    # S09
    ['Girish', 'Hema', 'Irfan', 'Jyoti', 'Kamal', 'Lalit'],        # S10
]

ORDINAL = {1: 'first', 2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth',
           6: 'sixth', 7: 'seventh'}


def _floor_fmt(maxf):
    def fmt(entity, attr, value):
        if attr == 'floor':
            return 'on the %s floor' % ORDINAL[value]
        if attr == 'pos':
            if value == 'adj':
                return 'on consecutive floors'
            if value == 'before':
                return 'is on a lower floor than'
            if value == 'gap1':
                return 'one floor'
        return str(value)
    return fmt


def _row_fmt(entity, attr, value):
    if attr == 'seat':
        return 'in seat %d' % value
    if attr == 'pos':
        if value == 'adj':
            return 'sitting next to each other'
        if value == 'before':
            return 'is sitting somewhere to the left of'
        if value == 'gap1':
            return 'one seat'
    return str(value)


def _circle_fmt(entity, attr, value):
    if attr == 'seat':
        return 'in seat %d' % value
    if attr == 'pos':
        if value == 'adj':
            return 'sitting next to each other'
        if value == 'before':
            return 'is sitting immediately to the left of'
        if value == 'gap1':
            return 'one seat'
    return str(value)


def _day_fmt(entity, attr, value):
    if attr == 'day':
        names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday',
                 'Saturday']
        return 'on ' + names[value] if isinstance(value, int) else str(value)
    if attr == 'pos':
        if value == 'adj':
            return 'on consecutive days'
        if value == 'before':
            return 'is on an earlier day than'
        if value == 'gap1':
            return 'one day'
    return str(value)


# ---------------------------------------------------------------------------
# the specs, grouped by set
# ---------------------------------------------------------------------------
def _floors(names, seed):
    """Five or six people on numbered floors, in one of four clue styles."""
    n = len(names) if len(names) <= 6 else 6
    people = names[:n]
    floors = list(range(1, n + 1))
    a, b, c, d, e = people[:5]
    styles = [
        [('is', a, 'floor', max(2, n // 2)), ('not', b, 'floor', 1),
         ('adj', c, d), ('before', e, a), ('notadj', b, c)],
        [('is', b, 'floor', n), ('not', a, 'floor', 1),
         ('adj', d, e), ('before', a, e), ('notadj', c, d)],
        [('is', c, 'floor', 2), ('not', e, 'floor', n),
         ('adj', a, b), ('before', d, c), ('notadj', a, e)],
        [('is', d, 'floor', max(3, n - 1)), ('not', c, 'floor', 1),
         ('adj', b, e), ('before', c, d), ('notadj', d, e)],
    ]
    conds = list(styles[seed % 4])
    if n >= 6:
        conds.append(('not', people[5], 'floor', n))
    return Spec(
        title='floors (%d people)' % n,
        entities=people,
        attrs={'floor': floors},
        conds=conds,
        opening=('%d colleagues - %s - live on %d different floors of a '
                 'building, numbered 1 to %d from the ground up. Exactly one of '
                 'them lives on each of these floors.'
                 % (n, ', '.join(people[:-1]) + ' and ' + people[-1], n, n)),
        fmt=_floor_fmt(n),
        order='floor',
        noun='colleagues',
        ask={'floor': 'Which of the following floors can %s not be on?'},
        nouns={'floor': 'floor'},
        plurals={'floor': 'floors'},
        be={'floor': 'be'},
        # d_placements renders this as "...can Hema be on?". A bare "be" left the
        # question as "In how many of the floors can Hema be?", so the verb has to
        # carry the preposition even though the formatter's value also does.
        option_verb={'floor': 'be on'},
    )


def _row(names, seed):
    """Five people in a row of five seats, left to right."""
    people = names[:5]
    a, b, c, d, e = people
    return Spec(
        title='row of five',
        entities=people,
        attrs={'seat': [1, 2, 3, 4, 5]},
        conds=[
            ('is', a, 'seat', 3),
            ('before', e, a),
            ('not', d, 'seat', 5),
            ('notadj', b, e),
            ('adj', b, c),
        ],
        opening=('Five people - %s - are seated in a row of five numbered '
                 'seats, left to right from 1 to 5. Each occupies exactly one '
                 'seat.' % (', '.join(people[:-1]) + ' and ' + people[-1])),
        fmt=_row_fmt,
        order='seat',
        noun='people',
        nouns={'seat': 'seat'},
        plurals={'seat': 'seats'},
        be={'seat': 'be'},
        option_verb={'seat': 'be'},
        ask={'seat': 'Which of the following seats can %s not be in?'},
    )


def _circle(names, seed):
    """Six people round a table, seats numbered clockwise."""
    people = names[:6]
    a, b, c, d, e, f = people
    return Spec(
        title='round table',
        entities=people,
        attrs={'seat': [1, 2, 3, 4, 5, 6]},
        conds=[
            ('notadj', a, b),
            ('adj', c, e),
            ('before', a, c),
            ('not', d, 'seat', 1),
            ('notadj', f, a),
        ],
        opening=('Six people - %s - sit around a circular table with six seats '
                 'numbered 1 to 6 clockwise. Each occupies exactly one seat.'
                 % (', '.join(people[:-1]) + ' and ' + people[-1])),
        fmt=_circle_fmt,
        order='seat',
        noun='people',
        nouns={'seat': 'seat'},
        plurals={'seat': 'seats'},
        be={'seat': 'be'},
        option_verb={'seat': 'be'},
        ask={'seat': 'Which of the following seats can %s not be in?'},
    )


def _schedule(names, seed):
    """Six people, one appointment per day, Monday to Saturday."""
    people = names[:6]
    a, b, c, d, e, f = people
    return Spec(
        title='one a day',
        entities=people,
        attrs={'day': [0, 1, 2, 3, 4, 5]},
        conds=[
            ('is', a, 'day', 2),
            ('not', b, 'day', 0),
            ('before', c, d),
            ('notadj', e, a),
            ('before', a, f),
        ],
        opening=('A clinic sees exactly one of six patients - %s - on each of '
                 'six working days, Monday to Saturday. Each patient is seen on '
                 'exactly one day.'
                 % (', '.join(people[:-1]) + ' and ' + people[-1])),
        fmt=_day_fmt,
        order='day',
        noun='patients',
        nouns={'day': 'day'},
        plurals={'day': 'days'},
        be={'day': 'be seen'},
        option_verb={'day': 'be seen on'},
        ask={'day': 'Which of the following days can %s not be seen on?'},
    )


def _table3(names, seed):
    """People x specialisation x background: the IMS 'fill the table' shape."""
    people = names[:5]
    a, b, c, d, e = people
    specs_ = ['Marketing', 'Operations', 'HR', 'Retail', 'Systems']
    bgs = ['Engineering', 'Science', 'Medicine', 'Commerce', 'Arts']
    rooms = [401, 501, 601, 701, 801]
    return Spec(
        title='specialisation table',
        entities=people,
        attrs={'spec': specs_, 'background': bgs, 'room': rooms},
        conds=[
            ('is', a, 'background', 'Arts'),
            ('not', a, 'spec', 'Operations'),
            ('not', a, 'spec', 'Retail'),
            ('is', b, 'room', 501),
            ('is', c, 'background', 'Science'),
            ('is', d, 'spec', 'Operations'),
            ('is', e, 'spec', 'Systems'),
            ('not', e, 'background', 'Commerce'),
        ],
        opening=('Five MBA students - %s - each choose a different '
                 'specialisation from Marketing, Operations, HR, Retail and '
                 'Systems; each comes from a different background among '
                 'Engineering, Science, Medicine, Commerce and Arts; and each '
                 'lives in a different one of rooms 401, 501, 601, 701 and 801.'
                 % (', '.join(people[:-1]) + ' and ' + people[-1])),
        fmt=lambda entity, attr, value: str(value),
        order='room',
        noun='students',
        nouns={'spec': 'specialisation', 'background': 'background',
               'room': 'room'},
        plurals={'spec': 'specialisations', 'background': 'backgrounds',
                 'room': 'rooms'},
        be={'spec': 'be', 'background': 'be', 'room': 'live in'},
        option_verb={'spec': 'have', 'background': 'have', 'room': 'live in'},
        ask={'room': 'Which of the following rooms can %s not live in?'},
    )


def _delivery(names, seed):
    """Four companies, four machines, nobody receives their own.

    A derangement. The variants differ in *structure*, not just in which fact is
    stated: variant 0 fixes one delivery, variant 1 fixes one and forbids two
    others, variant 2 fixes two, variant 3 states only negatives. That keeps the
    four passages genuinely different puzzles instead of one puzzle relabelled.
    """
    cos0 = ['Aster', 'Bolt', 'Cedar', 'Dune']
    mach = ['M1', 'M2', 'M3', 'M4']
    k = seed % 4
    # Rotate the company order by the full use count, so even a repeat of the
    # same fact-set lands on a different pairing and reads as a new puzzle.
    r = (seed // 4) % 4
    cos = cos0[(k + r) % 4:] + cos0[:(k + r) % 4]
    rows = list(zip(cos, mach))        # (company, the machine it ordered)
    c0, c1, c2, c3 = cos
    m0, m1, m2, m3 = mach
    variants = {
        0: [(f'{m1} was delivered to {c1}'),
            (f'{m0} was not delivered to {c0}'),
            (f'{m2} was not delivered to {c2}')],
        1: [(f'{m0} was delivered to {c2}'),
            (f'{m1} was not delivered to {c1}'),
            (f'{m3} was not delivered to {c3}')],
        2: [(f'{m2} was delivered to {c0}'),
            (f'{m3} was delivered to {c1}'),
            (f'{m0} was not delivered to {c0}')],
        3: [(f'{m0} was not delivered to {c0}'),
            (f'{m1} was not delivered to {c1}'),
            (f'{m2} was not delivered to {c2}'),
            (f'{m3} was not delivered to {c1}')],
    }
    # Turn the sentences into structured conditions the solver understands.
    facts = []
    for sent in variants[k]:
        words = sent.split()
        mach_name = words[0]
        if 'not' in words:
            target = words[-1].rstrip('.')
            facts.append(('not', mach_name, 'to', target))
        else:
            target = words[-1].rstrip('.')
            facts.append(('is', mach_name, 'to', target))
    return Spec(
        title='mis-delivered machines',
        entities=mach,
        attrs={'to': cos},
        conds=facts,
        opening=('Four companies %s each ordered one machine. A faulty courier '
                 'delivered the four machines M1 to M4 so that each company '
                 'received exactly one machine and no company received the '
                 'machine it had ordered. M1, M2, M3 and M4 were ordered by %s '
                 'in that order.'
                 % (', '.join(cos[:-1]) + ' and ' + cos[-1],
                    ', '.join(cos[:-1]) + ' and ' + cos[-1])),
        fmt=lambda entity, attr, value: str(value),
        order='to',
        noun='machines',
        nouns={'to': 'company'},
        plurals={'to': 'companies'},
        be={'to': 'be delivered to'},
        option_verb={'to': 'be delivered to'},
        # "Which company can M4 not have been delivered to?" splits the phrasal
        # verb across its auxiliary; the natural form puts the negation last.
        ask={'to': 'Which company was %s not delivered to?'},
    )


def _floors3(names, seed):
    """Six people, two attributes, grid-style."""
    people = names[:6]
    a, b, c, d, e, f = people
    return Spec(
        title='floors and departments',
        entities=people,
        attrs={'floor': [1, 2, 3, 4, 5, 6],
               'dept': ['Accounts', 'Design', 'Editorial', 'Finance',
                        'HR', 'Legal']},
        conds=[
            ('is', a, 'dept', 'Design'),
            ('is', b, 'floor', 2),
            ('adj', c, d),
            ('not', e, 'floor', 6),
            ('before', b, e),
            ('notadj', f, a),
        ],
        opening=('Six employees - %s - work on six different floors, numbered 1 '
                 'to 6, and each belongs to a different department among '
                 'Accounts, Design, Editorial, Finance, HR and Legal. Each floor '
                 'houses exactly one of them.'
                 % (', '.join(people[:-1]) + ' and ' + people[-1])),
        fmt=_floor_fmt(6),
        order='floor',
        noun='employees',
        nouns={'floor': 'floor', 'dept': 'department'},
        plurals={'floor': 'floors', 'dept': 'departments'},
        be={'floor': 'work', 'dept': 'be'},
        option_verb={'floor': 'work', 'dept': 'be'},
        ask={'floor': 'Which of the following floors can %s not work on?',
             'dept': 'Which of the following departments can %s not belong to?'},
    )


def _two_attr(names, seed):
    """Five people, city and language: a Latin-square style grid."""
    people = names[:5]
    a, b, c, d, e = people
    return Spec(
        title='city and language',
        entities=people,
        attrs={'city': ['Delhi', 'Mumbai', 'Kolkata', 'Chennai', 'Pune'],
               'lang': ['Hindi', 'Marathi', 'Bengali', 'Tamil', 'Urdu']},
        conds=[
            ('is', a, 'city', 'Pune'),
            ('is', b, 'lang', 'Bengali'),
            ('not', c, 'city', 'Delhi'),
            ('not', d, 'lang', 'Hindi'),
            ('is', e, 'city', 'Chennai'),
            ('not', c, 'lang', 'Tamil'),
        ],
        opening=('Five friends - %s - each come from a different city among '
                 'Delhi, Mumbai, Kolkata, Chennai and Pune, and each speaks a '
                 'different language among Hindi, Marathi, Bengali, Tamil and '
                 'Urdu.' % (', '.join(people[:-1]) + ' and ' + people[-1])),
        fmt=lambda entity, attr, value: str(value),
        order='city',
        noun='friends',
        nouns={'city': 'city', 'lang': 'language'},
        plurals={'city': 'cities', 'lang': 'languages'},
        be={'city': 'is from', 'lang': 'speaks'},
        option_verb={'city': 'be from', 'lang': 'speak'},
        ask={'city': 'Which city can %s not be from?',
             'lang': 'Which language can %s not speak?'},
    )


MIN_MODELS = 2
MAX_MODELS = 12


def _clone(spec, conds):
    import copy
    c = copy.copy(spec)
    c.conds = list(conds)
    return c


def check(spec):
    """Fail loudly on a spec that cannot be solved or is not a puzzle.

    An arrangement set with no solutions is not a hard puzzle - it is a broken
    one, and a hand-written key would have shipped it. This is the check that
    catches that before a question is generated.
    """
    sols = spec.solutions()
    if not sols:
        raise AssertionError('UNSATISFIABLE: %s' % spec.title)
    if len(sols) > 400:
        raise AssertionError('TOO OPEN (%d models): %s' % (len(sols), spec.title))
    if len(sols) < MIN_MODELS:
        raise AssertionError('TOO TIGHT (%d model): %s - the count question '
                             'would answer itself' % (len(sols), spec.title))
    return spec


def _tighten(spec):
    """Add as few conditions as possible until the set is exam-sized.

    A block with 1,900 models cannot be answered by deduction - it is a form,
    not a puzzle - but bolting on ten low-value clues turns the passage into a
    checklist. So each round measures how much every *candidate* clue shrinks
    the set and keeps the single most informative one. Fewer, sharper clues.
    """
    sols = spec.solutions()
    while sols and len(sols) > MAX_MODELS:
        best = None
        for e in spec.entities:
            for a in spec.attrs:
                if a == spec.order and spec.order in spec.attrs:
                    pass
                for v in sorted({x[a][e] for x in sols}, key=str):
                    trial = _clone(spec, spec.conds + [('is', e, a, v)])
                    ts = trial.solutions()
                    if not (0 < len(ts) < len(sols)):
                        continue
                    # Aim for the range where counting is real work: never
                    # below MIN_MODELS, or "how many" collapses to 1 and the
                    # question answers itself.
                    if len(ts) < MIN_MODELS:
                        continue
                    score = len(ts)
                    if best is None or score < best[0]:
                        best = (score, trial, ts)
        if best is None:
            break                       # nothing shrinks it: accept what we have
        _, spec, sols = best
    return spec


BUILDERS = [_floors, _row, _circle, _schedule, _table3, _delivery,
            _floors3, _two_attr]


# Each set mixes four different archetypes, and no two sets share the same
# hand of four - a shelf where every paper is the same four puzzle types is one
# paper printed ten times.
# Eight archetypes; each paper uses six of them. The hands are rotations of the
# full list, so no paper repeats a puzzle and every paper draws on six different
# kinds of reasoning rather than six arrangements.
HANDS = [
    (0, 3, 6, 5, 1, 2),   # floors, schedule, floors3, delivery, row, circle
    (1, 4, 7, 2, 5, 0),   # row, table3, city, circle, delivery, floors
    (2, 5, 0, 3, 6, 7),   # circle, delivery, floors, schedule, floors3, city
    (6, 1, 4, 0, 3, 2),   # floors3, row, table3, floors, schedule, circle
    (3, 2, 5, 7, 0, 4),   # schedule, circle, delivery, city, floors, table3
    (7, 0, 1, 4, 2, 5),   # city, floors, row, table3, circle, delivery
    (5, 6, 3, 2, 1, 7),   # delivery, floors3, schedule, circle, row, city
    (4, 7, 0, 1, 6, 3),   # table3, city, floors, row, floors3, schedule
    (1, 2, 4, 5, 7, 0),   # row, circle, table3, delivery, city, floors
    (6, 3, 7, 0, 4, 2),   # floors3, schedule, city, floors, table3, circle
]


def _use_count(j, index, slot):
    """How many times archetype `j` has been used up to this point on the shelf.

    This is what keeps two papers from carrying the same passage. A per-set
    counter is not enough: the same archetype can fall at the same slot position
    in several sets, and then both would draw variant 0 and print an identical
    puzzle. Counting across the whole shelf means the 1st use anywhere gets
    variant 0, the 2nd gets variant 1, and so on.
    """
    n = 0
    for prev in range(index):
        n += HANDS[prev].count(j)
    n += HANDS[index][:slot].count(j)
    return n


def set_specs(index):
    """The six blocks of set `index` (0-based).

    Each block gets its own archetype, its own name list and its own variant,
    so two papers never carry the same passage.
    """
    names = SET_NAMES[index]
    hand = HANDS[index % len(HANDS)]
    out = []
    for slot, j in enumerate(hand):
        out.append(check(_tighten(BUILDERS[j](names, _use_count(j, index, slot)))))
    return out

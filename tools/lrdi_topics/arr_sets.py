"""The two Seating Arrangement papers, 25 items each.

Four puzzles per paper, each with a printed passage and four to six dependent
questions, plus standalone items that fill each paper to 25. That is the shape
Rohtak and JIPMAT use: one puzzle reused for several questions (Rohtak 2019's
five plays over a week, Rohtak 2020's eight girls in a row, JIPMAT 2023's round
table asked twice).

Every key is computed. `arrange_model` enumerates every arrangement the clues
allow, and the devices ask questions about that whole set -- so "cannot be
determined" appears only when at least two arrangements genuinely survive, and
"must be true" only when every arrangement agrees. The clue sets were chosen by
searching for the ones that leave a usable number of arrangements and at least
one genuinely forced fact; a puzzle with a single model teaches nothing and a
puzzle with forty models cannot be asked anything.

Shapes are named per puzzle so the wording matches the world: a race has a
finishing order and one runner is "ahead of" another; a building has floors and
one person is "above" another; a row has a left edge.
"""

import arrange_model as am
import arrange_devices as AD
q_where_is = AD.q_where_is


# ==========================================================================
# the puzzles
# ==========================================================================
ROW8 = ['Asha', 'Bela', 'Chitra', 'Divya', 'Ekta', 'Farah', 'Gauri', 'Hema']
CIRCLE6 = ['Ishan', 'Jaya', 'Kabir', 'Lata', 'Manav', 'Nisha']
FLOORS6 = ['Omkar', 'Priya', 'Qadir', 'Rhea', 'Sahil', 'Tara']
BOOKS6 = ['Botany', 'Commerce', 'Economics', 'History', 'Law', 'Physics']
RUNNERS5 = ['Aarav', 'Bipin', 'Chirag', 'Dinesh', 'Elina']
CIRCLE8 = ['Farida', 'Girish', 'Hema', 'Irfan', 'Jyoti', 'Kunal', 'Lalit', 'Meera']
DAYS5 = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
RANK5 = ['Neel', 'Ojas', 'Pallavi', 'Rohan', 'Sana']


def row_puzzle():
    return AD.Puzzle(ROW8, 'row', [
        am.at_end('Asha', 'left', 'row'),
        am.at_end('Hema', 'right', 'row'),
        am.gap_between('Bela', 'Chitra', 2, 'row'),
        am.immediately_left_of('Divya', 'Ekta', 'row'),
        am.left_of('Farah', 'Gauri', 'row'),
    ], 'Eight friends - Asha, Bela, Chitra, Divya, Ekta, Farah, Gauri and Hema - '
       'sit in a single row facing north, one to a position numbered 1 to 8 from '
       'the left end.')


def circle6_puzzle():
    return AD.Puzzle(CIRCLE6, 'circle', [
        am.circle_adjacent('Ishan', 'Jaya'),
        am.opposite('Ishan', 'Manav'),
        am.clockwise_of('Kabir', 'Jaya', 2),
        am.circle_adjacent('Lata', 'Manav'),
    ], 'Six colleagues - Ishan, Jaya, Kabir, Lata, Manav and Nisha - sit equally '
       'spaced around a circular table facing the centre. As seen from the centre, '
       '"left" is clockwise and "right" is anticlockwise.')


def floors_puzzle():
    return AD.Puzzle(FLOORS6, 'floor', [
        am.nth_from_left('Tara', 6, 'floor'),
        am.left_of('Omkar', 'Priya', 'floor'),
        am.gap_between('Priya', 'Qadir', 1, 'floor'),
        am.not_adjacent('Rhea', 'Sahil', 'floor'),
        am.nth_from_left('Sahil', 1, 'floor'),
    ], 'Six people - Omkar, Priya, Qadir, Rhea, Sahil and Tara - live on the six '
       'floors of a building numbered 1 (ground) to 6 (top), one person to a floor. '
       'A higher floor number is "above".')


def books_puzzle():
    return AD.Puzzle(BOOKS6, 'slot', [
        am.at_end('Botany', 'left', 'slot'),
        am.immediately_left_of('Law', 'Commerce', 'slot'),
        am.gap_between('History', 'Economics', 1, 'slot'),
        am.left_of('Physics', 'History', 'slot'),
    ], 'Six textbooks - Botany, Commerce, Economics, History, Law and Physics - '
       'stand in a single row on a shelf, position 1 being the leftmost. Each '
       'subject appears exactly once.')


def runners_puzzle():
    return AD.Puzzle(RUNNERS5, 'order', [
        am.left_of('Aarav', 'Bipin', 'order'),
        am.immediately_left_of('Chirag', 'Dinesh', 'order'),
        am.nth_from_left('Elina', 5, 'order'),
        am.left_of('Dinesh', 'Bipin', 'order'),
    ], 'Five runners - Aarav, Bipin, Chirag, Dinesh and Elina - finished a race in '
       'some order, one runner to each place, place 1 being the winner.')


def circle8_puzzle():
    return AD.Puzzle(CIRCLE8, 'circle', [
        am.opposite('Farida', 'Hema'),
        am.circle_adjacent('Girish', 'Irfan'),
        am.clockwise_of('Jyoti', 'Farida', 3),
        am.circle_adjacent('Meera', 'Lalit'),
        am.opposite('Kunal', 'Girish'),
    ], 'Eight delegates - Farida, Girish, Hema, Irfan, Jyoti, Kunal, Lalit and '
       'Meera - sit equally spaced around a circular table facing the centre. '
       '"Left" is clockwise as seen from the centre.')


def days_puzzle():
    pz = AD.Puzzle(DAYS5, 'slot', [
        am.at_end('Friday', 'left', 'slot'),
        am.at_end('Monday', 'right', 'slot'),
        am.gap_between('Tuesday', 'Thursday', 1, 'slot'),
        am.left_of('Wednesday', 'Tuesday', 'slot'),
    ], 'Five talks are scheduled one a day, and the clues name the day each talk '
       'falls on. Read "position 1" as the first day of the week, so a talk in '
       'position 4 is on Thursday.')
    return pz


def rank_puzzle():
    return AD.Puzzle(RANK5, 'scored', [
        am.left_of('Pallavi', 'Neel', 'scored'),
        am.left_of('Neel', 'Ojas', 'scored'),
        am.immediately_left_of('Rohan', 'Sana', 'scored'),
        am.nth_from_left('Pallavi', 1, 'scored'),
    ], 'Five colleagues - Neel, Ojas, Pallavi, Rohan and Sana - were ranked by '
       'their score in a test, position 1 being the highest score.')


# ==========================================================================
# PAPER 1
# ==========================================================================
def arrangement_1():
    f = []
    pz = row_puzzle()
    f.append(('A row of eight facing north', [pz, [
        AD.q_count_arrangements(pz),
        AD.q_where_is(pz, 'Asha'),
        AD.q_where_is(pz, 'Farah'),
        AD.q_neighbours(pz, 'Asha'),
        AD.q_must_relation(pz),
        AD.q_how_many_determined(pz),
        AD.q_where_is(pz, 'Gauri'),
    ]]))

    pz = circle6_puzzle()
    f.append(('Six around a table facing the centre', [pz, [
        AD.q_count_arrangements(pz),
        AD.q_relation_to(pz, 'Ishan'),
        AD.q_neighbours(pz, 'Ishan'),
        AD.q_relation_to(pz, 'Manav'),
        AD.q_how_many_determined(pz),
    ]]))

    pz = books_puzzle()
    f.append(('Six books in a row on a shelf', [pz, [
        AD.q_where_is(pz, 'Botany'),
        AD.q_where_is(pz, 'Physics'),
        AD.q_where_is(pz, 'Economics'),
        AD.q_where_is(pz, 'History'),
        AD.q_neighbours(pz, 'Botany'),
        AD.q_count_arrangements(pz),
    ]]))

    pz = floors_puzzle()
    f.append(('Six floors, one person each', [pz, [
        AD.q_where_is(pz, 'Tara'),
        AD.q_where_is(pz, 'Qadir'),
        AD.q_count_arrangements(pz),
        AD.q_must_relation(pz),
        AD.q_neighbours(pz, 'Sahil'),
    ]]))


    # standalones -- the single-question ranking items the papers use
    f.append(('Standalone ranking items', [_standalone_a(), [
        _rank_item('a row of 42 children', 42, 15, 28),
        _between_item('a row of 30 children', 30, 21, 10, 10),
    ]]))
    return f


def _standalone_a():
    """A puzzle object is required by the block shape; this one asks nothing of it."""
    return AD.Puzzle(RANK5, 'scored', [
        am.left_of('Pallavi', 'Neel', 'scored'),
        am.left_of('Neel', 'Ojas', 'scored'),
        am.immediately_left_of('Rohan', 'Sana', 'scored'),
    ], 'Standalone items: each carries its own question.')


def _rank_item(desc, total, from_right, from_left):
    """'X is a-th from the right and b-th from the left' -- find the row length.

    Rohtak 2020 asks this with 78 celebrities and JIPMAT 2026 with thirty boys.
    The arithmetic is total = (from left) + (from right) - 1, computed here.
    """
    assert from_left + from_right - 1 == total, 'the item must be self-consistent'
    return AD.mcq(
        'In %s, a child is %s from the left end and %s from the right end. What '
        'is the total number of children in the row?'
        % (desc, AD.am.ORDINAL[from_left], AD.am.ORDINAL[from_right]),
        str(total),
        [str(total + 1), str(total - 1), str(total + 2)],
        'Counting from both ends counts the child in question twice, so the total '
        'is (position from the left) + (position from the right) - 1 = %d + %d - 1 '
        '= %d.' % (from_left, from_right, total),
        'Add the two positions and subtract 1; the child is counted twice otherwise.',
        'Adding the two positions and reporting the sum, which double-counts the '
        'child.',
        ['COUNT'])


def _between_item(desc, total, pos_a, pos_b, expected):
    """How many children stand between two positions -- Rohtak 2020 and JIPMAT 2026."""
    between = abs(pos_a - pos_b) - 1
    assert between == expected, (between, expected)
    return AD.mcq(
        'In %s, A is %s from the left end and B is %s from the left end. How many '
        'children stand between A and B?'
        % (desc, AD.am.ORDINAL[pos_a], AD.am.ORDINAL[pos_b]),
        str(between),
        [str(between + 1), str(between - 1), str(abs(pos_a - pos_b)),
         str(abs(pos_a - pos_b) + 1)],
        'Both positions are measured from the same end, so the children between '
        'them number |%d - %d| - 1 = %d.' % (pos_a, pos_b, between),
        'Subtract the positions, then subtract one for the person at the far end.',
        'Reporting the difference of the positions, which counts one of the two '
        'children as "between".',
        ['COUNT'])


# ==========================================================================
# PAPER 2
# ==========================================================================
def arrangement_2():
    f = []
    pz = runners_puzzle()
    f.append(('Five runners and a finishing order', [pz, [
        AD.q_count_arrangements(pz),
        AD.q_where_is(pz, 'Chirag'),
        AD.q_where_is(pz, 'Aarav'),
        AD.q_must_relation(pz),
        AD.q_neighbours(pz, 'Chirag'),
        AD.q_neighbours(pz, 'Elina'),
    ]]))

    pz = circle8_puzzle()
    f.append(('Eight around a table, opposites fixed', [pz, [
        AD.q_count_arrangements(pz),
        AD.q_relation_to(pz, 'Farida'),
        AD.q_neighbours(pz, 'Farida'),
        AD.q_relation_to(pz, 'Kunal'),
        AD.q_how_many_determined(pz),
    ]]))

    pz = days_puzzle()
    f.append(('Five talks in one week', [pz, [
        AD.q_count_arrangements(pz),
        AD.q_where_is(pz, 'Tuesday'),
        AD.q_where_is(pz, 'Wednesday'),
        AD.q_neighbours(pz, 'Friday'),
        AD.q_how_many_determined(pz),
    ]]))

    pz = rank_puzzle()
    f.append(('Five colleagues ranked by score', [pz, [
        AD.q_count_arrangements(pz),
        AD.q_where_is(pz, 'Pallavi'),
        AD.q_where_is(pz, 'Rohan'),
        AD.q_must_relation(pz),
        AD.q_where_is(pz, 'Ojas'),
        AD.q_neighbours(pz, 'Pallavi'),
    ]]))

    f.append(('Standalone ranking items', [_standalone_a(), [
        _row_shift_item(),
        _two_row_item(),
        _pair_between_item(),
    ]]))
    return f


def _row_shift_item():
    """How many to add so the row reaches a stated length -- Rohtak 2019's device."""
    total, from_right, from_left, target = 15, 12, 4, 28
    assert from_left + from_right - 1 == total
    add = target - total
    return AD.mcq(
        'In a row of children, a child is twelfth from the right and fourth from '
        'the left. How many children must be added to the row so that it holds 28 '
        'children?',
        str(add),
        [str(add + 1), str(add - 1), str(target - from_right), str(add + 2)][:3],
        'The row currently holds 4 + 12 - 1 = 15 children. To reach 28, %d more are '
        'needed.' % add,
        'Find the current length first: left + right - 1.',
        'Adding 28 - 12 or 28 - 4 instead of 28 minus the actual length.',
        ['COUNT'])


def _two_row_item():
    """Two rows facing each other -- an interleaved-position item."""
    return AD.mcq(
        'In a row of 25 children facing north, a girl is 9th from the left. What is '
        'her position from the right end?',
        '17th',
        ['16th', '18th', '15th'],
        'A child 9th from the left in a row of 25 is 25 - 9 + 1 = 17th from the '
        'right. The two positions always sum to one more than the number in the row.',
        'Position from the right = total - position from the left + 1.',
        'Subtracting without adding 1, which puts the girl one place too near the '
        'right end.',
        ['COUNT'])


def _pair_between_item():
    """How many stand between two named positions from opposite ends."""
    total, a_left, b_right = 30, 10, 12
    a_from_right = total - a_left + 1
    between = a_from_right - b_right - 1
    assert between > 0, (a_from_right, b_right)
    return AD.mcq(
        'In a row of %d children facing north, A is %s from the left end and B is '
        '%s from the right end. How many children stand between A and B?'
        % (total, AD.am.ORDINAL[a_left], AD.am.ORDINAL[b_right]),
        str(between),
        [str(between + 1), str(between + 2), str(between - 1)],
        'A, %s from the left, is %s from the right in a row of %d. B is %s from the '
        'right, so the children between them number %d - %d - 1 = %d.'
        % (AD.am.ORDINAL[a_left], AD.am.ORDINAL[a_from_right], total,
           AD.am.ORDINAL[b_right], a_from_right, b_right, between),
        'Put both positions on the same end before subtracting, then take off one.',
        'Subtracting the two given numbers when they are measured from opposite '
        'ends. Convert first.',
        ['COUNT'])


def _middle_item():
    """Who is in the middle of a relative-order chain -- Rohtak's device."""
    pz = rank_puzzle()
    return AD.q_where_is(pz, 'Neel')


PAPERS = [
    {'id': 'arr-01', 'topic': 'Arrangement',
     'title': 'Seating Arrangement 01 \u2014 Row, Circle, Floors, Shelf',
     'note': 'A row of eight, six round a table, six floors, six books and two '
             'standing ranking items. Every seating key is a property of the whole '
             'set of valid arrangements, so "cannot be determined" is proved by a '
             'second arrangement rather than assumed.',
     'blocks': arrangement_1()},
    {'id': 'arr-02', 'topic': 'Arrangement',
     'title': 'Seating Arrangement 02 \u2014 Order, Opposites, a Week, a Ranking',
     'note': 'A finishing order, eight delegates round a table with fixed '
             'opposites, a five-day schedule, a test ranking and three standing '
             'ranking items.',
     'blocks': arrangement_2()},
]


def check():
    for p in PAPERS:
        total = sum(len(items) for _, (pz, items) in p['blocks'])
        assert total == 25, '%s has %d items' % (p['id'], total)
        seen_labels = set()
        for label, (pz, items) in p['blocks']:
            assert label not in seen_labels, 'duplicate block label %r' % label
            seen_labels.add(label)
            for q in items:
                assert q['qtype'] in ('mcq', 'sa'), q['qtype']
                if q['qtype'] == 'mcq':
                    assert len(q['options']) == 4, (p['id'], q['prompt'])
                    assert len(set(q['options'])) == 4, (p['id'], q['options'])
                    assert 0 <= q['answer'] < 4
                    if 'Cannot be determined' in q['options']:
                        assert pz.count() >= 2, (p['id'], q['prompt'])
                else:
                    assert str(q['answerText']).isdigit(), q['answerText']
    return True


if __name__ == '__main__':
    check()
    for p in PAPERS:
        n = sum(len(i) for _, (pz, i) in p['blocks'])
        print(p['id'], n, 'items in', len(p['blocks']), 'blocks')
        for label, (pz, items) in p['blocks']:
            print('   %-38s %2d models  %d items' % (label, pz.count(), len(items)))

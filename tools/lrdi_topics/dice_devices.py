"""Question devices for the Dice & Cubes shelf.

Every key is a call on `dice_model`: an opposite face read off the die's own
structure, an orientation found by rotating it, a class of unit cubes counted
from the surface argument. Nothing is typed.

Distractors are the specific slips: on a cube, forgetting that a face's unit
cubes lose their border; on a die, reading the *same* face instead of the
opposite one; on a stack, forgetting the faces hidden against the table.
"""

import dice_model as M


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


def _n(x):
    return str(x)


def _pad(correct, cands, need=3, lo=0, hi=None):
    """Distinct numeric distractors, topped up from nearby values.

    Cube counts collide more often than they look: for n = 3, "edge cubes" is 12
    and "face cubes + corners" is 14, but for n = 2 several of the formulas give
    the same number. Filtering here means a device cannot emit a duplicate.
    """
    def ok(c):
        if c == correct or c in out:
            return False
        if c < lo:
            return False
        if hi is not None and c > hi:
            return False
        return True

    out = []
    for c in cands:
        if ok(c):
            out.append(c)
    step = 1
    while len(out) < need:
        for c in (correct - step, correct + step):
            if ok(c):
                out.append(c)
            if len(out) == need:
                break
        step += 1
    return out[:need]


# ==========================================================================
# a single die
# ==========================================================================
def opposite_item(top, front_unused=None):
    """'A standard die shows 3 on top. What is on the bottom?'"""
    d = M.Die()
    bottom = d.opposite(top)
    return mcq(
        'A standard die is resting with %d on its top face. Which number is on '
        'the bottom face, touching the table?' % top,
        _n(bottom),
        [_n(w) for w in _pad(bottom, [7 - bottom, bottom % 6 + 1,
                                      7 - top if top != bottom else 1],
                             lo=1, hi=6)],
        'On a standard die the opposite faces always add to 7. The bottom face '
        'is opposite the top one, so it shows 7 - %d = %d.' % (top, bottom),
        'Every pair of opposite faces sums to 7: 1-6, 2-5 and 3-4. Learn the '
        'three pairs and every such question is subtraction.',
        'Giving the number on a neighbouring face. The question asks for the '
        'opposite face, which is the one that cannot be seen from the top.',
        ['DEDUCE'])


def third_face_item(top, front):
    """'top shows 2, front shows 3 -- what is on the right?' -- a rotation."""
    d = M.die_from_two(top, front)
    right = d.at('R')
    return mcq(
        'Two views of the same standard die are combined: %d is on the top face '
        'and %d faces the observer. Which number is on the right face?'
        % (top, front),
        _n(right),
        [_n(w) for w in _pad(right, [7 - right, M.Die().opposite(right),
                                      left_guess(top, front)], lo=1, hi=6)],
        'With %d on top and %d in front, the four numbers left are %s. The pairs '
        'opposite %d and %d are fixed, which leaves %d for the right face.'
        % (top, front,
           ', '.join(str(x) for x in sorted({1, 2, 3, 4, 5, 6} - {top, front,
                                                                  7 - top, 7 - front})),
           top, front, right),
        'A die is fixed by any two adjacent faces. Find the two opposite pairs '
        'first; whatever is left fills the last two positions.',
        'Placing the remaining numbers in any free order. Which one goes on the '
        'right is decided by the geometry of the die, not by elimination alone.',
        ['DEDUCE'])


def left_guess(top, front):
    """A plausible wrong answer for the right face -- the left one."""
    try:
        return M.die_from_two(top, front).at('L')
    except AssertionError:
        return 7 - front


def visible_faces_item(top, front):
    """'how many dots can be seen from this corner?' -- the three faces."""
    d = M.die_from_two(top, front)
    seen = top + front + d.at('R')
    return mcq(
        'A standard die is placed with %d on top and %d facing the observer, and '
        'is viewed from the corner where those two faces meet the right face. '
        'What is the total of the dots on the three faces that can be seen?'
        % (top, front),
        _n(seen),
        [_n(w) for w in _pad(seen, [21 - seen, seen - d.at('R'), top + front],
                             lo=3)],
        'The visible faces are %d on top, %d in front and %d on the right, which '
        'is %d + %d + %d = %d. The three hidden faces are their opposites, and '
        'those sum to 21 - %d.' % (top, front, d.at('R'), top, front, d.at('R'),
                                   seen, seen),
        'All six faces sum to 21, so the hidden three sum to 21 minus the visible '
        'three. Either count gets the answer.',
        'Adding a face that is turned away. From one corner exactly three faces '
        'can be seen, and no two of them are opposite.',
        ['COUNT'])


def opposite_pair_item():
    """'which pair can be opposite?' -- pairs that sum to 7 are the only ones."""
    return mcq(
        'On a standard die, which of these pairs of numbers is guaranteed to be '
        'on opposite faces?',
        '1 and 6',
        ['2 and 4', '3 and 5', '1 and 3'],
        'A standard die always has opposite faces summing to 7, so the three '
        'pairs are 1-6, 2-5 and 3-4. Only 1 and 6 is such a pair.',
        'The pairs that sum to 7 are the opposite pairs. Any other pair either '
        'shares a corner or a face.',
        'Choosing a pair that merely sums to 7 by another route: 2 and 4 sum to '
        '6, 3 and 5 sum to 8, and neither is an opposite pair.',
        ['DEDUCE'])


def a_pair_item(a, b):
    """'which of these is a pair of opposite faces?' -- a different key pair.

    Written as its own device because the correct answer must be a pair that
    really is opposite, and the wrong ones must be pairs that are not.
    """
    assert a + b == 7 and a != b, '%d and %d are not opposite' % (a, b)
    others = [(x, y) for x in range(1, 7) for y in range(x + 1, 7)
              if x + y != 7][:3]
    return mcq(
        'On a standard die, which of these pairs of numbers is guaranteed to be '
        'on opposite faces?',
        '%d and %d' % (a, b),
        ['%d and %d' % p for p in others],
        'A standard die has opposite faces summing to 7, so its three opposite '
        'pairs are 1-6, 2-5 and 3-4. Only %d and %d is one of them.'
        % (a, b),
        'Opposite pairs sum to 7. Two numbers that are not a 7-pair share either '
        'a corner or an edge, so they can both be seen at once.',
        'Picking a pair whose sum happens to be 7 in another way. The only pairs '
        'that sum to 7 are 1-6, 2-5 and 3-4, so check the numbers, not the total.',
        ['DEDUCE'])


# ==========================================================================
# painted cubes
# ==========================================================================
def cube_class_item(n, painted_faces):
    """'how many unit cubes have exactly k painted faces?'

    The wrong answers are the counts for the *other* classes plus the specific
    slips: counting the 12 edges as 12 cubes, forgetting that a face's border
    belongs to the edges, or treating the corners as ordinary face cubes. Each
    class gets its own pool, so two classes can never offer the same four
    numbers -- a shelf-level check caught exactly that when they did.
    """
    cube = M.PaintedCube(n)
    c = cube.counts()
    corners, edges, faces_, inner = c['3'], c['2'], c['1'], c['0']
    correct = c[str(painted_faces)]

    # Two counts from other classes plus one number from this class's own
    # characteristic slip. Taking *all three* other classes would make the four
    # items about one cube offer the same four numbers, and then the block could
    # be solved as a set instead of item by item.
    if painted_faces == 3:
        pool = [edges, faces_, 12]
        why = ('counted the 12 edges of the big cube instead of its 8 corners, '
               'or answered 12 because an edge sounds like a corner.')
    elif painted_faces == 2:
        pool = [corners, inner, 12 * (n - 1)]
        why = ('counted every cube on an edge including the two corners at each '
               'end, which belong to the three-face class.')
    elif painted_faces == 1:
        pool = [corners, edges, 6 * (n - 1) ** 2]
        why = ('kept the whole face at n by n, or shrank only one of the two '
               'directions instead of both.')
    else:
        pool = [faces_, edges, (n - 1) ** 3]
        why = ('took one layer off one side only, which leaves a cube of side '
               'n - 1 rather than n - 2.')

    wrongs = _pad(correct, pool)
    assert len(wrongs) == 3, 'class %d has too few distinct distractors' % painted_faces

    desc = {
        3: ('a corner of the big cube, so three of its faces were painted',
            'A corner cube sits where three painted faces meet. Every cube has '
            'exactly 8 corners, so the count is 8 however big the cube is.'),
        2: ('along an edge but not at a corner, so two of its faces were painted',
            'Each of the 12 edges carries n - 2 cubes that are not corners, so '
            'the count is 12(n - 2) = 12 x %d = %d.' % (n - 2, edges)),
        1: ('in the middle of a face but not on an edge, so one face was painted',
            'Each of the 6 faces loses its border, leaving (n - 2)^2 cubes, so '
            'the count is 6 x %d^2 = %d.' % (n - 2, faces_)),
        0: ('inside the big cube, so none of its faces was painted',
            'The unpainted cubes form a cube of side n - 2, so the count is '
            '(n - 2)^3 = %d^3 = %d.' % (n - 2, inner)),
    }
    total = n ** 3
    return mcq(
        'A cube of side %d cm is painted on all six faces and then cut into %d '
        'unit cubes. How many of the small cubes have exactly %d painted '
        'face%s?' % (n, total, painted_faces, '' if painted_faces == 1 else 's'),
        _n(correct),
        [_n(w) for w in wrongs],
        'A small cube has %d painted face%s exactly when it sits %s. %s The four '
        'classes together account for all %d small cubes, which is the check that '
        'the count is complete.'
        % (painted_faces, '' if painted_faces == 1 else 's',
           desc[painted_faces][0], desc[painted_faces][1], total),
        'Split the cube by position: corners (3 faces), edges without corners '
        '(2), face centres without edges (1), and the inside (0). The four '
        'counts must add up to n cubed, which is a free check.',
        'The count slipped by ' + why,
        ['COUNT'])


def cube_total_item(n):
    """'how many cubes were cut in all' -- n^3, with n^2 as the classic slip."""
    cube = M.PaintedCube(n)
    total = n ** 3
    return mcq(
        'A cube of side %d cm is cut into unit cubes. How many small cubes are '
        'there in all?' % n,
        _n(total),
        [_n(w) for w in _pad(total, [n * n, n ** 2 - n, total - n * n])],
        'The big cube is %d unit cubes wide, %d deep and %d high, so it holds '
        '%d x %d x %d = %d unit cubes. %d cubed is %d.'
        % (n, n, n, n, n, n, total, n, total),
        'Volume of unit cubes is the side cubed. Count the rows, then the rows of '
        'rows, then the layers.',
        'Squaring instead of cubing. n squared counts the cubes visible on one '
        'slice, not the whole block.',
        ['COUNT'])


def cube_paint_item(n):
    """'how many unit squares of paint were needed?' -- 6n^2."""
    cube = M.PaintedCube(n)
    paint = cube.surface_area()
    return mcq(
        'A cube of side %d cm is painted on all six faces. How many square '
        'centimetres of paint were used?' % n,
        _n(paint),
        [_n(w) for w in _pad(paint, [n ** 3, paint // 6, paint - 6])],
        'Each face is %d by %d, which is %d square cm. There are 6 faces, so the '
        'paint covers 6 x %d = %d square cm.'
        % (n, n, n * n, n * n, paint),
        'Surface area of a cube is 6a^2. Paint is area, so it is the square that '
        'gets counted, not the cube.',
        'Cubing the side to get paint. The cube of the side is the volume, which '
        'is how many unit cubes there are inside.',
        ['COUNT'])


def cube_none_item(n):
    """The inside count, asked as 'not one of its faces was painted'."""
    cube = M.PaintedCube(n)
    inner = cube.counts()['0']
    return mcq(
        'A cube of side %d cm is painted on the outside and cut into unit cubes. '
        'How many of the small cubes have no paint on them at all?' % n,
        _n(inner),
        [_n(w) for w in _pad(inner, [n ** 3 - cube.painted_total(),
                                     (n - 1) ** 3, inner + 8])],
        'A small cube has no paint only if it never touches the outside. Those '
        'cubes form a smaller cube of side %d, so there are %d x %d x %d = %d.'
        % (n - 2, n - 2, n - 2, n - 2, inner),
        'Strip one layer off every face: what is left has side n - 2, and its '
        'volume is the count.',
        'Answering n^3 minus the painted cubes. That subtraction is right, but '
        'only if every painted cube is counted the right number of times, and '
        'the direct count is what avoids that.',
        ['COUNT'])


# ==========================================================================
# stacked dice
# ==========================================================================
def stack_item(count, touching_pairs, on_table):
    """'n dice in a row on the table -- what is the total of the hidden faces?'"""
    hidden = 2 * touching_pairs + on_table
    total = 21 * count
    assert M.hidden_faces(count, touching_pairs, on_table) == hidden, \
        'the stack count disagrees with the model'
    assert M.visible_total([0] * count, hidden_between=touching_pairs,
                           on_table=on_table) == total - hidden, \
        'visible and hidden do not add up to the whole'
    return mcq(
        '%d standard dice are placed in a straight line on a table, each touching '
        'the next. What is the total of the dots on the faces that cannot be '
        'seen at all?' % count,
        _n(hidden),
        [_n(w) for w in _pad(hidden, [total - hidden, count, 2 * touching_pairs])],
        'Every die shows 6 faces totalling %d, so %d dice total %d. The faces that '
        'cannot be seen are the one on the table and the two that touch at each '
        'join: %d + %d = %d.'
        % (21, count, total, on_table, 2 * touching_pairs, hidden),
        'All six faces of a die sum to 21. Count the dice, multiply, then subtract '
        'exactly the faces that are covered.',
        'Counting only the table faces. Every place two dice meet hides one face '
        'of each, so a join hides two faces, not one.',
        ['COUNT'])


def hidden_pair_item(count, touching_pairs):
    """'how many faces are hidden at the joins alone?'"""
    hidden = 2 * touching_pairs
    return mcq(
        '%d standard dice are glued in a straight line, each touching the next. '
        'How many faces of the dice are hidden by the joins alone?' % count,
        _n(hidden),
        [_n(w) for w in _pad(hidden, [touching_pairs, hidden + 2, hidden - 1])],
        'A straight line of %d dice has %d joins between neighbours. At each join '
        'one face of each die is covered, so %d x 2 = %d faces disappear.'
        % (count, touching_pairs, touching_pairs, hidden),
        'A line of n dice has n - 1 joins, and each join costs two faces.',
        'Counting faces instead of joins. Each join hides two faces -- one on '
        'each side of it.',
        ['COUNT'])

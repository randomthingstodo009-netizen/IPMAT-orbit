"""Question devices for the Matrix / Attribute Assignment shelf.

Two kinds of set live here, because the papers print both:

Attribute assignment
    Five questions on one clue passage, each asking for one position in the
    grid: who is the doctor, where does Chetan live, which pair belongs
    together. The passage is the clue list the solver derived, and every key is
    a lookup in the one grid those clues allow -- so the passage and the answers
    cannot drift apart.

Number grid
    A table of numbers with one cell blank, and the row and column totals
    printed. The blank is fixed by its row, and the column total is a free check
    that the printed numbers are consistent.

Distractors come from the grid itself: the people who are *not* the answer, the
cities that belong to somebody else. A wrong option is therefore always a real
value in the puzzle, which is what makes it tempting.
"""

import grid_model as G


def _salt():
    """A counter mixed into every rotation key.

    Two questions in one passage can legitimately share a set of options -- "who
    is the teacher" and "who is from Delhi" both offer the same four people --
    and they must not also put the key in the same place, or the pair can be
    answered by noticing the repeat. A counter is used as well as the prompt, so
    consecutive questions with the same cast do not land on the same rotation.
    """
    _salt.n += 1
    return _salt.n


_salt.n = 0


def mcq(prompt, correct, wrongs, explanation, shortcut, trap, tags):
    opts = []
    for o in [correct] + list(wrongs):
        if o not in opts:
            opts.append(o)
    assert len(opts) == 4, 'need 4 distinct options, got %r for %r' % (opts, prompt)
    k = (sum(ord(c) * (i + 1) for i, c in enumerate(prompt)) + 7 * _salt()) % 4
    if k:
        opts = opts[k:] + opts[:k]
    return {'qtype': 'mcq', 'prompt': prompt, 'options': opts,
            'answer': opts.index(correct), 'explanation': explanation,
            'shortcut': shortcut, 'trap': trap, 'tags': tags}


def _plausible(correct, cands, need=3):
    """Three wrong numbers a reader might actually produce.

    A slip is plausible when it is the right order of magnitude for this table --
    a distractor like 82 beside a table of single digits is ruled out by one look
    and teaches nothing. Candidates outside a factor of two of the answer are
    dropped, and the rest are topped up with near misses of the answer itself.
    """
    lo, hi = max(0, correct // 2), max(correct * 2, correct + 2)
    out = []
    for c in cands:
        if c != correct and lo <= c <= hi and c not in out:
            out.append(c)
    step = 1
    while len(out) < need:
        for c in (correct - step, correct + step):
            if c != correct and c >= 0 and c not in out:
                out.append(c)
            if len(out) == need:
                break
        step += 1
    return out[:need]


def _others(values, correct):
    out = [v for v in values if v != correct]
    assert len(out) >= 3, 'need three wrong values'
    return out[:3]


# ==========================================================================
# attribute assignment
# ==========================================================================
def who_is_item(puzzle, cat, value):
    """'Who is the doctor?'"""
    correct = puzzle.of(cat, value)
    wrongs = _others(puzzle.names, correct)
    if cat == 'Profession':
        prompt = 'Which person follows the profession of %s?' % value
        opening = 'The clues place %s with %s.' % (value, correct)
    else:
        prompt = 'Which person comes from %s?' % value
        opening = 'The clues place the person from %s as %s.' % (value, correct)
    return mcq(
        prompt, correct, wrongs,
        opening + ' Working the grid through: %s. Every other name is already '
        'fixed to a different value, so no other answer survives the clues.'
        % _grid_note(puzzle, cat, value, correct),
        'Read the clues that name a person directly first, then follow the '
        'one-to-one matching: once a value is placed, it is out of everyone '
        'else\'s row and column.',
        'Stopping at the first name the clues mention. The clues usually fix one '
        'person completely and reach the others only through what is left over.',
        ['DEDUCE'])


def where_item(puzzle, name):
    """'Where does Chetan come from?'"""
    correct = puzzle.what(name, 'City')
    wrongs = _others(puzzle.values['City'], correct)
    return mcq(
        'Where does %s come from?' % name, correct, wrongs,
        '%s comes from %s. With that fixed, the other three cities go to the '
        'other three people, because each city is used once.'
        % (name, correct),
        'Fill the row you are sure of, then cross out what it takes away from the '
        'other rows and columns.',
        'Giving the same city to two people. Each city belongs to exactly one '
        'person, and that is what makes the grid solvable at all.',
        ['DEDUCE'])


def profession_item(puzzle, name):
    """'What does Devika do?'"""
    correct = puzzle.what(name, 'Profession')
    wrongs = _others(puzzle.values['Profession'], correct)
    return mcq(
        'What is %s\'s profession?' % name, correct, wrongs,
        '%s is the %s. The remaining professions belong to the remaining '
        'people, so this one placement decides three others.'
        % (name, correct),
        'Use one placement twice: it fixes the person and also removes that '
        'profession from every other row.',
        'Reading a "does not come from" clue as a "does not do" clue. The two '
        'categories are independent until a clue links them.',
        ['DEDUCE'])


def pair_item(puzzle, name):
    """'Which city and profession belong to Chetan?'"""
    city, prof = puzzle.partner(name)
    correct = '%s and %s' % (city, prof)
    wrong = []
    for i, other_city in enumerate(_others(puzzle.values['City'], city)):
        other_prof = [p for p in puzzle.values['Profession'] if p != prof][i]
        wrong.append('%s and %s' % (other_city, other_prof))
    return mcq(
        'Which city and profession belong together for %s?' % name,
        correct, wrong,
        '%s comes from %s and is the %s, so the pair is %s and %s. The wrong '
        'options each join a real city to a real profession, but not the two '
        'that the grid puts in the same row.'
        % (name, city, prof, city, prof),
        'Complete one row of the grid, then read the answer straight off it. '
        'Do not try to answer this before the grid is finished.',
        'Choosing a pair that is true of two different people. Both halves are '
        'real values; the question is whether they are in the same row.',
        ['DEDUCE'])


def _grid_note(puzzle, cat, value, correct):
    """A short account of how the answer is reached, naming real clues."""
    city, prof = puzzle.partner(correct)
    if cat == 'Profession':
        return '%s is the %s and comes from %s' % (correct, value, city)
    return '%s is the person from %s, and is the %s' % (correct, value, prof)


# ==========================================================================
# the numeric matrix
# ==========================================================================
def matrix_blank_item(grid, i, j):
    """'What belongs in the blank cell?' -- read off the row it sits in."""
    correct = grid.rows[i][j]
    visible = sum(grid.rows[i]) - correct
    # the three slips that actually happen: add the visible cells instead of
    # subtracting them, take the row total itself, and forget one cell of the row
    wrongs = _plausible(correct, [visible, grid.row_total(i),
                                  visible - grid.rows[i][0],
                                  correct + grid.rows[i][0]])
    return mcq(
        'Each row of the table adds up to the total printed at its right, and '
        'each column adds up to the total printed below it. What number belongs '
        'in the cell marked ?\n\n%s' % grid.printout(i, j),
        str(correct), [str(w) for w in wrongs],
        'The row has a total of %d. The other cells in that row add up to %d, so '
        'the blank is %d - %d = %d. The column total checks it: column %d already '
        'holds %s, which leaves the same number.'
        % (grid.row_total(i), grid.row_total(i) - correct,
           grid.row_total(i), grid.row_total(i) - correct, correct,
           j + 1, ', '.join(str(grid.rows[r][j]) for r in range(grid.n)
                            if r != i)),
        'Subtract the visible cells from the row total. The column total is a '
        'second, independent check -- if the two disagree, re-read the table.',
        'Adding up the column when the row is the shorter sum, or forgetting '
        'that the totals include the blank cell you are looking for.',
        ['COUNT'])


def matrix_row_item(grid, i):
    """The row total has worn off the table -- recover it.

    The number is not printed anywhere, so it has to come either from adding the
    row or from the grand total at the corner minus the other rows. Asking for a
    total that is printed beside the table would be a copy, not a question.
    """
    correct = grid.row_total(i)
    grand = sum(grid.row_total(r) for r in range(grid.n))
    wrongs = _plausible(correct, [grand - correct, correct + grid.rows[i][0],
                                  correct - grid.rows[i][-1],
                                  sum(grid.rows[i][1:])])
    return mcq(
        'In this table each row adds up to the total printed against it, and the '
        'corner shows the grand total. The total for row %d has worn off. What '
        'was it?\n\n%s' % (i + 1, grid.printout(hide_row=i)),
        str(correct), [str(w) for w in wrongs],
        'Row %d holds %s, which add up to %d. The grand total of %d minus the '
        'other three rows gives the same %d, so the two readings agree.'
        % (i + 1, ', '.join(str(v) for v in grid.rows[i]), correct,
           grand, correct),
        'Add the row straight across, or take the grand total and subtract the '
        'three rows you know. Whichever needs less work.',
        'Including the total itself in the sum. The total is the result of '
        'adding the cells, not one of the things added.',
        ['COUNT'])


def matrix_cross_item(grid, i, j):
    """'Which number sits at row i, column j?' -- a read-off, on purpose.

    Not every question can be a derivation; the papers include a plain lookup so
    that a candidate who has built the table is paid for it.
    """
    correct = grid.rows[i][j]
    wrongs = _plausible(correct, [grid.rows[i][(j + 1) % grid.n],
                                  grid.rows[(i + 1) % grid.n][j],
                                  grid.row_total(i) - correct,
                                  grid.rows[i][(j - 1) % grid.n]])
    return mcq(
        'In the table below, which number is in row %d, column %d?\n\n%s'
        % (i + 1, j + 1, grid.printout()),
        str(correct), [str(w) for w in wrongs],
        'Row %d, column %d holds %d. The cell to its right holds %d and the cell '
        'below holds %d, which are the mix-ups the wrong options offer.'
        % (i + 1, j + 1, correct, grid.rows[i][(j + 1) % grid.n],
           grid.rows[(i + 1) % grid.n][j]),
        'Count rows down from the top and columns across from the left, and read '
        'the totals last.',
        'Counting from zero, or counting the total column as a data column. The '
        'totals sit outside the grid.',
        ['COUNT'])


def matrix_col_item(grid, j):
    """'What is the total of the column, given the row totals?'"""
    correct = grid.col_total(j)
    grand = sum(grid.row_total(i) for i in range(grid.n))
    wrongs = _plausible(correct, [grand - correct, correct + grid.rows[0][j],
                                  correct - grid.rows[-1][j],
                                  sum(grid.rows[r][j] for r in range(1, grid.n))])
    return mcq(
        'The table gives row totals at the right, and the corner shows the grand '
        'total. The total for column %d has worn off. What was it?\n\n%s'
        % (j + 1, grid.printout(hide_col=j)),
        str(correct), [str(w) for w in wrongs],
        'Column %d holds %s, which add up to %d. The grand total of %d minus '
        'the other columns leaves the same %d.'
        % (j + 1, ', '.join(str(grid.rows[r][j]) for r in range(grid.n)), correct,
           grand, correct),
        'A column total can be found two ways: add the column, or take the grand '
        'total minus the other columns. Use the one that needs less arithmetic.',
        'Adding the row total instead of the column entries. Rows run across, '
        'columns run down.',
        ['COUNT'])


# ==========================================================================
# a whole passage
# ==========================================================================
def assignment_block(puzzle, paper_tag):
    """Five questions on one clue passage.

    Never two "who is X" questions in the *same* category: they would offer the
    same four names with the key in the same place, and a candidate could answer
    the pair by spotting the repeat instead of solving the passage. The two who-
    questions here are one about a city and one about a profession, so their
    option sets differ.
    """
    city, prof = puzzle.partner(puzzle.names[-1])
    items = [
        who_is_item(puzzle, 'Profession', prof),
        where_item(puzzle, puzzle.names[0]),
        profession_item(puzzle, puzzle.names[1]),
        pair_item(puzzle, puzzle.names[-1]),
        who_is_item(puzzle, 'City', puzzle.what(puzzle.names[0], 'City')),
    ]
    seen, out = set(), []
    for q in items:
        assert q['prompt'] not in seen, 'a passage repeats a prompt'
        seen.add(q['prompt'])
        q['tags'] = q['tags'] + [paper_tag]
        out.append(q)
    return out

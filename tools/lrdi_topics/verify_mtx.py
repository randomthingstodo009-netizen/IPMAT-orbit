"""Independent re-derivation of every Matrix / Attribute Assignment key.

Two different jobs, because this shelf asks two different kinds of question.

Clue passages
    The verifier parses the printed passage back into facts -- names, cities,
    professions and each clue sentence -- and then *solves the puzzle from those
    sentences alone*, by trying every grid. The key is right only if exactly one
    grid survives and that grid gives the answer. Nothing is imported from
    `grid_model`, so a passage whose clues do not pin the grid down fails here
    even if the generator believed otherwise.

Number grids
    The table is read out of the prompt text, not from the grid object: the
    cells, the printed totals, and which entry is the question mark. The blank is
    then recomputed from the printed row total, and the column total is used as
    an independent second opinion.

    python3 tools/lrdi_topics/verify_mtx.py
"""

import itertools
import re
import sys

# ==========================================================================
# solving a passage, from its sentences
# ==========================================================================
def parse_passage(passage):
    """(names, cities, professions, clues) read out of the printed text."""
    first = passage.split('\n', 1)[0]
    m = re.match(r'(?:Two|Three|Four|Five) people \u2014 (.+?) \u2014 each live in a '
                 r'different one of (.+?), and each follow a different one of '
                 r'(.+?)\.', first)
    assert m, 'the first line of the passage is not in the expected form: %r' % first[:80]
    names = [n.strip() for n in m.group(1).replace(' and ', ', ').split(',')]
    cities = [c.strip() for c in m.group(2).replace(' and ', ', ').split(',')]
    profs = [p.strip() for p in m.group(3).replace(' and ', ', ').split(',')]
    assert len(names) == len(cities) == len(profs), 'the cast is not one-to-one'
    assert len(set(names)) == len(names), names
    assert len(set(cities)) == len(cities), cities
    assert len(set(profs)) == len(profs), profs

    clues = []
    for line in passage.split('\n')[1:]:
        line = line.strip()
        if not line:
            continue
        clues.append(parse_clue(line, names, cities, profs))
    assert clues, 'a passage with no clues cannot determine anything'
    return names, cities, profs, clues


def parse_clue(line, names, cities, profs):
    """One sentence as a function from a grid to True/False.

    Every shape the devices emit is handled, and anything else raises -- an
    unparsed clue would silently weaken the puzzle, which is the failure mode
    this whole file exists to prevent.
    """
    m = re.match(r'The (\w+) comes from (\w+)\.$', line)
    if m and m.group(1) in profs and m.group(2) in cities:
        p, c = m.group(1), m.group(2)
        return lambda sol: _who(sol, 'Profession', p) == _who(sol, 'City', c)

    m = re.match(r'The (\w+) does not come from (\w+)\.$', line)
    if m and m.group(1) in profs and m.group(2) in cities:
        p, c = m.group(1), m.group(2)
        return lambda sol: _who(sol, 'Profession', p) != _who(sol, 'City', c)

    m = re.match(r'(\w+) comes from (?:either )?(\w+) or (\w+)\.$', line)
    if m and m.group(1) in names:
        n, a, b = m.group(1), m.group(2), m.group(3)
        assert a in cities and b in cities, line
        return lambda sol: sol['City'][n] in (a, b)

    m = re.match(r'(\w+) is (?:either )?the (\w+) or the (\w+)\.$', line)
    if m and m.group(1) in names:
        n, a, b = m.group(1), m.group(2), m.group(3)
        assert a in profs and b in profs, line
        return lambda sol: sol['Profession'][n] in (a, b)

    m = re.match(r'(\w+) is (?:either )?the (\w+)\.$', line)
    if m and m.group(1) in names and m.group(2) in profs:
        n, p = m.group(1), m.group(2)
        return lambda sol: sol['Profession'][n] == p

    m = re.match(r'(\w+) comes from (\w+)\.$', line)
    if m and m.group(1) in names and m.group(2) in cities:
        n, c = m.group(1), m.group(2)
        return lambda sol: sol['City'][n] == c

    m = re.match(r'(\w+) is not the (\w+)\.$', line)
    if m and m.group(1) in names and m.group(2) in profs:
        n, p = m.group(1), m.group(2)
        return lambda sol: sol['Profession'][n] != p

    m = re.match(r'(\w+) does not come from (\w+)\.$', line)
    if m and m.group(1) in names and m.group(2) in cities:
        n, c = m.group(1), m.group(2)
        return lambda sol: sol['City'][n] != c

    raise AssertionError('unrecognised clue: %r' % line)


def _who(sol, cat, value):
    who = [n for n, v in sol[cat].items() if v == value]
    assert len(who) == 1, 'a value belongs to exactly one person'
    return who[0]


def solve_passage(names, cities, profs, clues):
    """Every grid the clues allow, by trying them all."""
    out = []
    for pc in itertools.permutations(cities):
        gc = dict(zip(names, pc))
        for pp in itertools.permutations(profs):
            sol = {'City': gc, 'Profession': dict(zip(names, pp))}
            if all(c(sol) for c in clues):
                out.append(sol)
    return out


# ==========================================================================
# reading a number grid out of its printed form
# ==========================================================================
def read_table(prompt):
    """A robust reading of the printed table: cells, row totals, col totals.

    The printed table has a fixed shape -- data rows ending in '| total', then a
    ruled line, then a row of column totals ending in '| grand'. Splitting on the
    '|' is less brittle than pattern-matching the spacing.
    """
    body = prompt.split('\n\n', 1)[1]
    rows, col_row = [], None
    for line in body.split('\n'):
        s = line.strip()
        if not s or set(s) <= {'-', '+'}:
            continue
        left, _, right = s.rpartition('|')
        vals = [None if v == '?' else int(v) for v in left.split()]
        total = None if right.strip() == '?' else int(right.strip())
        rows.append((vals, total))
    assert rows, 'no table in the prompt'
    # the last row is the column totals: it carries the grand total on its right
    col_vals, grand = rows[-1]
    data, row_totals = rows[:-1], [t for _, t in rows[:-1]]
    n = len(data)
    assert all(len(v) == n for v, _ in data), 'the table is not square'
    assert len(col_vals) == n, 'the column totals do not line up'
    return ([v for v, _ in data], row_totals, col_vals, grand)


def check_table(prompt):
    """Recompute whatever the question asks for, from the printed table."""
    cells, row_totals, col_totals, grand = read_table(prompt)

    # a consistency check on the printed numbers themselves, where both are shown
    n = len(cells)
    for r in range(n):
        if row_totals[r] is not None:
            real = [c for c in cells[r] if c is not None]
            if len(real) == n:
                assert sum(cells[r]) == row_totals[r], \
                    'row %d prints cells adding to %d but a total of %d' % (
                        r + 1, sum(cells[r]), row_totals[r])
    shown = [(c, col_totals[c]) for c in range(n) if col_totals[c] is not None]
    for c, total in shown:
        column = [cells[r][c] for r in range(n)]
        if all(v is not None for v in column):
            assert sum(column) == total, \
                'column %d prints a total of %d but its cells add to %d' % (
                    c + 1, total, sum(column))

    m = re.search(r'row (\d+), column (\d+)\?', prompt)
    if m:
        r, c = int(m.group(1)) - 1, int(m.group(2)) - 1
        return str(cells[r][c])

    m = re.search(r'total for row (\d+) has worn off', prompt)
    if m:
        r = int(m.group(1)) - 1
        assert row_totals[r] is None, 'the row total is printed, so this is a copy'
        known = [cells[r][c] for c in range(n)]
        assert all(v is not None for v in known), 'a row with a blank is not a total question'
        derived = sum(known)
        if grand is not None:
            others = sum(t for t in row_totals if t is not None)
            assert grand - others == derived, 'the grand total disagrees'
        return str(derived)

    m = re.search(r'total for column (\d+) has worn off', prompt)
    if m:
        c = int(m.group(1)) - 1
        assert col_totals[c] is None, 'the column total is printed'
        column = [cells[r][c] for r in range(n)]
        assert all(v is not None for v in column), 'a blank column cell is not a total question'
        derived = sum(column)
        if grand is not None:
            others = sum(t for t in col_totals if t is not None)
            assert grand - others == derived, 'the grand total disagrees'
        return str(derived)

    m = re.search(r'cell marked \?', prompt)
    if m:
        for r in range(n):
            for c in range(n):
                if cells[r][c] is None:
                    real = [cells[r][x] for x in range(n) if x != c]
                    assert all(v is not None for v in real), 'two blanks in one row'
                    derived = row_totals[r] - sum(real)
                    col = [cells[x][c] for x in range(n) if x != r]
                    assert all(v is not None for v in col), 'two blanks in one column'
                    alt = col_totals[c] - sum(col)
                    assert alt == derived, \
                        'the row gives %d and the column gives %d' % (derived, alt)
                    return str(derived)
        raise AssertionError('the question mentions a blank cell but none is printed')
    raise AssertionError('unrecognised table question: %r' % prompt[:90])


# ==========================================================================
def answer_of(prompt, passage, key):
    """The independently derived answer to one question."""
    if passage:
        names, cities, profs, clues = parse_passage(passage)
        sols = solve_passage(names, cities, profs, clues)
        assert len(sols) == 1, \
            'the clues leave %d grids, so the question has %d answers' % (
                len(sols), len(sols))
        sol = sols[0]

        m = re.search(r'profession of (\w+)\?', prompt)
        if m:
            return _who(sol, 'Profession', m.group(1))
        m = re.search(r'Which person comes from (\w+)\?', prompt)
        if m:
            return _who(sol, 'City', m.group(1))
        m = re.search(r'Where does (\w+) come from\?', prompt)
        if m:
            return sol['City'][m.group(1)]
        m = re.search(r"What is (\w+)'s profession\?", prompt)
        if m:
            return sol['Profession'][m.group(1)]
        m = re.search(r'belong together for (\w+)\?', prompt)
        if m:
            n = m.group(1)
            return '%s and %s' % (sol['City'][n], sol['Profession'][n])
        raise AssertionError('unrecognised passage question: %r' % prompt[:90])

    return check_table(prompt)


def check_items(items):
    bad, handled = [], 0
    for q in items:
        handled += 1
        key = q['options'][q['answer']]
        try:
            want = answer_of(q['prompt'], q.get('passage'), key)
        except AssertionError as e:
            bad.append((q['prompt'][:80], key, 'unverifiable: %s' % e))
            continue
        if key != want:
            bad.append((q['prompt'][:80], key, want))
        # a passage answer must be one of the printed values, and a table answer
        # a number -- catching a device that mixes the two up
        if q.get('passage'):
            assert re.match(r'^([A-Z][a-z]+|[a-z]+)( and [a-z]+)?$', key), key
    return handled, bad


if __name__ == '__main__':
    sys.path.insert(0, __file__.rsplit('/', 1)[0])
    import mtx_sets

    items = []
    for p in mtx_sets.PAPERS:
        for block in p['blocks']:
            passage = block[2] if len(block) > 2 else None
            for q in block[1]:
                q = dict(q)
                q['passage'] = passage
                items.append(q)

    handled, bad = check_items(items)
    if handled != len(items):
        print('FAIL: %d of %d items were not recognised'
              % (len(items) - handled, len(items)))
        sys.exit(1)
    print('checked %d matrix/attribute items, %d disagreements'
          % (len(items), len(bad)))
    for prompt, key, want in bad:
        print(' !!', prompt)
        print('    key:', key, '| independent:', want)
    sys.exit(1 if bad else 0)

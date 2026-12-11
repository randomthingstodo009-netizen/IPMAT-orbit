"""Attribute assignment: n people, n values in each of two categories, and clues.

The answer to every question on this shelf is a position in one grid. The grid
is never written down: it is the *only* grid the clues allow, which the model
proves by enumerating every possible grid and counting how many survive the
clues. A puzzle with two surviving grids is refused at build time, because a
question about it would have two defensible answers.

That refusal is the whole point of doing it this way. Clue sets are easy to
write so that they *look* tight and are not; counting the survivors is the only
way to know.

Also here: `NumberGrid`, the numeric matrix -- an arithmetic table with one cell
blanked out, where the missing cell is fixed by its row and column.
"""

import itertools

_GRID_CACHE = {}


# ==========================================================================
# clues
# ==========================================================================
class Clue:
    """One statement, with the test that decides whether a grid obeys it.

    A clue can also be reduced to a bitmask over a list of grids: bit i is set
    when the clue holds of grid i. Uniqueness of a puzzle is then the AND of its
    clues' masks having exactly one bit set, which turns "is this clue set tight
    enough" from a 576-grid search into one big-integer operation. That is what
    makes searching for a smallest clue set practical, and searching for it is
    what stops a clue set being hand-picked and hoped over.
    """

    def holds(self, sol):
        raise NotImplementedError

    def text(self):
        raise NotImplementedError

    def mask(self, grids):
        m = 0
        for i, g in enumerate(grids):
            if self.holds(g):
                m |= 1 << i
        return m


class Is(Clue):
    """'Asha is the doctor.'"""

    def __init__(self, name, cat, value):
        self.name, self.cat, self.value = name, cat, value

    def holds(self, sol):
        return sol[self.cat][self.name] == self.value

    def text(self):
        if self.cat == 'Profession':
            return '%s is the %s.' % (self.name, self.value)
        return '%s comes from %s.' % (self.name, self.value)


class IsNot(Clue):
    """'Asha is not the doctor.'"""

    def __init__(self, name, cat, value):
        self.name, self.cat, self.value = name, cat, value

    def holds(self, sol):
        return sol[self.cat][self.name] != self.value

    def text(self):
        if self.cat == 'Profession':
            return '%s is not the %s.' % (self.name, self.value)
        return '%s does not come from %s.' % (self.name, self.value)


class Link(Clue):
    """'The doctor comes from Delhi.' -- two categories tied together."""

    def __init__(self, cat1, val1, cat2, val2):
        self.cat1, self.val1, self.cat2, self.val2 = cat1, val1, cat2, val2

    def holds(self, sol):
        a = [n for n, v in sol[self.cat1].items() if v == self.val1]
        b = [n for n, v in sol[self.cat2].items() if v == self.val2]
        assert len(a) == 1 and len(b) == 1, 'a value must belong to one person'
        return a[0] == b[0]

    def text(self):
        if self.cat1 == 'Profession':
            return 'The %s comes from %s.' % (self.val1, self.val2)
        return 'The person from %s is the %s.' % (self.val1, self.val2)


class Unlink(Clue):
    """'The doctor does not come from Delhi.'"""

    def __init__(self, cat1, val1, cat2, val2):
        self.cat1, self.val1, self.cat2, self.val2 = cat1, val1, cat2, val2

    def holds(self, sol):
        return not Link(self.cat1, self.val1, self.cat2, self.val2).holds(sol)

    def text(self):
        if self.cat1 == 'Profession':
            return 'The %s does not come from %s.' % (self.val1, self.val2)
        return 'The person from %s is not the %s.' % (self.val1, self.val2)


class Either(Clue):
    """'Asha is either the doctor or the engineer.' -- a real disjunction."""

    def __init__(self, name, cat, values):
        self.name, self.cat, self.values = name, cat, list(values)
        assert len(self.values) >= 2, 'either needs two options'

    def holds(self, sol):
        return sol[self.cat][self.name] in self.values

    def text(self):
        vals = self.values
        if self.cat == 'Profession':
            return '%s is either the %s or the %s.' % (
                self.name, vals[0], vals[1])
        return '%s comes from either %s or %s.' % (self.name, vals[0], vals[1])


# ==========================================================================
# a puzzle
# ==========================================================================
class Puzzle:
    """Names, categories, clues -- and the one grid the clues allow."""

    CATS = ('City', 'Profession')

    def __init__(self, names, cities, professions, clues):
        n = len(names)
        assert len(cities) == n and len(professions) == n, \
            'every category needs one value per person'
        assert len(set(names)) == n and len(set(cities)) == n \
            and len(set(professions)) == n, 'values must be distinct'
        self.names = list(names)
        self.values = {'City': list(cities), 'Profession': list(professions)}
        self.clues = list(clues)

    # ------------------------------------------------------------------
    def grids(self):
        """Every legal grid -- each category a bijection onto its values.

        The search is over permutations, so nothing an actual grid could not be
        is ever considered. Cached per (names, values) because every clue set
        about one cast of people looks at the same set of grids.
        """
        key = (tuple(self.names), tuple(self.values['City']),
               tuple(self.values['Profession']))
        if key not in _GRID_CACHE:
            out = []
            for pc in itertools.permutations(self.values['City']):
                gc = dict(zip(self.names, pc))
                for pp in itertools.permutations(self.values['Profession']):
                    out.append({'City': gc,
                                'Profession': dict(zip(self.names, pp))})
            _GRID_CACHE[key] = out
        return _GRID_CACHE[key]

    def survivors(self, limit=None):
        """Every grid the clues allow."""
        grids = self.grids()
        keep = (1 << len(grids)) - 1
        for cl in self.clues:
            keep &= cl.mask(grids)
            if keep == 0:
                return []
        out = [g for i, g in enumerate(grids) if keep >> i & 1]
        if limit:
            return out[:limit]
        return out

    def solution(self):
        """The one grid, refusing to guess if the clues leave a choice."""
        found = self.survivors(limit=1)
        assert len(found) == 1, \
            'the clues allow more than one grid: %r' % (self.clues,)
        return found[0]

    # ------------------------------------------------------------------
    def of(self, cat, value):
        """The name holding `value` in `cat`."""
        sol = self.solution()
        who = [n for n, v in sol[cat].items() if v == value]
        assert len(who) == 1, '%r is not a value in %s' % (value, cat)
        return who[0]

    def what(self, name, cat):
        return self.solution()[cat][name]

    def partner(self, name):
        """The (city, profession) pair belonging to `name`."""
        sol = self.solution()
        return sol['City'][name], sol['Profession'][name]

    def passage(self):
        n = len(self.names)
        words = {2: 'Two', 3: 'Three', 4: 'Four', 5: 'Five'}
        head = '%s people \u2014 %s \u2014 each live in a different one of %s, ' \
               'and each follow a different one of %s.' % (
                   words[n], ', '.join(self.names[:-1]) + ' and ' + self.names[-1],
                   self._join(self.values['City']),
                   self._join(self.values['Profession']))
        return head + '\n' + '\n'.join(cl.text() for cl in self.clues)

    @staticmethod
    def _join(items):
        return ', '.join(items[:-1]) + ' and ' + items[-1]


# ==========================================================================
# the numeric matrix
# ==========================================================================
class NumberGrid:
    """An n x n table of numbers with one cell blanked.

    The blank is fixed by its row: the row total is given, the other cells are
    printed, so the missing value is the total minus what is visible. The column
    total is given too, which is a free check on the arithmetic.
    """

    def __init__(self, rows):
        n = len(rows)
        assert all(len(r) == n for r in rows), 'the grid must be square'
        assert all(isinstance(v, int) and v >= 0 for r in rows for v in r)
        self.rows = [list(r) for r in rows]
        self.n = n

    def row_total(self, i):
        return sum(self.rows[i])

    def col_total(self, j):
        return sum(self.rows[i][j] for i in range(self.n))

    def blank_at(self, i, j):
        """The value hidden at (i, j), derived from the row it belongs to."""
        row = self.rows[i]
        assert 0 <= i < self.n and 0 <= j < self.n
        visible = sum(row) - row[j]
        return self.row_total(i) - visible

    def printout(self, i=None, j=None, hide_row=None, hide_col=None):
        """The grid as printed, with the parts a question withholds taken out.

        (i, j) blanks one cell; hide_row / hide_col blank a printed total. Asking
        for a total that is printed beside the table would be asking the reader
        to copy a number, so those questions withhold exactly the total they ask
        for and leave the reader to get it from the other direction.
        """
        blank = None if i is None or j is None else (i, j)
        lines = []
        for r in range(self.n):
            cells = ['? ' if (r, c) == blank else '%-3d' % self.rows[r][c]
                     for c in range(self.n)]
            total = '  ?' if r == hide_row else '  %d' % self.row_total(r)
            lines.append('  ' + '  '.join(cells) + '   |' + total)
        lines.append('  ' + '-' * (self.n * 5) + '+')
        foot = ['  ?' if c == hide_col else '  %-3d' % self.col_total(c)
                for c in range(self.n)]
        lines.append('  ' + '   '.join(foot) + '   |  %d'
                     % sum(self.row_total(r) for r in range(self.n)))
        return '\n'.join(lines)


# ==========================================================================
# choosing clues, rather than writing them
# ==========================================================================
def candidate_clues(target, names, cities, professions):
    """Every true statement we are willing to print, for a given target grid.

    Only statements that are *true* of the target are offered, so no clue can
    exclude the answer. The list deliberately mixes kinds -- links between the
    two categories, exclusions, and either/or -- because a puzzle built only from
    "X is the Y" is not a puzzle.
    """
    out = []

    def add(c):
        if all(c.text() != o.text() for o in out):
            out.append(c)

    for n in names:
        city, prof = target['City'][n], target['Profession'][n]
        add(Link('Profession', prof, 'City', city))
        for c in cities:
            if c != city:
                add(IsNot(n, 'City', c))
                add(Unlink('Profession', prof, 'City', c))
        for q in professions:
            if q != prof:
                add(IsNot(n, 'Profession', q))
        # An either/or is true of the target only if one branch *is* the target
        # value: "either the value or something else". Building it from the two
        # values that are not the answer makes the statement false, which is how
        # the first version of this list managed to rule out its own grid.
        for other in cities:
            if other != city:
                add(Either(n, 'City', [city, other]))
        for other in professions:
            if other != prof:
                add(Either(n, 'Profession', [prof, other]))
    return out


def solve_clues(target, names, cities, professions):
    """A tight clue set for this grid, derived rather than written.

    Every statement is a bitmask over the 576 legal grids. Since only statements
    that are true of the target are offered, each mask contains the target's bit;
    striking that bit out leaves the "alternatives" each clue rules out. A clue
    set is *tight* -- leaves exactly one grid -- when the AND of its masks has
    nothing left but the target. That is an exact test, not a heuristic one.

    Clues are added two at a time, choosing the pair that removes the most
    remaining alternatives. Pairs, not singles: one clue usually leaves a large
    block behind while two together cut across it, and a single-clue greedy walk
    stalls with alternatives no remaining statement can separate.
    """
    probe = Puzzle(names, cities, professions, [])
    grids = probe.grids()
    target_bit = 1 << [i for i, g in enumerate(grids)
                       if g['City'] == target['City']
                      and g['Profession'] == target['Profession']][0]

    cands = candidate_clues(target, names, cities, professions)
    masks = [c.mask(grids) for c in cands]
    assert all(m & target_bit for m in masks), \
        'a candidate clue excludes the grid it was built from'

    left = ((1 << len(grids)) - 1) ^ target_bit     # every grid but the target

    chosen = []
    while left:
        used = set(chosen)
        best = None
        for i in range(len(cands)):
            if i in used:
                continue
            a = left & masks[i]
            if a == 0:
                best = ((0, -1), (i,))
                break
            for j in range(i + 1, len(cands)):
                if j in used:
                    continue
                b = a & masks[j]
                score = (bin(b).count('1'), j)
                if best is None or score < best[0]:
                    best = (score, (i, j))
                if b == 0:
                    break
            if best and best[0][0] == 0:
                break
        assert best is not None, 'the clue list cannot separate this grid'
        pick = best[1]
        chosen.extend(pick)
        assert len(chosen) <= 8, 'no tight clue set of 8 statements or fewer'
        for i in pick:
            left &= masks[i]

    found = [cands[i] for i in chosen]
    assert len(set(c.text() for c in found)) == len(found), 'a clue repeats'

    # Drop any clue the others already imply: a statement that adds nothing is
    # reading the candidate does not need to do, and it hides how tight the
    # puzzle really is. Removing them cannot loosen the set, because a clue is
    # only dropped when what remains still pins the grid down.
    changed = True
    while changed:
        changed = False
        for i in range(len(found)):
            rest = found[:i] + found[i + 1:]
            if len(Puzzle(names, cities, professions, rest).survivors()) == 1:
                found = rest
                changed = True
                break
    # the mask test says one grid survives; count the survivors again by
    # filtering the grids one at a time, which is the reading a candidate does
    still = Puzzle(names, cities, professions, found).survivors()
    assert len(still) == 1, 'the chosen clues leave %d grids' % len(still)
    assert still[0]['City'] == target['City'], 'the clues pin down the wrong grid'
    return found

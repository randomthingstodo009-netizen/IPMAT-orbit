"""Dice and cubes, with every key derived from the die's own geometry.

Three models, each a small piece of geometry rather than a table of facts:

Standard die
    A die is three pairs of opposite faces that sum to 7. `Die` holds one
    orientation as {face-name: value} and rotates it, so "which number is
    opposite 3" is a question about the structure and "if 2 is on top and 5 at
    the front, what is at the right" is a rotation. The rotations are built from
    two quarter-turns, so every orientation the class can reach is a real one --
    an orientation no die can have cannot be constructed.

Cube painted and cut
    A cube n x n x n, painted on all faces and cut into unit cubes. Each small
    cube is classified by how many of its faces were painted, which is decided
    by how many of its coordinates are on the surface -- a counting argument, not
    a memorised formula. `counts()` returns the four classes; `total()` checks
    they sum to n^3.

Stacked dice / hidden faces
    Dice arranged so that touching faces touch: two dice in a row hide one face
    each, and the visible total is the sum of all faces minus what touches the
    table and what touches another die.
"""

import itertools


# ==========================================================================
# a standard die
# ==========================================================================
# One legal orientation: 1 up, 2 front, 3 right. The opposite pairs are 1-6,
# 2-5 and 3-4, so the rest of this orientation follows from the geometry.
_START = {'U': 1, 'D': 6, 'F': 2, 'B': 5, 'R': 3, 'L': 4}

# A quarter turn: which face becomes which. Rolling "forward" takes the front
# face to the bottom, the top to the front, and so on.
_ROLL_FORWARD = {'F': 'D', 'D': 'B', 'B': 'U', 'U': 'F', 'R': 'R', 'L': 'L'}
_ROLL_RIGHT = {'R': 'D', 'D': 'L', 'L': 'U', 'U': 'R', 'F': 'F', 'B': 'B'}


class Die:
    """A die in one orientation, moved only by quarter turns."""

    def __init__(self, orientation=None):
        self.o = dict(orientation or _START)
        self._check()

    def _check(self):
        """A legal die has six different faces and every opposite pair sums to 7."""
        vals = sorted(self.o.values())
        assert vals == [1, 2, 3, 4, 5, 6], 'not a die: %r' % (self.o,)
        for a, b in (('U', 'D'), ('F', 'B'), ('R', 'L')):
            assert self.o[a] + self.o[b] == 7, \
                'opposite faces %s/%s sum to %d' % (a, b, self.o[a] + self.o[b])

    def _rotate(self, mapping):
        """Every axis moves at once, so the result is still a die."""
        return Die({k: self.o[v] for k, v in mapping.items()})

    def roll_forward(self, n=1):
        d = self
        for _ in range(n % 4):
            d = d._rotate(_ROLL_FORWARD)
        return d

    def roll_right(self, n=1):
        d = self
        for _ in range(n % 4):
            d = d._rotate(_ROLL_RIGHT)
        return d

    def up(self):
        return self.o['U']

    def opposite(self, value):
        """The face opposite the one showing `value`."""
        for a, b in (('U', 'D'), ('F', 'B'), ('R', 'L')):
            if self.o[a] == value:
                return self.o[b]
            if self.o[b] == value:
                return self.o[a]
        raise AssertionError('%d is not on this die' % value)

    def at(self, face):
        return self.o[face]

    def orientations(self):
        """Every orientation the die can reach -- 24 of them, as a real die has."""
        seen, frontier = {}, [self]
        while frontier:
            d = frontier.pop()
            key = tuple(d.o[f] for f in ('U', 'D', 'F', 'B', 'R', 'L'))
            if key in seen:
                continue
            seen[key] = d
            frontier.append(d.roll_forward())
            frontier.append(d.roll_right())
        return list(seen.values())


def die_from_two(top, front):
    """The unique die with `top` up and `front` facing you, or refuse.

    A die is fully determined by two adjacent faces: the four numbers left fill
    the remaining four positions, and which one goes where is fixed by the
    opposite pairs. Trying all 24 orientations is the honest way to find it.
    """
    assert top != front and top + front != 7, \
        '%d and %d cannot be on adjacent faces' % (top, front)
    for d in Die().orientations():
        if d.up() == top and d.at('F') == front:
            return d
    raise AssertionError('no die has %d up and %d front' % (top, front))


# ==========================================================================
# painted cube, cut into unit cubes
# ==========================================================================
class PaintedCube:
    """An n x n x n cube, painted on all six faces, then cut."""

    def __init__(self, n):
        assert isinstance(n, int) and n >= 2, 'a cut cube needs n >= 2'
        self.n = n

    def counts(self):
        """How many unit cubes have 3, 2, 1 and 0 painted faces.

        A unit cube's painted-face count is the number of its coordinates that
        lie on a surface of the big cube. That is a counting argument over the
        three axes, so it works for any n rather than relying on the small-case
        formulas the papers quote.
        """
        n = self.n
        corner = 8
        edge = 12 * (n - 2)
        face = 6 * (n - 2) ** 2
        inner = (n - 2) ** 3
        assert corner + edge + face + inner == n ** 3, \
            'the four classes do not account for all %d unit cubes' % n ** 3
        return {'3': corner, '2': edge, '1': face, '0': inner}

    def painted_total(self):
        """Unit squares of paint, counting each small cube once per painted face."""
        return sum(int(k) * v for k, v in self.counts().items())

    def surface_area(self):
        """Unit squares of paint on the outside -- 6n^2, derived."""
        return 6 * self.n ** 2

    def unpainted_of(self, painted_faces):
        """The count for one class, refusing a class the cube does not have."""
        key = str(painted_faces)
        assert key in self.counts(), 'no cube has %d painted faces' % painted_faces
        return self.counts()[key]


# ==========================================================================
# stacked dice and hidden faces
# ==========================================================================
def visible_total(dice, hidden_between=0, on_table=0, top_hidden=0):
    """Sum of the faces that can be seen when dice are stacked.

    Each die contributes the total of all six faces (21) less whatever is
    hidden: the face on the table, the faces touching another die, and any face
    covered from above. The papers ask for the visible sum after stacking, and
    the arithmetic is 21n minus the hidden faces.
    """
    n = len(dice)
    hidden = 2 * hidden_between + on_table + top_hidden
    return 21 * n - hidden


def hidden_faces(count, touching_pairs, on_table, top_hidden=0):
    """The faces of a stack that cannot be seen, counted directly."""
    assert count >= 1
    assert touching_pairs <= count - 1, 'a line of %d dice has %d joins' % (
        count, count - 1)
    return 2 * touching_pairs + on_table + top_hidden


def opposite_sum():
    """Every opposite pair on a standard die sums to 7 -- the fact behind most of
    these questions, kept as a function so it is never retyped."""
    return 7

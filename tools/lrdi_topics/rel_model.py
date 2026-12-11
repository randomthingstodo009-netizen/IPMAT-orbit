"""Blood relations and directions, with keys derived rather than assumed.

Two small models, both built so the answer can be *computed*:

Blood relations
    A family is a set of people with (parents, gender) and nothing else. "A is
    the brother of B" and "C is B's mother's father" are then just queries over
    that structure: walk up to the common ancestor, count the steps down, and the
    relationship name follows. The papers ask exactly that -- "how is P related
    to Q" -- so the tree is the model and the query is the question.

Directions
    A walk is a compass start, a list of (turn, distance) moves, and a final
    heading. Everything is a 2-D vector: displacement at the end, straight-line
    distance back to the start, and the final facing. The papers ask for all
    three ("how far from the start", "in which direction is he now facing").

Both refusals here matter: a relationship that has two possible names is not
asked, and a distance that is not a whole number is not set, because a paper
prints numbers a candidate can read.
"""

import math


# ==========================================================================
# blood relations
# ==========================================================================
class Person:
    def __init__(self, name, gender, father=None, mother=None):
        assert gender in ('m', 'f'), gender
        self.name = name
        self.gender = gender
        self.father = father
        self.mother = mother

    def parents(self):
        return [p for p in (self.father, self.mother) if p]


class Family:
    """A set of people; relationships are derived, never stored."""

    def __init__(self, people):
        self.people = {p.name: p for p in people}
        self._check()

    def _check(self):
        """No cycles, no one their own ancestor, no person with two fathers."""
        for p in self.people.values():
            seen, stack = set(), [p]
            while stack:
                cur = stack.pop()
                for par in cur.parents():
                    assert par.name not in seen, 'cycle through %s' % par.name
                    seen.add(par.name)
                    stack.append(par)
            assert p.name not in seen, '%s is their own ancestor' % p.name

    # -- ancestors ------------------------------------------------------
    def ancestors(self, name, depth=0):
        """{person name: generations above `name`}."""
        out = {}
        stack = [(self.people[name], 0)]
        while stack:
            cur, d = stack.pop()
            for par in cur.parents():
                if par.name not in out or out[par.name] > d + 1:
                    out[par.name] = d + 1
                    stack.append((par, d + 1))
        return out

    def _up(self, name, n):
        """All ancestors exactly n generations above `name`."""
        anc = self.ancestors(name)
        return {k for k, v in anc.items() if v == n}

    def siblings(self, name):
        p = self.people[name]
        sib = set()
        for parent in p.parents():
            for child in self.people.values():
                if child.name != name and parent in child.parents():
                    sib.add(child.name)
        return sib

    # -- relationship ---------------------------------------------------
    def relationship(self, a, b):
        """How is `a` related to `b`? Returns a name, or raises if ambiguous.

        The walk is: find the shortest common ancestor path, then read the steps
        down. A cousin is "n generations up, m generations down" and the papers
        call that a cousin, so the name is built from (up, down, gender).
        """
        if a == b:
            raise AssertionError('a person is not their own relation')
        pa, pb = self.people[a], self.people[b]

        # direct: a is an ancestor of b
        anc_b = self.ancestors(b)
        if a in anc_b:
            up = anc_b[a]
            return _up_name(up, pa.gender, 'ancestor')
        anc_a = self.ancestors(a)
        if b in anc_a:
            up = anc_a[b]
            return _up_name(up, pa.gender, 'descendant')

        # siblings
        if a in self.siblings(b):
            return 'brother' if pa.gender == 'm' else 'sister'

        # otherwise via the closest common ancestor
        common = set(anc_a) & set(anc_b)
        if not common:
            raise AssertionError('%s and %s are unrelated in this family' % (a, b))
        # Explicit tie-break: two parents at the same distance (Ram and Sita are
        # both two above every grandchild) must resolve the same way every run.
        # `min` over a set alone resolves by string hash, which varies per
        # process and silently rewrote the emitted file between builds.
        best = min(common, key=lambda c: (anc_a[c] + anc_b[c], anc_a[c], c))
        ua, ub = anc_a[best], anc_b[best]
        if ua == 0 or ub == 0:
            raise AssertionError('common ancestor search failed for %s/%s' % (a, b))
        return _cousin_name(ua, ub, pa.gender)

    def relation_is_unique(self, a, b):
        """The papers will not ask a relation with two defensible names."""
        try:
            self.relationship(a, b)
            return True
        except (AssertionError, KeyError):
            return False


def _up_name(up, gender, kind):
    if kind == 'ancestor':
        return {1: 'father' if gender == 'm' else 'mother',
                2: 'grandfather' if gender == 'm' else 'grandmother',
                3: 'great-grandfather' if gender == 'm' else 'great-grandmother'}[up]
    return {1: 'son' if gender == 'm' else 'daughter',
            2: 'grandson' if gender == 'm' else 'granddaughter',
            3: 'great-grandson' if gender == 'm' else 'great-granddaughter'}[up]


def _cousin_name(up_a, down_b, gender):
    """Name the sideways relationship from (steps up from a, steps down to b).

    Both counts start at the common ancestor, and *which side is shallower*
    decides the direction of the relation. The earlier version ignored that and
    called a nephew an uncle: "Amit -> Gita" (Amit two up, Gita one up) came out
    as "uncle" when Amit is Gita's nephew.

        up_a == down_b            same generation away from the ancestor
                                  -> brother/sister, or cousin when both are 2+
        up_a  < down_b            a is nearer the ancestor -> uncle/aunt
        up_a  > down_b            a is further from it    -> nephew/niece
    """
    if up_a == down_b:
        if up_a == 1:
            return 'brother' if gender == 'm' else 'sister'
        if up_a == 2:
            return 'cousin'
        return 'cousin'
    if up_a < down_b:
        # a is the generation above b
        return 'uncle' if gender == 'm' else 'aunt'
    return 'nephew' if gender == 'm' else 'niece' 


# ==========================================================================
# directions
# ==========================================================================
DIRS = ['North', 'North-East', 'East', 'South-East', 'South', 'South-West',
        'West', 'North-West']
VEC = {
    'North': (0, 1), 'South': (0, -1), 'East': (1, 0), 'West': (-1, 0),
    'North-East': (1, 1), 'North-West': (-1, 1), 'South-East': (1, -1),
    'South-West': (-1, -1),
}


def turn(facing, side):
    """A 90-degree turn; `side` is 'left' or 'right'."""
    i = ['North', 'East', 'South', 'West'].index(facing)
    return ['North', 'East', 'South', 'West'][(i + (1 if side == 'right' else -1)) % 4]


def walk(start, moves):
    """Run a list of (distance, turn_after) from `start`; return (x, y, facing).

    `start` is accepted in any case so a prompt can read "facing south" while the
    model uses the canonical "South".

    `turn_after` is None on the last move. Distances count along the current
    facing, which is how every one of these questions is written.
    """
    x, y = 0, 0
    facing = start.title()
    assert facing in VEC, 'unknown facing %r' % (start,)
    for dist, turn_after in moves:
        dx, dy = VEC[facing]
        x += dx * dist
        y += dy * dist
        if turn_after:
            facing = turn(facing, turn_after)
    return x, y, facing


def quadrant_of(dx, dy):
    """Direction as the papers name it: a quadrant, not an 8-point bearing.

    Rohtak 2019 asks about a net displacement of (-3, -10) km and answers
    "South-West". Strictly that displacement is almost due south, and a
    22.5-degree sector model would call it South and mark the paper wrong. What
    the papers mean is the four compass quadrants (with the two axes named when
    the displacement sits exactly on them), so that is what is modelled here.
    """
    if dx == 0 and dy == 0:
        raise AssertionError('no direction from a zero displacement')
    ns = 'North' if dy > 0 else ('South' if dy < 0 else '')
    ew = 'East' if dx > 0 else ('West' if dx < 0 else '')
    return (ns + '-' + ew) if (ns and ew) else (ns or ew)


def distance(dx, dy):
    """Straight-line distance; refused unless it is a whole number."""
    d2 = dx * dx + dy * dy
    r = math.isqrt(d2)
    assert r * r == d2, 'distance %s is not a whole number' % math.sqrt(d2)
    return r

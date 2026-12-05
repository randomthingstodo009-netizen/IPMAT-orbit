"""Enumerate the solution set of an LR puzzle, and answer questions about it.

Every arrangement / scheduling / grouping puzzle in the IMS LRDI library is a
constraint-satisfaction problem: N entities, several attributes each, a handful
of one-line conditions. The questions are then questions *about the solution
set*, not about arithmetic —

    "how many combinations can be generated?"      -> len(solutions)
    "how many ... are exactly known?"              -> count of items whose
                                                      attribute is unique
    "which of the following cannot be true?"       -> the option with no model
    "which must be true?"                          -> the option true in all
    "if X, then ..."                               -> filter, then ask again

Hand-keying those answers is where LR sets go wrong: the key is a property of
the whole solution set, and a solver's answer cannot disagree with the
conditions that produced it. So this module enumerates, and di/lr questions are
derived from what it returns.

Model
-----
A `Puzzle` has items (the rows: people, machines, matches) and attributes (the
columns: place, colour, subject). A solution assigns every item exactly one
value of every attribute, with all values of each attribute used exactly once.
That covers "each friend is from a different place" and "each room is taken",
which is the standard shape.

Constraints are functions over a solution. `needs` names the attributes a
constraint reads, which lets the search reject a partial assignment as soon as
it has the facts to judge it, instead of trying every completion.
"""

import itertools


class Puzzle:
    """Items x attributes, all-different within each attribute."""

    def __init__(self, items, attrs):
        self.items = list(items)
        self.attrs = dict(attrs)              # attr -> list of values
        self.cons = []                        # [(needs:set, fn, label)]

    def constrain(self, needs, fn, label=''):
        """Add a condition. `needs` is the set of attributes `fn` reads."""
        self.cons.append((set(needs), fn, label))
        return self

    # -- search -----------------------------------------------------------
    def solutions(self, extra=()):
        """All complete assignments satisfying the conditions.

        `extra` is a list of (needs, fn) applied on top, used for the
        conditional questions ("if Chandrakant likes Amber, how many then?").
        """
        rules = [(set(n), f) for n, f, _ in self.cons]
        rules += [(set(n), f) for n, f in extra]
        names = list(self.attrs)
        out = []

        def walk(i, assigned):
            if i == len(names):
                out.append({a: dict(v) for a, v in assigned.items()})
                return
            a = names[i]
            for perm in itertools.permutations(self.attrs[a]):
                assigned[a] = dict(zip(self.items, perm))
                have = set(assigned)
                ok = True
                for need, fn in rules:
                    if need <= have and not fn(assigned):
                        ok = False
                        break
                if ok:
                    walk(i + 1, assigned)
            assigned.pop(a, None)

        walk(0, {})
        return out

    # -- questions about the solution set ---------------------------------
    def count(self, extra=()):
        return len(self.solutions(extra))

    def value(self, sols, item, attr):
        """The single value this item has for `attr`, or None if it varies."""
        seen = {s[attr][item] for s in sols}
        return seen.pop() if len(seen) == 1 else None

    def determined(self, sols, attrs):
        """Items whose every listed attribute is pinned across all solutions."""
        return [it for it in self.items
                if all(self.value(sols, it, a) is not None for a in attrs)]

    def is_fixed(self, sols, item, attr, value):
        """True when `item` has `value` for `attr` in every solution."""
        return all(s[attr][item] == value for s in sols)

    def can_be(self, sols, item, attr, value):
        """True when some solution has it."""
        return any(s[attr][item] == value for s in sols)


# ---------------------------------------------------------------------------
# option helpers
# ---------------------------------------------------------------------------
def hold_in_all(sols, pred):
    return bool(sols) and all(pred(s) for s in sols)


def hold_in_some(sols, pred):
    return any(pred(s) for s in sols)


def count_true_in_some(sols, options):
    """How many of the listed statements are true in at least one solution.

    This is the "how many of the following can be true" device. `sols` is the
    full solution list, so each option is one pass over it.
    """
    return sum(1 for fn in options if any(fn(s) for s in sols))


def count_true_in_all(sols, options):
    return sum(1 for fn in options if hold_in_all(sols, fn))


def the_one_that_cannot_be_true(puzzle, options):
    """Index of the only option with no model. For "which cannot be true"."""
    bad = [i for i, (need, fn) in enumerate(options)
           if not puzzle.solutions([(need, fn)])]
    assert len(bad) == 1, 'expected exactly one impossible option, got %r' % (bad,)
    return bad[0]


def the_one_that_must_be_true(puzzle, options):
    """Index of the only option true in every model."""
    good = [i for i, (need, fn) in enumerate(options)
            if hold_in_all(puzzle.solutions(), fn)]
    assert len(good) == 1, 'expected exactly one necessary option, got %r' % (good,)
    return good[0]


def the_one_that_changes_nothing(puzzle, options):
    """Index of the option that leaves the solution count unchanged.

    This is the "all of the following would determine ... except" device: the
    odd one out is the statement that adds no information.
    """
    base = puzzle.count()
    same = [i for i, (need, fn) in enumerate(options)
            if puzzle.count([(need, fn)]) == base]
    assert len(same) == 1, 'expected exactly one inert option, got %r' % (same,)
    return same[0]

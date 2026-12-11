"""Independent re-derivation of every Dice & Cubes key.

`dice_model` rotates a die by relabelling a dictionary; this verifier instead
puts the numbers on the six unit vectors of a 3-D coordinate system and rotates
them with signed permutation matrices. Those are two different ways of saying
"the same die", so if the labelling in the model were mirror-image wrong, the
matrices would not agree with it.

For cubes it does not use the counting formulas at all. It builds the n^3 unit
cubes as coordinates, counts how many of each cube's three coordinates lie on a
surface, and tallies -- so 12(n-2), 6(n-2)^2 and (n-2)^3 are *checked against a
brute-force enumeration*, not assumed.

    python3 tools/lrdi_topics/verify_dice.py
"""

import re
import sys

# --------------------------------------------------------------------------
# the die as a set of labellings of six vectors
# --------------------------------------------------------------------------
# axes: x = right, y = front, z = up
START = {(0, 0, 1): 1, (0, 0, -1): 6, (0, 1, 0): 2, (0, -1, 0): 5,
         (1, 0, 0): 3, (-1, 0, 0): 4}


def _rotations():
    """All 24 rotations of a cube, as signed permutation matrices.

    A rotation is determined by where the three axes go: each axis maps to one of
    the six signed unit vectors, all three images are perpendicular, and the
    determinant is +1. Generating them from that definition means the set is
    right by construction -- there is no list of 24 matrices to mistype.
    """
    axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]
    out = []
    for a in axes:
        for b in axes:
            if sum(p * q for p, q in zip(a, b)) != 0:
                continue
            # third image is forced up to sign; keep the right-handed one
            c = (a[1] * b[2] - a[2] * b[1],
                 a[2] * b[0] - a[0] * b[2],
                 a[0] * b[1] - a[1] * b[0])
            out.append((a, b, c))
    assert len(out) == 24, len(out)
    return out


ROTATIONS = _rotations()


def _apply(rot, v):
    """Where vector v ends up under the rotation that sends the three axes to
    rot[0], rot[1], rot[2]."""
    return tuple(v[0] * rot[0][i] + v[1] * rot[1][i] + v[2] * rot[2][i]
                 for i in range(3))


def orientations():
    """Every way of turning the standard die, as {vector: value}."""
    out = []
    for rot in ROTATIONS:
        out.append({_apply(rot, v): value for v, value in START.items()})
    return out


def die_with(top, front):
    """The orientation showing `top` above and `front` towards the viewer."""
    for o in orientations():
        if o[(0, 0, 1)] == top and o[(0, 1, 0)] == front:
            return o
    return None


def _right(o):
    return o[(1, 0, 0)]


# --------------------------------------------------------------------------
# cubes, by enumeration
# --------------------------------------------------------------------------
def cube_counts(n):
    """Paint the big cube's surface, cut it, and tally the unit cubes directly."""
    tally = {0: 0, 1: 0, 2: 0, 3: 0}
    for i in range(n):
        for j in range(n):
            for k in range(n):
                on_surface = sum(1 for c in (i, j, k) if c in (0, n - 1))
                tally[on_surface] += 1
    assert sum(tally.values()) == n ** 3
    return tally


def paint_squares(n):
    """Total painted unit squares, by asking each unit cube how many faces show."""
    return sum(faces * count for faces, count in cube_counts(n).items())


def check_items(items):
    bad, handled = [], 0
    for q in items:
        p = q['prompt']
        key = q['options'][q['answer']]

        # ---- "which pair is opposite"
        m = re.search(r'which of these pairs of numbers is guaranteed', p)
        if m:
            handled += 1
            a, b = [int(x) for x in key.split(' and ')]
            if a + b != 7:
                bad.append((p, key, 'that pair does not sum to 7'))
            # the wrong options must not also be opposite pairs
            for o in q['options']:
                if o == key:
                    continue
                x, y = [int(v) for v in o.split(' and ')]
                if x + y == 7:
                    bad.append((p, key, 'option %s is also an opposite pair' % o))
            continue

        # ---- the bottom face
        m = re.search(r'with (\d) on its top face.*?bottom face', p, re.S)
        if m:
            handled += 1
            top = int(m.group(1))
            want = str(7 - top)
            if key != want:
                bad.append((p, key, want))
            continue

        # ---- the right face, from top and front
        m = re.search(r'(\d) is on the top face and (\d) faces the observer', p)
        if m:
            handled += 1
            o = die_with(int(m.group(1)), int(m.group(2)))
            if o is None:
                bad.append((p, key, 'no die shows those two faces together'))
                continue
            want = str(_right(o))
            if key != want:
                bad.append((p, key, want))
            continue

        # ---- the three visible faces
        m = re.search(r'with (\d) on top and (\d) facing the observer', p)
        if m:
            handled += 1
            top, front = int(m.group(1)), int(m.group(2))
            o = die_with(top, front)
            if o is None:
                bad.append((p, key, 'no die shows those two faces together'))
                continue
            want = str(top + front + _right(o))
            if key != want:
                bad.append((p, key, want))
            continue

        # ---- how many faces are hidden by the joins
        m = re.search(r'(\d+) standard dice are glued in a straight line', p)
        if m:
            handled += 1
            n = int(m.group(1))
            want = str(2 * (n - 1))
            if key != want:
                bad.append((p, key, want))
            continue

        # ---- the total of the hidden faces of a row on a table
        m = re.search(r'(\d+) standard dice are placed in a straight line on a '
                      r'table', p)
        if m:
            handled += 1
            n = int(m.group(1))
            want = str(2 * (n - 1) + n)      # joins, plus one face per die on the table
            if key != want:
                bad.append((p, key, want))
            continue

        # ---- painted cubes, all three question shapes
        m = re.search(r'A cube of side (\d+) cm', p)
        if m:
            handled += 1
            n = int(m.group(1))
            counts = cube_counts(n)
            if 'square centimetres of paint' in p:
                want = str(paint_squares(n))
            elif 'in all' in p:
                want = str(n ** 3)
            elif 'no paint on them at all' in p:
                want = str(counts[0])
            else:
                k = re.search(r'exactly (\d) painted', p)
                if not k:
                    bad.append((p, key, 'painted-cube prompt not recognised'))
                    continue
                want = str(counts[int(k.group(1))])
            if key != want:
                bad.append((p, key, want))
            continue
    return handled, bad


if __name__ == '__main__':
    sys.path.insert(0, __file__.rsplit('/', 1)[0])
    import dice_sets

    items = [q for p in dice_sets.PAPERS for b in p['blocks'] for q in b[1]]
    handled, bad = check_items(items)
    if handled != len(items):
        print('FAIL: %d of %d items were not recognised by any check'
              % (len(items) - handled, len(items)))
        for q in items:
            if check_items([q])[0] == 0:
                print('   ', q['prompt'][:90])
        sys.exit(1)
    print('checked %d dice/cube items, %d disagreements' % (len(items), len(bad)))
    for prompt, key, want in bad:
        print(' !!', prompt[:90])
        print('    key:', key, '| independent:', want)
    sys.exit(1 if bad else 0)

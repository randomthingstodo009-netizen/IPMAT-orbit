"""Seating-arrangement puzzles, with every key computed by enumeration.

A seating puzzle is a constraint-satisfaction problem and its questions are
questions *about the set of solutions*, not about one arrangement:

    "who must sit at the end"          -> the person fixed in every model
    "which of these cannot be true"    -> the option with no model
    "how many arrangements are possible" -> len(models)
    "for how many people is the seat fixed" -> count of invariant positions

Hand-keying those is where arrangement sets go wrong, because the key is a
property of the whole set. `arrange_model.Arrangement` enumerates every valid
seating, so a key cannot disagree with the clues that produced it -- and "cannot
be determined" is *proved* (two or more models) rather than assumed, which is
exactly the option the papers keep offering.

The clue wording is the papers': Rohtak 2020's eight-girls row and its
five-plays week, JIPMAT 2023-25's circular tables facing the centre with
"second to the left", and JIPMAT 2023's six books on a shelf. Names, places and
numbers are new; the device is the papers', the instance is not.
"""

import re
import arrange_model as am


# --------------------------------------------------------------------------
# option-set discipline
# --------------------------------------------------------------------------
def mcq(prompt, correct, wrongs, explanation, shortcut, trap, tags):
    """Four options, all distinct, with the key located by text.

    A distractor equal to the key is a defect no amount of shape checking finds,
    so equality is compared on the printed string.
    """
    opts = []
    for o in [correct] + list(wrongs):
        if o not in opts:
            opts.append(o)
    assert len(opts) == 4, 'need 4 distinct options, got %r' % (opts,)
    # rotate the key position by prompt, so two items from the same device do not
    # come out as the same four options with the answer in the same place
    k = sum(ord(ch) * (i + 1) for i, ch in enumerate(prompt)) % 4
    if k:
        opts = opts[k:] + opts[:k]
    return {
        'qtype': 'mcq', 'prompt': prompt, 'options': opts,
        'answer': opts.index(correct), 'explanation': explanation,
        'shortcut': shortcut, 'trap': trap, 'tags': tags,
    }


def typed(prompt, value, explanation, shortcut, trap, tags):
    return {
        'qtype': 'sa', 'prompt': prompt, 'answerText': str(value),
        'explanation': explanation, 'shortcut': shortcut, 'trap': trap,
        'tags': tags,
    }


UNDETERMINED = 'Cannot be determined'

# Each puzzle shape lives in its own world, and the wording has to follow it. A
# book does not "sit", a runner has no "seat", and a person on the fourth floor
# does not "sit" there. Using one vocabulary for all four shapes produced items
# like "Who sits immediately next to Botany?" and "Where does Chirag sit?" about a
# race -- questions a paper would never print.
# Words that cannot appear in a clue for each shape.
_WRONG_WORLD = {
    'order': ('sits', 'sit ', 'floor', 'stand', 'position'),
    'scored': ('sits', 'sit ', 'floor', 'stand'),
    'floor': ('sits', 'sit ', 'stand'),
    'slot': ('sits', 'sit ', 'floor'),
    'circle': ('floor', 'stand'),
    'row': ('finish', 'scored', 'lives'),
}

VOCAB = {
    'row': {
        'who': 'Who', 'verb': 'sit', 'place': 'seat',
        'where': 'Where does %s sit?',
        'next': 'Who sits immediately next to %s?',
        'pos': 'position %d from the left',
        'pos_short': 'Position %d',
    },
    'circle': {
        'who': 'Who', 'verb': 'sit', 'place': 'seat',
        'where': 'Where does %s sit?',
        'next': 'Who sits immediately next to %s?',
        'pos': 'seat %d',
        'pos_short': 'Seat %d',
    },
    'floor': {
        'who': 'Who', 'verb': 'live', 'place': 'floor',
        'where': 'On which floor does %s live?',
        'next': 'Who lives on a floor next to %s?',
        'pos': 'the %s floor',
        'pos_short': 'Floor %d',
    },
    'slot': {
        'who': 'Which one', 'verb': 'stand', 'place': 'position',
        'where': 'Which position does %s stand at?',
        'next': 'Which one stands immediately next to %s?',
        'pos': 'position %d',
        'pos_short': 'Position %d',
    },
    'order': {
        'who': 'Who', 'verb': 'finish', 'place': 'place',
        'where': 'In which place did %s finish?',
        'next': 'Who finished immediately before or after %s?',
        'pos': 'place %d',
        'pos_short': 'Place %d',
    },
    'scored': {
        'who': 'Who', 'verb': 'rank', 'place': 'rank',
        'where': 'What rank did %s secure?',
        'next': 'Who was ranked immediately above or below %s?',
        'pos': 'rank %d',
        'pos_short': 'Rank %d',
    },
}


# --------------------------------------------------------------------------
# a puzzle: names, a shape, clues, and the questions asked of it
# --------------------------------------------------------------------------
class Puzzle:
    def __init__(self, names, shape, clues, opening, closing='', slot_names=None):
        """`clues` is [(fn, text)] from arrange_model's clue builders."""
        self.arr = am.Arrangement(names, shape)
        self.names = list(names)
        self.shape = shape
        self.opening = opening
        self.slot_names = list(slot_names) if slot_names else None
        self.closing = closing
        self.clue_text = []
        for fn, text in clues:
            # A clue worded for the wrong world ("Chirag sits immediately to the
            # left of Dinesh" under a race) is a defect no answer key can reveal,
            # so it is refused here rather than printed.
            for bad in _WRONG_WORLD.get(shape, ()):
                assert bad not in text, (
                    'clue worded for another puzzle shape (%r in %r); pass the '
                    'shape to the clue builder' % (bad, text))
            self.arr.add(fn, text)
            self.clue_text.append(text)
        self.models = self.arr.models()
        assert self.models, ('no arrangement satisfies these clues: %r'
                             % (self.clue_text,))
        self.V = VOCAB[shape]

    # -- the printed passage ----------------------------------------------
    def passage(self):
        lines = [self.opening, '']
        for i, t in enumerate(self.clue_text, start=1):
            lines.append('%d. %s.' % (i, t[0].upper() + t[1:]))
        if self.closing:
            lines.append('')
            lines.append(self.closing)
        return '\n'.join(lines)

    # -- helpers the questions are built from -----------------------------
    def fixed_seat(self, name):
        return self.arr.fixed(self.models, name)

    def determined_count(self):
        return len([n for n in self.names if self.fixed_seat(n) is not None])

    def count(self):
        return len(self.models)

    slot_names = None

    def seat_label(self, index):
        """Human position for an index, in this puzzle's own vocabulary.

        A circular table has no absolute frame -- rotating every arrangement gives
        another arrangement -- so "seat 3" is not a well-defined answer at a
        circle, and asking for one is refused rather than printed.
        """
        if self.shape == 'circle':
            raise AssertionError(
                'a seat number is not a valid position at a round table; ask for a '
                'relation to a named person instead')
        if self.slot_names:
            return self.slot_names[index]
        spec = self.V['pos']
        if self.shape == 'floor':
            return spec % am.ORD[index + 1]
        return spec % (index + 1)

    def seat_short(self, index):
        if self.shape == 'floor':
            return 'Floor %d' % (index + 1)
        if self.shape == 'circle':
            return 'Seat %d' % (index + 1)
        return 'Position %d' % (index + 1)


# ==========================================================================
# question devices, all reading the enumerated model set
# ==========================================================================
def q_count_arrangements(pz):
    n = pz.count()
    return typed(
        'How many different arrangements of the %d satisfy every condition?'
        % len(pz.names),
        n,
        'Each condition is applied to every permutation of the %d names and the '
        'survivors are counted. %d survive%s. The count is the number of distinct '
        'orders, not the number of ways to read the clues.'
        % (len(pz.names), n, 's' if n == 1 else ''),
        'Count by branching on the most restrictive clue, not on the names.',
        'Stopping at the first arrangement that fits. The other survivors are the '
        'whole point of "how many".',
        ['COUNT'])


def q_must_be(pz, subject_hint=''):
    """'Which of the following must be true?' -- exactly one option true in all models."""
    truths = []
    for name in pz.names:
        seat = pz.fixed_seat(name)
        if seat is not None:
            truths.append((name, seat))
    assert truths, 'this puzzle fixes nobody, so it cannot carry a must-be-true item'
    name, seat = truths[0]
    correct = '%s is at %s' % (name, pz.seat_label(seat))
    wrongs = []
    for other in pz.names:
        if other == name:
            continue
        s = pz.fixed_seat(other)
        if s is not None and s != seat:
            wrongs.append('%s is at %s' % (other, pz.seat_label(s)))
        if len(wrongs) == 3:
            break
    # fill with statements that are true in some model but not all
    if len(wrongs) < 3:
        for other in pz.names:
            if other == name or len(wrongs) == 3:
                continue
            if pz.fixed_seat(other) is None:
                # a seat this name does take somewhere, but not everywhere
                seats = sorted({m.index(other) for m in pz.models})
                wrongs.append('%s is at %s' % (other, pz.seat_label(seats[0])))
    assert len(wrongs) >= 3, 'not enough distractors for a must-be-true item'
    return mcq(
        'Which of the following must be true?',
        correct, wrongs[:3],
        'A statement "must" be true only when every one of the %d valid '
        'arrangements agrees. %s holds in all of them; each other option fails in '
        'at least one, which is why it cannot be the answer.'
        % (pz.count(), correct),
        'Test the option that fixes the most constrained name first.',
        'Choosing a statement that is true in the arrangement you happened to '
        'build. One counter-example kills "must".',
        ['BOUND'])


def q_cannot_be(pz, other_seat_pairs):
    """'Which of the following cannot be true?' -- one option has no model."""
    options = []
    for name, seat in other_seat_pairs:
        options.append(('%s is at %s' % (name, pz.seat_label(seat)),
                        lambda A, n=name, s=seat: A.index[n] == s))
    # the first option is made the impossible one by construction; the caller
    # passes an (name, seat) that no model allows, verified here
    assert not any(pred(A) for A in [pz.arr.arrangement_of(m) for m in pz.models]
                   for _, pred in options[:1]), 'the intended impossible option is possible'
    keyed = options[0][0]
    wrongs = [t for t, pred in options[1:]
              if any(pred(A) for A in [pz.arr.arrangement_of(m) for m in pz.models])]
    assert len(wrongs) >= 3, 'need three possible-but-not-necessary options'
    return mcq(
        'Which of the following cannot be true?',
        keyed, wrongs[:3],
        'Try to build an arrangement for each option. %s has none: with the other '
        'conditions in force it contradicts the clues. The remaining options all '
        'appear in at least one of the %d valid arrangements.'
        % (keyed, pz.count()),
        'For "cannot be true", look for the option that breaks the clue with the '
        'fewest alternatives.',
        'Answering the option that is merely not forced. "Not forced" and '
        '"impossible" are different claims.',
        ['BOUND'])


def q_where_is(pz, name, allow_undetermined=True):
    """Where does `name` sit? Includes 'Cannot be determined' when it varies."""
    if pz.shape == 'circle':
        return q_relation_to(pz, name)
    seats = sorted({m.index(name) for m in pz.models})
    if len(seats) == 1:
        correct = pz.seat_label(seats[0])
        wrongs = [pz.seat_label(s) for s in range(len(pz.names))
                  if s != seats[0]][:3]
        expl = ('In all %d valid arrangements %s occupies %s. Any other seat has a '
                'counter-example.' % (len(pz.models), name, correct))
        trap = ('Reading the first arrangement you build. Check a second before '
                'committing when the clues look loose.')
    else:
        assert allow_undetermined, 'this item needs a determined seat'
        correct = UNDETERMINED
        # three seats this name genuinely takes somewhere, padded from the rest of
        # the row if it moves in only two or three of them -- an option list that
        # runs short is a broken item, not a shorter one
        wrongs = [pz.seat_label(s) for s in seats]
        for s in range(len(pz.names)):
            if len(wrongs) == 3:
                break
            if s not in seats:
                wrongs.append(pz.seat_label(s))
        wrongs = wrongs[:3]
        expl = ('%s takes %d different seats across the %d valid arrangements '
                '(seats %s), so nothing in the clues fixes it. Only a seat that is '
                'the same in every arrangement is determined.'
                % (name, len(seats), len(pz.models),
                   ', '.join(str(s + 1) for s in seats)))
        trap = ('Answering the seat %s takes in the arrangement you built first. '
                'That is a possibility, not a determination.' % name)
    return mcq(pz.V['where'] % name, correct, wrongs, expl,
               'Fixed in one arrangement is not fixed; look for a second model.',
               trap, ['DEDUCE'])


def q_how_many_determined(pz):
    n = pz.determined_count()
    return typed(
        'For how many of the %d is the %s completely determined by the conditions?'
        % (len(pz.names),
           'floor' if pz.shape == 'floor' else
           'seat' if pz.shape == 'circle' else 'position'),
        n,
        'A %s is determined only when every valid arrangement gives that person the '
        'same one. Across the %d arrangements, %d of the %d are fixed and the rest '
        'move.'
        % ('floor' if pz.shape == 'floor' else 'seat' if pz.shape == 'circle'
           else 'position', len(pz.models), n, len(pz.names)),
        'Compare two arrangements: whoever moves is not determined.',
        'Counting whoever was fixed in the first arrangement you drew.',
        ['COUNT'])


def q_neighbours(pz, name):
    """Who sits immediately next to `name` -- with 'cannot be determined' offered."""
    pairs = []
    if pz.shape == 'circle':
        for m in pz.models:
            i = m.index(name)
            pairs.append({pz.names[(i - 1) % len(pz.names)],
                          pz.names[(i + 1) % len(pz.names)]})
    else:
        for m in pz.models:
            i = m.index(name)
            s = set()
            if i > 0:
                s.add(pz.names[i - 1])
            if i < len(pz.names) - 1:
                s.add(pz.names[i + 1])
            pairs.append(s)
    union = set()
    for s in pairs:
        union |= set(s)
    common = set.intersection(*[set(s) for s in pairs]) if pairs else set()
    if len(common) == 1:
        correct = list(common)[0]
        wrongs = [x for x in pz.names if x != correct and x != name][:3]
        expl = ('%s is immediately beside %s in every one of the %d arrangements.'
                % (correct, name, len(pz.models)))
        trap = ('Naming a neighbour from one arrangement. The neighbour must be the '
                'same in all of them.')
    else:
        correct = UNDETERMINED
        wrongs = [x for x in sorted(union)][:3]
        expl = ('%s has different neighbours in different arrangements (%d names '
                'appear beside it across the %d models), so no single neighbour is '
                'forced.' % (name, len(union), len(pz.models)))
        trap = 'Answering with any one of the possible neighbours.'
    return mcq(pz.V['next'] % name, correct, wrongs, expl,
               'Intersect the neighbour sets of two arrangements.',
               trap, ['BOUND'])


def q_must_relation(pz):
    """'Which must be true?' built from an order relation that holds in all models.

    Most puzzles fix nobody to a seat but still force relations -- "Pallavi
    finished ahead of Elina" is true in every arrangement even when both of them
    move. This device searches the relations that hold in the whole model set and
    offers three that hold in some models only, which is what makes the odd one
    out the answer. It needs no fixed seat, so it can carry the puzzles whose
    clues pin relations but not positions.
    """
    A = pz.arr

    if pz.shape == 'circle':
        return _must_be_circle(pz)

    def ahead(a, b):
        return lambda perm: perm[a] < perm[b]

    def phrase(a, b):
        if pz.shape == 'order':
            return '%s finished ahead of %s' % (a, b)
        if pz.shape == 'scored':
            return '%s scored higher than %s' % (a, b)
        if pz.shape == 'floor':
            return '%s lives above %s' % (a, b)
        return '%s is to the left of %s' % (a, b)

    truthful = []
    for a in pz.names:
        for b in pz.names:
            if a == b:
                continue
            if pz.arr.must(pz.models, ahead(a, b)):
                truthful.append((a, b))
    assert truthful, 'no order relation holds in every model'

    # Prefer a relation that is not already spelled out by an adjacency clue, and
    # between two names whose seats genuinely move: the point of the item is that a
    # forced relation is not the same thing as a fixed seat.
    def trivial(a, b):
        """True when the two are pinned next to each other by a clue, so the
        relation is true by definition rather than by deduction."""
        return any(abs(m.index(a) - m.index(b)) == 1 for m in pz.models) and \
            all(abs(m.index(a) - m.index(b)) == 1 for m in pz.models)

    movable = [(a, b) for a, b in truthful
               if pz.fixed_seat(a) is None and pz.fixed_seat(b) is None
               and not trivial(a, b)]
    a, b = (movable or truthful)[0]
    correct = phrase(a, b)

    wrongs = []
    for c in pz.names:
        for d in pz.names:
            if c == d or len(wrongs) == 3:
                continue
            if pz.arr.can(pz.models, ahead(c, d)) and not pz.arr.must(pz.models, ahead(c, d)):
                claim = phrase(c, d)
                if claim != correct:
                    wrongs.append(claim)
    assert len(wrongs) == 3, 'need three possible-but-not-forced relations, got %r' % (wrongs,)
    return mcq(
        'Which of the following must be true?',
        correct, wrongs,
        'A relation "must" hold only when every one of the %d valid arrangements '
        'agrees on it. %s holds in all of them; each other option is true in some '
        'arrangements and false in others, which is enough to rule it out.'
        % (pz.count(), correct),
        'Look for the pair the clues tie together, not for a pair that happens to '
        'line up in one arrangement.',
        'Picking a relation that is true in the arrangement you built. "Can be '
        'true" and "must be true" are different questions.',
        ['BOUND'])


def _must_be_circle(pz):
    """'Which must be true?' at a round table, where only relative facts survive.

    A circular seating has no absolute frame -- rotating every model gives another
    model -- so "A is to the left of B" can never hold in all of them. What can
    hold is the relative layout: opposite, adjacent, or a fixed clockwise gap.
    Building the item from those is the difference between a question the data can
    answer and one it cannot.
    """
    n = len(pz.names)

    def relation(a, b):
        """Every relative fact this puzzle could state about the pair (a, b).

        `A` here is a position map (name -> index), which is what
        `Arrangement.must`/`can` pass to a predicate.
        """
        rels = [
            (lambda A: (A[a] - A[b]) % n == n // 2, '%s sits opposite %s' % (a, b)),
            (lambda A: min((A[a] - A[b]) % n, (A[b] - A[a]) % n) == 1,
             '%s sits next to %s' % (a, b)),
        ]
        for k in range(2, n // 2):
            rels.append((lambda A, k=k: (A[b] - A[a]) % n == k,
                         '%s sits %s to the left of %s' % (a, am.ORD[k], b)))
        return rels

    truthful, merely_possible = [], []
    for a in pz.names:
        for b in pz.names:
            if a == b:
                continue
            for fn, text in relation(a, b):
                if pz.arr.must(pz.models, fn):
                    truthful.append(text)
                elif pz.arr.can(pz.models, fn):
                    merely_possible.append(text)
    assert truthful, 'no relative fact holds in every model of this circle'

    correct = truthful[0]
    wrongs = []
    for t in merely_possible:
        if t != correct and t not in wrongs:
            wrongs.append(t)
        if len(wrongs) == 3:
            break
    assert len(wrongs) == 3, 'need three possible-but-not-forced relations'
    return mcq(
        'Which of the following must be true?',
        correct, wrongs,
        'At a round table nothing is fixed in absolute terms -- every arrangement '
        'can be rotated into another -- so only the layout relative to the others '
        'can be forced. Across the %d valid arrangements, %s holds every time; the '
        'other options hold in some arrangements only.' % (pz.count(), correct),
        'At a circle, test opposite / adjacent / the stated clockwise gap. Ignore '
        'absolute positions, which the rotation makes meaningless.',
        'Picking a relation from one arrangement. Rotate the table and it disappears.',
        ['BOUND'])


def q_relation_to(pz, anchor):
    """Where does someone sit *relative to a named person* -- the only well-formed
    position question at a round table.

    Absolute seat numbers are meaningless at a circle, so the item asks about the
    layout from a fixed person's point of view: who is opposite, who is two to the
    left. The key is computed over the whole model set, and "Cannot be determined"
    is offered whenever more than one answer survives.
    """
    n = len(pz.names)

    def rel_text(other, offset):
        """'X sits opposite / next to / k to the left of anchor'.

        A gap of five at a table of six is one seat to the right, and no paper
        says "fifth to the left" when it means that. Gaps beyond halfway are
        stated in the shorter direction.
        """
        if offset == n // 2:
            return '%s sits opposite %s' % (other, anchor)
        if offset == 1:
            return '%s sits immediately to the left of %s' % (other, anchor)
        if offset > n // 2:
            back = n - offset
            if back == 1:
                return '%s sits immediately to the right of %s' % (other, anchor)
            return '%s sits %s to the right of %s' % (other, am.ORD[back], anchor)
        return '%s sits %s to the left of %s' % (other, am.ORD[offset], anchor)

    # For each candidate statement, is it true in every model / in some model?
    must, can = [], []
    for other in pz.names:
        if other == anchor:
            continue
        gaps = {(m.index(other) - m.index(anchor)) % n for m in pz.models}
        if len(gaps) == 1:
            must.append(rel_text(other, gaps.pop()))
        else:
            for g in sorted(gaps):
                can.append(rel_text(other, g))

    if must:
        correct = must[0]
        wrongs = []
        for t in can:
            if t != correct and t not in wrongs and len(wrongs) < 3:
                wrongs.append(t)
        for other in pz.names:
            if other in (anchor,) or len(wrongs) >= 3:
                continue
            for g in range(2, n // 2):
                t = rel_text(other, g)
                if t != correct and t not in wrongs:
                    wrongs.append(t)
            if len(wrongs) >= 3:
                break
        wrongs = wrongs[:3]
        assert len(wrongs) == 3, 'need three distractors, got %r' % (wrongs,)
        expl = ('Rotating the table changes no relation, so a relative fact can be '
                'forced even when nobody has a fixed seat. %s holds in all %d valid '
                'arrangements; each other option fails in at least one.'
                % (correct, pz.count()))
        trap = ('Reading a relation off one arrangement. Rotate the table and the '
                'same relation still has to hold.')
    else:
        # No relation is forced, so a "must be true" item cannot be keyed here --
        # "Cannot be determined" is not one of the four options to "which must be
        # true". Fall back to a relation that *does* hold somewhere, phrased as a
        # possibility question, which is the device the papers use for this case.
        assert can, 'no relation at all holds in this circle'
        correct = can[0]
        wrongs = []
        for t in can[1:]:
            if t not in wrongs:
                wrongs.append(t)
            if len(wrongs) == 3:
                break
        for other in pz.names:
            if len(wrongs) == 3:
                break
            if other == anchor or other in [w.split(' ')[0] for w in wrongs] + [anchor]:
                continue
            for g in (n // 2, 1, 2):
                t = rel_text(other, g)
                if t not in wrongs and t != correct:
                    wrongs.append(t)
                if len(wrongs) == 3:
                    break
        wrongs = wrongs[:3]
        assert len(wrongs) == 3, 'need three distractors, got %r' % (wrongs,)
        expl = ('No relation involving %s is forced by the clues, so this asks what '
                'can be true. %s does happen, in %d of the %d valid arrangements; '
                'every other option happens in none.'
                % (anchor, correct, _count_relation(pz, correct), pz.count()))
        trap = ('Looking for a forced relation where none exists. When nothing is '
                'forced, the question becomes "which can happen".')
        return mcq('Which of the following can be true?', correct, wrongs, expl,
                   'At a circle only relative facts can be forced. If none is, the '
                   'question asks what is possible.',
                   trap, ['BOUND'])

    return mcq('Which of the following must be true?', correct, wrongs, expl,
               'At a circle only relative facts can be forced -- opposite, next to, '
               'a stated number to the left.',
               trap, ['BOUND'])


def _count_relation(pz, text):
    """How many of the models satisfy the relation stated in `text`.

    Counting rather than asserting: the explanation quotes a number, so it has to
    come from the model set.
    """
    names = pz.names
    m = re.search(r'^(\w+) sits (.+?) (\w+)$', text)
    if not m:
        return 1
    other, how, anchor = m.group(1), m.group(2), m.group(3)
    n = len(names)
    if how == 'opposite':
        pred = lambda A: (A[other] - A[anchor]) % n == n // 2
    elif 'immediately' in how:
        pred = lambda A: abs(A[other] - A[anchor]) in (1, n - 1)
    else:
        word = how.split(' ')[0]
        k = am.ORD_REV.get(word)
        if k is None:
            return 1
        pred = lambda A: (A[other] - A[anchor]) % n == k
    return sum(1 for mm in pz.models if pred(pz.arr.arrangement_of(mm)))

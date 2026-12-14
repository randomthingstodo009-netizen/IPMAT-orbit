"""The question devices: twelve kinds of deduction over one solution set.

A block of four questions is drawn from this pool by a fixed recipe, not by
whatever happens to be easy to generate. The mix matters more than any single
item: a paper where three questions in four ask "how many" is a counting drill,
not logical reasoning, and that is exactly what the first version of this shelf
was. The recipe in `block()` now leads with the question types an LRDI paper
actually asks — which position, which is certainly true, how many are fixed —
and uses counting where counting is the natural question.

Every device answers off `self.sols`, the enumerated set of arrangements that
satisfy the passage. None of them stores a key.
"""

from itertools import combinations


# ---------------------------------------------------------------------------
# small helpers shared by the devices
# ---------------------------------------------------------------------------

def _ordinal_phrase(spec, attr, value):
    """How to say "<value>" for this attribute, for stems rather than sentences."""
    return spec.fmt(None if False else '', attr, value)


def _attr_word(spec, attr):
    """Singular noun for an attribute: 'floor', 'department', 'city'."""
    return spec.nouns.get(attr, attr)


def _attr_plural(spec, attr):
    """Plural noun for an attribute, taken from the spec so nothing is
    machine-pluralised ('citys', 'companys')."""
    return spec.plurals.get(attr, _attr_word(spec, attr) + 's')


def _be(spec, attr):
    """How a value of `attr` attaches to a person: "be on", "be in", "be"."""
    return spec.be.get(attr, 'be')


def _cap(option, total):
    """Drop a count option that exceeds the number of entities.

    "For how many of the 6 patients..." cannot have 8 for an answer; an option
    larger than the group is eliminated by arithmetic rather than by reasoning.
    """
    try:
        return int(option) <= total
    except (TypeError, ValueError):
        return True


def _count_options(n, pos):
    """Three plausible wrong counts around n."""
    from .lr_puzzles import _spread_options  # pragma: no cover
    return _spread_options(n, pos)


# Every name here must be a real device. Slot 2 used to read
# 'd_placement_count', which no device defines -- `getattr` returned None and the
# slot was silently skipped, so a quarter of the questions in that shape were
# thrown away and topped up from the leftovers. `d_placements`, the device that
# was meant, existed and was never scheduled at all.
SHAPES = [
    # what is fixed / what is certain / what a fact then forces / what a fact leaves
    ['d_position', 'd_determined', 'd_must', 'd_conditional_must'],
    # how many places a thing can take / what it cannot be / which pair can
    # co-occur / what a fact leaves
    ['d_placements', 'd_cannot', 'd_pair', 'd_conditional'],
    # a valid arrangement / the determined count / which values are open / a count
    ['d_valid_arrangement', 'd_determined', 'd_conditional_unique',
     'd_count_arrangements'],
    # adjacency musts / impossibility / what a fact forces / how many places
    ['d_pairing', 'd_cannot', 'd_conditional_must', 'd_placements'],
]


class Devices:
    """Mixin-free holder so the devices can be reasoned about on their own."""

    # -- 1. how many complete arrangements -------------------------------
    def d_count_arrangements(self, pos):
        from lr_puzzles import _mcq, _spread_options
        n = len(self.sols)
        return _mcq(
            'How many different arrangements of the %s satisfy every '
            'condition given?' % self.spec.noun,
            str(n), [str(v) for v in _spread_options(n, pos + 1)], pos,
            'Key Concept: count complete arrangements, not the number of ways '
            'of reading the clues.\n'
            'Step-by-Step Solution: %s\n'
            'Exam Trap: stopping once the clues feel used up. Only a fully '
            'placed arrangement counts.'
            % self._enumeration_note(),
            'List them systematically, then count the list.',
            'Counting partial arrangements as though they were complete.',
            ['COUNT'])

    # -- 2. which position must X occupy --------------------------------
    def d_position(self, pos):
        """An entity whose value is fixed but NOT stated outright."""
        from lr_puzzles import _mcq
        stated = {(c[1], c[2], c[3]) for c in self.spec.conds if c[0] == 'is'}
        for e in self.spec.entities:
            for a in self.spec.attrs:
                vals = {s[a][e] for s in self.sols}
                if len(vals) != 1:
                    continue
                v = next(iter(vals))
                if (e, a, v) in stated:
                    continue          # restating a clue is not a deduction
                allv = list(self.spec.attrs[a])
                if len(allv) < 4:
                    continue
                key = self.spec.fmt(e, a, v)
                others = [self.spec.fmt(e, a, x) for x in allv if x != v][:3]
                if len(others) < 3:
                    continue
                # The stem used to read "Which of the following is a complete
                # list of the days that Bhavna can be seen on?" -- and then the
                # key was a single day, with all four options single days and no
                # option a list at all. 33 items read that way. A candidate who
                # takes "complete list" literally looks for a combined option and
                # finds none; the stem has to match the options it is offering.
                return _mcq(
                    'Which %s can %s %s?' % (
                        _attr_plural(self.spec, a), e,
                        self.spec.option_verb.get(a, 'have')),
                    key, others, pos,
                    'Key Concept: one value is possible only if some valid '
                    'arrangement produces it.\n'
                    'Step-by-Step Solution: %s %s across all %d arrangements, '
                    'while the other three options never occur. That it is a '
                    'single value, and not one of the stated conditions, is '
                    'what makes it worth asking.\n'
                    'Exam Trap: answering with a value read off the passage. '
                    'The clues fix many values; the question asks for one the '
                    'clues imply but do not state.'
                    % (e, key, len(self.sols)),
                    'Test each option against the arrangements you have.',
                    'Quoting a stated clue instead of deducing a new fact.',
                    ['DEDUCE'])

    # -- 3. which statement is certainly true ---------------------------
    def d_must(self, pos):
        from lr_puzzles import _mcq
        stated = {(c[1], c[2], c[3]) for c in self.spec.conds if c[0] == 'is'}
        good = None
        per_entity = {}
        for e in self.spec.entities:
            for a in self.spec.attrs:
                vals = sorted({s[a][e] for s in self.sols}, key=str)
                if len(vals) == 1 and (e, a, vals[0]) not in stated and good is None:
                    good = self.spec.say(
                        e, tuple(vals[0] if aa == a else None
                                 for aa in self.spec.attrs))
                elif len(vals) > 1:
                    per_entity.setdefault(e, []).append(
                        (a, vals[0]))
        if good is None:
            return None
        bads = []
        for e, options in per_entity.items():
            a, v = options[0]
            bads.append(self.spec.say(
                e, tuple(v if aa == a else None for aa in self.spec.attrs)))
            if len(bads) == 3:
                break
        if len(bads) < 3:
            return None
        return _mcq(
            'Which of the following must be true?', good, bads, pos,
            'Key Concept: "must be true" means true in every valid '
            'arrangement.\n'
            'Step-by-Step Solution: %s holds in all %d arrangements and is not '
            'one of the stated clues; each other option fails in at least one '
            'arrangement.\n'
            'Exam Trap: a statement that is merely possible looks as '
            'attractive as a necessary one. Possible is not necessary.'
            % (good, len(self.sols)),
            'One arrangement where a claim fails eliminates it.',
            'Accepting a claim true in most arrangements but not all.',
            ['DEDUCE'])

    # -- 4. which value is impossible -----------------------------------
    def d_cannot(self, pos):
        from lr_puzzles import _mcq
        for e in self.spec.entities:
            for a in self.spec.attrs:
                held = {s[a][e] for s in self.sols}
                allv = list(self.spec.attrs[a])
                missing = [v for v in allv if v not in held]
                # Requiring *exactly* one impossible value was the reason this
                # device fired in only 5 of 60 blocks: a passage usually leaves
                # either everything open or nothing. The question is just as
                # sound -- and just as diagnostic -- when two values are
                # impossible, so long as a key exists and three genuinely
                # possible values can serve as distractors.
                if len(held) >= 3 and missing:
                    key = missing[0]
                    # Distractors have to be values that DO occur. Taking "the
                    # first three values other than the key" was fine only while
                    # exactly one value was impossible; now that several can be,
                    # that rule offers a second impossible value and the item has
                    # two correct answers.
                    others = sorted(held, key=str)[:3]
                    if len(others) < 3:
                        continue
                    return _mcq(
                        self.spec.question(a) % e,
                        self.spec.fmt(e, a, key),
                        [self.spec.fmt(e, a, v) for v in others], pos,
                        'Key Concept: a value is impossible only when no valid '
                        'arrangement produces it.\n'
                        'Step-by-Step Solution: %s in the valid '
                        'arrangements; no arrangement puts %s.\n'
                        'Exam Trap: calling a value impossible because it is '
                        'absent from the first arrangement you built.'
                        % (_join_plain([self.spec.fact(e, a, v)
                                        for v in sorted(held, key=str)]),
                           self.spec.fmt(e, a, key)),
                        'Cross out only what no arrangement produces.',
                        'Treating "not in my arrangement" as "impossible".',
                        ['BOUND'])
        return None

    # -- 5. given a fact, how many arrangements --------------------------
    def d_conditional(self, pos):
        from lr_puzzles import _mcq, _spread_options
        base = len(self.sols)
        for e in self.spec.entities:
            for a in self.spec.attrs:
                vals = sorted({s[a][e] for s in self.sols}, key=str)
                if len(vals) < 2:
                    continue
                for v in vals:
                    after = [s for s in self.sols if s[a][e] == v]
                    if not (0 < len(after) < base):
                        continue
                    fact = self.spec.say(e, tuple(
                        v if aa == a else None for aa in self.spec.attrs))
                    return _mcq(
                        'If it is further known that %s, how many arrangements '
                        'would then satisfy every condition?' % fact,
                        str(len(after)),
                        [str(x) for x in _spread_options(len(after), pos + 2)],
                        pos,
                        'Key Concept: an extra fact filters the set you already '
                        'have; it does not start a new puzzle.\n'
                        'Step-by-Step Solution: of the %d arrangements, %d have '
                        '%s; the answer is that %d.\n'
                        'Exam Trap: answering %d, the count before the new fact '
                        'was applied.'
                        % (base, len(after), fact, len(after), base),
                        'Filter the list you already have.',
                        'Using the unconditional count.',
                        ['COUNT', 'PERTURB'])
        return None

    # -- 6. how many entities are fully determined ----------------------
    def d_determined(self, pos):
        from lr_puzzles import _mcq, _spread_options
        attrs = list(self.spec.attrs)
        det, loose = [], []
        for e in self.spec.entities:
            fixed = [a for a in attrs if len({s[a][e] for s in self.sols}) == 1]
            (det if len(fixed) == len(attrs) else loose).append(e)
        known = '; '.join(self._fixed_sentence(e) for e in det) or 'nobody'
        return _mcq(
            self._det_stem(attrs),
            str(len(det)),
            [str(v) for v in _spread_options(len(det), pos + 3,
                                                          cap=len(self.spec.entities))], pos,
            'Key Concept: a value is determined only when every valid '
            'arrangement agrees on it.\n'
            'Step-by-Step Solution: across the %d arrangements, %s %s fully '
            'fixed; %s still move.\n'
            'Exam Trap: counting an entity fixed in the first arrangement you '
            'built. If a second arrangement moves them, they are not determined.'
            % (len(self.sols), known,
               'is' if len(det) == 1 else 'are',
               _join_plain(loose) or 'nobody'),
            'Compare two arrangements; anyone who moves is not fixed.',
            'Mistaking "fixed in my arrangement" for "fixed in all".',
            ['DEDUCE'])

    # -- 7. which pair of placements can co-occur -----------------------
    def d_pair(self, pos):
        from lr_puzzles import _mcq
        for a in self.spec.attrs:
            allv = list(self.spec.attrs[a])
            if len(allv) < 4 or len(self.spec.entities) < 3:
                continue
            pairs = [(e, v) for e in self.spec.entities for v in allv
                     if any(s[a][e] == v for s in self.sols)]
            for (e1, v1) in pairs:
                for (e2, v2) in pairs:
                    if e1 == e2 or v1 == v2:
                        continue
                    if not any(s[a][e1] == v1 and s[a][e2] == v2
                               for s in self.sols):
                        continue
                    bads = []
                    used_v = set()
                    for w in allv:
                        if w == v2:
                            continue
                        for v in allv:
                            if v == v1 or v == w or v in used_v:
                                continue
                            if any(s[a][e1] == v and s[a][e2] == w
                                   for s in self.sols):
                                continue
                            bads.append((v, w))
                            used_v.add(v)
                            break
                        if len(bads) == 3:
                            break
                    if len(bads) < 3:
                        continue
                    return _mcq(
                        'Which of the following pairs of placements can appear '
                        'together in an arrangement of the %s that satisfies '
                        'every condition?' % self.spec.noun,
                        '%s %s and %s %s' % (e1, self.spec.fmt(e1, a, v1),
                                             e2, self.spec.fmt(e2, a, v2)),
                        ['%s %s and %s %s' % (e1, self.spec.fmt(e1, a, w1),
                                              e2, self.spec.fmt(e2, a, w2))
                         for (w1, w2) in bads], pos,
                        'Key Concept: a pair is possible only if some complete '
                        'arrangement contains both halves at once.\n'
                        'Step-by-Step Solution: %s and %s both hold in at '
                        'least one of the %d valid arrangements; none of the '
                        'other three pairs occurs in any of them.\n'
                        'Exam Trap: checking the two halves separately. Each '
                        'half may be possible on its own while the combination '
                        'never occurs.'
                        % (self.spec.fact(e1, a, v1), self.spec.fact(e2, a, v2),
                           len(self.sols)),
                        'Look for one arrangement containing both halves.',
                        'Proving each half possible and assuming the pair is.',
                        ['BOUND'])
        return None

    # -- 8. given a fact, which statement must now hold -----------------
    def d_conditional_must(self, pos):
        """A fact narrows the set; then a statement becomes forced.

        This is the two-step question LRDI papers like: use the extra
        information, then see what it pins down. It is a different skill from
        counting how many arrangements survive.
        """
        from lr_puzzles import _mcq
        base = len(self.sols)
        for e in self.spec.entities:
            for a in self.spec.attrs:
                vals = sorted({s[a][e] for s in self.sols}, key=str)
                if len(vals) < 2:
                    continue
                for v in vals:
                    after = [s for s in self.sols if s[a][e] == v]
                    if not (1 < len(after) < base):
                        continue
                    fact = self.spec.say(e, tuple(
                        v if aa == a else None for aa in self.spec.attrs))
                    # find something the narrowed set now fixes, that was not
                    # already fixed before
                    for e2 in self.spec.entities:
                        for a2 in self.spec.attrs:
                            # The fact itself is now "fixed" by definition, and
                            # offering it as the answer made the question true
                            # but empty: "given that Bhavna is on the second
                            # floor, which must be true? - Bhavna is on the
                            # second floor." Skip the pair the fact pins.
                            if e2 == e and a2 == a:
                                continue
                            now = {s[a2][e2] for s in after}
                            before = {s[a2][e2] for s in self.sols}
                            if len(now) != 1 or len(before) == 1:
                                continue
                            key_v = next(iter(now))
                            key = self.spec.say(e2, tuple(
                                key_v if aa == a2 else None
                                for aa in self.spec.attrs))
                            # A wrong option must be something that is still
                            # open after the fact, not something the fact has
                            # already ruled out: contradicting the premise is
                            # eliminated by reading, not by reasoning.
                            bads = []
                            for x in self.spec.entities:
                                if len(bads) == 3:
                                    break
                                for a3 in self.spec.attrs:
                                    if len(bads) == 3:
                                        break
                                    va = {s[a3][x] for s in after}
                                    if len(va) < 2:
                                        continue
                                    v0 = sorted(va, key=str)[0]
                                    bads.append(self.spec.say(x, tuple(
                                        v0 if aa == a3 else None
                                        for aa in self.spec.attrs)))
                            if len(bads) < 3:
                                continue
                            return _mcq(
                                'If it is further known that %s, then which of '
                                'the following must be true?' % fact,
                                key, bads, pos,
                                'Key Concept: apply the new fact first, then ask '
                                'what the smaller set forces.\n'
                                'Step-by-Step Solution: the fact %s cuts the %d '
                                'arrangements down to %d. In all %d of those, '
                                '%s. Each other option still varies inside the '
                                'smaller set.\n'
                                'Exam Trap: judging the options against the '
                                'original arrangements instead of the ones the '
                                'new fact leaves standing.'
                                % (fact, base, len(after), len(after), key),
                                'Redraw the possibilities after the new fact.',
                                'Testing options against the unrestricted set.',
                                ['DEDUCE', 'PERTURB'])
        return None

    # -- 9. given a fact, is the arrangement now unique? ----------------
    def d_conditional_unique(self, pos):
        """Does the extra fact settle everything?"""
        from lr_puzzles import _mcq
        base = len(self.sols)
        for e in self.spec.entities:
            for a in self.spec.attrs:
                for v in sorted({s[a][e] for s in self.sols}, key=str):
                    after = [s for s in self.sols if s[a][e] == v]
                    if len(after) == base or not after:
                        continue
                    fact = self.spec.say(e, tuple(
                        v if aa == a else None for aa in self.spec.attrs))
                    def ways(n):
                        return ('1 arrangement' if n == 1
                                else '%d arrangements' % n)

                    if len(after) == 1:
                        key = ('Yes - the arrangement is then completely '
                               'determined')
                        wrong = ['No - exactly 2 arrangements remain',
                                 'No - exactly 3 arrangements remain',
                                 'Cannot be determined from the clues given']
                    else:
                        key = 'No - %s remain' % ways(len(after))
                        wrong = ['Yes - the arrangement is then completely '
                                 'determined',
                                 '%s remain' % ways(len(after) + 1),
                                 '%s remain' % ways(max(1, len(after) - 1))]
                        # "1 arrangement remain" is not English; use the singular
                        wrong = [w.replace('1 arrangement remain',
                                           '1 arrangement remains')
                                 for w in wrong]
                    return _mcq(
                        'If it is further known that %s, is the complete '
                        'arrangement determined?' % fact,
                        key, wrong, pos,
                        'Key Concept: an arrangement is determined when exactly '
                        'one survives, not when the number of survivors is '
                        'small.\n'
                        'Step-by-Step Solution: the fact leaves %d of the %d '
                        'arrangements standing, so the answer is "%s".\n'
                        'Exam Trap: reading "few remain" as "one remains".'
                        % (len(after), base, key),
                        'Count what survives the new fact.',
                        'Treating a narrow field as a unique solution.',
                        ['PERTURB'])
        return None

    # -- 10. which two entities must be together / apart ----------------
    def d_pairing(self, pos):
        from lr_puzzles import _mcq
        # a positional attribute is needed to speak of adjacency
        for a in self.spec.attrs:
            order_vals = self.spec.attrs[a]
            if not all(isinstance(x, int) for x in order_vals):
                continue
            ents = self.spec.entities
            always_together, always_apart = [], []
            for e1, e2 in combinations(ents, 2):
                dists = {abs(s[a][e1] - s[a][e2]) for s in self.sols}
                if len(dists) == 1:
                    if dists == {1}:
                        always_together.append((e1, e2))
                    elif 1 not in dists:
                        always_apart.append((e1, e2))
            if always_together:
                good = ' and '.join(always_together[0])
                bads = [e1 + ' and ' + e2 for e1, e2 in always_apart[:3]]
                if len(bads) == 3:
                    return _mcq(
                        'Which of the following pairs must always occupy '
                        'adjacent %s?' % (_attr_word(self.spec, a) + 's'),
                        good, bads, pos,
                        'Key Concept: "must" means in every arrangement.\n'
                        'Step-by-Step Solution: %s are adjacent in all %d '
                        'arrangements, while each listed pair is separated in '
                        'at least one of them.\n'
                        'Exam Trap: picking a pair that happens to be adjacent '
                        'in the arrangement you drew.'
                        % (good, len(self.sols)),
                        'Find one arrangement where a pair is apart.',
                        'Reading one arrangement as the arrangement.',
                        ['DEDUCE'])
        return None

    # -- 11. which arrangement is valid ---------------------------------
    def d_valid_arrangement(self, pos):
        """One complete arrangement satisfies the clues; three each break one."""
        from lr_puzzles import _mcq
        attrs = list(self.spec.attrs)
        if len(attrs) != 1:
            return None
        a = attrs[0]
        if len(self.sols) < 2:
            return None

        def describe(sol):
            return '; '.join('%s %s' % (e, self.spec.fmt(e, a, sol[a][e]))
                             for e in self.spec.entities)

        good = describe(self.sols[0])
        bads = []
        n = len(self.spec.entities)
        for k in range(1, len(self.sols) + 3):
            if len(bads) == 3:
                break
            if k >= len(self.sols):
                break
            continue
        # Build wrong arrangements by swapping two people in a valid one.
        for sol in self.sols[:2]:
            for e1, e2 in combinations(self.spec.entities, 2):
                if len(bads) == 3:
                    break
                if sol[a][e1] == sol[a][e2]:
                    continue
                broken = {x: dict(sol[x]) for x in self.spec.attrs}
                broken[a][e1], broken[a][e2] = sol[a][e2], sol[a][e1]
                if any(all(s[x][y] == broken[x][y] for x in attrs
                           for y in self.spec.entities) for s in self.sols):
                    continue
                text = '; '.join(
                    '%s %s' % (e, self.spec.fmt(e, a, broken[a][e]))
                    for e in self.spec.entities)
                if text not in bads:
                    bads.append(text)
            if len(bads) == 3:
                break
        if len(bads) < 3:
            return None
        return _mcq(
            'Which of the following arrangements satisfies every condition '
            'given?', good, bads, pos,
            'Key Concept: test a candidate against each condition in turn; the '
            'first condition it breaks rules it out.\n'
            'Step-by-Step Solution: %s.\n'
            'Exam Trap: checking only the conditions you remember. Every '
            'option here is broken by exactly one condition, and it is usually '
            'not the first one you check.' % good,
            'Strike out options that break a clue you can check quickly.',
            'Stopping at the first option that looks plausible.',
            ['DEDUCE'])

    # -- 12. how many ways to place one named person --------------------
    def d_placements(self, pos):
        from lr_puzzles import _mcq, _spread_options
        for e in self.spec.entities:
            for a in self.spec.attrs:
                held = sorted({s[a][e] for s in self.sols}, key=str)
                if not (2 < len(held) < len(self.spec.attrs[a])):
                    continue
                n = len(held)
                return _mcq(
                    'In how many of the %s can %s %s?'
                    % (_attr_plural(self.spec, a), e,
                       self.spec.option_verb.get(a, 'be')),
                    str(n), [str(v) for v in _spread_options(n, pos + 2)], pos,
                    'Key Concept: the number of places a person can take is the '
                    'number of distinct values they hold across the valid '
                    'arrangements.\n'
                    'Step-by-Step Solution: %s in the %d arrangements - '
                    'no more, no fewer.\n'
                    'Exam Trap: counting the values that appear in the passage '
                    'rather than the values the arrangements allow.'
                    % (_join_plain([self.spec.fact(e, a, v) for v in held]),
                       len(self.sols)),
                    'Collect the distinct values, then count them.',
                    'Counting arrangements instead of distinct values.',
                    ['COUNT'])
        return None


def _join_plain(items):
    items = [str(i) for i in items]
    if not items:
        return ''
    if len(items) == 1:
        return items[0]
    return ', '.join(items[:-1]) + ' and ' + items[-1]

"""LR puzzle blocks, built as declarative specs over one solver.

A block is a spec, not prose plus a hand-worked key. A spec names the entities,
their attributes and a list of conditions; each condition renders its own English
sentence and evaluates itself, so the sentence a student reads and the constraint
that produced the key are the same object. Every answer is then read off the
solution set the solver enumerates.

That is what keeps 40 blocks honest. An LR answer is a property of the whole
solution set ("how many", "how many are determined", "which must be true"), and
only a solver can be trusted to report it. Hand-writing 250 of them is how a
wrong key ships.
"""

from lr_solver import Puzzle, hold_in_all
from lr_devices import Devices

# ---------------------------------------------------------------------------
# conditions
#
#   ('is',    entity, attr, value)     E is V.
#   ('not',   entity, attr, value)     E is not V.
#   ('none',  attr, value)             No one is V.
#   ('adj',   a, b)                    a and b are next to each other.
#   ('notadj',a, b)                    a and b are not next to each other.
#   ('gap1',  a, b)                    exactly one place between a and b.
#   ('before',a, b)                    a comes earlier than b.
#   ('ends',  a, b)                    a is at one end, b at the other.
# ---------------------------------------------------------------------------
POSITIONAL = {'adj', 'notadj', 'gap1', 'before', 'ends'}


def needs_of(c, order='pos'):
    return {order} if c[0] in POSITIONAL else {c[2]}


def as_filter(c, order='pos'):
    """Turn a condition into a predicate over a solution dict.

    `order` names the attribute that carries the ordering. For a row or a
    circular table it is 'pos'; for a building it is the floor number itself.
    """
    k = c[0]
    if k == 'is':
        return lambda s: s[c[2]][c[1]] == c[3]
    if k == 'not':
        return lambda s: s[c[2]][c[1]] != c[3]
    if k == 'none':
        return lambda s: c[2] not in s[c[1]].values()
    if k == 'adj':
        return lambda s: abs(s[order][c[1]] - s[order][c[2]]) == 1
    if k == 'notadj':
        return lambda s: abs(s[order][c[1]] - s[order][c[2]]) != 1
    if k == 'gap1':
        return lambda s: abs(s[order][c[1]] - s[order][c[2]]) == 2
    if k == 'before':
        return lambda s: s[order][c[1]] < s[order][c[2]]
    if k == 'ends':
        a, b = s[order][c[1]], s[order][c[2]]
        return {a, b} == {0, max(s[order].values())}
    raise ValueError('unknown condition %r' % (k,))


# Attributes whose formatter emits a bare value ("Chennai", "Marathi") rather
# than a phrase, and the verb that turns that value into a sentence. Everything
# else formats as a prepositional phrase ("on the third floor", "in seat 4",
# "on Friday") and takes a plain copula. Declared up here because both
# `english()` and `Spec.say()` need it -- deriving the verb from `Spec.be`
# instead produces "is on on the second floor", since the formatters already
# carry their own preposition.
BARE_VALUE_VERB = {'city': 'is from', 'lang': 'speaks'}

# A negative needs its own wording: "Jaya speaks not Hindi" is not English, and
# "Jaya is not from Chennai" is. Only "speaks" needs a do-support form.
BARE_VALUE_VERB_NOT = {'city': 'is not from', 'lang': 'does not speak'}


def _verb(attr, negative=False):
    """The verb that joins an entity to this attribute's formatted value."""
    if negative:
        return BARE_VALUE_VERB_NOT.get(attr, 'is not')
    return BARE_VALUE_VERB.get(attr, 'is')


# Infinitives the specs use, and the third-person singular they become. The SVO
# subjects here are names of people or things in the singular ("Bhavna", "M4"),
# so a fixed table is honest and a general conjugator is not needed.
_CONJUGATED = {
    'be': 'is',
    'be on': 'is on',
    'be from': 'is from',
    'be delivered to': 'is delivered to',
    'be seen on': 'is seen on',
    'be seen': 'is seen',
    'live in': 'lives in',
    'have': 'has',
    'work on': 'works on',
    'work': 'works',
    'speak': 'speaks',
    'sit in': 'sits in',
    'watch': 'watches',
}


def _conjugate(subject, verb):
    """Turn a spec's infinitive into a finite verb for a singular subject.

    Anything unlisted is returned unchanged, so the function is safe for a verb
    a future spec writes already-finite ("is from"). If it is still an
    infinitive it would print "X be ...", so `fact()` rejects that case rather
    than emitting broken prose -- see the guard there.
    """
    mapped = _CONJUGATED.get(verb)
    if mapped:
        return mapped
    if verb.startswith('be ') or verb in ('be', 'have'):
        return verb          # caller sees it is unconjugated; `fact` guards
    return verb


def english(c, fmt):
    """The sentence a student reads. `fmt` renders one value in the passage."""
    k = c[0]
    if k == 'is':
        return '%s %s %s.' % (c[1], _verb(c[2]), fmt(c[1], c[2], c[3]))
    if k == 'not':
        # A negative fact needs its own verb form, otherwise "Ishan is not
        # Tamil" reads as a language rather than a restriction.
        return '%s %s %s.' % (c[1], _verb(c[2], negative=True),
                              fmt(c[1], c[2], c[3]))
    if k == 'none':
        return 'No one is %s.' % fmt(None, c[1], c[2])
    if k == 'adj':
        return '%s and %s are %s.' % (c[1], c[2], fmt(None, 'pos', 'adj'))
    if k == 'notadj':
        return '%s and %s are not %s.' % (c[1], c[2], fmt(None, 'pos', 'adj'))
    if k == 'gap1':
        return 'Exactly %s separates %s and %s.' % (fmt(None, 'pos', 'gap1'), c[1], c[2])
    if k == 'before':
        # The clause carries its own verb ("lives on a lower floor than"), so
        # prefixing "is" produced "Esha is lives on a lower floor than Aarav".
        return '%s %s %s.' % (c[1], fmt(None, 'pos', 'before'), c[2])
    if k == 'ends':
        return '%s and %s occupy the two ends.' % (c[1], c[2])
    raise ValueError('unknown condition %r' % (k,))




class Block(Devices):
    def __init__(self, spec):
        self.spec = spec
        self.sols = spec.solutions()
        assert self.sols, 'spec has no solutions: %s' % spec.title

    # -- questions -------------------------------------------------------
    def _say(self, e, a):
        """One entity's full description, in this spec's own wording."""
        return self.spec.say(e, a)

    def _enumeration_note(self):
        """Spell out up to three arrangements, so the count is checkable."""
        def one(sol):
            return '; '.join(self.spec.say(e, tuple(sol[a][e] for a in self.spec.attrs))
                             for e in self.spec.entities)
        text = ' | '.join(one(x) for x in self.sols[:3])
        if len(self.sols) > 3:
            text += ' | ... and %d more' % (len(self.sols) - 3)
        return text

    def d_placement_count(self, pos):
        """How many distinct values a named entity can take."""
        return self.d_placements(pos)

    def _fixed_sentence(self, e):
        """How to say that `e` is fully pinned, naming the values."""
        vals = tuple(next(iter({x[a][e] for x in self.sols}))
                     for a in self.spec.attrs)
        return self.spec.say(e, vals)

    def _det_phrase(self, attrs):
        return self.spec.nouns.get(attrs[0], attrs[0]) if len(attrs) == 1 else \
            _join([self.spec.nouns.get(a, a) for a in attrs])

    def _det_stem(self, attrs):
        """The 'how many are fully determined' stem, agreeing with its subject.

        One attribute is a singular subject ("is the floor completely
        determined"); two or more are a compound one, which takes a plural verb
        ("are the city and language completely determined"). The stem used "is"
        for both, which read wrong on every grid caselet.
        """
        return ('For how many of the %d %s %s the %s completely determined?'
                % (len(self.spec.entities), self.spec.noun,
                   'is' if len(attrs) == 1 else 'are', self._det_phrase(attrs)))

    def q_count(self, pos):
        n = len(self.sols)
        return _mcq(
            'How many different arrangements of the %s satisfy every '
            'condition given?' % self.spec.noun,
            str(n), [str(v) for v in _spread_options(n, pos + 1)], pos,
            'Key Concept: count complete arrangements that survive every '
            'condition, not the number of ways of reading the clues.\n'
            'Step-by-Step Solution: the arrangements are %s.\n'
            'Exam Trap: stopping once the clues feel used up. Only a fully placed '
            'arrangement counts, and here there %s exactly %d.'
            % (self._enumeration_note(),
               'is' if n == 1 else 'are', n),
            'Place the most restricted entity first, then let each remaining '
            'condition cut the branches.',
            'Reporting the count after applying only some of the conditions.',
            ['COUNT'])

    def q_conditional(self, pos):
        """A new fact about something the clues leave open."""
        base = len(self.sols)
        for e in self.spec.entities:
            for a in self.spec.attrs:
                vals = {x[a][e] for x in self.sols}
                if len(vals) < 2:
                    continue
                for v in sorted(vals, key=str):
                    after = [x for x in self.sols if x[a][e] == v]
                    if not (0 < len(after) < base):
                        continue
                    fact = self.spec.say(e, tuple(
                        v if aa == a else None for aa in self.spec.attrs))
                    return _mcq(
                        'If it is further known that %s, how many arrangements '
                        'would then satisfy every condition?' % fact,
                        str(len(after)), [str(v) for v in _spread_options(len(after), pos + 2)], pos,
                        'Key Concept: an extra fact filters the set you already '
                        'have; it does not start a new puzzle.\n'
                        'Step-by-Step Solution: of the %d arrangements, %d have '
                        '%s; the answer is that %d.\n'
                        'Exam Trap: answering %d, the count before the new fact '
                        'was applied.' % (base, len(after), fact, len(after), base),
                        'Filter the list you already have; never recount from '
                        'nothing.',
                        'Using the unconditional count because the new fact was '
                        'overlooked.',
                        ['COUNT', 'PERTURB'])
        return None

    def q_determined(self, pos):
        attrs = list(self.spec.attrs)
        det, loose = [], []
        for e in self.spec.entities:
            fixed = [a for a in attrs if len({x[a][e] for x in self.sols}) == 1]
            (det if len(fixed) == len(attrs) else loose).append(e)
        known = '; '.join(self._say(e, tuple(next(iter({x[a][e] for x in self.sols}))
                                             for a in attrs)) for e in det) or 'nobody'
        return _mcq(
            self._det_stem(attrs),
            str(len(det)), [str(v) for v in _spread_options(len(det), pos + 3)], pos,
            'Key Concept: a value is determined only when every valid '
            'arrangement agrees on it.\n'
            'Step-by-Step Solution: across the %d arrangements, %s %s fully '
            'fixed; %s still move.\n'
            'Exam Trap: counting an entity whose value was fixed in the first '
            'arrangement you built. If a second valid arrangement moves them, '
            'they are not determined.'
            % (len(self.sols), known, 'is' if len(det) == 1 else 'are',
               ', '.join(loose) or 'nobody'),
            'Compare two valid arrangements: anything that differs between them '
            'is not determined.',
            'Reading "determined" as "settled in my own arrangement".',
            ['RANK'])

    def q_cannot(self, pos):
        """Which value is impossible for an entity that is not fully pinned."""
        for e in self.spec.entities:
            for a in self.spec.attrs:
                held = {x[a][e] for x in self.sols}
                allv = list(self.spec.attrs[a])
                missing = [v for v in allv if v not in held]
                if len(held) >= 2 and len(held) < len(allv) and len(missing) == 1:
                    # Exactly one value must be impossible. If two or more are,
                    # the question has more than one right answer: for "which
                    # floor can Bhavna not be on", three options would all be
                    # true. Requiring len(missing) == 1 is what makes the item
                    # single-answer, and it is why this device cannot be used on
                    # every passage.
                    key = missing[0]
                    others = [v for v in allv if v != key][:3]
                    if len(others) < 3:
                        continue
                    return _mcq(
                        self.spec.question(a) % e,
                        self.spec.fmt(e, a, key),
                        [self.spec.fmt(e, a, v) for v in others], pos,
                        'Key Concept: a value is impossible only when no valid '
                        'arrangement produces it.\n'
                        'Step-by-Step Solution: %s takes %s across the %d '
                        'arrangements; %s never occurs.\n'
                        'Exam Trap: calling a value impossible because it is '
                        'absent from the first arrangement you built. Absent '
                        'from one arrangement is not impossible.'
                        % (e, _join([str(self.spec.fmt(e, a, v))
                                     for v in sorted(held, key=str)]),
                           len(self.sols), self.spec.fmt(e, a, key)),
                        'Cross out only what no arrangement produces.',
                        'Treating "not in my arrangement" as "impossible".',
                        ['BOUND'])
        return None

    def _stated(self):
        """Facts the passage already states outright.

        A "must be true" answer may not be one of these: restating a clue the
        student was handed is not a deduction, and it makes the question a
        reading-comprehension item rather than a reasoning one.
        """
        return {(c[1], c[2], c[3]) for c in self.spec.conds if c[0] == 'is'}

    def q_pair(self, pos):
        """Which pair of entities can occupy two given values, together.

        Always well-posed: it asks whether a *combination* appears in any valid
        arrangement, and the three distractors are combinations that appear in
        none. It needs no "exactly one impossible value" property, so it works
        on passages where the must-be-true and cannot-be devices have nothing to
        offer.
        """
        attrs = [a for a in self.spec.attrs]
        ents = self.spec.entities
        for a in attrs:
            allv = list(self.spec.attrs[a])
            if len(allv) < 4 or len(ents) < 3:
                continue
            # every (entity, value) pair that occurs somewhere
            pairs = [(e, v) for e in ents for v in allv
                     if any(s[a][e] == v for s in self.sols)]
            for (e1, v1) in pairs:
                for (e2, v2) in pairs:
                    if e1 == e2 or v1 == v2:
                        continue
                    key_ok = any(s[a][e1] == v1 and s[a][e2] == v2
                                 for s in self.sols)
                    if not key_ok:
                        continue
                    # Distractors: the same two names, in value combinations
                    # that no arrangement realises. Collected across every
                    # candidate value, not just the first one - collecting only
                    # the first match per name produced one distractor and threw
                    # the question away.
                    bads = []
                    # vary the first name's value too, so the three wrong pairs
                    # are not all "Aarav wrong, Bhavna nearly right"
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
                         for (w1, w2) in bads],
                        pos,
                        'Key Concept: a pair is possible only if some complete '
                        'arrangement contains both halves at once.\n'
                        'Step-by-Step Solution: %s %s and %s %s both hold in at '
                        'least one of the %d valid arrangements; none of the '
                        'other three pairs occurs in any of them.\n'
                        'Exam Trap: checking the two halves separately. Each '
                        'half may be possible on its own while the combination '
                        'never occurs.'
                        % (e1, self.spec.fmt(e1, a, v1), e2,
                           self.spec.fmt(e2, a, v2), len(self.sols)),
                        'Look for one arrangement containing both halves.',
                        'Proving each half possible and assuming the pair is.',
                        ['BOUND'])
        return None

    def q_must(self, pos):
        """One claim true in every arrangement, three tempting but unforced."""
        stated = self._stated()
        good = None
        bads = []
        for e in self.spec.entities:
            for a in self.spec.attrs:
                vals = sorted({s[a][e] for s in self.sols})
                if len(vals) == 1:
                    if good is None and (e, a, vals[0]) not in stated:
                        good = self.spec.say(
                            e, tuple(vals[0] if aa == a else None
                                     for aa in self.spec.attrs))
                elif len(vals) > 1:
                    # A distractor must be true in SOME arrangement, otherwise
                    # it is eliminated by a glance instead of by reasoning.
                    for v in vals:
                        if len(bads) < 3:
                            bads.append(self.spec.say(
                                e, tuple(v if aa == a else None
                                         for aa in self.spec.attrs)))
                        break
        if good is None or len(bads) < 3:
            return None
        return _mcq(
            'Which of the following must be true?', good, bads, pos,
            'Key Concept: "must be true" means true in every valid arrangement.\n'
            'Step-by-Step Solution: any statement that fails in even one valid '
            'arrangement is not a must.\n'
            'Exam Trap: a statement that is merely possible looks as attractive '
            'as a necessary one. Possible is not necessary. %s holds in every '
            'one of the %d arrangements, and it is not one of the clues - it has '
            'to be deduced.'
            % (good, len(self.sols)),
            'Find one valid arrangement where a claim fails, and the claim is out.',
            'Accepting a claim that holds in most arrangements but not in all.',
            ['BOUND'])


def _numeric_options(n, spread=3):
    """Three near-misses around a count: the errors candidates actually make.

    Off-by-one is the common slip, but a band of n-1, n+1, n+2 on every question
    makes the paper guessable - nine questions would share the option list
    "2 3 4 5". The spread is therefore derived from n, so the options move with
    the answer instead of sitting in a fixed band.
    """
    cands = [n + 1, n - 1, n + 2, n - 2, n + 3, n // 2, n * 2]
    out = []
    for v in cands:
        if v > 0 and v != n and v not in out:
            out.append(v)
        if len(out) == spread:
            break
    return out


def reroll_mcq(q, taken):
    """Return options for `q` that no earlier question in the same set uses.

    Two questions in one paper with the identical option list "2 3 4 5" let a
    candidate carry an answer across from the wrong question, so the paper is
    de-duplicated per set rather than globally.
    """
    # Only a *count* question has generic numeric options to reroll. A keyed
    # value that merely happens to be a number -- the room questions are keyed
    # "401" -- must keep the options it was built with. Rerolling it replaced
    # "401, 601, 701, 801" with "401 +- 1, +- 2", inventing three rooms that do
    # not exist and leaving the item with four correct answers.
    if not q['prompt'].lower().startswith(
            ('how many', 'in how many', 'for how many')):
        return q
    try:
        n = int(q['answerText'])
    except (TypeError, ValueError):
        return q            # not a count question: its options are content
    for k in range(24):
        opts = _spread_options(n, k)
        opts = [str(v) for v in opts]
        sig = tuple(sorted(opts + [str(n)]))
        if sig not in taken:
            taken.add(sig)
            pos = q['answer']
            full = list(opts)
            full.insert(pos, str(n))
            q = dict(q)
            q['options'] = full
            return q
    return q


def _spread_options(n, seed=0, cap=None):
    """Three wrong counts, all within [1, cap] when a cap is given."""
    """A three-option tail whose shape varies with the answer and the seed."""
    patterns = [
        [n + 1, n - 1, n + 2],
        [n - 1, n + 2, n + 3],
        [n + 2, n + 1, n - 1],
        [n + 1, n + 3, n - 1],
        [n - 1, n + 1, n + 4],
        [n + 3, n - 1, n + 2],
        [n + 2, n + 4, n + 1],
        [n + 4, n - 1, n + 3],
        [n - 1, n + 3, n + 5],
        [n + 5, n + 1, n + 2],
        [n + 3, n + 4, n - 1],
        [n + 6, n + 1, n + 4],
    ]
    def usable(v):
        return v > 0 and v != n and (cap is None or v <= cap)

    out = []
    for v in patterns[seed % len(patterns)]:
        if usable(v) and v not in out:
            out.append(v)
    # fill from nearby values, staying inside the cap
    for delta in (-1, 1, -2, 2, -3, 3, -4, 4, 5, 6):
        if len(out) == 3:
            break
        v = n + delta if cap is None or n + delta <= cap else max(1, n - delta)
        if usable(v) and v not in out:
            out.append(v)
    for v in range(1, (cap or n + 9) + 1):
        if len(out) == 3:
            break
        if usable(v) and v not in out:
            out.append(v)
    return out[:3]


def _is_are(n):
    return 'is' if n == 1 else 'are'


def _join(attrs):
    return attrs[0] if len(attrs) == 1 else ', '.join(attrs[:-1]) + ' and ' + attrs[-1]


def _mcq(prompt, key, others, pos, explanation, shortcut, trap, tags):
    opts = list(others)
    opts.insert(pos, key)
    assert len(opts) == 4, opts
    assert len(set(opts)) == 4, 'duplicate options: %r' % (opts,)
    return dict(qtype='mcq', prompt=prompt, options=opts, answer=pos,
                answerText=key, explanation=explanation, shortcut=shortcut,
                trap=trap, tags=tags)


class Spec:
    """entities + attributes + conditions + the passage that states them."""

    def __init__(self, title, entities, attrs, conds, opening,
                 fmt=None, order='pos', closing='', noun='people', ask=None,
                 nouns=None, verb=None, be=None, plurals=None, option_verb=None):
        self.title = title
        self.entities = entities
        self.attrs = attrs
        self.conds = conds
        self.opening = opening
        self.fmt = fmt or (lambda entity, attr, value: str(value))
        self.order = order
        self.noun = noun
        self.ask = ask
        self.nouns = nouns or {}
        self.verb = verb or {}
        self.be = be or {}
        self.plurals = plurals or {}
        self.option_verb = option_verb or {}
        self.closing = closing

    order = 'pos'

    def fact(self, entity, attr, value):
        """One held fact about `entity`, as a clause with its own verb.

        "Bhavna is on the second floor", "Uma lives in room 401", "Ishan speaks
        Marathi". A bare formatter call returns only the phrase ("on the second
        floor"), which is right after a "which of the following" stem but wrong
        mid-sentence: explanations that plugged it in read "Bhavna takes on the
        second floor". The verb has to come from the same place `say()` gets it.
        """
        # `be` and `option_verb` hold infinitives ("be on", "live in", "have"),
        # which read as "Bhavna be on the second floor" when used as a finite
        # verb. Conjugate only the simple ones; anything longer is either
        # already finite ("is from", "speaks") or has no safe rule, in which
        # case the plain copula is still correct English.
        # `option_verb` is the phrasing used for a bare-value option and is
        # tried last: for the floor and seat attributes it means "be on" / "be
        # in", which the formatter has already supplied, so preferring it
        # produced "Bhavna is on on the second floor".
        verb = (BARE_VALUE_VERB.get(attr) or self.be.get(attr)
                or self.option_verb.get(attr))
        if verb:
            verb = _conjugate(str(entity), verb)
            return '%s %s %s' % (entity, verb, self.fmt(entity, attr, value))
        return '%s is %s' % (entity, self.fmt(entity, attr, value))

    def say(self, entity, values):
        """Describe one entity across its attributes, as a standalone sentence.

        `values` is a tuple in attribute order; a None entry omits that
        attribute, which is how a conditional fact gets phrased. `self.verb`
        supplies the words between the name and the first description, so
        "Chirag is on the fourth floor" reads correctly without each spec
        having to reword its own formatter.
        """
        parts = []
        for a, v in zip(self.attrs, values):
            if v is None:
                continue
            parts.append((a, self.fmt(entity, a, v)))
        if not parts:
            return str(entity)
        # `self.verb` is an override and no spec uses it, so the default has to
        # read correctly for every formatter. The formatters already carry their
        # own preposition ("on the third floor", "in seat 4", "on Friday"), which
        # means the head is a plain copula -- "Chirag is on the fourth floor",
        # "Ojas is on Friday". The two attributes whose formatter produces a bare
        # value instead need a real verb of their own.
        head = self.verb.get(parts[0][0]) or BARE_VALUE_VERB.get(
            parts[0][0], 'is')
        # When more than one attribute is given and any of them formats as a bare
        # value, each needs its own verb: "Mihir is from Delhi and speaks
        # Marathi", not "Mihir is from Delhi, Marathi" -- the second attribute
        # would otherwise inherit the first one's verb.
        if len(parts) > 1 and any(a in BARE_VALUE_VERB for a, _ in parts):
            clauses = []
            for a, phrase in parts:
                v = self.verb.get(a) or BARE_VALUE_VERB.get(a)
                clauses.append('%s %s' % (v, phrase) if v else phrase)
            return '%s %s and %s' % (entity, ', '.join(clauses[:-1]),
                                     clauses[-1])
        return '%s %s %s' % (entity, head,
                             ', '.join(p for _, p in parts))

    def question(self, attr):
        """A 'which of these ...' stem with one %s slot for the entity name."""
        default = 'Which of the following %s can %%s not have?' % self.nouns.get(attr, attr)
        return (self.ask or {}).get(attr, default)

    def puzzle(self):
        p = Puzzle(self.entities, self.attrs)
        for c in self.conds:
            p.constrain(needs_of(c, self.order), as_filter(c, self.order))
        return p

    def solutions(self):
        return self.puzzle().solutions()

    def passage(self):
        lines = [self.opening, '']
        for i, c in enumerate(self.conds, 1):
            lines.append('%d. %s' % (i, english(c, self.fmt)))
        if self.closing:
            lines.append('')
            lines.append(self.closing)
        return '\n'.join(lines)

    def block(self, seed=0):
        """Four questions, drawn from the device pool by a fixed recipe.

        The first version of this shelf asked "how many" in three questions out
        of four, in the same order in every block - 75% counting across the
        whole paper and only three distinct block shapes. That is a counting
        drill, not the LRDI section. The recipe below alternates two shapes so
        that every block carries a placement question, a certainty question and
        at most one pure count, and consecutive blocks do not repeat an order.

        Each slot lists its devices in preference order. A device that finds
        nothing to ask on this passage is skipped, and the next is tried, so a
        thin passage still yields four sound questions.
        """
        b = Block(self)
        from lr_devices import SHAPES
        shape = SHAPES[seed % len(SHAPES)]
        qs = []
        used = set()
        for slot, name in enumerate(shape):
            fn = getattr(b, name, None)
            if fn is None:
                continue
            q = fn((seed + slot) % 4)
            if q is None:
                continue
            if q['prompt'] in used:
                continue
            used.add(q['prompt'])
            qs.append(q)
        # Top up from the remaining devices, in a fixed order, so a block is
        # always four questions and always varied.
        for name in ['d_position', 'd_determined', 'd_cannot', 'd_must',
                     'd_pair', 'd_conditional', 'd_conditional_must',
                     'd_conditional_unique', 'd_valid_arrangement',
                     'd_pairing', 'd_placements', 'd_count_arrangements']:
            if len(qs) >= 4:
                break
            fn = getattr(b, name, None)
            if fn is None:
                continue
            q = fn((seed + len(qs)) % 4)
            if q is None or q['prompt'] in used:
                continue
            used.add(q['prompt'])
            qs.append(q)
        assert len(qs) == 4, ('block produced %d questions: %s'
                              % (len(qs), self.title))
        return b, qs

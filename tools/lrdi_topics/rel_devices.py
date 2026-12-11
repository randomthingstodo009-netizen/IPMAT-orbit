"""Question devices for the Blood Relations and Directions shelves.

Both shelves share one shape: a passage that states a small structure -- a family,
or a walk -- and then several questions asked of that one structure. Rohtak 2019
and Rohtak 2020 both do this ("A is B's sister... how is D related to F"; "Saurabh
walks 80 metres south..."), and both reuse the structure across two or three
questions.

Every key is a query against `rel_model`: a walk over the tree, or a vector sum.
Nothing is typed by hand.
"""

import rel_model as R


def mcq(prompt, correct, wrongs, explanation, shortcut, trap, tags):
    opts = []
    for o in [correct] + list(wrongs):
        if o not in opts:
            opts.append(o)
    assert len(opts) == 4, 'need 4 distinct options, got %r' % (opts,)
    k = sum(ord(c) * (i + 1) for i, c in enumerate(prompt)) % 4
    if k:
        opts = opts[k:] + opts[:k]
    return {'qtype': 'mcq', 'prompt': prompt, 'options': opts,
            'answer': opts.index(correct), 'explanation': explanation,
            'shortcut': shortcut, 'trap': trap, 'tags': tags}


# ==========================================================================
# blood relations
# ==========================================================================
GENDER_WORD = {'m': ('he', 'his', 'him'), 'f': ('she', 'her', 'her')}


def relation_item(fam, a, b, statement_text=''):
    """'How is A related to B?' -- the answer is walked out of the tree."""
    rel = fam.relationship(a, b)
    assert fam.relation_is_unique(a, b), 'ambiguous relation %s/%s' % (a, b)
    # Distractors are the mistakes this question actually invites: the same word
    # in the other gender, and the two words one step out on the same chain. A
    # list of unrelated nouns ("niece / brother / sister / father") tests nothing
    # except whether the reader knows the key, which is not what a distractor is
    # for.
    OPPOSITE = {'brother': 'sister', 'sister': 'brother', 'father': 'mother',
                'mother': 'father', 'son': 'daughter', 'daughter': 'son',
                'uncle': 'aunt', 'aunt': 'uncle', 'nephew': 'niece',
                'niece': 'nephew', 'grandfather': 'grandmother',
                'grandmother': 'grandfather', 'grandson': 'granddaughter',
                'granddaughter': 'grandson', 'great-grandfather': 'great-grandmother',
                'great-grandmother': 'great-grandfather',
                'great-grandson': 'great-granddaughter',
                'great-granddaughter': 'great-grandson',
                'cousin': 'sibling'}
    NEAR = {'brother': ['cousin', 'uncle'], 'sister': ['cousin', 'aunt'],
            'father': ['uncle', 'grandfather'], 'mother': ['aunt', 'grandmother'],
            'son': ['nephew', 'grandson'], 'daughter': ['niece', 'granddaughter'],
            'uncle': ['cousin', 'father'], 'aunt': ['cousin', 'mother'],
            'nephew': ['cousin', 'son'], 'niece': ['cousin', 'daughter'],
            'grandfather': ['father', 'uncle'],
            'grandmother': ['mother', 'aunt'],
            'grandson': ['son', 'nephew'],
            'granddaughter': ['daughter', 'niece'],
            'cousin': ['brother', 'uncle', 'nephew'],
            'great-grandfather': ['grandfather', 'father'],
            'great-grandmother': ['grandmother', 'mother'],
            'great-grandson': ['grandson', 'son'],
            'great-granddaughter': ['granddaughter', 'daughter']}
    # A fixed three-word list per relation put the same four options on every
    # item about that relation. The pool is the same, but *which* three are chosen
    # moves with the pair, so two questions in a paper do not print the same
    # choice list in the same order.
    pool = [OPPOSITE.get(rel)] + NEAR[rel] + [
        'cousin', 'uncle', 'aunt', 'nephew', 'niece', 'brother', 'sister',
        'son', 'daughter', 'father', 'mother']
    pool = [w for w in pool if w and w != 'sibling' and w != rel]
    seen, ordered = set(), []
    for w in pool:
        if w not in seen:
            seen.add(w)
            ordered.append(w)
    off = sum(ord(c) for c in a + b) % len(ordered)
    ordered = ordered[off:] + ordered[:off]
    wrongs = ordered[:3]
    assert len(wrongs) >= 3, 'not enough distractors for %r: %r' % (rel, wrongs)
    anc_a, anc_b = fam.ancestors(a), fam.ancestors(b)
    common = set(anc_a) & set(anc_b)
    if a in anc_b:
        chain = ('%s is %d generation%s above %s.'
                 % (a, anc_b[a], '' if anc_b[a] == 1 else 's', b))
    elif b in anc_a:
        chain = ('%s is %d generation%s below %s.'
                 % (a, anc_a[b], '' if anc_a[b] == 1 else 's', b))
    else:
        # A tie between the two parents who sit at the same distance (Ram and
        # Sita are both two above every grandchild) was resolved by `min` over a
        # *set*, i.e. by Python's per-process string hash: the emitted file
        # changed between runs of the same code. The tie-break is spelled out --
        # nearest first, then the woman, then the name -- so the passage a
        # candidate reads is the same on every build.
        best = min(common, key=lambda c: (anc_a[c] + anc_b[c], anc_a[c],
                                          fam.people[c].gender != 'f', c))
        # both people are *below* the common ancestor, so both counts are "up".
        # The earlier wording said "down to B", which is false whenever B also
        # sits below the ancestor -- which is every cousin, aunt and nephew case.
        chain = ('The nearest common ancestor is %s: %d generation%s up from %s, '
                 'and %d generation%s up from %s.'
                 % (best, anc_a[best], '' if anc_a[best] == 1 else 's', a,
                    anc_b[best], '' if anc_b[best] == 1 else 's', b))
    return mcq(
        'How is %s related to %s?' % (a, b),
        rel, wrongs,
        '%s %sSo %s is %s %s of %s.'
        % (chain, (statement_text.strip() + ' ') if statement_text.strip() else '',
           a, 'the' if rel not in ('cousin',) else 'a', rel, b),
        'Walk up to the nearest common ancestor, then count the steps down. The '
        'gender of the person asked about decides the word.',
        'Counting the generations on one side only. A cousin needs two steps up '
        'and two down, an uncle one up and one down.',
        ['DEDUCE'])


def gender_item(fam, name):
    """'What is X's gender?' -- answerable only when the clues force it."""
    p = fam.people[name]
    return mcq(
        'What is the gender of %s?' % name,
        'Male' if p.gender == 'm' else 'Female',
        ['Female' if p.gender == 'm' else 'Male', 'Cannot be determined',
         'Either, from the clues given'],
        'The clue that places %s uses a gendered word -- "%s" -- so the gender '
        'follows from the noun and nothing else is needed.'
        % (name, 'brother/son/father' if p.gender == 'm'
           else 'sister/daughter/mother'),
        'Read the noun, not the name. A name says nothing about gender.',
        'Guessing from the name. These items only work if the noun decides it.',
        ['DEDUCE'])


# ==========================================================================
# directions
# ==========================================================================
def direction_item(start, moves, ask, unit='km'):
    """`ask` is 'direction' (from the start), 'distance', or 'facing'."""
    x, y, facing = R.walk(start, moves)
    q_seed = '%s|%r' % (start, moves)
    if ask == 'direction':
        correct = R.quadrant_of(x, y)
        wrongs = _wrong_dirs(x, y, correct, q_seed)
        return mcq(
            _walk_prompt(start, moves, 'In which direction is the person now from '
                                       'the starting point?', unit),
            correct, wrongs,
            'Add the legs as vectors rather than measuring the path: the net '
            'displacement is (%d, %d), which is %d %s and %d %s of the start. '
            'That puts the finishing point %s of the start.'
            % (x, y, abs(x), 'east' if x > 0 else 'west', abs(y),
               'north' if y > 0 else 'south', correct),
            'Track one (east, north) pair. A right turn from north is east; from '
            'south it is west.',
            'Adding the distances instead of the directions. Two 5 km legs in '
            'opposite directions cancel.',
            ['DEDUCE'])
    if ask == 'distance':
        d = R.distance(x, y)
        return mcq(
            _walk_prompt(start, moves, 'How far is the person from the starting '
                                       'point?', unit),
            '%d %s' % (d, unit),
            ['%d %s' % (d + 5, unit), '%d %s' % (d - 5 if d > 5 else d + 10, unit),
             '%d %s' % (abs(x) + abs(y) if (abs(x) + abs(y)) != d else d + 15,
                        unit)],
            'The net displacement is (%d, %d), so the straight-line distance is '
            'the square root of %d + %d = %d, which is %d %s.'
            % (x, y, x * x, y * y, x * x + y * y, d, unit),
            'Straight-line distance is the hypotenuse of the east and north '
            'components, not the sum of the legs walked.',
            'Adding the leg lengths. That is the distance walked, not the distance '
            'from the start.',
            ['COUNT'])
    raise AssertionError('unknown ask %r' % (ask,))


def walk_text(start, moves, unit='km'):
    """The walk as one sentence, exported so a block can print it as a passage."""
    """One sentence naming each leg and each turn, in order.

    The earlier version joined legs with commas and produced "turns right, then
    walks, 3 km, turns left". A walk is easier to follow written as a plain
    sequence, which is how the papers write it too.
    """
    parts = ['A person starts facing %s' % start.lower()]
    for i, (dist, turn_after) in enumerate(moves):
        parts.append(('and walks %d %s' if i == 0 else 'walks %d %s')
                     % (dist, unit))
        if turn_after:
            parts.append('turns %s,' % turn_after)
    text = ' '.join(parts)
    # "walks 80 km turns right," reads as one leg; the comma before a turn and the
    # full stop at the end are what make the sequence legible.
    text = text.replace(' ' + unit + ' turns', ' ' + unit + ', then turns')
    text = text.replace(' ' + unit + ' walks', ' ' + unit + ', then walks')
    return text.capitalize() + '.'


ALL_DIRS = ['North', 'North-East', 'East', 'South-East', 'South', 'South-West',
            'West', 'North-West']


def _wrong_dirs(x, y, correct, seed, k=3):
    """The k wrong directions this walk actually invites.

    The first two are real slips: flipping one axis is what happens when a turn
    is taken the wrong way, flipping both is what happens when the walk is traced
    backwards. The third is drawn from the rest of the compass by a hash of the
    walk, because a four-direction option set has only four rotations: ten facing
    questions in one block would otherwise have to repeat a choice list, so the
    sets themselves have to differ.
    """
    cands = []
    for mx, my in ((-x, y), (x, -y), (-x, -y)):
        if (mx, my) != (0, 0):
            cands.append(R.quadrant_of(mx, my))
    out = []
    for c in cands:
        if c and c != correct and c not in out:
            out.append(c)
        if len(out) == 2:
            break
    rest = [d for d in ALL_DIRS if d != correct and d not in out]
    if rest:
        off = sum(ord(ch) for ch in seed) % len(rest)
        out.append(rest[off])
    for extra in ALL_DIRS:
        if len(out) == k:
            break
        if extra != correct and extra not in out:
            out.append(extra)
    return out[:k]


def axis_item(start, moves, unit='km'):
    """'How far is the person from the start, and in which direction?'

    Four-leg walks in the papers usually end on one of the two axes, so the
    answer is a distance and a compass word together: "140 metres, South". A
    quadrant-only key would be unfair here -- the walk has not ended South-West,
    it has ended due south.
    """
    x, y, facing = R.walk(start, moves)
    d = R.distance(x, y)
    assert (x == 0) != (y == 0), 'walk ends off the axes: (%d, %d)' % (x, y)
    correct = '%d %s, %s' % (d, unit, R.quadrant_of(x, y))
    return mcq(
        _walk_prompt(start, moves, 'How far is the person from the starting '
                                   'point, and in which direction?', unit),
        correct,
        ['%d %s, %s' % (d, unit, other)
         for other in _wrong_dirs(x, y, R.quadrant_of(x, y), '%s|%r' % (start, moves))],
        'The legs cancel along one axis and add along the other: the net '
        'displacement is (%d, %d), which is %d %s due %s.'
        % (x, y, d, unit, R.quadrant_of(x, y)),
        'Watch for a pair of legs in opposite directions: once they cancel, only '
        'the remaining axis has to be measured.',
        'Reporting the distance walked. Opposite legs cancel, so the distance '
        'from the start is smaller than the total walked.',
        ['COUNT'])


def _walk_prompt(start, moves, question, unit='km'):
    """The walk sentence with the question attached."""
    return walk_text(start, moves, unit) + ' ' + question


def _facing_why(start, moves, facing):
    """Why the final heading is what it is, counted from the turns in this walk."""
    i = ['North', 'East', 'South', 'West'].index(start)
    net = 0
    for _, side in moves:
        net += 1 if side == 'right' else (-1 if side == 'left' else 0)
    net %= 4
    turns = sum(1 for _, side in moves if side)
    return ('Only turns move the facing, never distances: this walk has %d turn%s, '
            'which is a net %s. Starting from %s, that leaves the person facing %s.'
            % (turns, '' if turns == 1 else 's',
               {0: 'zero quarter-turns (the turns cancel)',
                1: 'quarter-turn to the right',
                2: 'half-turn',
                3: 'quarter-turn to the left'}[net],
               start, facing))


def facing_item(start, moves, unit='km'):
    """Which way is the person facing at the end -- the third thing papers ask."""
    x, y, facing = R.walk(start, moves)
    wrongs = _wrong_dirs(0, 1, facing, '%s|%r' % (start, moves))
    return mcq(
        _walk_prompt(start, moves, 'In which direction is the person facing at '
                                   'the end?', unit),
        facing, wrongs,
        _facing_why(start, moves, facing),
        'Only the number and side of the turns matter for facing; distances never do.',
        'Following the path instead of the turns. Distances cannot change facing.',
        ['DEDUCE'])


def break_option_ties(blocks):
    """Rotate duplicate option orders so no paper prints one choice list twice.

    Two genuinely different questions can still end up with the same four
    options and the key in the same slot -- asked of "Priya to Mohan" and "Priya
    to Gita", the same three words are plausible. The probe treats that as one
    question asked twice, and it is right to: a candidate flipping pages sees an
    identical choice list. Rotating the options is free and keeps the key where
    the answer actually is.
    """
    seen = {}
    for _, items, *_ in blocks:
        for q in items:
            sig = '|'.join(sorted(q['options']))
            key = q['options'][q['answer']]
            for rot in range(4):
                trial = q['options'][rot:] + q['options'][:rot]
                tag = (sig, trial.index(key))
                if tag not in seen:
                    q['options'] = trial
                    q['answer'] = trial.index(key)
                    seen[tag] = q['prompt']
                    break
            else:
                raise AssertionError('four identical option orders: %r'
                                     % q['prompt'])
    return blocks

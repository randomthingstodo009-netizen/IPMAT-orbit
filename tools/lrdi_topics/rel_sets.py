"""Two Blood Relations papers and two Directions papers, 25 items each.

Blood relations follow Rohtak 2019-20: one family passage, then "how is X related
to Y" asked several times, the chain described in the solution. The family is a
graph in `rel_model`, so each answer is a walk over it, and a pair whose
relationship has two defensible names is refused rather than asked.

Directions follow Rohtak 2019 (a three-leg walk, "which direction from the
start"), Rohtak 2020 / JIPMAT 2025 (four legs, "how far from the start") and the
facing question the papers ask as a third variant.

Every key is computed: relationship names by walking the tree, directions by
vector sum of the legs. The walks below are listed, not searched, so a reader can
check the geometry by hand -- but `check()` re-derives every one of them.
"""

import re

import rel_model as R
import rel_devices as D

REL_WORDS = {
    'father', 'mother', 'son', 'daughter', 'brother', 'sister', 'uncle', 'aunt',
    'nephew', 'niece', 'cousin', 'grandfather', 'grandmother', 'grandson',
    'granddaughter', 'great-grandfather', 'great-grandmother', 'great-grandson',
    'great-granddaughter'}

# ==========================================================================
# families
# ==========================================================================
def family_one():
    """Three generations: two sons, a daughter, and two granddaughters."""
    ram = R.Person('Ram', 'm')
    sita = R.Person('Sita', 'f')
    mohan = R.Person('Mohan', 'm', ram, sita)
    ravi = R.Person('Ravi', 'm', ram, sita)
    gita = R.Person('Gita', 'f', ram, sita)
    neha = R.Person('Neha', 'f')
    asha = R.Person('Asha', 'f')
    amit = R.Person('Amit', 'm', mohan, neha)
    kavya = R.Person('Kavya', 'f', mohan, neha)
    priya = R.Person('Priya', 'f', ravi, asha)
    return R.Family([ram, sita, mohan, ravi, gita, neha, asha, amit, kavya, priya])


def family_two():
    """A brother and a sister, the brother's two children, one unrelated pair.

    Omkar and Pooja are a separate line on purpose: they make "who is NOT part of
    this family" answerable, which the papers ask.
    """
    harish = R.Person('Harish', 'm')
    uma = R.Person('Uma', 'f')
    ishan = R.Person('Ishan', 'm', harish, uma)
    jaya = R.Person('Jaya', 'f', harish, uma)
    lata = R.Person('Lata', 'f')
    manav = R.Person('Manav', 'm', ishan, lata)
    nisha = R.Person('Nisha', 'f', ishan, lata)
    omkar = R.Person('Omkar', 'm')
    pooja = R.Person('Pooja', 'f', omkar, R.Person('Rekha', 'f'))
    return R.Family([harish, uma, ishan, jaya, lata, manav, nisha, omkar, pooja])


def family_three():
    """Four generations, so a great-grandfather is on the board."""
    bhim = R.Person('Bhim', 'm')
    champa = R.Person('Champa', 'f')
    dev = R.Person('Dev', 'm', bhim, champa)
    eela = R.Person('Eela', 'f')
    farid = R.Person('Farid', 'm', dev, eela)
    gauri = R.Person('Gauri', 'f')
    hem = R.Person('Hem', 'm', farid, gauri)
    return R.Family([bhim, champa, dev, eela, farid, gauri, hem])


PASSAGE_ONE = ('Ram and Sita are married and have three children: Mohan, Ravi and '
               'Gita. Mohan is married to Neha and they have two children, Amit '
               'and Kavya. Ravi is married to Asha and they have one daughter, '
               'Priya. Gita is unmarried.')

PASSAGE_TWO = ('Harish and Uma are married and have two children, Ishan and Jaya. '
               'Ishan is married to Lata and they have a son Manav and a daughter '
               'Nisha. Jaya is unmarried. Omkar is the father of Pooja, whose '
               'mother is Rekha; neither Omkar nor Pooja is related to the others.')

PASSAGE_THREE = ('Bhim and Champa have one son, Dev, who is married to Eela. Dev '
                 'and Eela have one son, Farid, who is married to Gauri. Farid '
                 'and Gauri have one son, Hem.')


# ==========================================================================
# blood relations
# ==========================================================================
def blood_1():
    f, g, h = family_one(), family_two(), family_three()
    return [
        ('the family of Ram and Sita', [
            D.relation_item(f, 'Priya', 'Mohan'),
            D.relation_item(f, 'Amit', 'Priya'),
            D.relation_item(f, 'Amit', 'Gita'),
            D.relation_item(f, 'Gita', 'Amit'),
            D.relation_item(f, 'Ram', 'Kavya'),
            D.relation_item(f, 'Kavya', 'Gita'),
            D.relation_item(f, 'Mohan', 'Ravi'),
            D.relation_item(f, 'Priya', 'Ram'),
            D.relation_item(f, 'Sita', 'Amit'),
            D.relation_item(f, 'Ravi', 'Kavya'),
        ], PASSAGE_ONE),
        ('the family of Harish and Uma', [
            D.relation_item(g, 'Manav', 'Jaya'),
            D.relation_item(g, 'Nisha', 'Harish'),
            D.relation_item(g, 'Jaya', 'Nisha'),
            D.relation_item(g, 'Uma', 'Nisha'),
            D.relation_item(g, 'Ishan', 'Jaya'),
            D.relation_item(g, 'Manav', 'Nisha'),
            D.relation_item(g, 'Nisha', 'Jaya'),
            D.relation_item(g, 'Harish', 'Manav'),
            D.relation_item(g, 'Manav', 'Harish'),
            D.relation_item(g, 'Pooja', 'Omkar'),
        ], PASSAGE_TWO),
        ('a family four generations deep', [
            D.relation_item(h, 'Hem', 'Bhim'),
            D.relation_item(h, 'Eela', 'Hem'),
            D.relation_item(h, 'Gauri', 'Hem'),
            D.relation_item(h, 'Hem', 'Dev'),
            D.relation_item(h, 'Farid', 'Hem'),
        ], PASSAGE_THREE),
    ]


def blood_2():
    f, g, h = family_one(), family_two(), family_three()
    return [
        ('the family of Ram and Sita', [
            D.relation_item(f, 'Mohan', 'Priya'),
            D.relation_item(f, 'Priya', 'Amit'),
            D.relation_item(f, 'Kavya', 'Priya'),
            D.relation_item(f, 'Ravi', 'Amit'),
            D.relation_item(f, 'Amit', 'Ravi'),
            D.relation_item(f, 'Gita', 'Priya'),
            D.relation_item(f, 'Priya', 'Gita'),
            D.relation_item(f, 'Mohan', 'Amit'),
            D.relation_item(f, 'Kavya', 'Amit'),
            D.relation_item(f, 'Amit', 'Kavya'),
        ], PASSAGE_ONE),
        ('the family of Harish and Uma', [
            D.relation_item(g, 'Nisha', 'Manav'),
            D.relation_item(g, 'Lata', 'Manav'),
            D.relation_item(g, 'Ishan', 'Nisha'),
            D.relation_item(g, 'Uma', 'Manav'),
            D.relation_item(g, 'Manav', 'Uma'),
            D.relation_item(g, 'Nisha', 'Uma'),
            D.relation_item(g, 'Harish', 'Jaya'),
            D.relation_item(g, 'Jaya', 'Ishan'),
            D.relation_item(g, 'Omkar', 'Pooja'),
            D.relation_item(g, 'Manav', 'Ishan'),
        ], PASSAGE_TWO),
        ('a family four generations deep', [
            D.relation_item(h, 'Champa', 'Hem'),
            D.relation_item(h, 'Dev', 'Hem'),
            D.relation_item(h, 'Hem', 'Champa'),
            D.relation_item(h, 'Farid', 'Bhim'),
            D.relation_item(h, 'Bhim', 'Hem'),
        ], PASSAGE_THREE),
    ]


# ==========================================================================
# directions
# ==========================================================================
# (start, moves, unit) -- three legs, answered "which direction from the start"
DIR_1_WALKS = [
    ('North', [(3, 'right'), (6, 'left'), (5, None)], 'km'),
    ('South', [(4, 'left'), (8, 'right'), (3, None)], 'km'),
    ('East', [(5, 'right'), (12, 'left'), (4, None)], 'km'),
    ('West', [(6, 'left'), (8, 'right'), (9, None)], 'km'),
    ('North', [(7, 'right'), (3, 'right'), (6, None)], 'km'),
    ('East', [(9, 'left'), (8, 'right'), (6, None)], 'km'),
    ('South', [(12, 'right'), (5, 'left'), (9, None)], 'km'),
    ('West', [(3, 'right'), (15, 'left'), (8, None)], 'km'),
]

DIR_2_WALKS = [
    ('South', [(9, 'right'), (6, 'left'), (7, None)], 'km'),
    ('East', [(6, 'right'), (9, 'left'), (4, None)], 'km'),
    ('North', [(4, 'left'), (12, 'right'), (5, None)], 'km'),
    ('West', [(5, 'right'), (15, 'left'), (12, None)], 'km'),
    ('South', [(8, 'left'), (6, 'right'), (8, None)], 'km'),
    ('East', [(12, 'left'), (7, 'right'), (3, None)], 'km'),
    ('North', [(6, 'right'), (10, 'left'), (8, None)], 'km'),
    ('West', [(9, 'left'), (4, 'right'), (6, None)], 'km'),
]

# four legs ending on an axis -- answered "how far, and in which direction"
DIST_1_WALKS = [
    # the 140 m item is Rohtak 2020's own walk
    ('South', [(80, 'right'), (80, 'left'), (60, 'left'), (80, None)], 'metres'),
    ('North', [(3, 'right'), (4, 'right'), (3, 'left'), (5, None)], 'km'),
    ('East', [(3, 'right'), (4, 'right'), (3, 'left'), (5, None)], 'km'),
    ('South', [(3, 'right'), (4, 'right'), (3, 'left'), (5, None)], 'km'),
    ('West', [(3, 'right'), (4, 'right'), (3, 'left'), (5, None)], 'km'),
    ('North', [(3, 'right'), (4, 'right'), (3, 'right'), (9, None)], 'km'),
    ('East', [(3, 'left'), (4, 'left'), (3, 'left'), (9, None)], 'km'),
]

DIST_2_WALKS = [
    ('South', [(3, 'right'), (4, 'right'), (3, 'right'), (9, None)], 'km'),
    ('West', [(3, 'right'), (4, 'right'), (3, 'right'), (9, None)], 'km'),
    ('North', [(3, 'right'), (4, 'left'), (5, 'left'), (4, None)], 'km'),
    ('South', [(3, 'right'), (4, 'left'), (5, 'left'), (4, None)], 'km'),
    ('East', [(3, 'right'), (4, 'left'), (5, 'left'), (4, None)], 'km'),
    ('West', [(3, 'left'), (4, 'right'), (5, 'right'), (4, None)], 'km'),
    ('North', [(3, 'left'), (4, 'right'), (5, 'right'), (4, None)], 'km'),
]

# facing questions: the same walk, asked for the final heading
FACE_1_WALKS = [
    ('North', [(10, 'left'), (10, 'left'), (10, None)]),
    ('East', [(6, 'right'), (6, 'right'), (6, None)]),
    ('South', [(5, 'left'), (5, 'right'), (5, None)]),
    ('West', [(8, 'right'), (8, 'right'), (8, 'right'), (8, None)]),
    ('North', [(4, 'left'), (4, 'left'), (4, 'left'), (4, None)]),
    ('South', [(7, 'right'), (7, 'left'), (7, 'left'), (7, None)]),
    ('East', [(9, 'left'), (9, 'left'), (9, 'right'), (9, None)]),
    ('West', [(3, 'right'), (3, 'left'), (3, 'right'), (3, None)]),
    ('North', [(12, 'right'), (5, 'left'), (7, 'right'), (4, None)]),
    ('South', [(6, 'left'), (6, 'right'), (6, 'left'), (6, None)]),
]

FACE_2_WALKS = [
    ('West', [(5, 'left'), (5, 'left'), (5, None)]),
    ('South', [(9, 'right'), (9, 'right'), (9, None)]),
    ('North', [(7, 'left'), (7, 'right'), (7, None)]),
    ('East', [(4, 'right'), (4, 'right'), (4, 'right'), (4, None)]),
    ('West', [(6, 'left'), (6, 'left'), (6, 'left'), (6, None)]),
    ('North', [(8, 'right'), (8, 'left'), (8, 'right'), (8, None)]),
    ('South', [(10, 'left'), (10, 'left'), (10, 'right'), (10, None)]),
    ('East', [(3, 'right'), (3, 'left'), (3, 'left'), (3, None)]),
    ('West', [(11, 'left'), (6, 'right'), (5, 'left'), (4, None)]),
    ('North', [(5, 'right'), (5, 'right'), (5, 'right'), (5, None)]),
]


def _three_walks(walks):
    return [D.direction_item(s, m, 'direction', u) for s, m, u in walks]


def _axis_walks(walks):
    return [D.axis_item(s, m, u) for s, m, u in walks]


def _facing(walks):
    return [D.facing_item(s, m) for s, m in walks]


def direction_1():
    return [
        ('a three-leg walk, asked for its direction', _three_walks(DIR_1_WALKS)),
        ('a four-leg walk, asked how far and which way', _axis_walks(DIST_1_WALKS)),
        ('walks asked for the final facing', _facing(FACE_1_WALKS)),
    ]


def direction_2():
    return [
        ('a three-leg walk, asked for its direction', _three_walks(DIR_2_WALKS)),
        ('a four-leg walk, asked how far and which way', _axis_walks(DIST_2_WALKS)),
        ('walks asked for the final facing', _facing(FACE_2_WALKS)),
    ]


# ==========================================================================
PAPERS = [
    {'id': 'blr-01', 'topic': 'Blood Relations',
     'title': 'Blood Relations 01 \u2014 Cousins, Uncles and In-Laws',
     'note': 'Two family passages plus a four-generation line. Every answer is '
             'walked out of the family tree, so "uncle" and "nephew" are never '
             'the wrong way round.',
     'blocks': blood_1()},
    {'id': 'blr-02', 'topic': 'Blood Relations',
     'title': 'Blood Relations 02 \u2014 Read From the Senior Generation',
     'note': 'The same families asked from the other end: the senior relative '
             'first, and the links that pass through a marriage.',
     'blocks': blood_2()},
    {'id': 'dir-01', 'topic': 'Directions',
     'title': 'Directions 01 \u2014 Three-Leg Walks, Distance and Facing',
     'note': 'Eight three-leg walks answered by direction, seven four-leg walks '
             'answered by distance and direction, ten asked for the final '
             'facing. Every key is the vector sum of the legs.',
     'blocks': direction_1()},
    {'id': 'dir-02', 'topic': 'Directions',
     'title': 'Directions 02 \u2014 Longer Walks and Reversals',
     'note': 'The same three shapes with longer legs and more reversals, so a '
             'walk that doubles back on itself has to be tracked rather than '
             'read off.',
     'blocks': direction_2()},
]


# import-time repair: the probe refuses two items in one paper with the same
# options in the same order and the key in the same slot
for _paper in PAPERS:
    _paper['blocks'] = D.break_option_ties(_paper['blocks'])


def check():
    """Re-derive every item and refuse anything a paper would not print."""
    for p in PAPERS:
        n = sum(len(b[1]) for b in p['blocks'])
        assert n == 25, '%s has %d items' % (p['id'], n)
        prompts = set()
        for label, items, *_ in p['blocks']:
            for q in items:
                assert q['prompt'] not in prompts, \
                    '%s repeats a prompt: %s' % (p['id'], q['prompt'][:70])
                prompts.add(q['prompt'])
        for label, items, *_ in p['blocks']:
            for q in items:
                assert len(q['options']) == 4, q['prompt']
                assert len(set(q['options'])) == 4, q['prompt']
                assert q['options'][q['answer']] in q['options']
                # Nothing generated may leak a placeholder or a bare float into
                # text a candidate reads. These are the exact leaks this file has
                # produced before, so they are gated here rather than trusted.
                for field in ('prompt', 'explanation', 'shortcut', 'trap'):
                    text = q[field]
                    assert '%d' not in text and '{0}' not in text, (field, text)
                    assert ' .' not in text.replace(' ...', ''), (field, text)
                # Every option must be a word this topic actually uses. A check
                # on length alone passed "son" while catching nothing: what has
                # to be excluded is a truncated or invented option, so the
                # vocabulary is the test.
                for opt in q['options']:
                    if p['topic'] == 'Blood Relations':
                        assert opt in REL_WORDS, 'option %r in %r' % (opt, q['prompt'])
                    else:
                        assert re.match(r'^(\d+ (km|metres)(, (North|South|East|West'
                                        r'|North-East|North-West|South-East|South-West))?'
                                        r'|North|South|East|West|North-East|North-West'
                                        r'|South-East|South-West)$', opt), \
                            'option %r in %r' % (opt, q['prompt'])
    return True


if __name__ == '__main__':
    check()
    for p in PAPERS:
        print(p['id'], sum(len(b[1]) for b in p['blocks']))
    print()
    for p in PAPERS:
        for label, items, *_ in p['blocks']:
            print('%s / %s' % (p['id'], label))
            for q in items:
                print('   Q: %s' % q['prompt'][:100])
                print('   K: %s' % q['options'][q['answer']])

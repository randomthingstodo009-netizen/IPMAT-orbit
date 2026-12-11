"""The two Dice & Cubes papers.

Each block is one device worked on one solid -- a die at a table, a painted cube
of a stated side, a row of dice -- because that is how the papers themselves set
these questions: the same shape asked about from several angles in a row.

Twenty-five items per paper, every key a call on `dice_model`.
"""

import re

import dice_devices as D


def die_basics_1():
    return [
        ('one die on a table',
         [D.opposite_item(3),
          D.opposite_item(6),
          D.opposite_item(2),
          D.opposite_pair_item()]),
    ]


def die_corner_1():
    return [
        ('two faces given, the rest of the die follows',
         [D.third_face_item(2, 3),
          D.third_face_item(1, 2),
          D.visible_faces_item(1, 2),
          D.visible_faces_item(4, 6)]),
    ]


def cube_5_classes():
    return [
        ('a 5 cm cube, painted and cut',
         [D.cube_class_item(5, 3),
          D.cube_class_item(5, 2),
          D.cube_class_item(5, 1),
          D.cube_class_item(5, 0)]),
    ]


def cube_4():
    """A 4 cm cube, asked only about the whole block.

    For n = 4 the four class counts collide (corners and inside are both 8,
    edges and face centres are both 24), so a set of four "how many have exactly
    k faces" questions on it would be genuinely ambiguous to read. Asking about
    the total, the paint and the unpainted cubes avoids that while still using
    the cube everyone reaches for first.
    """
    return [
        ('a 4 cm cube, painted and cut',
         [D.cube_total_item(4),
          D.cube_paint_item(4),
          D.cube_none_item(4),
          # four is the one small cube whose four class counts collide, so ask
          # about the corners (8) and about the unpainted inside (8) as two
          # questions about the same number reached two different ways
          D.cube_class_item(4, 3),
          D.cube_class_item(4, 1),
          D.cube_paint_item(5)]),
    ]


def cube_small_1():
    return [
        ('a 3 cm cube, painted and cut',
         [D.cube_none_item(3), D.cube_total_item(5), D.cube_paint_item(3)]),
    ]


def stacks_1():
    return [
        ('dice in a line on a table',
         [D.stack_item(3, 2, 3),
          D.stack_item(4, 3, 4),
          D.hidden_pair_item(5, 4),
          D.hidden_pair_item(3, 2)]),
    ]


def dice_1():
    return (die_basics_1() + die_corner_1() + cube_5_classes() + cube_4() +
            cube_small_1() + stacks_1())


# ==========================================================================
def opposite_pair_2():
    return [
        ('which pair is opposite',
         [D.a_pair_item(2, 5)]),
    ]


def die_basics_2():
    return [
        ('one die on a table, a second set',
         [D.opposite_item(5),
          D.opposite_item(4),
          D.opposite_item(1)]),
    ]


def die_corner_2():
    return [
        ('two faces given, a second set',
         [D.third_face_item(1, 3),
          D.third_face_item(3, 5),
          D.third_face_item(4, 2),
          D.visible_faces_item(2, 3),
          D.visible_faces_item(5, 1)]),
    ]


def cube_3():
    return [
        ('a 3 cm cube, painted and cut',
         [D.cube_class_item(3, 3),
          D.cube_class_item(3, 2),
          D.cube_class_item(3, 1),
          D.cube_class_item(3, 0),
          D.cube_total_item(3),
          D.cube_paint_item(3)]),
    ]


def cube_6():
    return [
        ('a 6 cm cube, painted and cut',
         [D.cube_class_item(6, 2),
          D.cube_class_item(6, 1),
          D.cube_class_item(6, 0),
          D.cube_total_item(6),
          D.cube_paint_item(6),
          D.cube_none_item(5)]),
    ]


def stacks_2():
    return [
        ('dice in a line, a second set',
         [D.stack_item(5, 4, 5),
          D.stack_item(2, 1, 2),
          D.hidden_pair_item(6, 5),
          D.hidden_pair_item(4, 3)]),
    ]


def dice_2():
    return (opposite_pair_2() + die_basics_2() + die_corner_2() + cube_3() +
            cube_6() + stacks_2())


PAPERS = [
    {'id': 'dce-01', 'topic': 'Dice & Cubes', 'title': 'Dice & Cubes \u2014 Paper 1',
     'minutes': 25, 'blocks': dice_1()},
    {'id': 'dce-02', 'topic': 'Dice & Cubes', 'title': 'Dice & Cubes \u2014 Paper 2',
     'minutes': 25, 'blocks': dice_2()},
]


# ==========================================================================
def check():
    for p in PAPERS:
        items = [q for b in p['blocks'] for q in b[1]]
        n = len(items)
        assert n == 25, '%s has %d items' % (p['id'], n)

        prompts = set()
        for q in items:
            # every item offers four different answers
            assert len(q['options']) == 4, '%s: %r' % (p['id'], q['options'])
            assert len(set(q['options'])) == 4, \
                '%s: repeated option %r' % (p['id'], q['options'])
            assert 0 <= q['answer'] < 4
            # the key is one of the options and the explanation exists
            assert q['options'][q['answer']], p['id']
            assert q['explanation'] and q['shortcut'] and q['trap'], p['id']
            # no build leftovers
            assert not re.search(r'%[ds]|\{\d\}', q['prompt']), q['prompt']
            for o in q['options']:
                assert not re.search(r'%[ds]|\{\d\}', o), o
                assert re.match(r'^\d+$|^\d+ and \d+$', o), \
                    '%s: option %r is not a number' % (p['id'], o)
            assert q['prompt'] not in prompts, '%s repeats a prompt' % p['id']
            prompts.add(q['prompt'])
        print(p['id'], n)


if __name__ == '__main__':
    for p in PAPERS:
        print(p['id'], sum(len(b[1]) for b in p['blocks']))
    check()
    for p in PAPERS:
        for title, qs in p['blocks']:
            print('\n%s / %s' % (p['id'], title))
            for q in qs:
                print('   %-96s %s' % (q['prompt'][:96], q['options'][q['answer']]))

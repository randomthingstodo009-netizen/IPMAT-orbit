"""The two Matrix / Attribute Assignment papers.

A paper alternates between the two things this shelf covers, which is what the
papers themselves do: one clue passage with five questions on it, then a numeric
table with questions on it, and so on. The clue passages are *solved for*: each
one is the clue set that leaves exactly one grid, found by the search in
`grid_model.solve_clues`, so the answers cannot drift from the clues.

Twenty-five items per paper.
"""

import re

import grid_devices as D
import grid_model as G


CAST_1 = (['Asha', 'Bhavna', 'Chetan', 'Devika'],
          ['Delhi', 'Mumbai', 'Kolkata', 'Chennai'],
          ['doctor', 'engineer', 'lawyer', 'teacher'])

CAST_2 = (['Farhan', 'Gauri', 'Hemant', 'Ira'],
          ['Pune', 'Jaipur', 'Lucknow', 'Bhopal'],
          ['pilot', 'chef', 'architect', 'journalist'])

# The second paper gets its own people, so that a candidate who has done paper one
# cannot carry a half-remembered grid into paper two.
CAST_3 = (['Jaya', 'Kabir', 'Lata', 'Manav'],
          ['Surat', 'Nagpur', 'Patna', 'Kochi'],
          ['surgeon', 'painter', 'clerk', 'lecturer'])

CAST_4 = (['Nisha', 'Omar', 'Priya', 'Rahul'],
          ['Indore', 'Ranchi', 'Goa', 'Agra'],
          ['dentist', 'farmer', 'singer', 'banker'])


def _puzzle(cast, rotate):
    """The puzzle for this cast, rotated so the two papers do not share a grid."""
    names, cities, professions = cast
    city = cities[rotate:] + cities[:rotate]
    prof = professions[rotate:] + professions[:rotate]
    target = {'City': dict(zip(names, city)),
              'Profession': dict(zip(names, prof))}
    return G.Puzzle(names, cities, professions,
                    G.solve_clues(target, names, cities, professions))


def passage_block(title, puzzle, tag):
    return [(title, D.assignment_block(puzzle, tag), puzzle.passage())]


# ==========================================================================
# paper 1
# ==========================================================================
def grid_1():
    g = G.NumberGrid([[4, 6, 8, 10],
                      [3, 5, 7, 9],
                      [5, 7, 9, 11],
                      [2, 4, 6, 8]])
    return [
        ('a table of numbers with a total missing',
         [D.matrix_blank_item(g, 1, 2),
          D.matrix_blank_item(g, 3, 0),
          D.matrix_row_item(g, 2),
          D.matrix_col_item(g, 1),
          D.matrix_cross_item(g, 0, 3)]),
    ]


def grid_2():
    g = G.NumberGrid([[6, 7, 8, 9],
                      [5, 6, 7, 8],
                      [9, 8, 7, 6],
                      [4, 5, 6, 7]])
    return [
        ('a second table, with a column total missing',
         [D.matrix_blank_item(g, 0, 1),
          D.matrix_blank_item(g, 2, 3),
          D.matrix_col_item(g, 2),
          D.matrix_row_item(g, 3),
          D.matrix_cross_item(g, 2, 0)]),
    ]


def extra_grid_1():
    """A third table, small enough to finish in a minute."""
    g = G.NumberGrid([[1, 2, 3, 4],
                      [4, 3, 2, 1],
                      [2, 3, 4, 5],
                      [3, 2, 1, 4]])
    return [
        ('a short table on small numbers',
         [D.matrix_blank_item(g, 2, 2),
          D.matrix_row_item(g, 1),
          D.matrix_col_item(g, 3),
          D.matrix_cross_item(g, 1, 1),
          D.matrix_blank_item(g, 3, 3)]),
    ]


def matrix_1():
    return (passage_block('the first group of four', _puzzle(CAST_1, 0), 'g1') +
            grid_1() +
            passage_block('a second group of four', _puzzle(CAST_2, 1), 'g1') +
            grid_2() + extra_grid_1())


# ==========================================================================
# paper 2
# ==========================================================================
def grid_3():
    g = G.NumberGrid([[7, 5, 3, 1],
                      [8, 6, 4, 2],
                      [6, 4, 2, 8],
                      [9, 7, 5, 3]])
    return [
        ('a table whose numbers fall as they cross',
         [D.matrix_blank_item(g, 2, 1),
          D.matrix_blank_item(g, 0, 0),
          D.matrix_row_item(g, 1),
          D.matrix_col_item(g, 3),
          D.matrix_cross_item(g, 3, 2)]),
    ]


def grid_4():
    g = G.NumberGrid([[2, 4, 6, 8],
                      [3, 6, 9, 12],
                      [5, 10, 15, 20],
                      [4, 8, 12, 16]])
    return [
        ('a table built from multiples',
         [D.matrix_blank_item(g, 2, 3),
          D.matrix_col_item(g, 0),
          D.matrix_row_item(g, 3),
          D.matrix_blank_item(g, 3, 1),
          D.matrix_cross_item(g, 1, 3)]),
    ]


def extra_grid_2():
    g = G.NumberGrid([[2, 5, 3, 6],
                      [6, 3, 5, 2],
                      [4, 4, 6, 5],
                      [5, 6, 2, 3]])
    return [
        ('a fourth table, on numbers of one and two digits',
         [D.matrix_blank_item(g, 1, 3),
          D.matrix_col_item(g, 1),
          D.matrix_row_item(g, 0),
          D.matrix_cross_item(g, 3, 0),
          D.matrix_blank_item(g, 2, 0)]),
    ]


def matrix_2():
    return (passage_block('a third group of four', _puzzle(CAST_3, 2), 'g2') +
            grid_3() +
            passage_block('a fourth group of four', _puzzle(CAST_4, 3), 'g2') +
            grid_4() + extra_grid_2())


PAPERS = [
    {'id': 'mtx-01', 'topic': 'Matrix / Attribute', 'title': 'Matrix / Attribute '
     '\u2014 Paper 1', 'minutes': 25, 'blocks': matrix_1()},
    {'id': 'mtx-02', 'topic': 'Matrix / Attribute', 'title': 'Matrix / Attribute '
     '\u2014 Paper 2', 'minutes': 25, 'blocks': matrix_2()},
]




def _dedupe(paper):
    """Rotate options so no two items share an option set *and* a key position.

    Two questions about one cast of four people legitimately offer the same four
    names; what must not also happen is that the correct name sits in the same
    slot both times, because then the pair can be answered by spotting the
    repeat rather than by solving the passage. Rotation is the only degree of
    freedom left at this point, and it is enough: two items with the same set
    collide only when their key indices match, and rotating one of them changes
    that index without touching the content.
    """
    seen = set()
    for block in paper['blocks']:
        for q in block[1]:
            n = len(q['options'])
            for _ in range(n):
                sig = (frozenset(q['options']), q['answer'])
                if sig not in seen:
                    break
                q['options'] = q['options'][1:] + q['options'][:1]
                q['answer'] = (q['answer'] - 1) % n
            else:
                raise AssertionError('%s: cannot separate %r' % (paper['id'],
                                                                 q['prompt'][:60]))
            seen.add((frozenset(q['options']), q['answer']))
    return paper


# ==========================================================================
def check():
    for p in PAPERS:
        items = [q for b in p['blocks'] for q in b[1]]
        n = len(items)
        assert n == 25, '%s has %d items' % (p['id'], n)

        prompts = set()
        for q in items:
            assert len(q['options']) == 4, '%s: %r' % (p['id'], q['options'])
            assert len(set(q['options'])) == 4, \
                '%s: repeated option %r' % (p['id'], q['options'])
            assert 0 <= q['answer'] < 4
            assert q['explanation'] and q['shortcut'] and q['trap'], p['id']
            assert not re.search(r'%[ds]|\{\d\}', q['prompt']), q['prompt']
            for o in q['options']:
                assert not re.search(r'%[ds]|\{\d\}', o), o
                assert o.strip(), 'blank option in %s' % p['id']
            assert q['prompt'] not in prompts, '%s repeats a prompt' % p['id']
            prompts.add(q['prompt'])
        # every passage carries its clues, and every passage question is answerable
        for block in p['blocks']:
            if len(block) > 2:
                # the passage has to carry its clues, not just a heading
                assert block[2].count('\n') >= 4, '%s: short passage' % p['id']
        print(p['id'], 25)


for _p in PAPERS:
    _dedupe(_p)


if __name__ == '__main__':
    for p in PAPERS:
        print(p['id'], sum(len(b[1]) for b in p['blocks']))
    check()
    for p in PAPERS:
        for block in p['blocks']:
            title, qs = block[0], block[1]
            print('\n%s / %s' % (p['id'], title))
            if len(block) > 2:
                print('   passage:', block[2].split('\n')[0][:80])
            for q in qs:
                print('   %-58s %s'
                      % (q['prompt'][:58].replace('\n', ' '),
                         q['options'][q['answer']]))

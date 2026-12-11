"""Two Ranking & Sequence papers, 25 items each.

Block shapes follow the papers: a set of rank items hangs off one row described
in the block lead, and the series items each stand alone because a series is its
own passage.

Every key comes from `rank_model` -- a rank identity or the rule of the series --
and `check()` refuses anything the papers would not print: a rank pair that
contradicts its row, a series that runs off the alphabet, an option that is not
a plain number or a single capital letter.
"""

import re

import rank_model as M
import rank_devices as D

# ==========================================================================
# rows
# ==========================================================================
ROW_LEAD = ('The questions in this block are about seats in a single row. Unless '
            'a question says otherwise, every rank below is counted from the end '
            'named in that question.')


def rank_block(specs):
    """specs are ('total', n, p, q) / ('far', n, p) / ('between', n, a, b) etc."""
    out = []
    for spec in specs:
        kind = spec[0]
        if kind == 'total':
            out.append(D.rank_total_item(*spec[1:]))
        elif kind == 'far':
            out.append(D.rank_far_item(*spec[1:]))
        elif kind == 'between':
            out.append(D.rank_between_item(*spec[1:]))
        elif kind == 'swap':
            out.append(D.rank_swap_item(*spec[1:]))
        elif kind == 'middle':
            out.append(D.rank_middle_item(*spec[1:]))
        else:
            raise AssertionError('unknown rank device %r' % (kind,))
    return out


# ==========================================================================
# series pools
# ==========================================================================
def series_1():
    """The five rule kinds, one of each, in the order a paper would set them."""
    return [
        M.arithmetic(7, 6, 6),
        M.geometric(3, 2, 5),
        M.squares(2, 0, 6),
        M.alternating((3, 4), (5, 6), 7),
        M.letter_series('C', 3, 5),
    ]


def series_2():
    return [
        M.arithmetic(11, 7, 6),
        M.geometric(2, 3, 5),
        M.squares(5, 1, 6),
        M.alternating((4, 5), (7, 3), 7),
        M.letter_series('B', 4, 5),
    ]


def _unused(seq):
    """The furthest term a series can be asked about without leaving its world."""
    if seq.kind != 'letters':
        return seq.size + 4
    k = seq.size + 2
    while True:
        try:
            seq.nth(k)
        except AssertionError:
            return k - 1
        k += 1


def series_block(pool):
    """Three questions of each series: next, a distant term, and the wrong term.

    The wrong-term item is placed on the middle of the series, never an end,
    because a setter breaks the rule in the middle of a run rather than at the
    first or last term.
    """
    out = []
    # Where the broken term can sit depends on the rule: an alternating run needs
    # three honest places on each strand, which rules out the middle, and a
    # letter series has no arithmetic for the uniqueness test to reason about at
    # all. Both constraints are listed here rather than discovered at emit time.
    WRONG_AT = {'arithmetic': 4, 'geometric': 3, 'squares': 4, 'alternating': 3}
    for seq in pool:
        out.append(D.series_next_item(seq))
        # A letter series must stay inside the alphabet, so how far ahead the
        # question reaches is set by the step rather than fixed at +4.
        ahead = 2 if seq.kind == 'letters' else 4
        out.append(D.series_nth_item(seq, seq.size + ahead))
        if seq.kind in WRONG_AT:
            out.append(D.series_wrong_term_item(seq, WRONG_AT[seq.kind]))
        else:
            # A letter series gets a *different* question of a shape it can
            # carry -- asking for the same distant term twice is the same
            # question twice, which check() refuses. How far ahead it can reach
            # is set by the step, so the model is asked what is legal.
            out.append(D.series_letter_halfway_item(seq))
    return out  # 5 series x 3 = 15


# ==========================================================================
# papers
# ==========================================================================
def ranking_1():
    return [
        ('ranks in a row, from the two ends', rank_block([
            ('total', 40, 18, 23),
            ('total', 52, 21, 32),
            ('far', 35, 12),
            ('far', 48, 29),
            ('between', 30, 8, 21),
            ('between', 45, 14, 37),
            ('swap', 40, 12, 23),
            ('middle', 31),
            ('far', 60, 44),
            ('total', 27, 11, 17),
        ]), ROW_LEAD),
        ('series: find the rule, then use it', series_block(series_1())),
    ]


def ranking_2():
    return [
        ('ranks in a row, longer rows', rank_block([
            ('total', 66, 27, 40),
            ('total', 81, 34, 48),
            ('far', 72, 51),
            ('between', 58, 19, 42),
            ('between', 64, 25, 25 + 18),
            ('swap', 66, 15, 40),
            ('middle', 47),
            ('middle', 25),
            ('far', 90, 66),
            ('between', 52, 9, 36),
        ]), ROW_LEAD),
        ('series: a second set of rules', series_block(series_2())),
    ]


PAPERS = [
    {'id': 'rnk-01', 'topic': 'Ranking & Sequence',
     'title': 'Ranking & Sequence 01 \u2014 Ranks in a Row, Five Kinds of Series',
     'note': 'Ten rank items off one row (both-end totals, far-end ranks, gaps, a '
             'swap, a middle seat) and fifteen series items: next term, a distant '
             'term, and the term that breaks the rule.',
     'blocks': ranking_1()},
    {'id': 'rnk-02', 'topic': 'Ranking & Sequence',
     'title': 'Ranking & Sequence 02 \u2014 Longer Rows, Second Set of Rules',
     'note': 'The same two shapes with longer rows and a second set of series '
             'rules, so nothing can be answered by recognising the earlier paper.',
     'blocks': ranking_2()},
]

_OPTION = re.compile(r'^(\d+|[A-Z])$')


def check():
    for p in PAPERS:
        n = sum(len(b[1]) for b in p['blocks'])
        assert n == 25, '%s has %d items' % (p['id'], n)
        prompts = set()
        for label, items, *_ in p['blocks']:
            for q in items:
                assert len(q['options']) == 4, q['prompt']
                assert len(set(q['options'])) == 4, q['prompt']
                for opt in q['options']:
                    assert _OPTION.match(opt), \
                        'option %r is not a number or a single letter in %r' \
                        % (opt, q['prompt'])
                assert q['prompt'] not in prompts, \
                    '%s repeats a prompt: %s' % (p['id'], q['prompt'][:70])
                prompts.add(q['prompt'])
                for field in ('prompt', 'explanation', 'shortcut', 'trap'):
                    assert '%d' not in q[field] and '{0}' not in q[field], q[field]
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
                print('   %-78s %s' % (q['prompt'][:78], q['options'][q['answer']]))

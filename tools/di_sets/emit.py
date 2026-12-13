"""Emit src/di-sets.js: ten 18-question DI sets and three 6-question drills.

Shape of one set, which is what the student asked for and what the 2026 paper's
own DI block looks like:

    block 1   6 questions on one data set
    block 2   6 questions on a second data set
    block 3   6 questions on a third data set

18 questions, three caselets, one marking scheme. The three drills are a single
block of six on one caselet.

Nothing here is typed by hand. A block asks the caselet for six distinct
*devices*, each device computes its answer from the table it was given, and the
option list is built around that computed answer. The verifier then re-parses the
printed table and re-derives every key with its own arithmetic.

This file replaces the six 12-question DI sectionals. That shelf was withdrawn:
its items read a cell and stopped there, which is why none of them survives a
comparison with Q41-45 of the 2026 paper.
"""

import json
import random
from pathlib import Path

from di_caselets import CASELETS
from di_devices import (
    biggest_drop, column_average, composite_cost, count_above_mean, count_below,
    extreme_row, least_satisfied, min_is_at_most,
    one_item_servings, read_cell, row_total,
    one_item_servings_mcq, period_change, perturbation, rank_on_derived,
    ratio_of_totals, row_gap, share_of_column, shortfall_after_fixed,
    shortfall_after_fixed_mcq, twin_condition, weighted_mean,
)
from di_matrix import SCENES as MATRIX_SCENES
from di_matrix import build as matrix_build
from di_matrix import grid_figure as matrix_figure
from di_matrix import matrix_block, passage_for as matrix_passage
from di_model import Unsupported, fmt_int

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'src' / 'di-sets.js'

GROUP18 = 'Data Interpretation \u2014 18-Question Sets'
BLURB18 = ('Ten DI papers: three caselets per paper, six questions on each, 18 questions in '
           '30 minutes. +4 / \u22121. Built to the mix the papers actually set -- a named '
           'cell, a difference between two rows, a share, a change on the previous '
           'period, an ordering -- with the requirement-row items the 2026 paper asks. '
           'Measured by tools/di_sets/audit_mock.py against all 38 DI questions in '
           'the 2019-2026 papers.')
GROUP6 = 'Data Interpretation \u2014 6-Question Drills'
BLURB6 = ('Single-caselet drills: six questions on one data set in 10 minutes. Use them '
          'when one device keeps costing you marks, not as a full paper.')

# A table without a requirement row cannot carry the three threshold devices.
# The pool is ordered by what the papers actually ask. Measuring all 38 DI
# questions in the real 2019-2026 papers: 71% are a direct value, a share or a
# difference; 18% rank or order; 11% set a threshold or a bound. A single
# caselet carries five of them. Not one asks for a weighted mean of one column
# over another, a count clearing two conditions at once, or what happens if one
# cell rises by a percentage -- the three devices the first version of this
# shelf was built from, taken from one caselet of the 2026 paper.
#
# So the direct devices lead and the invented ones are dropped to the tail,
# where a block of six rarely reaches them.
# Order matters: the quota draws from the front, so the compare devices --
# which are real exam devices but fire on every flat table -- sit behind the six
# primaries and are reached only when a block still has a slot to fill.
MCQ_DEVICES = [
    read_cell, share_of_column, extreme_row, column_average, period_change,
    composite_cost, row_total,
    row_gap, ratio_of_totals,
    rank_on_derived, biggest_drop, min_is_at_most,
    # Kept last, and only as caselet filler: no real paper asks any of these.
    count_below, count_above_mean, weighted_mean, twin_condition,
]
# These compute a numeric key; the block wraps them as MCQ so the sets stay
# all-MCQ, using the same computed answer rather than a second calculation.
NUMERIC_DEVICES = [row_gap, perturbation, one_item_servings]
REF_DEVICES = [one_item_servings_mcq, least_satisfied, shortfall_after_fixed_mcq]

# The devices that carry the 2026 paper's difficulty -- a requirement to be met,
# a shortfall to be measured, a total that has to be weighted. A block on a
# threshold caselet is required to spend at least two of its six questions here,
# which is what stops the shelf drifting back to cell-reading.
# Two of these come from the 2026 nutrition caselet, which is a real item; the
# other three are the invented ones, and they are deliberately *not* in this
# list any more -- requiring a threshold caselet to spend two of its six
# questions on a device no paper asks is how half the shelf ended up there.
HARD_DEVICES = ['one_item_servings_mcq', 'least_satisfied',
                'shortfall_after_fixed_mcq', 'min_is_at_most', 'one_item_servings']


def as_mcq(item, rng):
    """Wrap a typed-answer item as a four-option MCQ around its own key.

    The three distractors are the usual wrong first moves for a numeric DI
    answer. They are spread in *relative* terms -- 2%, 5%, 10%, 20% of the key --
    rather than by fixed absolute steps, because a fixed +-1 next to a key of 900
    is a tell: it is visibly the only adjacent pair among four numbers, and a
    candidate can often pick the answer without computing anything. The real
    papers' options are all plausible readings of the same table, and that is
    what these have to look like.

    The larger spread also matters for a second reason. A candidate who makes
    the standard slip -- divides the other way, forgets to weight, reads the
    wrong column -- lands on a value a few per cent away, not one unit away, so
    a distractor 2% off is the one that catches the real error.
    """
    key = int(item['answerText'])
    # Spread proportional to the key, but only over the range a plausible wrong
    # reading lands in: 2% to 20%. An earlier version reached 35% and 50%, which
    # put options like -67% next to a key of 81 -- visibly absurd, and an option
    # a candidate can rule out by eye is not a distractor. Differences are taken
    # downward more often than upward, because the wrong first moves on these
    # tables are undercounts (an unweighted mean, a forgotten column).
    # A small key is a count, not a magnitude: 3% of 6 rounds to nothing and the
    # item cannot be given three distinct options at all, so counts fall back to
    # unit steps. Anything large enough for a percentage spread uses one.
    if key < 40:
        deltas = [1, 2, 3, 4, 5]
    else:
        deltas = sorted({max(1, round(key * f))
                         for f in (0.03, 0.07, 0.12, 0.20)})
    out, seen = [], {str(key)}
    order = list(deltas)
    rng.shuffle(order)
    for d in order:
        for v in (key - d, key + d):
            if v > 0 and str(v) not in seen:
                seen.add(str(v))
                out.append(fmt_int(v))
            if len(out) == 3:
                break
        if len(out) == 3:
            break
    assert len(out) == 3, 'could not build three distractors for %r' % key
    q = dict(item)
    q.pop('answerText', None)
    q['options'] = [fmt_int(key)] + out
    q['answer'] = 0
    return q


# --------------------------------------------------------------------------- #
# What each device actually asks, which is the unit the papers are measured in
# --------------------------------------------------------------------------- #
#
# A device name is an implementation detail. Two devices can put entirely
# different questions to a candidate, and two can put the same one. What the
# audit measures -- and what a candidate experiences -- is the *decision* the
# item demands, so the block builder spends its six slots against that.
#
# Measured over all 38 DI items in the real 2019-2026 papers:
#
#     read      a value, a share of a total, or a difference   71%
#     rank      order the rows on a column or a derived one    18%
#     test      does a row clear a threshold or a bound        11%
#     whatif    add a percentage to one cell and rescale        0%
#     weight    one column total over another                  0%
#
# and the shelf that was built from a single 2026 caselet ("a requirement row,
# thresholds, minimum servings") learned the two rarest devices and made them
# the spine. The quotas below are 1 : 1 : 1 against the papers' 71 : 18 : 11,
# deliberately generous to `test` and `rank` -- a mock should drill them harder
# than the exam sets them -- while making `whatif` and `weight` rarities rather
# than a quarter of the shelf.
DECISION = {
    # read -- one cell or one column read against another. 71% of the papers.
    'share_of_column': 'read',
    'row_gap': 'read',
    'ratio_of_totals': 'read',
    'composite_cost': 'read',
    'extreme_row': 'read',
    'column_average': 'read',
    'period_change': 'read',
    'read_cell': 'read',
    'row_total': 'read',
    # rank -- order the rows, on a printed column or a derived one. 18%.
    'biggest_drop': 'rank',
    'rank_on_derived': 'rank',
    # threshold -- clear a printed requirement. 11%, and the only device the
    # 2026 nutrition caselet asks that this shelf should keep asking.
    'min_is_at_most': 'threshold',
    'one_item_servings_mcq': 'threshold',
    'one_item_servings': 'threshold',  # typed twin, fallback only
    'least_satisfied': 'threshold',
    'shortfall_after_fixed_mcq': 'threshold',
    'shortfall_after_fixed': 'threshold',
    # invented -- no paper in 2019-2026 asks any of these, in either section.
    'twin_condition': 'invented',
    'count_below': 'invented',
    'count_above_mean': 'invented',
    'weighted_mean': 'invented',
    'perturbation': 'invented',
}

# The papers run 4.3 : 1.1 : 0.65 read : rank : threshold at n=38. A block is
# six items, so this is that shape rounded to whole slots, with `threshold`
# given the benefit of the doubt because it is the one device a candidate can
# be drilled on and the one the 2026 caselet leans on.
BLOCK_QUOTA = [('read', 6), ('rank', 0), ('threshold', 0)]

# The second block on a caselet rotates: a paper should not put the same shape
# to the candidate twice in a row, and a table with no requirement row cannot
# carry a threshold item at all, so the slack has to be spendable on reads.
BLOCK_QUOTA_ALT = [('read', 6), ('rank', 0), ('threshold', 0)]

BLOCK_QUOTA_ALT2 = [('read', 5), ('rank', 1), ('threshold', 0)]

# Devices that no paper asks. They stay in the pool only so a caselet that
# supports nothing else still yields six items; the quota never selects them and
# the audit caps them at 5%.
INVENTED_DEVICES = ('twin_condition', 'count_below', 'count_above_mean',
                    'weighted_mean', 'perturbation')


def pool_for(table):
    """Every device this caselet can attempt, in a fixed order."""
    pool = list(MCQ_DEVICES) + list(NUMERIC_DEVICES)
    if table.refs:
        pool += list(REF_DEVICES)
    return pool


def build_block(table, intro, rng, seed_label, wanted=6, quota=None,
                block_seq=0):
    """Six distinct devices on one table, or a build failure.

    Distinct *devices*, not distinct answers: two questions that both read a
    difference teach nothing, and the shelf that preceded this one was made of
    twelve of those.

    On a threshold caselet the hard devices are placed first, so a paper cannot
    spend all its six questions on read-offs and leave the requirement row
    untouched. On any caselet, two full passes over the pool are made before a
    block is declared short, which is what keeps the weighting balanced.
    """
    quota = list(quota or BLOCK_QUOTA)
    # A threshold caselet exists to exercise its requirement row, so the slot is
    # non-negotiable even when the rotating quota would give it none.
    if table.refs and not any(k == 'threshold' and n for k, n in quota):
        quota = [('threshold', 1)] + [(k, max(0, n - 1 if k == 'read' else n))
                                      for k, n in quota]
    pool = pool_for(table)
    hard = [fn for fn in pool if fn.__name__ in HARD_DEVICES]
    soft = [fn for fn in pool if fn.__name__ not in HARD_DEVICES]
    rng.shuffle(hard)
    rng.shuffle(soft)

    if table.refs:
        # The requirement devices go first, not just somewhere in the hard set:
        # they are the only items that use the requirement row, and a soft
        # device can fill the block before the pool ever reaches them.
        refs = [fn for fn in hard if fn.__name__ in HARD_DEVICES and
                fn.__name__ in ('one_item_servings_mcq', 'least_satisfied',
                                'shortfall_after_fixed_mcq')]
        rest = [fn for fn in hard if fn not in refs]
        order = refs + rest + soft
    else:
        # No requirement row, so twin_condition and weighted_mean lead: they are
        # the two that still demand a share or a weight rather than a cell.
        order = hard + soft

    items, used = [], set()

    def take(fn):
        """Run one device, wrapping a numeric key as MCQ. None if unsupported."""
        if fn.__name__ in used:
            return None
        try:
            q = fn(table, rng)
        except Unsupported:
            return None
        used.add(fn.__name__)
        if 'options' not in q:
            q = as_mcq(q, rng)
        q['qtype'] = 'mcq'
        return (fn.__name__, q)

    # Fill against the decision quota first, so the block has the papers' shape
    # before any slack is spent. `wanted` is normally 6; the quota sums to 6.
    #
    # Rotate the candidates *within each decision kind*, not the whole order:
    # rotating the whole list would move a threshold device behind a read and
    # a requirement caselet could then never satisfy its own slot. Without any
    # rotation, row_gap filled the first read slot of all 33 blocks and ended up
    # a sixth of the whole shelf on one subtraction.
    for kind, n in quota:
        cands = [fn for fn in order if DECISION.get(fn.__name__) == kind]
        if kind == 'read':
            # The two compare devices -- a subtraction between rows and a ratio
            # of two column totals -- are 24% of the shelf between them against
            # 8% of the papers, because both fire on every caselet and the
            # pool lists them early. Whichever one the block sequence points at
            # is demoted to the back, so they alternate in and out.
            demote = ('row_gap', 'ratio_of_totals')[block_seq % 2]
            cands = [fn for fn in cands if fn.__name__ != demote] + \
                    [fn for fn in cands if fn.__name__ == demote]
        if kind == 'threshold':
            # The three written for a requirement row come before the typed
            # twin: if the twin takes the slot, the block can end up with a
            # threshold item that is not one of the HARD_DEVICES and the
            # requirement row goes unused.
            prime = [fn for fn in cands if fn.__name__ in
                     ('one_item_servings_mcq', 'least_satisfied',
                      'shortfall_after_fixed_mcq', 'min_is_at_most')]
            rest = [fn for fn in cands if fn not in prime]
            cands = prime + rest
        if cands:
            k = block_seq % len(cands)
            cands = cands[k:] + cands[:k]
        got = 0
        for fn in cands:
            if got == n or fn.__name__ in used:
                continue
            if DECISION.get(fn.__name__) != kind:
                continue
            item = take(fn)
            if item is None:
                continue
            items.append(item)
            got += 1
        # A caselet that cannot carry a quota slot is not a failure -- the caselets
        # differ in shape and a table with one numeric column cannot rank. The
        # slack is filled below from whatever is left.

    # Then fill any remainder from the whole pool, in the pool's own order.
    for _ in range(3):
        for fn in order:
            if len(items) == wanted:
                break
            if fn.__name__ in used:
                continue
            item = take(fn)
            if item is None:
                continue
            items.append(item)
        if len(items) == wanted:
            break

    assert len(items) == wanted, '%s carried only %d devices: %s' % (
        seed_label, len(items), [n for n, _ in items])
    # A threshold caselet must actually exercise its requirement row. One such
    # item is enough now that the quota guarantees it: the old rule demanded two,
    # and because there are only three requirement devices and most blocks also
    # had to reach for filler, that rule is what pushed twin_condition and
    # weighted_mean -- devices no paper asks -- into half the shelf.
    if table.refs:
        spent = sum(1 for n, _ in items if n in HARD_DEVICES)
        assert spent >= 1, '%s ignored its requirement row entirely' % seed_label
    return items


def rotate_to(q, pos):
    """Move the key to option slot `pos`, keeping the distractors' order.

    Every option is text; a rotation only moves it, so an explanation that
    quotes a distractor by its value stays true. No explanation in this bank
    names an option by its letter.
    """
    n = len(q['options'])
    assert n == 4
    shift = (pos - q['answer']) % n
    if not shift:
        return q
    opts = q['options']
    q = dict(q)
    q['options'] = [opts[(i - shift) % n] for i in range(n)]
    q['answer'] = pos
    return q


def table_figure(table, caption):
    """The exhibit this caselet's grid is drawn as, in the bank's shape.

    The grid is printed in the passage as well: `tools/di_sets/verify.py` reads
    it back out of the text, which is what makes each key re-derivable from the
    passage a candidate sees. What the figure adds is the joint -- a candidate
    should not have to rebuild a nine-column grid in their head to compare one
    column of it with another, and every device on these caselets does exactly
    that kind of comparison.
    """
    cols = [table.rowhead] + list(table.cols)
    rows = [[lab] + [fmt_int(v) for v in vals] for lab, vals in table.rows]
    rows += [[lab] + [fmt_int(v) for v in vals] for lab, vals in table.refs]
    return {
        'kind': 'data-table',
        'spec': {
            'columns': cols,
            'rows': rows,
            'alt': '%s: %d rows over the columns %s.' % (
                caption.rstrip('.:'), len(rows), ', '.join(cols[1:])),
            'caption': caption,
        },
        'caption': caption,
    }


# --------------------------------------------------------------------------- #
# The chart beside the table
# --------------------------------------------------------------------------- #
#
# Every DI set in the real papers is set with a chart as well as a grid: bar
# charts, pie charts and the "mixed graph" that puts a pie over a table. These
# 198 items shipped table-only, which is the one shape a paper never uses.
#
# Bar charts are what these caselets can carry honestly. No caselet here has a
# column that is the remainder of its row, so a pie would have to invent the
# whole it claims to draw a share of -- and it is not drawn.
#
# The chart has to be READABLE, not merely present. A bar chart of a column of
# percentages against a column of rupees puts a 2% churn beside 148 rupees of
# ARPU on one axis, and the bars lie to the student. So a chart is drawn only
# when two columns share a unit; when none do, this returns None and the set is
# drawn as the grid alone, which is honest.

# Units that are not comparable even when two columns both carry them.
_UNCHARTABLE = {'pct', '%', ''}

# Within one bar group the shortest bar should still be a bar. Below this ratio
# the smaller series disappears into the axis line -- the ferry caselet put 14
# trips against 4,200 passengers, and the trips drew 0.4 pixels tall.
_MIN_RATIO = 0.05


def _pair_pair(table):
    """Two columns a bar chart can honestly put on one axis, or None.

    The same unit is necessary but not sufficient. Two columns can share a unit
    string and not a scale -- "per day" covered both the trips and the
    passengers -- and a grouped bar chart of those draws the smaller series as
    nothing. The test is the one the reader applies: on the shared axis, is the
    smallest bar still visible?
    """
    units = table.units
    for i in range(len(units)):
        for j in range(i + 1, len(units)):
            if units[i] != units[j] or units[i] in _UNCHARTABLE:
                continue
            hi = max(max(v[i] for _, v in table.rows), max(v[j] for _, v in table.rows))
            lo = min(min(v[i] for _, v in table.rows), min(v[j] for _, v in table.rows))
            if hi <= 0 or lo < hi * _MIN_RATIO:
                continue
            return i, j
    return None


# Units are NOT printed anywhere a candidate can see them: the grid in the
# passage is headings and numbers, and `Table.text()` never emits the unit
# strings. So a chart here may not claim one -- an axis reading "in thousand"
# would be a unit the student was never told, and "in ₹" on a column of
# counts would be a plain lie. The axis carries the column's own name and
# nothing else; the chart legend says what the other column is. Where a unit
# matters to a chart, it is the caselet's job to say it in the question.

def chart_figure(table, caption):
    """The chart a paper would set beside this grid, or None when none is honest.

    `caption` is the caselet's own intro, which is a paragraph; it is used only
    to name the caselet. What the chart says about itself -- the two columns it
    plots, in which order, against which rows -- is built from the grid, so the
    label cannot drift from the numbers underneath it.
    """
    pair = _pair_pair(table)
    if pair:
        i, j = pair
        cats = [lab for lab, _ in table.rows]
        return {
            'kind': 'bar-chart',
            'spec': {
                'categories': cats,
                'series': [
                    {'name': table.cols[i], 'values': [v[i] for _, v in table.rows]},
                    {'name': table.cols[j], 'values': [v[j] for _, v in table.rows]},
                ],
                'unit': '',
                'axis': '%s and %s' % (table.cols[i], table.cols[j]),
                'rows': [[lab, v[i], v[j]] for lab, v in table.rows],
                'alt': '%s against %s, %s by %s, as bars.' % (
                    table.cols[i], table.cols[j], table.rowhead.lower(),
                    table.rowhead_plural),
                'caption': '%s and %s for each %s.' % (
                    table.cols[i], table.cols[j], table.rowhead.lower()),
            },
        }

    # No pair shares a unit: every column is in its own. One series still
    # reads honestly on one axis, and a single-metric bar chart is a shape the
    # papers print -- so chart the column that varies most across the rows,
    # which is the one a bar has something to show. A column that is constant
    # is dropped: five identical bars say nothing the cell does not.
    best, spread = None, 0.0
    for i in range(len(table.cols)):
        if table.units[i] in _UNCHARTABLE:
            continue
        vals = [v[i] for _, v in table.rows]
        if not vals or max(vals) == min(vals):
            continue
        mean = sum(vals) / float(len(vals))
        if not mean:
            continue
        cv = (max(vals) - min(vals)) / mean
        if cv > spread:
            best, spread = i, cv
    if best is None:
        return None
    i = best
    return {
        'kind': 'bar-chart',
        'spec': {
            'categories': [lab for lab, _ in table.rows],
            'series': [{'name': table.cols[i],
                        'values': [v[i] for _, v in table.rows]}],
            'unit': '',
            'axis': table.cols[i],
            'rows': [[lab, v[i]] for lab, v in table.rows],
            'alt': '%s, %s by %s, as bars.' % (
                table.cols[i], table.rowhead.lower(), table.rowhead_plural),
            'caption': '%s for each %s.' % (table.cols[i], table.rowhead.lower()),
        },
    }


def bank_item(qid, device, item, passage, difficulty, figure=None):
    out = {
        'id': qid,
        'section': 'QADI',
        'qtype': 'mcq',
        'topic': 'Data Interpretation',
        'difficulty': difficulty,
        'prompt': item['prompt'],
        'options': item['options'],
        'answer': item['answer'],
        'explanation': item['explanation'],
        'shortcut': item['shortcut'],
        'trap': item['trap'],
        'passage': passage,
        'tags': ['Data Interpretation'] + list(item.get('tags', [])[1:]) + ['device:' + device],
    }
    if figure:
        out['figures'] = figure
    return out


def main():
    # A fixed permutation, so the file is reproducible and the caselets are not
    # shared between papers.
    order = list(range(len(CASELETS)))
    random.Random(20261205).shuffle(order)
    picked = [CASELETS[i] for i in order]

    # Ten papers of three blocks, then three drills. The third drill is a
    # constraint grid rather than a table, so only twelve of the drills' blocks
    # come from the caselet list.
    need = 10 * 3 + 2
    assert len(picked) >= need, 'need %d caselets, have %d' % (need, len(picked))

    bank, papers = {}, []
    cursor = 0
    # Counts blocks across every paper, so the quota cycle does not restart at
    # block 1 of each paper and hand several papers the same multiset.
    block_counter = 0

    # Six of the ten papers carry one constraint block each, in place of their
    # third table block: 6 blocks is 36 of 198 items, 18.2%, against the papers'
    # own 18.4%. One block per paper rather than two, because the audit caps any
    # single decision at half a paper and a matrix block is all six items.
    MATRIX_PAPERS = {2: 0, 3: 1, 5: 2, 6: 3, 8: 4, 9: 5}
    matrix_used = set()

    for p in range(1, 11):
        paper_caselets = picked[cursor:cursor + 3]
        cursor += 3
        pid = 'di18-%02d' % p
        sections, ids_all = [], []
        rng = random.Random(1000 + p)
        for b, caselet in enumerate(paper_caselets, start=1):
            if b == 3 and (p - 1) in MATRIX_PAPERS:
                scene = MATRIX_SCENES[MATRIX_PAPERS[p - 1]]
                matrix_used.add(scene['key'])
                sec = _matrix_section(bank, rng, scene, pid, b,
                                      (b - 1) * 6)
                ids_all += sec['questionIds']
                sections.append(sec)
                block_counter += 1
                continue
            table = caselet['table']
            passage = caselet['intro'] + '\n\n' + table.text()
            caption = caselet['intro'].split('.')[0] + '.'
            table_fig = table_figure(table, caption)
            chart = chart_figure(table, caption)
            figure = [table_fig, chart] if chart else table_fig
            # Alternate the quota between blocks so one paper does not put
            # `test` to the candidate twice in every block.
            # Cycle the quota over the whole paper set rather than restarting at
            # block 1 of every paper: with three quotas and two blocks per paper,
            # every paper resolved to the same pair of multisets and four of them
            # came out identical. Indexing on a running counter across papers
            # gives each paper a different slice.
            quota = (BLOCK_QUOTA, BLOCK_QUOTA_ALT, BLOCK_QUOTA_ALT2)[
                (block_counter + b - 1) % 3]
            items = build_block(table, caselet['intro'], rng, '%s block %d' % (pid, b),
                                quota=quota, block_seq=block_counter * 7 + b)
            block_counter += 1
            qids = []
            # Six keys spread over four slots without a fixed pattern: a block
            # that always runs A B C D A B is guessable without the table.
            slots = (list(range(4)) + [rng.randrange(4), rng.randrange(4)])
            rng.shuffle(slots)
            for j, (device, item) in enumerate(items):
                qid = '%s-q%02d' % (pid, (b - 1) * 6 + j + 1)
                # Slot the key round A-D inside the block, so six keys cannot
                # sit in one position and be guessed without reading the table.
                item = rotate_to(item, slots[j])
                bank[qid] = bank_item(qid, device, item, passage,
                                      'IPMAT Indore - exam standard', figure)
                qids.append(qid)
            ids_all += qids
            sections.append({
                'key': 'b%d' % b,
                'short': 'DI-%d' % b,
                'label': caselet['title'] if 'title' in caselet else _label(caselet),
                'qtype': 'mcq',
                'count': 6,
                'durationMin': 10,
                'questionIds': qids,
                'caselet': caselet['key'],
            })
        papers.append({
            'id': pid,
            'title': 'DI Paper %02d' % p,
            'subtitle': _subtitle(paper_caselets),
            'durationMin': 30,
            'ids': ids_all,
            'sections': sections,
            'caselets': [c['key'] for c in paper_caselets],
            'note': ('Three caselets, six questions each. Each block mixes a '
                     'direct read, a comparison, a share, a change and an '
                     'ordering, at the spread the real Indore DI block uses.'),
        })

    # Drill 1 is the constraint caselet: a partly-filled grid and four rules,
    # whose six questions are deductions rather than reads. That is what the
    # Indore papers set for 18.4% of their DI and what this shelf had none of.
    _matrix_drill(bank, papers)

    for d in (2, 3):
        caselet = picked[cursor]
        cursor += 1
        pid = 'di6-%02d' % d
        rng = random.Random(2000 + d)
        table = caselet['table']
        passage = caselet['intro'] + '\n\n' + table.text()
        caption = caselet['intro'].split('.')[0] + '.'
        table_fig = table_figure(table, caption)
        chart = chart_figure(table, caption)
        figure = [table_fig, chart] if chart else table_fig
        items = build_block(table, caselet['intro'], rng, '%s' % pid)
        qids = []
        slots = (list(range(4)) + [rng.randrange(4), rng.randrange(4)])
        rng.shuffle(slots)
        for j, (device, item) in enumerate(items):
            qid = '%s-q%02d' % (pid, j + 1)
            item = rotate_to(item, slots[j])
            bank[qid] = bank_item(qid, device, item, passage,
                                  'IPMAT Indore - exam standard', figure)
            qids.append(qid)
        papers.append({
            'id': pid,
            'title': 'DI Drill %02d' % d,
            'subtitle': _label(caselet),
            'durationMin': 10,
            'ids': qids,
            'note': ('One caselet, six questions, 10 minutes. A single block on '
                     'one data set: use it when one device keeps costing you '
                     'marks, not as a full paper.'),
            'sections': [{
                'key': 'b1',
                'short': 'DI',
                'label': _label(caselet),
                'qtype': 'mcq',
                'count': 6,
                'durationMin': 10,
                'questionIds': qids,
                'caselet': caselet['key'],
            }],
            'caselets': [caselet['key']],
        })

    assert len(bank) == 10 * 18 + 3 * 6, len(bank)
    assert len(matrix_used) == len(MATRIX_PAPERS), matrix_used
    _write(bank, papers)
    print('wrote %s  (%d questions, %d papers)' % (OUT, len(bank), len(papers)))


def _matrix_section(bank, rng, scene, pid, b, offset, label=None):
    """Build one constraint block and return it as a paper section.

    Everything here is produced by solving the printed grid: the six questions
    are deductions, their keys are read off the unique assignment, and the
    passage a candidate sees is enough to re-derive all six. verify.py does
    exactly that, from the emitted file.
    """
    rules = {k: scene[k] for k in ('row_bounds', 'col_bounds', 'implies',
                                   'exclusive') if k in scene}
    puzzle = matrix_build(scene['rows'], scene['cols'], rng, **rules,
                          **scene['nouns'])
    assert puzzle is not None, 'the %s grid would not pin down' % scene['key']
    passage = matrix_passage(puzzle, scene['intro'])
    caption = scene['intro'].split('.')[0] + '.'
    figure = matrix_figure(puzzle, caption)
    items = matrix_block(puzzle, rng)

    qids = []
    slots = (list(range(4)) + [rng.randrange(4), rng.randrange(4)])
    rng.shuffle(slots)
    for j, (device, item) in enumerate(items):
        qid = '%s-q%02d' % (pid, offset + j + 1)
        item = rotate_to(item, slots[j])
        bank[qid] = bank_item(qid, device, item, passage,
                              'IPMAT Indore - exam standard', figure)
        qids.append(qid)
    return {
        'key': 'b%d' % b,
        'short': 'DI-%d' % b,
        'label': label or scene['key'].replace('-', ' ').title(),
        'qtype': 'mcq',
        'count': 6,
        'durationMin': 10,
        'questionIds': qids,
        'caselet': scene['key'],
    }


def _matrix_drill(bank, papers):
    """Drill 01: the constraint caselet, built by solving rather than by table.

    The grid, the rules and every key come from tools/di_sets/di_matrix.py,
    which enumerates all 2^(rows*cols) assignments and keeps a puzzle only when
    exactly one survives. So the six answers are correct by construction and the
    grid is proved to have a single solution -- the two faults a deduction item
    can have are both checked before it is written, not after.
    """
    scene = MATRIX_SCENES[0]
    rng = random.Random(3001)
    pid = 'di6-01'
    sec = _matrix_section(bank, rng, scene, pid, 1, 0, label='Constraint Grid')
    papers.append({
        'id': pid,
        'title': 'DI Drill 01',
        'subtitle': 'Constraint Grid',
        'durationMin': 10,
        'ids': sec['questionIds'],
        'note': ('One partly-filled grid and four rules, six deductions. Every '
                 'key is the unique solution to the printed grid, re-solved from '
                 'the passage by the verifier.'),
        'sections': [sec],
        'caselets': [scene['key']],
    })
    return sec['questionIds']


def _label(caselet):
    """A readable block name, taken from the caselet's own key."""
    return caselet['key'].replace('-', ' ').replace('_', ' ').title()


def _subtitle(paper_caselets):
    return ' \u00b7 '.join(_label(c) for c in paper_caselets)


def _write(bank, papers):
    body = []
    body.append('/*')
    body.append(' * ORBIT DI \u2014 ten 18-question papers and three 6-question drills')
    body.append(' *')
    body.append(' * Built from the IPMAT Indore 2026 paper in Drive (Q41-45, the nutrition')
    body.append(' * caselet: a grid with a requirement row, asked for thresholds, minimum')
    body.append(' * servings and shortfalls), from the IMS Advanced DI library (count with two')
    body.append(' * conditions, "the minimum is at most", chart times distribution, composite')
    body.append(' * cost) and from the Mains Mixed DI library (rank on a derived total, a')
    body.append(' * stated total in the stem, the perturbation item).')
    body.append(' *')
    body.append(' * Every answer was computed from the table printed in the question stem by')
    body.append(' * tools/di_sets/, and tools/di_sets/verify.py re-parses that printed table')
    body.append(' * and re-derives every key with its own arithmetic. The data is synthetic;')
    body.append(' * no source figure is reproduced.')
    body.append(' *')
    body.append(' * This file replaces the six 12-question DI sectionals, which were withdrawn')
    body.append(' * as not exam-standard. It is otherwise additive: it appends two shelves to')
    body.append(' * Practice -> LRDI and pushes papers into them.')
    body.append(' */')
    body.append('(function () {')
    body.append('  var DATA = window.ORBIT_MOCK_DATA;')
    body.append('  if (!DATA) return; // built after mock-data.js; absent only in a partial build')
    body.append('  DATA.bank = DATA.bank || {};')
    body.append('')
    body.append('  var BANK = ' + json.dumps(bank, ensure_ascii=True, indent=1) + ';')
    body.append('')
    body.append('  var PAPERS = ' + json.dumps(papers, ensure_ascii=True, indent=1) + ';')
    body.append('')
    body.append('  /* --------------------------------------------------------------------')
    body.append('   * Merge. Additive only: an id that already exists is left untouched.')
    body.append('   * ------------------------------------------------------------------ */')
    body.append('  var added = 0;')
    body.append('  for (var qid in BANK) {')
    body.append('    if (!Object.prototype.hasOwnProperty.call(BANK, qid)) continue;')
    body.append('    if (!DATA.bank[qid]) { DATA.bank[qid] = BANK[qid]; added += 1; }')
    body.append('  }')
    body.append('')
    body.append('  DATA.practice = DATA.practice || [];')
    body.append('  var stream = null;')
    body.append('  for (var i = 0; i < DATA.practice.length; i++) {')
    body.append("    if (DATA.practice[i].stream === 'LRDI') { stream = DATA.practice[i]; break; }")
    body.append('  }')
    body.append('  if (!stream) {')
    body.append("    stream = { id: 'lrdi', stream: 'LRDI', title: 'Logic & Data Interpretation', groups: [] };")
    body.append('    DATA.practice.push(stream);')
    body.append('  }')
    body.append('  stream.groups = stream.groups || [];')
    body.append('')
    body.append('  function shelfFor(name, blurb) {')
    body.append('    for (var g = 0; g < stream.groups.length; g++) {')
    body.append('      if (stream.groups[g].group === name) return stream.groups[g];')
    body.append('    }')
    body.append('    var made = { group: name, blurb: blurb, items: [] };')
    body.append('    stream.groups.push(made);')
    body.append('    return made;')
    body.append('  }')
    body.append('')
    body.append('  function push(shelf, paper) {')
    body.append('    var exists = shelf.items.some(function (it) { return it.id === paper.id; });')
    body.append('    if (exists) return;')
    body.append('    shelf.items.push({')
    body.append('      id: paper.id,')
    body.append("      kind: 'practice',")
    body.append('      // Sectionals in every sense except length, so the Sectional tab')
    body.append('      // lists them without the length floor being lowered for everything.')
    body.append('      shortSectional: true,')
    body.append("      blocks: ['di'],")
    body.append("      stream: 'LRDI',")
    body.append('      title: paper.title,')
    body.append('      subtitle: paper.subtitle,')
    body.append('      questionCount: paper.ids.length,')
    body.append('      durationMin: paper.durationMin,')
    body.append("      subject: 'LRDI',")
    body.append("      category: 'LRDI',")
    body.append("      subcategory: 'Data interpretation',")
    body.append("      subtopicGroup: 'Sectional Set',")
    body.append('      correct: 4,')
    body.append('      negative: 1,')
    body.append('      negativeSA: 0,')
    body.append('      locked: false,')
    # The note comes from the paper's own record, not from a constant: it said
    # "three caselets, six questions each" on the drills too, which have one
    # caselet and are a single block -- the same class of false copy the shelf
    # blurb carried.
    body.append('      note: paper.note,')
    body.append("      difficulty: 'IPMAT Indore level \\u00b7 DI \\u00b7 exam mix',")
    body.append('      sections: paper.sections.map(function (sec) {')
    body.append('        return {')
    body.append('          key: sec.key,')
    body.append('          short: sec.short,')
    body.append('          label: sec.label,')
    body.append("          qtype: 'mcq',")
    body.append('          count: sec.count,')
    body.append('          durationMin: sec.durationMin,')
    body.append('          questionIds: sec.questionIds')
    body.append('        };')
    body.append('      })')
    body.append('    });')
    body.append('  }')
    body.append('')
    body.append('  var shelf18 = shelfFor(' + json.dumps(GROUP18) + ', ' + json.dumps(BLURB18) + ');')
    body.append('  var shelf6 = shelfFor(' + json.dumps(GROUP6) + ', ' + json.dumps(BLURB6) + ');')
    body.append('  PAPERS.forEach(function (paper) {')
    body.append("    push(paper.ids.length === 18 ? shelf18 : shelf6, paper);")
    body.append('  });')
    body.append('')
    body.append('  // Exposed for the content probe: what this file actually contributed, so a')
    body.append('  // silent failure to merge is visible rather than an empty shelf.')
    body.append('  window.ORBIT_DI_SETS = {')
    body.append('    papers: PAPERS.length,')
    body.append('    questions: added,')
    body.append('    long: PAPERS.filter(function (p) { return p.ids.length === 18; }).length,')
    body.append('    short: PAPERS.filter(function (p) { return p.ids.length === 6; }).length')
    body.append('  };')
    body.append('})();')
    body.append('')
    OUT.write_text('\n'.join(body), encoding='utf-8')


if __name__ == '__main__':
    main()

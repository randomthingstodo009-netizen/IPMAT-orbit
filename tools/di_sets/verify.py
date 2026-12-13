"""Verify src/di-sets.js: re-parse each printed table, re-derive every key.

This does not trust the generator. It reads the emitted file, takes the passage
that a candidate will actually see, parses the table out of that passage with its
own parser, and recomputes each answer from the parsed table using arithmetic
written here rather than borrowed from di_devices. A key that cannot be
reproduced from the passage is a failure, which is the only check that matters
for a data-interpretation bank.

Run:  python3 tools/di_sets/verify.py
"""

import json
import re
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'src' / 'di-sets.js'


# --------------------------------------------------------------------------
# read the emitted module
# --------------------------------------------------------------------------
def _literal(text, var, open_ch, close_ch):
    """The JSON literal assigned to `var`, matched by bracket depth.

    A non-greedy regex stops at the first closing brace inside the object, which
    truncated the bank at the first question when this was first written. Walking
    the brackets cannot stop early.
    """
    start = text.index('var %s = ' % var) + len('var %s = ' % var)
    assert text[start] == open_ch, 'expected %r at the start of %s' % (open_ch, var)
    depth, in_str, esc = 0, False, False
    for i in range(start, len(text)):
        ch = text[i]
        if in_str:
            if esc:
                esc = False
            elif ch == '\\':
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == open_ch:
            depth += 1
        elif ch == close_ch:
            depth -= 1
            if depth == 0:
                return json.loads(text[start:i + 1])
    raise AssertionError('unterminated literal for %s' % var)


def load():
    text = SRC.read_text(encoding='utf-8')
    return _literal(text, 'BANK', '{', '}'), _literal(text, 'PAPERS', '[', ']')


# --------------------------------------------------------------------------
# an independent parser for the printed table
# --------------------------------------------------------------------------
def parse_table(passage):
    """Pull the grid out of the passage text, the way a candidate reads it."""
    lines = [ln for ln in passage.splitlines() if '|' in ln]
    assert lines, 'passage carries no table'
    grid = [[c.strip() for c in ln.split('|')] for ln in lines]
    head = grid[0]
    cols, refs, rows = head[1:], {}, {}
    for cells in grid[1:]:
        assert len(cells) == len(head), 'crooked table row: %r' % (cells,)
        if cells[0].lower().startswith(('required', 'target', 'minimum required', 'norm')):
            refs[cells[0]] = [int(c.replace(',', '')) for c in cells[1:]]
        else:
            rows[cells[0]] = [int(c.replace(',', '')) for c in cells[1:]]
    return cols, rows, refs


def col(rows, i):
    return {lab: vals[i] for lab, vals in rows.items()}


def pct(a, b):
    return None if not b else Fraction(a) * 100 / Fraction(b)


def r1(x):
    v = float(x)
    return ('%.1f' % (int(abs(v) * 10 + 0.5) / 10 * (1 if v >= 0 else -1)))


def ceil_div(a, b):
    return -((-a) // b)


def base_for(rows, refs, lab, i):
    """The denominator, decided from the parsed table alone."""
    if refs:
        return list(refs.values())[0][i]
    return sum(rows[lab])


# --------------------------------------------------------------------------
# re-derive a key from the prompt and the parsed table
# --------------------------------------------------------------------------
DEVICES = {}


def device(fn):
    DEVICES[fn.__name__] = fn
    return fn


@device
def share_of_column(p, cols, rows, refs, key):
    m = re.search(r'total (.+?) recorded across all (\d+)', p)
    assert m, 'prompt is not a share_of_column item'
    cname, n = m.group(1), int(m.group(2))
    label = re.search(r'did (.+?) account for', p).group(1)
    i = cols.index(cname)
    assert len(rows) == n, 'row count %d does not match the prompt' % len(rows)
    return r1(pct(rows[label][i], sum(col(rows, i).values()))) + '%'


@device
def twin_condition(p, cols, rows, refs, key):
    m = re.search(r'is (.+?) at least (\d+)% of the (?:requirement|row total), and '
                  r'(.+?) at least (\d+)%', p)
    assert m, 'prompt is not a twin_condition item'
    c1, t1, c2, t2 = m.group(1), int(m.group(2)), m.group(3), int(m.group(4))
    i1, i2 = cols.index(c1), cols.index(c2)
    n = 0
    for lab in rows:
        b1 = base_for(rows, refs, lab, i1)
        b2 = base_for(rows, refs, lab, i2)
        if b1 and b2 and pct(rows[lab][i1], b1) >= t1 and pct(rows[lab][i2], b2) >= t2:
            n += 1
    return str(n)


@device
def row_gap(p, cols, rows, refs, key):
    m = re.search(r'did (.+?) exceed (.+?) in (.+?)\?', p)
    if not m:
        # the unit-less form, used where the unit is not a count noun
        m = re.search(r'How much higher is (.+?) than (.+?) in (.+?)\?', p)
    assert m, 'prompt is not a row_gap item'
    hi, lo, cname = m.group(1), m.group(2), m.group(3)
    i = cols.index(cname)
    return str(rows[hi][i] - rows[lo][i])


@device
def rank_on_derived(p, cols, rows, refs, key):
    m = re.search(r'largest total across the other (\d+) .*?, with (.+?) left out', p)
    assert m, 'prompt is not a rank_on_derived item'
    drop = m.group(2)
    i = cols.index(drop)
    totals = {lab: sum(v for k, v in enumerate(vals) if k != i)
              for lab, vals in rows.items()}
    best = max(totals.values())
    winners = [lab for lab, v in totals.items() if v == best]
    assert len(winners) == 1, 'derived total ties: %r' % winners
    return winners[0]


@device
def count_below(p, cols, rows, refs, key):
    m = re.search(r'had (.+?) below (\d+)% of the base for that row', p)
    assert m, 'prompt is not a count_below item'
    cname, t = m.group(1), int(m.group(2))
    i = cols.index(cname)
    n = 0
    for lab in rows:
        b = base_for(rows, refs, lab, i)
        if b and pct(rows[lab][i], b) < t:
            n += 1
    return str(n)


@device
def min_is_at_most(p, cols, rows, refs, key):
    m = re.search(r'Taking (.+?) minus (.+?) in each row', p)
    assert m, 'prompt is not a min_is_at_most item'
    a, b = cols.index(m.group(1)), cols.index(m.group(2))
    vals = [max(0, row[a] - row[b]) for row in rows.values()]
    return str(min(vals))


@device
def composite_cost(p, cols, rows, refs, key):
    m = re.search(r'The (.+?) figure for (.+?) is (\S+) units\. Each unit runs to (\d+) '
                  r'pages at Rs\. (\d+) a page plus a Rs\. (\d+) cover\. If the page count '
                  r'falls from (\d+) to (\d+)', p)
    assert m, 'prompt is not a composite_cost item'
    cname, lab = m.group(1), m.group(2)
    units, pa, rate, cover, fromp, top = (int(m.group(k)) for k in range(3, 9))
    assert rows[lab][cols.index(cname)] == units, 'units do not match the table'
    return str(abs(units * (top * rate + cover) - units * (fromp * rate + cover)))


@device
def weighted_mean(p, cols, rows, refs, key):
    m = re.search(r'Taking the .*? together, the total (.+?) divided by the total '
                  r'(.+?) gives an average .*? of approximately', p)
    assert m, 'prompt is not a weighted_mean item'
    v, w = cols.index(m.group(1)), cols.index(m.group(2))
    top = sum(r[v] * r[w] for r in rows.values())
    bottom = sum(r[w] for r in rows.values())
    assert bottom, 'weight column totals zero'
    return '%.1f' % round(top / bottom, 1)


@device
def count_above_mean(p, cols, rows, refs, key):
    m = re.search(r'above the average (.+?) of all (\d+) rows', p)
    assert m, 'prompt is not a count_above_mean item'
    cname, n = m.group(1), int(m.group(2))
    vals = list(col(rows, cols.index(cname)).values())
    assert len(vals) == n
    mean = Fraction(sum(vals), len(vals))
    return str(sum(1 for v in vals if v > mean))


@device
def ratio_of_totals(p, cols, rows, refs, key):
    m = re.search(r'ratio of the total (.+?) to the total (.+?) across all rows', p)
    assert m, 'prompt is not a ratio_of_totals item'
    a = sum(col(rows, cols.index(m.group(1))).values())
    b = sum(col(rows, cols.index(m.group(2))).values())
    assert cols.index(m.group(1)) != cols.index(m.group(2))
    return '%.2f' % round(a / b, 2)


# ---- the devices added when the shelf was re-audited against the papers ----
#
# Each of these re-derives the key by its own route, from the prompt text and
# the table parsed back out of the passage -- never from the emitted answer. A
# device with no re-derivation here cannot be verified at all, which is why the
# verifier refused to run until these existed.


@device
def read_cell(p, cols, rows, refs, key):
    m = re.search(r'What is the (.+?) recorded for (.+?)\?$', p)
    assert m, 'prompt is not a read_cell item'
    cname, label = m.group(1), m.group(2)
    i = cols.index(cname)
    assert label in rows, 'row %r is not in the table' % label
    return str(rows[label][i])


@device
def row_total(p, cols, rows, refs, key):
    m = re.search(r'The total of all \w+ measures for (.+?) is$', p)
    assert m, 'prompt is not a row_total item'
    label = m.group(1)
    assert label in rows, 'row %r is not in the table' % label
    return str(sum(rows[label]))


@device
def extreme_row(p, cols, rows, refs, key):
    m = re.search(r'Which .+? had the (highest|lowest) (.+?)\?$', p)
    assert m, 'prompt is not an extreme_row item'
    which, cname = m.group(1), m.group(2)
    i = cols.index(cname)
    vals = {lab: v[i] for lab, v in rows.items()}
    best = max(vals.values()) if which == 'highest' else min(vals.values())
    winners = [lab for lab, v in vals.items() if v == best]
    assert len(winners) == 1, 'extreme ties: %r' % winners
    return winners[0]


@device
def column_average(p, cols, rows, refs, key):
    m = re.search(r'The average (.+?) over the (\d+) .*?, to the nearest whole number', p)
    assert m, 'prompt is not a column_average item'
    cname, n = m.group(1), int(m.group(2))
    i = cols.index(cname)
    assert len(rows) == n, 'row count %d does not match the prompt' % len(rows)
    total = sum(col(rows, i).values())
    # Round half up, the way the emitter's fmt_int does, so a .5 does not
    # disagree between the two routes.
    return str(int(total / float(n) + 0.5))


@device
def period_change(p, cols, rows, refs, key):
    m = re.search(r'By what percentage did (.+?) (?:rise|fall|increase|decline) '
                  r'from (.+?) to (.+?)\?$', p)
    assert m, 'prompt is not a period_change item'
    cname, a, b = m.group(1), m.group(2), m.group(3)
    i = cols.index(cname)
    assert a in rows and b in rows, 'period rows are not in the table'
    before, after = rows[a][i], rows[b][i]
    assert before, 'a percentage change from zero is undefined'
    return r1(pct(abs(after - before), before)) + '%'


@device
def biggest_drop(p, cols, rows, refs, key):
    m = re.search(r'Ranking the .*? by (.+?) from highest to lowest', p)
    assert m, 'prompt is not a biggest_drop item'
    cname = m.group(1)
    ranked = sorted(col(rows, cols.index(cname)).items(), key=lambda kv: -kv[1])
    gaps = [(ranked[i][0], ranked[i + 1][0], ranked[i][1] - ranked[i + 1][1])
            for i in range(len(ranked) - 1)]
    biggest = max(g[2] for g in gaps)
    pair = [g for g in gaps if g[2] == biggest]
    assert len(pair) == 1, 'the largest fall is not unique'
    return '%s and %s' % (pair[0][0], pair[0][1])


@device
def one_item_servings(p, cols, rows, refs, key):
    m = re.search(r'only (.+?) is used, what is the smallest number of \w+ of (.+?) '
                  r'that', p, re.I)
    assert m, 'prompt is not an one_item_servings item'
    lab = m.group(1)
    req = list(refs.values())[0]
    need = [ceil_div(req[i], rows[lab][i]) for i in range(len(cols))]
    return str(max(need))


@device
def least_satisfied(p, cols, rows, refs, key):
    assert 'satisfied by the smallest percentage' in p, 'not a least_satisfied item'
    req = list(refs.values())[0]
    shares = [Fraction(sum(col(rows, i).values())) * 100 / Fraction(req[i])
              for i in range(len(cols))]
    return cols[min(range(len(cols)), key=lambda i: shares[i])]


DEVICES['one_item_servings_mcq'] = one_item_servings


@device
def shortfall_after_fixed(p, cols, rows, refs, key):
    m = re.search(r'already includes (\d+) \w+ of (.+?)\. Which requirement', p)
    assert m, 'prompt is not a shortfall_after_fixed item'
    k, lab = int(m.group(1)), m.group(2)
    req = list(refs.values())[0]
    remaining = [req[i] - k * rows[lab][i] for i in range(len(cols))]
    short = max(range(len(cols)), key=lambda i: remaining[i])
    return '%s, by %d' % (cols[short], max(remaining[short], 0))


@device
def perturbation(p, cols, rows, refs, key):
    m = re.search(r'the (.+?) figure for (.+?) rose by (\d+)% and every other row', p)
    assert m, 'prompt is not a perturbation item'
    cname, lab, pcent = m.group(1), m.group(2), int(m.group(3))
    i = cols.index(cname)
    return str(rows[lab][i] * pcent // 100)


DEVICES['shortfall_after_fixed_mcq'] = shortfall_after_fixed


# --------------------------------------------------------------------------
# checks
# --------------------------------------------------------------------------
def main():
    bank, papers = load()
    fails, checked = [], 0

    def bad(msg):
        fails.append(msg)

    # -- shape -------------------------------------------------------------
    long_papers = [p for p in papers if len(p['ids']) == 18]
    short_papers = [p for p in papers if len(p['ids']) == 6]
    if len(long_papers) != 10:
        bad('expected 10 eighteen-question papers, found %d' % len(long_papers))
    if len(short_papers) != 3:
        bad('expected 3 six-question drills, found %d' % len(short_papers))
    if len(bank) != 10 * 18 + 3 * 6:
        bad('bank holds %d questions, expected 198' % len(bank))

    for paper in papers:
        declared = sum(s['count'] for s in paper['sections'])
        if declared != len(paper['ids']):
            bad('%s declares %d but holds %d' % (paper['id'], declared, len(paper['ids'])))
        if len(set(paper['ids'])) != len(paper['ids']):
            bad('%s repeats a question' % paper['id'])
        for sec in paper['sections']:
            if len(sec['questionIds']) != 6:
                bad('%s block %s holds %d questions' % (
                    paper['id'], sec['key'], len(sec['questionIds'])))
        # three distinct caselets per long paper
        if len(paper['ids']) == 18 and len(set(paper['caselets'])) != 3:
            bad('%s does not use three distinct caselets' % paper['id'])

    caselet_use = {}
    for paper in papers:
        for c in paper['caselets']:
            caselet_use.setdefault(c, []).append(paper['id'])
    shared = {c: ps for c, ps in caselet_use.items() if len(ps) > 1}
    if shared:
        bad('caselets reused across papers: %r' % shared)

    # -- every key re-derived from the printed passage ---------------------
    for qid, q in sorted(bank.items()):
        if q['qtype'] != 'mcq':
            bad('%s is not an MCQ' % qid)
            continue
        if len(q['options']) != 4:
            bad('%s has %d options' % (qid, len(q['options'])))
            continue
        if len(set(q['options'])) != 4:
            bad('%s repeats an option' % qid)
        if not 0 <= q['answer'] < 4:
            bad('%s key outside its options' % qid)
            continue

        cols, rows, refs = parse_table(q['passage'])
        tags = [t for t in q['tags'] if t.startswith('device:')]
        if len(tags) != 1:
            bad('%s does not name exactly one device' % qid)
            continue
        name = tags[0].split(':', 1)[1]
        fn = DEVICES.get(name)
        if fn is None:
            bad('%s names unknown device %r' % (qid, name))
            continue
        try:
            derived = fn(q['prompt'], cols, rows, refs, q['options'][q['answer']])
        except AssertionError as e:
            bad('%s (%s): %s' % (qid, name, e))
            continue
        checked += 1
        keyed = q['options'][q['answer']]
        if str(derived).strip() != str(keyed).strip():
            bad('%s (%s): derived %r but keyed %r | %s' % (
                qid, name, derived, keyed, q['prompt'][:100]))

    # -- house rules from the analysis page --------------------------------
    for qid, q in bank.items():
        if re.search(r'\b(all of these|none of these|both|neither)\b', ' '.join(q['options']), re.I):
            bad('%s offers filler as an option' % qid)
        if 'explanation' not in q or 'Exam Trap:' not in q['explanation']:
            bad('%s has no exam trap in its explanation' % qid)

    print('DI bank verification')
    print('  questions            %d' % len(bank))
    print('  papers               %d  (10 x 18, 3 x 6)' % len(papers))
    print('  distinct caselets    %d' % len(caselet_use))
    print('  keys re-derived      %d / %d' % (checked, len(bank)))
    print('  failures             %d' % len(fails))
    for f in fails[:25]:
        print('   FAIL', f)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())

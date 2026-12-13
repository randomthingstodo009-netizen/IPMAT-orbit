"""The devices a DI question can be built from.

A *device* is the piece of reasoning a question turns on, with the numbers left
as slots. The vocabulary is not invented: every device below is one that the
2026 Indore paper or the IMS Advanced DI library actually uses, and the comment
on each names where it comes from.

    PYQ 2026 (Q41-45, the nutrition caselet, all five on one table)
        twin-threshold counting, minimum servings to clear three requirements,
        a single item clearing half of every requirement, a shortfall after two
        servings are fixed, and "which requirement is least satisfied".

    IMS Advanced DI 1
        count with two conditions, "the minimum ... is at most", ratio to
        headcount at the start of the year, chart x distribution of genres,
        composite cost per book, and a percentage change against a normal.

    IMS Mains Mixed DI
        a stated total fixed in the stem, a rank across computed totals rather
        than one column, and the perturbation item ("if X rose by 58 1/3%").

The rule every device obeys: the answer is computed from the Table object, and
the Table object is what gets printed. No device may carry a key of its own.
"""

from fractions import Fraction

from di_model import (
    Table, Unsupported, argmax_unique, argmin_unique, ceil_div, fmt_int, fmt_pct,
    pct, r1, unique_max,
)


# --------------------------------------------------------------------------
# building blocks
# --------------------------------------------------------------------------
def finish_mcq(prompt, correct, alts, concept, steps, trap, shortcut, tags):
    """Assemble an MCQ whose options are exactly four distinct strings.

    `alts` are the outputs of specific wrong first moves, in the order they
    should be shown. Anything that collides with the key or with an earlier
    alt is dropped, and a device that cannot supply three distinct wrong
    answers fails the build rather than shipping a three-option question.
    """
    opts = [correct]
    for a in alts:
        if len(opts) == 4:
            break
        if a is None:
            continue
        if str(a) not in opts:
            opts.append(str(a))
    if len(opts) != 4:
        # Three shippable options is not a question. This is the table refusing
        # the device (a column of zeroes, a share that lands on 0.0%), not a
        # reason to stop the build: the block builder offers the slot onward.
        raise Unsupported('only %d distinct options from %r / %r' % (
            len(opts), correct, alts))
    return {
        'prompt': prompt,
        'options': opts,
        'answer': 0,
        'explanation': 'Key Concept: %s\nStep-by-Step Solution: %s\nExam Trap: %s' % (
            concept, steps, trap),
        'shortcut': shortcut,
        'trap': trap,
        'tags': list(tags),
    }


def finish_sa(prompt, key, concept, steps, trap, shortcut, tags):
    """Assemble a typed-answer item. The key is digits only, as the pad needs."""
    key = str(key).strip()
    assert key.isdigit(), 'short answer %r is not a bare integer' % key
    return {
        'prompt': prompt,
        'answerText': key,
        'explanation': 'Key Concept: %s\nStep-by-Step Solution: %s\nExam Trap: %s' % (
            concept, steps, trap),
        'shortcut': shortcut,
        'trap': trap,
        'tags': list(tags),
    }


def _two(rng, seq):
    a, b = rng.sample(range(len(seq)), 2)
    return a, b


def _base_for(t, label):
    """The denominator a row is measured against.

    If the table prints a requirement row (the MDR row of the 2026 nutrition
    caselet) then the base is that row and the reading is cell divided by the
    requirement. Otherwise each row is measured against its own total, which is
    the base the Mains Mixed DI library uses for a share of a row.
    """
    base = []
    for i in range(t.ncols):
        if t.refs:
            base.append(t.refs[0][1][i])
        else:
            base.append(t.rowsum(label))
    return base


def _alts_int(key, deltas, hi=None):
    """Three distinct integer options around a key, skipping anything that collides.

    Counting questions key on a small integer, and the plausible wrong moves are
    also small integers, so two of them coincide often. Repeating an option is a
    structural error, so duplicates are dropped here rather than at audit time.
    `hi` is the largest value the quantity can sensibly take -- the row count for
    a "how many rows" item -- so a fallback never invents an impossible count.
    """
    pool = [key + d for d in deltas]
    if hi is not None:
        pool += list(range(0, hi + 1))
    else:
        pool += list(range(key + 1, key + 9)) + list(range(key - 1, -1, -1))
    out, seen = [], {str(key)}
    for v in pool:
        if v < 0:
            continue
        if str(v) not in seen:
            seen.add(str(v))
            out.append(str(v))
        if len(out) == 3:
            break
    return out


# --------------------------------------------------------------------------
# DEVICE: share of a column total
# PYQ analogue: Q45 asks what percentage of the MDR one serving satisfies; this
# is the same read against a column total instead of a requirement row.
# --------------------------------------------------------------------------
def share_of_column(t, rng):
    c = rng.randrange(t.ncols)
    labels = t.labels
    label = labels[rng.randrange(len(labels))]
    total = t.colsum(c)
    part = t.val(label, c)
    if not total or not part or not t.rowsum(label):
        raise Unsupported('a zero share is not a question worth asking')
    key = fmt_pct(pct(part, total))
    other = labels[(labels.index(label) + 1) % len(labels)]
    return finish_mcq(
        'What percentage of the total %s recorded across all %d %s did %s account for? '
        '(Give one decimal place.)' % (t.cols[c], len(labels), t.rowhead_plural, label),
        key,
        [fmt_pct(pct(part, t.rowsum(label))),
         fmt_pct(pct(total - part, total)),
         fmt_pct(pct(t.val(other, c), total))],
        'The base is the column total, not the row total. %s contributed %s out of %s.' % (
            label, fmt_int(part), fmt_int(total)),
        '%s divides by %s, giving %s.' % (fmt_int(part), fmt_int(total), key),
        'Dividing by the row total of %s (%s) answers a different question.' % (
            label, fmt_int(t.rowsum(label))),
        'Divide the single cell by the column total, once.',
        ['Data Interpretation', 'PERCENT'],
    )


# --------------------------------------------------------------------------
# DEVICE: count rows meeting two conditions at once
# IMS Advanced DI 1 Q1 ("the percentage of males and the percentage of
# illiterates both greater than 60%") and Q2.
# --------------------------------------------------------------------------
def twin_condition(t, rng):
    labels = t.labels
    c1, c2 = _two(rng, t.cols)
    threshold = rng.choice([15, 20, 25, 30])
    bases = {lab: _base_for(t, lab) for lab in labels}

    def share(lab, c):
        b = bases[lab][c]
        return Fraction(t.val(lab, c)) * 100 / Fraction(b) if b else None

    if any(share(lab, c1) is None or share(lab, c2) is None for lab in labels):
        raise Unsupported('a row has no base in one of the two columns')
    hits = [lab for lab in labels
            if share(lab, c1) >= threshold and share(lab, c2) >= threshold]
    n = len(hits)
    fact = '; '.join(
        '%s has %s and %s' % (
            lab,
            fmt_pct(share(lab, c1)) if share(lab, c1) is not None else 'no base',
            fmt_pct(share(lab, c2)) if share(lab, c2) is not None else 'no base')
        for lab in labels)
    return finish_mcq(
        'In how many %s is %s at least %d%% of the %s, and %s at least %d%% of the '
        'same %s?' % (t.rowhead_plural, t.cols[c1], threshold, t.base_word,
                      t.cols[c2], threshold, t.base_word),
        fmt_int(n),
        _alts_int(n, [1, -1, 2, -2], hi=len(labels)),
        'Two conditions, so a row has to clear both. Clearing one is worth nothing.',
        '%s. A row counts only when both shares reach %d%%, which gives %d.' % (
            fact, threshold, n),
        'Counting the rows that clear either condition inflates the answer; the '
        'rows that clear only one are the distractors.',
        'Convert each row once to a share of its base, then cross the two tests.',
        ['Data Interpretation', 'COUNT'],
    )


# --------------------------------------------------------------------------
# DEVICE: difference between two rows in one column
# PYQ 2026 Q41 compares what one serving of one item delivers against what is
# still needed; the same subtraction at a different scale.
# --------------------------------------------------------------------------
def row_gap(t, rng):
    c = rng.randrange(t.ncols)
    a, b = _two(rng, t.labels)
    # Order the pair by its printed value, not by its position in the table: the
    # prompt says "exceed", so the subtraction has to run high minus low.
    hi, lo = (t.labels[a], t.labels[b]) if t.val(t.labels[a], c) > t.val(t.labels[b], c) \
        else (t.labels[b], t.labels[a])
    vhi, vlo = t.val(hi, c), t.val(lo, c)
    diff = vhi - vlo
    if diff == 0:
        raise Unsupported('the two rows are equal in that column')
    # "By how many per month did D1 exceed D5" is not English, and neither is
    # "by how many Mbps": a unit is not always a count noun. Where it is not, the
    # unit is left out of the question and the column heading carries the sense.
    # A unit is a count noun only if it names a thing that can be counted. The
    # abbreviations below are measures, not nouns -- "by how many k" and "by how
    # many mm" are not English, and both shipped in the first version of this.
    unit = t.unit_for(c)
    MEASURE_UNITS = {
        'k', 'mn', 'cr', 'pct', 'avg', 'lpa', 'kg', 'g', 'mg', 'mm', 't', 'k t',
        'k ha', 'MW', 'GWh', 'MHz', 'Mbps', 'mld', 'hrs', 'min', 'lakh', 'mt',
        'k/day', 'k seats', 'per day', 'per month', 'k orders', 'k cum',
        'k l/day', 'k sqft', 'Rs.', 'tonnes', 'k tonnes', 'mAh', 't',
    }
    countish = unit.isalpha() and unit.islower() and unit not in MEASURE_UNITS \
        and unit not in ('pct', 'avg')
    return finish_sa(
        ('By how many %s did %s exceed %s in %s?' if countish
         else 'How much higher is %s than %s in %s?') % (
            unit, hi, lo, t.cols[c]) if countish else
        ('How much higher is %s than %s in %s?' % (hi, lo, t.cols[c])),
        fmt_int(diff),
        'Two cells from the same column; the row heading chooses each one.',
        '%s reads %s and %s reads %s in %s, so the gap is %s.' % (
            hi, fmt_int(vhi), lo, fmt_int(vlo), t.cols[c], fmt_int(diff)),
        'Reading the pair from the same row instead of the same column is the '
        'mistake the item is built to catch.',
        'Subtract the two printed cells; nothing has to be converted first.',
        ['Data Interpretation', 'DIFF'],
    )


# --------------------------------------------------------------------------
# DEVICE: rank on a derived column
# IMS Mains Mixed DI ranks ports on revenue after multiplying tonnage by a rate,
# so the biggest row in one column is not the biggest on the derived measure.
# --------------------------------------------------------------------------
def rank_on_derived(t, rng):
    # A total across columns is only a total when they share a unit. Summing
    # households into megabits is arithmetic without a quantity behind it, so a
    # table with mixed units gets no ranking item.
    ranked_units = {}
    for i, u in enumerate(t.units):
        ranked_units.setdefault(u, []).append(i)
    usable = [i for i in range(t.ncols)
              if len([j for j in ranked_units[t.units[i]] if j != i]) >= 2]
    if not usable:
        raise Unsupported('no column has two others in its own unit to total')
    c = usable[rng.randrange(len(usable))]
    labels = t.labels
    derived = t.derive(lambda vals: sum(vals) - vals[c])
    best = argmax_unique(derived)
    if best is None:
        raise Unsupported('the derived column ties')
    val = dict(derived)[best]
    runner = sorted(derived, key=lambda kv: -kv[1])[1]
    biggest_printed = max(t.col(c), key=lambda kv: kv[1])[0]
    ranked = [lab for lab, _ in sorted(derived, key=lambda kv: -kv[1])]
    others = [lab for lab in ranked if lab != best]
    return finish_mcq(
        'Which %s had the largest total across the other %d %s combined, with %s '
        'left out?' % (t.rowhead, t.ncols - 1, t.cols_word, t.cols[c]),
        best,
        others,
        'The ranking is on a computed total, not on the printed column %s.' % t.cols[c],
        '%s totals %s once %s is excluded; the next best is %s at %s.' % (
            best, fmt_int(val), t.cols[c], runner[0], fmt_int(runner[1])),
        '%s has the largest printed %s and still is not the answer, because that '
        'column is the one being left out.' % (biggest_printed, t.cols[c]),
        'Add each row once, then drop the excluded cell; do not compare one column.',
        ['Data Interpretation', 'RANK'],
    )


# --------------------------------------------------------------------------
# DEVICE: count rows below a share threshold
# IMS Advanced DI 1 Q5/Q7 (ratio to headcount, percentage increase) reduced to
# its counting form.
# --------------------------------------------------------------------------
def count_below(t, rng):
    c = rng.randrange(t.ncols)
    threshold = rng.choice([20, 25, 30, 35])
    pairs = []
    for lab in t.labels:
        base = _base_for(t, lab)
        b = base[c] if len(base) > c else None
        if not b:
            continue
        pairs.append((lab, Fraction(t.val(lab, c)) * 100 / Fraction(b)))
    if not pairs:
        raise Unsupported('no row has a usable base in that column')
    hits = [lab for lab, s in pairs if s < threshold]
    return finish_mcq(
        'How many %s had %s below %d%% of the base for that row?' % (
            t.rowhead_plural, t.cols[c], threshold),
        fmt_int(len(hits)),
        _alts_int(len(hits), [1, -1, 2, -2, 3], hi=len(pairs)),
        'Below a share, not below a raw count: the base differs from row to row.',
        '%s; %d of %d rows fall below %d%%.' % (
            '; '.join('%s %s' % (lab, fmt_pct(s)) for lab, s in pairs),
            len(hits), len(pairs), threshold),
        'Counting the rows that clear the threshold instead of the rows that miss '
        'it is the wrong half of the table.',
        'Turn each row into a share of its base, then count the ones under the bar.',
        ['Data Interpretation', 'COUNT'],
    )


# --------------------------------------------------------------------------
# DEVICE: fewest servings of one item to clear every requirement
# PYQ 2026 Q44 and Q42, the hardest items in the set. Needs a requirement row.
# --------------------------------------------------------------------------
def one_item_servings(t, rng):
    if not t.refs:
        raise Unsupported('this table prints no requirement row')
    req = t.refs[0][1]
    usable = [lab for lab in t.labels
              if all(t.val(lab, k) > 0 for k in range(t.ncols) if req[k] > 0)]
    if not usable:
        raise Unsupported('every row is blank in at least one required column')
    label = usable[rng.randrange(len(usable))]
    vals = t._index[label]
    need = [ceil_div(req[k], vals[k]) for k in range(t.ncols)]
    key = max(need)
    per = ', '.join('%s needs %d' % (t.cols[k], need[k]) for k in range(t.ncols))
    return finish_sa(
        'If only %s is used, what is the smallest number of %s of %s that still '
        'meets every requirement shown?' % (label, t.noun, label),
        fmt_int(key),
        'The binding requirement is the largest single-item demand, because one '
        'serving count has to clear all of them at once.',
        'One %s of %s gives %s. The %s needed are %s, so the plan needs %s.' % (
            t.noun, label,
            ', '.join('%s %s' % (t.cols[k], fmt_int(vals[k])) for k in range(t.ncols)),
            t.noun, per, fmt_int(key)),
        'Adding the partial counts instead of taking the largest is the standard '
        'error; only the largest is binding.',
        'Take the ceiling of requirement divided by per-serving amount, per '
        'nutrient, and keep the biggest.',
        ['Data Interpretation', 'BOUND'],
    )


# --------------------------------------------------------------------------
# DEVICE: minimum of a derived quantity is at most X
# IMS Advanced DI 1 Q3/Q4 ("The minimum number of literate females in any
# country is at most ..."). The answer is the smallest derived value.
# --------------------------------------------------------------------------
def min_is_at_most(t, rng):
    # A subtraction only means something between columns measured in the same
    # unit. "Rooms minus occupancy" is arithmetic without a question behind it,
    # so the pair is drawn from columns that share a unit, or not at all.
    by_unit = {}
    for i, u in enumerate(t.units):
        by_unit.setdefault(u, []).append(i)
    pairs = [(v[0], v[1]) for v in by_unit.values() if len(v) >= 2 and v[0] != '']
    if not pairs:
        raise Unsupported('no two columns share a unit to subtract')
    c1, c2 = pairs[rng.randrange(len(pairs))]
    derived = t.derive(lambda vals: max(0, vals[c2] - vals[c1]))
    lo = argmin_unique(derived)
    if lo is None:
        raise Unsupported('the minimum of the derived column ties')
    val = dict(derived)[lo]
    return finish_mcq(
        'Taking %s minus %s in each row, the smallest such figure among the %s is '
        'at most' % (t.cols[c2], t.cols[c1], t.rowhead_plural),
        fmt_int(max(val, 0)),
        _alts_int(max(val, 0), [1, 2, -1, 3]),
        'The quantity is built per row first, then the minimum is taken; it is not '
        'the gap between the two column totals.',
        '%s gives the smallest %s - %s at %s, which is at most %s.' % (
            lo, t.cols[c2], t.cols[c1], fmt_int(val), fmt_int(max(val, 0))),
        'Subtracting the column totals gives a much larger number and answers a '
        'question nobody asked.',
        'Build the column once per row, then read off the smallest.',
        ['Data Interpretation', 'BOUND'],
    )


# --------------------------------------------------------------------------
# DEVICE: perturbation
# IMS Mains Mixed DI ("if X rose by 58 1/3% ..."). One cell moves, the total
# moves by less than the cell did.
# --------------------------------------------------------------------------
def perturbation(t, rng):
    c = rng.randrange(t.ncols)
    label = t.labels[rng.randrange(len(t.labels))]
    p = rng.choice([10, 15, 20, 25, 50])
    before = t.colsum(c)
    after = before + (t.val(label, c) * p) // 100
    delta = after - before
    return finish_sa(
        'If the %s figure for %s rose by %d%% and every other row was unchanged, by '
        'how many %s would the %s total rise?' % (
            t.cols[c], label, p, t.unit_for(c), t.cols[c]),
        fmt_int(delta),
        'The percentage applies to one cell, so the change is p% of that cell, not '
        'p% of the column.',
        '%d%% of %s is %s, and that is the whole change in the total.' % (
            p, fmt_int(t.val(label, c)), fmt_int(delta)),
        'Taking %d%% of the column total (%s) overstates the change.' % (
            p, fmt_int(before)),
        'Scale the one cell; the rest of the column does not move.',
        ['Data Interpretation', 'PERCENT'],
    )


# --------------------------------------------------------------------------
# DEVICE: composite cost
# IMS Advanced DI 1 Q12 (DTP per word, binding per page, cover per book). Two
# stages have to be composed; reading one stage as the whole is the trap.
# --------------------------------------------------------------------------
def composite_cost(t, rng):
    if not t.costable:
        raise Unsupported('this table does not count physical items to cost them')
    c = rng.randrange(t.ncols)
    label = t.labels[rng.randrange(len(t.labels))]
    per_page = rng.choice([2, 3, 4])
    pages_a = rng.choice([240, 300, 420])
    pages_b = rng.choice([180, 200, 220])
    cover = rng.choice([8, 10])
    units = t.val(label, c)
    cost_a = units * (pages_a * per_page + cover)
    cost_b = units * (pages_b * per_page + cover)
    key = cost_b - cost_a
    if key == 0:
        raise Unsupported('the two page counts give the same cost')
    return finish_mcq(
        'The %s figure for %s is %s units. Each unit runs to %d pages at Rs. %d a '
        'page plus a Rs. %d cover. If the page count falls from %d to %d and nothing '
        'else changes, by how many rupees does the total cost fall?' % (
            t.cols[c], label, fmt_int(units), pages_a, per_page, cover,
            pages_a, pages_b),
        fmt_int(abs(key)),
        [fmt_int(units * abs(pages_b - pages_a) * per_page // 10 or 1),
         fmt_int(abs(pages_b - pages_a) * per_page),
         fmt_int(abs(pages_a - pages_b) + cover)],
        'Only the page term changes; the cover charge is per unit and stays in '
        'both costs, so it must not enter the difference.',
        'Per unit the cost falls from Rs. %d to Rs. %d, a fall of Rs. %d, and there '
        'are %s units, so the total falls by Rs. %s.' % (
            pages_a * per_page + cover, pages_b * per_page + cover,
            abs(key) // units, fmt_int(units), fmt_int(abs(key))),
        'Charging the cover again in the difference, or forgetting to multiply by '
        'the number of units, both give options that are on the list.',
        'Diff the per-unit cost, then multiply once by the unit count.',
        ['Data Interpretation', 'COST'],
    )


# --------------------------------------------------------------------------
# DEVICE: weighted mean against the simple mean of the same column
# The IMS "average price has to be weighted by volume" item, and the Notion note
# on choosing the right base. The simple mean is always the first distractor,
# because reporting it is the specific wrong first move the item exists to catch.
# --------------------------------------------------------------------------
def weighted_mean(t, rng):
    if t.weight_col is None:
        raise Unsupported('this caselet names no count column to weight by')
    w = t.weight_col
    # The averaged column must be measured per unit of the weight column, so a
    # percentage or a duration cannot be averaged against a count.
    plain = [i for i in range(t.ncols) if i != w and t.units[i] not in ('pct', '%')]
    if not plain:
        raise Unsupported('no value column to weight')
    v = plain[rng.randrange(len(plain))]

    top = sum(t.val(lab, v) * t.val(lab, w) for lab in t.labels)
    bottom = sum(t.val(lab, w) for lab in t.labels)
    if not bottom:
        raise Unsupported('the weight column totals zero')
    weighted = Fraction(top, bottom)
    simple = Fraction(sum(t.val(lab, v) for lab in t.labels), len(t.labels))
    if abs(float(weighted) - float(simple)) < 1:
        raise Unsupported('the weighted and simple means agree to the nearest unit')

    key = '%.1f' % round(float(weighted), 1)
    simple_s = '%.1f' % round(float(simple), 1)
    return finish_mcq(
        'Taking the %s together, the total %s divided by the total %s gives an '
        'average %s of approximately' % (
            t.rowhead_plural, t.cols[v], t.cols[w], t.cols[v]),
        key,
        [simple_s,
         '%.1f' % round(float(max(t.val(lab, v) for lab in t.labels)), 1),
         '%.1f' % round(float(weighted) * 2, 1)],
        'This is a weighted mean: the total of one column over the total of another. '
        'Averaging the column on its own throws the weights away.',
        '%s times %s totals %s, and the weights total %s, so the weighted mean is %s. '
        'The simple mean is %s, which answers a different question.' % (
            t.cols[v], t.cols[w], fmt_int(top), fmt_int(bottom), key, simple_s),
        'Reporting %s is the simple mean of the column and ignores how large each row '
        'is, which is exactly the trap the item is built around.' % simple_s,
        'Multiply each row once, add, then divide by the weights; do not average the '
        'column on its own.',
        ['Data Interpretation', 'AVERAGE'],
    )


# --------------------------------------------------------------------------
# DEVICE: how many rows sit above the row average
# IMS Advanced DI 1 Q6 (difference against the start of year) in counting form.
# --------------------------------------------------------------------------
def count_above_mean(t, rng):
    c = rng.randrange(t.ncols)
    vals = [v for _, v in t.col(c)]
    mean = Fraction(sum(vals), len(vals))
    above = [lab for lab, v in t.col(c) if v > mean]
    return finish_mcq(
        'How many %s were above the average %s of all %d rows?' % (
            t.rowhead_plural, t.cols[c], len(vals)),
        fmt_int(len(above)),
        _alts_int(len(above), [-1, 1, 2, -2, 3], hi=len(vals)),
        'The average is over every row, including the ones below it.',
        'The column totals %s over %d rows, so the average is %s, and %d rows sit '
        'above it.' % (fmt_int(sum(vals)), len(vals),
                       ('%.1f' % float(mean)).rstrip('0').rstrip('.'), len(above)),
        'Half the rows being above average is only true when the values are '
        'symmetric; here they are not.',
        'Total the column, divide by the row count, then count the rows above it.',
        ['Data Interpretation', 'COUNT'],
    )


# --------------------------------------------------------------------------
# DEVICE: requirement least well satisfied by one of everything
# PYQ 2026 Q45, the exact shape: sum a column of the table and compare it with
# each requirement.
# --------------------------------------------------------------------------
def least_satisfied(t, rng):
    if not t.refs:
        raise Unsupported('this table prints no requirement row')
    req = t.refs[0][1]
    totals = t.totals()
    shares = [Fraction(totals[k]) * 100 / Fraction(req[k]) for k in range(t.ncols)]
    worst = min(range(t.ncols), key=lambda k: shares[k])
    label = t.cols[worst]
    # The answer names a column, so the distractors are the other column names.
    # Offering percentages here would print the reading inside the option list
    # and give the key away on inspection.
    others = [t.cols[k] for k in range(t.ncols) if k != worst]
    return finish_mcq(
        'Taking one of each of the %s in turn, which of the %s is satisfied by the '
        'smallest percentage of its own requirement?' % (
            t.rowhead_plural, t.cols_word),
        label,
        others,
        'Every column is measured against its own requirement, so the column with '
        'the biggest total need not be the one closest to its target.',
        'One of each totals %s, and against the requirements that is %s, so %s is '
        'the least satisfied.' % (
            ', '.join('%s %s' % (t.cols[k], fmt_int(totals[k])) for k in range(t.ncols)),
            ', '.join('%s %s' % (t.cols[k], fmt_pct(shares[k])) for k in range(t.ncols)),
            label),
        'Comparing the raw totals picks the smallest column, which is not the same '
        'as the column furthest short of its own requirement.',
        'Divide each column total by its requirement before comparing.',
        ['Data Interpretation', 'PERCENT'],
    )


# --------------------------------------------------------------------------
# DEVICE: shortfall after a fixed allocation
# PYQ 2026 Q41/Q43 ("if two servings of milk are part of the plan, then the
# minimum number of servings of any other single item").
# --------------------------------------------------------------------------
def shortfall_after_fixed(t, rng):
    if not t.refs:
        raise Unsupported('this table prints no requirement row')
    req = t.refs[0][1]
    fixed = t.labels[rng.randrange(len(t.labels))]
    k = rng.choice([2, 3])
    remaining = [req[i] - k * t.val(fixed, i) for i in range(t.ncols)]
    short = max(range(t.ncols), key=lambda i: remaining[i])
    key = max(remaining[short], 0)
    return finish_sa(
        'A plan already includes %d %s of %s. How much of %s is still required, in '
        'the units the table uses?' % (k, t.noun, fixed, t.cols[short]),
        fmt_int(key),
        'The fixed quantity is subtracted from each requirement before the largest '
        'remaining gap is read off.',
        '%d %s of %s give %s, so the shortfalls are %s; the largest is %s.' % (
            k, t.noun, fixed,
            ', '.join('%s %s' % (t.cols[i], fmt_int(k * t.val(fixed, i)))
                      for i in range(t.ncols)),
            ', '.join('%s %s' % (t.cols[i], fmt_int(v)) for i, v in enumerate(remaining)),
            fmt_int(key)),
        'Subtracting the fixed quantity from only one measure leaves the rest at '
        'their full requirement and picks the wrong column.',
        'Multiply the fixed item once, subtract from every requirement, keep the '
        'largest gap.',
        ['Data Interpretation', 'BOUND'],
    )


# --------------------------------------------------------------------------
# DEVICE: ratio of two derived figures
# IMS Advanced DI 1 Q8 ("the approximate difference between ... the highest and
# the lowest at end of year") uses a derived column at both ends.
# --------------------------------------------------------------------------
def ratio_of_totals(t, rng):
    # A ratio of two totals needs both totals in the same unit. Weight over
    # charge is grams divided by minutes: a number with no reading behind it.
    same = {}
    for i, u in enumerate(t.units):
        same.setdefault(u, []).append(i)
    pairs = [v for v in same.values() if len(v) >= 2 and v[0] != '']
    if not pairs:
        raise Unsupported('no two columns share a unit to take a ratio of')
    pick = pairs[rng.randrange(len(pairs))]
    c1, c2 = pick[0], pick[1]
    a = t.colsum(c1)
    b = t.colsum(c2)
    if not b:
        raise Unsupported('the denominator column totals zero')
    g = Fraction(a, b)
    key = '%.2f' % round(float(g), 2)
    return finish_mcq(
        'The ratio of the total %s to the total %s across all rows is closest to' % (
            t.cols[c1], t.cols[c2]),
        key,
        ['%.2f' % round(float(Fraction(b, a)), 2),
         '%.2f' % round(float(Fraction(a + b, b)), 2),
         '%.2f' % round(float(Fraction(a, b) * 2), 2)],
        'Both sides of a ratio are totals of their own column, not one cell each.',
        '%s totals %s and %s totals %s, so the ratio is %s.' % (
            t.cols[c1], fmt_int(a), t.cols[c2], fmt_int(b), key),
        'Inverting the ratio is offered, so the direction has to be read from the '
        'wording.',
        'Total each column, then divide once.',
        ['Data Interpretation', 'RATIO'],
    )


# --------------------------------------------------------------------------
# DEVICE: largest gap between two adjacent ranked rows
# The Mains Mixed DI perturbation set ranks on a computed total and then asks
# where the ranking actually breaks.
# --------------------------------------------------------------------------
def biggest_drop(t, rng):
    c = rng.randrange(t.ncols)
    ranked = sorted(t.col(c), key=lambda kv: -kv[1])
    gaps = [(ranked[i][0], ranked[i + 1][0], ranked[i][1] - ranked[i + 1][1])
            for i in range(len(ranked) - 1)]
    best = max(gaps, key=lambda g: g[2])
    tied = sum(1 for g in gaps if g[2] == best[2])
    if tied != 1:
        raise Unsupported('two adjacent gaps are the same size')
    return finish_mcq(
        'Ranking the %s by %s from highest to lowest, between which two adjacent '
        'rows is the fall the largest?' % (t.rowhead_plural, t.cols[c]),
        '%s and %s' % (best[0], best[1]),
        ['%s and %s' % (g[0], g[1]) for g in gaps if g is not best][:3],
        'The fall is between neighbours in the ranking, not between the top row '
        'and the bottom row.',
        'The ranking is %s; the largest step down is %s to %s at %s.' % (
            ', '.join('%s (%s)' % (lab, fmt_int(v)) for lab, v in ranked),
            best[0], best[1], fmt_int(best[2])),
        'Measuring top row minus bottom row spans the whole table and is not a '
        'single step.',
        'Sort once, then compare each row with the one below it.',
        ['Data Interpretation', 'RANK'],
    )


# --------------------------------------------------------------------------
# DEVICE: read one named cell, or a row's own total
# PYQ analogue: 2024 Q42 and Q43 ("The number of votes obtained by B in S2 is",
# "The number of votes obtained by A in S5 is"), 2021 Q28 ("Total points Team F
# scored was"), 2025 Q43 read as a cell. This is the commonest shape of all in
# the real papers -- a single named value -- and the shelf had none of it: every
# read it carried was a share, a ratio or a comparison.
#
# It is deliberately the easiest device here. A DI paper needs a few items a
# careful candidate can bank, and a mock made only of two-condition thresholds
# and weighted means trains a candidate to skip the block.
# --------------------------------------------------------------------------
def read_cell(t, rng):
    label = t.labels[rng.randrange(len(t.labels))]
    c = rng.randrange(t.ncols)
    v = t.val(label, c)
    if v == 0:
        raise Unsupported('a zero cell is not worth asking for')
    # Distractors are the neighbouring readings: the same row in another column,
    # and the same column in another row. Both are what a misread of the grid
    # actually produces, so neither can be ruled out without looking.
    # Every other cell of the same row, then every other cell of the same
    # column, which is the set a misread of the intersection actually produces.
    # A five-row, four-column table has enough distinct values for three; a small
    # or repetitive one may not, so last resort is the value's own neighbours.
    others = [t.val(label, j) for j in range(t.ncols) if j != c]
    others += [t.val(lab, c) for lab in t.labels if lab != label]
    others += [v + d for d in (1, -1, 10, -10, 2, -2)]
    alts, seen = [], {fmt_int(v)}
    for o in others:
        if o != v and o >= 0 and fmt_int(o) not in seen:
            seen.add(fmt_int(o))
            alts.append(fmt_int(o))
        if len(alts) == 3:
            break
    assert len(alts) == 3, 'could not build three distractors for a cell read'
    # The column is named by its own heading rather than by its unit. A unit is
    # not unique -- two columns can both be in thousands -- so a prompt phrased
    # as "the number of kg in D3" cannot be re-derived from the table, and the
    # verifier has no way to know which column was meant.
    return finish_mcq(
        'What is the %s recorded for %s?' % (t.cols[c], label),
        fmt_int(v),
        alts,
        'One named cell, read on the intersection of its row and its column.',
        '%s is on row %s and column %s, and the grid reads %s there.' % (
            t.cols[c], label, t.cols[c], fmt_int(v)),
        'The nearby values are the same row in another column or another row in '
        'the same column, which is the wrong intersection.',
        'Find the row label, then the column heading, then the cell.',
        ['Data Interpretation', 'READ'],
    )


# --------------------------------------------------------------------------
# DEVICE: a row's own total across its columns
# --------------------------------------------------------------------------
def row_total(t, rng):
    # A row total adds the columns of one row. That is only a quantity when the
    # columns share a unit: "Total states for M2 = 966" was 640mm + 520mm + 38%
    # + 81%, four different things added together, printed as a number. Of the 50
    # caselets, 44 mix units across their columns, so this refuses nearly all of
    # them rather than asking a question with no answer behind it.
    if len(set(t.units)) != 1:
        raise Unsupported('the row mixes units, so it has no total')
    label = t.labels[rng.randrange(len(t.labels))]
    total = t.rowsum(label)
    if not total:
        raise Unsupported('a zero row has no total')
    alt_labs = [x for x in t.labels if x != label]
    alts = [fmt_int(t.rowsum(alt_labs[i])) for i in range(min(3, len(alt_labs)))]
    seen = {fmt_int(total)}
    out = []
    for a in alts:
        if a not in seen:
            seen.add(a)
            out.append(a)
    while len(out) < 3:
        out.append(fmt_int(total + len(out) + 1))
    return finish_mcq(
        'The total of all %s measures for %s is' % (
            {3: 'three', 4: 'four', 5: 'five', 6: 'six'}.get(t.ncols, str(t.ncols)),
            label),
        fmt_int(total),
        out[:3],
        'A row total is every column of that one row added; it is not a column '
        'total and it is not the row\'s largest cell.',
        '%s reads %s across its %d columns, which sums to %s.' % (
            label, ' + '.join(fmt_int(v) for v in t._index[label]), t.ncols,
            fmt_int(total)),
        'Reading down a column instead of across the row is the usual slip.',
        'Add across the one row.',
        ['Data Interpretation', 'ROWSUM'],
    )


# --------------------------------------------------------------------------
# DEVICE: highest row on a printed column
# PYQ analogue: 2021 Q27 "Which team has the highest number of draws", 2025
# Q41 "Which month had the highest percentage decline ...", 2024 Q44 "the
# lowest number of votes were in". The plainest DI item there is, and the shelf
# did not carry it at all -- every ordering item it had was on a derived
# measure.
# --------------------------------------------------------------------------
def extreme_row(t, rng):
    c = rng.randrange(t.ncols)
    ranked = sorted(t.col(c), key=lambda kv: -kv[1])
    top, bottom = ranked[0], ranked[-1]
    # Both ends have to be unambiguous. Checking only the top let a question
    # through that asked for the highest value in a column where G1 and G3 tied
    # at the bottom, and then asked "which of the following had the lowest" --
    # two correct answers, one key.
    if top[1] == ranked[1][1]:
        raise Unsupported('two rows tie for the top of that column')
    if bottom[1] == ranked[-2][1]:
        raise Unsupported('two rows tie for the bottom of that column')
    want_high = rng.random() < 0.6
    pick = top if want_high else bottom
    word = 'highest' if want_high else 'lowest'
    other = [lab for lab, _ in ranked if lab != pick[0]]
    rng.shuffle(other)
    return finish_mcq(
        'Which %s had the %s %s?' % (t.rowhead, word, t.cols[c]),
        pick[0],
        other[:3],
        'The whole column has to be compared; the answer is the row at one end '
        'of the order, not the row with the largest total.',
        '%s reads %s and %s reads %s, so the %s is %s.' % (
            pick[0], fmt_int(pick[1]),
            (bottom if want_high else top)[0],
            fmt_int((bottom if want_high else top)[1]),
            word, pick[0]),
        'Picking the row that is biggest on another column is the usual slip: '
        'these columns are not ranked together.',
        'Scan the one column and take its end.',
        ['Data Interpretation', 'EXTREME'],
    )


# --------------------------------------------------------------------------
# DEVICE: change from the previous row
# PYQ analogue: 2025 Q41 and Q43 ("the highest percentage decline ... as
# compared to the previous month", "By what percentage did net sales for June
# increase as compared to May"). The table is read as an ordered series, which
# no other device here does.
# --------------------------------------------------------------------------
def period_change(t, rng):
    c = rng.randrange(t.ncols)
    rows = t.col(c)
    if len(rows) < 3:
        raise Unsupported('too few rows to compare consecutive periods')
    steps = []
    for i in range(1, len(rows)):
        (la, va), (lb, vb) = rows[i - 1], rows[i]
        if not va:
            continue
        steps.append((lb, la, vb - va, 100.0 * (vb - va) / va))
    if len(steps) < 2:
        raise Unsupported('no two comparable periods')
    gainers = [st for st in steps if st[2] > 0 and st[3] < 300]
    if not gainers:
        raise Unsupported('the column only falls')
    best = max(gainers, key=lambda st: st[3])
    pct = 100.0 * best[2] / t.val(best[1], c)
    # The distractors are other *positive* rises in the same column, or, when the
    # column has too few, values a few points either side of the key. A negative
    # number offered against a question that says "rise" is one a candidate
    # rejects without reading the table.
    other = [st for st in steps if st is not best and st[2] > 0 and st[3] < 300]
    rng.shuffle(other)
    alts = [fmt_pct(100.0 * st[2] / t.val(st[1], c)) for st in other[:3]]
    for d in (5, -5, 10, -10, 15, -15):
        if len(alts) >= 3:
            break
        cand = fmt_pct(pct + d)
        if cand not in alts and pct + d > 0:
            alts.append(cand)
    assert len(alts) >= 3, 'could not build three percentage distractors'
    return finish_mcq(
        'By what percentage did %s rise from %s to %s?' % (
            t.cols[c], best[1], best[0]),
        fmt_pct(pct),
        alts[:3],
        'A percentage change divides the difference by the *earlier* value, not '
        'by the later one and not by the row total.',
        '%s reads %s and %s reads %s, a rise of %s, which is %s of %s.' % (
            best[1], fmt_int(t.val(best[1], c)), best[0], fmt_int(t.val(best[0], c)),
            fmt_int(best[2]), fmt_pct(pct), fmt_int(t.val(best[1], c))),
        'Dividing by the later value gives a smaller percentage and is the '
        'commonest wrong option on this item type.',
        'Difference over the earlier figure, once.',
        ['Data Interpretation', 'CHANGE'],
    )


# --------------------------------------------------------------------------
# DEVICE: average of a column over the rows
# PYQ analogue: 2019 Q56 "Average annual exports for the given period
# (2006-2017) was approximately". A total divided by the number of rows.
# --------------------------------------------------------------------------
def column_average(t, rng):
    c = rng.randrange(t.ncols)
    total = t.colsum(c)
    n = len(t.labels)
    if not total or not n:
        raise Unsupported('a zero column has no average worth asking for')
    mean = total / float(n)
    # Options are the neighbouring readings a candidate gets by summing wrong:
    # the total itself, the total over one row fewer, and the largest cell.
    biggest = max(v for _, v in t.col(c))
    alts = [fmt_int(round(mean / 10.0) * 10),  # nearest rounded decade
            fmt_int(round(mean) - max(1, int(round(mean * 0.1)))),
            fmt_int(biggest if abs(biggest - mean) > 1 else total)]
    return finish_mcq(
        'The average %s over the %d %s, to the nearest whole number, is' % (
            t.cols[c], n, t.rowhead_plural),
        fmt_int(round(mean)),
        alts,
        'An average over the rows is the column total divided by the count of '
        'rows -- not the total, and not the middle row.',
        'The column totals %s over %d rows, so the mean is %s.' % (
            fmt_int(total), n, fmt_int(round(mean))),
        'Reporting the column total, or the middle row read off the table, '
        'answers a different question.',
        'Sum the column once, divide by the row count.',
        ['Data Interpretation', 'AVERAGE'],
    )


# --------------------------------------------------------------------------
# the catalogue
# --------------------------------------------------------------------------
CORE = [
    read_cell,
    row_total,
    share_of_column,
    extreme_row,
    column_average,
    period_change,
    twin_condition,
    row_gap,
    rank_on_derived,
    count_below,
    min_is_at_most,
    perturbation,
    weighted_mean,
    count_above_mean,
    ratio_of_totals,
    biggest_drop,
]

NEEDS_REF = [
    one_item_servings,
    least_satisfied,
    shortfall_after_fixed,
]

ALL = {fn.__name__: fn for fn in CORE}


def for_table(t, wants):
    """The device functions a caselet can carry, in the requested order."""
    out = []
    for name in wants:
        if name in ALL:
            out.append(ALL[name])
        else:
            match = [fn for fn in NEEDS_REF if fn.__name__ == name]
            if not match:
                raise KeyError('no device named %r' % name)
            if not t.refs:
                raise ValueError('device %r needs a requirement row' % name)
            out.append(match[0])
    return out


# --------------------------------------------------------------------------
# MCQ forms of the two requirement devices
#
# The 2026 paper prints its servings items as MCQs with four small numbers, and
# these sets are all-MCQ, so the same computation is offered as options rather
# than a number pad. The arithmetic is shared with the typed form above; only the
# packaging differs, so the two cannot drift apart.
# --------------------------------------------------------------------------
def one_item_servings_mcq(t, rng):
    if not t.refs:
        raise Unsupported('this table prints no requirement row')
    req = t.refs[0][1]
    usable = [lab for lab in t.labels
              if all(t.val(lab, k) > 0 for k in range(t.ncols) if req[k] > 0)]
    if not usable:
        raise Unsupported('every row is blank in at least one required column')
    label = usable[rng.randrange(len(usable))]
    vals = t._index[label]
    need = [ceil_div(req[k], vals[k]) for k in range(t.ncols)]
    key = max(need)
    per = ', '.join('%s needs %d' % (t.cols[k], need[k]) for k in range(t.ncols))
    return finish_mcq(
        'If only %s is used, what is the smallest number of %s of %s that still '
        'meets every requirement in the table?' % (label, t.noun, label),
        fmt_int(key),
        [fmt_int(key + 1), fmt_int(sum(need)), fmt_int(max(1, key - 1))],
        'One serving count has to clear every requirement at once, so the largest '
        'single demand is binding.',
        'One %s of %s gives %s. The %s needed are %s, so the plan needs %s.' % (
            t.noun, label,
            ', '.join('%s %s' % (t.cols[k], fmt_int(vals[k])) for k in range(t.ncols)),
            t.noun, per, fmt_int(key)),
        'Summing the partial counts gives a number that clears nothing extra; it is '
        'offered as an option.',
        'Ceiling of requirement over per-serving amount, per nutrient, then the '
        'largest.',
        ['Data Interpretation', 'BOUND'],
    )


def shortfall_after_fixed_mcq(t, rng):
    if not t.refs:
        raise Unsupported('this table prints no requirement row')
    req = t.refs[0][1]
    fixed = t.labels[rng.randrange(len(t.labels))]
    k = rng.choice([2, 3])
    remaining = [req[i] - k * t.val(fixed, i) for i in range(t.ncols)]
    ranked = sorted(range(t.ncols), key=lambda i: -remaining[i])
    short = ranked[0]
    key = max(remaining[short], 0)
    if t.ncols < 4:
        raise Unsupported('a "which column, by how much" option list needs 4 columns')
    # One option per column, largest gap first. The amounts supplied are not
    # offered: a "by 0" option is not a distractor, it is a giveaway that the
    # subtraction was done in the wrong direction.
    return finish_mcq(
        'A plan already includes %d %s of %s. Which requirement is furthest from '
        'being met, and by how much?' % (k, t.noun, fixed),
        '%s, by %s' % (t.cols[short], fmt_int(key)),
        ['%s, by %s' % (t.cols[i], fmt_int(max(remaining[i], 0)))
         for i in ranked[1:]],
        'The fixed quantity comes off every requirement before the largest gap is '
        'read off, and the gap is measured after the subtraction.',
        '%d %s of %s supply %s, so the shortfalls are %s; the largest is %s at %s.' % (
            k, t.noun, fixed,
            ', '.join('%s %s' % (t.cols[i], fmt_int(k * t.val(fixed, i)))
                      for i in range(t.ncols)),
            ', '.join('%s %s' % (t.cols[i], fmt_int(v)) for i, v in enumerate(remaining)),
            t.cols[short], fmt_int(key)),
        'Reporting the amount supplied instead of the amount still short reverses '
        'the subtraction and is offered with the same column name.',
        'Multiply once, subtract from every requirement, keep the largest gap.',
        ['Data Interpretation', 'BOUND'],
    )


ALL['one_item_servings_mcq'] = one_item_servings_mcq
ALL['shortfall_after_fixed_mcq'] = shortfall_after_fixed_mcq

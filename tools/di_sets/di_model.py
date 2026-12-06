"""Tables for the DI rebuild, and the arithmetic every device reads through.

One rule holds the whole build together: a question never sees a number that is
not printed in the caselet. The Table object is rendered to the passage text
first, and the prompt's answer is computed from that rendering. The verifier
then re-parses the rendering and re-derives the key with its own arithmetic, so
"the key does not match the table the student reads" is a build failure rather
than a review note.

Every figure is synthetic. The *devices* are taken from the material in Drive
(the IPMAT Indore 2026 paper and the IMS Advanced DI / Mains Mixed DI libraries);
no source number or source table is reproduced.
"""

from fractions import Fraction
import math
import re


class Unsupported(Exception):
    """Raised by a device when this table cannot carry it.

    A tie, a zero divisor or a requirement row that is absent is not a bug in the
    device -- it is the table saying "not this question". The block builder
    catches it and offers the slot to the next device, so a caselet is never
    forced into a question it cannot support, and a genuinely broken device still
    raises a real AssertionError.
    """


# --------------------------------------------------------------------------
# rounding
# --------------------------------------------------------------------------
def r1(x):
    """One decimal place, half away from zero, as a float.

    Percentages in this bank are answered to one decimal place, and the option
    list has to be built from the same rounding the candidate will do. Python's
    round() is banker's rounding, which would key 26.25 as 26.2 while a student
    writes 26.3; the +0.5 floor form does what a student does.
    """
    f = float(x)
    return math.floor(abs(f) * 10 + 0.5) / 10 * (1 if f >= 0 else -1)


def pct(part, whole):
    """part as a percentage of whole, or None when whole is zero."""
    if not whole:
        return None
    return Fraction(part) * 100 / Fraction(whole)


def ceil_div(a, b):
    """Smallest integer n with n*b >= a, for a >= 0 and b > 0."""
    return -((-a) // b)


def fmt_int(x):
    """A plain integer string. No thousands separator: the number pad has none."""
    return str(int(x))


def fmt_pct(x):
    """A percentage to one decimal place, e.g. '26.3%'. Trailing .0 is kept."""
    return ('%.1f%%' % r1(x))


# --------------------------------------------------------------------------
# the table
# --------------------------------------------------------------------------
class Table:
    """A printed table: a row header, named columns, entity rows, optional refs.

    `refs` are the rows that state a condition rather than an observation -- the
    MDR row of the 2026 nutrition caselet, or a "target" row. They are printed in
    the same table so the reading is one grid, but argmax / argmin / counts never
    consider them, which is the whole reason they are held apart.
    """

    def __init__(self, rowhead, cols, rows, refs=None,
                 rowhead_plural=None, cols_word=None, units=None, noun=None,
                 costable=False, weight_col=None):
        # The three naming slots below exist so a question can be written in
        # English ("which country", "per serving", "in mg") without the device
        # having to know what the caselet is about.
        self.rowhead = rowhead
        self.rowhead_plural = rowhead_plural or (rowhead + 's')
        self.rowhead_singular = rowhead
        self.cols_word = cols_word or 'columns'
        self.units = list(units) if units else [''] * len(cols)
        # What one row is counted in when a question asks "how many of these".
        # A food caselet counts servings, a fertiliser caselet counts bags; the
        # device must not say "servings of C5" on a battery table.
        self.noun = noun or 'units'
        # True only where a row is a batch of physical items that can carry a
        # page count and a cover price. Set on the publication caselet; without
        # it, a costing question about "pages per household" is nonsense.
        self.costable = costable
        # The column that acts as a count when a column is to be weighted -- the
        # tonnage behind a rate, the copies behind a price. Named per caselet
        # rather than guessed from the unit, because "k" is a unit of orders in
        # one table and of rupees in another.
        self.weight_col = cols.index(weight_col) if weight_col in cols else None
        self.cols = list(cols)
        self.rows = [(str(lab), [int(v) for v in vals]) for lab, vals in rows]
        self.refs = [(str(lab), [int(v) for v in vals]) for lab, vals in (refs or [])]
        assert self.rows, 'a table needs at least one entity row'
        for lab, vals in self.rows + self.refs:
            assert len(vals) == len(self.cols), '%s has %d values for %d columns' % (
                lab, len(vals), len(self.cols))
        self._index = {lab: vals for lab, vals in self.rows}
        assert len(self._index) == len(self.rows), 'duplicate row label'

    # -- shape ------------------------------------------------------------
    @property
    def ncols(self):
        return len(self.cols)

    @property
    def labels(self):
        return [lab for lab, _ in self.rows]

    def __len__(self):
        return len(self.rows)

    # -- reading ----------------------------------------------------------
    def val(self, label, col):
        return self._index[label][col]

    def ref(self, label, col):
        for ref_label, vals in self.refs:
            if ref_label == label:
                return vals[col]
        raise KeyError('%s is not a reference row of this table' % label)

    def has_ref(self, label):
        return any(ref_label == label for ref_label, _ in self.refs)

    def col(self, i):
        return [(lab, vals[i]) for lab, vals in self.rows]

    def rowsum(self, label):
        return sum(self._index[label])

    def colsum(self, i):
        return sum(v for _, v in self.col(i))

    def totals(self):
        return [self.colsum(i) for i in range(self.ncols)]

    @property
    def base_word(self):
        """What a row's denominator is called, decided by the printed table.

        With a requirement row the denominator is that requirement; without one
        it is the row's own total. Saying "the base for that row" in both cases
        was wrong on every threshold caselet, because there the base belongs to
        the requirement, not the row.
        """
        return 'requirement' if self.refs else 'row total'

    def unit_for(self, i):
        return self.units[i] or 'units'

    def grand(self):
        return sum(self.rowsum(lab) for lab in self.labels)

    # -- derived columns ---------------------------------------------------
    def derive(self, fn):
        """A new column computed from each row, as [(label, value), ...].

        `fn` receives the row's values and returns a Fraction or int. This is how
        the "late trains" column of the railway caselet is built from the two
        printed columns, rather than being printed and copied: the derived value
        is recomputed from what the candidate can see.
        """
        return [(lab, fn(vals)) for lab, vals in self.rows]

    # -- rendering ---------------------------------------------------------
    def lines(self):
        out = [' | '.join([self.rowhead] + self.cols)]
        for lab, vals in self.rows:
            out.append(' | '.join([lab] + [fmt_int(v) for v in vals]))
        for lab, vals in self.refs:
            out.append(' | '.join([lab] + [fmt_int(v) for v in vals]))
        return out

    def text(self):
        return '\n'.join(self.lines())

    # -- parsing (the verifier's entry point) ------------------------------
    @classmethod
    def parse(cls, text):
        """Rebuild a table from its printed form.

        Deliberately strict: a row must carry exactly one cell per column, so a
        table that renders crooked fails the verify step instead of being read
        with a shifted column.
        """
        lines = [ln.strip() for ln in text.strip().splitlines() if ln.strip()]
        assert lines, 'empty table text'
        head = [c.strip() for c in lines[0].split('|')]
        rowhead = head[0]
        cols = head[1:]
        rows, refs = [], []
        for ln in lines[1:]:
            cells = [c.strip() for c in ln.split('|')]
            assert len(cells) == len(head), 'row %r has %d cells, table has %d columns' % (
                ln, len(cells), len(head))
            label = cells[0]
            vals = [int(c.replace(',', '')) for c in cells[1:]]
            # A reference row is one whose label reads like a condition. The
            # caselets all label theirs explicitly, and `Table.refs` is the only
            # place they appear, so this is a property of the printed text.
            if label.lower().startswith(('required', 'target', 'minimum required', 'norm')):
                refs.append((label, vals))
            else:
                rows.append((label, vals))
        return cls(rowhead, cols, rows, refs)


# --------------------------------------------------------------------------
# uniqueness helpers -- used when a caselet is built, not at question time
# --------------------------------------------------------------------------
def argmax_unique(pairs):
    """The label with the strictly largest value, or None when it is a tie.

    "Which X had the most Y" with a tie is an unanswerable question, and the
    older DI shelf shipped several. Every extreme question in this bank goes
    through this function, and the caselet asserts on the result, so a tie is a
    build error rather than a question with two right answers.
    """
    best, best_val, tie = None, None, False
    for lab, v in pairs:
        if best_val is None or v > best_val:
            best, best_val, tie = lab, v, False
        elif v == best_val:
            tie = True
    return None if tie else best


def argmin_unique(pairs):
    flipped = [(lab, -v) for lab, v in pairs]
    return argmax_unique(flipped)


def unique_max(pairs):
    lab = argmax_unique(pairs)
    if lab is None:
        return None
    return [v for l, v in pairs if l == lab][0]

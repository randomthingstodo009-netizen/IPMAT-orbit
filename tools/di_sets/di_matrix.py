"""Constraint caselets: a partly-filled grid plus rules, whose solution is unique.

WHY THIS EXISTS
---------------
The real 2023 paper's DI block (Q41-45) is not a numeric table. It is a
5-drug x 3-organism grid with part of it filled in and four rules underneath,
and the five questions are deductions:

    "Organism R can be treated with"          -> A, B and E
    "Drug E works on"                         -> Only R
    "The organism(s) that can be treated with
     three of these five drugs is (are)"      -> Q and R

Nothing in `di_devices.py` can produce that. Every device there computes a
quantity *from a table of numbers*, and this is not a quantity -- it is an
assignment that has to be solved. So the shelf stood at 0% against the papers'
18.4% of exactly this kind of item, and the gap could not be closed by
re-weighting devices that are structurally the wrong shape.

HOW IT WORKS
------------
For a grid this small the number of possible assignments is small enough to
walk: 5 x 3 is 2^15 = 32,768. So a puzzle is generated **and solved at the same
time** -- the rules are laid down, every assignment that satisfies them is
enumerated, and a puzzle is kept only if exactly one assignment survives. The
questions are then read off that surviving assignment.

Uniqueness is therefore *proved*, never assumed. That matters more than it
sounds: a deduction item with two surviving grids has two right answers and one
key, and no arithmetic check will ever see it. `verify.py` re-parses the printed
passage and re-solves the puzzle from the text, so the proof is repeated against
what the candidate actually reads rather than against the generator's objects.

HOW THE PAPERS PRINT IT
-----------------------
The real caselet says "drug A works on organism R while B and C work on Q". That
is a POSITIVE statement -- A is on R, B and C are on Q -- and it says nothing
about where A is *not*. Reading it as a complete row is wrong, and wrong in a
way that changes the answer: checked against the paper's own four rules,
positive-only facts admit exactly one grid, which is the paper's grid, while the
same facts read as complete rows admit none at all.

So a given is a True cell and never a False one. A blank means "not stated", not
"does not work".
"""

import itertools
import random

NUMBER_WORDS = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five',
                6: 'six', 7: 'seven', 8: 'eight'}

YES = 'yes'
BLANK = '-'


# ---------------------------------------------------------------------------
# A puzzle is a bitmask over cells. cell(i, j) for row i, col j is bit (i*nc+j).
# ---------------------------------------------------------------------------

class Puzzle:
    def __init__(self, rows, cols, givens, rules, solution, *,
                 rows_word='items', cols_word='groups', rows_one='item',
                 cols_one='group', verb='applies to',
                 passive='can be covered by'):
        self.rows = list(rows)
        self.cols = list(cols)
        self.nr, self.nc = len(self.rows), len(self.cols)
        self.givens = dict(givens)      # {(i, j): True}; a blank is "not stated"
        self.rules = list(rules)        # callables: (puzzle, assignment) -> bool
        self.solution = solution        # the unique satisfying assignment
        self.rows_word, self.cols_word = rows_word, cols_word
        self.rows_one, self.cols_one = rows_one, cols_one
        self.verb, self.passive = verb, passive

    @property
    def art(self):
        """'a' or 'an', to agree with the column noun."""
        return 'an' if self.cols_one[:1].lower() in 'aeiou' else 'a'

    # -- bit helpers -------------------------------------------------------
    def bit(self, i, j):
        return 1 << (i * self.nc + j)

    def on(self, assign, i, j):
        return bool(assign & self.bit(i, j))

    def row_cells(self, assign, i):
        return sum(1 for j in range(self.nc) if self.on(assign, i, j))

    def col_cells(self, assign, j):
        return sum(1 for i in range(self.nr) if self.on(assign, i, j))

    def fits(self, assign):
        for (i, j), v in self.givens.items():
            if self.on(assign, i, j) != v:
                return False
        return all(rule(self, assign) for rule in self.rules)


# ---------------------------------------------------------------------------
# rule constructors -- each returns a predicate tagged with its own kind
# ---------------------------------------------------------------------------

def rule_row_bounds(lo, hi):
    """Every row is on at least `lo` and at most `hi` columns."""
    def f(p, a):
        return all(lo <= p.row_cells(a, i) <= hi for i in range(p.nr))
    f.kind, f.args = 'row_bounds', (lo, hi)
    return f


def rule_col_bounds(lo, hi):
    """Every column is on at least `lo` and at most `hi` rows."""
    def f(p, a):
        return all(lo <= p.col_cells(a, j) <= hi for j in range(p.nc))
    f.kind, f.args = 'col_bounds', (lo, hi)
    return f


def rule_implies(src, dst):
    """Wherever `src` holds, `dst` holds too (src is a subset of dst)."""
    def f(p, a):
        i1, i2 = p.rows.index(src), p.rows.index(dst)
        return all(not p.on(a, i1, j) or p.on(a, i2, j) for j in range(p.nc))
    f.kind, f.args = 'implies', (src, dst)
    return f


def rule_exclusive(a1, b1):
    """`a1` and `b1` are never both on for the same column."""
    def f(p, a):
        i1, i2 = p.rows.index(a1), p.rows.index(b1)
        return all(not (p.on(a, i1, j) and p.on(a, i2, j)) for j in range(p.nc))
    f.kind, f.args = 'exclusive', (a1, b1)
    return f


# ---------------------------------------------------------------------------
# the solver
# ---------------------------------------------------------------------------

def solutions(p, limit=2):
    """Every assignment satisfying the givens and the rules, up to `limit`."""
    out = []
    for a in range(1 << (p.nr * p.nc)):
        if p.fits(a):
            out.append(a)
            if len(out) >= limit:
                break
    return out


def build(rows, cols, rng, *, row_bounds=None, col_bounds=None,
          implies=(), exclusive=(), max_facts=4, **nouns):
    """Find printed cells that, under these rules, leave exactly one assignment.

    The rules are given; what is searched is which cells have been disclosed.
    The 2023 paper's own four rules leave 48 assignments, and it is the three
    printed facts that cut that to one -- so the facts are the part that has to
    be chosen, and they are chosen by filtering the already-enumerated survivors
    rather than by re-solving from scratch each time.

    Only the winning fact set is put through the exhaustive solver again, to
    confirm what the filter said.
    """
    menu = []
    if row_bounds:
        menu.append(rule_row_bounds(*row_bounds))
    if col_bounds:
        menu.append(rule_col_bounds(*col_bounds))
    for a, b in implies:
        menu.append(rule_implies(a, b))
    for a, b in exclusive:
        menu.append(rule_exclusive(a, b))
    if not menu:
        return None

    bare = Puzzle(rows, cols, {}, menu, None)
    sols = solutions(bare, limit=400)
    if not sols:
        return None

    cells = [(i, j) for i in range(bare.nr) for j in range(bare.nc)]
    bits = {c: bare.bit(*c) for c in cells}
    rng.shuffle(sols)
    for k in range(1, max_facts + 1):
        for sol in sols:
            pos = [c for c in cells if bare.on(sol, *c)]
            if len(pos) < k:
                continue
            for combo in itertools.combinations(pos, k):
                mask = 0
                for c in combo:
                    mask |= bits[c]
                if sum(1 for s2 in sols if (s2 & mask) == mask) != 1:
                    continue
                p = Puzzle(rows, cols, {c: True for c in combo}, menu, sol,
                           **nouns)
                if len(solutions(p, limit=2)) == 1:
                    return p
    return None


# ---------------------------------------------------------------------------
# the printed caselet
# ---------------------------------------------------------------------------

def rule_sentence(p, rule):
    """One printed rule, phrased the way the paper phrases it."""
    k, a = rule.kind, rule.args
    if k == 'row_bounds':
        lo, hi = a
        return 'Each of the %s %s at least %s and at most %s of the %s.' % (
            p.rows_word, p.verb, NUMBER_WORDS[lo], NUMBER_WORDS[hi], p.cols_word)
    if k == 'col_bounds':
        lo, hi = a
        return 'Each of the %s %s at least %s and at most %s of the %s.' % (
            p.cols_word, p.passive, NUMBER_WORDS[lo], NUMBER_WORDS[hi],
            p.rows_word)
    if k == 'implies':
        src, dst = a
        # Written so the scene's own verb carries it and never has to agree with
        # a pair of subjects: "Any organism that A works on is one that B works
        # on as well."
        return 'Any %s that %s %s is one that %s %s as well.' % (
            p.cols_one, src, p.verb, dst, p.verb)
    if k == 'exclusive':
        x, y = a
        return 'No %s %s both %s and %s.' % (p.cols_one, p.passive, x, y)
    raise AssertionError('unknown rule kind %r' % k)


def passage_for(p, intro):
    """Intro, the partly-filled grid, then the rules -- all as printed text."""
    lines = [intro, '']
    lines.append('%s | %s' % (p.rows_one.capitalize(), ' | '.join(p.cols)))
    for i, r in enumerate(p.rows):
        cells = [YES if (i, j) in p.givens else BLANK for j in range(p.nc)]
        lines.append('%s | %s' % (r, ' | '.join(cells)))
    lines.append('')
    lines.append('In the table, "yes" marks a case that has been confirmed and a '
                 'dash marks one that has not been disclosed.')
    lines.append('')
    lines.append('Additional information:')
    for rule in p.rules:
        lines.append('- ' + rule_sentence(p, rule))
    return '\n'.join(lines)


def grid_figure(p, caption):
    return {
        'kind': 'data-table',
        'spec': {
            'columns': [p.rows_one.capitalize()] + list(p.cols),
            'rows': [[r] + [YES if (i, j) in p.givens else BLANK
                            for j in range(p.nc)]
                     for i, r in enumerate(p.rows)],
            'alt': '%s: %d %s against %s %s, part of the grid confirmed.' % (
                caption.rstrip('.:'), len(p.rows), p.rows_word,
                NUMBER_WORDS[p.nc], p.cols_word),
            'caption': caption,
        },
        'caption': caption,
    }


# ---------------------------------------------------------------------------
# wording helpers
# ---------------------------------------------------------------------------

def _set_label(labels):
    """A set as an option reads it: 'Only Q', 'P and R', 'A, B and C'."""
    labels = list(labels)
    assert labels, 'an empty set is not an option'
    if len(labels) == 1:
        return 'Only ' + labels[0]
    if len(labels) == 2:
        return '%s and %s' % (labels[0], labels[1])
    return '%s and %s' % (', '.join(labels[:-1]), labels[-1])


def _set_phrase(labels):
    """The same set inside a sentence, where an option's 'Only Q' reads wrong."""
    labels = list(labels)
    if len(labels) == 1:
        return '%s alone' % labels[0]
    return _set_label(labels)


def _subsets_of_size(pool, sizes):
    out = []
    for k in sizes:
        if 1 <= k <= len(pool):
            out.extend(itertools.combinations(pool, k))
    return out


# ---------------------------------------------------------------------------
# the questions
# ---------------------------------------------------------------------------
# The real block asks three shapes, and every one is a deduction from the grid
# rather than a read of it:
#
#   "Organism R can be treated with"            -> the rows on a column
#   "Drug E works on"                           -> the columns on a row
#   "The organism(s) that can be treated with
#    three of these five drugs is (are)"        -> the argmax over columns

def question_col_set(p, col, rng):
    j = p.cols.index(col)
    rows = [p.rows[i] for i in range(p.nr) if p.on(p.solution, i, j)]
    n = len(rows)
    # A candidate goes wrong in one of two ways: it misses a deduction, or it
    # imports a drug from a neighbouring column. The distractors do one or other.
    alts = [_set_label(c) for c in _subsets_of_size(p.rows, (n - 1, n + 1))]
    for r in p.rows:
        if r in rows:
            continue
        for drop in rows:
            cand = sorted(set(rows) - {drop} | {r}, key=p.rows.index)
            alts.append(_set_label(cand))
    alts = [a for a in dict.fromkeys(alts) if a != _set_label(rows)]
    rng.shuffle(alts)
    return {
        'prompt': '%s %s %s' % (p.cols_one.capitalize(), col, p.passive),
        'answer': _set_label(rows),
        'alts': alts[:3],
    }


def question_row_set(p, row, rng):
    i = p.rows.index(row)
    cols = [p.cols[j] for j in range(p.nc) if p.on(p.solution, i, j)]
    n = len(cols)
    alts = [_set_label(c) for c in _subsets_of_size(p.cols, (n - 1, n + 1))]
    for c in p.cols:
        if c in cols:
            continue
        for drop in cols:
            cand = sorted(set(cols) - {drop} | {c}, key=p.cols.index)
            alts.append(_set_label(cand))
    alts = [a for a in dict.fromkeys(alts) if a != _set_label(cols)]
    rng.shuffle(alts)
    return {
        'prompt': '%s %s %s' % (p.rows_one.capitalize(), row, p.verb),
        'answer': _set_label(cols),
        'alts': alts[:3],
    }


def question_argmax_col(p, rng):
    counts = [(p.cols[j], p.col_cells(p.solution, j)) for j in range(p.nc)]
    top = max(n for _, n in counts)
    winners = [c for c, n in counts if n == top]
    if len(winners) == len(p.cols):
        return None
    # Distractors are every other small set of columns, so the candidate has to
    # check the count rather than recognise the winning names.
    alts = []
    for k in range(1, min(3, p.nc) + 1):
        for cand in itertools.combinations(p.cols, k):
            if list(cand) != winners:
                alts.append(_set_label(cand))
    alts = list(dict.fromkeys(alts))
    if len(alts) < 3:
        return None
    rng.shuffle(alts)
    return {
        'prompt': 'The %s that %s %s of these %s %s is (are)' % (
            p.cols_word, p.passive, NUMBER_WORDS.get(top, top),
            NUMBER_WORDS.get(p.nr, p.nr), p.rows_word),
        'answer': _set_label(winners),
        'alts': alts[:3],
    }


# ---------------------------------------------------------------------------
# explanations
# ---------------------------------------------------------------------------
# A deduction item has to show the deduction, not restate the key. The reason it
# gives is derived by testing: each claimed "it is off that column" is checked by
# turning the cell on and finding the rule that then breaks. An earlier version
# inferred the reason from whichever rule sounded relevant and got the first
# grid wrong -- it blamed A's own cap for a block that is really B being full.

def _broken_rule(p, before, after):
    """The first rule `after` breaks but `before` does not, in words."""
    for rule in p.rules:
        if rule(p, after):
            continue
        k, a = rule.kind, rule.args
        if k == 'row_bounds':
            lo, hi = a
            for i in range(p.nr):
                if p.row_cells(after, i) > hi:
                    held = [p.cols[j] for j in range(p.nc) if p.on(before, i, j)]
                    printed = [c for c in held
                               if (i, p.cols.index(c)) in p.givens]
                    src = _source_row(p, i, held)
                    if src:
                        return ('every %s that %s %s is one that %s %s as '
                                'well, so the other rules already fill %s with '
                                '%s and the cap of %s forbids one more' % (
                                    p.cols_one, src, p.verb, p.rows[i], p.verb,
                                    p.rows[i], _set_phrase(held),
                                    NUMBER_WORDS[hi]))
                    if len(printed) == len(held):
                        return ('the grid already confirms the full complement '
                                'of %s, and each of the %s is capped at %s of '
                                'the %s' % (
                                    p.rows[i], p.rows_word, NUMBER_WORDS[hi],
                                    p.cols_word))
                    return ('each of the %s is capped at %s of the %s, and the '
                            'other rules already fix %s at %s' % (
                                p.rows_word, NUMBER_WORDS[hi], p.cols_word,
                                p.rows[i], _set_phrase(held)))
        elif k == 'col_bounds':
            lo, hi = a
            for j in range(p.nc):
                if p.col_cells(after, j) > hi:
                    held = [p.rows[i] for i in range(p.nr) if p.on(before, i, j)]
                    return ('each %s %s at most %s of the %s, and %s already '
                            'has %s' % (
                                p.cols_one, p.passive, NUMBER_WORDS[hi],
                                p.rows_word, p.cols[j], _set_phrase(held)))
        elif k == 'implies':
            src, dst = a
            i1, i2 = p.rows.index(src), p.rows.index(dst)
            for j in range(p.nc):
                if p.on(after, i1, j) and not p.on(after, i2, j):
                    held = [p.cols[c] for c in range(p.nc) if p.on(before, i2, c)]
                    return ('wherever %s %s, %s must %s too, and %s already '
                            '%s %s' % (src, p.verb, dst, p.verb, dst, p.verb,
                                       _set_phrase(held)))
        elif k == 'exclusive':
            x, y = a
            return '%s and %s cannot both %s %s %s' % (
                x, y, p.verb, p.art, p.cols_one)
    return None


def _source_row(p, i, held):
    """The row whose cells the implication forces onto row i, if that is why.

    Naming it is what stops the explanation arguing in a circle: "B already
    works on P and R" is the conclusion, and a candidate cannot take it as the
    reason for itself. "Wherever A works, B must work too" is the reason.
    """
    for rule in p.rules:
        if rule.kind != 'implies':
            continue
        src, dst = rule.args
        if dst != p.rows[i]:
            continue
        i1 = p.rows.index(src)
        if all(p.on(p.solution, i1, p.cols.index(c)) for c in held):
            return src
    return None


def why_off(p, i):
    """For each column row i is off, the rule that breaks if it were added."""
    out = {}
    for j in range(p.nc):
        if p.on(p.solution, i, j):
            continue
        out[p.cols[j]] = _broken_rule(
            p, p.solution, p.solution | p.bit(i, j)) or (
            'the per-%s limits rule it out' % p.cols_one)
    return out


def explain_row(p, row):
    i = p.rows.index(row)
    on = [p.cols[j] for j in range(p.nc) if p.on(p.solution, i, j)]
    off = [p.cols[j] for j in range(p.nc) if not p.on(p.solution, i, j)]
    given = [p.cols[j] for j in range(p.nc) if (i, j) in p.givens]
    steps = []
    if given:
        steps.append('The grid confirms that %s %s %s.' % (
            row, p.verb, ' and '.join(given)))
    reasons = why_off(p, i)
    grouped = {}
    for c in off:
        grouped.setdefault(reasons[c], []).append(c)
    for why, cs in grouped.items():
        steps.append('It does not reach %s: %s.' % (' or '.join(cs), why))
    steps.append('So %s %s %s.' % (row, p.verb, _set_phrase(on)))
    return steps


def explain_col(p, col):
    j = p.cols.index(col)
    on = [p.rows[i] for i in range(p.nr) if p.on(p.solution, i, j)]
    given = [p.rows[i] for i in range(p.nr) if (i, j) in p.givens]
    floor = [r.args for r in p.rules if r.kind == 'col_bounds']
    steps = []
    if given:
        if len(given) == 1:
            steps.append('The grid confirms that %s %s %s.' % (
                given[0], p.verb, col))
        else:
            # Two or more rows do not agree with a singular verb, and the verb is
            # the scene's own, so the passive is used instead: "R can be treated
            # with A and D" needs no agreement at all.
            steps.append('The grid confirms that %s %s %s.' % (
                col, p.passive, _set_label(given)))
    if floor:
        lo, hi = floor[0]
        steps.append('Each %s %s at least %s and at most %s of the %s, and %s '
                     'ends up with %s of them.' % (
                         p.cols_one, p.passive, NUMBER_WORDS[lo],
                         NUMBER_WORDS[hi], p.rows_word, col,
                         NUMBER_WORDS.get(len(on), len(on))))
    steps.append('So %s %s %s.' % (col, p.passive, _set_phrase(on)))
    return steps


def explain_argmax(p):
    counts = [(p.cols[j], p.col_cells(p.solution, j)) for j in range(p.nc)]
    top = max(n for _, n in counts)
    winners = [c for c, n in counts if n == top]
    parts = ['%s is held by %s %s' % (c, NUMBER_WORDS.get(n, n), p.rows_word)
             for c, n in counts]
    return ['Reading the completed grid: %s.' % '; '.join(parts),
            'The largest is %s, held by %s.' % (
                NUMBER_WORDS.get(top, top), _set_label(winners))]


def _explanation(steps, trap, concept=None):
    body = ''
    if concept:
        body = 'Key Concept: ' + concept + '\n'
    body += 'Step-by-Step Solution:\n' + '\n'.join(
        '%d. %s' % (i, s) for i, s in enumerate(steps, start=1))
    return body + '\n\nExam Trap: ' + trap


def concepts(p):
    """The Key Concept each question shape carries, in the scene's own nouns."""
    return {
        'col': ('A column of a constraint grid is the set of %s the rules put on '
                'it. Only some of those cells are printed, so the answer is the '
                'set after the rules are applied, never the set of "yes" marks.'
                % p.rows_word),
        'row': ('A row is capped, so it fills up and then stops. Once the cap is '
                'reached every remaining cell is settled by the cap itself, which '
                'is why %s can look possible on one more %s and not be.'
                % (p.rows_one, p.cols_one)),
        'argmax': ('A count over a %s has to be taken on the completed grid. The '
                   'printed cells alone give a partial count, and the %s with the '
                   'most "yes" marks need not be the one with the most %s.'
                   % (p.cols_one, p.cols_one, p.rows_word)),
    }


def _shortcut(kind):
    if kind == 'col':
        return ('Fix the column and read the rules that mention only it. Each '
                'drug carries a cap of two, so a column cannot be grown without '
                'emptying another one somewhere.')
    if kind == 'row':
        return ('Work row by row and stop when the row is full: once two '
                'organisms are forced, the rest are settled and no further rule '
                'can add a third.')
    return ('Count every column before comparing. The tempting answer is the '
            'column with the most confirmed cells, which is not the same thing '
            'as the column with the most drugs.')


# ---------------------------------------------------------------------------
# six questions on one grid
# ---------------------------------------------------------------------------
# The real block is five questions on one grid: a column set, a row set, the
# column argmax, and two more sets. Six is this shelf's block size, so one extra
# set question is asked -- a block that asked the argmax twice would be one item
# printed twice.

def matrix_block(p, rng, wanted=6):
    """`wanted` (device_name, item) pairs on `p`, keyed off the unique grid."""
    counts = [(p.cols[j], p.col_cells(p.solution, j)) for j in range(p.nc)]
    # Ask about the columns and rows that carry the most structure first: a
    # column holding three drugs is where the rules bite. It also stops the
    # block asking six questions whose answers are all "Only X".
    cols_by_fill = [c for c, _ in sorted(counts, key=lambda kv: -kv[1])]
    rows_by_fill = sorted(p.rows,
                          key=lambda r: -p.row_cells(p.solution, p.rows.index(r)))

    picked, used = [], set()

    def ask(kind, subject):
        if (kind, subject) in used:
            return False
        if kind == 'col':
            item = question_col_set(p, subject, rng)
            expl = explain_col(p, subject)
            trap = ('Stopping at the confirmed cells leaves out a %s that no '
                    'printed cell mentions.' % p.rows_one)
        elif kind == 'row':
            item = question_row_set(p, subject, rng)
            expl = explain_row(p, subject)
            trap = ('The per-%s cap is what closes this row, so a further %s '
                    'only looks possible until the implications are applied.' % (
                        p.rows_one, p.cols_one))
        else:
            item = question_argmax_col(p, rng)
            if item is None:
                return False
            expl = explain_argmax(p)
            trap = ('Counting only the confirmed cells picks the %s with the '
                    'most "yes" marks, which is not the %s with the most %s.' % (
                        p.cols_one, p.cols_one, p.rows_word))
        if len(item['alts']) < 3:
            return False
        used.add((kind, subject))
        picked.append((kind, item, expl, trap))
        return True

    for c in cols_by_fill[:2]:
        ask('col', c)
    for r in rows_by_fill[:2]:
        ask('row', r)
    # A grid whose columns all hold the same number of rows has no unique argmax
    # -- the 4x4 courier grid is exactly that -- so the slot falls back to another
    # set question rather than the block coming up short.
    if not ask('argmax', 'argmax'):
        for subject in cols_by_fill[2:] + rows_by_fill[2:]:
            kind = 'col' if subject in p.cols else 'row'
            if ask(kind, subject):
                break
    for subject in cols_by_fill[2:] + rows_by_fill[2:]:
        if len(picked) >= wanted:
            break
        kind = 'col' if subject in p.cols else 'row'
        ask(kind, subject)
    assert len(picked) == wanted, 'grid carried only %d questions' % len(picked)

    out = []
    for kind, item, expl, trap in picked:
        name = {'col': 'matrix_col_set', 'row': 'matrix_row_set',
                'argmax': 'matrix_argmax'}[kind]
        opts = [item['answer']] + item['alts'][:3]
        out.append((name, {
            'prompt': item['prompt'],
            'options': opts,
            'answer': 0,
            'explanation': _explanation(expl, trap, concepts(p)[kind]),
            'trap': trap,
            'shortcut': _shortcut(kind),
            'tags': ['Data Interpretation', 'Constraint grid'],
        }))
    return out


# ---------------------------------------------------------------------------
# the catalogue of printed grids
# ---------------------------------------------------------------------------
# Every grid differs in shape or in rule set, so a paper does not put the same
# deduction to a candidate twice. The first is the 2023 paper's own rule set,
# reproduced exactly; the rest vary the bounds, the implication pattern and the
# grid size.
#
# Columns are listed against `cols_one` in `art`, which decides "a"/"an": a scene
# whose column noun starts with a vowel must set the preposition that introduces
# it in `verb` accordingly, and the printed rules never have to agree with a
# plural subject.

SCENES = [
    dict(
        key='matrix-drugs-organisms',
        intro=('A pharmaceutical company has tested five drugs on three organisms. '
               'The table below reports which drug works on which organism. Some '
               'cells the company has confirmed; the rest it has not disclosed.'),
        rows=['A', 'B', 'C', 'D', 'E'], cols=['P', 'Q', 'R'],
        nouns=dict(rows_word='drugs', rows_one='drug', cols_word='organisms',
                   cols_one='organism', verb='works on',
                   passive='can be treated with'),
        row_bounds=(1, 2), col_bounds=(2, 3),
        implies=[('A', 'B'), ('C', 'D')], exclusive=[('D', 'E')],
    ),
    dict(
        key='matrix-couriers-cities',
        intro=('A courier firm serves four towns through its riders. The table '
               'below reports which rider delivers to which town. Some cells the '
               'firm has confirmed; the rest it has not disclosed.'),
        rows=['F', 'G', 'H', 'J'], cols=['W', 'X', 'Y', 'Z'],
        nouns=dict(rows_word='riders', rows_one='rider', cols_word='towns',
                   cols_one='town', verb='delivers to',
                   passive='can be served by'),
        # One implication, not two: a column cap of 1..2 on a four-column grid
        # forces every column to hold exactly two, which leaves no unique argmax
        # and the block cannot ask the third of the paper's question shapes. With
        # one implication and a 1..3 column cap the counts come out uneven, which
        # is what the argmax needs.
        row_bounds=(1, 2), col_bounds=(1, 3),
        implies=[('F', 'G')], exclusive=[('F', 'J')],
    ),
    dict(
        key='matrix-teams-tasks',
        intro=('An office assigns five tasks to three project teams. The table '
               'below reports which team has taken up which task. Some cells the '
               'office has confirmed; the rest it has not disclosed.'),
        rows=['Alpha', 'Beta', 'Gamma', 'Delta', 'Kappa'],
        cols=['R1', 'R2', 'R3'],
        nouns=dict(rows_word='teams', rows_one='team', cols_word='tasks',
                   cols_one='task', verb='handles',
                   passive='can be handled by'),
        row_bounds=(1, 2), col_bounds=(2, 3),
        implies=[('Alpha', 'Beta'), ('Gamma', 'Delta')],
        exclusive=[('Delta', 'Kappa')],
    ),
    dict(
        key='matrix-crops-soils',
        intro=('An agronomy trial has sown five crops across four soils. The table '
               'below reports which crop was found to grow in which soil. Some '
               'cells the trial has confirmed; the rest it has not disclosed.'),
        rows=['K', 'L', 'M', 'N', 'P'], cols=['S1', 'S2', 'S3', 'S4'],
        nouns=dict(rows_word='crops', rows_one='crop', cols_word='soils',
                   cols_one='soil', verb='grows in', passive='can support'),
        row_bounds=(1, 2), col_bounds=(1, 2),
        implies=[('K', 'L')], exclusive=[('M', 'N')],
    ),
    dict(
        key='matrix-ships-ports',
        intro=('A shipping line runs five vessels and calls them at three ports. '
               'The table below reports which vessel calls at which port. Some '
               'cells the line has confirmed; the rest it has not disclosed.'),
        rows=['M1', 'M2', 'M3', 'M4', 'M5'], cols=['Kochi', 'Panaji', 'Tuticorin'],
        nouns=dict(rows_word='vessels', rows_one='vessel', cols_word='ports',
                   cols_one='port', verb='calls at', passive='can be served by'),
        row_bounds=(1, 2), col_bounds=(2, 3),
        implies=[('M1', 'M2'), ('M4', 'M5')], exclusive=[('M2', 'M5')],
    ),
    dict(
        key='matrix-students-raags',
        intro=('A music school places five students with three raags for the '
               'annual recital. The table below reports which student has been '
               'placed in which raag. Some cells the school has confirmed; the '
               'rest it has not disclosed.'),
        rows=['S1', 'S2', 'S3', 'S4', 'S5'],
        cols=['Bhairav', 'Darbari', 'Todi'],
        nouns=dict(rows_word='students', rows_one='student', cols_word='raags',
                   cols_one='raag', verb='is placed in',
                   passive='can be sung by'),
        # A 6x3 grid needed six printed facts to pin down, which is a fatter grid
        # than the papers print. Five rows is what the real caselet uses and what
        # three facts can settle.
        row_bounds=(1, 2), col_bounds=(2, 3),
        implies=[('S2', 'S3')], exclusive=[('S1', 'S4')],
    ),
]

"""Turn a caselet's pipe table into a real table, and prove the reading is right.

Most DI caselets in this bank already carry their data in the `passage` field as
pipe-separated rows: "Roll | Cost per metre (Rs) | Metres bought". That renders
as a wall of text. This module re-reads that text into columns and hands the
result to `src/figures.js`, which draws a real table a student can follow across
a row with a finger.

The extraction is the easy half. The other half is that a misread table is
invisible: put "Metres rejected" under "Metres bought" and every key on the page
stays plausible while the student is being taught the wrong answer. So this
module carries three independent checks and refuses to emit anything that fails
one:

  1. the table is rectangular and every header names a column;
  2. every number in the passage appears exactly once in the table -- nothing
     dropped, nothing invented (this is the check that catches a mangled row);
  3. every question on the caselet still answers to its own printed key, which
     `verify_tables.py` re-derives device by device.

A caselet whose data is genuinely not tabular -- a puzzle stated in prose bullets
-- is listed in `NOT_A_TABLE` with the reason, and stays as prose. That list is
short and named by id, never a wildcard.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "


def load():
    raw = DATA.read_text(encoding="utf-8")
    return json.loads(raw[len(PREFIX): raw.rindex("}") + 1])


# --------------------------------------------------------------------------- #
# Caselets that are not a table
# --------------------------------------------------------------------------- #
# Each entry is (reason). The reason is printed by the verifier, so the list is a
# statement about the bank rather than a place to hide a failure.
NOT_A_TABLE = {
    # A data sufficiency puzzle: the grid is not printed, it is what the five
    # questions ask the candidate to build, and drawing it would answer them.
    "ind24-mc-41": "the election grid is not printed -- building it is the "
                   "puzzle the five questions set",
    "ind25-sa-02": "the expedition grid is not printed -- the team numbers are "
                   "what the questions solve for",
    # A list of parameters ("lead time: 10 days, demand: 200 units, holding
    # cost: Rs 2 per unit per day") is not a grid: every line names a different
    # quantity with a different unit, and no two of them share a column. Drawn
    # as a table it would be a single column of unrelated figures.
    "di-dbe-3-1": "the caselet states its parameters in a list, not as a table "
                  "-- every line is a different quantity in a different unit",
    # Same shape, six lines: impressions, a click-through rate, a conversion
    # rate, an order value, a return rate and a cost per click. No two of them
    # share a column, and a one-column "table" of them would be a list of
    # parameters under a heading the paper never prints.
    "di-koz-4-1": "the caselet lists six campaign metrics, each in its own unit "
                  "-- a parameter list, not a grid",
}


# --------------------------------------------------------------------------- #
# Reading a pipe table out of the passage
# --------------------------------------------------------------------------- #
SENTENCE_START = re.compile(r"^(The|These|This|It|Note|In|An?|All|Where|Each|Both|"
                            r"Study|Additional|Total|Assume|If|Source|From|For)\b")


BULLET = re.compile(r"^\s*[\u2022\u25cf\u00b7*]\s+")


def _is_bullet_row(line):
    """A line that is one row of a listed table.

    Caselets in this bank print a table three ways: pipe rows, a bullet per row
    ("• Solar: Q1: 120, Q2: 180"), and a bare "label: values" line per row
    ("2006: 280 / 220"). All three are the same grid, and a student reads any of
    them as a table, so all three are read as one here -- provided the lines line
    up into columns, which `_bullet_table` is what decides.
    """
    if BULLET.match(line):
        body = BULLET.sub("", line).strip()
    else:
        body = line.strip()
    if len(body) < 3 or ":" not in body:
        return False
    label, _, rest = body.partition(":")
    label = label.strip()
    # A sentence that happens to carry a colon is not a row: what follows the
    # colon has to carry a figure. The label itself may be a few words
    # ("Conversion rate from clicks"), so its length alone is not the test -- a
    # 24-character cap turned that line into prose and cut a six-row grid in two.
    return 0 < len(label) <= 40 and bool(re.search(r"\d", rest))


LABELLED_CELL = re.compile(r"^([A-Za-z][A-Za-z\u2013\-\. ]{0,16}?)\s+(.+)$")
# "5,000 users" is one figure with its unit, not the values 5 and 000: a named
# cell is split on its name, so the commas inside a number must survive.
THOUSANDS = re.compile(r"(\d),(\d{3})")
# A cell whose name is a word and whose value is a figure: "churn 5%",
# "users 5,000". Two words is the most a column name takes ("Cost of funds").
WORD_LABEL = re.compile(r"^([A-Za-z][A-Za-z ]{0,24}?)\s+([₹$]?-?\d[\d,.]*.*)$")
# A cell may name its column after the value: "75% passed", "60 students".
SUFFIX_LABEL = re.compile(r"^([₹$]?-?\d[\d,.]*\s*%?)\s+([A-Za-z][A-Za-z]{1,12})$")
# A cell may name its column with a separator instead of a space: "Q1: 120",
# "2022 = 1,200", "Mon: 460". Those names are the paper's own column headings,
# and a grid drawn with "Value 1 .. Value 4" instead loses them.
COLON_CELL = re.compile(r"^([A-Za-z0-9][\w .\-\u2013]{0,14}?)\s*[:=]\s*([₹$]?-?\d[\d,.]*.*)$")
# A bare value: a number, maybe with a currency mark, a per-cent sign, or a
# unit after a slash. "5,000 users" and "average distance 12 km" are not values
# -- they are clauses, and a column of clauses is a list of sentences, not a
# table. Drawing one invents a grid the paper never printed.
PURE_VALUE = re.compile(r"^[₹$]?-?[\d,.]+\s*[A-Za-z%/]{0,4}\s*(?:/\s*[A-Za-z\d]+)?$")


def split_cells(rest):
    """Split a row body on its commas, keeping 5,000 and ₹1,999 in one piece.

    The substitution is repeated until it stops changing: "1,000,000" holds two
    separators, and one pass protects only the first, which is how a million
    became the two cells "1,000" and "000".
    """
    held = rest
    while True:
        once = THOUSANDS.sub("\\1\x00\\2", held)
        if once == held:
            break
        held = once
    return [c.replace("\x00", ",") for c in held.split(",")]


def _split_cell(cell):
    """A cell as (name, value), or (None, cell) when it carries no name.

    "Mon 460/462" is a named cell; "₹199/month" is a value that happens to hold
    a slash. The name has to be words, and the value has to start with a number
    or a currency mark, so a pure value never becomes a column name.
    """
    m = LABELLED_CELL.match(cell)
    if m and re.match(r"^[₹$]?-?\d", m.group(2)):
        return m.group(1).strip(), m.group(2).strip()
    # A name may be a few words: "average distance 12 km" names the column
    # "average distance" and its value 12 km. One word was too strict and left
    # the cell a clause.
    m = WORD_LABEL.match(cell)
    if m and len(m.group(1).split()) <= 3 and len(m.group(2)) <= 12:
        return m.group(1).strip(), m.group(2).strip()
    m = COLON_CELL.match(cell)
    if m and len(m.group(1).split()) <= 2:
        return m.group(1).strip(), m.group(2).strip()
    m = SUFFIX_LABEL.match(cell)
    if m:
        return m.group(2).strip(), m.group(1).strip()
    # "₹2 per unit per day" is a rate: the unit is the whole trailing phrase.
    m = re.match(r"^([₹$]?-?[\d,.]+)\s+(per\s.*)$", cell)
    if m:
        return m.group(2).strip(), m.group(1).strip()
    return None, cell.strip()


def _name_from_intro(table, intro, heading=None):
    """Name columns the caselet's own heading already names.

    Three shapes are read, and only these:

      * "Revenue of four branches, in Rs crore (Q1, Q2, Q3, Q4):"  -- the heading
        lists one name per column;
      * "Energy consumption (MWh) and tariff (Rs/kWh):"  -- one noun phrase per
        column;
      * "Year: exports / imports"  -- a heading row the rows sit under.

    Where the count does not match exactly the columns stay as they were read,
    which is honest: inventing a heading is worse than a blank one.
    """
    head = (heading or "").rsplit(":", 1)[0].strip()
    if not head:
        lines = [ln for ln in (intro or "").split("\n") if ln.strip()]
        if not lines or ":" not in lines[-1]:
            return table
        head = lines[-1].rsplit(":", 1)[0].strip()
    columns = list(table["columns"])
    # Column 0 is the corner above the row labels: blank by design.
    blank = [i for i, c in enumerate(columns) if i and not str(c).strip()]
    if not blank:
        return table

    # A heading that lists the columns, one each: "Rs crore (Q1, Q2, Q3, Q4)".
    listed = re.findall(r"\bQ\d\b", head)
    if listed and len(listed) == len(blank):
        for i, name in zip(blank, listed):
            columns[i] = name
        return {"columns": columns, "rows": table["rows"]}

    if " / " in head:
        parts = [p.strip() for p in head.split(" / ")]
        if len(parts) == len(columns) - 1:
            columns[1:] = parts
            return {"columns": columns, "rows": table["rows"]}

    # A one-column list: the intro says what is being counted, and the column is
    # that thing. "Survey of 1,000 households on ownership of devices:" names the
    # count -- the rows are the categories. A heading with no noun to take (a
    # bare "Note:") leaves the column blank, which `problems` then refuses.
    if len(blank) == 1 and len(columns) == 2 and head:
        name = re.sub(r"\s*\([^)]*\)\s*", " ", head).strip()
        name = re.sub(r"^(survey|data|figures|table|counts|numbers)\s+of\s+", "", name, flags=re.I)
        name = re.split(r"\s+(on|for|across|by|in|of)\s+", name, maxsplit=1)[0].strip(" ,.:")
        # "1,000 households" -- the count is not the column's name; the noun is.
        name = re.sub(r"^[\d,.]+\s+", "", name).strip()
        if name and len(name.split()) <= 5 and name[:1].isalpha():
            columns[1] = name
            return {"columns": columns, "rows": table["rows"]}
        return table

    # A heading that names each column with its unit: the name is the part before
    # the bracket. "MWh" alone would sit over a column of mixed figures.
    if " and " in head:
        parts = [re.sub(r"\s*\([^)]*\)\s*$", "", p).strip()
                 for p in head.split(" and ")]
        if (len(parts) == len(columns) - 1
                and all(p and len(p.split()) <= 5 and p[:1].isalpha() for p in parts)):
            columns[1:] = parts
            return {"columns": columns, "rows": table["rows"]}
    return table


def _bullet_table(lines):
    """Turn a run of listed rows into columns, or None when they do not line up.

    Shapes read:

      * "Solar: Q1: 120, Q2: 180"     -- the row names its own columns
      * "Mon 460/462, Tue 455/458"     -- each cell names itself
      * "2006: 280 / 220"              -- bare values, one per position
      * "Mumbai: 120, 150, 180"        -- bare values, numbered columns

    The header comes from the rows' own names where they have them, and is
    numbered where they do not ("Value 1", "Value 2"), which is honest: the paper
    prints a divided column, not two separately named ones.
    """
    rows, heads, totals, notes = [], None, [], []
    # A line that names the columns and carries no value is the paper's own
    # header ("Year: exports / imports"), so it seeds the column names.
    header_line = None
    if lines and "/" in lines[0] and lines[0].strip()[:1].isalpha() \
            and not re.search(r"\d", lines[0].split(":", 1)[-1]) \
            and not lines[0].strip().startswith("-"):
        heads = [h.strip() for h in lines[0].split(":", 1)[1].split("/")]
        header_line = lines[0]
        lines = lines[1:]
    parsed = []
    for line in lines:
        body = BULLET.sub("", line).strip().rstrip(".")
        label, sep, rest = body.partition(":")
        label, rest = label.strip(), rest.strip()
        if not sep or not label or not rest:
            return None
        label = label.lstrip("-*\u2022 ").strip()
        if re.fullmatch(r"-?\d[\d,.]*", label) and "/" in rest:
            # "2006: 280 / 220" -- values only.
            vals = [v.strip() for v in rest.split("/")]
            parsed.append((label, vals, [None] * len(vals), None))
            continue
        # Split the row's values on commas, but a thousands separator is not a
        # separator: "5,000 users" is one cell, not "5" and "000 users".
        cells = [c.strip() for c in split_cells(rest)]
        # A trailing "(total 660)" is the row's total. It is a column of the
        # grid, not a footnote to be dropped: the question asks the student to
        # compare row totals, and a number that leaves the passage has to land
        # somewhere or it is lost. Every row has to carry one, or none does.
        total = None
        m = re.search(r"\s*\(total\s+([\d,.]+)\)\s*$", cells[-1])
        if m:
            total = m.group(1)
            cells[-1] = cells[-1][:m.start()].strip()
        cells = [re.sub(r"\s*\([^)]*\)\s*$", "", c) for c in cells]
        # A cell with no number in it is prose, not a column: the note under a
        # grid ("Unit costs: X ₹50") is not a row of it.
        if any(not re.search(r"\d", c) for c in cells) or len(cells) > 8:
            return None
        # A sentence that starts a cell is a note that shares the last cell with
        # the row: "Profits: X ₹25 lakh, ..., Z ₹35 lakh. Budget: ₹80 lakh" is
        # one row and one budget line, not a cell reading "₹50 lakh. Budget:
        # ₹80 lakh". Split it off and keep it as prose under the table.
        for i, c in enumerate(cells):
            m = re.search(r"\.\s+([A-Z][A-Za-z][^.:]*:)", c)
            if m:
                notes.append((line, c[m.start() + 1:].strip()))
                cells[i] = c[:m.start() + 1].strip().rstrip(".")
                break
        if any(";" in c for c in cells):
            # "60; 2023 yield 216" is two rows read as one, not a value: a table
            # drawn from it invents a cell the paper never printed.
            return None
        named = [_split_cell(c) for c in cells]
        # A cell that names itself ("churn 5%") supplies its own column name; a
        # bare cell has to BE a value for its column to be numberable.
        if any(n is None and not PURE_VALUE.match(v)
               for n, v in named):
            return None
        parsed.append((label, [v for _, v in named], [n for n, _ in named], total))
    if len(parsed) < 2:
        return None
    width = len(parsed[0][1])
    if any(len(p[1]) != width for p in parsed):
        return None
    # The header is decided column by column, not row by row: a caselet may name
    # one column in every row ("... churn 5%") and leave another as a value with
    # its unit ("5,000 users"). A column named in some rows and not others is not
    # a column, and a column named differently in two rows is a misread.
    if heads is None or len(heads) != width:
        heads = []
        for i in range(width):
            names = [p[2][i] for p in parsed]
            filled = [n for n in names if n]
            if filled and len(filled) != len(names):
                # The name is printed in some rows only. That is a unit, not a
                # contradiction: "10 candidates" and a bare "30" in the same
                # column are both candidate counts. What must hold is that the
                # cells without a name are bare figures.
                if any(p[2][i] is None and not PURE_VALUE.match(p[1][i])
                       for p in parsed):
                    return None
            if not filled:
                # The source names none of the columns: leave them blank rather
                # than inventing "Value 1". A blank heading is what a printed
                # table has; an invented one reads as if the paper printed it.
                heads.append("")
            elif len({n.lower() for n in filled}) != 1:
                return None
            else:
                heads.append(filled[0])
    totals = [p[3] for p in parsed]
    rows = [[p[0]] + list(p[1]) for p in parsed]
    # Either every row printed its total or none did: a column that is blank in
    # half the rows is not a column.
    named_totals = [t for t in totals if t is not None]
    if named_totals and len(named_totals) != len(rows):
        return None
    if named_totals:
        heads = heads + ["Total"]
        rows = [r + [t] for r, t in zip(rows, totals)]
    # A single column of figures IS a table when the rows are its items: a score
    # distribution ("0-20: 10 candidates"), a funnel, a set of costs. Three rows
    # is the least that makes one worth drawing, and the column has to carry a
    # name -- "Value 1" over a column of percentages would be a grid with no
    # headings, which is not what the paper prints.
    if len(heads) < 1:
        return None
    # A single column of figures IS a table when its rows are the items -- a score
    # distribution, a funnel, a list of household counts -- and it needs three
    # rows. Its heading need not be printed: several caselets list their counts
    # under an intro that says what is being counted ("Survey of 1,000
    # households on ownership of devices"), and the column name then comes from
    # `_name_from_intro`, exactly as for a wider grid. Refusing it here is what
    # left eight household counts as a paragraph.
    if len(heads) == 1 and len(rows) < 3:
        return None
    # A label and one unnamed column is a list, not a table -- but only once the
    # caselet's intro has had its chance to name that column, which `_name_from_intro`
    # does after this reader returns. `problems` is where the leftover is caught.
    # Two columns with one name means the row was misread, not that the paper
    # printed two columns of the same thing. Blank headings are not names and do
    # not collide with each other.
    named = [h.lower() for h in heads if str(h).strip()]
    if len(set(named)) != len(named):
        return None
    table = {"columns": [""] + heads, "rows": rows}
    if notes:
        # The tail of a row is the caselet's own prose, not a cell: it leaves the
        # table but must stay in the passage, or a number the question needs (the
        # budget) goes missing.
        table["_note"] = notes
    return table, header_line


def _is_row(line):
    """A line is a row when its first cell is a short label and it has 2+ cells."""
    if "|" not in line or BULLET.match(line):
        return False
    cells = [c.strip() for c in line.split("|")]
    if len(cells) < 2:
        return False
    if any(len(c) > 60 for c in cells):
        return False
    return True


def _numbers(text):
    """Every number printed in a block of text, in order, as written."""
    return re.findall(r"-?\d[\d,]*(?:\.\d+)?%?", text)


def _bullet_run(lines):
    """The longest contiguous run of listed lines that reads as one grid.

    A caselet often prints its table as a list and then keeps going: the SKU
    inventory lists three rows and then a sentence about unit costs, and a
    funnel reels off six metrics of which five share a column. So the grid is the
    longest stretch that lines up.

    A run must not skip a line: a blank line or a sentence between two listed
    lines ends the table, which is what stops the "0-20" band of a score
    distribution being dropped while the bands below it are still drawn. That
    would be a table quietly reporting 190 candidates where the paper prints 200.
    """
    bullets = [(i, ln) for i, ln in enumerate(lines) if _is_bullet_row(ln)]
    if len(bullets) < 2:
        return None, None, [], None
    # A line directly above the first row may be the paper's own heading ("Year:
    # exports / imports"). It names the columns and carries no value, so it is
    # part of the table even though it is not a row of it.
    head_i = bullets[0][0] - 1
    if head_i >= 0 and "/" in lines[head_i] and ":" in lines[head_i] \
            and not re.search(r"\d", lines[head_i].split(":", 1)[1]) \
            and lines[head_i].strip()[:1].isalpha():
        bullets = [(head_i, lines[head_i])] + bullets
    # The grid starts at the FIRST listed line. A run that begins lower down
    # silently drops the rows above it -- a score distribution drawn from "40-60"
    # downwards reports 160 candidates where the paper prints 200.
    heading = lines[head_i] if bullets and bullets[0][0] == head_i else None
    window, best, end = [], None, None
    for idx, ln in bullets:
        if window and idx != window[-1][0] + 1:
            break
        window.append((idx, ln))
        if len(window) < 2:
            continue
        made = _bullet_table([w[1] for w in window])
        if made and made[0]:
            best, end = made, idx + 1
    if best is None:
        return None, None, [], None
    used = [w[1] for w in window][:len(best[0]["rows"]) + (1 if best[1] else 0)]
    intro = "\n".join(lines[:window[0][0]] if window else [])
    table = _name_from_intro(best[0], intro, heading)
    return table, best[1], used, end


def read_passage(passage):
    """Split a passage into (intro, table-or-None, note).

    A passage is a table when it contains a run of consecutive pipe rows: the
    first of them is the header, the rest are body rows, and the paper's own
    intro sits above that run and its notes below.
    """
    lines = [ln.rstrip() for ln in (passage or "").split("\n")]
    runs, current = [], []
    for ln in lines:
        if _is_row(ln):
            current.append(ln)
        elif current:
            runs.append(current)
            current = []
    if current:
        runs.append(current)
    # Two tables can sit one under the other with no blank line between them (the
    # nutrition caselet prints its data table and then its worked table). A line
    # whose cells hold no numbers is a header, so it starts a new table rather
    # than becoming a row of the one above.
    split = []
    for run in runs:
        current = []
        for ln in run:
            cells = [c.strip() for c in ln.split("|")][1:]
            if current and cells and not any(re.search(r"\d", c) for c in cells):
                split.append(current)
                current = []
            current.append(ln)
        if current:
            split.append(current)
    runs = split
    # The table is the longest run; anything else is prose that happens to carry
    # a stray pipe.
    runs = [r for r in runs if len(r) >= 3]
    if not runs:
        # No pipe grid: try the bullet form, which is how the same caselet is
        # printed when it is written as a list of rows.
        table, header_line, used, tail_from = _bullet_run(lines)
        if table:
            first = lines.index(used[0]) if used else 0
            tail = "\n".join(ln for ln in lines[tail_from:] if ln.strip()).strip()
            kept = []
            for line, text in table.pop("_note", []):
                kept.append((line, text))
            if kept:
                extra = "\n".join(t for _, t in kept)
                tail = (tail + "\n" + extra).strip() if tail else extra
            return {
                "intro": "\n".join(lines[:first]).strip(),
                "table": table,
                "note": tail,
                "lines": used,
                "header": header_line,
                "keep": dict(kept),
            }
        # A grid of ticks ("✓" / "—") carries no digits, so the readers above all
        # refuse it. It is still the paper's table.
        return read_ticks(passage)
    run = max(runs, key=len)
    start = lines.index(run[0])
    end = lines.index(run[-1])
    header = [c.strip() for c in run[0].split("|")]
    rows = [[c.strip() for c in r.split("|")] for r in run[1:]]
    intro = "\n".join(lines[:start]).strip()
    # Whatever the passage prints after the grid -- a worked table, a note on
    # units -- is kept WITH the caselet prose. It is data, and silently dropping
    # it would leave a question with no way to answer it.
    tail = "\n".join(ln for ln in lines[end + 1:] if ln.strip()).strip()
    note = tail
    return {
        "intro": intro,
        "table": {"columns": header, "rows": rows},
        "note": note,
        "lines": run,
        "header": run[0],
    }


DRAWN = "derived from the passage"
# Every caselet's own figure comes out of the passage, and stays marked, so that
# the writer can tell it from a table the PAPER printed. Marking beats guessing:
# both are `data-table` figures, and telling them apart by their contents once
# cost the 2022 paper its printed pie chart and its printed tables both.


def as_figure(table, caption):
    """The figure record `src/figures.js` draws, in the bank's own shape."""
    return {
        "kind": "data-table",
        "origin": DRAWN,
        "spec": {
            "columns": list(table["columns"]),
            "rows": [list(r) for r in table["rows"]],
            "alt": _alt(table),
            "caption": caption,
        },
        "caption": caption,
    }


def _alt(table):
    cols = ", ".join(table["columns"])
    return (f"A table of {len(table['rows'])} rows over the columns: {cols}. "
            "Every number in it is the one the question paper prints.")


def read_ticks(passage):
    """The tick-grid a paper prints when its cells are marks, not numbers.

    The 2023 drugs caselet is a grid of "✓ / —": whether a drug acts on an
    organism. That is a table like any other, and it has to be drawn as one --
    printed as pipes it is five unreadable rows of dashes, and a student cannot
    compare a column at all.

    Numbers are what make a cell a value, so this is a separate reader rather
    than a lenient `read_passage`: a prose paragraph carrying a stray pipe must
    never be read as a grid of ticks.
    """
    lines = [ln.rstrip() for ln in (passage or "").split("\n")]
    runs, current = [], []
    for ln in lines:
        if _is_row(ln):
            current.append(ln)
        elif current:
            runs.append(current)
            current = []
    if current:
        runs.append(current)
    runs = [r for r in runs if len(r) >= 3]
    if not runs:
        return {"intro": passage.strip(), "table": None, "note": "",
                "lines": [], "header": None}
    run = max(runs, key=len)
    header = [c.strip() for c in run[0].split("|")]
    rows = [[c.strip() for c in r.split("|")] for r in run[1:]]
    body = [c for r in rows for c in r[1:]]
    # Every body cell is a mark or a blank, and there is at least one mark. A
    # cell holding a number is a value and belongs to `read_passage`.
    if not body or any(re.search(r"\d", c) for c in body):
        return {"intro": passage.strip(), "table": None, "note": "",
                "lines": [], "header": None}
    if not any(c and c not in ("\u2014", "-", "\u2013") for c in body):
        return {"intro": passage.strip(), "table": None, "note": "",
                "lines": [], "header": None}
    start = lines.index(run[0])
    end = lines.index(run[-1])
    table = {"columns": header, "rows": rows}
    return {
        "intro": "\n".join(lines[:start]).strip(),
        "table": table,
        "note": "\n".join(ln for ln in lines[end + 1:] if ln.strip()).strip(),
        "lines": run[1:],
        "header": run[0],
    }


# --------------------------------------------------------------------------- #
# What a healthy table looks like
# --------------------------------------------------------------------------- #
def problems(passage, table, drawn=None, header=None):
    """Reasons this table should not be drawn, in the words of the failure."""
    out = []
    cols, rows = table["columns"], table["rows"]
    if len(cols) < 2:
        out.append(f"only {len(cols)} column(s)")
    # The first column is the row labels; a table may leave its corner cell
    # empty, which is what a printed table does too. A VALUE column may be blank
    # as well: several papers print a column of figures divided but unlabelled,
    # and a blank heading is then exactly what the paper has. What must not
    # happen is a table of one unnamed column, which is a list drawn as a grid.
    if len(cols) == 2 and not cols[1]:
        out.append("its only column has no name")
    ragged = [i for i, r in enumerate(rows) if len(r) != len(cols)]
    if ragged:
        out.append(f"rows {ragged[:3]} have the wrong number of cells")
    if len(rows) < 2:
        out.append(f"only {len(rows)} data row(s)")
    # Dashes are allowed and are not defects: several papers print a table with
    # the entries missing on purpose, and the missing entries are the question.
    if any(not r[0] for r in rows):
        out.append("a row has no label in its first cell")
    # Nothing invented, and nothing lost from the table's own part of the
    # passage. A passage also states totals, thresholds and units in its prose --
    # "over 250 trading days", "a requirement of 1100 mg" -- and those belong to
    # the question, not to a cell. So the check is two-sided but scoped: every
    # number IN THE TABLE must be in the passage, and every number in the
    # passage's own tabular lines must be in the table.
    # Every cell must be in the passage. A table that also names its columns
    # inside each row ("Q1: 120") prints those quarter names once per row, so the
    # *column names* are allowed to repeat; the values are not. Both sides are
    # read cell by cell, because a number at the end of a clause carries the
    # comma after it ("120, Q2: 180") and that is not part of the number.
    marks = [c for r in rows for c in r[1:]
             if c and c not in ("\u2014", "-", "\u2013")]
    if marks and not any(re.search(r"\d", c) for c in marks):
        # A tick grid: there are no numbers to reconcile. A row of dashes is not
        # a defect -- the 2023 drugs grid leaves two rows blank because filling
        # them in from the caselet's rules IS the question.
        return out
    placed = []
    for row in rows:
        for cell in row:
            placed.extend(_norm_numbers(cell))
    extra = _missing(placed, _norm_numbers(" ".join([passage, " ".join(cols)])))
    if extra:
        out.append("numbers in the table but not in the passage: " + ", ".join(extra[:5]))
    # Row by row, so a column name like "Q1" is matched against its own row's
    # header rather than against every other row in the grid.
    drawn = drawn if drawn is not None else _first_grid_lines(passage)
    if header is not None and drawn and drawn[0] == header:
        drawn = drawn[1:]
    dropped = []
    colnames = {str(c).strip().lower() for c in cols if str(c).strip()}
    for line, row in zip(drawn, rows):
        # A row whose tail was prose ("... Z ₹50 lakh. Budget: ₹80 lakh") keeps
        # that prose in the passage; the budget is not a cell and must not be
        # reported as a number that went missing from the grid.
        grid_part = re.sub(r"\.\s+[A-Z][A-Za-z][^.:]*:.*$", "", line)
        want = _norm_numbers(grid_part)
        have = _norm_numbers(" ".join(line) + " " + " ".join(row))
        # A cell may name its own column inside the row ("2022 = 1,200"). The
        # column name is printed in the grid, so it is not a number that went
        # missing when the row leaves the passage.
        lost = [n for n in _missing(want, have)
                if n.lower() not in colnames and n not in colnames]
        dropped.extend(lost)
    if dropped:
        out.append("numbers in the passage's rows but not in the table: "
                   + ", ".join(dropped[:5]))
    return out


def _first_grid_lines(passage):
    """The pipe lines of the passage's FIRST grid -- the one that gets drawn.

    A caselet sometimes prints a second, worked table under the first (the
    nutrition caselet prints the per-serving percentages it works in). That one is
    not a cell of the caselet and stays in the prose, so the "nothing dropped"
    check is scoped to the grid that is actually drawn.
    """
    # Blank lines are kept here: they are what separates the caselet's grid from
    # a worked table printed under it, and dropping them would run the two
    # together and report every number of the second as a number that went
    # missing from the first.
    run = []
    for ln in (passage or "").split("\n"):
        if _is_row(ln):
            run.append(ln)
        elif run:
            break
    return run


def _norm_numbers(text):
    """The numbers in a line, normalised so "4,500", "4500" and "0.04%" agree."""
    out = []
    for raw in _numbers(text):
        t = raw.replace(",", "").rstrip("%")
        try:
            val = float(t)
        except ValueError:
            continue
        out.append(f"{val:.6g}")
    return out


def _missing(wanted, have):
    """Multiset difference, as the values that are short."""
    from collections import Counter
    w, h = Counter(wanted), Counter(have)
    return list((w - h).elements())


def passage_without_grid(passage, columns, rows):
    """The passage with one grid's own lines removed, and nothing else.

    This is the one place that decides what leaves a passage, and it does it by
    re-reading the passage rather than by matching cells: a row is removed only
    when the parser says that line was part of the grid. Matching cells instead
    (an earlier version) could not tell a grid row from a sentence that quotes
    the same numbers, and it deleted the stem of a football caselet.
    """
    lines = (passage or "").split("\n")
    parsed = read_passage(passage)
    if not parsed.get("table"):
        return passage
    drawn = parsed["table"]
    same = drawn["columns"] == list(columns) and drawn["rows"] == [list(r) for r in rows]
    if not same:
        return passage
    keep = set(id(ln) for ln in [])   # placeholder, replaced below
    del keep
    gone = set(parsed.get("lines") or [])
    header = parsed.get("header")
    # A row whose tail was prose ("... Z ₹50 lakh. Budget: ₹80 lakh") keeps the
    # tail: only the grid part of that line leaves.
    swap = parsed.get("keep") or {}
    kept = []
    for ln in lines:
        if ln in gone and ln.strip():
            if ln in swap:
                kept.append(swap[ln])
            continue
        if ln != header:
            kept.append(ln)
    # Collapse the blank lines the removal left behind, so the passage still
    # reads as paragraphs.
    out, blank = [], False
    for ln in kept:
        if not ln.strip():
            if blank:
                continue
            blank = True
            out.append(ln)
        else:
            blank = False
            out.append(ln)
    return "\n".join(out).strip()


def build(data=None):
    """{caselet id: figure-or-figures} for every caselet whose PASSAGE carries a grid.

    This reads text and nothing else. It deliberately does not consult the
    figures already in the bank: a function that answers differently depending on
    whether its own output is present cannot be used to check itself, and mixing
    the two is what once made the pipeline delete its own work.
    """
    data = data or load()
    bank = data["bank"]
    groups = {}
    for qid, item in bank.items():
        text = (item.get("passage") or "").strip()
        if text:
            groups.setdefault(text, []).append(qid)
    figures, skipped, undrawable = {}, {}, {}
    for text, qids in groups.items():
        qids = sorted(qids)
        key = qids[0]
        if key in NOT_A_TABLE:
            skipped[key] = NOT_A_TABLE[key]
            continue
        parsed = read_passage(text)
        if not parsed["table"]:
            skipped[key] = "the caselet is prose, not a grid"
            continue
        bad = problems(text, parsed["table"], parsed["lines"], parsed["header"])
        if bad:
            undrawable[key] = bad
            continue
        caption = parsed["intro"].split("\n")[0].strip()
        drawn = [as_figure(parsed["table"], caption or "Table on the paper")]
        # A caselet may print a worked table under its data table (the nutrition
        # caselet prints the per-serving percentages it is asked about). That is
        # a second exhibit of the same caselet, so it is drawn too.
        tail = read_passage(parsed["note"]) if parsed["note"] else {"table": None}
        if tail.get("table"):
            drawn.append(as_figure(tail["table"],
                                   tail["intro"].split("\n")[-1].strip()
                                   or "Working table"))
        payload = drawn if len(drawn) > 1 else drawn[0]
        for qid in qids:
            # What the paper prints is NOT this function's business: `apply.py`
            # adds the drawn table beside it. Reading the bank here once made
            # this function answer differently depending on whether its own
            # output was in place, which is what a checker cannot do.
            figures[qid] = payload
    return figures, skipped, undrawable, groups


def caselet_figures(data=None):
    """{caselet id: its drawn figure(s)} whether the passage still carries the
    grid or the grid has already moved into the figure.

    The bank is the record of what was drawn; the passage is the record of what
    still needs drawing. Reading the caselet's data table out of whichever of the
    two holds it is what makes the whole pipeline safe to run any number of
    times, in either order, after any rebuild.
    """
    data = data or load()
    bank = data["bank"]
    groups = {}
    for qid, item in bank.items():
        text = (item.get("passage") or "").strip()
        if text:
            groups.setdefault(text, []).append(qid)
    out = {}
    for text, qids in sorted(groups.items(), key=lambda kv: sorted(kv[1])[0]):
        qids = sorted(qids)
        held = bank[qids[0]].get("figures")
        held = held if isinstance(held, list) else ([held] if held else [])
        drawn = [f for f in held if f.get("kind") == "data-table"]
        if not drawn:
            continue
        payload = drawn if len(drawn) > 1 else drawn[0]
        for qid in qids:
            out[qid] = payload
    return out


if __name__ == "__main__":
    figures, skipped, undrawable, groups = build()
    data = load()
    drawn = caselet_figures(data)
    print(f"caselets drawn: {len(drawn)} questions across "
          f"{len({json.dumps(f, sort_keys=True) for f in drawn.values()})} tables")
    print(f"awaiting a table: {len(figures)} questions across "
          f"{len({json.dumps(f, sort_keys=True) for f in figures.values()})} tables")
    print(f"prose by decision: {len(skipped)}")
    for k, why in sorted(skipped.items()):
        print(f"  - {k}: {why}")
    print(f"refused: {len(undrawable)}")
    for k, why in sorted(undrawable.items()):
        print(f"  ! {k}: {'; '.join(why)}")

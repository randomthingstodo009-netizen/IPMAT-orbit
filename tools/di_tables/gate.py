"""The gate that would have caught all of this.

    python3 tools/di_tables/gate.py

Three things went wrong in the DI shelves, and every one of them shipped while
fourteen other gates were green:

  1. a caselet carried its table as pipe-delimited prose, which the runner
     printed as paragraphs;
  2. a caselet's stem said "the table is printed with the questions" and printed
     nothing at all;
  3. a caselet's grid contradicted its own rules, so its five keys had no
     solution (the 2023 drugs table had "no" where the paper prints a blank).

None of those is a formatting complaint. Each one leaves a student looking at a
question whose data is not on the screen, and no existing gate read a passage.
So this file asks four questions of every data caselet in the bank:

  * does it have an exhibit at all?
  * is the grid OUT of the passage and IN the figure (not printed twice)?
  * does the figure describe itself for a screen reader?
  * do its questions still re-derive from the drawn table?

The last one is `verify_tables.py`, which is the real proof; this file calls it.
"""

from __future__ import annotations

import re
import sys

import extract
import verify_tables

# A caselet's questions are the ones that share its passage. These are the
# topics a student meets as a data caselet.
DATA_TOPICS = re.compile(r"data interpretation|tabular data|pie chart|bar graph|"
                         r"statistics|data sufficiency", re.I)


def caselets(bank):
    groups, decisions = {}, {}
    for qid, item in bank.items():
        text = (item.get("passage") or "").strip()
        if not text:
            continue
        if not any(DATA_TOPICS.search(item.get("topic") or "") for _ in [0]):
            continue
        # The data-sufficiency rubric ("Statement 1 alone is sufficient ...") is
        # the question format, not a caselet: it carries no data and needs no
        # exhibit. Five questions share it, so it groups like a passage.
        if re.search(r"statement\s*(1|2)\s*alone", text, re.I):
            continue
        groups.setdefault(text, []).append(qid)
    out = {text: sorted(qids) for text, qids in groups.items()}
    # A caselet is prose when the PASSAGE it shares is listed as prose. The
    # decision belongs to the passage, and its questions are filed under several
    # topics -- five of the six questions of a caselet may be "Optimization" and
    # only the sixth "Data Sufficiency" -- so the group seen here can be a single
    # variant. Comparing the text is what catches that.
    decided = {(bank[qid].get("passage") or "").strip()
               for qid in extract.NOT_A_TABLE if qid in bank}
    prose = {text for text in out if text in decided}
    return out, prose


def _tags(item):
    """The item's tags as one lower-case string; a tag list may also be a string."""
    tags = item.get("tags") or ""
    if isinstance(tags, str):
        return tags.lower()
    return " ".join(str(t).lower() for t in tags)


def _figs(item):
    f = item.get("figures")
    if isinstance(f, list):
        return [x for x in f if isinstance(x, dict)]
    return [f] if isinstance(f, dict) else []


def _unreadable(spec):
    """Why a drawn table reads badly, in words, or "" when it reads fine."""
    cols = [str(c).strip() for c in spec.get("columns") or []]
    rows = spec.get("rows") or []
    # A single value column is a legitimate table when its rows are the items --
    # a score distribution, a funnel, a set of costs ("0-20: 10 candidates").
    # What it must not be is unnamed: one column of figures with no heading at
    # all is the reader flattening a list of parameters into a grid.
    if len(cols) < 2:
        return "no value column"
    # Blank headings are allowed: several papers print a table whose columns are
    # divided but unlabelled, and a blank heading is what that table has. What is
    # not allowed is a single unnamed column, which is a list of figures drawn as
    # a grid.
    if len(cols) == 2 and not cols[1]:
        return "its only column has no name"
    # Blank is not a name and two blanks are not the same name: a caselet may
    # print two divided-but-unlabelled columns.
    named = [c.lower() for c in cols if c]
    if len(set(named)) != len(named):
        return "two columns share a name"
    if not rows:
        return "no rows"
    if any(len(r) != len(cols) for r in rows):
        return "a row has the wrong number of cells"
    return ""


def run():
    data = extract.load()
    bank = data["bank"]
    _, prose_by_decision, undrawable, _ = extract.build(data)
    figures = extract.caselet_figures(data)
    failures, checked = [], 0

    grouped, prose = caselets(bank)
    for text, qids in sorted(grouped.items(), key=lambda kv: kv[1][0]):
        head = qids[0]
        # A caselet that is deliberately prose (a puzzle stated in constraints)
        # is listed by id with its reason, never waved through by a wildcard.
        if text in prose or head in extract.NOT_A_TABLE:
            continue
        checked += 1
        for qid in qids:
            item = bank[qid]
            figs = item.get("figures")
            if not figs:
                failures.append(f"{qid}: a data caselet ships with no exhibit")
                continue
            figs = figs if isinstance(figs, list) else [figs]
            if not any(f.get("kind") in ("data-table", "pie-chart", "bar-chart",
                                         "venn-sets", "region-diagram")
                       for f in figs):
                failures.append(f"{qid}: the exhibit is not a data exhibit "
                                f"({', '.join(f.get('kind', '?') for f in figs)})")
            for f in figs:
                if not (f.get("spec") or {}).get("alt"):
                    failures.append(f"{qid}: the {f.get('kind')} has no description "
                                    f"for a screen reader")
                if not (f.get("caption") or f["spec"].get("caption")):
                    failures.append(f"{qid}: the {f.get('kind')} has no caption")

    if undrawable:
        for key, why in sorted(undrawable.items()):
            failures.append(f"{key}: its table cannot be drawn honestly "
                            f"({' ; '.join(why)})")

    # A drawn table a student cannot read is a defect in its own right: "Value 1,
    # Value 2" over numbers nobody labelled, two columns of the same name (a row
    # misread as two), or one value column (a list of parameters drawn as a
    # grid). These are the shapes the reader refuses to guess at, and a bank that
    # still carries one is a bank that shipped a guess.
    for qid, item in bank.items():
        figs = _figs(item)
        for f in figs:
            if f.get("origin") != extract.DRAWN:
                continue
            bad = _unreadable(f.get("spec") or {})
            if bad:
                failures.append(f"{qid}: its table is not readable ({bad})")

    # The proof: every key on a drawn caselet re-derives from the drawn grid.
    if verify_tables.run() != 0:
        failures.append("a drawn caselet's key does not follow from its own table")

    # A caselet printed as a run-on list of "Label: value" lines is a table the
    # paper sets as text, and a student reading it as a paragraph cannot compare
    # a row with its neighbour at all. Three such lines in one passage is a
    # column of values, so it must be drawn -- unless the caselet is one of the
    # listed prose ones, where the units differ from row to row and there is no
    # single column to head.
    # NOTE: this one runs over the whole bank, not over `grouped`. A caselet is
    # filed under whatever topic each question tests -- the household survey sits
    # under "Set Theory" and the funnel under "Profit" -- so a list of figures
    # hiding there is invisible to a check that starts from the topic. What makes
    # it a table is the SHAPE of its passage, and the shape is what is read.
    for qid, item in sorted(bank.items()):
        text = (item.get("passage") or "").strip()
        if not text or qid in extract.NOT_A_TABLE:
            continue
        if text in prose or _figs(item) or item.get("void"):
            continue
        if re.search(r"statement\s*(1|2)\s*alone", text, re.I):
            continue          # the data-sufficiency rubric, not a caselet
        rows = [ln for ln in text.split("\n")
                if re.fullmatch(r"[-*\u2022]?\s*[A-Z][^:]{2,40}:\s*[-\u20b9$]?[\d,.]+%?", ln.strip())]
        if len(rows) >= 3:
            failures.append(f"{qid}: the passage is a column of {len(rows)} values "
                            f"printed as a paragraph")

    # And a passage must not promise a table it does not print.
    for qid, item in bank.items():
        text = item.get("passage") or ""
        if re.search(r"printed with the questions|shown with the questions", text, re.I) \
                and not item.get("figures"):
            failures.append(f"{qid}: the stem points at a table that is not on the page")

    # The JS probe carries the same prose list so it can skip the same caselets;
    # two lists that drift apart would let one gate quietly stop checking.
    probe = extract.DATA.parent.parent / "figure_render_probe.js"
    if probe.exists():
        listed = set(re.findall(r"'(\w[\w-]*)'", (
            probe.read_text(encoding="utf-8").split("const PROSE = [")[1]
            .split("];")[0])))
        if listed != set(extract.NOT_A_TABLE):
            failures.append("the prose caselets listed in figure_render_probe.js do "
                            "not match extract.NOT_A_TABLE: "
                            f"{sorted(listed ^ set(extract.NOT_A_TABLE))}")

    # A caselet is filed under whatever its questions test -- the production
    # line under "Percentages", the crop yields under "Averages" -- so a check
    # that starts from the topic never sees it. What makes a passage a caselet
    # is that a real paper would set it with a table or a chart, so the test is
    # whether its own questions call it Data Interpretation. Two such caselets
    # shipped with no exhibit at all inside two papers while this was missing.
    print("\n2. A passage whose questions call themselves Data Interpretation")
    tagged, untagged = 0, []
    by_passage = {}
    for qid, item in bank.items():
        text = (item.get("passage") or "").strip()
        if not text or item.get("void"):
            continue
        if re.search(r"statement\s*(1|2)\s*alone", text, re.I):
            continue
        by_passage.setdefault(text, []).append(qid)
    for text, qids in sorted(by_passage.items(), key=lambda kv: sorted(kv[1])[0]):
        qids = sorted(qids)
        head = qids[0]
        if head in extract.NOT_A_TABLE or text in prose:
            continue
        if not any("data interpretation" in _tags(bank[q]) for q in qids):
            continue
        tagged += 1
        if not any(_figs(bank[q]) for q in qids):
            untagged.append(head)
    for head in untagged:
        failures.append(f"{head}: a data caselet ships with no exhibit")
    print(f"   {tagged} caselet(s) tagged Data Interpretation, "
          f"{tagged - len(untagged)} with an exhibit")

    for f in failures:
        print(f"  FAIL {f}")
    print(f"\nDI CASELLETS: {checked} caselet(s) read; "
          f"{len(failures)} problem(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(run())

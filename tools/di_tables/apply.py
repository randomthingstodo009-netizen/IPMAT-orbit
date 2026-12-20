"""Write the drawn caselet tables into src/mock-data.js.

    python3 tools/di_tables/apply.py [--check] [--paper PAPER_ID ...]

The bank is rebuilt from several directions -- `tools/pypapers/build.py` for the
previous-year papers, `tools/topic_mocks.py` for the topic shelves -- and a table
written into `src/mock-data.js` by hand would be wiped by whichever of them ran
next. So the tables are not hand-written: they are derived from the passages the
bank already carries (`extract.py`) and written back after every rebuild, which
includes the build step in CI.

`--check` reports what would change and exits non-zero if the bank is not already
in that state, so a stale bank fails the build rather than shipping a caselet
with its data still in a paragraph.
"""

from __future__ import annotations

import argparse
import json
import sys

import extract

PREFIX = "window.ORBIT_MOCK_DATA = "
# The kinds this pipeline draws. Anything else on an item came with the
# paper and is the paper's own exhibit.
DRAW_KINDS = {extract.DRAWN}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--paper", action="append", default=[], metavar="PAPER_ID",
                    help="limit table updates to this paper ID; may be repeated")
    ap.add_argument("--question", action="append", default=[], metavar="QUESTION_ID",
                    help="limit table updates to a question ID; may be repeated")
    args = ap.parse_args()

    raw = extract.DATA.read_text(encoding="utf-8")
    data = json.loads(raw[len(PREFIX): raw.rindex("}") + 1])
    # `build()` reads TEXT and nothing else, so the bank's own figures are no
    # part of what it returns. That is what makes `--check` honest: it reports a
    # caselet whose grid is still in its passage, which is exactly the state the
    # writer would change.
    known_papers = {paper["id"]: paper for paper in data["papers"]}
    unknown_papers = sorted(set(args.paper) - set(known_papers))
    if unknown_papers:
        raise SystemExit("unknown paper ID(s): " + ", ".join(unknown_papers))
    unknown_questions = sorted(set(args.question) - set(data["bank"]))
    if unknown_questions:
        raise SystemExit("unknown question ID(s): " + ", ".join(unknown_questions))
    target_qids = ({qid for paper_id in args.paper
                    for section in known_papers[paper_id].get("sections", [])
                    for qid in section.get("questionIds", [])}
                    | set(args.question)
                   if args.paper or args.question else None)
    figures, skipped, undrawable, groups = extract.build(data)

    def in_scope(qids):
        return target_qids is None or bool(set(qids) & target_qids)

    scoped_bad = {
        key: why for key, why in undrawable.items()
        if in_scope(next((qids for text, qids in groups.items()
                          if qids and sorted(qids)[0] == key), []))
    }
    if scoped_bad:
        print("Refusing to write: a caselet table does not read cleanly.", file=sys.stderr)
        for key, why in sorted(scoped_bad.items()):
            print(f"  {key}: {'; '.join(why)}", file=sys.stderr)
        return 1

    changed = 0
    for qid, payload in figures.items():
        if target_qids is not None and qid not in target_qids:
            continue
        item = data["bank"][qid]
        drawn = payload if isinstance(payload, list) else [payload]
        drawn = [f for f in drawn if f]
        # ONE RULE: what the paper prints, plus what the passage yields.
        #
        # A caselet's own exhibit is whatever the paper printed -- a pie chart, a
        # ratio table -- and it stays. The tables this file reads off the passage
        # are added beside it. Both halves matter: dropping the printed chart is
        # what turned the 2022 balls pie into its ratio table, and dropping the
        # drawn table is what left a caselet's grid as a paragraph.
        held = item.get("figures")
        held = held if isinstance(held, list) else ([held] if held else [])
        printed = [f for f in held if f.get("origin") != extract.DRAWN]
        # A drawn table that says exactly what a printed one says is the same
        # exhibit twice: the paper's own copy wins and the drawn one is dropped.
        def cells(spec):
            # Compared as TEXT: a paper's table may carry 72 as a number and the
            # one read off its passage as "72", and those are the same cell on
            # the screen. Comparing raw values left both on the item, so the
            # student saw the table twice.
            return ([str(c).strip() for c in (spec or {}).get("columns") or []],
                    [[str(c).strip() for c in row] for row in (spec or {}).get("rows") or []])

        def same(a, b):
            return a.get("kind") == b.get("kind") and cells(a.get("spec")) == cells(b.get("spec"))
        drawn = [f for f in drawn if not any(same(f, p) for p in printed)]
        wanted = printed + drawn
        if len(wanted) == 1:
            wanted = wanted[0]
        if item.get("figures") != wanted:
            item["figures"] = wanted
            changed += 1
        # The grid leaves the passage only for the figures that came OUT of it:
        # `passage_without_grid` re-reads the passage and removes its own lines,
        # so a printed table is never mistaken for a drawn one.
        newpassage = item.get("passage") or ""
        for f in drawn:
            newpassage = extract.passage_without_grid(
                newpassage, f["spec"]["columns"], f["spec"]["rows"])
        if item.get("passage") != newpassage:
            item["passage"] = newpassage
            changed += 1

    if args.check:
        if changed:
            print(f"{changed} question(s) still carry their caselet as text "
                  f"-> run python3 tools/di_tables/apply.py", file=sys.stderr)
            return 1
        # "0 questions across 0 tables" was the honest reading once every grid
        # had moved into its figure -- and it read as if nothing had been drawn.
        # Report what the bank holds, which is the thing being checked.
        drawn = sum(1 for it in data["bank"].values()
                    if any(f.get("origin") == extract.DRAWN
                           for f in (it.get("figures") if isinstance(it.get("figures"), list)
                                     else [it.get("figures")] if it.get("figures") else [])))
        print(f"caselet tables up to date: {drawn} question(s) carry a drawn table; "
              f"{len(figures)} question(s) awaiting one")
        return 0

    if not changed:
        print("caselet tables already in place; nothing written")
        return 0
    out = PREFIX + json.dumps(data, ensure_ascii=False, indent=2) + ";\n"
    extract.DATA.write_text(out, encoding="utf-8")
    print(f"wrote {changed} caselet table(s) into {extract.DATA.name}: "
          f"{len(figures)} questions across "
          f"{len({json.dumps(f, sort_keys=True) for f in figures.values()})} tables")
    return 0


if __name__ == "__main__":
    sys.exit(main())

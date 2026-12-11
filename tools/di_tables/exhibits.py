"""The exhibits a caselet is set with, kept by hand and written by a tool.

    python3 tools/di_tables/exhibits.py [--check]

`extract.py` draws the grids a passage already carries as text. That covers most
of the bank, but not a caselet whose data is folded into prose -- "Wheat: 2022
yield 180, area 60; 2023 yield 216, area 60" is two columns and two years in one
sentence, and no reader of the passage can compare a row with its neighbour.
Those exhibits are stated here, once, by hand, and written into the bank by this
script so that a rebuild does not wipe them.

Each caselet therefore records three things:

*   `source` -- the caselet's data exactly as the bank carries it as prose. The
    "nothing invented" check is made against this, so it must be the text the
    paper's figures actually come from, and it is what a later reader can check
    an exhibit against.
*   `passage` -- the prose the student should still read once the data is drawn.
    The data lines are not repeated there: a caselet that draws a table and also
    prints its rows is one exhibit too many, and the student reads whichever the
    eye lands on first.
*   `figures` -- two exhibits, taking two different cuts of the same data, which
    is how a paper sets a caselet. A pie and a table of the same column is one
    exhibit repeated, and `check()` refuses it.

The specs are plain JSON -- the same shape `src/figures.js` renders -- so this
file can be read by the site, by the Python verifiers and by a student looking at
the source, without a translation layer between them.
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "
ORIGIN = "set with the caselet"


# --------------------------------------------------------------------------- #
# JIPMAT pattern mock 01: four students, three subjects, one mark each.
# --------------------------------------------------------------------------- #

MARKS = {
    # This caselet's data is not in the bank's prose -- it came in as the paper's
    # own printed table, so that is what the source is: the marks as the paper
    # lists them.
    "source": ("Marks obtained by four students (out of 100 in each subject):\n"
               "A: Math 72, Science 80, English 68\n"
               "B: Math 85, Science 70, English 75\n"
               "C: Math 60, Science 90, English 80\n"
               "D: Math 90, Science 65, English 85"),
    "dropped": ["A: Math 72, Science 80, English 68", "B: Math 85, Science 70, English 75",
                "C: Math 60, Science 90, English 80", "D: Math 90, Science 65, English 85"],
    "passage": "Marks obtained by four students (out of 100 in each subject):",
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Student", "Math", "Science", "English", "Total"],
                "rows": [
                    ["A", 72, 80, 68, 220],
                    ["B", 85, 70, 75, 230],
                    ["C", 60, 90, 80, 230],
                    ["D", 90, 65, 85, 240],
                ],
                "alt": ("Marks out of 100 in each of Math, Science and English for four "
                        "students: A 72, 80, 68; B 85, 70, 75; C 60, 90, 80; D 90, 65, 85."),
                "caption": ("Marks obtained, out of 100 in each subject. The Total column is "
                            "the three subjects added up."),
            },
        },
        {
            "kind": "pie-chart",
            "spec": {
                "unit": "value",
                "total": 920,
                "sectors": [
                    {"label": "A", "value": 220},
                    {"label": "B", "value": 230},
                    {"label": "C", "value": 230},
                    {"label": "D", "value": 240},
                ],
                "alt": ("The same 920 marks as shares of the total: A 220, B 230, "
                        "C 230, D 240."),
                "caption": ("Each student's 300-mark total as a share of the 920 marks the "
                            "four of them scored."),
            },
        },
    ],
}

# --------------------------------------------------------------------------- #
# The same mock's routes: a fare, a passenger count, and a cost line in the stem.
# --------------------------------------------------------------------------- #

FARES = {
    "source": ("Bus fares and passengers:\n"
               "Route P: fare ₹40, 1,200 passengers\n"
               "Route Q: fare ₹55, 900 passengers\n"
               "Route R: fare ₹30, 1,500 passengers\n"
               "Route S: fare ₹70, 600 passengers\n"
               "Operating cost per passenger is ₹25 on every route."),
    "dropped": ["Route P: fare ₹40, 1,200 passengers", "Route Q: fare ₹55, 900 passengers",
                "Route R: fare ₹30, 1,500 passengers", "Route S: fare ₹70, 600 passengers"],
    "passage": ("Bus fares and passengers:\n"
                "Operating cost per passenger is ₹25 on every route. "
                "Revenue on a route is its fare times its passengers."),
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Route", "Fare", "Passengers", "Revenue"],
                "rows": [
                    ["P", "₹40", 1200, "₹48,000"],
                    ["Q", "₹55", 900, "₹49,500"],
                    ["R", "₹30", 1500, "₹45,000"],
                    ["S", "₹70", 600, "₹42,000"],
                ],
                "alt": ("Bus fare and daily passengers on four routes: P ₹40 and 1,200; "
                        "Q ₹55 and 900; R ₹30 and 1,500; S ₹70 and 600, with revenue as "
                        "fare times passengers."),
                "caption": ("Fare and passengers on each route. Revenue is fare times "
                            "passengers; operating cost is ₹25 a passenger on every route."),
            },
        },
        {
            "kind": "pie-chart",
            "spec": {
                "unit": "value",
                "total": 4200,
                "sectors": [
                    {"label": "P", "value": 1200},
                    {"label": "Q", "value": 900},
                    {"label": "R", "value": 1500},
                    {"label": "S", "value": 600},
                ],
                "alt": ("The same 4,200 passengers as shares of the total: P 1,200, "
                        "Q 900, R 1,500, S 600."),
                "caption": ("Passengers on each route as a share of the 4,200 carried in a "
                            "day."),
            },
        },
    ],
}

# --------------------------------------------------------------------------- #
# The same mock's crops: two years of yield against the area it was grown on.
# --------------------------------------------------------------------------- #

CROPS = {
    "source": ("Crop yield (tonnes) and cultivated area (hectares):\n"
               "Wheat: 2022 yield 180, area 60; 2023 yield 216, area 60\n"
               "Rice: 2022 yield 240, area 80; 2023 yield 252, area 90\n"
               "Maize: 2022 yield 90, area 30; 2023 yield 120, area 40"),
    "dropped": ["Wheat: 2022 yield 180, area 60; 2023 yield 216, area 60",
                "Rice: 2022 yield 240, area 80; 2023 yield 252, area 90",
                "Maize: 2022 yield 90, area 30; 2023 yield 120, area 40"],
    "passage": ("Crop yield (tonnes) and cultivated area (hectares):\n"
                "Yield per hectare is a crop's yield divided by the area it was grown on."),
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Crop", "2022 yield (t)", "2022 area (ha)",
                            "2023 yield (t)", "2023 area (ha)"],
                "rows": [
                    ["Wheat", 180, 60, 216, 60],
                    ["Rice", 240, 80, 252, 90],
                    ["Maize", 90, 30, 120, 40],
                ],
                "alt": ("Yield in tonnes and cultivated area in hectares, by crop and year: "
                        "Wheat 180 tonnes on 60 hectares in 2022, 216 on 60 in 2023; Rice 240 "
                        "on 80, 252 on 90; Maize 90 on 30, 120 on 40."),
                "caption": ("Yield and the area it was grown on, for each crop and each year. "
                            "Yield per hectare is yield divided by area."),
            },
        },
        {
            "kind": "bar-chart",
            "spec": {
                "categories": ["Wheat", "Rice", "Maize"],
                "series": [
                    {"name": "2022", "values": [180, 240, 90]},
                    {"name": "2023", "values": [216, 252, 120]},
                ],
                "unit": "tonnes",
                "axis": "Yield in tonnes",
                "rows": [["Wheat", 180, 216], ["Rice", 240, 252], ["Maize", 90, 120]],
                "alt": ("Total yield by crop for the two years as bars: Wheat 180 then 216, "
                        "Rice 240 then 252, Maize 90 then 120."),
                "caption": "Total yield of each crop in 2022 and 2023.",
            },
        },
    ],
}

# --------------------------------------------------------------------------- #
# The same mock's library: four categories over two years.
# --------------------------------------------------------------------------- #

LOANS = {
    "source": ("Library loans by category:\n"
               "Fiction: 1,200 in 2022, 1,500 in 2023\n"
               "Non-fiction: 800 in 2022, 1,000 in 2023\n"
               "Reference: 400 in 2022, 300 in 2023\n"
               "Digital: 600 in 2022, 1,200 in 2023"),
    "dropped": ["Fiction: 1,200 in 2022, 1,500 in 2023",
                "Non-fiction: 800 in 2022, 1,000 in 2023",
                "Reference: 400 in 2022, 300 in 2023",
                "Digital: 600 in 2022, 1,200 in 2023"],
    "passage": "Library loans by category, 2022 and 2023:",
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Category", "2022", "2023", "Change"],
                "rows": [
                    ["Fiction", "1,200", "1,500", "+300"],
                    ["Non-fiction", "800", "1,000", "+200"],
                    ["Reference", "400", "300", "−100"],
                    ["Digital", "600", "1,200", "+600"],
                ],
                "alt": ("Library loans by category in 2022 and 2023: Fiction 1,200 to 1,500; "
                        "Non-fiction 800 to 1,000; Reference 400 to 300; Digital 600 to 1,200."),
                "caption": "Loans in each category over the two years, with the change.",
            },
        },
        {
            "kind": "bar-chart",
            "spec": {
                "categories": ["Fiction", "Non-fiction", "Reference", "Digital"],
                "series": [
                    {"name": "2022", "values": [1200, 800, 400, 600]},
                    {"name": "2023", "values": [1500, 1000, 300, 1200]},
                ],
                "unit": "loans",
                "axis": "Loans",
                "rows": [["Fiction", 1200, 1500], ["Non-fiction", 800, 1000],
                         ["Reference", 400, 300], ["Digital", 600, 1200]],
                "alt": ("The same two years as bars: Fiction 1,200 then 1,500; Non-fiction 800 "
                        "then 1,000; Reference 400 then 300; Digital 600 then 1,200."),
                "caption": "Loans in each category, 2022 against 2023.",
            },
        },
    ],
}

# --------------------------------------------------------------------------- #
# The Kozhikode mock's production line: three machines and a rework rule.
# --------------------------------------------------------------------------- #

MACHINES = {
    "source": ("Production line data:\n"
               "Machine A: 400 units/day, defect rate 2%\n"
               "Machine B: 600 units/day, defect rate 3%\n"
               "Machine C: 500 units/day, defect rate 4%\n"
               "Rework recovers 50% of defective units; the rest are scrapped. "
               "Rework cost is ₹20 per recovered unit."),
    "dropped": ["Machine A: 400 units/day, defect rate 2%",
                "Machine B: 600 units/day, defect rate 3%",
                "Machine C: 500 units/day, defect rate 4%"],
    "passage": ("Production line data:\n"
                "Rework recovers 50% of defective units; the rest are scrapped. "
                "Rework cost is ₹20 per recovered unit."),
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Machine", "Units a day", "Defect rate", "Defective a day"],
                "rows": [
                    ["A", 400, "2%", 8],
                    ["B", 600, "3%", 18],
                    ["C", 500, "4%", 20],
                    ["Total", 1500, "—", 46],
                ],
                "alt": ("Three machines and their daily output: A 400 units a day at a 2% "
                        "defect rate, B 600 at 3%, C 500 at 4%, giving 46 defective units a "
                        "day in all."),
                "caption": ("Output and defect rate for each machine, with the defective units "
                            "that follow. Defective units are the output times the rate; rework "
                            "recovers half of them at ₹20 each and the rest are scrapped."),
            },
        },
        {
            "kind": "bar-chart",
            "spec": {
                "categories": ["A", "B", "C"],
                "series": [{"name": "Units a day", "values": [400, 600, 500]}],
                "unit": "units",
                "axis": "Units a day",
                "rows": [["A", 400], ["B", 600], ["C", 500]],
                "alt": "Units produced a day by machine: A 400, B 600, C 500.",
                "caption": "Daily output of the three machines.",
            },
        },
    ],
}


# --------------------------------------------------------------------------- #
# The caselets, by the id their questions share.
# --------------------------------------------------------------------------- #

CASELETS = {
    "di-jip-1": MARKS,
    "di-jip-2": CROPS,
    "di-jip-3": FARES,
    "di-jipd-1": LOANS,
    "di-koz-3": MACHINES,
}


# --------------------------------------------------------------------------- #
# Checking them before they are written
# --------------------------------------------------------------------------- #

def _drawn_numbers(spec):
    """The figures a spec DRAWS: its cells and its series.

    Not the whole spec: `total` and `rows` are bookkeeping the renderer needs (a
    pie states its headcount so a share can be read as a count, a bar chart keeps
    its rows for a screen reader), and a total of 920 is not a figure on the page
    unless it is also a cell. Reading the whole object would let a number slip
    in as chrome that the artist never meant to draw.
    """
    out = []

    def take(text):
        for m in re.findall(r"\d[\d,]*(?:\.\d+)?", str(text)):
            try:
                out.append(float(m.replace(",", "")))
            except ValueError:
                pass

    for row in (spec.get("rows") or []):
        # The row label is a name, not a figure; the cells after it are data.
        for cell in row[1:]:
            take(cell)
    for s in (spec.get("sectors") or []):
        take(s.get("value"))
    for s in (spec.get("series") or []):
        for v in (s.get("values") or []):
            take(v)
    return out


def _derivable(want, stated):
    """Is `want` a figure the caselet states, or one arithmetic makes of them?"""
    if want in stated:
        return True
    for a, b in itertools.combinations_with_replacement(stated, 2):
        if a + b == want or abs(a - b) == want or a * b == want:
            return True
        if b and a / b == want:
            return True
    # A row total over three figures, and the like.
    for a, b, c in itertools.combinations_with_replacement(stated, 3):
        if a + b + c == want:
            return True
    return False


def check():
    """Problems with the exhibits as written, in words. Empty is good."""
    bad = []
    for head, case in sorted(CASELETS.items()):
        # What the caselet states: its source, plus anything the surviving
        # passage still says ("the cost is ₹25 a passenger").
        text = case["source"] + "\n" + case["passage"]
        stated = {float(n.replace(",", ""))
                  for n in re.findall(r"\d[\d,]*(?:\.\d+)?", text)}
        figs = case["figures"]
        if len(figs) < 2:
            bad.append(f"{head}: one exhibit is a table, not the two cuts a paper sets")
        # The data leaves the passage ONLY for the lines recorded as dropped: a
        # caselet that draws its table and also prints its rows is one exhibit
        # too many, and all but one of them is never read.
        for line in case.get("dropped") or []:
            if line in case["passage"]:
                bad.append(f"{head}: the passage still prints a line of data the "
                           f"exhibit draws: {line}")
        if not case.get("dropped"):
            bad.append(f"{head}: no line is recorded as dropped, so the caselet "
                       f"would print its data twice")
        cuts = []
        for f in figs:
            kind, spec = f["kind"], f["spec"]
            if kind not in ("data-table", "pie-chart", "bar-chart"):
                bad.append(f"{head}: {kind} is not a data exhibit")
            if not spec.get("alt"):
                bad.append(f"{head}: the {kind} has no description for a screen reader")
            if not spec.get("caption"):
                bad.append(f"{head}: the {kind} has no caption")
            if kind == "pie-chart":
                total = sum(s["value"] for s in spec["sectors"])
                if total != spec.get("total"):
                    bad.append(f"{head}: the pie sums to {total}, not its stated "
                               f"{spec.get('total')}")
                cuts.append(tuple(sorted(s["label"] for s in spec["sectors"])))
            elif kind == "bar-chart":
                cats = spec.get("categories") or []
                for s in spec.get("series") or []:
                    if len(s.get("values") or []) != len(cats):
                        bad.append(f"{head}: the series {s.get('name')} has "
                                   f"{len(s.get('values') or [])} values for "
                                   f"{len(cats)} categories")
                if not spec.get("rows"):
                    bad.append(f"{head}: the bars keep no rows for a screen reader")
                cuts.append(tuple(cats))
            else:
                cuts.append(tuple(spec.get("columns") or []))
                if any(len(r) != len(spec["columns"]) for r in spec["rows"]):
                    bad.append(f"{head}: the table is not rectangular")
            for n in _drawn_numbers(spec):
                if not _derivable(n, stated):
                    bad.append(f"{head}: the {kind} draws {n:g}, which the caselet does "
                               f"not state and cannot derive")
        if len(set(cuts)) != len(cuts):
            bad.append(f"{head}: two exhibits take the same cut of the same data")
    return bad


def _bank():
    raw = DATA.read_text(encoding="utf-8")
    return json.loads(raw[len(PREFIX): raw.rindex("}") + 1])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    bad = check()
    if bad:
        print("Refusing to write: the exhibits as written do not hold up.", file=sys.stderr)
        for b in bad:
            print(f"  {b}", file=sys.stderr)
        return 1

    data = _bank()
    bank = data["bank"]
    changed = 0
    for head, case in CASELETS.items():
        qids = sorted(q for q in bank if q.startswith(head + "-"))
        if not qids:
            print(f"Refusing to write: {head} carries no questions.", file=sys.stderr)
            return 1
        figs = [dict(f, origin=ORIGIN) for f in case["figures"]]
        payload = figs if len(figs) > 1 else figs[0]
        for qid in qids:
            item = bank[qid]
            if item.get("figures") != payload:
                item["figures"] = payload
                changed += 1
            if item.get("passage") != case["passage"]:
                item["passage"] = case["passage"]
                changed += 1

    if args.check:
        if changed:
            print(f"{changed} question(s) are not set with their exhibit "
                  f"-> run python3 tools/di_tables/exhibits.py", file=sys.stderr)
            return 1
        n = sum(1 for q in bank.values()
                if any(isinstance(f, dict) and f.get("origin") == ORIGIN
                       for f in (q.get("figures") if isinstance(q.get("figures"), list)
                                 else [q.get("figures")] if q.get("figures") else [])))
        print(f"caselet exhibits up to date: {n} question(s) set with "
              f"{sum(len(c['figures']) for c in CASELETS.values())} drawn exhibit(s) "
              f"across {len(CASELETS)} caselet(s)")
        return 0

    if not changed:
        print("caselet exhibits already in place; nothing written")
        return 0
    DATA.write_text(PREFIX + json.dumps(data, ensure_ascii=False, indent=2) + ";\n",
                    encoding="utf-8")
    print(f"wrote {changed} change(s) into {DATA.name}: {len(CASELETS)} caselet(s) "
          f"across {sum(len(c['figures']) for c in CASELETS.values())} exhibit(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

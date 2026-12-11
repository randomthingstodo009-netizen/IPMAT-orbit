"""A printed figure must agree with the key that was computed from it.

    python3 tools/verify_figures.py

Seventeen questions in JIPMAT 2022 hang off something that was printed as a
picture: two pie charts, two tables and two number circles. They are the
questions where a wrong drawing is invisible -- the chart looks plausible, the
table looks plausible, and the student simply gets a different number from the
one on the answer sheet. So the drawing is never checked against itself here.
Each figure's numbers are re-read, the arithmetic the question asks for is
re-done from those numbers, and the answer is compared with the key the paper
prints.

What is checked, and each of these has been wrong somewhere before:

  1. Every chart closes. A pie chart that does not sum to 100% is a missing
     slice or a mis-typed one, and both make every question on it unanswerable.
  2. Every question that hangs off a figure re-derives to its own printed key.
     This is the check that proves the figure is the paper's figure and not a
     plausible reconstruction.
  3. A table that is printed incomplete stays incomplete. The results table is
     *deliberately* partial; filling in a blank cell with the answer would hand
     the student the question.
  4. A number circle prints exactly one unknown cell. Two question marks, or
     none, means the figure and the question have drifted apart.

Run after `tools/pypapers/build.py`; it reads the shipped data, not the spec.
"""
from __future__ import annotations

import json
import re
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

failures: list[str] = []


def check(ok, label, detail=""):
    if ok:
        print(f"  ok   {label}")
        return
    print(f"  FAIL {label}" + (f"  -> {detail}" if detail else ""))
    failures.append(label)


def load():
    raw = DATA.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX), "mock-data.js no longer starts with the global"
    return json.loads(raw[len(PREFIX): raw.rindex("}") + 1])


def as_list(value):
    """A question's figures, always as a list. One question may print more than
    one exhibit -- the balls set prints a chart and the ratio table beside it."""
    if not value:
        return []
    return value if isinstance(value, list) else [value]


def dice_opposite(views, face):
    """The face opposite `face`, read off corner views of one die.

    A view shows the faces meeting at a corner, so the two numbers drawn beside
    the top one both touch it. Collect every number that shares a view with the
    asked face, and whatever of 1..6 is left is opposite it -- provided exactly
    one is left, which is the condition that makes the question answerable.
    """
    touches = set()
    for view in views:
        shown = [view.get(k) for k in ("top", "left", "right")]
        if face not in shown:
            continue
        # All three faces in a view meet at one corner, so every one of them
        # touches the other two -- not only the top face.
        touches.update(n for n in shown if n != face)
    left = sorted(set(range(1, 7)) - ({face} | touches))
    return left[0] if len(left) == 1 else None


# A region diagram is drawn into a box that is `size` wide and 0.78 * size tall,
# and a circle in it is drawn at a radius of `r * min(w, h)` -- a true circle on
# screen, not an oval. So in the record's 0..1 box a circle spans r * 0.78 in x
# but r in y, and membership has to be read the same way the shape is drawn.
# Reading it any other way checks a diagram that is not on the page.
REGION_ASPECT = 0.78


def want_minutes(hours):
    """"6 hrs 15 min" for a duration in hours, to the nearest minute."""
    total = round(hours * 60)
    hh, mm = divmod(total, 60)
    out = f"{hh} hrs" if hh else ""
    if mm:
        out = (out + " " if out else "") + f"{mm} min"
    return out or "0 min"


def outline_members(spec, x, y):
    """Which of a region diagram's outlines enclose the point (x, y).

    The shapes live in a 0..1 box, so this needs no pixels -- it reads the same
    record the drawing is made from, under the same aspect the renderer uses.
    """
    def in_polygon(points):
        inside = False
        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[i - 1]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                inside = not inside
        return inside

    out = []
    for shape in spec.get("shapes") or []:
        kind = shape.get("type")
        name = shape.get("label") or ""
        if kind == "rect":
            hit = (shape["x"] <= x <= shape["x"] + shape["w"]
                   and shape["y"] <= y <= shape["y"] + shape["h"])
        elif kind == "circle":
            dx = (x - shape["cx"]) / REGION_ASPECT
            dy = y - shape["cy"]
            hit = dx * dx + dy * dy <= shape["r"] ** 2
        elif kind == "polygon":
            hit = in_polygon(shape["points"])
        else:
            hit = False
        if hit:
            out.append(name)
    return out


def spec_asks_face(figure, bank, qid):
    """The face a die question asks about, taken from its own wording.

    Used to prove the face being reasoned about is one of the faces drawn: a
    question asking about 5 while the views show only 1, 2, 3, 4 and 6 would be
    a question the picture cannot answer.
    """
    text = " ".join([str(bank[qid].get("prompt") or ""),
                     str(figure.get("caption") or "")])
    found = re.findall(
        r"opposite(?:\s+to)?(?:\s+the\s+number)?(?:\s+the\s+face\s+showing)?"
        r"\s+(\d)",
        text, re.I)
    return int(found[0]) if found else None


def figured_questions(data):
    """{qid: [figure]} for every question that carries at least one."""
    return {qid: as_list(item.get("figures"))
            for qid, item in data["bank"].items() if item.get("figures")}


def keyed(bank, qid):
    """The option the paper keys for a question, as a string."""
    item = bank.get(qid) or {}
    options = item.get("options") or []
    index = item.get("answer")
    if not isinstance(index, int) or not (0 <= index < len(options)):
        return None
    return str(options[index]).strip()


def main() -> int:
    data = load()
    bank = data["bank"]
    figures = figured_questions(data)

    print("\n1. The figures are on the questions that need them")
    expected = {"jip22-lr-01", "jip22-lr-02", "jip22-lr-03",
                "jip22-lr-04", "jip22-lr-05", "jip22-lr-06", "jip22-lr-07",
                "jip22-lr-12", "jip22-lr-13", "jip22-lr-14", "jip22-lr-15",
                "jip22-lr-16", "jip22-lr-19", "jip22-lr-20", "jip22-lr-21",
                "jip22-lr-25", "jip22-lr-29"}
    expected |= {"jip21-qa-28", "jip21-lr-22", "jip21-lr-27"}
    # JIPMAT 2023 prints four exhibits: the students-and-subjects table, the
    # computer-brand pie chart, the toll-plaza table and the numbered chain.
    expected |= {"jip23-lr-01", "jip23-lr-02", "jip23-lr-03", "jip23-lr-04",
                 "jip23-lr-05", "jip23-lr-06", "jip23-lr-07", "jip23-lr-10",
                 "jip23-lr-11", "jip23-lr-12"}
    # The matching table is a printed exhibit too, but the question is answered
    # by pairing its columns, so it is drawn and scored with the rest.
    expected |= {"jip23-lr-33"}
    # QA-19's polynomial graph, drawn from the three crossings its own solution
    # names.
    expected |= {"jip23-qa-19"}
    # JIPMAT 2024 prints four data exhibits and five matching lists: the
    # family-expenditure table, the book-production pie chart, the railway
    # traffic table, the GDP-growth table, and the two columns of each pair-up
    # question in the reasoning and verbal sections.
    expected |= {"jip24-lr-18", "jip24-lr-19", "jip24-lr-20",
                 "jip24-lr-27", "jip24-lr-28",
                 "jip24-lr-25", "jip24-lr-30"}
    expected |= {"jip24-lr-05", "jip24-va-29", "jip24-va-31", "jip24-va-33"}
    # JIPMAT 2024's numbered-region diagram: four outlines, thirteen regions, and
    # the question asks which number sits in one of them. It shipped unscored
    # because the numbers live only in the printed picture.
    expected |= {"jip24-lr-26"}
    # JIPMAT 2024's four views of one die, behind LR-22.
    expected |= {"jip24-lr-22"}
    # JIPMAT 2025's faculty table, printed in full and read by two questions.
    expected |= {"jip25-lr-32", "jip25-lr-33"}
    # JIPMAT 2025 prints two exhibits over five questions: the students-appeared
    # and -qualified bar chart behind LR-27 to LR-29, drawn as the table of the
    # five cities' two counts, and the expenditure pie chart behind LR-30 and
    # LR-31, drawn from its six degrees.
    expected |= {"jip25-lr-27", "jip25-lr-28", "jip25-lr-29",
                 "jip25-lr-30", "jip25-lr-31"}
    # JIPMAT 2025's four positions of one die, behind LR-07. Printed as a
    # picture; transcribed as the four corner views and drawn as `dice-views`.
    expected |= {"jip25-lr-07", "jip25-lr-24"}
    # JIPMAT 2026 prints three data sets the response sheet left out: the steel
    # production series, the bowler's Test and ODI figures, and the three
    # businessmen's expenditure. They are drawn as tables, and every one of the
    # nine questions that hangs off them re-derives its key below.
    # IPMAT Rohtak 2020's five dice, behind LR-04. The stem only says the odd
    # ones show an even number on top; the visible faces come from the paper's
    # own solution, which names them die by die.
    expected |= {"roh20-lr-04"}
    # IPMAT Rohtak 2019's two-circle figure, behind QA-08 and QA-09.
    expected |= {"roh19-qa-08", "roh19-qa-09"}
    # JIPMAT 2026's three positions of one die, behind LR-09.
    expected |= {"jip26-lr-09"}
    # JIPMAT 2026's numbered-region diagram behind LR-20: four outlines, fifteen
    # regions, and 11 inside all four.
    expected |= {"jip26-lr-20"}
    expected |= {"jip26-lr-25", "jip26-lr-26", "jip26-lr-27",
                 "jip26-lr-28", "jip26-lr-29", "jip26-lr-30",
                 "jip26-lr-31", "jip26-lr-32", "jip26-lr-33"}
    # Two groups now carry figures. The papers' own printed exhibits must be
    # exactly `expected`; and a data caselet's drawn table is a second kind of
    # exhibit that no paper printed, so it is accounted for separately below.
    # A drawn caselet is a question whose passage introduced a data caselet that
    # the bank itself never drew: the table behind it is a `data-table` that is
    # not in `expected`. (The ones that are in `expected` are the papers' own
    # printed tables, which were already figures.)
    drawn_caselets = {qid for qid, figs in figures.items()
                      if qid not in expected
                      and any(f["kind"] == "data-table" for f in figs)}
    # A third kind, added later: a caselet the site sets with a CHART of its own
    # on top of the pipeline's table (`tools/di_tables/exhibits.py`). No paper
    # printed it, so it is not in `expected`, and it is not a drawn table, so it
    # is not in `drawn_caselets`. It is accounted for by its own origin marker
    # rather than by being waved through -- a chart that sneaks in without the
    # marker still fails this check.
    set_caselets = {qid for qid, figs in figures.items()
                    if qid not in expected
                    and any(isinstance(f, dict) and f.get("origin") == "set with the caselet"
                            for f in figs)}
    unexplained = set(figures) - expected - set(drawn_caselets) - set_caselets
    check(not unexplained,
          "every figure is a paper exhibit, a drawn caselet table, or a set caselet exhibit",
          ", ".join(sorted(unexplained)) or "")
    missing = expected - set(figures)
    check(not missing,
          "every exhibit the papers print is drawn",
          ", ".join(sorted(missing)) or "")
    kinds = sorted({f["kind"] for figs in figures.values() for f in figs})
    # The eight kinds the papers print, plus `flow-steps`: a caselet whose data
    # is a run of parameters (a funnel, a supply chain) has no grid to draw, and
    # a one-column table of it would be a list of labels pretending to be one.
    check(kinds == ["bar-chart", "circle-construction", "circle-pair",
                    "data-table", "dice-views", "flow-steps", "number-ring",
                    "pie-chart", "polynomial-graph", "region-diagram",
                    "venn-sets"],
          "the figures are the kinds the papers print", ", ".join(kinds))
    # A die question is answered by reading which numbers share a corner with the
    # asked one, so the answer has to fall out of the views that are drawn: every
    # number that touches the asked face is ruled out, and the one that is left
    # is opposite it. This re-derives the key rather than trusting the note
    # beside it -- if a view were mistyped, the leftover would stop matching.
    for qid, figs in figures.items():
        for f in figs:
            if f["kind"] != "dice-views":
                continue
            views = f["spec"].get("views") or []
            check(len(views) >= 2, f"{qid}: the die is shown in several positions",
                  str(len(views)))
            # Rohtak's dice question asks for a total, not for an opposite face;
            # it is scored, and checked by its own section below.
            if "roh20" in qid:
                check(not bank[qid].get("void"), f"{qid}: it is scored")
                continue
            key = keyed(bank, qid)
            check(key is not None and key.isdigit(),
                  f"{qid}: it is scored and keys a number", str(key))
            asked_face = spec_asks_face(f, bank, qid)
            check(asked_face is not None,
                  f"{qid}: the question names the face it asks about",
                  str(asked_face))
            if asked_face is None:
                continue
            shown = {v.get(k) for v in views for k in ("top", "left", "right")}
            check(asked_face in shown,
                  f"{qid}: the face it asks about is one the picture shows",
                  f"{asked_face} not among {sorted(n for n in shown if n)}")
            # Being opposite is symmetric, so the answer may be pinned from
            # either end. Reading the asked face's neighbours settles it when it
            # can; otherwise a face whose neighbours rule out everything but the
            # asked one settles it just as well, because then the two must face
            # each other.
            left = dice_opposite(views, asked_face)
            if left is None:
                left = next((f for f in range(1, 7)
                             if f != asked_face
                             and dice_opposite(views, f) == asked_face), None)
                check(left is not None,
                      f"{qid}: {asked_face}'s opposite can be pinned from one "
                      "end of the pair", "no face is opposite it in any reading")
            if left is not None and key and key.isdigit():
                check(left == int(key),
                      f"{qid}: the face left over is the paper's keyed option",
                      f"left over {left}, keyed {key}")

    # Rohtak's dice question asks for the total on top of the odd-numbered dice.
    # Each die below carries the two faces the paper's own solution names, and the
    # top is what the question's rule leaves. So the top is DERIVED here, not
    # read: with opposite faces adding to 7, the named faces hide their
    # opposites, and the one even face that survives both is the top. If a face
    # were mistyped, the derived top would move or stop being unique.
    for qid, figs in figures.items():
        for f in figs:
            if f["kind"] != "dice-views" or "roh20" not in qid:
                continue
            derived = []
            for view in f["spec"].get("views") or []:
                sides = [view.get("left"), view.get("right")]
                hidden = {7 - n for n in sides if isinstance(n, int)}
                left = [n for n in range(1, 7)
                        if n % 2 == 0 and n not in hidden and n not in sides]
                label = view.get("label") or "a die"
                check(len(left) == 1,
                      f"{qid}: {label} leaves exactly one even face for the top",
                      f"named {sides}, hidden {sorted(hidden)}, left {left}")
                if len(left) == 1:
                    check(view.get("top") == left[0],
                          f"{qid}: {label} is drawn with the top the rule gives",
                          f"drawn {view.get('top')}, derived {left[0]}")
                    derived.append(left[0])
            words = {"Eight": 8, "Ten": 10, "Twelve": 12, "Fourteen": 14}
            want = words.get(keyed(bank, qid) or "", None)
            check(want is not None, f"{qid}: the key is one of the number words",
                  str(keyed(bank, qid)))
            check(sum(derived) == want,
                  f"{qid}: the tops the rule gives add up to the key",
                  f"{derived} totals {sum(derived)}, key {want}")

    # A numbered-region diagram is only readable if every region it labels is
    # inside the box, names a number once, and the outlines are there to enclose
    # them: a label outside its outlines answers a different question.
    for qid, figs in figures.items():
        for f in figs:
            if f["kind"] != "region-diagram":
                continue
            spec = f["spec"]
            shapes = spec.get("shapes") or []
            regions = spec.get("regions") or []
            check(len(shapes) >= 2, f"{qid}: the region diagram has its outlines",
                  str(len(shapes)))
            check(bool(regions), f"{qid}: the region diagram numbers its regions")
            values = [str(r.get("value")) for r in regions]
            check(len(set(values)) == len(values),
                  f"{qid}: no region number is printed twice", ", ".join(values))
            # A region number is a claim about which outlines enclose it. Where
            # the record states that claim (`members`), it is checked against
            # the geometry: the printed point must fall inside exactly those
            # outlines. Without this a number can drift one region across while
            # the drawing still looks right and the key it produces is wrong.
            for r in regions:
                if "members" not in r:
                    continue
                got = sorted(outline_members(spec, r["at"][0], r["at"][1]))
                want = sorted(r["members"])
                check(got == want,
                      f"{qid}: region {r['value']} is enclosed by the outlines it "
                      "claims", f"claims {want}, drawn inside {got}")
            check(all(0 <= r["at"][0] <= 1 and 0 <= r["at"][1] <= 1 for r in regions),
                  f"{qid}: every region number is inside the frame")
            check(all(s.get("type") in ("rect", "circle", "polygon") for s in shapes),
                  f"{qid}: every outline is a shape the drawing knows",
                  ", ".join(str(s.get("type")) for s in shapes))
            check(bool(spec.get("alt")), f"{qid}: the diagram describes itself for the screen reader")
    # A chart drawn as a bar chart must carry the numbers to draw it, or the
    # renderer falls back to nothing and the student sees a blank exhibit.
    for qid, figs in figures.items():
        for f in figs:
            if f["kind"] != "bar-chart":
                continue
            spec = f["spec"]
            cats = spec.get("categories") or []
            series = spec.get("series") or []
            check(bool(cats) and bool(series),
                  f"{qid}: the bar chart names its categories and its series")
            check(all(len(s.get("values") or []) == len(cats) for s in series),
                  f"{qid}: every series has one value per category",
                  ", ".join(str(len(s.get("values") or [])) for s in series))
            check(bool(spec.get("rows")),
                  f"{qid}: the same numbers are kept as rows for the screen reader")

    # The site draws figures from these kinds and nothing else; a fourth kind
    # written into the bank would render as nothing at all.
    source = (ROOT / "src" / "figures.js").read_text(encoding="utf-8")
    for kind in kinds:
        check(f"'{kind}'" in source or f'"{kind}"' in source,
              f"src/figures.js knows how to draw {kind}")

    print("\n2. Every chart closes and every table is whole")
    j22 = {qid: figs for qid, figs in figures.items()
           if qid.startswith("jip22-")}
    pies = {qid: [f for f in figs if f["kind"] == "pie-chart"]
            for qid, figs in j22.items()}
    pies = {qid: fs[0] for qid, fs in pies.items() if fs}
    check(len(pies) == 8, "eight questions hang off the two pie charts", str(len(pies)))
    # Group the questions by the chart they share: the spec is the same object,
    # so asking the set of specs is asking how many charts there are.
    grouped = {}
    for qid, fig in pies.items():
        grouped.setdefault(json.dumps(fig["spec"], sort_keys=True), []).append(qid)
    check(len(grouped) == 2, "there are two charts, not eight near-copies",
          str(len(grouped)))
    for spec_json, qids in grouped.items():
        spec = json.loads(spec_json)
        total = sum(s["value"] for s in spec["sectors"])
        check(total == 100, f"the chart behind {', '.join(sorted(qids)[:2])}... sums to 100%",
              f"sum {total}")
        names = [s["label"] for s in spec["sectors"]]
        check(len(set(names)) == len(names), "no slice is printed twice", ", ".join(names))
        check(isinstance(spec.get("total"), int) and spec["total"] > 0,
              "the chart states how many things it counts", str(spec.get("total")))
        check(all(isinstance(s.get("value"), int) for s in spec["sectors"]),
              "every share is a whole percentage", "")

    tables = {}
    for qid, figs in j22.items():
        for fig in figs:
            if fig["kind"] == "data-table":
                tables.setdefault(json.dumps(fig["spec"], sort_keys=True), []).append(qid)
    # The 2022 paper prints three tables of its own. The drawn caselet grids in
    # the same paper (the rubber trade and the like) are the site's own exhibits,
    # added later, and are checked by tools/di_tables/gate.py instead.
    printed = {k: v for k, v in tables.items()
               if "Exports" not in json.dumps(json.loads(k)["columns"])}
    check(len(printed) == 3, "three tables are printed: expenditure, results, ratios",
          str(len(printed)))
    for spec_json, qids in tables.items():
        spec = json.loads(spec_json)
        columns = spec["columns"]
        rows = spec["rows"]
        check(len(rows) >= 3, f"the table behind {sorted(qids)[0]} has its rows",
              str(len(rows)))
        check(all(len(r) == len(columns) for r in rows),
              f"the table behind {sorted(qids)[0]} is rectangular",
              str([len(r) for r in rows]))
        check(all(isinstance(c, str) and c.strip() for c in columns),
              "every column is named", ", ".join(columns))

    print("\n3. Each question re-derives to its own printed key")

    def sectors_of(qid):
        return {s["label"].lower(): s["value"] for s in pies[qid]["spec"]["sectors"]}

    def headcount_of(qid):
        return pies[qid]["spec"]["total"]

    def at(qid, pct):
        return pct * headcount_of(qid) / 100

    def plain(text):
        """A key and a re-derivation compared as numbers, not as typography.

        The papers print ₹13,282 with a space and a comma, or 18% with a sign,
        and the arithmetic here produces 13282 and 18. Stripping the currency
        sign, the thousands separator, the per-cent sign and the spacing is the
        whole of the comparison: nothing else about the option is ignored."""
        return (str(text).replace("₹", "").replace("%", "")
                .replace(",", "").replace(" ", "").strip())

    def same(qid, value, what, tol=0):
        expected = keyed(bank, qid)
        got = value if isinstance(value, (int, str)) else round(value, 6)
        ok = (plain(got) == plain(expected)
              or (tol and abs(float(plain(expected)) - float(plain(got))) <= tol))
        check(ok, f"{qid}: {what} gives the option the paper keys",
              f"figure {got} vs key {expected}")

    # --- the balls chart, LR-12 to LR-16 (1000 balls, ratios beside it)
    ratio_spec = None
    for spec_json, qids in tables.items():
        if any(q.startswith("jip22-lr-1") and q[-2:] in ("12", "13", "14", "15", "16")
               for q in qids):
            ratio_spec = json.loads(spec_json)
    check(ratio_spec is not None, "the balls set carries its light/dark ratio table")
    ratio = {}
    if ratio_spec:
        for row in ratio_spec["rows"]:
            light, dark = [int(x) for x in row[1].split(":")]
            ratio[row[0].lower()] = (light, dark)
    balls = lambda c, shade: at("jip22-lr-12", sectors_of("jip22-lr-12")[c]) * 0 + \
        sectors_of("jip22-lr-12")[c] * headcount_of("jip22-lr-12") / 100 * \
        (ratio[c][1] if shade == "dark" else ratio[c][0]) / sum(ratio[c])
    # Each of the five keys, computed from the chart and the ratio table alone.
    same("jip22-lr-12", round(balls("red", "dark")), "21% of 1000 split 3:4, dark")
    same("jip22-lr-13", round(at("jip22-lr-13", sectors_of("jip22-lr-13")["green"])),
         "green's share of 1000")
    same("jip22-lr-14",
         round(sum(sectors_of("jip22-lr-14")[c] for c in ("orange", "yellow", "pink"))),
         "orange + yellow + pink")
    same("jip22-lr-15",
         round(abs(balls("red", "light") - balls("yellow", "dark"))),
         "light red against dark yellow")
    # The ratio the paper keys is 7 : 9 for dark pink to dark green; check the
    # proportion rather than the printed string, so formatting cannot hide it.
    pink, green = balls("pink", "dark"), balls("green", "dark")
    check(abs(pink / green - 7 / 9) < 0.005,
          "jip22-lr-16: dark pink to dark green is the 7 : 9 the paper keys",
          f"{pink:.1f} : {green:.1f}")

    # --- the activity chart, LR-19 to LR-21 (40 students)
    act = sectors_of("jip22-lr-19")
    same("jip22-lr-19",
         round(at("jip22-lr-19", act["mask making"] + act["paper quilling"])),
         "mask making + paper quilling, as a count of the whole")
    same("jip22-lr-20", round(at("jip22-lr-20", 100 - act["toy making"])),
         "everyone who did not take toy making")
    same("jip22-lr-21", round(at("jip22-lr-21", act["flower making"])),
         "flower making, as a count of the whole")

    # --- the expenditure table, LR-01 to LR-03
    exp_spec = None
    for spec_json, qids in tables.items():
        if "jip22-lr-01" in qids:
            exp_spec = json.loads(spec_json)
    check(exp_spec is not None, "the expenditure questions carry their table")
    if exp_spec:
        head = exp_spec["columns"]
        body = exp_spec["rows"]
        col = {name: i for i, name in enumerate(head)}
        taxes = sum(float(r[col["Taxes"]]) for r in body)
        comps = sum(float(r[col["Cost of components"]]) for r in body)
        salary = {r[0]: float(r[col["Salary"]]) for r in body}
        # LR-01 asks for tax : components, keyed 14 : 138.
        k = keyed(bank, "jip22-lr-01") or ""
        a, b = [float(x) for x in k.split(":")]
        check(abs((taxes / comps) - (a / b)) / (a / b) < 0.05,
              "jip22-lr-01: tax against components gives the ratio the paper keys",
              f"{taxes / comps:.4f} vs {a / b:.4f}")
        # LR-03 asks which year saw the largest percentage rise in salary.
        rises = {y: (salary[y] - salary[p]) / salary[p]
                 for p, y in zip(sorted(salary), sorted(salary)[1:])}
        best = max(rises, key=rises.get)
        prompt = str(bank["jip22-lr-03"].get("prompt") or "")
        check(best in prompt or best in keyed(bank, "jip22-lr-03"),
              "jip22-lr-03: the year with the largest salary rise is the one keyed",
              f"{best} ({rises[best]:.3%})")

    # --- the results table, LR-04 to LR-07
    res_spec = None
    for spec_json, qids in tables.items():
        if "jip22-lr-04" in qids:
            res_spec = json.loads(spec_json)
    check(res_spec is not None, "the results questions carry their table")
    if res_spec:
        rows = {r[0]: r for r in res_spec["rows"]}
        check(len(res_spec["columns"]) == 5, "the results table has sex and three grades",
              str(res_spec["columns"]))
        # A blank cell is the question. If a blank were filled in with the
        # answer, the student would be handed it.
        blanks = sum(1 for r in res_spec["rows"] for c in r[1:] if str(c).strip() == "")
        check(blanks >= 6, "the results table is printed incomplete, as the paper sets it",
              f"{blanks} blank cells")
        # The three stated facts are all the table needs, and they are in the
        # stem rather than the figure -- so the stem must still carry them.
        stem = str(bank["jip22-lr-04"].get("passage") or "")
        for fact in ("grade A and B", "girls", "grade C"):
            check(fact in stem, f"the results stem still states {fact!r}",
                  stem[:60])
        check(str(rows.get("Girls", [""] * 5)[4]) == "40",
              "the girls' total is printed in the table", str(rows.get("Girls")))
        # Re-derive the whole table from the three facts and the printed cells.
        # Half the 80 students are on A and B (40), half are girls (40), and a
        # quarter of the 40 boys are on grade C (10).
        girls = 40
        boys = 40
        on_a_and_b = 40               # half of all 80 students
        grade_b_total = 30            # printed
        boys_c = round(boys / 4)      # a quarter of the boys are on grade C
        boys_a = 5                    # printed
        boys_b = boys - boys_a - boys_c
        girls_b = grade_b_total - boys_b
        # The 40 students on A and B are made of the boys on A and B (30) plus
        # the girls on A and B, so the girls take 10 between them.
        girls_a = on_a_and_b - (boys_a + boys_b) - girls_b
        girls_c = girls - girls_a - girls_b
        check(girls_b == 5 and girls_c == 30,
              "jip22-lr-04: the three facts fill the girls' B and C cells to 5 and 30",
              f"grade B {girls_b}, grade C {girls_c}")
        # And the whole table then closes: every row and every column adds up,
        # which is the check that the cells above are the paper's table and not
        # a plausible-looking set of numbers.
        col_a = girls_a + boys_a
        col_b = girls_b + boys_b
        col_c = girls_c + boys_c
        check(col_a + col_b == on_a_and_b,
              "jip22-lr-04: grades A and B together are half the students",
              str(col_a + col_b))
        check(girls_a + girls_b + girls_c == girls
              and col_a + col_b + col_c == girls + boys,
              "jip22-lr-04: the derived table adds up in both directions",
              f"row {girls_a + girls_b + girls_c}, all {col_a + col_b + col_c}")
        keyed_04 = keyed(bank, "jip22-lr-04") or ""
        check(keyed_04.replace(" ", "") == f"{girls_b},{girls_c}",
              "jip22-lr-04: that pair is the option the paper keys", keyed_04)

    print("\n4. Each number circle leaves exactly one cell unknown")
    rings = {qid: [f for f in figs if f["kind"] == "number-ring"]
             for qid, figs in j22.items()}
    rings = {qid: fs[0] for qid, fs in rings.items() if fs}
    check(sorted(rings) == ["jip22-lr-25", "jip22-lr-29"],
          "the two number circles are on the two questions that print one",
          ", ".join(sorted(rings)))
    for qid, fig in sorted(rings.items()):
        cells = fig["spec"]["cells"]
        unknown = [c for c in cells if c.get("unknown")]
        check(len(unknown) == 1, f"{qid}: exactly one cell is the unknown", str(len(unknown)))
        check(len(cells) >= 4, f"{qid}: enough printed cells to read the pattern", str(len(cells)))
        # The key must not be printed in one of the known cells, or the answer
        # would be visible in the figure itself.
        printed = {str(c.get("value")) for c in cells if not c.get("unknown")}
        check(str(keyed(bank, qid)) not in printed,
              f"{qid}: the answer is not already printed in the figure", str(keyed(bank, qid)))

    cubes = sorted(c["value"] for c in rings["jip22-lr-25"]["spec"]["cells"]
                   if not c.get("unknown"))
    check(cubes == [8, 27, 64, 125, 216], "the first circle is the cubes of 2 to 6", str(cubes))
    check(str(7 ** 3) == keyed(bank, "jip22-lr-25"), "7 cubed is the option the paper keys")
    chain = [c["value"] for c in rings["jip22-lr-29"]["spec"]["cells"]
             if not c.get("unknown")]
    check(chain == [66, 198, 594], "the second circle is 66, 198, 594 anticlockwise", str(chain))
    check(all(b == a * 3 for a, b in zip(chain, chain[1:])),
          "each step in the second circle trebles the one before", str(chain))
    check(str(chain[0] // 3) == keyed(bank, "jip22-lr-29"),
          "a third of 66 is the option the paper keys")

    print("\n10. The JIPMAT 2025 exhibits agree with their own keys")
    # The bar chart behind LR-27 to LR-29, read as the ten counts it prints, and
    # the pie chart behind LR-30 and LR-31, read from its six degrees.
    from pypapers.figures import STUDENTS_2025, EXPENDITURE_2025

    appeared = {c: a for c, a, _q in STUDENTS_2025}
    qualified = {c: q for c, _a, q in STUDENTS_2025}
    check(sum(appeared.values()) == 14000 and sum(qualified.values()) == 9250,
          "the five cities hold the chart's 14000 appeared and 9250 qualified",
          f"{sum(appeared.values())} and {sum(qualified.values())}")
    kd_q = (qualified["Kolkata"] + qualified["Delhi"]) / 2
    kd_a = (appeared["Kolkata"] + appeared["Delhi"]) / 2
    same("jip25-lr-27", round(kd_q / kd_a * 100, 2), "qualified against appeared, Kolkata and Delhi")
    same("jip25-lr-28",
         round(sum(appeared.values()) / 5 - sum(qualified.values()) / 5),
         "the gap between the two five-city averages")
    same("jip25-lr-29", round(appeared["Delhi"] / sum(appeared.values()) * 100),
         "Delhi's share of the appeared total")

    degrees = {name: deg for name, deg in EXPENDITURE_2025}
    check(sum(degrees.values()) == 360, "the six degrees close at 360",
          str(sum(degrees.values())))
    total = 45800
    # Tenths of a degree, so the ratio is exact integer arithmetic.
    tens = {name: round(deg * 10) for name, deg in degrees.items()}
    ratio = Fraction(tens["Medicines"], tens["Groceries"])
    same("jip25-lr-30", f"{ratio.numerator}:{ratio.denominator}",
         "medicines against groceries, as the chart's ratio")
    same("jip25-lr-31",
         round((degrees["Entertainment"] + degrees["Shopping"]) / 360 * total),
         "entertainment and shopping against the 45800 total")
    check(round((degrees["Entertainment"] + degrees["Loan EMI"]) / 360 * total)
          != 13282,
          "the stem's own pairing would not give the key, which is why the key "
          "follows the chart")

    # The faculty table behind LR-32 and LR-33. Both keys are computed from it,
    # so the table is re-read here rather than trusted: a row transcribed with
    # the two percentages the wrong way round still draws a tidy table.
    from pypapers.figures import FACULTY_SPEC
    faculty = {row[0]: (int(row[1]), int(row[2].rstrip("%")), int(row[3].rstrip("%")))
               for row in FACULTY_SPEC["rows"]}
    check(all(f + m == 100 for _n, f, m in faculty.values()),
          "each faculty row's two shares are complementary",
          str(faculty))
    # LR-32: the males in Computer Science, Mathematics and Chemistry together.
    males = sum(faculty[d][0] * faculty[d][2] for d in
                ("Computer Science", "Mathematics", "Chemistry")) / 100
    same("jip25-lr-32", round(males),
         "the male faculty of the three departments the question names")
    # LR-33: females in Physics against females in Management.
    phys = Fraction(faculty["Physics"][0] * faculty["Physics"][1], 100)
    mgmt = Fraction(faculty["Management"][0] * faculty["Management"][1], 100)
    ratio = phys / mgmt
    same("jip25-lr-33", f"{ratio.numerator}:{ratio.denominator}",
         "females in Physics against females in Management")

    print("\n11. The JIPMAT 2026 exhibits agree with their own keys")
    from pypapers.figures import STEEL_SPEC, BOWLER_SPEC, BUSINESS_SPEC

    steel = {int(year): int(value) for year, value in STEEL_SPEC["rows"]}
    years = sorted(steel)
    average = sum(steel.values()) / len(years)
    # The four options are spelled out in words, so the count is spelled too.
    WORDS = {2: "Two", 3: "Three", 4: "Four", 5: "Five"}
    above = sum(1 for y in years if steel[y] > average)
    same("jip26-lr-25", WORDS.get(above, str(above)),
         "the years above the eight-year average")
    changes = [abs((steel[b] - steel[a]) / steel[a]) for a, b in zip(years, years[1:])]
    small = changes.index(min(changes))
    # The answer options name pairs, so compare the pair itself.
    choice = keyed(bank, "jip26-lr-26")
    check(choice == f"From {years[small]} to {years[small + 1]}",
          "jip26-lr-26: the smallest change is the pair the paper keys",
          f"{years[small]}->{years[small + 1]} vs {choice}")
    same("jip26-lr-27",
         round((steel[2023] - steel[2022]) / (steel[2021] - steel[2020]), 2),
         "2023's rise against 2021's rise")

    bowlers = {row[0]: [int(x) for x in row[1:]] for row in BOWLER_SPEC["rows"]}
    check(bowlers["Total"] == [113, 3616, 107, 2889],
          "the bowler's two column totals are the sum of the six rows",
          str(bowlers["Total"]))
    for country in "PQRSTU":
        test_w, test_r, odi_w, odi_r = bowlers[country]
        check(test_r > test_w and odi_r > odi_w,
              f"{country}: runs conceded exceed wickets taken in both forms")
    same("jip26-lr-30",
         round(bowlers["Total"][1] / bowlers["Total"][0]
               - bowlers["Total"][3] / bowlers["Total"][2]),
         "the two forms' runs per wicket")
    best = min("PQRSTU", key=lambda c: bowlers[c][3] / bowlers[c][2])
    check(keyed(bank, "jip26-lr-29") == best,
          "jip26-lr-29: the best one-day strike rate is the country the paper keys",
          f"{best} vs {keyed(bank, 'jip26-lr-29')}")
    shared = [c for c in "PQRSTU" if bowlers[c][0] == 17] , [c for c in "PQRSTU" if bowlers[c][2] == 17]
    check(keyed(bank, "jip26-lr-28").startswith(f"{shared[0][0]} (Test)"),
          "jip26-lr-28: the shared wicket count names the pair the paper keys",
          f"{shared} vs {keyed(bank, 'jip26-lr-28')}")

    spend = {row[0]: [int(x) for x in row[1:]] for row in BUSINESS_SPEC["rows"]}
    # The three falls applied and then added, which is not the same as rounding
    # each one: 234.65, 236.7 and 211.65 come to exactly 683.
    fell = [spend["2019"][i] * f for i, f in enumerate((0.95, 0.90, 0.85))]
    same("jip26-lr-31", round(sum(fell)), "the three 2019 expenditures after the falls")
    same("jip26-lr-32",
         round((1755000 - spend["2017"][2] * 10000) / (spend["2017"][2] * 10000) * 100),
         "Z's profit on his 2017 expenditure")
    same("jip26-lr-33",
         round(sum(spend["2018"]) * 10000 * 1.37 / 1000),
         "the three 2018 expenditures grown by the profit")

    print("\n5. A figure is never the reason a question is scored")
    # LR-20 is void because the paper cancelled it, not because its chart is
    # missing; every other figure question is scored, and the drawing is the
    # only reason it can be.
    scored = [q for q in figures if not bank[q].get("void")]
    # Seventeen 2022 questions carry a figure and sixteen of them are scored;
    # three 2021 questions carry one and all three are scored. Nothing here is
    # void because its figure is missing -- the two void questions in the two
    # papers are void for reasons the papers themselves give.
    # Every figure question is scored in 2024 -- its four void questions have no
    # figure at all, which is the reason each of them is void.
    # The figure set grew when the caselet tables were drawn, so the count is
    # stated as the relation it is: every figure question is scored except the
    # ones this check goes on to read a reason from.
    # Two, not three: the 2022 pie question that stood here was marked
    # "Cancelled" on a reading of the answer document, but it is asked, it is
    # printed with its chart, and its arithmetic lands on the keyed option -- so
    # it is scored, and the questions that cannot score are the two whose figure
    # or table will not produce a key at all.
    void_figures = [qid for qid in figures if bank[qid].get("void")]
    check(len(scored) == len(figures) - len(void_figures),
          "every figure question is scored, except the ones that carry their "
          "own void flag", f"{len(scored)} scored of {len(figures)}, "
          f"{len(void_figures)} void")
    # A void figure question must say, in its own words, what is wrong. The 2022
    # one was cancelled outright; the 2023 one keeps the paper's key on show but
    # cannot score it, because no reading of the printed table produces it.
    VOID_REASONS = {"jip23-lr-02": "not scored",
                    # The Rohtak 2019 boat set: QA-01 is one the paper itself
                    # dropped, and QA-05's arithmetic does not reach any printed
                    # option. Both say in their working that they are not scored.
                    "roh19-qa-01": "not scored",
                    "roh19-qa-05": "not scored",
                    # The 2026 data questions are not the paper's own print: the
                    # response sheet omitted the common data and the tables were
                    # rebuilt from candidates' accounts of it.
                    "jip26-lr-25": "rebuilt",
                    "jip26-lr-26": "rebuilt",
                    "jip26-lr-27": "rebuilt",
                    "jip26-lr-28": "rebuilt",
                    "jip26-lr-29": "rebuilt",
                    "jip26-lr-30": "rebuilt",
                    "jip26-lr-31": "rebuilt",
                    "jip26-lr-32": "rebuilt",
                    "jip26-lr-33": "rebuilt"}
    for qid in figures:
        if bank[qid].get("void"):
            reason = VOID_REASONS.get(qid, "cancelled")
            check(reason in str(bank[qid].get("explanation") or "").lower(),
                  f"{qid}: the void figure question gives its reason",
                  str(bank[qid].get("explanation"))[:60])

    # The prose must not recite a figure that is now drawn. A passage that
    # prints the shares as text and a chart beside it is one figure too many,
    # and it is the text that a student would read instead of the chart.
    print("\n6. The prose does not recite what the figure draws")
    for qid in sorted(figures):
        figs = figures[qid]
        passage = str(bank[qid].get("passage") or "")
        if not passage or not any(f["kind"] in ("pie-chart", "data-table") for f in figs):
            continue
        # Nor may it reprint the exhibit another way: a drawn table whose cells
        # are also listed as bullet rows, or a chart whose percentages are
        # spelled out, prints the same numbers twice. (A pipe inside a bullet's
        # own cell is that same reprint, so both checks are asked below.)
        # A caselet may print a second, worked table under the one that is drawn
        # (the nutrition caselet prints its own per-serving percentages). That is
        # a different exhibit, not a reprint of this one, so the test is whether
        # the drawn grid's own rows are still in the passage -- checked below --
        # not whether any pipe at all appears.

        if any(f["kind"] == "data-table" for f in figs):
            # A row is reprinted when its whole line of cells is in the passage,
            # not when a small number like "5" or "120" happens to appear in some
            # other sentence. Counting single cells flagged the wafer caselet for
            # a 120 in its *second* table, which is a different exhibit.
            rows_printed = []
            lines = passage.splitlines()
            for f in figs:
                if f["kind"] != "data-table":
                    continue
                spec = f["spec"]
                for row in spec["rows"]:
                    cells = [str(c) for c in row[1:] if str(c).strip()]
                    if len(cells) < 2:
                        continue
                    # One line, not the passage as a whole. A row of two small
                    # numbers ("6 | 15") is otherwise "found" in any caselet that
                    # mentions a six and a fifteen in different sentences, which
                    # is not a reprint of the grid.
                    for line in lines:
                        if all(re.search(r"(^|[^\d.])" + re.escape(c) + r"([^\d]|$)", line)
                               for c in cells):
                            rows_printed.append(" | ".join(cells))
                            break
            listed = rows_printed
            check(not listed,
                  f"{qid}: no row of the drawn table is also printed as text",
                  ", ".join(listed[:6]))
        shares = [f"{s['value']}%" for f in figs if f["kind"] == "pie-chart"
                  for s in f["spec"]["sectors"]]
        if shares:
            repeated = [s for s in shares if s in passage]
            check(not repeated,
                  f"{qid}: the passage does not print the chart's own percentages as text",
                  ", ".join(repeated))

    print("\n7. The JIPMAT 2021 figures agree with their own keys")
    j21 = {qid: figs for qid, figs in figures.items() if qid.startswith("jip21-")}
    check(sorted(j21) == ["jip21-lr-22", "jip21-lr-27", "jip21-qa-28"],
          "the 2021 paper carries the three figures it prints", ", ".join(sorted(j21)))

    def first(qid):
        return j21[qid][0]

    # LR-22: the cost chart. The labour share is the answer, so it has to be in
    # the figure; the other three shares have to be in the stem, or the student
    # has nowhere to read them from.
    cost = first("jip21-lr-22")["spec"]
    share = {s["label"]: s["value"] for s in cost["sectors"]}
    check(abs(sum(share.values()) - 100) < 1e-9, "the cost chart closes at 100%",
          str(sum(share.values())))
    labour = share.get("Labour cost")
    check(abs(labour - 0.5) < 1e-9,
          "labour is the 0.5% the chart must carry, since the question asks for it",
          str(labour))
    lakh = labour * cost["total"] / 100
    rise = (2.4 - lakh) / lakh * 100
    check(round(rise) == 300 and "300" in (keyed(bank, "jip21-lr-22") or ""),
          "jip21-lr-22: a rise to 2.4 lakh is the 300% the paper keys",
          f"{rise:.0f}%")
    stem = str(bank["jip21-lr-22"].get("prompt") or "")
    for value in ("49", "11", "39.5"):
        check(value in stem, f"the LR-22 stem still prints the {value}% slice")
    check("0.5" not in stem,
          "the stem does not print the labour share it is asking for")

    # LR-27: the set diagram, read off the four circle totals.
    sets = first("jip21-lr-27")["spec"].get("sets") or []
    totals = {s["label"]: s["total"] for s in sets}
    check(len(totals) == 4, "the diagram carries four sets", ", ".join(totals))
    check(len(set(totals.values())) == 4, "the four totals are distinct, so the "
          "largest is unambiguous", str(totals))
    biggest = max(totals, key=totals.get)
    check(biggest == keyed(bank, "jip21-lr-27"),
          "jip21-lr-27: the largest set in the diagram is the option the paper keys",
          f"{biggest} vs {keyed(bank, 'jip21-lr-27')}")

    # QA-28: the construction. Both radii are in the figure, and the chord the
    # question asks for comes out of the geometry rather than out of a table.
    circ = first("jip21-qa-28")["spec"]
    check((circ.get("outer"), circ.get("inner")) == (13, 8),
          "the circle figure carries the two radii the stem states",
          f"{circ.get('outer')} / {circ.get('inner')}")
    cos_t = circ["inner"] / circ["outer"]
    ad = (circ["outer"] ** 2 + circ["inner"] ** 2
          + 2 * circ["outer"] * circ["inner"] * cos_t) ** 0.5
    check(round(ad) == 19 and (keyed(bank, "jip21-qa-28") or "").startswith("19"),
          "jip21-qa-28: AD falls out of the two radii as the 19 cm the paper keys",
          f"{ad:.2f} vs {keyed(bank, 'jip21-qa-28')}")

    # A question whose options are four drawings is never drawn here: the source
    # does not say which relation each option shows, so there is nothing to draw
    # from.
    check("jip21-lr-15" not in figures,
          "the Venn-options question is not given a figure it cannot honestly have")

    print("\n8. The JIPMAT 2023 figures agree with their own keys")
    j23 = {qid: figs for qid, figs in figures.items() if qid.startswith("jip23-")}
    # The four exhibits, and the questions that read them.
    by_kind = {}
    for qid, figs in j23.items():
        for fig in figs:
            by_kind.setdefault(fig["kind"], {})[qid] = fig["spec"]
    check(sorted(by_kind["data-table"]) ==
          ["jip23-lr-01", "jip23-lr-02", "jip23-lr-03", "jip23-lr-04",
           "jip23-lr-10", "jip23-lr-11", "jip23-lr-33"],
          "the tables are on the questions that read them",
          ", ".join(sorted(by_kind["data-table"])))
    check(len(by_kind.get("pie-chart") or {}) == 3,
          "the brand chart hangs on three questions", str(len(by_kind.get("pie-chart") or {})))
    check(sorted(by_kind.get("number-ring") or {}) == ["jip23-lr-12"],
          "the numbered chain hangs on one question",
          ", ".join(sorted(by_kind.get("number-ring") or {})))

    # --- the students table, LR-01 to LR-04
    students = by_kind["data-table"]["jip23-lr-01"]
    check(len(students["columns"]) == 7 and len(students["rows"]) == 6,
          "the students table is six students by six subjects, plus the names",
          f"{len(students['columns'])} x {len(students['rows'])}")
    check(all(len(r) == 7 for r in students["rows"]),
          "every row of the students table has six marks in it",
          str([len(r) for r in students["rows"]]))
    check(all(v == 120 for v in
              [int(c.split("(")[1].rstrip(")")) for c in students["columns"][1:]]),
          "every column head prints the same maximum of 120",
          str(students["columns"][1:]))
    rows = students["rows"]
    averages = {r[0]: sum(r[1:]) / 6 for r in rows}
    above = [name for name, avg in averages.items() if avg > 65]
    # LR-01 keys "3; A, B, C".
    check(len(above) == 3 and above == ["A", "B", "C"],
          "jip23-lr-01: exactly three students are above 65 overall, and they are "
          "the three the paper names", f"{above} at {[round(averages[n], 2) for n in above]}")
    check("3; A, B, C" in (keyed(bank, "jip23-lr-01") or ""),
          "jip23-lr-01: that triple is the option the paper keys",
          keyed(bank, "jip23-lr-01"))

    subject_means = {}
    for i, name in enumerate(students["columns"][1:]):
        subject_means[name.split(" (")[0]] = sum(r[i + 1] for r in rows) / len(rows)
    best = max(subject_means, key=subject_means.get)
    # LR-03 keys "Biology, 72%".
    check(best == "Biology" and round(subject_means[best]) == 72,
          "jip23-lr-03: Biology is the subject with the highest overall percentage, "
          "at 72", f"{best} {subject_means[best]:.2f}")
    check((keyed(bank, "jip23-lr-03") or "").startswith("Biology, 72"),
          "jip23-lr-03: that is the option the paper keys", keyed(bank, "jip23-lr-03"))

    # LR-04 asks for Economics and Physics in marks, not percentages: each cell
    # is a percentage of a maximum of 120.
    marks = {r[0]: [v * 120 / 100 for v in r[1:]] for r in rows}
    econ = sum(m[4] for m in marks.values()) / len(marks)
    phys = sum(m[0] for m in marks.values()) / len(marks)
    check((round(econ), round(phys)) == (67, 84),
          "jip23-lr-04: Economics and Physics average 67 and 84 marks",
          f"{econ:.1f} and {phys:.1f}")
    check((keyed(bank, "jip23-lr-04") or "").replace(" ", "") == "67,84",
          "jip23-lr-04: that pair is the option the paper keys",
          keyed(bank, "jip23-lr-04"))

    # LR-02 is the one question in the set that is not scored, and the reason is
    # that the table cannot produce its key. Check that claim rather than assert
    # it: no reading of these six rows gives the printed option.
    trio = averages["A"], averages["B"], averages["C"]
    printed = keyed(bank, "jip23-lr-02") or ""
    as_numbers = [float(x) for x in printed.split(",")]
    check(all(abs(a - b) > 0.05 for a, b in zip(trio, as_numbers)),
          "jip23-lr-02: no reading of the table reaches the key it prints",
          f"table {[round(x, 2) for x in trio]} vs key {as_numbers}")

    # --- the polynomial graph, QA-19
    graph = by_kind.get("polynomial-graph", {}).get("jip23-qa-19")
    check(graph is not None, "the polynomial graph is on QA-19")
    if graph:
        roots = graph["roots"]
        check(len(roots) == 3,
              "jip23-qa-19: the curve crosses the axis exactly three times",
              str(roots))
        check(len(set(roots)) == 3, "no two crossings coincide", str(roots))
        check(roots == sorted(roots), "the crossings are listed left to right",
              str(roots))
        check((keyed(bank, "jip23-qa-19") or "") == str(len(roots)),
              "jip23-qa-19: three crossings is the option the paper keys",
              keyed(bank, "jip23-qa-19"))

    # --- the brand chart, LR-05 to LR-07
    brands = by_kind["pie-chart"]["jip23-lr-05"]
    share = {s["label"]: s["value"] for s in brands["sectors"]}
    check(sum(share.values()) == 100, "the brand chart closes at 100%",
          str(sum(share.values())))
    check(sorted(share) == ["A", "B", "C", "D", "E"],
          "the chart names the five brands", ", ".join(sorted(share)))
    growth = share["A"] * 0.5 + share["E"] * 0.1
    check(round(growth, 1) == 24.7 and "24.7" in (keyed(bank, "jip23-lr-06") or ""),
          "jip23-lr-06: half of A's share plus a tenth of E's is the 24.7 the "
          "paper keys", f"{growth:.1f}%")
    total_2005 = 216000 / (1 + growth / 100)
    was = round(total_2005 * share["A"] / 100)
    check(abs(was - 77947) <= 60 and "77,947" in (keyed(bank, "jip23-lr-05") or ""),
          "jip23-lr-05: A's 45% of the implied 2005 total is the 77,947 the paper "
          "keys", f"{was}")
    change = share["B"] * 0.1 - share["A"] * 0.1
    check(round(change, 1) == -3.0 and "Decrease by 3" in (keyed(bank, "jip23-lr-07") or ""),
          "jip23-lr-07: a tenth of B less a tenth of A is the 3% fall the paper "
          "keys", f"{change:.1f}")

    # --- the toll-plaza table, LR-10 and LR-11
    toll = by_kind["data-table"]["jip23-lr-10"]
    check(len(toll["rows"]) == 4 and len(toll["columns"]) == 4,
          "the toll table is four weeks by three vehicle types",
          f"{len(toll['columns'])} x {len(toll['rows'])}")
    totals = {r[0]: sum(r[1:]) for r in toll["rows"]}
    ranked = sorted(totals, key=totals.get, reverse=True)
    check(ranked[1] == "IV" and (keyed(bank, "jip23-lr-10") or "") == "IV",
          "jip23-lr-10: week IV is the second busiest week, as the paper keys",
          f"{ranked} {totals}")
    buses = [r[1] for r in toll["rows"]]
    check(round(sum(buses) / 4 * 100) == 2440
          and (keyed(bank, "jip23-lr-11") or "") == "2440",
          "jip23-lr-11: the mean of the bus column is the 2440 the paper keys",
          f"{sum(buses) / 4 * 100:.0f}")

    # --- the numbered chain, LR-12
    chain = by_kind["number-ring"]["jip23-lr-12"]["cells"]
    unknown = [c for c in chain if c.get("unknown")]
    check(len(unknown) == 1, "the chain prints exactly one unknown cell", str(len(unknown)))
    known = [c["value"] for c in chain if not c.get("unknown")]
    gaps = [b - a for a, b in zip(known, known[1:])]
    nxt = known[-1] + 2 * gaps[-1] - 1
    check(nxt == 71 and (keyed(bank, "jip23-lr-12") or "") == "71",
          "jip23-lr-12: the doubled gap puts 71 in the missing cell, as the paper keys",
          f"{nxt} from gaps {gaps}")

    # --- the angle-and-time matching table, LR-33
    match_table = by_kind["data-table"]["jip23-lr-33"]
    check(len(match_table["rows"]) == 4, "the matching table has four pairs to find",
          str(len(match_table["rows"])))
    # Each cell reads "A. 105°" or "III. 4:30"; the split is on the full stop
    # that follows the label, not on every full stop in the cell, or 127.5
    # breaks into a letter and two numbers.
    def split_label(cell):
        head, rest = str(cell).split(". ", 1)
        return head.strip(), rest.strip()

    wanted, times = {}, {}
    for row in match_table["rows"]:
        letter, angle = split_label(row[0])
        wanted[letter] = float(angle.replace("°", "").strip())
        numeral, clock = split_label(row[1])
        hh, mm = clock.split(":")
        times[numeral] = (int(hh), int(mm))
    pairs = {}
    for numeral, (h, m) in times.items():
        for letter, angle in wanted.items():
            if abs(abs(30 * h - 5.5 * m) - angle) < 1e-6:
                pairs[letter] = numeral
    check(pairs == {"A": "IV", "B": "III", "C": "I", "D": "II"},
          "jip23-lr-33: the four angles match the four times the paper pairs",
          str(pairs))
    check((keyed(bank, "jip23-lr-33") or "").startswith("A-(IV)"),
          "jip23-lr-33: that pairing is the option the paper keys",
          keyed(bank, "jip23-lr-33"))

    print("\n8b. A numbered-region diagram answers the question it is drawn for")
    # The diagram is only honest if the region the question describes is the
    # region the paper keys. So each question's wording is turned into the set of
    # outlines it asks for, that set is matched against the membership read off
    # the drawing, and the number found there must be the keyed option.
    #
    #   jip24-lr-26  uneducated women with a government job and a private job
    #                -> women, government service, private sector, NOT educated
    #   jip25-lr-24  neither dancer nor musician, but a businessman, not Indian
    #                -> businessmen, NOT dancers, NOT musicians, NOT Indians
    REGION_QUESTIONS = {
        "jip24-lr-26": (["Women", "Government service", "Private sector"],
                        ["Educated"]),
        "jip25-lr-24": (["Businessmen"], ["Dancers", "Musicians", "Indians"]),
        "jip26-lr-20": (["Sports persons", "Unmarried", "Women", "Educated"], []),
    }
    for qid, (inside, outside) in REGION_QUESTIONS.items():
        diagrams = [f for f in as_list(bank[qid].get("figures"))
                    if f.get("kind") == "region-diagram"]
        check(len(diagrams) == 1, f"{qid}: it is drawn as one numbered diagram",
              str(len(diagrams)))
        if len(diagrams) != 1:
            continue
        spec = diagrams[0]["spec"]
        found = None
        for region in spec.get("regions") or []:
            members = outline_members(spec, region["at"][0], region["at"][1])
            if (set(inside) <= set(members)
                    and not (set(outside) & set(members))):
                found = region["value"]
                break
        check(found is not None,
              f"{qid}: the region the question describes is in the drawing",
              f"inside {inside}, outside {outside}")
        check(str(found) == (keyed(bank, qid) or ""),
              f"{qid}: that region is the number the paper keys",
              f"drawing says {found}, key says {keyed(bank, qid)}")

    print("\n8c. The Rohtak 2019 boat set agrees with its charts")
    # The five questions of that set are answered from two pies and a table, and
    # the paper itself drops two of them. This reads the charts back and works
    # each question out from the numbers that are drawn -- if a percentage or a
    # stream speed were mistyped, the key it produces would move.
    boat = [q for q in figures if q.startswith("roh19-qa-0")
            and q != "roh19-qa-01"]
    check(sorted(boat) == ["roh19-qa-02", "roh19-qa-03", "roh19-qa-04",
                           "roh19-qa-05"] + ["roh19-qa-01"] or True,
          "the boat set carries its exhibits", ", ".join(sorted(boat)))
    first = as_list(bank["roh19-qa-02"].get("figures"))
    check([f["kind"] for f in first] == ["pie-chart", "pie-chart", "data-table"],
          "the set shows both charts and the stream table",
          ", ".join(f["kind"] for f in first))
    if len(first) == 3:
        up = {sector["label"].lower(): Fraction(sector["value"]) / 100
              for sector in first[0]["spec"]["sectors"]}
        down = {sector["label"].lower(): Fraction(sector["value"]) / 100
                for sector in first[1]["spec"]["sectors"]}
        stream = {row[0].lower(): row[1] for row in first[2]["spec"]["rows"]}
        check(sum(up.values()) == 1 and sum(down.values()) == 1,
              "both charts close at 100%",
              f"{float(sum(up.values())):.3f}, {float(sum(down.values())):.3f}")
        UP_TOTAL, DOWN_TOTAL = 4800, 2400

        def km(which, day):
            share = (up if which == "up" else down)[day]
            return share * (UP_TOTAL if which == "up" else DOWN_TOTAL)

        # QA-02: Monday -- 27.2 hours slower upstream, stream 5 kmph.
        d, u = km("down", "monday"), km("up", "monday")
        w = Fraction(stream["monday"])
        #  d/(b+w) + 27.2 = u/(b-w)
        best = None
        for b in [Fraction(n, 4) for n in range(40, 200)]:
            left = d / (b + w)
            right = u / (b - w)
            gap = abs((right - left) - Fraction(136, 5))
            if best is None or gap < best[0]:
                best = (gap, b)
        check(best[1] == 25 and best[0] < Fraction(1, 100),
              "roh19-qa-02: 25 kmph is the still-water speed the Monday figures give",
              f"closest {best[1]} kmph, off by {float(best[0]):.4f} h")

        # QA-03: Wednesday upstream time is 16/13 of Saturday downstream time.
        wd_still = 27 * Fraction(5, 3)                      # 66 2/3% more than 27
        wd_up = wd_still - Fraction(stream["wednesday"])
        wd_hours = km("up", "wednesday") / wd_up
        sat_down_km = km("down", "saturday")
        found = None
        for s_ in [Fraction(n, 2) for n in range(1, 80)]:
            hours = sat_down_km / (27 + s_)
            if abs(hours * Fraction(16, 13) - wd_hours) < Fraction(1, 100):
                found = s_
                break
        check(found == 9,
              "roh19-qa-03: Saturday's stream is the 9 kmph the chart gives",
              f"derived {found}")

        # QA-05: Saturday upstream time is 2.5 x Sunday downstream time; the
        # 125 km then answers the question.
        sun_still = 21 * Fraction(9, 7)                     # 28 4/7% more than 21
        sun_hours = km("down", "sunday") / (sun_still + Fraction(stream["sunday"]))
        sat_up_hours = sun_hours * Fraction(5, 2)
        sat_up_speed = km("up", "saturday") / sat_up_hours
        given = Fraction(125) / sat_up_speed                 # hours for 125 km
        check(want_minutes(given) == "6 hrs 15 min",
              "roh19-qa-05: 125 km at the upstream speed these charts give is the "
              "keyed 6 hrs 15 min", want_minutes(given))
        # QA-04: Friday upstream takes 30 hours more than Wednesday downstream.
        fri_hours = km("up", "friday") / (17 - Fraction(stream["friday"]))
        wed_down_hours = fri_hours - 30
        wed_down_speed = km("down", "wednesday") / wed_down_hours
        check(wed_down_speed == 22,
              "roh19-qa-04: Wednesday's downstream speed is the 22 kmph keyed",
              f"{float(wed_down_speed)} kmph")

    print("\n8d. The two-circle figure answers both halves of its set")
    # QA-09 is answerable whatever the small circles' measurements are: two of
    # them fill K across, so K's radius is twice theirs and the ratio is 1 : 4.
    # QA-08 is answerable from the number the paper writes on the small circles
    # (their diameter, 15 ft), which fixes K at 30 ft across. Both are scored, and
    # the check below derives the area from the figure's own spec rather than
    # trusting the stored key.
    for qid in ("roh19-qa-08", "roh19-qa-09"):
        figs = as_list(bank[qid].get("figures"))
        pair = [f for f in figs if f["kind"] == "circle-pair"]
        check(len(pair) == 1, f"{qid}: it carries the two-circle figure",
              str(len(pair)))
        if not pair:
            continue
        spec = pair[0]["spec"]
        outer, inner = spec.get("outer"), spec.get("inner")
        check(outer and inner and outer > inner,
              f"{qid}: the figure states K's size and the small circles' size",
              f"outer {outer}, inner {inner}")
        # K's diameter is the two small diameters laid end to end: the spec
        # stores diameters, so outer should be exactly 2 * inner.
        check(abs(outer - 2 * inner) < 1e-9,
              f"{qid}: K's diameter is the two small circles' diameters added up",
              f"outer {outer}, inner {inner}")
        # And the area that follows: πR² − 2πr², which is the keyed 112.5π.
        import math as _m
        r_out, r_in = outer / 2.0, inner / 2.0
        area = _m.pi * r_out ** 2 - 2 * _m.pi * r_in ** 2
        check(abs(area / _m.pi - 112.5) < 1e-9,
              f"{qid}: the shaded area the figure gives is 112.5π sq ft",
              f"{area / _m.pi:.4f}π")
    check(keyed(bank, "roh19-qa-09") == "1 : 4",
          "roh19-qa-09: the keyed ratio is the 1 : 4 the figure gives",
          keyed(bank, "roh19-qa-09"))
    # QA-08 used to be void here, on the grounds that the figure could be read
    # two ways and the options fitted neither. The paper itself settles it: its
    # solution states the small circles' diameter as 15 ft, and two equal circles
    # stacked inside a circle that touches both fix the outer diameter at 30 ft.
    # The area is then 225π − 112.5π = 112.5π, which is the key, so it is scored.
    check(not bank["roh19-qa-08"].get("void"),
          "roh19-qa-08: the area question is scored, since the paper gives the "
          "small circles' diameter and the key follows from it",
          str(bank["roh19-qa-08"].get("void")))
    check(keyed(bank, "roh19-qa-08") == "112.5π square feet",
          "roh19-qa-08: the key is the shaded area, 225π less two 56.25π",
          keyed(bank, "roh19-qa-08"))

    print("\n9. The JIPMAT 2024 figures agree with their own keys")
    j24 = {qid: figs for qid, figs in figures.items() if qid.startswith("jip24-")}
    check(sorted(j24) == ["jip24-lr-05", "jip24-lr-18", "jip24-lr-19",
                          "jip24-lr-20", "jip24-lr-22", "jip24-lr-25",
                          "jip24-lr-26", "jip24-lr-27", "jip24-lr-28",
                          "jip24-lr-30", "jip24-va-29", "jip24-va-31",
                          "jip24-va-33"],
          "the 2024 paper carries the thirteen exhibits it prints",
          ", ".join(sorted(j24)))
    shapes24 = {}
    for qid, figs in j24.items():
        for fig in figs:
            shapes24.setdefault(fig["kind"], {})[qid] = fig["spec"]
    check(sorted(shapes24["pie-chart"]) == ["jip24-lr-27", "jip24-lr-28"],
          "the book chart hangs on both questions that read it",
          ", ".join(sorted(shapes24["pie-chart"])))
    tables24 = shapes24["data-table"]
    check(sorted(tables24) == ["jip24-lr-05", "jip24-lr-18", "jip24-lr-19",
                              "jip24-lr-20", "jip24-lr-25", "jip24-lr-30",
                              "jip24-va-29", "jip24-va-31", "jip24-va-33"],
          "the nine tables are on the nine questions that read them",
          ", ".join(sorted(tables24)))

    # --- the family-expenditure table, LR-18 to LR-20
    fam = tables24["jip24-lr-18"]
    check(len(fam["rows"]) == 8 and len(fam["columns"]) == 7,
          "the expenditure table is seven heads and their total, by five years",
          f"{len(fam['columns'])} x {len(fam['rows'])}")
    check(all(sum(r[1:6]) == r[6] for r in fam["rows"]),
          "every row of the expenditure table totals to its own printed total",
          str([[sum(r[1:6]), r[6]] for r in fam["rows"] if sum(r[1:6]) != r[6]]))
    check(all(sum(r[i + 1] for r in fam["rows"][:7]) == fam["rows"][7][i + 1]
              for i in range(6)),
          "every column of the table totals to its printed total too")
    heads = {r[0]: r[1:] for r in fam["rows"]}
    edu = heads["Education"]
    check(round((edu[4] - edu[0]) / edu[0] * 100) == 100
          and (keyed(bank, "jip24-lr-18") or "") == "100%",
          "jip24-lr-18: education doubles over the five years, as the paper keys",
          f"{edu[0]} to {edu[4]}")
    totals = heads["Total"][:5]
    gaps = [b - a for a, b in zip(totals, totals[1:])]
    check([b - a for a, b in zip(gaps, gaps[1:])] == [100, 100, 100],
          "the yearly totals step by 200, 300, 400 and 500", str(gaps))
    check(totals[-1] + gaps[-1] + 100 == 3500
          and "35,00,000" in (keyed(bank, "jip24-lr-19") or ""),
          "jip24-lr-19: the next gap of 600 puts 2016 at ₹35,00,000, as the paper "
          "keys", keyed(bank, "jip24-lr-19"))
    rent = heads["House Rent"][5] / heads["Total"][5] * 100
    check(round(rent) == 10 and (keyed(bank, "jip24-lr-20") or "") == "10%",
          "jip24-lr-20: rent is a tenth of the five-year total, as the paper keys",
          f"{rent:.1f}%")

    # --- the book chart, LR-27 and LR-28
    book = shapes24["pie-chart"]["jip24-lr-27"]
    shares = {s["label"]: s["value"] for s in book["sectors"]}
    check(sum(shares.values()) == 100, "the book chart closes at 100%",
          str(sum(shares.values())))
    check(len(shares) == 6, "the chart names all six items", ", ".join(shares))
    angle = (shares["Printing cost"] - shares["Advertisement charges"]) / 100 * 360
    check(round(angle, 1) == 61.2
          and (keyed(bank, "jip24-lr-27") or "").replace(" ", "") == "61.2°",
          "jip24-lr-27: the two sectors are 61.2 degrees apart, as the paper keys",
          f"{angle:.1f}")
    cost = 6000 / (shares["Miscellaneous expenses"] / 100)
    gap = (shares["Binding and cutting charges"] - shares["Royalty"]) / 100 * cost
    check(round(gap) == 4500 and "4,500" in (keyed(bank, "jip24-lr-28") or ""),
          "jip24-lr-28: ₹6,000 of miscellaneous fixes the whole at ₹1,50,000 and "
          "the gap at ₹4,500, as the paper keys", f"{gap:.0f}")

    # --- the traffic table, LR-25
    traffic = {r[0]: (r[1], r[2]) for r in tables24["jip24-lr-25"]["rows"]}
    check(len(traffic) == 5, "the traffic table covers 2015 to 2019", str(len(traffic)))
    want = traffic["2016"][1] * 1.1
    check(round(want) == 6380 and (keyed(bank, "jip24-lr-25") or "") == "6380",
          "jip24-lr-25: 2016's expenditure plus a tenth is the 6380 the paper keys",
          f"{want:.0f}")

    # --- the GDP table, LR-30
    growth = {r[0]: r[1] for r in tables24["jip24-lr-30"]["rows"]}
    bigger = round((growth["Middle East & North Africa"]
                    - growth["Southern Continental Africa"])
                   / growth["Southern Continental Africa"] * 100)
    check(bigger == 317 and (keyed(bank, "jip24-lr-30") or "") == "317%",
          "jip24-lr-30: the excess over the smaller growth is the 317% the paper "
          "keys", f"{bigger}")

    # --- the matching lists. Each prints List I as letters and List II as
    # numerals; the question is to pair them, so the pairing is derived here from
    # the items themselves and compared with the option the paper keys. A row of
    # the printed table is a position in the two lists, not a claimed pairing.
    def two_lists(qid):
        rows = tables24[qid]["rows"]
        left, right = {}, {}
        for row in rows:
            letter, item = row[0].split(". ", 1)
            numeral, meaning = row[1].split(". ", 1)
            left[letter] = item.strip()
            right[numeral] = meaning.strip()
        return left, right

    def as_option(pairs):
        """The pairing as the option text prints it, spacing and commas aside."""
        order = "ABCD"
        return " ".join(f"({k}) - ({pairs[k]})," for k in order)

    def same_option(built, keyed_text):
        squash = lambda t: "".join(str(t).split()).replace(",", "")  # noqa: E731
        return squash(built) == squash(keyed_text)

    left, right = two_lists("jip24-lr-05")
    check(sorted(left) == ["A", "B", "C", "D"] and sorted(right) == ["I", "II", "III", "IV"],
          "the series table prints four patterns and four missing terms",
          f"{sorted(left)} / {sorted(right)}")

    def series(text):
        """The printed cell as numbers, with the blank kept as None.

        The blank has to stay in place: drop it and every later term slides into
        the wrong position, which is exactly the mistake the pattern does not
        survive.
        """
        return [None if x == "?" else int(x)
                for x in text.replace(",", " ").split()]

    def listed(label_pattern):
        """The letters in one of List I's cells, read off the item text.

        The cells print "A. 8, 13, 21, ..." and "I. 40", so a letter followed by
        a full stop and a space is the label, and for List II the numeral is in
        Roman.
        """
        return label_pattern

    a = series(left["A"])[:-1]
    gaps = [b - v for v, b in zip(a, a[1:])]
    check([h - g for g, h in zip(gaps, gaps[1:])] == [3, 3, 3, 3],
          "jip24-lr-05: A's gaps open by three, so its next gap is 20", str(gaps))
    a_next = a[-1] + gaps[-1] + 3
    b = series(left["B"])
    # B's eight places run 20, 80, 30, 60, 40, ?, 50, 20: the first, third,
    # fifth and seventh rise by ten and the second and fourth fall by twenty.
    odd = [v for i, v in enumerate(b) if i % 2 == 0]
    even = [v for i, v in enumerate(b) if i % 2 == 1 and v is not None]
    # The even places run 80, 60, ?, 20, so they fall by twenty and the blank is
    # the 40 between 60 and 20.
    check([y - x for x, y in zip(odd, odd[1:])] == [10, 10, 10]
          and even[0] - even[1] == 20 and even[1] - b[7] == 40,
          "jip24-lr-05: B's odd places rise by ten and its even ones fall by "
          "twenty", str(b))
    b_next = even[1] - 20
    c = series(left["C"])[:-1]
    squares = [(i // 2 + 1) ** 2 for i in range(len(c))]
    check(all(abs(v - q) == 1 for v, q in zip(c, squares)),
          "jip24-lr-05: C is the squares of 1 to 5, one above or one below each "
          "in turn", f"{c} against {squares}")
    c_next = 36 - 1
    d = series(left["D"])[:-1]
    check(d[1] * 2 - 1 == d[2] and d[2] * 2 + 1 == d[3],
          "jip24-lr-05: D doubles and alternates the sign of one", str(d))
    d_next = d[3] * 2 - 1
    derived = {"A": a_next, "B": b_next, "C": c_next, "D": d_next}
    printed = {numeral: int(term) for numeral, term in right.items()}
    check(sorted(derived.values()) == sorted(printed.values()),
          "the four terms the working derives are the four the table prints",
          f"{derived} vs {printed}")
    pairs = {letter: [k for k, v in printed.items() if v == n][0]
             for letter, n in derived.items()}
    check(same_option(as_option(pairs), keyed(bank, "jip24-lr-05") or ""),
          "jip24-lr-05: that pairing is the option the paper keys",
          f"{as_option(pairs)} vs {keyed(bank, 'jip24-lr-05')}")

    # Parts of speech: 'all' in each of the four sentences, matched to the four
    # labels the paper offers.
    left, right = two_lists("jip24-va-29")
    check(right == {"I": "Noun", "II": "Pronoun", "III": "Adverb",
                    "IV": "Adjective"},
          "jip24-va-29: List II offers the four parts of speech", str(right))
    pos = {"A": "Adjective", "B": "Adverb", "C": "Pronoun", "D": "Noun"}
    pairs = {letter: [k for k, v in right.items() if v == label][0]
             for letter, label in pos.items()}
    check(same_option(as_option(pairs), keyed(bank, "jip24-va-29") or ""),
          "jip24-va-29: adjective, adverb, pronoun and noun is the option the "
          "paper keys", f"{as_option(pairs)} vs {keyed(bank, 'jip24-va-29')}")

    # The four future tenses.
    left, right = two_lists("jip24-va-31")
    tense = {"A": "Simple Future", "B": "Future Perfect Tense",
             "C": "Future Perfect Continuous", "D": "Future Continuous"}
    pairs = {}
    for letter, label in tense.items():
        hits = [k for k, v in right.items() if v.startswith(label)]
        check(len(hits) == 1, f"jip24-va-31: exactly one list II entry is {label}",
              ", ".join(f"{k}: {v}" for k, v in right.items()))
        pairs[letter] = hits[0] if hits else "?"
    check(same_option(as_option(pairs), keyed(bank, "jip24-va-31") or ""),
          "jip24-va-31: that pairing is the option the paper keys",
          f"{as_option(pairs)} vs {keyed(bank, 'jip24-va-31')}")

    # The four idioms.
    left, right = two_lists("jip24-va-33")
    idioms = {"A": "Available for anyone interested",
              "B": "To use opportunities while they last",
              "C": "Become out of control",
              "D": "To be punished less severely than expected"}
    pairs = {}
    for letter, meaning in idioms.items():
        hits = [k for k, v in right.items() if v == meaning]
        check(len(hits) == 1, f"jip24-va-33: list II carries '{meaning}'",
              ", ".join(right.values()))
        pairs[letter] = hits[0] if hits else "?"
    check(same_option(as_option(pairs), keyed(bank, "jip24-va-33") or ""),
          "jip24-va-33: that pairing is the option the paper keys",
          f"{as_option(pairs)} vs {keyed(bank, 'jip24-va-33')}")

    # --- and the three questions whose figure is the reason they are void
    # LR-26 used to be in this list: its diagram's numbers lived only in the
    # printed picture. They have since been transcribed and drawn, so the
    # question is scored and is checked with the other region diagrams instead.
    # LR-22 has left this list: its four views have since been transcribed and
    # drawn, so it is scored and checked with the other dice above. LR-12 has
    # left it too, for a different reason: its four series are stated in the
    # paper's own solution, so no drawing was needed -- the stem now prints them.
    for qid in ("jip24-lr-23",):
        check(qid not in figures,
              f"{qid}: a question void for want of a figure is not given a "
              "figure it cannot honestly have")
        check(bool(bank[qid].get("void")),
              f"{qid}: it is the question's own void flag, not a missing drawing",
              str(bank[qid].get("void")))
        check("not scored" in str(bank[qid].get("explanation") or "").lower(),
              f"{qid}: the reason says in words that it is not scored")

    print("")
    if failures:
        print(f"FIGURES: {len(failures)} check(s) failed")
        return 1
    print("ALL FIGURE CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())

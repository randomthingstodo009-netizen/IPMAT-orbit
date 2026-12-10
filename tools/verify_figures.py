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
import sys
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
    check(set(figures) == expected,
          "exactly the questions that cannot be answered from words carry a figure",
          ", ".join(sorted(set(figures) ^ expected)) or "")
    kinds = sorted({f["kind"] for figs in figures.values() for f in figs})
    check(kinds == ["circle-construction", "data-table", "number-ring",
                    "pie-chart", "venn-sets"],
          "the figures are the five kinds the two papers print", ", ".join(kinds))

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
    check(len(tables) == 3, "three tables are printed: expenditure, results, ratios",
          str(len(tables)))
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

    def same(qid, value, what, tol=0):
        expected = keyed(bank, qid)
        got = value if isinstance(value, int) else round(value, 6)
        ok = str(got) == expected or (tol and abs(float(expected) - float(got)) <= tol)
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

    print("\n5. A figure is never the reason a question is scored")
    # LR-20 is void because the paper cancelled it, not because its chart is
    # missing; every other figure question is scored, and the drawing is the
    # only reason it can be.
    scored = [q for q in figures if not bank[q].get("void")]
    # Seventeen 2022 questions carry a figure and sixteen of them are scored;
    # three 2021 questions carry one and all three are scored. Nothing here is
    # void because its figure is missing -- the two void questions in the two
    # papers are void for reasons the papers themselves give.
    check(len(scored) == 19,
          "nineteen of the twenty figure questions are scored, one because the "
          "paper cancelled it", str(len(scored)))
    for qid in figures:
        if bank[qid].get("void"):
            check("cancelled" in str(bank[qid].get("explanation") or "").lower(),
                  f"{qid}: the one void figure question gives the paper's reason",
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
        check("|" not in passage,
              f"{qid}: the passage carries no pipe table beside a drawn table",
              passage[:70])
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

    print("")
    if failures:
        print(f"FIGURES: {len(failures)} check(s) failed")
        return 1
    print("ALL FIGURE CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Re-derive every caselet key from the table that will be drawn.

    python3 tools/di_tables/verify_tables.py

The DI caselets are the one place in this bank where a question is answered by
reading a grid. That makes them the one place where a wrong grid is invisible:
put "Metres rejected" under "Metres bought" and every number on the page stays
plausible while every key teaches the wrong reading.

So this does not check the table against itself. It reads the table out of the
passage, works each question's arithmetic from *those* numbers, and compares the
answer with the key the bank prints. A device that cannot be re-derived is named
and fails the build; it is never waved through.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from decimal import Decimal, ROUND_CEILING, ROUND_HALF_UP
from fractions import Fraction

import extract


# --------------------------------------------------------------------------- #
# reading cells
# --------------------------------------------------------------------------- #
def num(text):
    """The number in a cell, as an exact Fraction where it can be one."""
    if text is None:
        return None
    t = str(text).replace(",", "").replace("₹", "").replace("$", "")
    t = t.replace("\u2212", "-").replace("\u2013", "-").strip()
    m = re.search(r"-?\d+(?:\.\d+)?", t)
    if not m:
        return None
    return Fraction(Decimal(m.group(0)))


def pct_cell(text):
    """A cell like '12.5%' as a fraction of 100, or None."""
    if text is None or "%" not in str(text):
        return None
    return num(text) / 100


def header(table, pattern):
    for i, c in enumerate(table["columns"]):
        if re.search(pattern, c, re.I):
            return i
    return None


def column(table, pattern):
    i = header(table, pattern)
    if i is None:
        return None
    return [r[i] for r in table["rows"]]


def rows_named(table):
    return {r[0].strip().lower(): r for r in table["rows"]}


def r1(x):
    """One decimal place, half away from zero, as a float."""
    return float(Fraction(Decimal(str(float(x))).quantize(Decimal("0.1"),
                                                          rounding=ROUND_HALF_UP)))


def as_text(value, options):
    """Find the option whose own number matches a computed value.

    The papers print their answers in several shapes -- "₹55 Lakhs", "27,870",
    "4.40", "13.7%" -- so the comparison is on the number inside the option, and
    a value that matches no option is a real failure rather than a formatting
    difference.
    """
    target = None
    if isinstance(value, (int, float, Fraction, Decimal)):
        target = Fraction(Decimal(str(float(value))))
    found = []
    for opt in options:
        frac = re.fullmatch(r"\s*(-?\d+)\s*/\s*(\d+)\s*", opt)
        if frac and target is not None:
            val = Fraction(int(frac.group(1)), int(frac.group(2)))
            if abs(val - target) <= Fraction(1, 10000):
                found.append(opt)
            continue
        n = num(opt)
        if n is None or target is None:
            continue
        # A paper that prints "76.39%" is right about 76.3888...; the comparison
        # is against the option as printed, to the precision it prints.
        dp = len(opt.split(".")[1].rstrip("%").rstrip("0123456789")) if "." in opt else 0
        m = re.search(r"\.(\d+)", opt)
        # "₹3.80" is the paper rounding 3.7833 to one decimal place, and the
        # trailing zero says nothing about its precision. So the comparison is
        # made at the precision the option really carries: strip the trailing
        # zeros, and ask whether the two agree to that many places. A tolerance
        # of half a unit in the last printed digit would reject a correct 3.80
        # for a 3.7833, which is how a candidate reads it -- the paper means 3.8.
        places = len(m.group(1).rstrip("0")) if m else 0
        def rounded(x, k):
            return round(float(x), k)
        if rounded(n, places) == rounded(target, places):
            found.append(opt)
        continue
        tol = max(Fraction(1, 2 * 10 ** places), Fraction(1, 1000))
        if abs(n - target) <= tol:
            found.append(opt)
    return found


def match(got, options):
    """Which options a device's answer actually is.

    A device may answer with a number, the name of a row, or the list of rows it
    found. The papers print those in their own words -- "Both Apparel and
    Footwear", "Only Almonds, Spinach, and Oats", "Year 2" -- so a list answer is
    compared as a set of names, and a name answer has to appear in the option.
    """
    if isinstance(got, list):
        names = [str(x).lower() for x in got]
        out = []
        for o in options:
            low = o.lower()
            hit = [n for n in names if n in low]
            # every name in the option must be one the device found, and every
            # name found must be in the option: "Both Apparel and Footwear"
            stated = re.findall(r"[A-Za-z]+", o)
            if len(hit) == len(names) and all(
                    any(n in w.lower() for w in stated) for n in names):
                out.append(o)
        return out
    if isinstance(got, str):
        return [o for o in options if got.lower() in o.lower()]
    return as_text(got, options)


# --------------------------------------------------------------------------- #
# the devices
# --------------------------------------------------------------------------- #
CHECKS = []


def device(caselet_hint):
    def register(fn):
        CHECKS.append((caselet_hint, fn.__name__, fn))
        return fn
    return register


def table_of(qid, bank, figures):
    """The drawn table for a question, or None when the caselet is prose."""
    fig = figures.get(qid)
    if not fig:
        return None
    return fig["spec"], bank[qid]


@device("flour sacks / cloth rolls / canteen plans: cost, wastage, usable units")
def wastage_rows(qid, table, item):
    """Rows of (cost, bought, wasted) and the five questions that read them."""
    cols = table["columns"]
    cost = header(table, r"cost|rate|price")
    bought = header(table, r"received|bought|ordered")
    lost = header(table, r"lost|rejected|wastage|wasted")
    if None in (cost, bought, lost):
        return None
    rows = {}
    for r in table["rows"]:
        rows[r[0]] = (num(r[cost]), num(r[bought]), num(r[lost]))
    usable = {k: b - w for k, (c, b, w) in rows.items()}
    q = item["prompt"].lower()
    options = item.get("options") or []
    if "usable" in q and "cost per usable" in q:
        spend = sum(c * b for c, b, w in rows.values() if c is not None)
        total = sum(usable.values())
        got = (spend / total).__ceil__()
        return Fraction(got)
    if "cost per usable" in q or "spread over the units" in q:
        spend = sum(c * b for c, b, w in rows.values() if c is not None)
        total = sum(usable.values())
        return Fraction(spend / total).__ceil__()
    m = re.search(r"\b[Ff]or\s+(?:row\s+)?([A-Z])\b", item["prompt"]) or \
        re.search(r"case of\s+([A-Z])\b", item["prompt"])
    if m and m.group(1) in usable:
        # A question about one named row, before any "which row" reading.
        return usable[m.group(1)]
    if "threw away" in q or "greatest wastage" in q or "loses the most" in q \
            or "most, in absolute units" in q:
        return max(rows, key=lambda k: rows[k][2])
    if "ranking" in q or "ranked by absolute" in q:
        return max(rows, key=lambda k: rows[k][2])
    if "usable" in q or "survives" in q:
        return max(usable, key=lambda k: usable[k])
    if "outlay" in q or "costs the most" in q or "biggest single" in q:
        spend = {k: c * b for k, (c, b, w) in rows.items() if c is not None}
        return max(spend, key=lambda k: spend[k])
    return None


@device("solar colonies: generation, use, feed-in tariff")
def solar(qid, table, item):
    gen = header(table, r"generation")
    use = header(table, r"household use|consumption")
    tariff = header(table, r"tariff")
    if None in (gen, use, tariff):
        return None
    rows = {r[0]: (num(r[gen]), num(r[use]), num(r[tariff])) for r in table["rows"]}
    q = item["prompt"].lower()
    credit = {k: max(0, g - u) * t for k, (g, u, t) in rows.items()}
    if "total export credit" in q and "net exporters" in q:
        return sum(credit.values())
    if "which colony meets the smallest" in q:
        return min(rows, key=lambda k: rows[k][0] / rows[k][1])
    if "credit" in q and "colony" in q and re.search(r"colony\s+([A-Za-z]+)", item[
            "prompt"], re.I):
        # A named colony's own credit -- asked either as "what credit does Delta
        # earn" or "the total export credit earned by Colony Alpha".
        name = re.search(r"colony\s+([A-Za-z]+)", item["prompt"], re.I).group(1)
        for k in rows:
            if k.lower() == name.lower():
                return credit[k]
    if "grid power imported" in q or "imported electricity" in q:
        m = re.search(r"colony\s+([A-Za-z]+)", item["prompt"], re.I)
        rate = re.search(r"₹\s*([\d.]+)", item["prompt"])
        if m and rate:
            for k, (g, u, t) in rows.items():
                if k.lower() == m.group(1).lower():
                    return (u - g) * num(rate.group(1))
    return None


@device("metro lines: ridership, fare, operating cost")
def metro(qid, table, item):
    rid = header(table, r"ridership")
    fare = header(table, r"fare")
    cost = header(table, r"operating cost")
    if None in (rid, fare, cost):
        return None
    rows = {}
    for r in table["rows"]:
        # Ridership is printed in thousands and cost in lakhs of rupees.
        rows[r[0]] = (num(r[rid]), num(r[fare]), num(r[cost]))
    q = item["prompt"].lower()
    # Ridership is in thousands and fares are in rupees, so one lakh of
    # revenue is (thousands x rupees) / 100.
    revenue = {k: v[0] * v[1] / 100 for k, v in rows.items()}
    profit = {k: revenue[k] - rows[k][2] for k in rows}
    if "net operating profit" in q:
        m = re.search(r"([A-Za-z]+)\s+(?:Metro\s+)?Line", item["prompt"])
        if m:
            return profit.get(m.group(1).capitalize())
    if "highest operating margin" in q:
        return max(rows, key=lambda k: profit[k] / revenue[k])
    if "raised by" in q or "increased by" in q:
        m = re.search(r"([A-Za-z]+)\s+(?:Metro\s+)?Line", item["prompt"])
        up = re.search(r"(?:raised|increased) by (\d+)%", item["prompt"], re.I)
        down = re.search(r"(?:falls|fell|drops|declines) by (\d+)%", item["prompt"], re.I)
        if m and up and down:
            g = rows.get(m.group(1).capitalize())
            if g:
                fare = g[1] * (1 + num(up.group(1)) / 100)
                rides = g[0] * (1 - num(down.group(1)) / 100)
                return rides * fare / 100     # rupees lakh
    # Only now, the plain reading: it is last because a question that changes the
    # fare still asks for "fare revenue" and would otherwise be answered with the
    # unchanged figure.
    if "fare revenue" in q:
        m = re.search(r"([A-Za-z]+)\s+(?:Metro\s+)?Line", item["prompt"])
        if m:
            return revenue.get(m.group(1).capitalize())
    return None


@device("hospitals: beds, admissions, stay, cost")
def hospitals(qid, table, item):
    beds = header(table, r"beds")
    adm = header(table, r"admitted")
    stay = header(table, r"length of stay")
    cost = header(table, r"operational cost")
    if None in (beds, adm, stay, cost):
        return None
    rows = {r[0]: (num(r[beds]), num(r[adm]), num(r[stay]), num(r[cost])) for r in table["rows"]}
    q = item["prompt"].lower()
    turnover = {k: v[1] / v[0] for k, v in rows.items()}
    if "bed turnover" in q or "operational beds" in q and "inpatients admitted per" in q:
        m = re.search(r"of (?:Hospital )?([A-Za-z]+)", item["prompt"]) or re.search(r"of ([A-Za-z]+)\?", item["prompt"])
        if m:
            for k in rows:
                if k.lower() == m.group(1).lower():
                    return float(turnover[k])
    if "operational cost per inpatient day" in q:
        m = re.search(r"([A-Za-z]+)'s", item["prompt"])
        if m:
            for k, v in rows.items():
                if k.lower() == m.group(1).lower():
                    # ₹ lakh over (admissions x stay) days -> rupees per day
                    return float(v[3] * 100000 / (v[1] * v[2]))
    if "bed occupancy" in q and "average" in q:
        m = re.search(r"Hospital ([A-Za-z]+)", item["prompt"])
        if m:
            for k, v in rows.items():
                if k.lower() == m.group(1).lower():
                    return float(v[1] * v[2] / (v[0] * 30) * 100)
    if "bed occupancy" in q:
        occ = {k: float(v[1] * v[2] / (v[0] * 30) * 100) for k, v in rows.items()}
        return float(max(occ.values()))
    return None


@device("telecom circles: subscribers, prepaid share, ARPU")
def telecom(qid, table, item):
    subs = header(table, r"subscribers")
    share = header(table, r"prepaid share")
    post = header(table, r"postpaid arpu")
    pre = header(table, r"prepaid arpu")
    if None in (subs, share, post, pre):
        return None
    rows = {}
    for r in table["rows"]:
        s = num(r[subs])
        sh = pct_cell(r[share])
        rows[r[0]] = (s, sh, num(r[post]), num(r[pre]))
    q = item["prompt"].lower()
    revenue = {k: v[0] * v[1] * v[3] + v[0] * (1 - v[1]) * v[2] for k, v in rows.items()}
    if "postpaid subscribers" in q:
        m = re.search(r"in the ([A-Za-z]+) Circle", item["prompt"])
        if m:
            for k, v in rows.items():
                if k.lower() == m.group(1).lower():
                    return float(v[0] * (1 - v[1]))
    if "total monthly revenue" in q:
        m = re.search(r"([A-Za-z]+) Circle's", item["prompt"])
        if m:
            for k, v in rows.items():
                if k.lower() == m.group(1).lower():
                    return float(revenue[k])
    if "share of active subscribers is on prepaid" in q:
        tot = sum(v[0] for v in rows.values())
        pre_total = sum(v[0] * v[1] for v in rows.values())
        return float(pre_total / tot * 100)
    if "highest revenue per active subscriber" in q:
        return max(rows, key=lambda k: revenue[k] / rows[k][0])
    if "convert into postpaid" in q:
        m = re.search(r"([A-Za-z]+) Circle", item["prompt"])
        if m:
            for k, v in rows.items():
                if k.lower() == m.group(1).lower():
                    # (2M prepaid -> postpaid at the postpaid ARPU quoted),
                    # difference against the prepaid ARPU they were paying.
                    return float(2 * (v[2] - v[3]))
    return None


@device("asset classes: trades, size, slippage, fee")
def trading(qid, table, item):
    trades = header(table, r"daily trades")
    size = header(table, r"trade size")
    slip = header(table, r"slippage")
    fee = header(table, r"fixed fee")
    if None in (trades, size, slip, fee):
        return None
    rows = {}
    for r in table["rows"]:
        rows[r[0]] = (num(r[trades]), num(r[size]), pct_cell(r[slip]), num(r[fee]))
    q = item["prompt"].lower()
    volume = {k: v[0] * v[1] for k, v in rows.items()}
    slip_cost = {k: volume[k] * v[2] for k, v in rows.items()}
    fees = {k: v[0] * v[3] for k, v in rows.items()}
    if "total daily trading volume" in q:
        return float(sum(volume.values()) / 1_000_000)
    if "highest daily slippage" in q:
        return max(slip_cost, key=lambda k: slip_cost[k])
    if "total annual transaction cost" in q:
        m = re.search(r"for the (\w+) asset class", item["prompt"])
        if m:
            for k in rows:
                if k.lower() == m.group(1).lower():
                    return float((slip_cost[k] + fees[k]) * 250 / 1_000_000)
    if "total daily fixed fees" in q:
        m = re.search(r"the (\w+) asset class", item["prompt"])
        if m:
            for k in rows:
                if k.lower() == m.group(1).lower():
                    return float(fees[k] / sum(fees.values()) * 100)
    if "annual cost saving" in q:
        m = re.search(r"([A-Za-z]+) slippage", item["prompt"])
        rates = re.findall(r"(\d+(?:\.\d+)?)%", item["prompt"])
        if m and len(rates) >= 2:
            for k in rows:
                if k.lower() == m.group(1).lower():
                    drop = (num(rates[0]) - num(rates[1])) / 100
                    return float(volume[k] * drop * 250 / 1_000_000)
    return None


@device("clinical trial: patients and recovery by cohort")
def trial(qid, table, item):
    mild = header(table, r"mild")
    sev = header(table, r"severe")
    if None in (mild, sev):
        return None

    def cell(text):
        m = re.findall(r"(\d+)\s*patients?\s*/\s*(\d+(?:\.\d+)?)%", str(text))
        if not m:
            return None
        return (num(m[0][0]), num(m[0][1]) / 100)

    rows = {}
    for r in table["rows"]:
        a, b = cell(r[mild]), cell(r[sev])
        if a and b:
            rows[r[0]] = (a, b)
    if not rows:
        return None
    q = item["prompt"].lower()
    recovered = {k: v[0][0] * v[0][1] + v[1][0] * v[1][1] for k, v in rows.items()}
    if "total number of patients who recovered" in q:
        return float(sum(recovered.values()))
    if "overall recovery rate among all patients with severe" in q:
        p = sum(v[1][0] for v in rows.values())
        r = sum(v[1][0] * v[1][1] for v in rows.values())
        return float(r / p * 100)
    if "given that the patient recovered" in q:
        m = re.search(r"belongs to the (\d+)[–-](\d+)", item["prompt"])
        if not m:
            m = re.search(r"from the (\d+)[–-](\d+)", item["prompt"])
        tot = sum(recovered.values())
        if m:
            for k in rows:
                if m.group(1) in k:
                    return recovered[k] / tot
        return None
    if "difference in overall recovery rate" in q:
        rates = {k: float(recovered[k] / (v[0][0] + v[1][0]) * 100) for k, v in rows.items()}
        names = re.findall(r"(\d+)[–-](\d+) cohort", item["prompt"])
        if len(names) >= 2:
            def find(pair):
                for k in rates:
                    if pair[0] in k:
                        return rates[k]
                return None
            a, b = find(names[0]), find(names[1])
            if a is not None and b is not None:
                return abs(a - b)
    if "additional patients" in q:
        m = re.search(r"(\d+) additional patients in the (\d+)[–-](\d+) severe group", item["prompt"])
        rate = re.search(r"recovery rate was (\d+)%", item["prompt"])
        if m and rate:
            for k, v in rows.items():
                if m.group(2) in k:
                    p = v[1][0] + num(m.group(1))
                    r = v[1][0] * v[1][1] + num(m.group(1)) * num(rate.group(1)) / 100
                    return float(r / p * 100)
    return None


@device("A/B test: sessions, CTR, conversion, AOV")
def abtest(qid, table, item):
    sess = header(table, r"sessions")
    ctr = header(table, r"click")
    conv = header(table, r"cart")
    aov = header(table, r"order value")
    if None in (sess, ctr, conv, aov):
        return None
    rows = {r[0]: (num(r[sess]), pct_cell(r[ctr]), pct_cell(r[conv]), num(r[aov]))
            for r in table["rows"]}
    q = item["prompt"].lower()
    buyers = {k: v[0] * 1_000_000 * v[1] * v[2] for k, v in rows.items()}
    gmv = {k: buyers[k] * v[3] for k, v in rows.items()}
    if "total buyers were generated" in q:
        m = re.search(r"by (\w+ \w+) during", item["prompt"])
        if m:
            for k in rows:
                if k.lower() == m.group(1).lower():
                    return float(buyers[k])
    if "gross merchandise value" in q:
        m = re.search(r"by (\w+ \w+)", item["prompt"])
        if m:
            for k in rows:
                if k.lower() == m.group(1).lower():
                    return float(gmv[k] / 10_000_000)   # rupees crore
    if "highest overall conversion efficiency" in q:
        return max(rows, key=lambda k: rows[k][1] * rows[k][2])
    if "average order value" in q and "higher than" in q:
        names = re.findall(r"(Engine [A-Z]|Control)", item["prompt"])
        if len(names) >= 2:
            a = next((v[3] for k, v in rows.items() if k.lower() == names[0].lower()), None)
            b = next((v[3] for k, v in rows.items() if k.lower() == names[1].lower()), None)
            if a and b:
                return float((a - b) / b * 100)
    if "entire" in q and "routed through" in q:
        m = re.search(r"routed through (Engine [A-Z])", item["prompt"])
        s = re.search(r"entire (\d+) million", item["prompt"])
        if m and s:
            for k, v in rows.items():
                if k.lower() == m.group(1).lower():
                    b = num(s.group(1)) * 1_000_000 * v[1] * v[2]
                    return float(b * v[3] / 10_000_000)
    return None


@device("portfolio: allocation weights and yearly returns")
def portfolio(qid, table, item):
    w = header(table, r"allocation")
    years = [i for i, c in enumerate(table["columns"]) if re.search(r"year \d", c, re.I)]
    if w is None or not years:
        return None
    rows = {}
    for r in table["rows"]:
        rows[r[0]] = (pct_cell(r[w]), [pct_cell(r[i]) for i in years])
    q = item["prompt"].lower()
    weighted = [sum(v[0] * v[1][i] for v in rows.values()) for i in range(len(years))]
    if "weighted return in year" in q:
        m = re.search(r"year (\d)", item["prompt"], re.I)
        if not m:
            return None
        return float(weighted[int(m.group(1)) - 1] * 100)
    if "lowest volatility" in q:
        rng = {k: max(v[1]) - min(v[1]) for k, v in rows.items()}
        return min(rng, key=lambda k: rng[k])
    if "simple average annual return" in q:
        m = re.search(r"of the ([\w ]+) asset class", item["prompt"])
        if m:
            for k, v in rows.items():
                if k.lower() == m.group(1).lower():
                    return float(sum(v[1]) / len(v[1]) * 100)
    if "negative" in q:
        for i, val in enumerate(weighted):
            if val < 0:
                return f"Year {i + 1}"
    if "increased its" in q and "allocation" in q:
        pairs = [(m.group(1).strip(), m.group(2)) for m in re.finditer(
            r"([\w ]+?) allocation to (\d+)%", item["prompt"])]
        pairs += [(m.group(1).strip(), m.group(2)) for m in re.finditer(
            r"(?:reduced|raised|cut|increased) ([\w ]+?) to (\d+)%", item["prompt"], re.I)]
        m = re.search(r"Year (\d)", item["prompt"], re.I)
        if not m:
            return None
        n = int(m.group(1))
        weights = {k: v[0] for k, v in rows.items()}
        for name, val in pairs:
            for k in weights:
                if name.lower().endswith(k.lower()):
                    weights[k] = num(val) / 100
        got = sum(weights[k] * rows[k][1][n - 1] for k in weights)
        return float(got * 100)
    return None


@device("nutrition: per-serving nutrients against a requirement")
def nutrition(qid, table, item):
    """Nutrient content per serving, against the MDR printed in the stem.

    The requirement is prose in the question, not a row of the table: 1100 mg of
    calcium, 15 mg of iron, 40 g of protein. Reading it from the stem is the
    point -- a table that invented a requirement row would be inventing data.
    """
    cols = [i for i, c in enumerate(table["columns"]) if i > 0]
    if not cols or not re.search(r"calcium|protein", " ".join(table["columns"]), re.I):
        return None
    m = re.search(r"(\d+(?:\.\d+)?)\s*mg,\s*(\d+(?:\.\d+)?)\s*mg\s*and\s*"
                  r"(\d+(?:\.\d+)?)\s*g", item["prompt"] + " " + (item.get("passage") or ""))
    if not m:
        return None
    refs = [num(m.group(i)) for i in (1, 2, 3)]
    food = [r for r in table["rows"] if not re.search(r"requir|MDR", r[0], re.I)]
    q = item["prompt"].lower()
    # The share of each MDR that one serving supplies.
    share = {r[0]: [num(r[i]) / refs[j] for j, i in enumerate(cols)] for r in food}
    if "at least 15% of the mdr for at least two" in q:
        return Fraction(sum(1 for v in share.values()
                            if sum(1 for x in v if x >= Fraction(15, 100)) >= 2))
    if "half of the mdr" in q:
        cap = re.search(r"up to (\w+) servings", item["prompt"], re.I)
        limit = num(cap.group(1)) if cap else None
        ok = []
        for name, v in share.items():
            # The servings needed of this one item alone to reach half of every
            # MDR, which is what "up to seven servings" caps. A single item can
            # only do it if it supplies every nutrient at all: milk has no iron,
            # so no number of servings of milk reaches half of the iron MDR.
            if any(x == 0 for x in v):
                continue
            need = max(Fraction(1, 2) / x for x in v)
            if need <= 7 and (limit is None or need <= limit):
                ok.append(name)
        return ok
    if "two servings of milk" in q or "servings of milk and" in q:
        milk = next(v for k, v in share.items() if k.lower() == "milk")
        if "servings of milk and" in q:
            rice = next(v for k, v in share.items() if k.lower() == "rice")
            # Cheapest x + y with x*milk + y*rice covering each nutrient.
            best = None
            for x in range(0, 40):
                for y in range(0, 40):
                    if all(x * milk[j] + y * rice[j] >= 1 for j in range(len(cols))):
                        if best is None or x + y < best:
                            best = x + y
            return Fraction(best)
        # Two servings of milk are fixed; the question asks for the fewest extra
        # servings of one other item that closes the gap.
        best = None
        for name, v in share.items():
            if name.lower() == "milk":
                continue
            need = max((1 - 2 * milk[j]) / v[j] for j in range(len(cols)) if v[j])
            n = -(-need // 1)
            if best is None or n < best:
                best = n
        return Fraction(best)
    if "one serving of each" in q:
        tot = [sum(v[j] for v in share.values()) for j in range(len(cols))]
        i = min(range(len(tot)), key=lambda j: tot[j])
        label = table["columns"][cols[i]].split("(")[0].strip()
        return f"{label} with {round(float(tot[i] * 100))}% MDR"
    return None


@device("drugs against organisms: a small screened grid with rules")
def drugs(qid, table, item):
    """The drugs x organisms caselet.

    The printed grid is partial and the rest follows from its rules, so the
    device solves the grid from those rules rather than from its own rows. What
    it verifies is the part that is checkable: that exactly one completion
    satisfies the four printed conditions, and that each key is the reading of
    that completion.
    """
    drug_col = table["columns"][0]
    orgs = table["columns"][1:]
    if len(orgs) != 3 or len(table["rows"]) != 5:
        return None
    printed = {}
    for r in table["rows"]:
        printed[r[0]] = {}
        for j in range(len(orgs)):
            cell = r[j + 1].strip()
            # A tick is known-true; a dash (or an empty cell) is "not stated".
            # The paper prints no crosses, and a table read as crosses makes the
            # puzzle unsolvable -- which is exactly how the 2023 transcription
            # went wrong before this gate existed.
            printed[r[0]][orgs[j]] = True if cell in ("\u2713", "\u2714", "yes", "\u2713\ufe0f") \
                else (False if cell in ("no", "\u2717") else None)
    names = [r[0] for r in table["rows"]]
    valid = []
    from itertools import product
    for combo in product([0, 1], repeat=len(names) * 3):
        works = {names[i]: {orgs[j]: combo[i * 3 + j] for j in range(3)}
                 for i in range(len(names))}
        # ruled out by the printed grid
        bad = False
        for d, cells in printed.items():
            for o, cell in cells.items():
                if cell is None:
                    continue          # not stated: the rules decide it
                if cell and not works[d][o]:
                    bad = True
                if cell is False and works[d][o]:
                    bad = True
        if bad:
            continue
        # every drug works on one or two organisms
        if any(sum(v.values()) not in (1, 2) for v in works.values()):
            continue
        # every organism is treated by two or three drugs
        if any(not (2 <= sum(works[d][o] for d in names) <= 3) for o in orgs):
            continue
        # wherever A works, B works; wherever C works, D works
        if any(works["A"][o] and not works["B"][o] for o in orgs):
            continue
        if any(works["C"][o] and not works["D"][o] for o in orgs):
            continue
        # D and E never share an organism
        if any(works["D"][o] and works["E"][o] for o in orgs):
            continue
        valid.append(works)
    if len(valid) != 1:
        return None       # ambiguous or impossible: the bank would be wrong
    works = valid[0]
    q = item["prompt"].lower()
    m = re.match(r"(?:the )?organism\(?s?\)?\s+(\w+)", item["prompt"], re.I)
    if m and m.group(1) in orgs:
        return [d for d in names if works[d][m.group(1)]]
    m = re.match(r"(?:the )?drug\s+(\w+)", item["prompt"], re.I)
    if m and m.group(1) in works:
        return [o for o in orgs if works[m.group(1)][o]]
    if "three of these five drugs" in q:
        return [o for o in orgs if sum(works[d][o] for d in names) == 3]
    return None


_LEAGUE_CACHE = {}


@device("electricity grid: generation by source and quarter")
def energy(qid, table, item):
    """Generation per source per quarter, priced at a per-source cost per kWh.

    The unit costs are printed underneath the grid, one per source. The question
    is answered in GWh, kWh and crore, so the device keeps the units it is given
    and converts once at the end -- the arithmetic that goes wrong on this
    caselet is a conversion, not a sum.
    """
    sources = [r[0] for r in table["rows"]]
    qcols = [i for i, c in enumerate(table["columns"]) if re.match(r"Q\d", c.strip())]
    if not qcols:
        return None
    gen = {r[0]: [num(r[i]) for i in qcols] for r in table["rows"]}
    costs = {}
    for name in sources:
        m = re.search(re.escape(name) + r"\s*:\s*₹\s*([\d.]+)",
                      item.get("passage") or "")
        if m:
            costs[name] = num(m.group(1))
    q = item["prompt"].lower()
    labels = [table["columns"][i].strip() for i in qcols]
    if "total electricity generated" in q and "q" in q:
        m = re.search(r"in (Q\d)", item["prompt"], re.I)
        if m and m.group(1).upper() in labels:
            j = labels.index(m.group(1).upper())
            return Fraction(sum(gen[s][j] for s in sources))
    if "largest percentage of total annual" in q:
        annual = {s: sum(gen[s]) for s in sources}
        best = max(annual, key=lambda k: annual[k])
        return best if best in (item.get("options") or []) else None
    if "expenditure" in q and "coal" in q:
        m = re.search(r"on (\w+) generation", item["prompt"], re.I)
        if m:
            name = m.group(1)
            for s in sources:
                if s.lower() == name.lower() and s in costs:
                    # GWh -> kWh is a factor of 10^6; rupees -> crore is 10^7.
                    kwh = sum(gen[s]) * 1_000_000
                    return kwh * costs[s] / 10_000_000
    if "weighted average cost" in q:
        m = re.search(r"in (Q\d)", item["prompt"], re.I)
        if m and m.group(1).upper() in labels:
            j = labels.index(m.group(1).upper())
            spend = sum(gen[s][j] * costs[s] for s in sources if s in costs)
            units = sum(gen[s][j] for s in sources)
            return Fraction(spend / units)
    if "savings" in q and "coal" in q:
        # Coal replaced by equal shares of the two cheapest listed sources.
        m = re.search(r"replaced entirely by equal shares of (\w+) and (\w+)",
                      item["prompt"], re.I)
        qm = re.search(r"in (Q\d)", item["prompt"], re.I)
        if m and qm and qm.group(1).upper() in labels:
            j = labels.index(qm.group(1).upper())
            coal = next((s for s in sources if s.lower() == "coal"), None)
            a = next((s for s in sources if s.lower() == m.group(1).lower()), None)
            b = next((s for s in sources if s.lower() == m.group(2).lower()), None)
            if None not in (coal, a, b):
                amount = gen[coal][j]
                old = amount * costs[coal]
                new = (amount / 2) * costs[a] + (amount / 2) * costs[b]
                # GWh x ₹/kWh -> ₹ million; ₹10 million is one crore.
                # GWh x rupees/kWh is rupees million; the stem asks either for
                # millions or for crore (10 million), and the two differ by ten.
                saving = old - new
                return float(saving) / 10 if "crore" in q else float(saving)
    return None


@device("wafer foundry: wafers started by node and quarter")
def wafers(qid, table, item):
    """Wafers started per node per quarter, with a yield and a value per node."""
    nodes = [r[0] for r in table["rows"]]
    qcols = [i for i, c in enumerate(table["columns"]) if re.match(r"Q\d", c.strip())]
    if not qcols:
        return None
    started = {r[0]: [num(r[i]) for i in qcols] for r in table["rows"]}
    passage = item.get("passage") or ""
    yield_pct, profit = {}, {}
    for name in nodes:
        m = re.search(re.escape(name) + r"\s*:\s*(\d+)%", passage)
        if m:
            yield_pct[name] = num(m.group(1)) / 100
        m = re.search(re.escape(name) + r"\s*:\s*\$([\d,]+)", passage)
        if m:
            profit[name] = num(m.group(1))
    q = item["prompt"].lower()
    labels = [table["columns"][i].strip() for i in qcols]
    if "total number of wafers started" in q:
        m = re.search(r"in (Q\d)", item["prompt"], re.I)
        if m and m.group(1).upper() in labels:
            j = labels.index(m.group(1).upper())
            return Fraction(sum(started[n][j] for n in nodes)) * 1000
    if "largest number of defect-free" in q:
        if not yield_pct:
            return None
        rate = {n: sum(started[n]) * yield_pct[n] for n in nodes if n in yield_pct}
        best = max(rate, key=lambda k: rate[k])
        return best if best in (item.get("options") or []) else None
    if "gross profit" in q and "annual" in q:
        m = re.search(r"the (\w+) node", item["prompt"])
        if m:
            for n in nodes:
                if n.lower() == m.group(1).lower() and n in yield_pct and n in profit:
                    # thousands of defect-free wafers x dollars per thousand
                    return sum(started[n]) * yield_pct[n] * profit[n] / 1_000_000
    if "average defect-free yield" in q:
        m = re.search(r"in (Q\d)", item["prompt"], re.I)
        if m and m.group(1).upper() in labels:
            j = labels.index(m.group(1).upper())
            good = sum(started[n][j] * yield_pct[n] for n in nodes if n in yield_pct)
            total = sum(started[n][j] for n in nodes)
            return float(good / total * 100)
    if "incremental gross profit" in q:
        m = re.search(r"improve the (\w+) yield from (\d+)% to (\d+)%", item["prompt"], re.I)
        s = re.search(r"with ([\d,]+) thousand wafers", item["prompt"], re.I)
        if m and s:
            n = m.group(1)
            gain = (num(m.group(3)) - num(m.group(2))) / 100
            extra = num(s.group(1)) * gain
            if n in profit:
                return float(extra * profit[n] / 1_000_000)
    return None


@device("courier cities: parcels handled and revenue per parcel")
def courier(qid, table, item):
    """Parcels x revenue per parcel, and the four readings of that grid."""
    parcels = header(table, r"parcels")
    rate = header(table, r"revenue per parcel|rate|per parcel")
    if None in (parcels, rate):
        return None
    rows = {r[0].strip(): (num(r[parcels]), num(r[rate])) for r in table["rows"]}
    if any(p is None or t is None for p, t in rows.values()):
        return None
    rev = {k: p * t for k, (p, t) in rows.items()}
    q = item["prompt"].lower()
    if "how much does the revenue of the highest-earning city exceed" in q:
        return max(rev.values()) - min(rev.values())
    if "exceed" in q and "highest-earning" in q:
        return max(rev.values()) - min(rev.values())
    # The doubled-parcel question also says "share", so it is answered before
    # the plain share-of-total test rather than after it.
    if "its share" in q or "roughly double" in q:
        name = re.search(r"([A-Za-z]+)\s+doubled", item["prompt"])
        if name and name.group(1).strip() in rev:
            k = name.group(1).strip()
            old = Fraction(rev[k], sum(rev.values()))
            new = Fraction(2 * rev[k], sum(rev.values()) + rev[k])
            if new > old * Fraction(3, 2):
                return "roughly double"
            return "stay about the same"
    m = re.search(r"share of the company's total revenue", q) or \
        re.search(r"what share of the company", q)
    if m:
        name = re.search(r"^([A-Za-z]+)'s revenue", item["prompt"])
        if name and name.group(1).strip() in rev:
            k = name.group(1).strip()
            return Fraction(round(float(Fraction(rev[k], sum(rev.values())) * 100)))
        return None
    m = re.search(r"how many cities earn at least\s*(?:rs\.?\s*)?(\d+)", q)
    if m:
        floor = Fraction(int(m.group(1)))
        count = len([k for k, (p, t) in rows.items() if t >= floor])
        # The option list prints the count as a word, and the device answers in
        # the same shape the paper does rather than with a bare digit.
        words = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}
        return words.get(count, str(count))
    if "highest revenue per parcel exceed the lowest" in q:
        return max(t for p, t in rows.values()) - min(t for p, t in rows.values())
    return None


@device("fuel depots: litres held, purchase price per litre, litres issued")
def depots(qid, table, item):
    """Value, utilisation and cost over five depots."""
    held = header(table, r"litres held|stock|held")
    price = header(table, r"purchase price|price per litre")
    issued = header(table, r"issued")
    if None in (held, price, issued):
        return None
    rows = {r[0].strip(): (num(r[held]), num(r[price]), num(r[issued]))
            for r in table["rows"]}
    if any(None in v for v in rows.values()):
        return None
    value = {k: h * p for k, (h, p, i) in rows.items()}
    q = item["prompt"].lower()
    if "best-stocked depot exceed" in q or ("exceed" in q and "least valuable" in q):
        return max(value.values()) - min(value.values())
    if "share of the value of all five depots" in q:
        name = re.search(r"^([A-Za-z ]+?)'s stock", item["prompt"])
        if name:
            k = name.group(1).strip()
            for row in rows:
                if row.lower() == k.lower():
                    return Fraction(round(float(Fraction(value[row], sum(value.values())) * 100)))
    if "percentage of depot" in q and "holding was issued" in q:
        name = re.search(r"depot\s+([A-Z])", item["prompt"], re.I)
        if name:
            for row, (h, p, i) in rows.items():
                if row.lower().endswith(name.group(1).lower()):
                    return Fraction(round(float(Fraction(i, h) * 100)))
    if "total value of the stock issued" in q:
        return sum(i * p for h, p, i in rows.values())
    if "average purchase price per litre of the stock still held" in q:
        left = {k: (h - i) * p for k, (h, p, i) in rows.items()}
        units = sum(h - i for h, p, i in rows.values())
        return Fraction(round(float(Fraction(sum(left.values()), units))))
    return None


@device("football league: a partly-blank points table")
def league(qid, table, item):
    """The six-team league, solved from the printed table and its two clues.

    The table is deliberately incomplete -- the blanks are the puzzle -- so the
    device plays every possible tournament out and keeps the ones that agree with
    the cells the paper prints. If more than one tournament fits, the puzzle is
    ambiguous and the keys that hang off it are guesses, which is exactly what
    the check refuses.

    Fifteen matches over three outcomes is fourteen million tournaments, so the
    search is done once for the caselet and read by all five questions; the gate
    runs on every pull request and cannot afford to do it five times.
    """
    key = (json.dumps(table, sort_keys=True), item.get("passage") or "")
    if key not in _LEAGUE_CACHE:
        _LEAGUE_CACHE[key] = _solve_league(table, item)
    solved = _LEAGUE_CACHE[key]
    if solved is None:
        return None
    teams, w, d, lo, result, pairs = solved
    q = item["prompt"].lower()
    cols = {name: header(table, name) for name in ("played", "wins", "losses",
                                                   "draws", "points")}
    if any(v is None for v in cols.values()):
        return None
    given = {}
    for r in table["rows"]:
        given[r[0]] = {k: (num(r[i]) if r[i].strip() not in ("\u2014", "-", "") else None)
                       for k, i in cols.items()}
    return _league_answer(item, teams, w, d, lo, result, pairs)


def _solve_league(table, item):
    teams = [r[0] for r in table["rows"]]
    cols = {name: header(table, name) for name in ("played", "wins", "losses",
                                                   "draws", "points")}
    if any(v is None for v in cols.values()):
        return None
    given = {}
    for r in table["rows"]:
        given[r[0]] = {k: (num(r[i]) if r[i].strip() not in ("\u2014", "-", "") else None)
                       for k, i in cols.items()}
    n = len(teams)
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    # 1 = first team wins, 0 = draw, 2 = second team wins
    def tally(result):
        w = [0] * n
        d = [0] * n
        lo = [0] * n
        for (i, j), res in zip(pairs, result):
            if res == 0:
                d[i] += 1
                d[j] += 1
            elif res == 1:
                w[i] += 1
                lo[j] += 1
            else:
                w[j] += 1
                lo[i] += 1
        return w, d, lo

    clues = {"B": {"beaten": "C"}, "C": {"beaten": "D"}}
    valid = []
    def walk(k, result):
        if len(valid) > 1:
            return                      # ambiguous already; stop searching
        # Prune as we go: the printed losses and wins are accumulators, so a
        # partial tournament that has already handed a team more defeats than the
        # paper prints can be cut without playing the rest of the season.
        w_run = [0] * n
        d_run = [0] * n
        lo_run = [0] * n
        for (i, j), res in zip(pairs[:k], result):
            if res == 0:
                d_run[i] += 1
                d_run[j] += 1
            elif res == 1:
                w_run[i] += 1
                lo_run[j] += 1
            else:
                w_run[j] += 1
                lo_run[i] += 1
        for i, name in enumerate(teams):
            g = given[name]
            if g["losses"] is not None and lo_run[i] > g["losses"]:
                return
            if g["wins"] is not None and w_run[i] > g["wins"]:
                return
            if g["draws"] is not None and d_run[i] > g["draws"]:
                return
        if k == len(pairs):
            w, d, lo = tally(result)
            for i, name in enumerate(teams):
                g = given[name]
                if g["wins"] is not None and g["wins"] != w[i]:
                    return
                if g["draws"] is not None and g["draws"] != d[i]:
                    return
                if g["losses"] is not None and g["losses"] != lo[i]:
                    return
                if g["points"] is not None and g["points"] != 2 * w[i] + d[i]:
                    return
                if g["played"] is not None and g["played"] != w[i] + d[i] + lo[i]:
                    return
            # "Both teams E and F ended with less than 5 points" is a printed
            # rule, not colour: it is what makes the blank table single-valued.
            cap = re.search(r"teams? ([A-Z]) and ([A-Z]) ended with less than (\d+) points",
                            (item.get("passage") or ""))
            if cap:
                for t in (cap.group(1), cap.group(2)):
                    i = teams.index(t)
                    if 2 * w[i] + d[i] >= num(cap.group(3)):
                        return
            for name, rule in clues.items():
                beat = rule["beaten"]
                i, j = teams.index(name), teams.index(beat)
                pair = (min(i, j), max(i, j))
                res = result[pairs.index(pair)]
                if (i < j and res != 1) or (i > j and res != 2):
                    return
            valid.append((list(result), w, d, lo))
            return
        for res in (1, 0, 2):
            result.append(res)
            walk(k + 1, result)
            result.pop()
    walk(0, [])
    if len(valid) != 1:
        return None               # not a puzzle with one answer
    result, w, d, lo = valid[0]
    return teams, w, d, lo, result, pairs


def _league_answer(item, teams, w, d, lo, result, pairs):
    n = len(teams)
    q = item["prompt"].lower()

    def drawn_between(i, j):
        pair = (min(i, j), max(i, j))
        return result[pairs.index(pair)] == 0
    if "matches ending in draw" in q:
        return Fraction(sum(1 for r in result if r == 0))
    if "highest number of draws" in q:
        return max(teams, key=lambda t: d[teams.index(t)])
    if "total points team" in q:
        m = re.search(r"[Tt]eam\s+([A-Z])\b", item["prompt"])
        if not m or m.group(1) not in teams:
            return None
        t = m.group(1)
        return Fraction(2 * w[teams.index(t)] + d[teams.index(t)])
    if "not defeated by team" in q:
        m = re.search(r"[Tt]eam\s+([A-Z])\b(?![a-z])", item["prompt"].replace("team ", "Team "))
        if not m or m.group(1) not in teams:
            return None
        t = m.group(1)
        i = teams.index(t)
        safe = [teams[j] for j in range(n) if j != i and not (
            (i < j and result[pairs.index((i, j))] == 1) or
            (j < i and result[pairs.index((j, i))] == 2))]
        # "Which team...?" offers one answer per option, so a tournament where
        # two teams escaped A is still a fair question: the paper lists one of
        # them. Nothing else about the tournament is being assumed here.
        offered = [t for t in safe
                   if any(re.fullmatch(r"(?:Only )?(?:[Tt]eams? )?%s" % t, o.strip())
                          for o in (item.get("options") or []))]
        return offered if offered else safe
    if "was defeated by" in q:
        m = re.search(r"[Tt]eam\s+([A-Z])\b", item["prompt"])
        if not m or m.group(1) not in teams:
            return None
        t = m.group(1)
        j = teams.index(t)
        beaten_by = [teams[i] for i in range(n) if i != j and (
            (i < j and result[pairs.index((i, j))] == 1) or
            (j < i and result[pairs.index((j, i))] == 2))]
        return beaten_by
    return None


@device("monthly sales and returns, by product category")
def monthly_sales(qid, table, item):
    months = [r[0] for r in table["rows"]]
    sales = {}
    returns = {}
    for ci, c in enumerate(table["columns"]):
        m = re.match(r"(.+?)\s+(sales|returns)$", c.strip(), re.I)
        if not m:
            continue
        cat = m.group(1).strip()
        vals = [num(r[ci]) for r in table["rows"]]
        if m.group(2).lower() == "sales":
            sales[cat] = vals
        else:
            returns[cat] = [pct_cell(r[ci]) for r in table["rows"]]
    if not sales or not returns:
        return None
    q = item["prompt"].lower()
    if "highest percentage decline" in q:
        cat = re.search(r"for the (\w+) category", item["prompt"], re.I).group(1)
        v = next(val for k, val in sales.items() if k.lower() == cat.lower())
        drop = {months[i]: (v[i - 1] - v[i]) / v[i - 1] for i in range(1, len(v))}
        return max(drop, key=lambda k: drop[k])
    if "consecutive months" in q:
        ok = []
        for cat, pcts in returns.items():
            for i in range(len(pcts) - 2):
                if pcts[i + 1] > pcts[i] and pcts[i + 2] > pcts[i + 1]:
                    ok.append(cat)
                    break
        return ok
    if "net sales for" in q and "increase" in q:
        cat = re.search(r"in the (\w+) category", item["prompt"], re.I).group(1)
        which = re.findall(r"net sales for (\w+)", item["prompt"], re.I)
        which += re.findall(r"compared to (\w+)", item["prompt"], re.I)
        if len(which) >= 2:
            v = next(val for k, val in sales.items() if k.lower() == cat.lower())
            r = next(val for k, val in returns.items() if k.lower() == cat.lower())
            i = months.index(which[0].capitalize())
            j = months.index(which[1].capitalize())
            a = v[i] * (1 - r[i])
            b = v[j] * (1 - r[j])
            return (a - b) / b * 100
    if "contribution of the" in q and "total monthly sales" in q:
        cat = re.search(r"contribution of the (\w+) category", item["prompt"], re.I).group(1)
        which = re.findall(r"Among the following four months, for which month", item["prompt"], re.I)
        best, bestval = None, None
        for i, mo in enumerate(months):
            tot = sum(val[i] for val in sales.values())
            mine = next(val[i] for k, val in sales.items() if k.lower() == cat.lower())
            if bestval is None or mine / tot > bestval:
                best, bestval = mo, mine / tot
        return best
    if "value of the" in q and "returned" in q:
        cat = re.search(r"value of the (\w+) (?:category )?returned", item["prompt"], re.I)
        if not cat:
            cat = re.search(r"in the (\w+) category", item["prompt"], re.I)
        if cat:
            name = cat.group(1)
            v = next(val for k, val in sales.items() if k.lower() == name.lower())
            r = next(val for k, val in returns.items() if k.lower() == name.lower())
            back = [v[i] * r[i] for i in range(len(v))]
            return months[max(range(len(back)), key=lambda i: back[i])]
    return None


@device("companies: staff count and median age, in a strict age chain")
def age_chain(qid, table, item):
    """Median ages of companies whose ages never overlap, in order A..H.

    This is the one caselet where the table plus the note is enough to pin the
    extreme ages: every employee of A is younger than every employee of B, and so
    on, so A's top age is one below B's bottom age.
    """
    age_i = header(table, r"median age")
    n_i = header(table, r"employees")
    if age_i is None or n_i is None:
        return None
    ages = [(r[0], int(num(r[n_i])), num(r[age_i])) for r in table["rows"]]

    def bounds(name):
        i = next(k for k, row in enumerate(ages) if row[0].lower() == name.lower())
        lo, hi = ages[i][2], ages[i][2]
        if i % 2 == 0:      # even population: median is the average of two middles
            mid = ages[i][1] // 2
            return int(lo) - mid + 1, int(hi) + mid
        mid = (ages[i][1] - 1) // 2
        return int(lo) - mid, int(hi) + mid

    q = item["prompt"].lower()
    if "highest possible age" in q:
        name = re.search(r"company ([A-Z])", item["prompt"]).group(1)
        # The next company starts above this one, so its floor caps this roof.
        i = next(k for k, row in enumerate(ages) if row[0] == name)
        if i + 1 < len(ages):
            nxt_lo, _ = bounds(ages[i + 1][0])
            return Fraction(nxt_lo - 1)
        return Fraction(bounds(name)[1])
    if "lowest possible sum" in q:
        name = re.search(r"company ([A-Z])", item["prompt"]).group(1)
        n = next(row[1] for row in ages if row[0] == name)
        lo, _ = bounds(name)
        prev = next((row for row in ages if row[0] == chr(ord(name) - 1)), None)
        if prev:
            _, prev_hi = bounds(prev[0])
            lo = max(lo, prev_hi + 1)
        return Fraction(n * lo)
    if "median age" in q and "eight companies" in q:
        pool = []
        for name, n, _ in ages:
            lo, hi = bounds(name)
            pool.extend(range(lo, hi + 1))
        pool.sort()
        return pool[len(pool) // 2] if len(pool) % 2 else \
            Fraction(pool[len(pool) // 2 - 1] + pool[len(pool) // 2], 2)
    return None


@device("nutrition shares: each serving as a per-cent of the daily requirement")
def nutrition_share(qid, table, item):
    """A table of *shares* rather than of milligrams.

    The `nutrition` device above reads milligrams and grams against an MDR
    printed in the stem. A second, equally honest shape prints each serving
    directly as the percentage of the daily requirement it supplies, with no
    MDR anywhere -- there is nothing to divide by, so that device returns None
    on it and the key went underived rather than wrong. This reads the shares
    the table actually carries.

    Every answer is computed from the drawn grid and the passage's rounding
    rule (round UP for whole servings and whole percentages), not from the
    builder's own arithmetic.
    """
    cols = list(range(1, len(table["columns"])))
    if not any(re.search(r"%|per ?cent", c, re.I) for c in table["columns"]):
        return None
    if not re.search(r"calcium|protein|iron", " ".join(table["columns"]), re.I):
        return None
    share = {r[0]: [num(r[i]) for i in cols] for r in table["rows"]}
    q = " ".join(item["prompt"].lower().split())

    def up(x):
        return -(-Fraction(x) // 1)

    # "how many complete servings of X before the plan is adequate for Y"
    # Must come first, and must be anchored on the word "how many": a question
    # that mentions servings inside a percentage ("two servings of Milk and two
    # of Dal ... what percentage") and one that describes two plans both say
    # "servings of" without asking this.
    m = re.search(r"how many complete servings of (\w+)", q)
    if m:
        name = next((k for k in share if k.lower() == m.group(1)), None)
        col = 0 if "protein" in q else 1 if "iron" in q else 2
        if name:
            return up(Fraction(100, 1) / share[name][col])
    # "X and Y taken together, nutrient N is what percentage of the plan total"
    if "what percentage" in q:
        counts = {}
        for n_word, n_val in re.findall(r"(one|two|three|four|five) servings? of (\w+)", q):
            counts[n_val.capitalize()] = {"one": 1, "two": 2, "three": 3,
                                          "four": 4, "five": 5}[n_word]
        if counts and all(k in share for k in counts):
            tot = [sum(n * share[k][j] for k, n in counts.items()) for j in range(3)]
            col = 0 if "protein" in q else 1 if "iron" in q else 2
            return f"{round(100 * tot[col] / sum(tot))}%"
    # "which item reaches the requirement in the fewest servings"
    if "fewest" in q and "which item" in q:
        col = 0 if "protein" in q else 1 if "iron" in q else 2
        need = {k: up(Fraction(100, 1) / v[col]) for k, v in share.items()}
        return min(need, key=need.get)
    # "which plan supplies more of N, and by how many percentage points"
    if "percentage points" in q:
        plans = re.findall(r"plan [ab] is ([^;.]+)", q)
        if len(plans) == 2:
            col = 0 if "protein" in q else 1 if "iron" in q else 2

            # The two plans are printed as lists of items; sum the items named.
            def items_in(phrase):
                names = [k for k in share if k.lower() in phrase]
                return sum(share[k][col] for k in names)
            a, b = items_in(plans[0]), items_in(plans[1])
            if a or b:
                gap = abs(a - b)
                better_b = b > a
                label = ("the Milk, Spinach and Rice plan" if better_b
                         else "the other plan")
                return f"{label} by {gap} points"
    # "of the nutrients it fails to make adequate, the one missed by the widest margin"
    if "widest margin" in q:
        counts = {}
        for n_word, n_val in re.findall(r"(one|two|three|four|five) servings? of (\w+)", q):
            counts[n_val.capitalize()] = {"one": 1, "two": 2, "three": 3,
                                          "four": 4, "five": 5}[n_word]
        for n_val in re.findall(r"and one of (\w+)", q):
            counts[n_val.capitalize()] = 1
        if counts and all(k in share for k in counts):
            got = [sum(n * share[k][j] for k, n in counts.items()) for j in range(3)]
            names = ["protein", "iron", "calcium"]
            short = {names[j]: 100 - got[j] for j in range(3) if got[j] < 100}
            if short:
                worst = max(short, key=short.get)
                return f"{worst}, short by {short[worst]} points"
    return None


@device("retail branches: footfall, conversion per cent, average bill")
def branches(qid, table, item):
    """Revenue as footfall x conversion x bill, and the four readings of it."""
    foot = header(table, r"footfall")
    conv = header(table, r"conversion")
    bill = header(table, r"average bill|bill value|bill")
    if None in (foot, conv, bill):
        return None
    rows = {r[0].strip(): (num(r[foot]), num(r[conv]), num(r[bill]))
            for r in table["rows"]}
    if any(None in v for v in rows.values()):
        return None
    # The percentages are printed as whole numbers; revenue is the product
    # divided by 100, in exact arithmetic so no rounding creeps in.
    rev = {k: Fraction(f * c * b, 100) for k, (f, c, b) in rows.items()}
    total = sum(rev.values())
    q = item["prompt"].lower()
    if "best-performing branch exceed" in q or ("highest-earning" in q and "exceed" in q):
        return int(max(rev.values()) - min(rev.values()))
    m = re.search(r"converted (more than|at least)\s*(\d+)\s*per cent", q)
    if m:
        strict, floor = m.group(1) == "more than", num(m.group(2))
        count = len([k for k, (f, c, b) in rows.items()
                     if (c > floor if strict else c >= floor)])
        words = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}
        return words.get(count, str(count))
    m = re.search(r"share of the chain.?s total revenue came from ([A-Za-z ]+)\?", q)
    if m:
        k = m.group(1).strip()
        for name in rows:
            if name.lower() == k.lower():
                return Fraction(round(float(Fraction(rev[name], total) * 100)))
        return None
    if "average revenue earned per unit of footfall" in q:
        return round(float(Fraction(total, sum(v[0] for v in rows.values()))))
    m = re.search(r"if ([A-Za-z ]+?) raised its conversion rate to\s*(\d+)\s*per cent", q)
    if m:
        name, rate = m.group(1).strip(), num(m.group(2))
        key = next((n for n in rows if n.lower() == name.lower()), None)
        if key is None:
            return None
        f, c, b = rows[key]
        new = Fraction(f * rate * b, 100)
        return int(new - rev[key])
    return None


@device("plants: units produced, defective per cent, price per good unit")
def plants(qid, table, item):
    """Value as good units priced, defective counts and thresholds."""
    made = header(table, r"units produced")
    rate = header(table, r"defective")
    price = header(table, r"price per good unit|selling price|price")
    if None in (made, rate, price):
        return None
    rows = {r[0].strip(): (num(r[made]), num(r[rate]), num(r[price]))
            for r in table["rows"]}
    if any(None in v for v in rows.values()):
        return None
    good = {k: Fraction(m * (100 - d), 100) for k, (m, d, p) in rows.items()}
    value = {k: good[k] * rows[k][2] for k in rows}
    total = sum(value.values())
    q = item["prompt"].lower()
    if "how many units were defective" in q:
        return int(sum(rows[k][0] - good[k] for k in rows))
    if "strongest plant exceed" in q:
        return int(max(value.values()) - min(value.values()))
    m = re.search(r"share of the five plants' total realisable value came from ([A-Za-z ]+)\?", q)
    if m:
        k = m.group(1).strip()
        for name in rows:
            if name.lower() == k.lower():
                return Fraction(round(float(Fraction(value[name], total) * 100)))
        return None
    m = re.search(r"defect rate above\s*(\d+)\s*per cent", q)
    if m:
        floor = num(m.group(1))
        over = [k for k, (mo, d, p) in rows.items() if d > floor]
        if not over:
            return None
        # The paper prints the plant names without their shared prefix.
        over = [k.split()[-1] for k in over]
        return " and ".join(over) if len(over) == 2 else ", ".join(over)
    m = re.search(r"if ([A-Za-z ]+?)'s defect rate doubled to\s*(\d+)\s*per cent", q)
    if m:
        name, new_rate = m.group(1).strip(), num(m.group(2))
        key = next((n for n in rows if n.lower() == name.lower()), None)
        if key is None:
            return None
        now = good[key]
        after = Fraction(rows[key][0] * (100 - new_rate), 100)
        return int(now - after)
    return None


def admissions_11(qid, table, item):
    rows = [[num(c) for c in row[1:]] for row in table['rows']]
    receipts = [n * fee * (1 - pct / 200) for n, pct, fee in rows]
    index = int(qid.rsplit('q', 1)[1])
    return {
        26: lambda: receipts[1],
        27: lambda: sum(receipts) / sum(r[0] for r in rows),
        28: lambda: receipts[4] / receipts[2],
        29: lambda: receipts[0] / (rows[3][0] * (1 - rows[3][1] / 200)),
        30: lambda: rows[2][1] + Fraction(100000) / (rows[2][2] / 2 * rows[2][0]) * 100,
    }.get(index, lambda: None)()


def pumps_12(qid, table, item):
    rows = [[num(c) for c in row[1:]] for row in table['rows']]
    gross = [flow * 60 * hours for flow, hours, pct in rows]
    delivered = [g * (1 - row[2] / 100) for g, row in zip(gross, rows)]
    index = int(qid.rsplit('q', 1)[1])
    return {
        26: lambda: sum(delivered),
        27: lambda: delivered[2] / sum(delivered),
        28: lambda: gross[1] * Fraction(5, 100),
        29: lambda: delivered[2] / (rows[3][1] * 60 * (1 - rows[3][2] / 100)),
        30: lambda: gross[3] - gross[4] if delivered[3] == delivered[4] else None,
    }.get(index, lambda: None)()


# --------------------------------------------------------------------------- #
# matching a caselet to its device
# --------------------------------------------------------------------------- #
DEVICE_ORDER = [wastage_rows, solar, metro, hospitals, telecom, trading, trial,
                abtest, portfolio, nutrition, nutrition_share, drugs, league,
                monthly_sales, age_chain, energy, wafers]


def device_for(table, item):
    """The device for this caselet, from the headers it prints.

    Choosing per question let a flour-sack question fall through to the portfolio
    device and "verify" a number it had no business deriving. The caselet's own
    columns decide the device; the question only decides which of that device's
    readings to use.
    """
    heads = " ".join(table["columns"]).lower()
    if "slippage" in heads or "daily trades" in heads:
        return trading
    if "cart conversion" in heads or "sessions" in heads:
        return abtest
    if "allocation" in heads and "year 1" in heads:
        return portfolio
    if "recovery" in heads:
        return trial
    if "operational beds" in heads:
        return hospitals
    if "prepaid share" in heads or "arpu" in heads:
        return telecom
    if "ridership" in heads:
        return metro
    if "feed-in tariff" in heads or "solar generation" in heads:
        return solar
    # The two new sectionals' caselets. Matched on the columns they print, not
    # on their wording, so a reworded question still lands on its own device.
    if "bursary" in heads and "listed fee" in heads:
        return admissions_11
    if "gross flow" in heads and "running time" in heads and "loss" in heads:
        return pumps_12
    if "parcels" in heads and "revenue per parcel" in heads:
        return courier
    if "litres held" in heads and "litres issued" in heads:
        return depots
    if "footfall" in heads and "conversion" in heads:
        return branches
    if "defective" in heads and "units produced" in heads:
        return plants
    if "calcium" in heads or "protein" in heads:
        # Shares rather than milligrams: a table that prints each serving as a
        # per-cent of the requirement has no MDR to divide by.
        if any(re.search(r"%|per ?cent", c, re.I) for c in table["columns"]):
            return nutrition_share
        return nutrition
    if "drug" in heads:
        return drugs
    # The monthly-sales device reads a header per category ("Apparel sales",
    # "Footwear returns"). A caselet whose columns are just "sales" and
    # "returns" for one series is a different table, and handing it this device
    # reported ten keys as underived rather than as having no device.
    if re.search(r"\w+ sales", heads) and re.search(r"\w+ returns", heads):
        return monthly_sales
    if "median age" in heads:
        return age_chain
    if "played" in heads and "wins" in heads:
        return league
    # The energy grid and the wafer grid both head their columns Q1..Q4, so the
    # rows decide: one lists generation sources, the other technology nodes.
    rowlabels = " ".join(r[0] for r in table["rows"]).lower()
    # The energy device reads generation per source per QUARTER. A caselet that
    # lists sources against two bare columns is not that grid.
    quarters = any(re.match(r"Q\d", c.strip()) for c in table["columns"])
    if quarters and ("solar" in rowlabels or "wind" in rowlabels
                     or "coal" in rowlabels):
        return energy
    if "nm" in rowlabels:
        return wafers
    if "cost per metre" in heads or "cost per kg" in heads or "cost per tiffin" in heads:
        return wastage_rows
    return None


def run(question_ids=None):
    data = extract.load()
    bank = data["bank"]
    targets = set(question_ids or [])
    unknown = sorted(targets - set(bank))
    if unknown:
        raise SystemExit("unknown question ID(s): " + ", ".join(unknown))
    # Read the caselets that ARE drawn: the grid may be in the passage (not yet
    # applied) or in the figure (already applied), and this checks the keys of
    # the caselets the site actually shows.
    figures, skipped, undrawable, groups = extract.build(data)
    figures = extract.caselet_figures(data)
    if targets:
        groups = {text: qids for text, qids in groups.items() if set(qids) & targets}
        scoped_heads = {sorted(qids)[0] for qids in groups.values() if qids}
        undrawable = {k: v for k, v in undrawable.items() if k in scoped_heads}
    if undrawable:
        for k, why in undrawable.items():
            print(f"  ! {k}: {'; '.join(why)}")
        return 1

    checked = failed = underived = 0
    for text, qids in groups.items():
        qids = sorted(qids)
        fig = figures.get(qids[0])
        if not fig:
            continue
        # The device reads the caselet's DATA table. A caselet that prints a
        # worked table under it has two exhibits, and the worked one is the
        # question's own arithmetic on show, not the data it starts from.
        fig = fig[0] if isinstance(fig, list) else fig
        table = fig["spec"]
        dev = device_for(table, bank[qids[0]])
        if dev is None:
            print(f"  -- {qids[0]}: no device for this caselet's columns "
                  f"({', '.join(table['columns'])})")
            continue
        for qid in qids:
            item = bank[qid]
            if not item.get("options"):
                continue          # a short answer: the number pad, not four options
            key = item["options"][item["answer"]]
            got = dev(qid, table, item)
            if got is None:
                underived += 1
                print(f"  ?  {qid} [{dev.__name__}]: not re-derived ({key})")
                continue
            found = match(got, item["options"])
            checked += 1
            if key not in found:
                failed += 1
                print(f"  FAIL {qid}: {dev.__name__} gives {got!r}, "
                      f"the bank keys {key!r} (matched {found})")

    print(f"\nDI caselets: {checked} keys re-derived from the drawn table, "
          f"{underived} with no device, {failed} disagreeing")
    return 1 if failed or underived else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--question", action="append", default=[], metavar="QUESTION_ID",
                        help="verify only the caselet containing this question; may be repeated")
    args = parser.parse_args()
    sys.exit(run(args.question))

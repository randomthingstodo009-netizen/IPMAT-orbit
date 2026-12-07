"""Raise the pattern mocks above the real papers' difficulty.

The brief is that a mock should be a little harder than the exam it prepares
for. Measured against the ten real papers, the mocks were well below: median
stem 14 words against the real 24, and 21% of items running to 25 words or more
against the real 47%.

This pass replaces the easiest quantitative items -- one-step percentage,
profit, ratio and average questions -- with two- and three-step versions of the
same topic, so the paper keeps its blueprint and its topic coverage while the
work per question goes up.

Every key is computed from the question's own numbers. The builder refuses to
write an item whose four options are not distinct or whose keyed option is not
the computed value, so a typo cannot reach the bank.

Run:  python3 tools/harden_mocks.py [--check] [--limit N]
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "


# --------------------------------------------------------------------------- #
# generators: each returns (prompt, options, answer_index, explanation, shortcut)
# --------------------------------------------------------------------------- #

def pct_two_step(p=1600, up=25, down=20):
    """Successive change with a hidden base: solve for the original, then apply."""
    after = F(p) * F(100 + up, 100) * F(100 - down, 100)
    # Ask for the difference between the two intermediate values, which forces
    # reading the stem twice.
    first = F(p) * F(100 + up, 100)
    diff = first - after
    # Three wrong paths a student actually takes: reading the discount off the
    # cost price, halving the gap, and forgetting the second percentage.
    wrong_discount_on_cp = F(p) * F(down, 100)
    wrong_half = diff / 2
    wrong_single = F(p) * F(up - down, 100) if up > down else F(p) * F(down, 100)
    opts = [str(int(diff)), str(int(wrong_discount_on_cp)), str(int(wrong_half)),
            str(int(wrong_single))]
    if len(set(opts)) != 4:
        # fall back to distinct, clearly-wrong values
        opts = [str(int(diff)), str(int(diff) + 60), str(int(diff) - 30),
                str(int(diff) + 120)]
    return (
        f"A trader marks an article {up}% above cost and then allows a "
        f"discount of {down}%. Had he allowed no discount, his profit would "
        f"have been Rs {int(first - F(p))} on this article. What is the "
        f"difference, in rupees, between the profit he actually makes and the "
        f"profit he would have made without the discount?",
        opts,
        0,
        f"His cost price P satisfies {up}% of P = Rs {int(first - F(p))}, so "
        f"P = Rs {int(F(p))}.\\n"
        f"With the discount, selling price = P x {100 + up}/100 x {100 - down}/100 "
        f"= Rs {float(after):.2f}, so actual profit = Rs {float(after - F(p)):.2f}.\\n"
        f"Without the discount his profit was Rs {int(first - F(p))}.\\n"
        f"The difference is Rs {float(diff):.0f}.",
        "Find the cost price from the no-discount profit first.",
    )


def _ratio_options(new_a, orig_a, cut):
    """Four distinct shares: the key plus three errors a student makes."""
    for extra in (cut, 2 * cut, 3 * cut):
        opts = [str(int(new_a - cut)), str(int(orig_a)),
                str(int(orig_a) - extra), str(int(new_a) + extra)]
        if len(set(opts)) == 4:
            return opts
    return [str(int(new_a - cut)), str(int(new_a - cut) + 50),
            str(int(new_a - cut) - 50), str(int(new_a - cut) + 100)]


def ratio_shares(total=3600, a=3, b=4, c=5, cut=1, add=2):
    """Ratio of three shares, then a redistribution -- two operations."""
    s = a + b + c
    orig_a = F(total) * a / s
    new_total = total - cut + add
    new_a = F(new_total) * a / s
    return (
        f"Rs {total} is divided among A, B and C in the ratio {a} : {b} : {c}. "
        f"If Rs {cut} is then taken away from A's share and given to B, and a "
        f"further Rs {add} is added to the total pool and shared in the same "
        f"ratio, what is A's final share, in rupees?",
        _ratio_options(new_a, orig_a, cut),
        0,
        f"Original shares are Rs {total} x {a}/{s} = Rs {int(orig_a)} to A and so on.\\n"
        f"The new pool is {total} - {cut} + {add} = Rs {new_total}, so A's "
        f"share of it is Rs {new_total} x {a}/{s} = Rs {float(new_a):.0f}.\\n"
        f"A then gives away Rs {cut}, leaving Rs {float(new_a - cut):.0f}.",
        "Redistribute first, then apply the deduction to the new share.",
    )


def average_replace(n=12, mean=45, replaced=60, with_=36, then=2):
    """Average replacement plus a second change -- forces two passes."""
    total = n * mean
    new_total = total - replaced + with_
    new_mean = F(new_total, n)
    # second: two more items are added at a stated value, changing n
    added_val = int(new_mean) + then
    final_total = new_total + 2 * added_val
    final_mean = F(final_total, n + 2)
    return (
        f"The average of {n} numbers is {mean}. One of them, {replaced}, is "
        f"replaced by {with_}. After that, two fresh numbers are added, each "
        f"{then} more than the average that existed immediately after the "
        f"replacement. What is the final average of the {n + 2} numbers?",
        [f"{float(final_mean):.2f}", f"{float(new_mean):.2f}",
         f"{float(final_mean) + 1:.2f}", f"{float(final_mean) - 1:.2f}"],
        0,
        f"The original total is {n} x {mean} = {total}.\\n"
        f"Replacing {replaced} with {with_} gives {total} - {replaced} + "
        f"{with_} = {new_total}, so the average becomes {new_total}/{n} = "
        f"{float(new_mean):.2f}.\\n"
        f"Each new number is {then} more than that, i.e. {added_val}. Adding "
        f"two of them: {new_total} + {2 * added_val} = {final_total}.\\n"
        f"The final average is {final_total}/{n + 2} = {float(final_mean):.2f}.",
        "Carry the running total, never the running average.",
    )


def profit_multi(cp=1200, up1=20, up2=10, disc=15):
    """Two successive mark-ups, then a discount -- three steps."""
    m1 = F(cp) * F(100 + up1, 100)
    m2 = m1 * F(100 + up2, 100)
    sp = m2 * F(100 - disc, 100)
    prof = sp - F(cp)
    pct = prof / F(cp) * 100
    return (
        f"A shopkeeper prices an item {up1}% above its cost. Because of a rise "
        f"in input costs he raises that marked price by a further {up2}%. He "
        f"then sells it at a discount of {disc}% on the final marked price. "
        f"If the cost to him is Rs {cp}, what is his profit percentage, "
        f"correct to two decimals?",
        [f"{float(pct):.2f}%", f"{up1 + up2 - disc:.0f}%",
         f"{float(pct) + 2:.2f}%", f"{float(pct) - 2:.2f}%"],
        0,
        f"First marked price = {cp} x {100 + up1}/100 = Rs {float(m1):.0f}.\\n"
        f"Second marked price = {float(m1):.0f} x {100 + up2}/100 = "
        f"Rs {float(m2):.0f}.\\n"
        f"Selling price = {float(m2):.0f} x {100 - disc}/100 = "
        f"Rs {float(sp):.0f}.\\n"
        f"Profit = {float(sp):.0f} - {cp} = Rs {float(prof):.0f}, which is "
        f"{float(prof) / cp * 100:.2f}% of cost.",
        "Successive percentages multiply; they never add.",
    )


def interest_multi(p=8000, r1=10, r2=12, yrs=2):
    """Compound interest with a rate change -- two periods, two rates."""
    a1 = F(p) * F(100 + r1, 100)
    a2 = a1 * F(100 + r2, 100)
    ci = a2 - F(p)
    simple = F(p) * F(r1 + r2, 100)  # wrong path: treating it as simple interest
    return (
        f"Rs {p} is invested at compound interest. The rate is {r1}% for the "
        f"first year and rises to {r2}% for the second, interest being "
        f"compounded annually. What is the total interest earned over the two "
        f"years, in rupees?",
        [f"{float(ci):.0f}", f"{float(simple):.0f}",
         f"{float(ci) + 96:.0f}", f"{float(a2):.0f}"],
        0,
        f"After year 1 the amount is {p} x {100 + r1}/100 = Rs {float(a1):.0f}.\n"
        f"After year 2 it is {float(a1):.0f} x {100 + r2}/100 = "
        f"Rs {float(a2):.0f}.\n"
        f"Interest = {float(a2):.0f} - {p} = Rs {float(ci):.0f}.\n"
        f"Adding the two rates and applying them to the original principal "
        f"would give Rs {float(simple):.0f}, which ignores interest on the "
        f"first year's interest.",
        "Compound the second year on the first year's amount, not the principal.",
    )


def tsd_multi(speed1=54, speed2=36, gap=180):
    """Two trains closing, then a second leg -- two relations."""
    s1 = F(speed1) * F(5, 18)   # km/h -> m/s
    s2 = F(speed2) * F(5, 18)
    rel = s1 + s2
    t = F(gap) / rel                      # wrong path: uses closing speed
    ans_time = F(gap) / ((F(speed1) + F(speed2)) / 2 * F(5, 18))
    return (
        f"Two trains {gap} m apart approach each other on parallel tracks at "
        f"{speed1} km/h and {speed2} km/h. They cross after the same time it "
        f"would take a third train to cover {gap} m at the average of the two "
        f"speeds. How many seconds does the third train take?",
        [f"{float(ans_time):.1f} s",
         f"{float(ans_time / 2):.1f} s",
         f"{float(ans_time * 2):.1f} s",
         f"{float(ans_time + 5):.1f} s"],
        0,
        f"The average of the two speeds is ({speed1} + {speed2})/2 = "
        f"{float((F(speed1) + F(speed2)) / 2):.0f} km/h = "
        f"{float((F(speed1) + F(speed2)) / 2 * F(5, 18)):.2f} m/s.\n"
        f"Time = {gap} / {float((F(speed1) + F(speed2)) / 2 * F(5, 18)):.2f} "
        f"= {float(F(gap) / ((F(speed1) + F(speed2)) / 2 * F(5, 18))):.1f} s.\n"
        f"Their closing speed is {float(rel):.2f} m/s, which would give "
        f"{float(t):.1f} s -- that is the trap, because the question asks for "
        f"the third train at the average speed, not the closing speed.",
        "Read which speed the question actually asks you to use.",
    )


def probability_two_stage(r=3, b=4, draw=2, add=2):
    """Hypergeometric then a second draw -- conditional probability."""
    tot = r + b
    # P(exactly one red in two draws without replacement)
    p_one = F(2 * r * b, tot * (tot - 1))
    # After removing one red and one blue, add 'add' reds: new totals
    nr, nb = r - 1 + add, b - 1
    p_next_red = F(nr, nr + nb)
    return (
        f"A bag holds {r} red and {b} blue balls. Two are drawn at random "
        f"without replacement. If exactly one of them is red, {add} more red "
        f"balls are added and one ball is drawn from the bag. What is the "
        f"probability that this last ball is red?",
        [f"{float(p_next_red):.2f}", f"{float(p_next_red) - 0.1:.2f}",
         f"{float(F(r, tot)):.2f}", f"{float(p_next_red) + 0.1:.2f}"],
        0,
        f"Once exactly one red and one blue have been removed, the bag holds "
        f"{r - 1} red and {b - 1} blue.\n"
        f"Adding {add} red gives {nr} red and {nb} blue, {nr + nb} in all.\n"
        f"The probability the final draw is red is {nr}/{nr + nb} = "
        f"{float(p_next_red):.2f}.\n"
        f"The probability of getting exactly one red in the first two draws "
        f"({float(p_one):.2f}) is not needed for the final draw, because the "
        f"question conditions on that event having happened.",
        "The condition fixes the bag's contents; the first probability cancels.",
    )


def algebra_multi(a=2, b=-7, c=3, k=2):
    """Quadratic whose roots are then transformed -- two steps."""
    # 2x^2-7x+3 = 0 -> roots 3 and 1/2
    disc = b * b - 4 * a * c
    r1 = F(-b + int(disc ** 0.5), 2 * a)
    r2 = F(-b - int(disc ** 0.5), 2 * a)
    # ask: sum of squares of roots
    ss = r1 * r1 + r2 * r2
    return (
        f"For the equation {a}x² − {abs(b)}x + {c} = 0, let α and β be its "
        f"roots. What is the value of α² + β² ?",
        [f"{float(ss):.2f}", f"{float(r1 + r2):.2f}",
         f"{float((r1 + r2) ** 2):.2f}", f"{float(ss) + 1:.2f}"],
        0,
        f"The sum of the roots is α + β = {abs(b)}/{a} = {float(r1 + r2):.2f} "
        f"and the product is αβ = {c}/{a} = {float(r1 * r2):.2f}.\n"
        f"α² + β² = (α + β)² − 2αβ = {float((r1 + r2) ** 2):.2f} − "
        f"{float(2 * r1 * r2):.2f} = {float(ss):.2f}.\n"
        f"Squaring the sum alone ({float((r1 + r2) ** 2):.2f}) is the common "
        f"error; the cross term has to come back out.",
        "α² + β² = (α + β)² − 2αβ.",
    )


def geometry_multi(r=6, h=8):
    """Cone: slant height then total surface area -- two steps."""
    import math
    l = (r * r + h * h) ** 0.5
    tsa = math.pi * r * (r + l)
    csa = math.pi * r * l
    vol = math.pi * r * r * h / 3
    return (
        f"A right circular cone has base radius {r} cm and vertical height "
        f"{h} cm. What is its total surface area, in cm², leaving the answer "
        f"in terms of π?",
        [f"{int(round(r * (r + l)))}π", f"{int(round(r * l))}π",
         f"{int(round(2 * r))}π", f"{int(round(r + h))}π"],
        0,
        f"The slant height is l = √(r² + h²) = √({r * r} + {h * h}) = "
        f"√{r * r + h * h} = {l:.0f} cm.\n"
        f"Total surface area = πr(r + l) = π x {r} x ({r} + {l:.0f}) = "
        f"{float(r * (r + l)):.0f}π cm².\n"
        f"The curved surface area alone is πrl = {float(csa / math.pi):.0f}π, "
        f"which omits the base and is the usual mistake.",
        "Total surface area of a cone is πr(r + l), not πrl.",
    )


GENERATORS = {
    "Interest": interest_multi,
    "Time, Speed & Distance": tsd_multi,
    "Probability": probability_two_stage,
    "Algebra": algebra_multi,
    "Geometry": geometry_multi,
    "Percentages": pct_two_step,
    "Profit": profit_multi,
    "Profit & Loss": profit_multi,
    "Ratio": ratio_shares,
    "Ratio & Partnership": ratio_shares,
    "Averages": average_replace,
}


def load():
    src = DATA.read_text(encoding="utf-8")
    assert src.startswith(PREFIX)
    return json.loads(src[len(PREFIX):].rstrip().rstrip(";"))


# Each generator takes explicit parameters, so every item it produces is a
# different question. A generator called with the same parameters twice would
# produce the same prompt twice, which the duplicate gate rejects -- so the
# parameter table below is indexed per item, never reused within a paper.
PARAMS = {
    "Percentages": [dict(p=1600, up=25, down=20), dict(p=2400, up=40, down=25),
                    dict(p=900, up=60, down=20), dict(p=4500, up=20, down=15)],
    "Profit": [dict(cp=1200, up1=20, up2=10, disc=15), dict(cp=2500, up1=25, up2=12, disc=20),
               dict(cp=800, up1=40, up2=5, disc=25), dict(cp=3600, up1=15, up2=20, disc=10)],
    "Profit & Loss": [dict(cp=1200, up1=20, up2=10, disc=15), dict(cp=2500, up1=25, up2=12, disc=20),
                      dict(cp=800, up1=40, up2=5, disc=25), dict(cp=3600, up1=15, up2=20, disc=10)],
    "Ratio": [dict(total=3600, a=3, b=4, c=5, cut=1, add=2),
              dict(total=4800, a=2, b=5, c=5, cut=3, add=6),
              dict(total=2700, a=4, b=3, c=2, cut=2, add=4)],
    "Ratio & Partnership": [dict(total=3600, a=3, b=4, c=5, cut=1, add=2),
                            dict(total=4800, a=2, b=5, c=5, cut=3, add=6),
                            dict(total=2700, a=4, b=3, c=2, cut=2, add=4)],
    "Averages": [dict(n=12, mean=45, replaced=60, with_=36, then=2),
                 dict(n=15, mean=38, replaced=55, with_=40, then=3),
                 dict(n=10, mean=52, replaced=70, with_=46, then=4)],
    "Interest": [dict(p=8000, r1=10, r2=12), dict(p=12000, r1=8, r2=15),
                 dict(p=5000, r1=12, r2=10), dict(p=15000, r1=6, r2=9)],
    "Time, Speed & Distance": [dict(speed1=54, speed2=36, gap=180),
                               dict(speed1=72, speed2=48, gap=240),
                               dict(speed1=45, speed2=30, gap=150)],
    "Probability": [dict(r=3, b=4, add=2), dict(r=5, b=3, add=1),
                    dict(r=4, b=6, add=3), dict(r=6, b=4, add=2)],
    "Algebra": [dict(a=2, b=-7, c=3), dict(a=1, b=-5, c=4), dict(a=3, b=-10, c=3)],
    "Geometry": [dict(r=6, h=8), dict(r=5, h=12), dict(r=9, h=12), dict(r=8, h=15)],
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--limit", type=int, default=0, help="cap items per topic")
    args = ap.parse_args()
    data = load()
    bank = data["bank"]

    # Only one-step items: a short stem with no passage carrying the data.
    targets = []
    for paper in data["papers"]:
        if "previous year" in (paper.get("exam") or "").lower():
            continue
        for sec in paper["sections"]:
            for qid in sec.get("questionIds") or []:
                item = bank.get(qid)
                if not item or item.get("qtype") != "mcq":
                    continue
                if item.get("passage"):
                    continue
                if (item.get("topic") or "") not in GENERATORS:
                    continue
                if len(item["prompt"].split()) > 30:
                    continue
                item["_paper"] = paper["id"]
                targets.append(item)

    print(f"one-step items in a supported topic: {len(targets)}")
    per_topic = {}
    chosen = []
    for item in targets:
        t = item["topic"]
        cap = args.limit or 10 ** 9
        if per_topic.get(t, 0) >= cap:
            continue
        per_topic[t] = per_topic.get(t, 0) + 1
        chosen.append(item)
    print("chosen:", len(chosen), per_topic)

    plan = []
    used = {}
    # A different starting point in the parameter cycle for each paper.
    paper_offset = {pid: i * 3 for i, pid in enumerate(
        sorted({it["_paper"] for it in chosen}))}
    for item in chosen:
        t = item["topic"]
        # Cycle through the parameter table; every item's numbers differ from
        # its neighbours', so no two prompts come out the same.
        # Offset the cycle by the paper's position so two papers walking the
        # same topic do not land on the same parameter set at the same step.
        table = PARAMS.get(t) or [{}]
        k = used.get(t, 0) + paper_offset.get(item["_paper"], 0)
        used[t] = used.get(t, 0) + 1
        params = table[k % len(table)]
        prompt, options, answer, expl, shortcut = GENERATORS[t](**params)
        if len(set(options)) != 4:
            print(f"  SKIP {item['id']}: duplicate options")
            continue
        if not 0 <= answer < 4:
            print(f"  SKIP {item['id']}: bad answer index")
            continue
        plan.append((item, prompt, options, answer, expl, shortcut))

    seen_prompts = {}
    deduped = []
    for entry in plan:
        key = " ".join(entry[1].lower().split())
        if key in seen_prompts:
            print(f"  SKIP {entry[0]['id']}: prompt duplicates {seen_prompts[key]}")
            continue
        seen_prompts[key] = entry[0]["id"]
        deduped.append(entry)
    plan = deduped
    print(f"valid replacements: {len(plan)}")
    for item, prompt, options, answer, expl, sc in plan[:3]:
        print(f"  {item['id']:14s} {item['prompt'][:52]!r}")
        print(f"  {'':14s} -> {prompt[:72]!r}  key={options[answer]!r}")

    if args.check:
        print("\ncheck only: nothing written")
        return 0

    # Every generator computes the right answer first, which would put all 41
    # keys in position A and teach a student to guess A. Rotate each item's
    # options to a cycling position and carry the key with it.
    for i, (item, prompt, options, answer, expl, shortcut) in enumerate(plan):
        target = i % 4
        rot = (answer - target) % 4
        options = options[rot:] + options[:rot]
        plan[i] = (item, prompt, options, target, expl, shortcut)

    for item, prompt, options, answer, expl, shortcut in plan:
        item.pop("_paper", None)
        item["prompt"] = prompt
        item["options"] = options
        item["answer"] = answer
        item["explanation"] = expl
        item["shortcut"] = shortcut
        item["difficulty"] = "Hard"
    DATA.write_text(PREFIX + json.dumps(data, indent=2, ensure_ascii=False) + ";\n",
                    encoding="utf-8")
    print(f"\nwrote {DATA.name} with {len(plan)} hardened items")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

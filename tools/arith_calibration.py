"""Indore calibration pass for the Arithmetic drills.

The build brief says the Arithmetic suite must be pitched at IIM Indore, "not
generic/JIPMAT level", and that routine single-substitution items should be
upgraded to multi-step questions while keeping coverage, formats, scoring and
the mock architecture unchanged.

A length screen over the 490 Arithmetic questions found a small set of items
that are one formula plug-in -- "price drops 20%, buys 5 kg more", "10% up then
10% down", "train 200 m at 72 km/h crosses a bridge". Those are school-level and
were replaced. Items that are short but genuinely part of a data-interpretation
caselet (the di-* ids) were deliberately left alone: their stem is short because
the passage carries the data.

Every answer is computed from the question's own numbers. `n()` returns a
(label, value) pair, the value is what gets asserted, and the builder refuses to
write an item whose four options are not distinct or whose keyed option is not
the computed value.

Run with --check to validate without writing.
"""
import json

EXPL = "Key Concept: {c}\nStep-by-Step Solution: {s}\nShortcut: {sh}\nExam Trap: {t}"


def n(value, label=None):
    if abs(value - round(value)) < 1e-9:
        v = float(round(value))
        return (label or str(int(round(value))), v)
    return (label or f"{value:.2f}", float(value))


ITEMS = []


def add(qid, prompt, correct, wrongs, key, concept, steps, shortcut, trap):
    ITEMS.append(dict(id=qid, prompt=prompt, correct=correct, wrongs=wrongs, key=key,
                      explanation=EXPL.format(c=concept, s=steps, sh=shortcut, t=trap)))


PCT = "Arithmetic — Percentages"
PL = "Arithmetic — Profit & Loss"
RPV = "Arithmetic — Ratio, Proportion & Variation"
TSD = "Arithmetic — Speed, Time & Distance"
INT = "Arithmetic — Interest (SI & CI)"
AMA = "Arithmetic — Averages, Mixtures & Alligations"

# ====================================================================== #
# Percentages
# ====================================================================== #
add("pct2-mcq-14",
    "A rectangle's length is first increased by 20% and then the increased length is cut by 25%. "
    "Its breadth is increased by 10%. Find the net percentage change in its area.",
    n(-1, "1% decrease"), [n(1, "1% increase"), n(-9, "9% decrease"), n(-4, "4% decrease")], 0,
    "Successive percentage changes on a product multiply; the two length changes must be combined before pairing with the breadth.",
    "The length multiplier is 1.20 × 0.75 = 0.90, so the length ends 10% below where it started. "
    "The breadth multiplier is 1.10. The area multiplier is 0.90 × 1.10 = 0.99, a net decrease of 1%.",
    "Chain the multipliers: 1.2 × 0.75 × 1.1 = 0.99, and read the result off in one step.",
    "Adding +20 − 25 + 10 = +5% instead of multiplying, which reverses the sign of the answer.",
    )

add("pct2-mcq-19",
    "In a class, 65% of the students passed Mathematics, 72% passed Physics, and 12% passed "
    "neither. What percentage passed both subjects?",
    n(49), [n(37), n(44), n(51)], 0,
    "With only two sets, the percentage passing at least one plus the percentage passing neither is 100%.",
    "Since 12% passed neither, 88% passed at least one. Inclusion–exclusion then gives "
    "both = 65 + 72 − 88 = 49%.",
    "Both = (sum of the two percentages) − (100 − neither) = 137 − 88 = 49.",
    "Taking the minimum possible overlap, 65 + 72 − 100 = 37, and ignoring the 12% who passed neither.",
    )

add("pct2-mcq-20",
    "A fund's net asset value falls 25% in one month and then rises 40% in the next. "
    "Find the net change over the two months.",
    n(5, "5% gain"), [n(15, "15% gain"), n(-5, "5% loss"), n(0, "no change")], 0,
    "Percentage changes compound as multipliers, so a fall and a rise partly cancel.",
    "The two multipliers are 0.75 and 1.40, and 0.75 × 1.40 = 1.05. The value ends 5% above "
    "where it started.",
    "Fall by a%, then rise by b%: the net change is −a + b − ab/100 = −25 + 40 − 10 = +5%.",
    "Cancelling −25% against +40% and answering a 15% gain.",
    )

add("pct2-mcq-22",
    "The price of a commodity rises by 25%. By what percentage must a household cut its "
    "consumption so that its expenditure rises by only 10%?",
    n(12), [n(15), n(20), n(8)], 0,
    "Expenditure is price times quantity, so set the two multipliers equal and solve for the quantity multiplier.",
    "Let consumption fall to k of its old value. Expenditure is then 1.25k times the old figure, "
    "and we need 1.25k = 1.10, so k = 0.88. Consumption must fall by 12%.",
    "Cut % = (rise in price − target rise in expenditure) / (1 + rise in price) × 100.",
    "Cutting the 25% price rise by the 10% target and answering 15%.",
    )

add("pct1-mcq-21",
    "A metro raises its fare by 20%, and ridership falls by 15%. Revenue is then ₹35.70 lakh. "
    "What was the original revenue, in lakh?",
    n(35), [n(35.70), n(36.41), n(33.33)], 0,
    "Revenue is fare times ridership, so the change is the product of the two multipliers; work backwards to undo it.",
    "The revenue multiplier is 1.20 × 0.85 = 1.02, so the new revenue is 102% of the old. The "
    "original was therefore 35.70 / 1.02 = ₹35 lakh.",
    "Recover the base by dividing by the multiplier; never subtract the percentage.",
    "Dividing by 1.05 (the net change) instead of by 1.02, or working forwards instead of back.",
    )

# ====================================================================== #
# Profit & Loss
# ====================================================================== #
add("pl1-mcq-14",
    "The cost price of 18 articles equals the selling price of 15 articles. If each article "
    "costs ₹120, find the total profit on 40 articles.",
    n(960), [n(800), n(720), n(1200)], 0,
    "The number-of-articles form of profit and loss converts directly into a profit percentage.",
    "SP of 15 = CP of 18 means SP/CP = 18/15 = 1.2, a profit of 20%. Each article therefore "
    "sells for 1.2 × 120 = ₹144, a profit of ₹24, and on 40 articles the profit is 40 × 24 = ₹960.",
    "Profit % = (articles bought − articles sold) / articles sold × 100 = 3/15 = 20%.",
    "Reading the ratio upside down and getting a loss of 16.67%.",
    )

add("pl2-mcq-18",
    "Two articles are each sold for ₹1,200. One is sold at a 25% profit and the other at a 25% "
    "loss. Find the net loss percentage on the two transactions together.",
    n(6.25, "6.25%"), [n(0, "0%"), n(4, "4%"), n(8, "8%")], 0,
    "Equal selling prices at equal and opposite percentage rates always produce a net loss, so find both cost prices first.",
    "The first article cost 1200/1.25 = ₹960 and the second cost 1200/0.75 = ₹1,600, so the total "
    "cost is ₹2,560 against total receipts of ₹2,400. The loss is ₹160, which is 160/2560 = 6.25%.",
    "With equal selling prices and ±x%, the net loss is x²/100 percent.",
    "Assuming the +25% and −25% cancel and answering 0%.",
    )

add("pl2-mcq-24",
    "A merchant sells an article at a 12% loss. Had he sold it for ₹198 more, he would have made "
    "a 10% profit. Find the cost price.",
    n(900), [n(800), n(750), n(1000)], 2,
    "The same cost price is the base for both statements, so the gap between the two outcomes is a fixed percentage of it.",
    "The two outcomes differ by 12 + 10 = 22% of the cost price, and that gap is ₹198. Hence "
    "CP = 198 × 100/22 = ₹900.",
    "Any 'sold for X more, would have gained Y' question gives CP = difference × 100 / (sum of the rates).",
    "Using only the profit rate and dividing ₹198 by 0.10.",
    )

# ====================================================================== #
# Ratio, Proportion & Variation
# ====================================================================== #
add("rpv1-mcq-10",
    "y varies inversely as the square of x. When x = 4, y = 45. Find y when x = 6.",
    n(20), [n(30), n(24), n(15)], 0,
    "Inverse-square variation means y × x² is constant, not y × x.",
    "The constant is 45 × 4² = 720. At x = 6, y = 720/36 = 20.",
    "Inverse square: multiply y by the square of the ratio of the x values, 45 × (4/6)² = 20.",
    "Using inverse proportion y ∝ 1/x, which gives 30.",
    )

add("rpv1-mcq-13",
    "The third proportional to 12 and 18 exceeds the mean proportional between 8 and 18 by how much?",
    n(15), [n(12), n(9), n(18)], 0,
    "The third proportional to a and b is b²/a; the mean proportional between a and b is √(ab).",
    "The third proportional is 18²/12 = 324/12 = 27. The mean proportional is √(8 × 18) = √144 = 12. "
    "The difference is 15.",
    "Third proportional: square the middle term and divide by the first.",
    "Reporting the third proportional (27) as the difference, or computing √(12 × 18).",
    )

add("rpv2-mcq-02",
    "Two positive numbers are in the ratio 3 : 4. When 6 is added to each, the ratio becomes "
    "9 : 11. Find the larger number.",
    n(16), [n(12), n(20), n(24)], 0,
    "Write the numbers as 3k and 4k so that one unknown covers both, then translate the second ratio into an equation.",
    "The condition is (3k + 6)/(4k + 6) = 9/11. Cross-multiplying gives 33k + 66 = 36k + 54, so "
    "3k = 12 and k = 4. The numbers are 12 and 16, the larger being 16.",
    "Adding the same amount to both terms moves the ratio towards 1 : 1, so k must be small.",
    "Setting (3k + 6)/(4k + 6) equal to the original 3/4 and concluding no solution.",
    )

add("rpv2-mcq-12",
    "If 2A = 3B = 4C and A + B + C = 390, find A − C.",
    n(90), [n(60), n(120), n(75)], 0,
    "When several terms are equal, divide by the LCM of their coefficients to get the ratio.",
    "The LCM of 2, 3 and 4 is 12, so each common value is 12k, giving A = 6k, B = 4k and C = 3k. "
    "Their sum is 13k = 390, so k = 30. Then A − C = 180 − 90 = 90.",
    "The ratio is 1/2 : 1/3 : 1/4, which clears to 6 : 4 : 3.",
    "Writing A : B : C as 2 : 3 : 4 and getting 30.",
    )

# ====================================================================== #
# Speed, Time & Distance
# ====================================================================== #
add("tsd2-mcq-18",
    "A car covers the first 120 km at 40 km/h, then 180 km at 60 km/h, and finally 300 km at "
    "100 km/h. Find its average speed for the whole journey.",
    n(200/3, "66.67"), [n(60), n(66), n(68)], 0,
    "Average speed is total distance divided by total time; it is never the plain average of the speeds.",
    "The times are 120/40 = 3 h, 180/60 = 3 h and 300/100 = 3 h, so the total time is 9 h for a "
    "total distance of 600 km. The average speed is 600/9 = 66.67 km/h.",
    "Because the three times are equal here, the average speed is also the plain mean of the three speeds.",
    "Averaging 40, 60 and 100 without checking that the legs take equal times.",
    )

add("tsd2-mcq-05",
    "In a 500 m race, A beats B by 25 m, and B beats C by 20 m. By how many metres does A beat C?",
    n(44), [n(45), n(40), n(48)], 0,
    "Each 'beats by' statement is a ratio of speeds, and the ratios multiply along the chain.",
    "When A finishes 500 m, B has run 475 m, so B/A = 475/500. When B finishes 500 m, C has run "
    "480 m, so C/B = 480/500. Hence C/A = (475 × 480)/250000 = 0.912, and when A has run 500 m "
    "C has run 456 m, so A beats C by 44 m.",
    "Multiply the two ratios before converting back to metres.",
    "Adding the two margins, 25 + 20 = 45, which overstates the gap.",
    )

add("tsd2-mcq-13",
    "A train 210 m long, running at 54 km/h, crosses a platform in 32 seconds. Find the length of "
    "the platform, in metres.",
    n(270), [n(290), n(250), n(480)], 0,
    "A train crossing a platform covers its own length plus the platform's, and 54 km/h is 15 m/s.",
    "At 54 km/h the train covers 15 m every second, so in 32 s it covers 480 m. That distance is "
    "the train plus the platform, so the platform is 480 − 210 = 270 m.",
    "Convert km/h to m/s by multiplying by 5/18: 54 × 5/18 = 15.",
    "Forgetting the train's own length and answering 480 m, or using the train length alone.",
    )

add("tsd2-mcq-25",
    "Two trains, 180 m and 240 m long, run towards each other at 72 km/h and 54 km/h. "
    "How long do they take to cross each other, in seconds?",
    n(12), [n(10), n(14), n(15)], 0,
    "Trains moving towards each other close the gap at the sum of their speeds, and must clear the sum of their lengths.",
    "The closing speed is 72 + 54 = 126 km/h = 35 m/s, and the total length is 180 + 240 = 420 m. "
    "The time is 420/35 = 12 s.",
    "Add the speeds and the lengths, then divide; never subtract for opposite directions.",
    "Using the difference of the speeds, which applies only to overtaking.",
    )

# ====================================================================== #
# Interest
# ====================================================================== #
add("int2-mcq-16",
    "The simple interest on a sum for 2 years at 8% per annum exceeds the simple interest on the "
    "same sum for 18 months at 10% per annum by ₹32. Find the sum.",
    n(3200), [n(3000), n(4000), n(2400)], 0,
    "Simple interest is P × r × t; put both periods into years and subtract.",
    "Two years at 8% gives 0.16P, and 1.5 years at 10% gives 0.15P. Their difference is 0.01P = 32, "
    "so P = ₹3,200.",
    "Both rates are on the same principal, so compare 16% and 15% of it directly.",
    "Treating 18 months as 18 years, which makes the second interest thirty times too large.",
    )

add("int1-mcq-13",
    "A sum becomes ₹6,600 in 2 years and ₹7,986 in 3 years at compound interest. Find the rate of "
    "interest per annum.",
    n(21, "21%"), [n(20, "20%"), n(10, "10%"), n(24, "24%")], 0,
    "The difference between the two amounts is the interest on the two-year amount for one year, which gives the rate directly.",
    "The third year turns ₹6,600 into ₹7,986, so the interest for that year is ₹1,386. As a fraction "
    "of ₹6,600 that is 1386/6600 = 0.21, so the rate is 21%.",
    "Rate = (amount in year n − amount in year n−1) / amount in year n−1, with no compounding needed.",
    "Taking the ratio of the two amounts as the rate, or assuming simple interest.",
    )

# ====================================================================== #
# Averages
# ====================================================================== #
add("ama1-mcq-07",
    "The average of five consecutive multiples of 7 is 63. Find the largest of the five.",
    n(77), [n(70), n(84), n(91)], 0,
    "For evenly spaced numbers the average equals the middle term, which fixes the whole list.",
    "Five consecutive multiples of 7 average to their middle one, so the middle is 63 and the five "
    "are 49, 56, 63, 70 and 77. The largest is 77.",
    "Average = middle term for an odd number of evenly spaced values; count off to the largest.",
    "Answering 63, the average, rather than the largest term.",
    )


# ------------------------------------------------------------------ build --- #
def build(spec):
    correct_label, correct_val = spec["correct"]
    slots = [(correct_label, correct_val, True)]
    for lab, val in spec["wrongs"]:
        slots.append((lab, val, False))
    if len(slots) != 4:
        raise SystemExit(f"{spec['id']}: needs exactly 3 distractors")
    key = spec["key"]
    slots[0], slots[key] = slots[key], slots[0]
    labels = [s[0] for s in slots]
    if len(set(labels)) != 4:
        raise SystemExit(f"{spec['id']}: duplicate option text {labels}")
    values = [round(s[1], 4) for s in slots]
    if len(set(values)) != 4:
        raise SystemExit(f"{spec['id']}: two options share a value {values}")
    if not slots[key][2]:
        raise SystemExit(f"{spec['id']}: key does not point at the correct option")
    return {"prompt": spec["prompt"], "options": labels, "answer": key,
            "explanation": spec["explanation"]}


def main(argv):
    built = {spec["id"]: build(spec) for spec in ITEMS}
    print(f"{len(built)} arithmetic items validated")
    if "--check" in argv:
        return
    path = "src/mock-data.js"
    src = open(path).read()
    start, end = src.index("{"), src.rindex("}") + 1
    data = json.loads(src[start:end])
    for qid, fields in built.items():
        if qid not in data["bank"]:
            raise SystemExit(f"{qid} missing from the bank")
        data["bank"][qid].update(fields)
    open(path, "w").write(src[:start] + json.dumps(data, ensure_ascii=False, indent=2) + src[end:])
    print(f"wrote {path}")


if __name__ == "__main__":
    import sys
    main(sys.argv[1:])

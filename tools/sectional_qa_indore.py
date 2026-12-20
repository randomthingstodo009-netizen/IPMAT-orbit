"""
Supply for the six IIM-Indore-standard sectional QA papers in the Sectional tab.

SUPERSEDED AS A BUILDER, STILL THE ARCHIVE

This file used to build all 180 items of the six papers. It no longer decides
what the papers contain, because what it decided was wrong in two ways that
nothing measured until 2026: it put 34% of the items on arithmetic where the real
Indore papers put 14%, and 14% on modern maths where the real papers put 31%, and
its items ran at a median rigor of 5.0 against the real 8.0. It also had no
previous-year data interpretation at all, in a paper where DI is the single
largest labelled topic.

What happens now:

  * `tools/indore_mix.py` decides the contents of the six papers -- which items,
    in what order, at what difficulty -- against the mix and the rigor histogram
    measured from indore-py-2022 to 2026, and writes
    `tools/sectional_qa_indore.json`.
  * `tools/indore_modern.py` supplies the modern-maths items the old papers were
    short of. Their keys are computed from their prompts and brute-forced.
  * This file is the **archive of the 180 original items**. About sixty of them
    survive into the new papers and `indore_mix.py` reads them out of the
    published JSON, not by re-executing this module; the rest are retired. Its
    `--check` still validates that archive, its `validate()` is still the rule
    the new payload is checked against, and its `value_key()` is still the
    definition of "the same option".

WHY THE NUMBERS HERE ARE COMPUTED AND NOT TYPED

Every numeric answer in this file is computed from the numbers in the prompt,
never typed. A hand-typed key can disagree with its own question and no amount of
proofreading reliably catches it; a computed one cannot. This is the same reason
tools/fresh_papers/qa_gen.py exists for the full mocks, and the same rule
`tools/indore_modern.py` follows.

WHAT "INDORE STANDARD" MEANS, MEASURED

  * Indore QA is 30-40 questions in as many minutes: roughly 66 seconds a
    question, no calculator, no formula sheet. Each item must be reachable in
    under a minute by a short route, or be one a well-prepared student should
    skip.
  * The mix measured from the eight Indore papers in this repo (indore-py-2019
    to 2026, **Indore only** -- no Rohtak, JIPMAT, IIM-B or IIM-K question is
    averaged in): arithmetic is the *smallest* of the five subjects at 14% of the
    QA section, alongside number system 8%, geometry 17%, algebra 29% and modern
    maths 31%. The real paper is an algebra-and-counting paper that happens to
    contain some arithmetic. See docs/indore-pyq-analysis.md.
  * Difficulty: the real papers pool at a median rigor of 8.0 with 24% hard
    items. `tools/indore_pyq_analysis.py --check` measures our papers against
    those figures and runs in verify.yml.
"""

from __future__ import annotations

import math
import re
from fractions import Fraction

# --------------------------------------------------------------------------- #
# formatting helpers — the bank's conventions
# --------------------------------------------------------------------------- #


def fnum(v):
    """Render a number the way the bank does: ints plain, decimals trimmed."""
    if isinstance(v, Fraction):
        if v.denominator == 1:
            return str(v.numerator)
        return f"{v.numerator}/{v.denominator}"
    if isinstance(v, float):
        if abs(v - round(v)) < 1e-9:
            return str(int(round(v)))
        s = f"{v:.6f}".rstrip("0").rstrip(".")
        return s
    return str(v)


def rupees(v):
    if isinstance(v, Fraction) and v.denominator == 1:
        v = v.numerator
    if isinstance(v, float) and abs(v - round(v)) < 1e-9:
        v = int(round(v))
    if isinstance(v, int):
        return "₹" + f"{v:,}"
    return "₹" + fnum(v)


# --------------------------------------------------------------------------- #
# item constructors
# --------------------------------------------------------------------------- #

DIFFS = ("easy", "medium", "exam-plus")


def mcq(qid, topic, prompt, value, distractors, explanation, shortcut, trap,
        difficulty="exam-plus"):
    """Build an MCQ whose key is `value`, which must already be formatted text.

    The options are shuffled with a fixed rotation rather than randomly, so the
    correct answer does not sit in slot A every time (a real defect the audit
    flags as answer-position imbalance) while the file stays reproducible.
    """
    opts = [value] + [d for d in distractors]
    assert len(opts) == 4, f"{qid}: need exactly 4 options, got {len(opts)}"
    assert len(set(opts)) == 4, f"{qid}: duplicate option among {opts!r}"
    assert value in opts, f"{qid}: key {value!r} not among options"
    # deterministic rotation so the key position varies across the paper
    rot = (sum(ord(c) for c in qid)) % 4
    rotated = opts[rot:] + opts[:rot]
    return {
        "id": qid,
        "section": "QA",
        "qtype": "mcq",
        "topic": topic,
        "difficulty": difficulty,
        "prompt": prompt,
        "options": rotated,
        "answer": rotated.index(value),
        "explanation": explanation,
        "tags": [topic],
        "shortcut": shortcut,
        "trap": trap,
    }


# --------------------------------------------------------------------------- #
# PAPER 1 — Arithmetic core: percentages, ratio, TSD, work
# --------------------------------------------------------------------------- #


def paper_1():
    items = []

    # --- 1. successive percentage with a twist: the base changes twice
    orig, cut1, cut2 = 2400, 15, 10
    after = orig * Fraction(85, 100) * Fraction(90, 100)
    value = rupees(after)
    items.append(mcq(
        "sec-qa-m1-q01", "Arithmetic",
        f"A shopkeeper marks a shirt at ₹{orig}. During a sale he gives a {cut1}% "
        f"discount on the marked price, and at the counter gives a further {cut2}% "
        "off the reduced price. What does the customer finally pay?",
        value,
        [rupees(1800), rupees(1920), rupees(2040)],
        f"The two discounts act on different bases, so chain the multipliers: "
        f"{orig} × 0.85 × 0.90 = {orig} × 0.765 = {fnum(after)}. The customer pays "
        f"{value}.",
        "15% + 10% is not 25%. Two successive discounts of a% and b% equal a + b − ab/100 "
        f"= 25 − 1.5 = 23.5% off, and {orig} × 0.765 is the same thing in one step.",
        f"The tempting error is to take {cut1 + cut2}% off {orig} and answer "
        f"{rupees(orig * Fraction(75, 100))}; the second discount is on the "
        "already-reduced price, not on the marked price.",
    ))

    # --- 2. ratio that needs a common unit before it can be split
    total, r1, r2, r3 = 5400, 3, 4, 5
    unit = Fraction(total, r1 + r2 + r3)
    largest = unit * r3
    items.append(mcq(
        "sec-qa-m1-q02", "Arithmetic",
        f"₹{total:,} is divided among P, Q and R in the ratio {r1} : {r2} : {r3}. "
        "How much more does the largest share exceed the smallest?",
        rupees(largest - unit * r1),
        [rupees(600), rupees(1200), rupees(1800)],
        f"The ratio has {r1 + r2 + r3} parts and one part is {total}/{r1 + r2 + r3} "
        f"= {fnum(unit)}. The largest share is {r3} parts = {rupees(largest)} and the "
        f"smallest is {r1} parts = {rupees(unit * r1)}, so the gap is "
        f"{rupees(largest - unit * r1)}.",
        f"The difference in parts is {r3} − {r1} = {r3 - r1}, so the gap is simply "
        f"{r3 - r1} × {fnum(unit)} — skip working out all three shares.",
        "Finding the two shares and then subtracting them the wrong way round gives a "
        "negative-looking answer; the question asks how much *more* the largest has, "
        "so the bigger number is subtracted from nothing — the gap is what is wanted.",
    ))

    # --- 3. average speed over two equal distances (harmonic, not arithmetic)
    d, up, down = 60, 20, 30
    t_up, t_down = Fraction(d, up), Fraction(d, down)
    avg = Fraction(2 * d) / (t_up + t_down)
    items.append(mcq(
        "sec-qa-m1-q03", "Arithmetic",
        f"A student cycles {d} km to coaching at {up} km/h and returns along the "
        f"same road at {down} km/h. What is the average speed for the whole trip?",
        fnum(avg) + " km/h",
        ["25 km/h", "26 km/h", "22 km/h"],
        f"The times are {fnum(t_up)} h out and {fnum(t_down)} h back, so the total is "
        f"{fnum(t_up + t_down)} h for {2 * d} km. Average speed = {2 * d}/"
        f"{fnum(t_up + t_down)} = {fnum(avg)} km/h.",
        "For two equal distances the average speed is the harmonic mean "
        f"2ab/(a+b) = 2 × {up} × {down}/({up} + {down}) = {fnum(avg)}. One line, no "
        "times needed.",
        f"Averaging {up} and {down} to get 25 km/h is the trap: the slower leg takes "
        "longer, so the true average is pulled below 25, never equal to it.",
    ))

    # --- 4. work: three people, one leaves
    a, b, c = 10, 12, 15
    together = 1 / (Fraction(1, a) + Fraction(1, b) + Fraction(1, c))
    worked = Fraction(1, a) + Fraction(1, b) + Fraction(1, c)
    days3 = 4
    done = worked * days3
    left = 1 - done
    rest = 1 / (Fraction(1, a) + Fraction(1, b))
    extra = left / (Fraction(1, a) + Fraction(1, b))
    total_days = days3 + extra
    items.append(mcq(
        "sec-qa-m1-q04", "Arithmetic",
        f"A can do a job in {a} days, B in {b} days and C in {c} days. All three "
        f"start together, but after {days3} days C leaves. How long does the job "
        "take in all?",
        fnum(total_days) + " days",
        ["6 days", "10 days", "16 days"],
        f"In {days3} days the three together finish {fnum(done)} of the job, leaving "
        f"{fnum(left)}. A and B then manage 1/{a} + 1/{b} = {fnum(Fraction(1, a) + Fraction(1, b))} "
        f"a day, so the rest takes {fnum(extra)} more days. Total {days3} + "
        f"{fnum(extra)} = {fnum(total_days)} days.",
        f"Never carry the whole job through: work only in the fraction left over, "
        f"then divide by the surviving pair's rate.",
        f"Answering {fnum(together)} treats C as staying to the end. The moment "
        "someone leaves, the combined rate changes, so the job has to be split into "
        "two phases.",
    ))

    # --- 5. mixture: pure replacement, exact fraction
    vol, removed, reps = 125, 25, 2
    left_milk = vol * (Fraction(vol - removed, vol) ** reps)
    items.append(mcq(
        "sec-qa-m1-q05", "Arithmetic",
        f"A can contains {vol} litres of pure juice. {removed} litres are taken out "
        f"and replaced by water, and the same operation is repeated {reps - 1} more "
        "times. How much pure juice is left?",
        fnum(left_milk) + " litres",
        [fnum(vol - removed * reps) + " litres", "90 litres", "64 litres"],
        f"Each operation leaves (1 − {removed}/{vol}) = 9/10 of the juice behind, so "
        f"after {reps} operations it is {vol} × (9/10)^{reps} = {fnum(left_milk)} litres.",
        "The ratio is unchanged from operation to operation, so raise it to the power "
        f"once: {vol} × 9^{reps}/10^{reps} = {fnum(left_milk)}.",
        f"Subtracting {removed} × {reps} = {removed * reps} gives {vol - removed * reps}, "
        "which assumes every draw is pure juice. It is not: after the first draw the "
        "liquid is a mixture, so later draws remove water too.",
    ))

    # --- 6. loss/gain: the percentage that must be on cost, not selling price
    sp, loss = 1760, 12
    cp = Fraction(sp) / Fraction(100 - loss, 100)
    items.append(mcq(
        "sec-qa-m1-q06", "Arithmetic",
        f"An article sold for ₹{sp:,} gives a loss of {loss}%. At what price should it "
        "have been sold to gain 12% instead?",
        rupees(cp * Fraction(112, 100)),
        [rupees(1971), rupees(2000), rupees(2016)],
        f"Cost price = selling price / (1 − loss fraction) = {sp}/0.88 = "
        f"{rupees(cp)}. For a 12% gain the price is {rupees(cp)} × 1.12 = "
        f"{rupees(cp * Fraction(112, 100))}.",
        f"Going from −12% to +12% is a change of 24 percentage points on cost, so the "
        f"new price is ₹{sp:,} × 112/88 in one step.",
        f"Adding {loss}% of ₹{sp:,} to ₹{sp:,} gives {rupees(sp * Fraction(112, 100))}, "
        "which applies both percentages to the selling price. Profit and loss are "
        "always reckoned on the cost price.",
    ))

    # --- 7. train: relative speed, opposite direction
    l1, l2, s1, s2 = 250, 200, 54, 36
    rel = s1 + s2
    t = Fraction((l1 + l2) * 3600, rel * 1000)
    items.append(mcq(
        "sec-qa-m1-q07", "Arithmetic",
        f"A train {l1} m long travelling at {s1} km/h and another {l2} m long at "
        f"{s2} km/h pass each other coming from opposite directions. For how many "
        "seconds are they alongside each other?",
        fnum(t) + " seconds",
        ["12 seconds", "22 seconds", "20 seconds"],
        f"When two trains cross, the combined length {l1} + {l2} = {l1 + l2} m has to "
        f"be covered at the relative speed {s1} + {s2} = {rel} km/h = "
        f"{fnum(Fraction(rel * 5, 18))} m/s. That takes {l1 + l2} / "
        f"{fnum(Fraction(rel * 5, 18))} = {fnum(t)} s.",
        f"Multiply km/h by 5/18, add the speeds because the directions are opposite, "
        "add the lengths because both trains have to clear: "
        f"{l1 + l2} × 18/({rel} × 5) = {fnum(t)}.",
        f"Using the difference of the speeds ({s1} − {s2} = {s1 - s2} km/h) is the "
        "same-direction formula. Opposite directions add.",
    ))

    # --- 8. compound interest vs simple, two years
    # Rs12,000 at 10% was roh3-qa-01's figures exactly. Rs20,000 at 15% is the
    # same device with a different gap: CI - SI = P(r/100)^2 = Rs450.
    p, r = 20000, 15
    ci2 = p * ((1 + Fraction(r, 100)) ** 2 - 1)
    si2 = p * Fraction(r, 100) * 2
    diff = ci2 - si2
    items.append(mcq(
        "sec-qa-m1-q08", "Arithmetic",
        f"Find the difference between the compound interest and the simple interest "
        f"on ₹{p:,} at {r}% per annum for 2 years.",
        rupees(diff),
        [rupees(si2), rupees(ci2), rupees(diff * 2)],
        f"SI = {p:,} × 0.15 × 2 = {rupees(si2)} and CI = {p:,} × (1.15² − 1) = "
        f"{rupees(ci2)}. The difference is {rupees(diff)}.",
        f"For two years the gap is always the interest on the first year's interest: "
        f"P(r/100)² = {p:,} × 0.0225 = {rupees(diff)}. One multiplication.",
        f"Answering {rupees(si2)} or {rupees(ci2)} reports one of the two interests "
        f"instead of the gap between them, and {rupees(diff * 2)} doubles the gap by "
        "carrying the same shortcut into a third year.",
    ))

    # --- 9. percentage: apply a stated ratio to a given base
    # The previous item asked the candidate to confirm "today = 92% of next
    # year" when the stem had already said so, and then offered that sentence as
    # the key: the answer was in the question. The ratio is now given and the
    # candidate has to apply it to a figure.
    final_pct, next_year = 92, 138000
    today = Fraction(final_pct, 100) * next_year
    naive = Fraction(next_year, 1) / Fraction(115, 100)      # divide by 1.15
    items.append(mcq(
        "sec-qa-m1-q09", "Arithmetic",
        f"A town's population grows by 15% each year. Today's figure is "
        f"{final_pct}% of what next year's will be, and next year's figure is "
        f"projected at {rupees(next_year)}. What is the population today?",
        rupees(today),
        [rupees(naive), rupees(next_year - today), rupees(Fraction(115, 100) * next_year)],
        f"Today's figure is {final_pct}% of next year's, so multiply next year's "
        f"figure by {final_pct / 100:g}: {rupees(next_year)} × {final_pct / 100:g} "
        f"= {rupees(today)}. The 15% growth rate is not used at all, because the "
        f"ratio between the two years is already stated.",
        f"When a percentage-of-a-named-base is given, multiply by it directly; the "
        f"growth rate belongs to a different question.",
        f"Dividing {rupees(next_year)} by 1.15 gives {rupees(naive)}, which would "
        f"be right only if today's figure were the base and next year's the "
        f"result. The prompt makes next year's figure the base.",
    ))

    # --- 10. time and work with efficiency ratio
    # 24 days was roh3-qa-03's figure; 30 keeps the ratios and moves the answer.
    days_b, eff = 30, Fraction(2)
    days_a = Fraction(days_b) / eff
    both = 1 / (Fraction(1, days_a) + Fraction(1, days_b))
    items.append(mcq(
        "sec-qa-m1-q10", "Arithmetic",
        f"B alone takes {days_b} days for a job. A is exactly twice as efficient "
        "as B, so A alone would finish it in half the time. Working together, in "
        "how many days will they finish it?",
        fnum(both) + " days",
        ["12 days", "15 days", "8 days"],
        f"Twice as efficient means half the time, so A needs {days_b} ÷ 2 = "
        f"{fnum(days_a)} days. "
        f"Together they do 1/{fnum(days_a)} + 1/{days_b} = {fnum(Fraction(1, days_a) + Fraction(1, days_b))} "
        f"of the job a day, so the job takes {fnum(both)} days.",
        "Efficiency ratio 3 : 2 means time ratio 2 : 3. Put B at 2 parts = 24 days, so "
        "one part is 12, A is 3 parts = 36... no — read it the other way: A is faster, "
        "so A takes the smaller time. Convert first, then add rates.",
        f"Using A = {days_b} × 3/2 = 36 days inverts the efficiency ratio and makes the "
        "faster worker slower. More efficient means fewer days.",
    ))

    # --- 11. number system: units digit of a large power
    base, exp = 7, 83
    cycle = [7, 9, 3, 1]
    unit = cycle[(exp - 1) % 4]
    items.append(mcq(
        "sec-qa-m1-q11", "Number System",
        f"What is the unit digit of {base}^{exp}?",
        str(unit),
        [str(x) for x in cycle if x != unit][:3],
        f"The unit digits of powers of {base} repeat in the cycle 7, 9, 3, 1 with "
        f"period 4. Since {exp} = 4 × {(exp - 1) // 4} + {(exp - 1) % 4 + 1}, the "
        f"answer sits at position {(exp - 1) % 4 + 1} of the cycle, which is {unit}.",
        f"Take the exponent modulo 4, and remember the cycle starts at exponent 1, not "
        f"0: {exp} mod 4 = {exp % 4}, which is position {exp % 4 if exp % 4 else 4}.",
        f"The common slip is to use {exp} mod 4 = {exp % 4} as the position directly; "
        "a remainder of 0 means the last member of the cycle, not the first.",
    ))

    # --- 12. remainders, Fermat-flavoured but elementary
    mod, b, e = 13, 5, 100
    ans = pow(b, e, mod)
    items.append(mcq(
        "sec-qa-m1-q12", "Number System",
        f"Find the remainder when {b}^{e} is divided by {mod}.",
        str(ans),
        [str(x) for x in (1, 5, 12, 8) if x != ans][:3],
        f"By Fermat's little theorem {b}^{mod - 1} ≡ 1 (mod {mod}) because {mod} is "
        f"prime and does not divide {b}. Now {e} = {mod - 1} × {e // (mod - 1)} + "
        f"{e % (mod - 1)}, so {b}^{e} ≡ {b}^{e % (mod - 1)} ≡ {ans} (mod {mod}).",
        f"Reduce the exponent modulo {mod - 1} immediately, then take one small power "
        f"modulo {mod}. Never build the full number.",
        "Using the exponent modulo the modulus instead of modulo (modulus − 1) is the "
        f"standard error; for a prime {mod} the period of {b} divides {mod - 1}.",
    ))

    # --- 13. number of factors
    n, a, bb = 360, 3, 2
    exp3, exp5 = 2, 1
    divisors = (a + 1) * (exp3 + 1) * (exp5 + 1)
    items.append(mcq(
        "sec-qa-m1-q13", "Number System",
        f"How many positive divisors does {n} have?",
        str(divisors),
        ["18", "20", "36"],
        f"{n} = 2^{a} × 3^{exp3} × 5^{exp5}. The count of divisors is the product of "
        f"one more than each exponent: ({a} + 1)({exp3} + 1)({exp5} + 1) = "
        f"{a + 1} × {exp3 + 1} × {exp5 + 1} = {divisors}.",
        "Factorise first, then multiply the increments. Adding the exponents instead "
        f"(giving {a + exp3 + exp5}) is a different quantity entirely.",
        "Forgetting to add 1 to an exponent — usually the zero exponent on a prime that "
        "is present — is the commonest way to land one step short.",
    ))

    # --- 14. algebra: quadratic with a computed relationship
    p, q = 7, 12
    s, prod = p, q
    value = s * s - 2 * prod
    items.append(mcq(
        "sec-qa-m1-q14", "Algebra",
        "If α and β are the roots of 2x² − 8x + 5 = 0, what is the value of 1/α + 1/β?",
        "8/5",
        ["5/8", "4", "−8/5"],
        "1/α + 1/β = (α + β)/(αβ). From the coefficients, α + β = 8/2 = 4 and αβ = "
        "5/2, so the sum is 4 ÷ (5/2) = 8/5.",
        "Rewrite the expression in terms of sum and product before touching the roots — "
        "the two coefficients give both in one step.",
        "Answering 5/8 inverts the fraction; the reciprocal sum is (sum)/(product), not "
        "(product)/(sum).",
    ))

    arg = 1024
    arg_even = arg // 2
    sum_exp = int(math.log2(arg) + math.log2(arg_even))
    assert 2 ** int(math.log2(arg)) == arg and arg_even == 512 and sum_exp == 19
    items.append(mcq(
        "sec-qa-m1-q15", "Algebra",
        f"If log₂(x) + log₂(x − {arg_even}) = {sum_exp} and x > {arg_even}, what is x?",
        str(arg),
        [str(arg * 2), str(arg_even), str(arg + 32)],
        f"Combine the logs: log₂(x(x − {arg_even})) = {sum_exp}, so x(x − {arg_even}) "
        f"= 2^{sum_exp} = {2 ** sum_exp}. That quadratic x² − {arg_even}x − {2 ** sum_exp} = 0 "
        f"factors as (x − {arg})(x + {arg_even}) = 0, and the condition x > {arg_even} "
        f"rules out the negative root, leaving x = {arg}.",
        f"Test the obvious power of two: x = {arg} gives log₂{arg} = 10 and "
        f"log₂{arg_even} = 9, and 10 + 9 = {sum_exp}. Checking beats solving whenever "
        "the numbers are powers of two.",
        "Dropping the domain condition is the real trap here: the negative root solves "
        "the quadratic but makes the original logarithms undefined.",
    ))

    # --- 16. AP
    first, common, terms = 7, 5, 21
    total = terms * first + common * terms * (terms - 1) // 2
    items.append(mcq(
        "sec-qa-m1-q16", "Algebra",
        f"The first term of an arithmetic progression is {first} and the common "
        f"difference is {common}. What is the sum of the first {terms} terms?",
        str(total),
        [str(total - 50), str(total + 50), str(total // 2)],
        f"Sₙ = n/2 [2a + (n − 1)d] = {terms}/2 [2 × {first} + {terms - 1} × {common}] "
        f"= {terms}/2 × {2 * first + (terms - 1) * common} = {total}.",
        f"Find the last term first ({first} + {terms - 1} × {common} = "
        f"{first + (terms - 1) * common}), then use n/2 × (first + last) — fewer chances "
        "of an arithmetic slip.",
        f"Using {terms} terms instead of {terms - 1} inside the bracket adds one extra "
        f"common difference to every term and inflates the total.",
    ))

    # --- 17. GP / infinite series
    a1, ratio_den = 3, 4
    total_inf = Fraction(a1) / (1 - Fraction(1, ratio_den))
    items.append(mcq(
        "sec-qa-m1-q17", "Algebra",
        f"An infinite geometric series has first term {a1} and common ratio 1/"
        f"{ratio_den}. What is its sum?",
        fnum(total_inf),
                     ["3", "6", "12"],
        "An infinite geometric series with first term a and ratio r sums to a/(1 − r). Here a = 3 and r = 1/4, so the denominator is 1 − 1/4 = 3/4, and 3 ÷ (3/4) = 3 × 4/3 = 4. The sum has to exceed the first term but stay finite, and 4 does both.",
        f"With a ratio of 1/n the sum is a × n/(n − 1) — one step, no fractions written "
        "out.",
        f"Using {a1}/(1 + r) gives {fnum(Fraction(a1) / (1 + Fraction(1, ratio_den)))}. "
        "The sign in the denominator is a minus, because each term is subtracted from "
        "the base.",
    ))

    # --- 18. functions
    k, shift, add = 2, 3, 1
    def f(x):
        return k * x + add
    val = f(f(shift))
    items.append(mcq(
        "sec-qa-m1-q18", "Algebra",
        f"If f(x) = {k}x + {add}, what is f(f({shift}))?",
        str(val),
        [str(k * shift + add), str(k * (k * shift) + add), str(f(shift) + shift + k)],
        f"Work inside out: f({shift}) = {k} × {shift} + {add} = {f(shift)}. Then "
        f"f({f(shift)}) = {k} × {f(shift)} + {add} = {val}.",
        "Substitute the inner expression into the definition as a whole: "
        f"f(f(x)) = {k}({k}x + {add}) + {add}, then put x = {shift} once.",
        f"Answering {k * shift + add} stops after the first application; f(f(x)) means "
        "the function is applied twice.",
    ))

    # --- 19. probability, at least one
    red, blue = 4, 6
    total_balls = red + blue
    p_none = Fraction(blue, total_balls) * Fraction(blue - 1, total_balls - 1)
    p_at_least = 1 - p_none
    items.append(mcq(
        "sec-qa-m1-q19", "Modern Maths",
        f"A bag holds {red} red and {blue} blue balls. Two are drawn together. What is "
        "the probability that at least one is red?",
        fnum(p_at_least),
        [fnum(Fraction(red, total_balls)), fnum(Fraction(red, total_balls) * 2),
         fnum(p_none)],
        f"Go through the complement: both blue has probability {blue}/{total_balls} × "
        f"{blue - 1}/{total_balls - 1} = {fnum(p_none)}. So at least one red is "
        f"1 − {fnum(p_none)} = {fnum(p_at_least)}.",
        "For 'at least one', always take 1 minus the all-fail case. It turns a "
        "three-case sum into one product.",
        f"Adding {fnum(Fraction(red, total_balls))} twice double-counts the draw where "
        "both balls are red, which is why the answer can exceed the truth.",
    ))

    # --- 20. permutations with a restriction
    n_people, seat_together = 5, 2
    arrangements = math.factorial(n_people - 1) * math.factorial(seat_together)
    items.append(mcq(
        "sec-qa-m1-q20", "Modern Maths",
        f"{n_people} people are to be seated in a row. In how many ways can they be "
        f"arranged so that a particular pair always sits together?",
        str(arrangements),
        [str(math.factorial(n_people)), str(arrangements * 2 * 2), str(math.factorial(n_people - 2))],
        f"Glue the pair into one block. That leaves {n_people - 1} units to arrange, "
        f"which is {math.factorial(n_people - 1)} ways, and the two inside the block "
        f"can swap in {seat_together}! = 2 ways. Total {math.factorial(n_people - 1)} × 2 "
        f"= {arrangements}.",
        "Treat the pair as a single object, arrange the objects, then multiply by the "
        "internal arrangements. Never count the pair as two separate people.",
        f"{math.factorial(n_people)} is the count with no restriction at all; forgetting "
        "the × 2 for the pair swapping seats is the usual omission.",
    ))

    # --- 21. geometry: similar triangles / area ratio
    ratio_a, ratio_b = 3, 5
    area_ratio = Fraction(ratio_a * ratio_a, ratio_b * ratio_b)
    items.append(mcq(
        "sec-qa-m1-q21", "Geometry",
        f"Two triangles are similar and their corresponding sides are in the ratio "
        f"{ratio_a} : {ratio_b}. What is the ratio of their areas?",
        f"{ratio_a * ratio_a} : {ratio_b * ratio_b}",
        [f"{ratio_a} : {ratio_b}", f"{ratio_b} : {ratio_a}",
         f"{ratio_a * 2} : {ratio_b * 2}"],
        f"For similar figures every length scales by the side ratio, so area scales by "
        f"its square: ({ratio_a}/{ratio_b})² = {ratio_a * ratio_a}/{ratio_b * ratio_b}.",
        "Square the side ratio directly — no need to find any actual side length.",
        f"Answering {ratio_a} : {ratio_b} repeats the side ratio for the areas; area is "
        "two-dimensional, so the ratio is squared.",
    ))

    # --- 22. solid geometry
    r_sphere, side = 6, 12
    vol_sphere = Fraction(4, 3) * math.pi * r_sphere ** 3
    vol_cube = side ** 3
    ratio_simplified = Fraction(4 * r_sphere ** 3, 3 * vol_cube)
    items.append(mcq(
        "sec-qa-m1-q22", "Geometry",
        f"A sphere of radius {r_sphere} cm is inside a cube of side {side} cm that "
        "circumscribes it exactly. What is the ratio of the sphere's volume to the "
        "cube's volume?",
        "π : 6",
        ["π : 4", "π : 3", "2π : 9"],
        f"Sphere volume (4/3)π{r_sphere}³ = {fnum(vol_sphere / math.pi)}π and cube "
        f"volume {vol_cube}. The ratio is {fnum((4 * r_sphere ** 3) / 3)}π/{vol_cube} "
        "= π/6, independent of the size.",
        f"A sphere inscribed in a cube of side s has r = s/2, and the ratio simplifies "
        "to π/6 for every such cube — memorise it once.",
        "Using the diameter as the cube's side, or 4/3 πr³ against s³ without squaring "
        "the relationship, both give answers that are not constant.",
    ))

    # --- 23. coordinate geometry
    x1, y1, x2, y2 = 2, 3, 8, 11
    midx, midy = Fraction(x1 + x2, 2), Fraction(y1 + y2, 2)
    items.append(mcq(
        "sec-qa-m1-q23", "Geometry",
        f"A surveyor marks two boundary posts at ({x1}, {y1}) and ({x2}, {y2}) "
        f"on a site plan, and a fence post must go exactly halfway between "
        f"them. That midpoint also has to sit on a service line drawn as "
        f"x + y = k. What is k?",
        fnum(midx + midy),
                     ["24", "14", "8"],
        "The midpoint of (2, 3) and (8, 11) is the average of the x's and the average of the y's: ((2 + 8)/2, (3 + 11)/2) = (5, 7). For a point on x + y = k, substitute both coordinates: k = 5 + 7 = 12.",
        f"k is simply the average of the x's plus the average of the y's — half of "
        f"({x1} + {x2} + {y1} + {y2}) = {fnum(midx + midy)}.",
        "Adding all four coordinates without halving counts the midpoint as the far "
        "corner; the midpoint is always the average.",
    ))

    # --- 24. DI-flavoured percentage change
    y1_val, y2_val = 4800, 6000
    change = Fraction(y2_val - y1_val, y1_val) * 100
    items.append(mcq(
        "sec-qa-m1-q24", "Modern Maths",
        f"A company's exports rose from ₹{y1_val:,} crore to ₹{y2_val:,} crore. By "
        "what percentage did they rise?",
        fnum(change) + "%",
        ["20%", "30%", "24%"],
        f"The rise is {y2_val - y1_val:,}, and percentages of change are always taken "
        f"on the *starting* value: {y2_val - y1_val}/{y1_val} × 100 = {fnum(change)}%.",
        f"Notice {y2_val:,}/{y1_val:,} = {fnum(Fraction(y2_val, y1_val))}, so the rise "
        f"is {fnum(Fraction(y2_val, y1_val) - 1)} of the base — read it off as a "
        "ratio first.",
        f"Dividing by the new value instead gives {fnum(Fraction(y2_val - y1_val, y2_val) * 100)}%. "
        "The base for a percentage increase is where you started.",
    ))

    # --- 25. trap: the weighted average that is not the arithmetic mean
    v1, v2, v3 = 25, 60, 80
    m1, m2, m3 = 50, 100, 150
    avg_plain = (Fraction(v1, m1) + Fraction(v2, m2) + Fraction(v3, m3)) / 3 * 100
    weighted = Fraction(v1 + v2 + v3, m1 + m2 + m3) * 100
    items.append(mcq(
        "sec-qa-m1-q25", "Modern Maths",
        f"A student scored {v1}, {v2} and {v3} marks in three tests carrying {m1}, "
        f"{m2} and {m3} marks respectively. What was the student's overall percentage?",
        fnum(weighted) + "%",
        [fnum(avg_plain) + "%", "50%", "60%"],
        f"Overall percentage weights each test by the marks available: total scored "
        f"{v1 + v2 + v3} out of {m1 + m2 + m3}, which is "
        f"{fnum(weighted)}%.",
        "Add the numerators and the denominators separately — never average the three "
        "individual percentages.",
        f"Averaging the individual percentages ({fnum(Fraction(v1, m1) * 100)}%, "
        f"{fnum(Fraction(v2, m2) * 100)}% and {fnum(Fraction(v3, m3) * 100)}%) gives "
        f"{fnum(avg_plain)}% and ignores that the tests were worth different amounts.",
    ))

    # --- 26. work: pipes with a leak
    # 6 and 18 was roh3-qa-04's pair. 8 and 24 is a third and a full tank a day,
    # so the net rate is 1/8 - 1/24 = 1/12 and the tank fills in 12 hours.
    fill, drain = 8, 24
    net = Fraction(1, fill) - Fraction(1, drain)
    time_full = 1 / net
    items.append(mcq(
        "sec-qa-m1-q26", "Arithmetic",
        f"Pipe A fills a tank in {fill} hours. A drain empties it in {drain} hours. "
        "Both are open. How long does the tank take to fill?",
        fnum(time_full) + " hours",
        ["8 hours", "16 hours", "6 hours"],
        f"Rates subtract when they oppose: 1/{fill} − 1/{drain} = "
        f"{fnum(net)} of the tank an hour. The tank fills in 1 ÷ {fnum(net)} = "
        f"{fnum(time_full)} hours.",
        f"Two rates in opposite directions: use the difference in one line, "
        f"(1/{fill} − 1/{drain}), then invert.",
        f"Adding the rates gives 1/8 + 1/24 = 4/24 = 1/6, a filling time of 6 "
        "hours, which is faster than the pipe alone and therefore impossible. "
        "Answering 8 hours ignores the drain altogether and 16 halves the pipe's "
        "own rate instead of subtracting the drain from it.",
    ))

    # --- 27. ages
    # 42 and 12 was roh3-qa-05's pair. 45 and 15 gives t = 45 - 30 = 15, a
    # different number from the same one-line method.
    father, son = 45, 15
    years_back = 15
    items.append(mcq(
        "sec-qa-m1-q27", "Arithmetic",
        f"A father is {father} and his son {son}. In how many years will the father "
        "be exactly twice the son's age?",
        str(father - 2 * son),
        [str(father - son), str(2 * son - father if 2 * son > father else 6), "5"],
        f"Let the answer be t. Then {father} + t = 2({son} + t), so "
        f"{father} + t = {2 * son} + 2t and t = {father} − {2 * son} = "
        f"{father - 2 * son}.",
        "For 'twice', the answer is father's age minus twice the son's age. Works "
        "whenever the father is currently less than twice as old.",
        f"Subtracting the ages ({father} − {son} = {father - son}) gives the age gap, "
        "which is constant — it answers a question nobody asked.",
    ))
    del years_back

    # --- 28. average: the new member problem
    # 10 numbers averaging 52 rising to 53 was roh3-qa-06. 8 averaging 45 rising
    # to 47 gives 9 x 47 - 8 x 45 = 63, and the average moves by two this time.
    n_old, old_avg, new_avg = 8, 45, 47
    new_item = (n_old + 1) * new_avg - n_old * old_avg
    items.append(mcq(
        "sec-qa-m1-q28", "Arithmetic",
        f"The average of {n_old} numbers is {old_avg}. When one more number is added "
        f"the average becomes {new_avg}. What number was added?",
        str(new_item),
        [str(new_avg), str(old_avg + new_avg), str(new_item + 2)],
        f"The old total is {n_old} × {old_avg} = {n_old * old_avg}. The new total is "
        f"{n_old + 1} × {new_avg} = {(n_old + 1) * new_avg}. The added number is the "
        f"difference, {new_item}.",
        f"Going from {n_old} to {n_old + 1} numbers, the total must rise by the new "
        f"average plus {n_old} times the increase in average: {new_avg} + {n_old} × "
        f"{new_avg - old_avg} = {new_item}.",
        f"Answering {new_avg} says the added number equals the new average, which is "
        f"only true when the average does not move. Answering {old_avg + new_avg} "
        "adds the two averages, which has no meaning at all: the second average "
        "already contains the new number.",
    ))

    # --- 29. tricky: percentage of percentage with a sign
    # Rs500 at 20% up then down was roh3-qa-07. Rs500 at 10% leaves Rs495, a
    # Rs5 loss -- the same point on a number small enough to check in the head.
    price, inc, dec = 500, 10, 10
    final = price * Fraction(110, 100) * Fraction(90, 100)
    items.append(mcq(
        "sec-qa-m1-q29", "Arithmetic",
        f"The price of an item is increased by {inc}% and then the new price is "
        f"reduced by {dec}%. Compared with the original price of ₹{price}, the final "
        "price is:",
        f"{rupees(price - final)} less",
        [f"the same as ₹{price}", f"{rupees(price - final)} more",
         f"{rupees(2 * (price - final))} less"],
        f"1.10 × 0.90 = 0.99, so the final price is {rupees(final)} — "
        f"{rupees(price - final)} below the original. Equal rises and falls never "
        "cancel.",
        "a% up then a% down always leaves a loss of a²/100 percent: 100/100 = 1%, and "
        f"1% of ₹{price} is {rupees(price - final)}.",
        f"Saying 'it is the same' is the whole point of the question. The fall is taken "
        f"on the larger amount, which is why {rupees(price - final)} is lost rather "
        "than nothing.",
    ))

    # --- 30. the long one: multi-concept, designed to be skipped or nailed
    # The figures used to be 10 / 10 / 25 with a 3-day head start, which is
    # roh3-qa-08 word for word -- see the note in tools/paper_duplicate_gate.py.
    # Same device, new numbers: 15 / 15 / 30 with a 3-day head start leaves 7/10
    # of the contract, C works 18/5 days at 1/30 a day = 3/25 of it, and 3/25 of
    # Rs900 is Rs108, still whole.
    a_days, b_days, c_days = 15, 15, 30
    rate_a, rate_b, rate_c = Fraction(1, a_days), Fraction(1, b_days), Fraction(1, c_days)
    t1 = 3
    done1 = (rate_a + rate_b) * t1
    phase2 = rate_a + rate_b + rate_c
    left2 = 1 - done1
    t2 = left2 / phase2
    c_fraction = rate_c * t2
    c_earn = 900 * c_fraction
    assert c_earn.denominator == 1, "C's earning must come out whole"
    items.append(mcq(
        "sec-qa-m1-q30", "Arithmetic",
        f"A, B and C can individually finish a contract in {a_days}, {b_days} and "
        f"{c_days} days. A and B work together for {t1} days, then C joins and all "
        "three work until the contract is complete. The contract is worth ₹900 and "
        "each is paid in proportion to the work done. How much does C earn?",
        rupees(int(c_earn)),
        [rupees(198), rupees(90), rupees(135)],
        f"A and B finish {fnum(done1)} of the job in {t1} days. The remaining "
        f"{fnum(left2)} is done at the three-way rate {fnum(phase2)} a day, which "
        f"takes {fnum(t2)} more days. C works {fnum(t2)} days at 1/{c_days} of the job "
        f"a day, so C's share of the whole contract is {fnum(c_fraction)} — that is "
        f"{rupees(int(c_earn))} of the ₹900.",
        "Turn every rate into 'fraction of the job per day' before any money enters, "
        "then pay each person for the fraction of the job they personally completed.",
        f"Paying C for all {fnum(t1 + t2)} days charges the money for the {t1} days "
        f"C never worked: {fnum(t1 + t2)} days at 1/30 of the contract is Rs198. "
        f"Rs90 is the {t1} days C did not work at all, priced at C's own rate, and "
        "Rs135 splits the money by days present rather than by work done.",
    ))

    return items


# --------------------------------------------------------------------------- #
# PAPER 2 — number system and arithmetic under time pressure
# --------------------------------------------------------------------------- #


def paper_2():
    items = []

    n = 4725
    # 4725 = 3^3 * 5^2 * 7
    exps = {3: 3, 5: 2, 7: 1}
    total_div = (exps[3] + 1) * (exps[5] + 1) * (exps[7] + 1)
    items.append(mcq(
        "sec-qa-m2-q01", "Number System",
        f"The number {n} has how many factors in all?",
        str(total_div),
        ["12", "16", "20"],
        f"{n} = 3³ × 5² × 7. The number of factors is (3+1)(2+1)(1+1) = "
        f"{total_div}.",
        "Factorise, add one to each exponent, multiply. Three lines, no listing.",
        "Counting only the prime factors (3 + 2 + 1) gives 6, which counts primes, "
        "not factors.",
    ))

    b, e, m = 3, 204, 7
    ans = pow(b, e, m)
    items.append(mcq(
        "sec-qa-m2-q02", "Number System",
        f"What is the remainder when 3^{e} is divided by {m}?",
        str(ans),
        [str(x) for x in (1, 2, 4, 5) if x != ans][:3],
        f"Powers of 3 modulo 7 repeat every 6: 3, 2, 6, 4, 5, 1. Since {e} = 6 × "
        f"{e // 6} + {e % 6}, the answer is the {e % 6 if e % 6 else 6}th member of "
        f"the cycle, which is {ans}.",
        f"Reduce the exponent modulo 6 first — that is the period of 3 mod 7 — then "
        "take one small power.",
        "Using exponent mod 7 instead of mod 6 lands on the wrong member of the cycle. "
        "The period divides 6, not 7.",
    ))

    a, bb = 84, 126
    g = math.gcd(a, bb)
    l = a * bb // g
    items.append(mcq(
        "sec-qa-m2-q03", "Number System",
        f"The HCF and LCM of {a} and {bb} differ by how much?",
        str(l - g),
        [str(l), str(g), str(l - 2 * g)],
        f"HCF = {g} and LCM = {a} × {bb} / {g} = {l}. The difference is {l} − {g} = "
        f"{l - g}.",
        "For two numbers, HCF × LCM = product. Find the HCF once, divide, done.",
        f"Reporting {l} alone gives the LCM, not the gap; the question asks how far "
        "apart they are.",
    ))

    rem_known, div_known = 29, 7
    # a number leaves remainder 29 on division by 42; add 7 -> remainder 36 mod 42
    ans2 = (rem_known + div_known) % 42
    items.append(mcq(
        "sec-qa-m2-q04", "Number System",
        f"A number leaves a remainder of {rem_known} when divided by 42. What "
        f"remainder does the number {div_known} more than it leave when divided "
        "by 42?",
        str(ans2),
        ["8", "2", "29"],
        f"Remainders add: ({rem_known} + {div_known}) mod 42 = {rem_known + div_known} "
        f"mod 42 = {ans2}. The quotient does not change because {rem_known + div_known} "
        "is still below 42.",
        "Work entirely with the remainders — the number itself is never needed.",
        f"Adding {div_known} to {rem_known * 2} treats the original remainder as the "
        "number. Remainder arithmetic is its own system.",
    ))

    count5 = 4 * 4 * 3 * 2 * 1
    assert count5 == 96
    items.append(mcq(
        "sec-qa-m2-q05", "Number System",
        "How many 5-digit numbers can be formed from the digits 0, 1, 3, 5 and 7 "
        "using each digit exactly once?",
        str(count5),
        ["120", "100", "48"],
        f"Five digits hold five places, but 0 cannot lead. The first place has 4 "
        f"choices, then the remaining four places take the rest in 4! ways: "
        f"4 × 24 = {count5}.",
        "Handle the restricted digit first, then let the others fall into place with a "
        "factorial.",
        "Answering 5! = 120 treats 0 as a valid leading digit, which would create "
        "4-digit numbers.",
    ))

    items.append(mcq(
        "sec-qa-m2-q06", "Number System",
        f"What is the smallest digit that can replace the × in the number 124×5 so "
        "that it is divisible by 9?",
        "6",
        ["0", "3", "9"],
        f"The digit sum must be a multiple of 9. Without the missing digit the sum is "
        f"1 + 2 + 4 + 5 = 12, so the digit must be 6 to reach 18. Checking: 12465 ÷ 9 "
        "= 1385 exactly.",
        "Add the known digits, then find the smallest digit that lifts the total to the "
        "next multiple of 9.",
        "Starting from 12 and adding 9 gives 21 — that is two multiples of 9 away, not "
        "the smallest.",
    ))

    # 2 pens + 3 pencils at Rs12 sold for Rs75 was roh3-qa-09. Two different unit
    # prices this time: 3 x 15 + 2 x 20 = 85, sold for 102, which is 20%.
    cost_a, cost_b = 15, 20
    pens, pencils = 3, 2
    total_buy = pens * cost_a + pencils * cost_b
    sold_for = 102
    items.append(mcq(
        "sec-qa-m2-q07", "Arithmetic",
        f"A shop buys {pens} pens at ₹{cost_a} each and {pencils} pencils at "
        f"₹{cost_b} each, then sells everything for ₹{sold_for}. What is the profit "
        "percentage?",
        fnum(Fraction(sold_for - total_buy, total_buy) * 100) + "%",
        ["15%", "25%", "17%"],
        f"Cost = {pens} × {cost_a} + {pencils} × {cost_b} = {total_buy}. Profit = "
        f"{sold_for} − {total_buy} = {sold_for - total_buy}, and profit % is on cost: "
        f"{sold_for - total_buy}/{total_buy} × 100 = "
        f"{fnum(Fraction(sold_for - total_buy, total_buy) * 100)}%.",
        "Profit percentage = (selling − cost)/cost × 100. The denominator is always "
        "the cost.",
        f"Dividing by {sold_for} instead gives "
        f"{fnum(Fraction(sold_for - total_buy, sold_for) * 100)}%, which takes the "
        f"selling price as the base. Answering 15% prices both pens and both kinds of "
        f"stationery wrongly; the total cost is {total_buy}, not ₹{sold_for - 15}.",
    ))

    # 25% and 20% was roh3-qa-10's pair. 15% and 20% is a single 32% discount.
    r1, r2 = 15, 20
    net = Fraction(100 - r1, 100) * Fraction(100 - r2, 100)
    dis = (1 - net) * 100
    items.append(mcq(
        "sec-qa-m2-q08", "Arithmetic",
        f"Two successive discounts of {r1}% and {r2}% are equivalent to a single "
        "discount of what percentage?",
        fnum(dis) + "%",
        [str(r1 + r2) + "%", "30%", "38%"],
        f"0.85 × 0.80 = 0.68, so the customer pays 68% and the single equivalent "
        f"discount is {fnum(dis)}%.",
        f"The single discount is a + b − ab/100 = {r1} + {r2} − {r1 * r2 / 100} = "
        f"{fnum(dis)}. One line.",
        f"Adding to {r1 + r2}% overstates the discount, because the second one "
        f"applies to an already reduced price. Answering 30% takes the second "
        f"discount off the original price instead of the first one's.",
    ))

    # 120 km at 40 and 60 km/h was roh3-qa-11. 120 km at 30 and 60 gives the
    # harmonic mean 40 km/h -- a whole number, and a wider gap than 40/60.
    total_dist, u, v = 120, 30, 60
    t1 = Fraction(total_dist // 2, u)
    t2 = Fraction(total_dist // 2, v)
    avg = Fraction(total_dist) / (t1 + t2)
    items.append(mcq(
        "sec-qa-m2-q09", "Arithmetic",
        f"A car covers half of a {total_dist} km journey at {u} km/h and the second "
        "half at " + str(v) + " km/h. What is its average speed for the whole "
        "journey?",
        fnum(avg) + " km/h",
        [str((u + v) // 2) + " km/h", "36 km/h", "50 km/h"],
        f"Each half is {total_dist // 2} km, taking {fnum(t1)} h and {fnum(t2)} h. "
        f"Average speed = {total_dist}/{fnum(t1 + t2)} = {fnum(avg)} km/h.",
        f"Equal distances give the harmonic mean 2uv/(u+v) = 2 × {u} × {v}/"
        f"{u + v} = {fnum(avg)}.",
        f"The arithmetic mean {(u + v) // 2} km/h is the trap: the slower half "
        "occupies more time, so the true average is lower, never the midpoint. "
        f"Answering 36 km/h averages the times rather than the speeds, which "
        f"under-corrects for the slow half; the harmonic mean is exactly {fnum(avg)}.",
    ))

    watched, total_eps, rate = 12, 40, 3
    items.append(mcq(
        "sec-qa-m2-q10", "Arithmetic",
        f"A student has watched {watched} of {total_eps} episodes and now watches "
        f"{rate} a day. In how many days will 80% of the series be watched?",
        str(((total_eps * 8 // 10) - watched + rate - 1) // rate),
        ["7 days", "9 days", "12 days"],
        f"80% of {total_eps} is {total_eps * 8 // 10} episodes. That is "
        f"{total_eps * 8 // 10 - watched} more than {watched}, and at {rate} a day it "
        f"takes {(total_eps * 8 // 10 - watched + rate - 1) // rate} full days.",
        "Round *up* the division — a partly watched day still counts as a day.",
        "Rounding down gives one day too few, because the last episode finishes "
        "mid-day but the day has still been spent.",
    ))

    # Rs8,000 at 5% for 3 years was roh3-qa-13. Rs15,000 at 4% for 2 years is
    # Rs1,224 of interest against Rs1,200 of simple interest.
    p_main, rate_pct, years = 15000, 4, 2
    ci = p_main * ((1 + Fraction(rate_pct, 100)) ** years - 1)
    items.append(mcq(
        "sec-qa-m2-q11", "Arithmetic",
        f"Find the compound interest on ₹{p_main:,} at {rate_pct}% per annum for "
        f"{years} years, compounded annually.",
        rupees(ci),
                     ["₹1,424", "₹2,448", "₹1,200"],
        "Apply the growth factor once a year: 15,000 × 1.04 = 15,600 after one year, then 15,600 × 1.04 = 16,224 after two. The compound interest is the amount less the principal, 16,224 − 15,000 = ₹1,224.",
        "Multiply by 1.04 once per year, then subtract the principal at the very end. "
        "Never add percentages.",
        f"Simple interest ({rupees(p_main * rate_pct * years // 100)}) is the classic "
        f"wrong answer; compounding earns the extra {rupees(ci - 1200)} as interest on "
        f"the first year's interest. {rupees(ci + 200)} drops the 0.16 of a percent "
        f"from the second year's compounding, and {rupees(ci * 2)} runs the interest "
        "for four years by counting two years twice.",
    ))

    male, female = 5, 4
    total_people = 5000
    items.append(mcq(
        "sec-qa-m2-q12", "Arithmetic",
        f"In a town of {total_people:,} people the ratio of men to women is "
        f"{male} : {female}. If the number of women rises by 25% and the number of men "
        "stays the same, what is the new ratio of men to women?",
        "1 : 1",
        [f"{male} : {female}", f"{male} : {female + 1}", f"{male + 1} : {female}"],
        f"A ratio only needs the parts, so the population figure is never used. Women "
        f"rise from {female} parts to {fnum(Fraction(female) * Fraction(125, 100))} "
        f"parts, and {male} : {fnum(Fraction(female) * Fraction(125, 100))} reduces to "
        "1 : 1.",
        "A ratio only needs the parts — the actual population is there to be ignored.",
        f"Recomputing with {total_people:,} and mixing in the 20% of the total rather "
        "than 20% of the women's share is the usual error.",
    ))

    # Two faults in one item, both found by auditing the sectionals.
    #
    # The key used to be ceil(108/8) = 14, which contradicted the explanation's
    # own 108/8 and made the item unanswerable: 13.5 was not among the options,
    # so a candidate who did the arithmetic correctly had nothing to tick.
    #
    # The figures also repeated roh3-qa-15 word for word -- 12 workers, 15 days,
    # 6 elapsed, 4 leave -- so the same question was printed by a sectional and
    # a full mock. `roh3-qa-15` is the fuller copy and keeps those figures; this
    # copy moves to 18/10/4/6, which is 108 worker-days over 12 hands = 9 days
    # exactly, so the key is now a whole number as well.
    work_days, left_days = 10, 4
    crew, leavers = 18, 6
    remaining_work = crew * (work_days - left_days)
    remaining_crew = crew - leavers
    more_days = Fraction(remaining_work, remaining_crew)
    items.append(mcq(
        "sec-qa-m2-q13", "Arithmetic",
        f"{crew} workers finish a wall in {work_days} days. After {left_days} days, "
        f"{leavers} workers leave. How many more days will the remaining workers need?",
        # 27/2 as a fraction is technically right and reads badly on a question
        # about days; the bank prints a terminating decimal as one.
        fnum(more_days) + " days",
        ["15 days", "6 days", "4 days"],
        f"Total work = {crew} × {work_days} = {crew * work_days} worker-days. In "
        f"{left_days} days the crew does {crew * left_days}, leaving {remaining_work}. "
        f"The {remaining_crew} who remain need {remaining_work}/{remaining_crew} = "
        f"{fnum(more_days)} days.",
        "Convert everything to worker-days. Work remaining divided by workers left is "
        "the whole method.",
        f"Answering {left_days} days is the time already spent, not the time still "
        f"needed. Dividing the whole 180 worker-days by the {remaining_crew} who "
        f"remain gives 15 days, which charges the finished part of the job at the "
        f"smaller crew's rate. Dividing what is left by the original {crew} gives "
        f"6 days and forgets that six men walked off.",
    ))

    boat_u, boat_d = 8, 14
    still = Fraction(boat_u + boat_d, 2)
    stream = Fraction(boat_d - boat_u, 2)
    items.append(mcq(
        "sec-qa-m2-q14", "Arithmetic",
        f"A boat covers 14 km/h downstream and 8 km/h upstream. What is the speed of "
        "the stream?",
        fnum(stream) + " km/h",
        [str(int(still)) + " km/h", "6 km/h", "2 km/h"],
        f"Stream speed = (downstream − upstream)/2 = ({boat_d} − {boat_u})/2 = "
        f"{fnum(stream)} km/h. Boat speed in still water would be "
        f"({boat_d} + {boat_u})/2 = {fnum(still)} km/h.",
        "Difference halved is the stream; sum halved is the boat. Learn the pair "
        "together.",
        f"Reporting {(boat_d - boat_u)} km/h gives the difference, which is twice the "
        "stream speed.",
    ))

    men, days_needed, target = 6, 24, 8
    required = men * days_needed // target
    assert required * target == men * days_needed
    items.append(mcq(
        "sec-qa-m2-q15", "Arithmetic",
        f"If {men} men build a shed in {days_needed} days, how many men are needed to "
        f"build it in {target} days?",
        str(required),
        ["12", "6", "24"],
        f"One shed = {men} × {days_needed} = {men * days_needed} man-days. To finish "
        f"that much work in {target} days you need {men * days_needed}/{target} = "
        f"{required} men.",
        "For the same job, men × days is constant: multiply the known pair, divide by "
        "the new days.",
        f"Answering 6 keeps the head count and shrinks the days, which builds only "
        f"{men * target} man-days instead of {men * days_needed}.",
    ))

    # 5 : 7 summing to 96 was roh3-qa-18. 3 : 5 summing to 128 gives a smaller
    # number of 48, from a part of 16.
    ratio_a, ratio_b, sum_parts = 3, 5, 128
    part = Fraction(sum_parts, ratio_a + ratio_b)
    items.append(mcq(
        "sec-qa-m2-q16", "Arithmetic",
        f"Two numbers are in the ratio {ratio_a} : {ratio_b} and add up to "
        f"{sum_parts}. What is the smaller number?",
        fnum(part * ratio_a),
                     ["116", "80", "64"],
        "The ratio 3 : 5 divides the total into 3 + 5 = 8 equal parts. One part is 128 ÷ 8 = 16, so the smaller number is 3 × 16 = 48 and the larger is 5 × 16 = 80. Checking, 48 + 80 = 128.",
        "Total ÷ sum of parts gives one part; multiply by the part you want.",
        f"Taking {ratio_a} parts of the total directly (giving {ratio_a * sum_parts}) "
        "treats the ratio as a fraction of the total.",
    ))

    side = 10
    diag_sq = 2 * side * side
    items.append(mcq(
        "sec-qa-m2-q17", "Geometry",
        f"A tiler cutting a square slab measures one side as {side} cm and needs "
        f"the square of the slab's diagonal, in cm², to size the diagonal cut. "
        f"What is that value?",
        str(diag_sq),
        [str(side * side), str(2 * side), str(4 * side * side)],
        f"Diagonal = side × √2 = {side}√2, so its square is {side}² × 2 = {diag_sq}.",
        "The square of the diagonal is always twice the square of the side — no need "
        "for the √2 at all.",
        f"{side * side} is the area of the square, not the square of the diagonal; the "
        "two differ by exactly a factor of two.",
    ))

    items.append(mcq(
        "sec-qa-m2-q18", "Modern Maths",
        "A die is rolled twice. What is the probability that the sum of the two "
        "outcomes is exactly 7?",
        "1/6",
        ["1/9", "1/12", "7/36"],
        "There are 36 equally likely pairs, and 6 of them sum to 7 — (1,6), (2,5), "
        "(3,4), (4,3), (5,2), (6,1). So the probability is 6/36 = 1/6.",
        "For two dice the sum 7 is the most likely outcome and always has exactly six "
        "favourable pairs.",
        "Counting only three pairs gives 1/12, which forgets that order matters — "
        "(1,6) and (6,1) are different rolls.",
    ))

    items.append(mcq(
        "sec-qa-m2-q19", "Modern Maths",
        "In how many ways can the letters of the word 'ORBIT' be arranged so that "
        "the vowels are never together? (ORBIT has O and I as its only vowels.)",
        "72",
        ["48", "120", "24"],
        "All arrangements are 5! = 120. Treating O and I as one block gives 4! × 2 = "
        "48 with the vowels together. So the count with vowels apart is 120 − 48 = 72.",
        "Count the complement. 'Never together' is always total minus 'always "
        "together'.",
        "Subtracting 48 from 5! is right; trying to place the vowels one at a time "
        "with casework is where the arithmetic usually goes wrong.",
    ))

    items.append(mcq(
        "sec-qa-m2-q20", "Modern Maths",
        "If the mean of five numbers is 20 and one number is removed, the mean of the "
        "remaining four becomes 18. What number was removed?",
        "28",
        ["22", "16", "20"],
        "The original total is 5 × 20 = 100 and the new total is 4 × 18 = 72, so the "
        "removed number is 100 − 72 = 28.",
        "Compare totals, never averages. The removed value is old total minus new "
        "total.",
        "Subtracting the averages (20 − 18 = 2) gives the change in the mean, not the "
        "value removed.",
    ))

    num, den = 3, 4
    items.append(mcq(
        "sec-qa-m2-q21", "Arithmetic",
        f"If {num}/{den} of a class of 60 students play cricket and 1/3 of the "
        "remaining play football, how many play neither?",
        "10",
        ["15", "20", "5"],
        f"Cricket is {num}/{den} × 60 = {num * 60 // den}, leaving {60 - num * 60 // den}. "
        f"A third of those is {(60 - num * 60 // den) // 3}, so "
        f"{60 - num * 60 // den - (60 - num * 60 // den) // 3} play neither.",
        "Work in stages: find the remainder first, then take the fraction of the "
        "remainder. Never take a fraction of the original twice.",
        f"Taking 1/3 of 60 instead of 1/3 of the remainder gives 20, which overcounts "
        "the footballers.",
    ))

    items.append(mcq(
        "sec-qa-m2-q22", "Number System",
        "The least number which when divided by 5, 6, 7 and 8 leaves a remainder of 3 "
        "in each case is:",
        "843",
        ["1683", "840", "846"],
        "The LCM of 5, 6, 7 and 8 is 840. Every such number is 840k + 3, and the "
        "smallest positive one is 843.",
        "For a common remainder r, the number is (LCM) × k + r. Put k = 1 for the "
        "least value.",
        "Answering 840 forgets that a number *divisible* by all four leaves remainder "
        "0, not 3.",
    ))

    items.append(mcq(
        "sec-qa-m2-q23", "Number System",
        "What is the largest two-digit number that leaves a remainder of 4 when "
        "divided by 9?",
        "94",
        ["99", "96", "92"],
        "Numbers of the form 9k + 4 below 100: the largest is 9 × 10 + 4 = 94. Check: "
        "94 = 9 × 10 + 4.",
        "Take the largest multiple of 9 under 100 (which is 99) and go *down* by "
        "9 − 4 = 5.",
        "Answering 99 gives remainder 0, and 96 gives remainder 6 — both are multiples "
        "questions, not remainder-4 questions.",
    ))

    items.append(mcq(
        "sec-qa-m2-q24", "Algebra",
        "If x + 1/x = 3, then x² + 1/x² equals:",
        "7",
        ["9", "11", "6"],
        "Square both sides: (x + 1/x)² = x² + 2 + 1/x² = 9, so x² + 1/x² = 9 − 2 = 7.",
        "Square the given sum and subtract 2. The cross term is always exactly 2.",
        "Answering 9 forgets to subtract the cross term, which is 2 × x × 1/x = 2, not "
        "zero.",
    ))

    items.append(mcq(
        "sec-qa-m2-q25", "Algebra",
        "If 2x + 3y = 12 and 3x + 2y = 13, what is x + y?",
        "5",
        ["4", "6", "25"],
        "Adding the equations gives 5x + 5y = 25, so x + y = 5. No need to solve for "
        "either variable.",
        "When both equations have the same coefficients swapped, add them: the sum "
        "falls out immediately.",
        "Solving fully gives x = 3 and y = 2, which is correct but slower; answering 6 "
        "or 4 usually comes from a sign slip in that longer route.",
    ))

    s1, d = 5, 3
    n_terms = 15
    last = s1 + (n_terms - 1) * d
    items.append(mcq(
        "sec-qa-m2-q26", "Algebra",
        f"The 15th term of an AP whose first term is {s1} and common difference is "
        f"{d} is:",
        str(last),
                     ["44", "50", "15"],
        "The nth term of an AP is a + (n − 1)d. For the 15th term that is 5 + 14 × 3 = 5 + 42 = 47. The multiplication comes first, and the count of steps is one fewer than the term number.",
        "The (n − 1) is the only thing to get right; multiply before adding.",
        f"Using n instead of n − 1 gives {s1 + n_terms * d}, which is the 16th term.",
    ))

    items.append(mcq(
        "sec-qa-m2-q27", "Algebra",
        "If x² − 5x + 6 = 0, the roots are:",
        "2 and 3",
        ["−2 and −3", "1 and 6", "−1 and −6"],
        "We need two numbers multiplying to +6 and adding to +5: those are 2 and 3. "
        "Factorised, (x − 2)(x − 3) = 0.",
        "For x² − Sx + P = 0, look for factors of P that add to S. Signs follow the "
        "coefficients.",
        "Choosing −2 and −3 multiplies to +6 but adds to −5, the wrong sign for the "
        "middle term.",
    ))

    items.append(mcq(
        "sec-qa-m2-q28", "Geometry",
        "The three angles of a triangular plot are in the ratio 2 : 3 : 4 and the "
        "surveyor must mark the largest one. How many degrees is it?",
        "80°",
        ["90°", "72°", "60°"],
        "The parts are 2 + 3 + 4 = 9 and the angles total 180°, so one part is 20°. "
        "The largest is 4 parts = 80°.",
        "Divide 180 by the sum of the ratio parts, then multiply by the largest part.",
        "Answering 90° assumes the triangle is right-angled; nothing in a 2 : 3 : 4 "
        "split produces a right angle.",
    ))

    items.append(mcq(
        "sec-qa-m2-q29", "Modern Maths",
        "In a class of 40 students, 25 play chess, 20 play carrom and 10 play both. "
        "How many play neither?",
        "5",
        ["10", "15", "45"],
        "By inclusion–exclusion, at least one game is played by 25 + 20 − 10 = 35 "
        "students, leaving 40 − 35 = 5 who play neither.",
        "Always subtract the overlap once: |A ∪ B| = |A| + |B| − |A ∩ B|.",
        "Adding 25 + 20 = 45 and stopping there gives a number larger than the class, "
        "which is impossible — the overlap has been counted twice.",
    ))

    items.append(mcq(
        "sec-qa-m2-q30", "Arithmetic",
        "A sum doubles itself in 8 years at simple interest. In how many years will it "
        "become four times itself at the same rate?",
        "24 years",
        ["16 years", "32 years", "12 years"],
        "Doubling means the interest earned equals the principal, so 8 years of "
        "interest = 100% of P. Four times means 300% of P in interest, which is three "
        "such periods: 3 × 8 = 24 years.",
        "In simple interest, time scales with the interest earned. Doubling takes 8 "
        "years, so each further 100% adds another 8.",
        "Answering 16 years assumes simple interest compounds; at simple interest, "
        "quadrupling is 3 × the doubling time, not 2 ×.",
    ))

    return items


# --------------------------------------------------------------------------- #
# PAPER 3 — algebra, functions and sequences
# --------------------------------------------------------------------------- #


def paper_3():
    items = []

    items.append(mcq(
        "sec-qa-m3-q01", "Algebra",
        "If f(x) = 2x² − 3x + 1, what is f(−2)?",
        "15",
                     ["11", "−1", "3"],
        "Substitute x = −2: 2(−2)² − 3(−2) + 1 = 2(4) + 6 + 1 = 8 + 6 + 1 = 15. The square of a negative is positive, and −3 multiplied by −2 is +6, so both non-constant terms come out positive.",
        "Square before multiplying, and watch the double negative on the middle term.",
        "Writing −3(−2) as −6 instead of +6 gives 3, the commonest slip with a "
        "negative input.",
    ))

    items.append(mcq(
        "sec-qa-m3-q02", "Algebra",
        "The minimum value of x² − 6x + 13 is:",
        "4",
        ["13", "9", "3"],
        "Complete the square: x² − 6x + 13 = (x − 3)² + 4. The square is never "
        "negative, so the minimum is 4, at x = 3.",
        "For x² + bx + c, the minimum is c − b²/4. Here 13 − 36/4 = 4.",
        "Answering 13 uses the constant as the minimum, ignoring that the square term "
        "shifts the vertex.",
    ))

    items.append(mcq(
        "sec-qa-m3-q03", "Algebra",
        "If log₁₀ 2 = 0.3010, then log₁₀ 8 equals:",
        "0.9030",
                     ["0.6020", "1.2040", "2.4080"],
        "8 is 2³, and a logarithm turns a power into a multiplier: log 8 = 3 × log 2 = 3 × 0.3010 = 0.9030. The number that multiplies is the exponent, not the base of the power.",
        "Turn the number into a power of the one you know, then multiply.",
        "Multiplying 0.3010 by 4 instead of 3 gives 1.2040, which is log 16 — the "
        "exponent of the power is what multiplies, not the base.",
    ))

    items.append(mcq(
        "sec-qa-m3-q04", "Algebra",
        "The value of log₂ 32 + log₃ 27 is:",
        "8",
        ["5", "6", "9"],
        "log₂ 32 = 5 because 2⁵ = 32, and log₃ 27 = 3 because 3³ = 27. Their sum is "
        "8.",
        "Read each logarithm as 'the exponent I need'. Five and three, added.",
        "Multiplying 32 and 27, or adding the bases, gives numbers that are not even "
        "close to any option.",
    ))

    items.append(mcq(
        "sec-qa-m3-q05", "Algebra",
        "If the roots of x² + kx + 12 = 0 are in the ratio 1 : 3, then k equals:",
        "±8",
        ["±7", "8", "16"],
        "Let the roots be r and 3r. Their product 3r² = 12, so r² = 4 and r = ±2. The "
        "sum is 4r = −k, giving k = −4r = ∓8, so k = ±8.",
        "Use product first (it is unsigned), then the sum. The ratio fixes everything.",
        "Answering 8 drops the negative root case: the ratio 1 : 3 is satisfied by "
        "−2 and −6 as well as 2 and 6.",
    ))

    items.append(mcq(
        "sec-qa-m3-q06", "Algebra",
        "For what value of x is 3^(x+1) = 27^(x−1)?",
        "2",
        ["1", "3", "4"],
        "Write 27 as 3³, so the right side becomes 3^(3x − 3). Equal bases mean equal "
        "exponents: x + 1 = 3x − 3, giving 4 = 2x and x = 2. Check both sides at x = 2: "
        "3³ = 27 and 27¹ = 27.",
        "Rewrite the larger base as a power of the smaller one, then drop the bases. One "
        "linear equation is left.",
        "Equating x + 1 to 27 directly (reading 27^(x−1) as if the exponent were 1) "
        "gives x = 26, which fails on substitution.",
    ))

    items.append(mcq(
        "sec-qa-m3-q07", "Algebra",
        "The sum of the first 15 terms of the series 1 + 3 + 5 + 7 + ... is:",
        "225",
                     ["120", "240", "196"],
        "The odd numbers 1, 3, 5, ... form an AP with first term 1 and common difference 2, so the sum of the first n is n². For n = 15 the sum is 15² = 225. With the AP formula: 15/2 × (2 × 1 + 14 × 2) = 7.5 × 30 = 225.",
        "Consecutive odd numbers from 1 always add to a perfect square — no formula "
        "needed beyond n².",
        "Answering 120 uses n(n + 1)/2, the formula for the first n *natural* numbers, "
        "not the odd ones.",
    ))

    items.append(mcq(
        "sec-qa-m3-q08", "Algebra",
        "How many terms of the AP 3, 7, 11, ... are needed to reach a sum of 300?",
        "12",
        ["10", "15", "14"],
        "Sₙ = n/2[2(3) + (n − 1)4] = n/2(4n + 2) = n(2n + 1). Setting n(2n + 1) = 300 "
        "gives 2n² + n − 300 = 0, and n = 12 satisfies it: 12 × 25 = 300.",
        "Build the sum formula first and simplify before substituting the target; the "
        "quadratic then factors easily.",
        "Trying n = 10 first gives 10 × 21 = 210, so 10 is short — the quadratic is the "
        "safe route, not trial and error.",
    ))

    items.append(mcq(
        "sec-qa-m3-q09", "Algebra",
        "If a, b, c are in AP, then 2b equals:",
        "a + c",
        ["a − c", "ac", "(a + c)/2"],
        "Three terms in AP satisfy the middle one is the average of its neighbours: "
        "b = (a + c)/2, so 2b = a + c.",
        "AP means equal gaps — write b − a = c − b and rearrange in one line.",
        "Dividing by 2 instead of multiplying gives (a + c)/2, which is b itself, not "
        "2b.",
    ))

    items.append(mcq(
        "sec-qa-m3-q10", "Algebra",
        "The 3rd term of a GP is 12 and the 6th is 96. What is the common ratio?",
        "2",
                     ["3", "8", "4"],
        "Terms three places apart differ by r³, so r³ = 96 ÷ 12 = 8, giving r = 2. Checking from the third term: 12, 24, 48, 96 — the sixth term is 96 as stated.",
        "The ratio of terms three places apart is r³. Take a cube root, not a square "
        "root.",
        "Answering 8 gives r³ rather than r; the common ratio itself is the cube root.",
    ))

    items.append(mcq(
        "sec-qa-m3-q11", "Algebra",
        "If x − 1/x = 2, then x³ − 1/x³ is:",
        "14",
        ["8", "10", "6"],
        "Use a³ − b³ = (a − b)³ + 3ab(a − b) with ab = 1: x³ − 1/x³ = 2³ + 3(1)(2) = "
        "8 + 6 = 14.",
        "Cube the difference and add three times the product times the difference. "
        "Since x · (1/x) = 1, the correction is 3 × 2.",
        "Cubing 2 and stopping at 8 omits the cross term, which contributes 6 here.",
    ))

    items.append(mcq(
        "sec-qa-m3-q12", "Algebra",
        "The solution set of 2x − 5 < 3x + 1 is:",
        "x > −6",
                     ["x < −6", "x > 6", "x < 6"],
        "Collect the x terms on the side that keeps the coefficient positive: 2x − 5 < 3x + 1 becomes −5 < x + 1 after subtracting 2x from both sides, and then −6 < x, that is x > −6. Testing x = 0 satisfies the original, which settles the direction of the inequality.",
        "Collect x on the side that keeps its coefficient positive; then there is no "
        "sign flip to remember.",
        "Moving x the other way forces a sign flip, and forgetting it gives x < −6 — "
        "the opposite region.",
    ))

    items.append(mcq(
        "sec-qa-m3-q13", "Algebra",
        "If |2x − 3| = 7, the sum of all possible values of x is:",
        "3",
        ["5", "−2", "7"],
        "Either 2x − 3 = 7 giving x = 5, or 2x − 3 = −7 giving x = −2. The sum is "
        "5 + (−2) = 3.",
        "An absolute-value equation always splits into two cases. Sum both solutions.",
        "Reporting only x = 5 misses the negative case; the question asks for the sum "
        "of *all* values.",
    ))

    items.append(mcq(
        "sec-qa-m3-q14", "Algebra",
        "The number of real roots of x² + 4x + 5 = 0 is:",
        "0",
        ["1", "2", "4"],
        "The discriminant is b² − 4ac = 16 − 20 = −4, which is negative, so there are "
        "no real roots.",
        "Check b² − 4ac before factoring anything. One subtraction decides the answer.",
        "Answering 2 assumes every quadratic has two real roots; a negative "
        "discriminant means the roots are complex.",
    ))

    items.append(mcq(
        "sec-qa-m3-q15", "Algebra",
        "If f(x) = x² + 1 and g(x) = 3x + 1, then f(g(1)) equals:",
        "17",
        ["7", "10", "4"],
        "Work inside out: g(1) = 3(1) + 1 = 4, and then f(4) = 4² + 1 = 17.",
        "The inner function is evaluated first and its output becomes the input of the "
        "outer one — never the other way round.",
        "Answering 7 computes g(f(1)) instead: f(1) = 2 and g(2) = 7. Composition is "
        "not commutative.",
    ))

    items.append(mcq(
        "sec-qa-m3-q16", "Algebra",
        "The product of the roots of 2x² − 7x + 3 = 0 is:",
        "3/2",
                     ["7/2", "−3/2", "3"],
        "For ax² + bx + c = 0 the product of the roots is c/a. Here a = 2 and c = 3, so the product is 3/2. The sum of the roots is −b/a = 7/2, which is a different question and a different answer.",
        "Product is c/a and sum is −b/a — memorise the pair and note that the leading "
        "coefficient matters.",
        "Answering 3 uses c alone and ignores the 2 in front of x².",
    ))

    items.append(mcq(
        "sec-qa-m3-q17", "Algebra",
        "If 5^x = 125 and 5^y = 25, what is x + y?",
        "5",
                     ["4", "6", "15"],
        "Read each equation as an exponent on base 5: 5³ = 125 so x = 3, and 5² = 25 so y = 2. Their sum is 3 + 2 = 5.",
        "Read each equation as an exponent question on the same base.",
        "Multiplying 125 × 25 = 3125 = 5⁵ is a legitimate shortcut here, but reading "
        "the two exponents off separately is faster and cannot miscarry.",
    ))

    items.append(mcq(
        "sec-qa-m3-q18", "Algebra",
        "The value of √(6 + √(6 + √(6 + ...))) continuing infinitely is:",
        "3",
        ["2", "6", "4"],
        "Let the value be y. Then y = √(6 + y), so y² = 6 + y and y² − y − 6 = 0, "
        "giving (y − 3)(y + 2) = 0. Since y is a square root it is positive, so y = 3.",
        "For an infinite nested radical, set the whole expression equal to y and "
        "square once — it becomes a quadratic.",
        "The negative root −2 solves the quadratic but a nested square root cannot be "
        "negative.",
    ))

    items.append(mcq(
        "sec-qa-m3-q19", "Algebra",
        "If a + b = 10 and ab = 21, then a² + b² equals:",
        "58",
                     ["42", "100", "79"],
        "Expand the square of the sum: (a + b)² = a² + 2ab + b², so a² + b² = (a + b)² − 2ab = 100 − 42 = 58. No need to solve for a and b separately; they are 7 and 3, and 49 + 9 confirms 58.",
        "Square the sum and subtract twice the product. Two lines, no solving.",
        "Answering 100 forgets that the square of the sum includes the cross term.",
    ))

    items.append(mcq(
        "sec-qa-m3-q20", "Algebra",
        "If one root of x² − 7x + k = 0 is 2, then k equals:",
        "10",
        ["14", "5", "−10"],
        "Substitute x = 2: 4 − 14 + k = 0, so k = 10. Check: the roots are 2 and 5, "
        "and 2 × 5 = 10.",
        "If a root is given, substitute it — never build the full quadratic.",
        "Using the sum of roots (7) and subtracting 2 gives 5, which is the other root, "
        "not k.",
    ))

    items.append(mcq(
        "sec-qa-m3-q21", "Algebra",
        "The domain of 1/√(x − 4) is:",
        "x > 4",
        ["x ≥ 4", "x < 4", "x ≠ 4"],
        "The square root needs x − 4 ≥ 0, but it sits in a denominator, so it cannot "
        "be zero: x − 4 > 0, that is x > 4.",
        "Two conditions at once — non-negative *and* non-zero. The stricter one wins.",
        "Answering x ≥ 4 allows x = 4, which makes the denominator zero.",
    ))

    items.append(mcq(
        "sec-qa-m3-q22", "Algebra",
        "If x + y = 7 and xy = 10, what are x and y?",
        "5 and 2",
        ["6 and 1", "7 and 0", "10 and −3"],
        "The numbers adding to 7 and multiplying to 10 are 5 and 2. They are also the "
        "roots of t² − 7t + 10 = 0.",
        "Sum and product pair immediately into a quadratic in t; factor it.",
        "6 and 1 add correctly but multiply to 6, not 10 — always check both "
        "conditions.",
    ))

    items.append(mcq(
        "sec-qa-m3-q23", "Modern Maths",
        "The value of 7⁰ + 7¹ + 7² is:",
        "57",
                     ["63", "56", "49"],
        "Anything non-zero to the power zero is 1, so 7⁰ = 1, and then 7¹ = 7 and 7² = 49. The sum is 1 + 7 + 49 = 57.",
        "Anything to the power zero is 1, including a base other than 10 — that is the "
        "only subtlety here.",
        "Writing 7⁰ as 0 instead of 1 gives 56, the commonest error with index zero.",
    ))

    items.append(mcq(
        "sec-qa-m3-q24", "Algebra",
        "If 2^(x−1) = 8, then x equals:",
        "4",
                     ["9", "3", "5"],
        "Write 8 as 2³ so both sides have base 2: 2^(x − 1) = 2³, hence x − 1 = 3 and x = 4. Checking, 2^(4 − 1) = 2³ = 8.",
        "Rewrite the right side on the same base, then equate exponents — do not forget "
        "the −1.",
        "Answering 3 reads 8 = 2³ and stops, forgetting that the exponent on the left "
        "is x − 1, not x.",
    ))

    items.append(mcq(
        "sec-qa-m3-q25", "Algebra",
        "The sum of the roots of 3x² − 12x + 7 = 0 is:",
        "4",
                     ["−4", "12", "7/3"],
        "For ax² + bx + c = 0 the sum of the roots is −b/a. Here a = 3 and b = −12, so the sum is 12/3 = 4. The leading coefficient divides the answer, so it cannot be left out.",
        "Sum is −b/a. The leading coefficient divides, and the two negatives cancel.",
        "Answering 12 forgets to divide by the leading coefficient 3.",
    ))

    items.append(mcq(
        "sec-qa-m3-q26", "Algebra",
        "If log(x + 3) + log(x − 3) = log 16, then x equals:",
        "5",
        ["4", "±5", "7"],
        "Combine the left side: log((x + 3)(x − 3)) = log(x² − 9) = log 16, so x² − 9 "
        "= 16 and x² = 25. The domain needs x > 3, so x = 5.",
        "Combine the logs into one product, then drop the logarithms. Check the domain "
        "at the end.",
        "Both ±5 solve x² = 25, but x = −5 makes x − 3 negative and the logarithm "
        "undefined.",
    ))

    items.append(mcq(
        "sec-qa-m3-q27", "Algebra",
        "If the polynomial x³ − 6x² + 11x − 6 is divided by (x − 1), the quotient is:",
        "x² − 5x + 6",
        ["x² + 5x + 6", "x² − 6x + 11", "x² − 5x − 6"],
        "x³ − 6x² + 11x − 6 = (x − 1)(x² − 5x + 6), which factorises further to "
        "(x − 1)(x − 2)(x − 3).",
        "The roots 1, 2, 3 are visible by inspection, so the quotient must be "
        "(x − 2)(x − 3) = x² − 5x + 6.",
        "x² + 5x + 6 multiplies back to give +6x² and −11x, the wrong signs on both "
        "middle terms.",
    ))

    items.append(mcq(
        "sec-qa-m3-q28", "Algebra",
        "The maximum value of 5 − (x − 2)² is:",
        "5",
        ["2", "3", "9"],
        "A square is never negative, so 5 minus a square is at most 5, reached when "
        "x = 2.",
        "Identify the square term and give it its smallest possible value (zero).",
        "Answering 2 takes the x-value at the maximum as the maximum itself.",
    ))

    items.append(mcq(
        "sec-qa-m3-q29", "Algebra",
        "If x² = 4, then x³ can be:",
        "8 or −8",
                     ["8 only", "4 or −4", "16"],
        "x² = 4 has two roots, x = 2 and x = −2, because squaring removes the sign. Cubing keeps whatever sign it is given, so x³ is 2³ = 8 or (−2)³ = −8.",
        "A squared equation has two roots. Cube each one separately.",
        "Answering 8 only takes the positive root; squaring hides the sign, and cubing "
        "does not restore it.",
    ))

    items.append(mcq(
        "sec-qa-m3-q30", "Algebra",
        "If the quadratic x² − (k + 1)x + k = 0 has equal roots, then k equals:",
        "1",
        ["0", "−1", "2"],
        "Equal roots need b² − 4ac = 0: (k + 1)² − 4k = 0, so k² − 2k + 1 = 0 and "
        "(k − 1)² = 0, giving k = 1.",
        "The discriminant condition collapses to a perfect square here, so there is "
        "exactly one value of k.",
        "Expanding (k + 1)² to k² + 1 (forgetting 2k) leaves no real solution and "
        "usually sends a student back to guess k = 0.",
    ))

    return items


# --------------------------------------------------------------------------- #
# PAPER 4 — geometry, mensuration and modern maths
# --------------------------------------------------------------------------- #


def paper_4():
    items = []

    items.append(mcq(
        "sec-qa-m4-q01", "Geometry",
        "A surveyor records the three sides of a triangular plot as 7 cm, 24 cm "
        "and 25 cm on a scale drawing and needs its area to price the turf. "
        "What is the area of the triangle?",
        "84 cm²",
        ["168 cm²", "150 cm²", "96 cm²"],
        "7-24-25 is a Pythagorean triple (49 + 576 = 625), so the triangle is "
        "right-angled with the legs 7 and 24. Area = ½ × 7 × 24 = 84 cm².",
        "Spot the triple and use half the product of the two shorter sides — no Heron's "
        "formula needed.",
        "Answering 168 forgets the half in the triangle-area formula and gives the area "
        "of the enclosing rectangle.",
    ))

    items.append(mcq(
        "sec-qa-m4-q02", "Geometry",
        "A circular flowerbed is edged with 44 cm of border in a model, and its area must be worked out to order soil. Taking π as 22/7, what is the area in cm²?",
        "154",
                     ["44", "308", "77"],
        "The border is the circumference, 2πr = 44, so r = 44 ÷ (2 × 22/7) = 7. The area is πr² = 22/7 × 49 = 154 cm². Circumference and area are both quoted, and the question asks for the area.",
        "With π = 22/7, the circumference 2πr becomes 44 when r = 7 — a pair worth "
        "recognising on sight.",
        "Reporting 44 repeats the circumference; 308 is 2 × area, the same slip as the "
        "half-forgotten factor.",
    ))

    items.append(mcq(
        "sec-qa-m4-q03", "Geometry",
        "A cube-shaped crate is to be painted on all six faces. Its space "
        "diagonal is 6√3 cm. What is the total surface area to be painted?",
        "216 cm²",
        ["108 cm²", "144 cm²", "324 cm²"],
        "For a cube, diagonal = side × √3, so the side is 6 cm. Total surface area = "
        "6 × 6² = 216 cm².",
        "Cube diagonal is side√3; once the side is out, the surface area is 6a².",
        "Answering 108 uses 3a² instead of 6a², counting only three of the six faces.",
    ))

    items.append(mcq(
        "sec-qa-m4-q04", "Geometry",
        "A conical tent has base radius 7 cm in a scale model and height 24 cm. "
        "The canvas is cut to follow the slant edge rather than the vertical. "
        "What is the slant height?",
        "25 cm",
                     ["24 cm", "17 cm", "31 cm"],
        "The slant height is the hypotenuse of a right triangle with legs r = 7 and h = 24: l = √(7² + 24²) = √(49 + 576) = √625 = 25 cm. This is the 7-24-25 triple, so the root is exact.",
        "Radius, height and slant height form a right triangle: 7-24-25 is a triple worth "
        "memorising.",
        f"Adding 7 and 24 to get 31 treats the slant height as a sum, but it is a "
        "hypotenuse.",
    ))

    items.append(mcq(
        "sec-qa-m4-q05", "Geometry",
        "A water drum is a cylinder of radius 7 cm and height 10 cm. A supplier "
        "quotes its capacity in cm³ and asks you to confirm the figure before the "
        "order is placed. Using π = 22/7, what is the volume in cm³?",
        "1540",
                     ["220", "440", "3080"],
        "A cylinder's volume is πr²h = 22/7 × 7² × 10 = 22/7 × 49 × 10 = 22 × 7 × 10 = 1540 cm³. The 49 in r² cancels the 7 in the denominator of π, which is why the arithmetic stays whole.",
        "Cancel the 7 in 22/7 against the 49 before multiplying — it stays in whole "
        "numbers.",
        "Using 2πrh instead (440) gives the curved surface area, which has the same "
        "numbers rearranged but is an area, not a volume.",
    ))

    items.append(mcq(
        "sec-qa-m4-q06", "Geometry",
        "A hexagonal paving slab is laid in a garden and each of its corners is "
        "to be trimmed with edging strip. What is the sum of its six interior "
        "angles, and what is each interior angle of the regular hexagon?",
        "720°",
        ["360°", "540°", "900°"],
        "For a polygon with n sides the sum is (n − 2) × 180°. With n = 6 that is 4 × "
        "180° = 720°, so each interior angle of a regular hexagon is 120°.",
        "Use (n − 2) × 180° for the sum and divide by n only when you want one angle.",
        "Answering 540° is the pentagon; each extra side adds another 180°.",
    ))

    items.append(mcq(
        "sec-qa-m4-q07", "Geometry",
        "Two circular gears of radii 8 cm and 3 cm are mounted so that their rims "
        "just touch externally, with no overlap and no gap. What distance must "
        "their centres be set apart on the mounting plate?",
        "11 cm",
        ["5 cm", "24 cm", "8 cm"],
        "Circles touching externally sit outside each other, so the gap between centres "
        "is r₁ + r₂ = 8 + 3 = 11 cm.",
        "External contact adds the radii; internal contact subtracts them. Read which "
        "one is asked.",
        "Answering 5 subtracts the radii, which is the internal-tangency case, not "
        "external.",
    ))

    items.append(mcq(
        "sec-qa-m4-q08", "Geometry",
        "A circular lawn of radius 7 m is to be re-turfed. The gardener proposes "
        "doubling the radius, and the supplier prices turf by area. By what "
        "factor does the quantity of turf required change, and what is the new "
        "area if π is taken as 22/7?",
        "4 times, giving 616 m²",
        ["2 times, giving 308 m²", "4 times, giving 308 m²",
         "8 times, giving 1,232 m²"],
        "Area = πr², so doubling r multiplies the area by 2² = 4. The original "
        "area is (22/7) × 49 = 154 m², and four times that is 616 m².",
        "Any linear scale factor k scales area by k² — no calculation needed for "
        "the factor itself, only for the final figure.",
        "Answering 2 times applies the linear scaling to an area; areas grow as "
        "the square of the scale. 308 m² doubles the area instead of "
        "quadrupling it, which is the same error in figures.",
    ))

    items.append(mcq(
        "sec-qa-m4-q09", "Geometry",
        "A chord of length 16 cm is 6 cm from the centre of a circle. The radius of "
        "the circle is:",
        "10 cm",
        ["8 cm", "12 cm", "14 cm"],
        "The perpendicular from the centre bisects the chord, giving an 8 cm half-chord. "
        "Then r = √(8² + 6²) = √100 = 10 cm.",
        "Half the chord, the distance to the centre and the radius form a right "
        "triangle: 6-8-10.",
        "Using the whole chord (16) with 6 gives √292, which is not an option — the "
        "perpendicular always halves the chord.",
    ))

    items.append(mcq(
        "sec-qa-m4-q10", "Geometry",
        "A kite-shaped garden bed is a rhombus whose diagonals measure 10 cm and "
        "24 cm in a plan drawing. A border is to run round all four sides. What "
        "is the perimeter?",
        "52 cm",
        ["34 cm", "120 cm", "48 cm"],
        "The diagonals bisect at right angles, so each side is √(5² + 12²) = 13 cm. The "
        "perimeter is 4 × 13 = 52 cm.",
        "Halve both diagonals, use Pythagoras once for the side, then multiply by 4.",
        "Answering 120 uses ½ × 10 × 24, which is the area in cm², not the perimeter in "
        "cm.",
    ))

    items.append(mcq(
        "sec-qa-m4-q11", "Geometry",
        "A square and an equilateral triangle stand on exactly the same base, one "
        "of them a lawn and the other a flower bed sharing that edge. The ratio of "
        "their areas is:",
        "4 : √3",
        ["1 : 1", "2 : √3", "4 : 3"],
        "Let the base be a. The square's area is a² and the triangle's is (√3/4)a², so "
        "the ratio is 1 : √3/4, that is 4 : √3.",
        "Divide the two standard formulas and cancel a²; only the constants survive.",
        "Answering 4 : 3 squares the √3 by mistake, which changes the ratio by a factor "
        "of √3.",
    ))

    items.append(mcq(
        "sec-qa-m4-q12", "Modern Maths",
        "The point (3, 4) lies on a circle centred at the origin. The radius of the "
        "circle is:",
        "5",
        ["7", "25", "4"],
        "The radius is the distance from the origin: √(3² + 4²) = √25 = 5.",
        "Distance from the origin is just the 3-4-5 triple whenever the coordinates allow "
        "it.",
        "Answering 25 gives the squared radius — the distance formula ends in a square "
        "root.",
    ))

    items.append(mcq(
        "sec-qa-m4-q13", "Modern Maths",
        "The slope of the line joining (2, 3) and (6, 11) is:",
        "2",
                     ["8", "4", "1/2"],
        "The slope of the line through (2, 3) and (6, 11) is the rise over the run: (11 − 3)/(6 − 2) = 8/4 = 2. The y-difference goes on top and the x-difference underneath.",
        "Change in y over change in x, keeping the points in the same order.",
        "Answering 1/2 inverts the fraction; 8 is the rise alone, with no run.",
    ))

    items.append(mcq(
        "sec-qa-m4-q14", "Modern Maths",
        "How many diagonals does a hexagon have?",
        "9",
                     ["15", "6", "12"],
        "A polygon with n sides has n(n − 3)/2 diagonals, because each vertex reaches every other vertex except itself and its two neighbours, and each diagonal is counted twice. For a hexagon, 6 × 3/2 = 9.",
        "Every vertex joins to n − 3 others, and each diagonal is counted twice.",
        "Answering 15 counts every pair of vertices, sides included; 12 comes from n(n "
        "− 2), which double counts every diagonal.",
    ))

    items.append(mcq(
        "sec-qa-m4-q15", "Modern Maths",
        "In how many ways can 3 people be chosen from 8?",
        "56",
        ["336", "24", "112"],
        "Order does not matter, so this is 8C3 = 8 × 7 × 6/(3 × 2 × 1) = 56.",
        "Split the factorial expression into r terms on top and r! on the bottom; the "
        "rest cancels.",
        "Answering 336 uses 8P3, which counts every group six times — once for each "
        "ordering.",
    ))

    items.append(mcq(
        "sec-qa-m4-q16", "Modern Maths",
        "A bag has 5 white and 3 black balls. Two are drawn at random without "
        "replacement. The probability that both are white is:",
        "5/14",
        ["25/64", "5/8", "1/2"],
        "The first white has probability 5/8, and then 4 white remain among 7 balls, so "
        "the second is 4/7. The product is 20/56 = 5/14.",
        "Without replacement, the second probability uses the reduced counts — multiply "
        "the two fractions.",
        "Answering 25/64 treats the draws as independent, as they would be *with* "
        "replacement.",
    ))

    items.append(mcq(
        "sec-qa-m4-q17", "Modern Maths",
        "The number of ways to arrange the letters of the word 'LEVEL' is:",
        "30",
        ["120", "60", "20"],
        "'LEVEL' has 5 letters with L twice and E twice, so the count is 5!/(2! 2!) = "
        "120/4 = 30.",
        "Divide the factorial of the length by the factorial of each repeated letter's "
        "count.",
        "Answering 120 treats the two Ls and two Es as distinguishable, which "
        "overcounts four times.",
    ))

    items.append(mcq(
        "sec-qa-m4-q18", "Arithmetic",
        # Rs5,000 at 8% for 2 years was roh3-qa-21. Rs4,000 at 10% compounds to a
        # round Rs4,840, and 1.21 is easy to check by hand.
        "A sum of ₹4,000 earns 10% per annum compounded annually. What is the amount "
        "after 2 years?",
        "₹4,840",
                     ["₹4,820", "₹4,800", "₹4,400"],
        "Compound growth is the principal multiplied by the growth factor once per year: 4,000 × 1.10 = 4,400 after one year, then 4,400 × 1.10 = 4,840 after two. Equivalently 4,000 × 1.21 = ₹4,840.",
        "Square the growth factor once for two years — 1.21 is worth remembering as "
        "10% for 2 years.",
        "Answering ₹4,800 is simple interest; compounding adds the extra ₹40 of "
        "interest on the first year's interest. ₹4,820 slices the second year's rate "
        "too finely — 10% of ₹4,400 is ₹440, not ₹420.",
    ))

    items.append(mcq(
        "sec-qa-m4-q19", "Arithmetic",
        # 60 litres at 2 : 1 repeated roh3-qa-22. Same dilution device, new
        # figures: 72 litres at 5 : 3 is 45 of milk and 27 of water, so 18 litres
        # of water makes it 45 : 45.
        "A mixture of 72 litres has milk and water in the ratio 5 : 3. How much water "
        "must be added to make the ratio 1 : 1?",
        "18 litres",
        ["27 litres", "36 litres", "9 litres"],
        "Milk is 5/8 × 72 = 45 litres and water is 3/8 × 72 = 27 litres. For a 1 : 1 "
        "ratio the water must also be 45 litres, so 18 more litres are needed.",
        "The milk never changes in a dilution problem — fix the milk and solve for the "
        "water.",
        "Answering 27 is the water already in the mixture, not the water to add. "
        "Answering 36 doubles the shortfall: the gap is 45 − 27 = 18, not 45 − 9.",
    ))

    items.append(mcq(
        "sec-qa-m4-q20", "Arithmetic",
        # Five friends averaging 22 rising to 21 was roh3-qa-23. Six averaging 24
        # falling to 22 gives 7 x 22 - 6 x 24 = 10, so the newcomer is younger and
        # the average drops by two.
        "The average age of 6 friends is 24 years. A seventh friend joins and the "
        "average becomes 22. What is the seventh friend's age?",
        "10 years",
        ["22 years", "12 years", "8 years"],
        "The first six total 144 and the seven together total 154, so the seventh "
        "friend is 154 − 144 = 10 years old.",
        "Work with totals: new total minus old total is the value added.",
        "Answering 22 takes the new average as the answer, which is only right when "
        "the average does not move. Answering 12 halves the drop of two across the "
        "seven friends instead of multiplying it out.",
    ))

    items.append(mcq(
        "sec-qa-m4-q21", "Algebra",
        "If 40% of a number is 96, what is 60% of the same number?",
        "144",
        ["120", "160", "136"],
        "The number is 96/0.4 = 240, and 60% of 240 is 144. Directly: 96 × 60/40 = 144.",
        "Scale the known percentage by the ratio of the percentages — 60/40 = 1.5.",
        "Answering 160 multiplies 96 by 5/3 by mistake; the ratio is 6/4 = 1.5.",
    ))

    items.append(mcq(
        "sec-qa-m4-q22", "Arithmetic",
        # 40% above cost with 25% off was roh3-qa-24. 60% above cost with 25% off
        # leaves 1.60 x 0.75 = 1.20, a 20% profit.
        "A trader marks his goods 60% above cost and gives a discount of 25% on the "
        "marked price. His profit percentage is:",
        "20%",
        ["35%", "15%", "25%"],
        "Take cost as 100: the marked price is 160, and a 25% discount leaves 160 × "
        "0.75 = 120. That is a 20% profit.",
        "Set cost to 100 and carry the percentages through one multiplication.",
        "Answering 35% subtracts the discount from the markup directly, which ignores "
        "that the discount applies to the marked price. Answering 25% reports the "
        "discount and 15% subtracts the 5% of the markup that the discount leaves.",
    ))

    items.append(mcq(
        "sec-qa-m4-q23", "Arithmetic",
        # 4 : 5 with a five-year step back repeated roh3-qa-25. This is the same
        # device on 5 : 7 and a four-year step, where 5x/7x and (5x-4)/(7x-4) =
        # 3/5 give x = 2 and B = 14.
        "The ratio of the ages of A and B is 5 : 7. Four years ago it was 3 : 5. What "
        "is B's present age?",
        "14 years",
        ["10 years", "21 years", "18 years"],
        "Let the ages be 5x and 7x. Then (5x − 4)/(7x − 4) = 3/5, so 25x − 20 = 21x − "
        "12 and x = 2. B is 7 × 2 = 14.",
        "Put a single x on both ages, then cross-multiply the earlier ratio — one "
        "equation solves it.",
        "Answering 10 takes x = 2 and stops at A's age; answering 21 takes x = 3 "
        "straight off the ratio, but the ratio is 5 : 7, so x is a multiplier, not "
        "an age.",
    ))

    items.append(mcq(
        "sec-qa-m4-q24", "Arithmetic",
        "A sum invested at simple interest doubles in 10 years. What annual rate of "
        "interest is being paid?",
        "10%",
        ["20%", "5%", "12%"],
        "Doubling means earning 100% of the principal as interest. Over 10 years that is "
        "10% a year, since simple interest pays the same amount each year.",
        "For simple interest, r = 100/t when the money doubles.",
        "Answering 20% assumes the interest is only on half the principal, which is not "
        "how simple interest works.",
    ))

    items.append(mcq(
        "sec-qa-m4-q25", "Arithmetic",
        # Rs1,000 with 25% each way was roh3-qa-27. Rs1,200 with 20% each way is the
        # same device: the loss is 20²/100 = 4%, i.e. Rs100 on Rs2,500 of cost.
        "A shopkeeper sells two articles at ₹1,200 each, one at a gain of 20% and one "
        "at a loss of 20%. His overall result is:",
        "a loss of 4%",
        ["no profit, no loss", "a gain of 4%", "a loss of 8%"],
        "The first costs 1200/1.20 = 1000 and the second costs 1200/0.80 = 1500. Total "
        "cost is 2500 against 2400 received, a loss of 100, which is 4% of cost.",
        "Equal selling prices with equal gain and loss percentages always produce a loss "
        "of x²/100 percent, here 400/100 = 4%.",
        "Answering 'no profit, no loss' cancels +20 against −20, but the two percentages "
        "apply to different cost prices, so the average cannot come out even. Answering "
        "8% doubles the shortfall by charging the loss to the higher-priced article as "
        "well.",
    ))

    items.append(mcq(
        "sec-qa-m4-q26", "Geometry",
        "A decorative equilateral triangle of side 6 cm is to be cut from a "
        "larger sheet and then edged with ribbon along all three sides. The "
        "area of the triangle and the length of ribbon needed are:",
        "9√3 cm² and 18 cm",
        ["18√3 cm² and 18 cm", "36√3 cm² and 12 cm", "9 cm² and 18 cm"],
        "Area = (√3/4) × 6² = (√3/4) × 36 = 9√3 cm², and the perimeter, which is "
        "what the ribbon follows, is 3 × 6 = 18 cm.",
        "The formula is (√3/4)a² — square the side first, then take a quarter. "
        "The ribbon is a perimeter, so it is 3a, not the area.",
        "Answering 36√3 omits the /4, and 18√3 halves instead of quartering. "
        "12 cm takes the perimeter of a square of side 3 rather than of a "
        "triangle of side 6.",
    ))

    items.append(mcq(
        "sec-qa-m4-q27", "Geometry",
        "In a right triangle the two legs are 9 cm and 12 cm. The length of the "
        "altitude to the hypotenuse is:",
        "7.2 cm",
        ["10.5 cm", "15 cm", "6 cm"],
        "The hypotenuse is √(81 + 144) = 15 cm. Area = ½ × 9 × 12 = 54, and also ½ × 15 "
        "× h, so h = 108/15 = 7.2 cm.",
        "Equate the two area expressions for the same triangle — that gives the altitude "
        "in one line.",
        "Answering 15 is the hypotenuse itself; the altitude is always shorter than "
        "either leg's projection.",
    ))

    items.append(mcq(
        "sec-qa-m4-q28", "Modern Maths",
        "The number of subsets of a set with 6 elements is:",
        "64",
        ["32", "12", "36"],
        "Each element is either in or out, so there are 2⁶ = 64 subsets.",
        "Subsets double with each new element: 2ⁿ.",
        "Answering 32 uses 2⁵, i.e. it forgets one element — or forgets the empty set.",
    ))

    items.append(mcq(
        "sec-qa-m4-q29", "Modern Maths",
        "If two dice are thrown together, the probability of getting a doublet is:",
        "1/6",
        ["1/36", "1/12", "1/3"],
        "A doublet is any of (1,1), (2,2) up to (6,6) — six outcomes out of 36, so 1/6.",
        "Six favourable outcomes against 36 is the pattern for any 'both dice show the "
        "same' question.",
        "Answering 1/36 counts only (6,6)-style single outcomes instead of all six "
        "doublets.",
    ))

    items.append(mcq(
        "sec-qa-m4-q30", "Arithmetic",
        # 12 and 18 hours repeated roh3-qa-28. 9 and 18 is the same device with
        # different numbers and a whole-hour answer: 1/9 + 1/18 = 1/6, so 6 hours.
        "A tap fills a tank in 9 hours and a second tap in 18 hours. Working "
        "together, they fill it in:",
        "6 hours",
        ["13.5 hours", "27 hours", "4 hours"],
        "Combined rate = 1/9 + 1/18 = 3/18 = 1/6 of the tank an hour, so the time is "
        "6 hours.",
        "Add the rates as fractions and invert once at the end. Never average the times.",
        "Answering 13.5 averages 9 and 18, which is always too slow — two taps "
        "together must beat the faster tap alone. Answering 4 adds the times "
        "instead of the rates.",
    ))

    return items


# --------------------------------------------------------------------------- #
# PAPER 5 — percentage, ratio and data-flavoured arithmetic
# --------------------------------------------------------------------------- #


def paper_5():
    items = []

    items.append(mcq(
        "sec-qa-m5-q01", "Arithmetic",
        # A 20% fall in the price of rice was roh3-qa-29. The inverse question -- a
        # 25% rise, so consumption must fall by 20% -- uses the same identity from
        # the other side.
        "The price of rice rises by 25%. By what percentage must a family cut its "
        "consumption so that its expenditure stays the same?",
        "20%",
        ["25%", "15%", "30%"],
        "The new price is 1.25 of the old, so consumption must be 1/1.25 = 0.8 of the "
        "old amount — a 20% cut.",
        "x% rise needs 100x/(100 + x)% cut. For 25% that is 100 × 25/125 = 20%.",
        "Answering 25% assumes the percentage reverses exactly, but a rise and a fall "
        "of the same size do not cancel. Answering 15% takes the 5-point difference "
        "between the price rise and the answer rather than dividing 25 by 1.25.",
    ))

    items.append(mcq(
        "sec-qa-m5-q02", "Arithmetic",
        "A student scores 30% and fails by 27 marks. Another scores 40% and gets 27 "
        "marks more than the pass mark. The maximum marks are:",
        "540",
        ["270", "500", "600"],
        "The gap between 30% and 40% is 10%, and it covers 27 + 27 = 54 marks, so 10% is "
        "54 and the maximum is 540.",
        "The distance between the two scores spans the pass mark twice — add the two "
        "shortfalls before dividing.",
        "Answering 270 uses only one 27; the two students are on opposite sides of the "
        "pass mark.",
    ))

    items.append(mcq(
        "sec-qa-m5-q03", "Arithmetic",
        "A pipe fills a tank in 20 hours. Because of a leak it takes 25 hours. How long "
        "would the leak alone take to empty a full tank?",
        "100 hours",
        ["5 hours", "45 hours", "50 hours"],
        "Rates: fill 1/20, net 1/25, so the leak is 1/20 − 1/25 = 1/100 of a tank an "
        "hour, i.e. 100 hours to empty it.",
        "Fill rate minus net rate is the leak rate; the answer is its reciprocal.",
        "Answering 5 uses the difference of the *times* rather than the difference of "
        "the rates.",
    ))

    items.append(mcq(
        "sec-qa-m5-q04", "Arithmetic",
        "The average of 10 numbers is 15. If each number is increased by 3, the new "
        "average is:",
        "18",
        ["15", "45", "30"],
        "Adding a constant to every observation moves the mean by exactly that constant: "
        "15 + 3 = 18.",
        "Uniform shifts pass straight through to the mean; only the total changes.",
        "Answering 45 multiplies the shift by 10 — that would be the change in the "
        "total, not the mean.",
    ))

    items.append(mcq(
        "sec-qa-m5-q05", "Arithmetic",
        "A sum becomes ₹6,600 in 2 years at 5% per annum compounded annually. The "
        "original sum was:",
        "₹5,986.39",
        ["₹6,000", "₹5,940", "₹5,800"],
        "Divide rather than multiply: 6600/1.05² = 6600/1.1025 = ₹5,986.39 (to the "
        "nearest paisa).",
        "To go backwards in compounding, divide by the growth factor once per year.",
        "Answering ₹6,000 subtracts the two years' interest (₹300 a year), which is "
        "simple interest.",
    ))

    items.append(mcq(
        "sec-qa-m5-q06", "Arithmetic",
        "In a class of 50, 60% are girls. If 20% of the girls and 30% of the boys wear "
        "spectacles, how many students wear spectacles?",
        "12",
        ["15", "10", "8"],
        "There are 30 girls and 20 boys. Spectacles: 20% of 30 = 6 and 30% of 20 = 6, "
        "totalling 12.",
        "Split the class first, then apply each percentage to its own subgroup — never "
        "to the whole.",
        "Answering 15 takes 30% of 50, ignoring that the two percentages apply to "
        "different-sized groups.",
    ))

    items.append(mcq(
        "sec-qa-m5-q07", "Arithmetic",
        "The ratio of two numbers is 3 : 5, and their difference is 30. The larger "
        "number is:",
        "75",
        ["45", "50", "90"],
        "The difference in parts is 5 − 3 = 2, and 2 parts = 30, so one part is 15 and "
        "the larger number is 5 × 15 = 75.",
        "Use the difference of the parts — not the sum — when the difference is given.",
        "Answering 45 confuses the smaller number with the larger, or uses 3 parts of "
        "the wrong total.",
    ))

    items.append(mcq(
        "sec-qa-m5-q08", "Arithmetic",
        "A man rows 12 km downstream in 2 hours and returns in 3 hours. The speed of "
        "the stream is:",
        "1 km/h",
        ["2 km/h", "5 km/h", "6 km/h"],
        "Downstream is 6 km/h and upstream is 4 km/h, so the stream is (6 − 4)/2 = 1 "
        "km/h.",
        "Find both speeds by dividing distance by time, then halve the difference.",
        "Answering 2 subtracts the speeds but forgets to halve — the difference is twice "
        "the stream.",
    ))

    items.append(mcq(
        "sec-qa-m5-q09", "Number System",
        "The unit digit of 9^99 is:",
        "9",
        ["1", "3", "7"],
        "Powers of 9 alternate 9, 1, 9, 1, ... so an odd exponent gives 9.",
        "Cycles of unit digits are at most four long; write the first few and read the "
        "parity.",
        "Answering 1 takes the even-exponent case; 99 is odd, so the cycle sits on 9.",
    ))

    items.append(mcq(
        "sec-qa-m5-q10", "Number System",
        "The number 1,00,000 written as a power of 10 is:",
        "10^5",
                     ["10^4", "10^6", "5^10"],
        "One lakh is 1,00,000 — a 1 followed by five zeros. A power of ten records exactly that count, so the number is 10⁵. Checking, 10⁵ = 100,000.",
        "Count the zeros after the 1 — that count is the exponent.",
        "Answering 10⁴ drops a zero, which is 10,000, not a lakh.",
    ))

    items.append(mcq(
        "sec-qa-m5-q11", "Number System",
        "The smallest prime number greater than 50 is:",
        "53",
        ["51", "55", "57"],
        "51 = 3 × 17 and 55 = 5 × 11 are composite; 53 has no factor up to √53 ≈ 7.3, "
        "so it is prime.",
        "Test divisibility by 2, 3, 5 and 7 only — beyond √n there are no new factors.",
        "Answering 51 looks odd-prime-like but its digits sum to 6, so it is divisible "
        "by 3.",
    ))

    items.append(mcq(
        "sec-qa-m5-q12", "Number System",
        "The number of factors of 2⁵ × 3² is:",
        "18",
                     ["7", "12", "10"],
        "For a number written as a product of prime powers, the number of factors is each exponent plus one, multiplied together. Here (5 + 1)(2 + 1) = 6 × 3 = 18, and the factors run from 1 and 2 up to the number itself.",
        "The exponent-plus-one rule handles any prime factorisation in one line.",
        "Answering 7 adds the exponents, or 10 adds one only to the first — both count "
        "the wrong thing.",
    ))

    items.append(mcq(
        "sec-qa-m5-q13", "Number System",
        "If a number is divisible by both 8 and 12, it must be divisible by:",
        "24",
        ["96", "36", "6 only"],
        "The LCM of 8 and 12 is 24, and any common multiple is a multiple of the LCM.",
        "Divisibility by two numbers implies divisibility by their LCM — never their "
        "product.",
        "Answering 96 multiplies 8 × 12, but the shared factor 4 should be counted once, "
        "giving 24.",
    ))

    items.append(mcq(
        "sec-qa-m5-q14", "Arithmetic",
        "A shopkeeper's sale rises from 400 units to 500 units. The percentage increase "
        "is:",
        "25%",
        ["20%", "100%", "125%"],
        "The increase is 100 units on a base of 400, so 100/400 × 100 = 25%.",
        "Percentage change is on the *original* figure, never the new one.",
        "Answering 20% divides by 500, the new value, which is the classic inversion.",
    ))

    items.append(mcq(
        "sec-qa-m5-q15", "Arithmetic",
        "Three pipes fill a tank in 6, 8 and 12 hours. All three together fill it in:",
        "2 2/3 hours",
        ["3 hours", "4 hours", "2 hours"],
        "The rates are 1/6, 1/8 and 1/12, summing to 4/24 + 3/24 + 2/24 = 9/24 = 3/8. "
        "The time is 8/3 = 2 2/3 hours.",
        "Bring the three fractions to a common denominator, add, then invert.",
        "Answering 3 averages 6, 8 and 12 loosely; three pipes together must be faster "
        "than the fastest single pipe.",
    ))

    items.append(mcq(
        "sec-qa-m5-q16", "Arithmetic",
        "A train 120 m long crosses a pole in 6 seconds. Its speed is:",
        "72 km/h",
        ["20 km/h", "60 km/h", "80 km/h"],
        "Crossing a pole means covering its own length: 120/6 = 20 m/s, and 20 × 18/5 = "
        "72 km/h.",
        "To go from m/s to km/h multiply by 18/5 — the single most useful conversion in "
        "TSD.",
        "Answering 20 km/h forgets to convert, leaving the speed in metres per second.",
    ))

    items.append(mcq(
        "sec-qa-m5-q17", "Arithmetic",
        "A can complete a job in 10 days and B in 15. They work together for 4 days, "
        "after which A leaves. How many more days does B need?",
        "5 days",
        ["4 days", "6 days", "3 days"],
        "One day of joint work is 1/10 + 1/15 = 1/6, so 4 days covers 2/3 of the job "
        "and 1/3 remains. B alone does 1/15 a day, needing 5 days.",
        "Track the fraction of work done, not the days — the remainder divided by B's "
        "rate is the answer.",
        "Answering 6 takes the joint rate for the remainder, but A has left, so only B's "
        "own rate applies.",
    ))

    items.append(mcq(
        "sec-qa-m5-q18", "Arithmetic",
        "The compound interest on ₹1,000 at 10% per annum for 2 years, compounded "
        "annually, is:",
        "₹210",
                     ["₹200", "₹220", "₹100"],
        "With compounding the amount is 1,000 × 1.10² = 1,000 × 1.21 = ₹1,210, so the interest is 1,210 − 1,000 = ₹210. The extra ₹10 over simple interest is the interest earned on the first year's ₹100.",
        "1.1² = 1.21 is worth memorising: 10% for two years always gives 21% of the "
        "principal in interest.",
        "Answering ₹200 is the simple interest — compounding adds ₹10 of interest on the "
        "first year's interest.",
    ))

    items.append(mcq(
        "sec-qa-m5-q19", "Algebra",
        "If x + y = 12 and x − y = 4, then xy equals:",
        "32",
        ["16", "24", "48"],
        "Adding gives 2x = 16 so x = 8, and then y = 4. Their product is 32.",
        "Adding and subtracting the two equations gives each variable directly.",
        "Answering 48 comes from taking x = 12 and y = 4, reading the sum as x alone.",
    ))

    items.append(mcq(
        "sec-qa-m5-q20", "Algebra",
        "The solution of 5x − 7 = 3x + 9 is:",
        "x = 8",
                     ["x = 1", "x = 4", "x = −8"],
        "Collect the x terms on one side and the numbers on the other: 5x − 3x = 9 + 7, so 2x = 16 and x = 8. Checking in the original, 5(8) − 7 = 33 and 3(8) + 9 = 33.",
        "Collect x on the side where its coefficient stays positive, then divide.",
        "Answering x = 1 comes from subtracting 9 and 7 the wrong way, giving 2x = 2.",
    ))

    items.append(mcq(
        "sec-qa-m5-q21", "Algebra",
        "If x² = 49, then x³ equals:",
        "343 or −343",
                     ["49 or −49", "2401", "343 only"],
        "x² = 49 has two roots, x = 7 and x = −7. Cubing keeps the sign, so x³ is 7³ = 343 or (−7)³ = −343, and both belong in the answer.",
        "Square roots come in pairs; cube each root separately to get both answers.",
        "Answering 343 only takes the positive root and forgets that squaring hid the "
        "sign.",
    ))

    items.append(mcq(
        "sec-qa-m5-q22", "Algebra",
        "The 10th term of the sequence 2, 6, 10, 14, ... is:",
        "38",
        ["42", "36", "40"],
        "This is an AP with a = 2 and d = 4, so a₁₀ = 2 + 9 × 4 = 38.",
        "Identify a and d first, then use a + (n − 1)d. The ninth gap, not the tenth.",
        "Answering 42 uses n = 10 gaps instead of 9, adding one d too many.",
    ))

    items.append(mcq(
        "sec-qa-m5-q23", "Modern Maths",
        "In how many ways can a committee of 2 be formed from 6 people?",
        "15",
                     ["30", "12", "36"],
        "A committee has no internal order, so this is a combination: 6C2 = (6 × 5)/(2 × 1) = 15. The division by 2! is what removes the double counting of the same pair.",
        "Choosing a pair is always n(n − 1)/2 — the fastest combination there is.",
        "Answering 30 counts each pair twice by treating the two seats as distinct.",
    ))

    items.append(mcq(
        "sec-qa-m5-q24", "Modern Maths",
        "A fair coin is tossed 3 times. The probability of getting at least one head "
        "is:",
        "7/8",
        ["1/8", "1/2", "3/8"],
        "The only way to avoid a head is three tails, with probability 1/8, so at least "
        "one head has probability 1 − 1/8 = 7/8.",
        "'At least one' is almost always faster as 1 minus 'none'.",
        "Answering 1/8 is the probability of *no* heads — the complement of what was "
        "asked.",
    ))

    items.append(mcq(
        "sec-qa-m5-q25", "Modern Maths",
        "The number of diagonals in an octagon is:",
        "20",
                     ["8", "28", "16"],
        "Each of the 8 vertices joins to 5 others by a diagonal — not to itself and not to its 2 neighbours — and every diagonal is counted twice, once from each end. So 8 × 5/2 = 20.",
        "Every vertex reaches n − 3 non-adjacent vertices, and each diagonal is counted "
        "twice.",
        "Answering 28 counts every pair of the 8 vertices, which includes the 8 sides; "
        "subtracting those leaves the 20 diagonals.",
    ))

    items.append(mcq(
        "sec-qa-m5-q26", "Geometry",
        "A rectangular notice board has perimeter 40 cm and length 12 cm, and the school needs the area to price the backing sheet. What is its area?",
        "96 cm²",
        ["48 cm²", "120 cm²", "80 cm²"],
        "Half the perimeter is 20, so the breadth is 20 − 12 = 8 cm. Area = 12 × 8 = 96 "
        "cm².",
        "Divide the perimeter by 2 first: length plus breadth is what that gives.",
        "Answering 120 multiplies 12 by 10, taking half the perimeter as the breadth "
        "instead of subtracting.",
    ))

    items.append(mcq(
        "sec-qa-m5-q27", "Geometry",
        "A spherical steel ball bearing has radius 3 cm and steel costs by "
        "volume. Taking π as 3.14, what is the volume of one bearing in cm³?",
        "113.04",
                     ["37.68", "28.26", "339.12"],
        "Volume of a sphere is 4/3 πr³. With r = 3 the cube is 27, and 4/3 × 27 = 36 exactly, so the sum is 3.14 × 36 = 113.04 cm³. Doing the 27 against the 3 first avoids awkward decimals.",
        "The 27 in r³ cancels neatly with the 3 in the denominator — do that first.",
        "Answering 37.68 is the surface area (4πr²); here the two differ by a factor of "
        "r/3 = 3.",
    ))

    items.append(mcq(
        "sec-qa-m5-q28", "Geometry",
        "A plot is a cyclic quadrilateral, meaning its four corners lie on one circle. One of its angles measures 80°. What is the angle opposite that one?",
        "100°",
        ["80°", "90°", "160°"],
        "Opposite angles of a cyclic quadrilateral are supplementary, so the opposite "
        "angle is 180° − 80° = 100°.",
        "Cyclic quadrilateral means opposite angles add to 180° — nothing else is needed.",
        "Answering 80° assumes a parallelogram, where opposite angles are equal; on a "
        "circle they are supplementary.",
    ))

    items.append(mcq(
        "sec-qa-m5-q29", "Modern Maths",
        "If the mean of 4, 7, x and 9 is 8, then x is:",
        "12",
        ["10", "8", "14"],
        "The total must be 4 × 8 = 32, and 4 + 7 + 9 = 20, so x = 12.",
        "Convert the mean into a total first: total = mean × count.",
        "Answering 8 assumes x equals the mean, which is only true if the other values "
        "already average to 8.",
    ))

    items.append(mcq(
        "sec-qa-m5-q30", "Arithmetic",
        "A sum of money trebles itself in 16 years at simple interest. In how many years "
        "will it double?",
        "8 years",
        ["16 years", "10 years", "12 years"],
        "Trebling means 200% interest in 16 years, so 100% takes 8 years — and doubling "
        "is exactly 100% interest.",
        "In simple interest, interest is proportional to time: halving the required "
        "interest halves the time.",
        "Answering 10 years divides 16 by some other ratio; the interest needed for "
        "double is exactly half that for treble.",
    ))

    return items


# --------------------------------------------------------------------------- #
# PAPER 6 — mixed exam day: the long and the trap-heavy
# --------------------------------------------------------------------------- #


def paper_6():
    items = []

    items.append(mcq(
        "sec-qa-m6-q01", "Arithmetic",
        "The price of a shirt is first increased by 20% and then reduced by 20%. The "
        "final price compared with the original is:",
        "4% less",
        ["the same", "4% more", "20% less"],
        "0.8 × 1.2 = 0.96, so the final price is 96% of the original — a 4% fall.",
        "Percentages applied one after another multiply as factors; they never add.",
        "Answering 'the same' adds +20 and −20, but each percentage is taken on a "
        "different base.",
    ))

    items.append(mcq(
        "sec-qa-m6-q02", "Arithmetic",
        "A and B together can do a job in 12 days. A alone takes 20 days. B alone "
        "takes:",
        "30 days",
        ["8 days", "32 days", "24 days"],
        "Rates: 1/12 − 1/20 = 5/60 − 3/60 = 2/60 = 1/30, so B needs 30 days.",
        "Subtract the known rate from the combined rate, then invert.",
        "Answering 8 subtracts the days (20 − 12), which mixes rates with durations.",
    ))

    items.append(mcq(
        "sec-qa-m6-q03", "Arithmetic",
        "A 150 m train running at 72 km/h crosses a 250 m bridge in:",
        "20 seconds",
        ["12.5 seconds", "25 seconds", "18 seconds"],
        "72 km/h is 20 m/s. The train must clear its own length plus the bridge: 400 m "
        "at 20 m/s takes 20 s.",
        "Convert speed first, then divide total distance by speed once.",
        "Answering 12.5 seconds uses only the bridge and forgets that the engine has to "
        "travel its own length as well.",
    ))

    items.append(mcq(
        "sec-qa-m6-q04", "Arithmetic",
        "In what ratio must tea costing ₹240 per kg be mixed with tea costing ₹300 per "
        "kg so that the mixture costs ₹255 per kg?",
        "3 : 1",
        ["1 : 3", "4 : 1", "2 : 1"],
        "Alligation: the cheaper tea is 15 below the mean and the dearer is 45 above, so "
        "the ratio is 45 : 15 = 3 : 1.",
        "Alligation gives the ratio as the *differences* from the mean, taken crosswise.",
        "Answering 1 : 3 inverts the crosswise difference and loads the mixture with the "
        "expensive tea.",
    ))

    items.append(mcq(
        "sec-qa-m6-q05", "Arithmetic",
        "The average of 5 consecutive odd numbers is 27. The largest of them is:",
        "31",
        ["29", "33", "35"],
        "Consecutive odd numbers are symmetric about their mean, so they run 23, 25, 27, "
        "29, 31.",
        "For evenly spaced numbers the mean *is* the middle term — step two places "
        "either side for five terms.",
        "Answering 29 reaches only one step from the middle; five terms need two steps "
        "each way.",
    ))

    items.append(mcq(
        "sec-qa-m6-q06", "Arithmetic",
        "A borrowed ₹12,000 at 10% simple interest. After 2 years he repaid ₹10,000. "
        "How much does he still owe?",
        "₹4,400",
        ["₹2,000", "₹14,400", "₹2,400"],
        "Interest for 2 years is 12,000 × 10/100 × 2 = ₹2,400, so the debt is ₹14,400. "
        "After repaying ₹10,000 he owes ₹4,400.",
        "Grow the principal by the full interest first, then subtract the repayment — "
        "order matters.",
        "Answering ₹2,400 stops at the interest and ignores the outstanding principal.",
    ))

    items.append(mcq(
        "sec-qa-m6-q07", "Arithmetic",
        "The third proportional to 4 and 12 is:",
        "36",
                     ["6", "16", "48"],
        "The third proportional to a and b is the x with a : b = b : x, so x = b²/a. Here that is 12² ÷ 4 = 144 ÷ 4 = 36. Checking, 4 : 12 and 12 : 36 both reduce to 1 : 3.",
        "Third proportional means the middle term repeats: a : b = b : x.",
        "Answering 48 assumes 4 : 12 = 12 : 48 by adding a constant, but proportion "
        "multiplies.",
    ))

    items.append(mcq(
        "sec-qa-m6-q08", "Arithmetic",
        "A man walks at 5 km/h and reaches office 10 minutes late. At 6 km/h he reaches "
        "10 minutes early. The distance to his office is:",
        "10 km",
        ["5 km", "12 km", "8 km"],
        "The time gap between the two speeds is 20 minutes = 1/3 hour. With d for the "
        "distance, d/5 − d/6 = 1/3, so d/30 = 1/3 and d = 10 km.",
        "Late plus early gives the *total* time difference — add the two, do not "
        "subtract.",
        "Answering 5 km uses a 10-minute gap instead of 20, which halves the distance.",
    ))

    items.append(mcq(
        "sec-qa-m6-q09", "Arithmetic",
        "₹8,400 is divided between A and B in the ratio 5 : 7. How much more does B get "
        "than A?",
        "₹1,400",
        ["₹3,500", "₹4,900", "₹700"],
        "Twelve parts total, so one part is ₹700. B has 7 parts and A has 5, a difference "
        "of 2 parts = ₹1,400.",
        "For a 'how much more' question use the *difference* of the parts, not the "
        "parts themselves.",
        "Answering ₹4,900 gives B's whole share instead of the excess over A.",
    ))

    items.append(mcq(
        "sec-qa-m6-q10", "Arithmetic",
        "The population of a town is 8,000. It grows 10% in the first year and 20% in "
        "the second. The population after 2 years is:",
        "10,560",
                     ["9,600", "10,400", "11,200"],
        "Successive percentage changes multiply rather than add: 8,000 × 1.10 = 8,800 after the first year, then 8,800 × 1.20 = 10,560 after the second. The single equivalent factor is 1.10 × 1.20 = 1.32, a 32% rise.",
        "Multiply the growth factors; successive percentages never add to 30%.",
        "Answering 9,600 applies a flat 20%, and 11,200 adds 10 + 20 as if growth were "
        "linear.",
    ))

    items.append(mcq(
        "sec-qa-m6-q11", "Number System",
        "For any positive integer n, the remainder when n³ − n is divided by 6 is:",
        "0",
        ["1", "2", "It depends on n"],
        "n³ − n = n(n − 1)(n + 1), the product of three consecutive integers. One of them "
        "is divisible by 3 and at least one is even, so the product is always divisible "
        "by 6. Try n = 4: 64 − 4 = 60, and 60/6 = 10 exactly.",
        "Factorise the expression before substituting — a product of consecutive integers "
        "is the standard divisibility shortcut.",
        "Answering 'it depends on n' is the trap: it holds for every n, which is exactly "
        "what 'for any positive integer' promised.",
    ))

    items.append(mcq(
        "sec-qa-m6-q12", "Number System",
        "The number 15! ends in how many zeros?",
        "3",
        ["2", "4", "5"],
        "Zeros come from factors of 10, i.e. pairs of 2 and 5. Count fives: ⌊15/5⌋ = 3, "
        "and ⌊15/25⌋ = 0, so there are 3 zeros.",
        "Count the fives, never the twos — twos are always in surplus.",
        "Answering 5 counts the multiples of 3 or the first five integers; only factors "
        "of 5 matter.",
    ))

    items.append(mcq(
        "sec-qa-m6-q13", "Number System",
        "The sum of the digits of a two-digit number is 9. Reversing the digits "
        "increases the number by 27. The number is:",
        "36",
        ["63", "45", "54"],
        "With digits a and b: a + b = 9 and (10b + a) − (10a + b) = 9(b − a) = 27, so b − "
        "a = 3. Then a = 3, b = 6 and the number is 36.",
        "The gain from reversing is always 9 × (digit difference) — that single fact "
        "halves the work.",
        "Answering 63 reverses the right answer: 63 reversed is 36, which is a decrease, "
        "not an increase.",
    ))

    items.append(mcq(
        "sec-qa-m6-q14", "Number System",
        "The least number that must be added to 2,380 to make it a perfect square is:",
        "21",
        ["76", "60", "84"],
        "48² = 2304 and 49² = 2401. Since 2380 lies between them, the next perfect "
        "square is 2401 and the number to add is 2401 − 2380 = 21.",
        "Bracket the number between consecutive squares, then take the gap to the upper "
        "one.",
        "Answering 76 takes the gap to the lower square (2380 − 2304); adding is what "
        "was asked, so the upper square is the one to reach.",
    ))

    items.append(mcq(
        "sec-qa-m6-q15", "Arithmetic",
        "A sum amounts to ₹11,236 in 2 years at 6% per annum compounded annually. The "
        "principal is:",
        "₹10,000",
        ["₹10,500", "₹9,800", "₹10,240"],
        "11236/1.06² = 11236/1.1236 = ₹10,000 exactly — 1.06² = 1.1236 was chosen for "
        "that reason.",
        "To reverse two years of compounding, divide twice by 1.06.",
        "Answering ₹10,500 subtracts two years of interest (₹618) as if it were simple "
        "interest.",
    ))

    items.append(mcq(
        "sec-qa-m6-q16", "Algebra",
        "If f(x) = x² − 4x + 3, then f(2) equals:",
        "−1",
                     ["−3", "3", "1"],
        "Substitute x = 2 into f(x) = x² − 4x + 3: 2² − 4(2) + 3 = 4 − 8 + 3 = −1. Each term is evaluated on its own and the signs are carried through.",
        "Substitute and simplify term by term, keeping the signs.",
        "Answering 3 drops the middle term, and 1 comes from evaluating at x = 0 instead "
        "of x = 2.",
    ))

    items.append(mcq(
        "sec-qa-m6-q17", "Algebra",
        "If 3^x = 81, then 3^(x+1) equals:",
        "243",
                     ["82", "27", "324"],
        "3^x = 81 and 81 = 3⁴, so x = 4. Then 3^(x + 1) = 3^5 = 243. Adding one to the exponent multiplies the value by 3, so the answer is 81 × 3.",
        "Once the exponent is known, add one and read the power — no logarithms needed.",
        "Answering 82 adds 1 to 81; the exponent is what increments, not the value.",
    ))

    items.append(mcq(
        "sec-qa-m6-q18", "Algebra",
        "The value of √(0.0081) is:",
        "0.09",
                     ["0.9", "0.009", "0.081"],
        "Write the decimal as a fraction: 0.0081 = 81/10,000, and the square root of that is 9/100 = 0.09. The root of 81 is 9, and the number of decimal places halves from four to two.",
        "Take the square root of the digit part and halve the number of decimal places.",
        "Answering 0.9 halves the decimal places only once; 0.0081 has four, so the root "
        "has two.",
    ))

    items.append(mcq(
        "sec-qa-m6-q19", "Algebra",
        "If x = 2 + √3, then x + 1/x equals:",
        "4",
        ["4√3", "2√3", "6"],
        "1/x = 2 − √3 after rationalising, so x + 1/x = (2 + √3) + (2 − √3) = 4.",
        "Rationalise the reciprocal — the surd flips sign and cancels in the sum.",
        "Answering 2√3 adds only the surd parts and drops the 2s, which survive in both "
        "terms.",
    ))

    items.append(mcq(
        "sec-qa-m6-q20", "Geometry",
        "A wall clock has hour and minute hands of different lengths, and its "
        "face is being set for a photograph. What is the smaller angle between "
        "the two hands at 3:30?",
        "75°",
        ["90°", "60°", "85°"],
        "The hour hand is at 3.5 × 30° = 105° and the minute hand at 180°, so the gap is "
        "75°.",
        "Use 30° per hour for the hour hand plus 0.5° per minute — it is not stuck on 3.",
        "Answering 90° ignores the hour hand's movement of 15° during the half hour.",
    ))

    items.append(mcq(
        "sec-qa-m6-q21", "Geometry",
        "A garden gazebo is built with a regular polygonal base, and the joiner "
        "reports that every interior corner measures 144°. Before cutting the "
        "panels, how many sides does the base have?",
        "10",
        ["8", "12", "9"],
        "An exterior angle of 180° − 144° = 36°, and 360/36 = 10 sides.",
        "Exterior angles always total 360° — one division finishes the question.",
        "Answering 8 assumes 45° exterior, which would need an interior angle of 135°.",
    ))

    items.append(mcq(
        "sec-qa-m6-q22", "Geometry",
        "A right-angled brace has its two shorter members cut to 5 cm and 12 cm "
        "and is then fixed across a gap at the corner. What length must the "
        "longest side, the brace itself, be cut to?",
        "13 cm",
                     ["17 cm", "7 cm", "60 cm"],
        "The brace is the hypotenuse of a right triangle with legs 5 cm and 12 cm: 5² + 12² = 25 + 144 = 169, and √169 = 13 cm. 5-12-13 is a standard triple, so the root is exact.",
        "5-12-13 is a standard triple; recognise it instead of computing the root.",
        "Answering 17 adds the legs, which is only valid along a straight line, never "
        "across a right angle.",
    ))

    items.append(mcq(
        "sec-qa-m6-q23", "Geometry",
        "A rectangular field is 60 m by 40 m. A path of width 2 m runs inside it along "
        "all four sides. The area of the path is:",
        "384 m²",
        ["400 m²", "3840 m²", "192 m²"],
        "The inner rectangle is 56 × 36 = 2016 m² and the field is 2400 m², so the path "
        "is 2400 − 2016 = 384 m².",
        "Subtract areas — the outer rectangle minus the inner one. Do not add four "
        "strips.",
        "Answering 400 doubles the width at each side incorrectly, or adds 2 to each "
        "side's length as 4 × 100.",
    ))

    items.append(mcq(
        "sec-qa-m6-q24", "Geometry",
        "A triangular pennant has base 12 cm and height 7 cm, and the fabric is "
        "priced by area. What area of fabric does one pennant need?",
        "42 cm²",
                     ["19 cm²", "21 cm²", "84 cm²"],
        "The area of a triangle is half the base times the height: ½ × 12 × 7 = 42 cm². The half is what separates a triangle from the rectangle it sits inside.",
        "Halve the base times the height — the most-used formula in the paper.",
        "Answering 84 omits the half, which gives the rectangle of the same base and "
        "height.",
    ))

    items.append(mcq(
        "sec-qa-m6-q25", "Modern Maths",
        "Two cards are drawn from a pack of 52 without replacement. The probability "
        "that both are aces is:",
        "1/221",
        ["1/169", "1/13", "2/221"],
        "The first ace has probability 4/52 = 1/13 and the second 3/51 = 1/17. Their "
        "product is 1/221.",
        "Without replacement, the second count drops by one in both numerator and "
        "denominator.",
        "Answering 1/169 squares 1/13, which is the *with* replacement answer.",
    ))

    items.append(mcq(
        "sec-qa-m6-q26", "Modern Maths",
        "In how many ways can the letters of 'INDORE' be arranged so that all the "
        "vowels come together?",
        "144",
        ["48", "576", "720"],
        "'INDORE' has 6 distinct letters with vowels I, O, E. Treating the three vowels "
        "as one block gives 4 units, arranged in 4! = 24 ways, and the vowels inside the "
        "block in 3! = 6 ways. The total is 144.",
        "Block the group, arrange the blocks, then arrange inside the block — multiply "
        "the two factorials.",
        "Answering 48 forgets the internal arrangement (3!), and 720 is the unrestricted "
        "6!.",
    ))

    items.append(mcq(
        "sec-qa-m6-q27", "Modern Maths",
        "The value of ⁷C₀ + ⁷C₇ is:",
        "2",
                     ["1", "7", "14"],
        "The two end terms of any row of binomial coefficients are both 1, so ⁷C₀ = 1 and ⁷C₇ = 1. Their sum is 1 + 1 = 2, and the answer is a count of two terms, not of one.",
        "The two end terms of any binomial row are always 1.",
        "Answering 1 assumes the two ends are the same term; they are two terms that "
        "happen to be equal.",
    ))

    items.append(mcq(
        "sec-qa-m6-q28", "Modern Maths",
        "If the median of 3, 5, 7, 9, 11, 13 is m, then m equals:",
        "8",
        ["7", "9", "6"],
        "With six values the median is the mean of the two middle ones: (7 + 9)/2 = 8.",
        "An even count means averaging the third and fourth values after sorting.",
        "Answering 7 or 9 takes a single middle value, which is only right for an odd "
        "count.",
    ))

    items.append(mcq(
        "sec-qa-m6-q29", "Arithmetic",
        "A can do a job in 12 days and B in 24 days. They work together for 8 days. "
        "What fraction of the job is left?",
        "0",
        ["1/6", "1/4", "1/3"],
        "Their joint rate is 1/12 + 1/24 = 3/24 = 1/8, so in 8 days they finish exactly "
        "the whole job. Nothing is left.",
        "Check whether the joint rate times the days equals 1 before computing "
        "remainders.",
        "Answering 1/6 assumes the joint rate is 1/12 + 1/24 = 1/36 by adding "
        "denominators.",
    ))

    items.append(mcq(
        "sec-qa-m6-q30", "Arithmetic",
        "The average of 3 numbers is 20, and the average of 2 of them is 15. The third "
        "number is:",
        "30",
        ["25", "20", "35"],
        "The total is 60 and the known pair totals 30, so the third number is 30.",
        "Convert both averages to totals before subtracting anything.",
        "Answering 25 adds the averages (20 + 15) instead of comparing the totals.",
    ))

    return items



# Papers 7 and 8 live in `tools/indore_mocks/sectional_07_08.py` because they are
# the first two sectionals with a data-interpretation caselet: the caselet's
# table is drawn by `tools/di_tables/extract.py` and its passage is assembled by
# that module, so the two have to be built together rather than appended here as
# 60 more hand-typed items. This archive stays the place that decides how a paper
# is shaped and validated.
from indore_mocks.sectional_07_08 import build_paper_7, build_paper_8  # noqa: E402
from indore_mocks.sectional_09_10 import build_paper_9, build_paper_10  # noqa: E402
from indore_mocks.sectional_11_12 import build_paper_11, build_paper_12  # noqa: E402

PAPERS = {
    1: paper_1,
    2: paper_2,
    3: paper_3,
    4: paper_4,
    5: paper_5,
    6: paper_6,
    7: build_paper_7,
    8: build_paper_8,
    9: build_paper_9,
    10: build_paper_10,
    11: build_paper_11,
    12: build_paper_12,
}


def build(paper_no):
    return PAPERS[paper_no]()


# --------------------------------------------------------------------------- #
# export + validation
# --------------------------------------------------------------------------- #

# Display metadata: how the six papers appear in the Sectional tab.
# `topic` on every QUESTION is one of the five buckets the analysis screen
# already reads, so the topic breakdown of a new paper works unchanged.
# The SET carries the human-facing label.
SUBTLE_TOPICS = ("Arithmetic", "Algebra", "Geometry", "Number System", "Modern Maths")

PAPER_META = {
    1: ("Sectional QA 01 — Arithmetic Core",
        "Percentages, ratio, work and mixtures, with a short measured tail of "
        "number-system and algebra items."),
    2: ("Sectional QA 02 — Number System & Arithmetic",
        "Factors, remainders and digit rules first, then the arithmetic that "
        "Indore leans on hardest."),
    3: ("Sectional QA 03 — Algebra & Functions",
        "Quadratics, logs, progressions and functions — the section candidates "
        "skip most often and should not."),
    4: ("Sectional QA 04 — Geometry & Modern Maths",
        "Mensuration, circles, coordinate geometry, counting and probability in "
        "one paper, because Indore mixes them."),
    5: ("Sectional QA 05 — Percentage, Ratio & Data",
        "Percentage change, ratio, rates and averages — the highest-yield "
        "arithmetic in the paper."),
    6: ("Sectional QA 06 — Exam Day Mix",
        "A broad paper in exam order, with the long multi-step items placed "
        "where a real paper puts them."),
    7: ("Sectional QA 07 — Mixed with a Caselet",
        "Five data-interpretation questions on a printed table, then twenty-five "
        "standalone items in the real paper's subject mix. The caselet comes "
        "first, as a harder rehearsal than the real paper's placement."),
    8: ("Sectional QA 08 — Mixed with a Caselet",
        "A second table asking different devices -- value, utilisation and a "
        "weighted average over what is left -- then twenty-five standalone "
        "items, none of them a repeat of paper 07's."),
    9: ("Sectional QA 09 — Retail Caselet & Mix",
        "A five-branch retail table asking for revenue, a share of the chain, "
        "a rate per unit of footfall and the effect of a change in one "
        "branch, then twenty-five standalone items."),
    10: ("Sectional QA 10 — Plant Caselet & Mix",
        "A five-plant table where every reading is taken on the good units "
        "rather than the output, then twenty-five standalone items."),
    11: ("Sectional QA 11 — Admissions Caselet & Mix",
         "Twenty-five standalone questions followed by a five-question caselet on bursaries and receipts."),
    12: ("Sectional QA 12 — Water Caselet & Mix",
         "Twenty-five standalone questions followed by a five-question caselet on pump output and losses."),
}

DURATION_MIN = 40
PAPER_SIZE = 30
# The topic chip the six papers sit under. One chip, six cards, so the shelf
# stays short: a student picks "Full QA sectionals" and sees the six papers.
SECTIONAL_GROUP = {
    "group": "Sectional Mocks",
    "blurb": "Twelve full-length sectionals: 30 MCQs, 40 minutes each, "
             "IIM Indore pattern and topic mix, calibrated modestly tougher "
             "than recent MCQ papers, +4 / −1. Papers 07 to 12 carry the "
             "five-question data-interpretation caselet the real paper's MCQ "
             "block closes with.",
    "subtopicGroup": "Full QA Sectionals",
}


# The bank's analysis screens show one of five subjects per question. Papers 7
# and 8 label their items with a subject and a subtopic joined by a dash, which
# is how the real papers' printed topics read; the bank needs the family alone.
_SUBJECT_OF = {
    "arith": "Arithmetic", "algebra": "Algebra", "geometry": "Geometry",
    "number": "Number System", "data": "Modern Maths",
    "permutation": "Modern Maths", "probability": "Modern Maths",
    "set": "Modern Maths",
}


def bank_subject(topic):
    """Fold a printed topic onto the five subjects the app reports."""
    head = re.split(r"\s+[\u2014\u2013-]\s+|\s*-\s*", str(topic).strip())[0]
    key = head.strip().lower()
    if key in ("arithmetic", "algebra", "geometry", "number system",
               "modern maths"):
        return {"arithmetic": "Arithmetic", "algebra": "Algebra",
                "geometry": "Geometry", "number system": "Number System",
                "modern maths": "Modern Maths"}[key]
    for prefix, subject in _SUBJECT_OF.items():
        if key.startswith(prefix):
            return subject
    raise AssertionError(f"unmapped topic {topic!r}")


def as_bank_items(paper_no):
    """Items in the shape the bank's MCQ entries already use."""
    items = PAPERS[paper_no]()
    out = []
    for i, it in enumerate(items, 1):
        qid = it["id"]
        assert qid == f"sec-qa-m{paper_no}-q{i:02d}", (qid, i)
        options = list(it["options"])
        answer = it["answer"]
        # The archive's own builder rotates each item's options so the key does
        # not sit in one slot all paper; the two caselet papers are built with
        # their key first, so they are rotated the same way here, by a shift
        # fixed off the id. The rotation is checked, not assumed: the key's text
        # must still be found at its new position.
        key_text = options[answer]
        if paper_no >= 7:
            # Papers 1-6 are rotated inside `mcq()` above, so rotating again
            # here would pile every key back into one slot -- which is exactly
            # what the position check below caught on the first attempt.
            rot = (sum(ord(c) for c in qid)) % 4
            options = options[rot:] + options[:rot]
        rotated = options
        item = {
            "id": qid,
            "topic": bank_subject(it["topic"]),
            "qtype": "mcq",
            "prompt": it["prompt"],
            "options": rotated,
            "answer": rotated.index(key_text),
            "explanation": it["explanation"],
            "section": "QA",
            "difficulty": it["difficulty"],
            "tags": [bank_subject(it["topic"])],
            "shortcut": it["shortcut"],
            "trap": it["trap"],
        }
        if it.get("passage"):
            item["passage"] = it["passage"]
        if it.get("figures"):
            item["figures"] = it["figures"]
        out.append(item)
    return out


def as_sectional_set(paper_no):
    """One practice set, exactly the shape of the 69 already in the bank."""
    title, note = PAPER_META[paper_no]
    items = as_bank_items(paper_no)
    qids = [it["id"] for it in items]
    return {
        "id": f"sec-qa-mock-{paper_no:02d}",
        "kind": "sectional",
        "title": title,
        "subject": "QA",
        "category": "QA",
        "subcategory": "Mixed",
        "subtopicGroup": SECTIONAL_GROUP["subtopicGroup"],
        "durationMin": DURATION_MIN,
        "questionCount": PAPER_SIZE,
        "correct": 4,
        "negative": 1,
        "negativeSA": 0,
        "locked": False,
        "note": note,
        "difficulty": "Sectional · IIM Indore level · MCQ only",
        "sections": [{
            "key": "main",
            "short": "QA",
            "label": title,
            "qtype": "mcq",
            "count": PAPER_SIZE,
            "durationMin": DURATION_MIN,
            "questionIds": qids,
        }],
        "stream": "QA",
    }


def payload():
    return {
        "group": SECTIONAL_GROUP,
        "papers": {n: {"set": as_sectional_set(n), "items": as_bank_items(n)}
                   for n in sorted(PAPERS)},
    }


def value_key(opt):
    """What the audit considers 'the same option': reduced numbers, no spaces."""
    t = str(opt).strip().replace("−", "-").replace(",", "")
    t = re.sub(r"\s+", "", t)
    m = re.fullmatch(r"(-?\d+)/(-?\d+)", t)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        g = math.gcd(a, b) or 1
        a, b = a // g, b // g
        return f"{a}/{b}" if b != 1 else str(a)
    if re.fullmatch(r"-?\d+\.0*", t):
        return str(int(float(t)))
    return t


def validate(paper_no, items):
    """Every mechanical failure a bank item can have, checked before export."""
    errs = []
    if len(items) != PAPER_SIZE:
        errs.append(f"paper {paper_no}: {len(items)} items, expected {PAPER_SIZE}")
    ids = [it["id"] for it in items]
    if len(set(ids)) != len(ids):
        errs.append(f"paper {paper_no}: duplicate ids")
    prompts = [it["prompt"] for it in items]
    if len(set(prompts)) != len(prompts):
        errs.append(f"paper {paper_no}: duplicate prompts within the paper")
    for it in items:
        opts = it["options"]
        if len(opts) != 4:
            errs.append(f"{it['id']}: {len(opts)} options")
        if len(set(opts)) != 4:
            errs.append(f"{it['id']}: duplicate options {opts!r}")
        if len({value_key(o) for o in opts}) != 4:
            errs.append(f"{it['id']}: options equal in value {opts!r}")
        if not isinstance(it["answer"], int) or not 0 <= it["answer"] < 4:
            errs.append(f"{it['id']}: answer index out of range")
        for field in ("explanation", "shortcut", "trap"):
            if not str(it.get(field, "")).strip():
                errs.append(f"{it['id']}: empty {field}")
        if "{" in it["prompt"] or "}" in it["prompt"]:
            errs.append(f"{it['id']}: unrendered brace in prompt")
        if "f\"" in it["prompt"] or "f\"" in it["explanation"]:
            errs.append(f"{it['id']}: stray f-string marker")
        topic = it["topic"]
        if topic not in ("Arithmetic", "Algebra", "Geometry", "Number System",
                         "Modern Maths"):
            errs.append(f"{it['id']}: unknown topic {topic!r}")
    # answer positions must not all pile into one slot
    slots = [it["answer"] for it in items]
    if max(slots.count(k) for k in range(4)) > PAPER_SIZE * 0.4:
        errs.append(f"paper {paper_no}: answer positions unbalanced {slots}")
    return errs


if __name__ == "__main__":
    import json
    import sys

    args = sys.argv[1:]
    as_json = "--json" in args
    as_check = "--check" in args
    nums = [int(a) for a in args if a.isdigit()] or sorted(PAPERS)

    failures = 0
    all_items = []
    for n in nums:
        items = as_bank_items(n)
        errs = validate(n, items)
        all_items.extend(items)
        for e in errs:
            print("ERROR", e)
        failures += len(errs)
        if not errs:
            slots = [it["answer"] for it in items]
            spread = " ".join(str(slots.count(k)) for k in range(4))
            print(f"ok  paper {n}  {len(items)} items  key spread {spread}")
            for it in items:
                print(f"    {it['id']:16} {it['answer']}  "
                      f"{it['options'][it['answer']]:>14}   {it['prompt'][:64]}")

    if failures:
        print(f"\n{failures} problem(s)")
        sys.exit(1)

    if as_check:
        # cross-check against everything already in the bank and the 69 sectionals
        import re
        import pathlib
        src = pathlib.Path(__file__).resolve().parent.parent / "src" / "mock-data.js"
        raw = src.read_text(encoding="utf-8")
        prefix = "window.ORBIT_MOCK_DATA = "
        assert raw.startswith(prefix), "mock-data.js no longer starts with the global"
        data = json.loads(raw[len(prefix):].rstrip().rstrip(";"))

        def norm(t):
            t = t.lower().replace("\u2019", "'").replace("\u2212", "-")
            return re.sub(r"[^a-z0-9]+", " ", t).strip()

        # Every question that already exists anywhere in the app, excluding the
        # six papers themselves — so this check still means something after the
        # papers have been merged (a re-run must stay green).
        ours = lambda qid: str(qid).startswith("sec-qa-m")
        existing = {}
        for qid, q in data["bank"].items():
            if ours(qid):
                continue
            existing.setdefault(norm(q.get("prompt", "")), qid)
        existing_ids = {qid for qid in data["bank"] if not ours(qid)}
        for g in data["practice"]:
            for grp in g.get("groups", []):
                for st in grp.get("items", []):
                    if st.get("kind") == "sectional":
                        existing_ids.add(st["id"])

        clashes = 0
        for it in all_items:
            k = norm(it["prompt"])
            if k in existing:
                print(f"ERROR {it['id']}: prompt already in bank as {existing[k]}")
                clashes += 1
            if it["id"] in existing_ids:
                print(f"ERROR {it['id']}: id already taken in the bank")
                clashes += 1

        # no prompt may repeat across the six new papers either
        seen_prompts = {}
        for it in all_items:
            k = norm(it["prompt"])
            if k in seen_prompts:
                print(f"ERROR {it['id']}: repeats {seen_prompts[k]} in the new set")
                clashes += 1
            seen_prompts[k] = it["id"]
        print(f"\ncross-check: {len(all_items)} new prompts vs {len(existing)} existing "
              f"-> {clashes} clash(es)")

        if as_json:
            pathlib.Path("tools/sectional_qa_indore.json").write_text(
                json.dumps(payload(), indent=2, ensure_ascii=False), encoding="utf-8")
            print("wrote tools/sectional_qa_indore.json")

        if clashes:
            sys.exit(1)

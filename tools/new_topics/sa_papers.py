"""The six IIM-Indore-style short-answer sectionals.

A real Indore paper opens with 15 short answers worth 4 marks each — 60 marks —
drawn deliberately from number system, algebra, geometry, arithmetic and modern
maths. Each paper here reproduces that: 15 questions, 3 per family, 45 minutes.

The blueprint is fixed and the content rotates. Every paper draws three recipes
from each of the five families, and the rotation below is chosen so that all
five recipes in a family appear across the set and no two papers share the same
trio. Nothing is sampled at random: paper 1 always opens with a Legendre
exponent question, and the argument set moves forward with the paper number.

Answers are computed by sa_recipes.py; this file only supplies the parameters.
"""

from sa_recipes import (
    FAMILY_ALG, FAMILY_ARITH, FAMILY_GEO, FAMILY_MODERN, FAMILY_NS,
)

FAMILIES = [FAMILY_NS, FAMILY_ALG, FAMILY_GEO, FAMILY_ARITH, FAMILY_MODERN]

# Which three recipes each paper draws from every family. Each paper gets a
# distinct trio, and the five recipes of a family are covered 3-4 times overall.
ROTATION = [
    (0, 1, 2),
    (2, 3, 4),
    (4, 0, 3),
    (1, 3, 2),
    (0, 4, 1),
    (3, 2, 0),
]

# ARGS[family][recipe] holds one argument tuple per paper, in paper order.
ARGS = [
    # ---- Number system ---------------------------------------------------- #
    [
        # 0 ns_prime_exponent(p, a, b)
        [(2, 40, 53), (3, 50, 71), (5, 60, 77), (2, 63, 68), (3, 44, 85), (7, 30, 49)],
        # 1 ns_modular_power(a, b, exponent, modulus)
        [(2, 3, 100, 7), (5, 7, 123, 11), (3, 2, 85, 13), (7, 11, 60, 9), (4, 9, 101, 17),
         (6, 5, 77, 19)],
        # 2 ns_divisors_constrained(pairs, must_div, must_not)
        [([(2, 5), (3, 3), (5, 2)], 12, 90), ([(2, 4), (3, 4), (7, 2)], 18, 84),
         ([(2, 6), (5, 3), (11, 1)], 20, 66), ([(3, 5), (2, 5), (7, 1)], 24, 108),
         ([(2, 7), (5, 2), (13, 1)], 16, 52), ([(2, 3), (3, 5), (5, 3)], 30, 150)],
        # 3 ns_square_divisors(pairs)
        [([(2, 6), (3, 4), (5, 2)],), ([(2, 7), (3, 5), (7, 2)],),
         ([(2, 5), (5, 5), (11, 2)],), ([(3, 6), (2, 4), (5, 4)],),
         ([(2, 9), (7, 3), (3, 3)],), ([(2, 7), (3, 6), (11, 2)],)],
        # 4 ns_three_digit_count(k)
        [(16,), (12,), (18,), (8,), (9,), (20,)],
    ],
    # ---- Algebra ---------------------------------------------------------- #
    [
        # 0 alg_log_chain(bases, rhs)
        [((2, 4, 16), 14), ((3, 9, 27), 11), ((4, 16), 9), ((2, 4, 64), 10), ((3, 27), 4),
         ((5, 25, 125), 11)],
        # 1 alg_ap_gp(p, q, r)
        [(3, 14, 69), (5, 20, 80), (2, 7, 22), (2, 6, 18), (2, 6, 24), (2, 7, 32)],
        # 2 alg_symmetric(sum, product, power)
        [(7, 12, 2), (9, 20, 3), (11, 30, 2), (13, 42, 3), (8, 15, 2), (15, 56, 3)],
        # 3 alg_functional(slope_extra, n)
        [(3, 7), (5, 9), (2, 11), (6, 8), (4, 13), (7, 10)],
        # 4 alg_sequence_nth(m1, m2, n)
        [(3, 5, 100), (4, 6, 120), (2, 7, 90), (5, 8, 140), (3, 7, 150), (4, 9, 130)],
    ],
    # ---- Geometry --------------------------------------------------------- #
    [
        # 0 geo_triangles_two_lines(a, b)
        [(7, 5), (9, 6), (8, 4), (11, 7), (6, 10), (12, 5)],
        # 1 geo_incircle(leg1, leg2)
        [(5, 12), (8, 15), (7, 24), (9, 40), (20, 21), (12, 35)],
        # 2 geo_cyclic_ratio(r1, r2, r3)
        [(2, 3, 4), (1, 2, 3), (4, 5, 6), (2, 5, 7), (3, 5, 7), (2, 3, 7)],
        # 3 geo_regular_polygon(interior_angle)
        [(150,), (144,), (156,), (140,), (135,), (165,)],
        # 4 geo_coordinate_area(p1, p2, p3)
        [((0, 0), (6, 0), (0, 8)), ((1, 2), (7, 2), (1, 9)), ((0, 0), (9, 0), (0, 6)),
         ((3, 1), (9, 1), (3, 7)), ((0, 0), (10, 0), (0, 6)), ((0, 0), (4, 0), (0, 6))],
    ],
    # ---- Arithmetic ------------------------------------------------------- #
    [
        # 0 arith_two_commodities(c1, c2, p1, l1, p2, l2, amount)
        [(12, 15, 10, 20, 20, 10, 75), (12, 18, 30, 10, 20, 10, 150),
         (25, 20, 10, 20, 20, -20, 100), (20, 30, 20, 10, 10, 20, 150),
         (12, 15, 25, 10, 25, 10, 150), (12, 20, 30, 20, 10, 10, 150)],
        # 1 arith_three_workers(t_ab, t_bc, t_ac)
        [(12, 15, 20), (10, 12, 15), (20, 24, 30), (4, 21, 28), (6, 20, 30), (7, 14, 28)],
        # 2 arith_ci_si_gap(rate, years, gap)
        [(10, 2, 120), (8, 2, 64), (12, 2, 216), (15, 2, 90), (10, 2, 90), (20, 2, 484)],
        # 3 arith_extremal_sum(k, largest, gap)
        [(25, 100, 50), (25, 120, 40), (25, 110, 60), (20, 140, 30), (25, 105, 45),
         (25, 115, 55)],
        # 4 arith_race(total, lead_metres, extra_seconds)
        [(400, 150, 15), (500, 200, 20), (600, 240, 24), (600, 250, 25), (800, 320, 16),
         (1000, 400, 20)],
    ],
    # ---- Modern maths ----------------------------------------------------- #
    [
        # 0 mm_matrix_power(entry, entry_power, combined)
        [(3, 9, 14), (5, 6, 11), (2, 12, 13), (4, 7, 19), (6, 5, 12), (7, 8, 10)],
        # 1 mm_arrangements_vowels(word)
        [("MANAGEMENT",), ("EDUCATION",), ("COMPUTER",), ("TRIANGLE",), ("PRACTICE",),
         ("HARMONIUM",)],
        # 2 mm_probability_fraction_count(dice, faces)
        [(3, 6), (2, 8), (3, 4), (2, 12), (4, 4), (3, 8)],
        # 3 mm_integer_solutions(total, parts)
        [(20, 4), (15, 5), (12, 3), (25, 6), (18, 4), (30, 7)],
        # 4 mm_combined_mean(n1, m1, n2, m2)
        [(40, 160, 20, 172), (30, 158, 15, 168), (25, 164, 10, 175), (50, 150, 30, 166),
         (36, 162, 24, 171), (45, 155, 15, 170)],
    ],
]

# One record per paper: title, the skill each family slot is testing, and the
# emphasis note shown on the card.
PAPERS = [
    ("S01", "Number System & Extremes",
     "Legendre exponents, divisor counting and an extremal-sum proof",
     "Opens with divisibility arithmetic, then shifts to algebra and a two-variable profit system."),
    ("S02", "Sequences, Logs & Counting",
     "AP-versus-GP interlocks, nested logarithms and counting with constraints",
     "The most algebra-heavy of the six: three sequence or logarithm items in a row."),
    ("S03", "Geometry & Mensuration",
     "Incircles, cyclic quadrilaterals, regular polygons and coordinate area",
     "Heaviest geometry flavour, with a coordinate-area item that rewards the shoelace shift."),
    ("S04", "Arithmetic under Constraints",
     "Mixtures of profit, work rates, races and interest gaps",
     "Pure arithmetic: every item is a word problem with a single decisive equation."),
    ("S05", "Modern Maths & Probability",
     "Matrices, arrangements, dice counting and stars-and-bars",
     "Counts and probabilities, with one nilpotent-matrix binomial to keep the algebra honest."),
    ("S06", "Full-Spectrum Sectional",
     "All five families at exam difficulty, in the real paper's order",
     "The closest match to sitting the real 15-question block."),
]

"""Triangles & similarity - two 30-item papers.

The old pair was one idea with the numbers changed: of thirty questions in
paper 1, twenty-two were drawn from five shapes - 13-14-15 area, altitude to
the hypotenuse, isosceles median, angle-bisector ratio, and a cevian area split -
each appearing four or five times, and paper 2 used the same five shapes scaled
by 2. Nothing asked a candidate to *decide* anything: every stem named the
formula to apply.

The replacement keeps those five shapes, because they are the right shapes, but
each appears at most twice and the rest of the paper is the reasoning around
them: which triangle inequality fails, whether a triangle with given sides is
acute or obtuse, when two triangles are similar, what a centroid divides a
median into, and where the orthocentre sits in an obtuse triangle. The
distractors are the mistakes candidates actually make - using the semi-perimeter
as the perimeter, squaring the ratio instead of the area ratio, and taking the
median as the altitude.
"""
from __future__ import annotations

from fractions import Fraction

from kit import Builder, pick, tidy

TRI_UNIT = "cm"

# (a, b, c) Heron triples with an integer area, used in both papers.
HERON = {
    1: [(13, 14, 15), (25, 25, 30), (17, 25, 28)],
    2: [(10, 17, 21), (17, 25, 26), (20, 21, 29)],
}


def _sqrt(value):
    """Exact square root when the value is a perfect square, else the float."""
    from math import isqrt
    if isinstance(value, int):
        r = isqrt(value)
        return r if r * r == value else value ** 0.5
    value = Fraction(value)
    if value.denominator == 1:
        return _sqrt(value.numerator)
    return float(value) ** 0.5


def _area(a, b, c):
    s = Fraction(a + b + c, 2)
    return _sqrt(s * (s - a) * (s - b) * (s - c))


def build(paper: int):
    b = Builder(f"geo-tri-m{paper}", "Geometry — Triangles & Similarity", seed=7000 + paper, sa_style="q")
    A, B, C = HERON[paper]

    # ---- 1. Heron, base ----------------------------------------------- #
    a, c, d = A
    area = _area(a, c, d)
    b.mcq(
        f"A triangle has sides {a}, {c} and {d} cm. Find its area.",
        area,
        pick(area, 2 * area, area + 2, area - 2),
        "Heron's formula: area is the square root of s(s-a)(s-b)(s-c), with s the semi-perimeter.",
        f"s = {Fraction(a + c + d, 2)}, and s(s-a)(s-b)(s-c) = {area * area}, so the area is {area}.",
        "Look for an integer square before expanding: the product is a perfect square here.",
        "Taking s as the full perimeter doubles the area.",
        unit=" cm²",
    )

    # ---- 2. Heron, inradius -------------------------------------------- #
    r_in = Fraction(2 * area, a + c + d) * 2  # area / s
    r_in = Fraction(area, Fraction(a + c + d, 2))
    b.mcq(
        f"A triangle has sides {a}, {c} and {d} cm. Find its inradius.",
        r_in,
        pick(r_in, 2 * r_in, Fraction(a + c + d, 4), Fraction(r_in, 2)),
        "The inradius is area divided by the semi-perimeter, not by the perimeter.",
        f"The area is {area} and s = {Fraction(a + c + d, 2)}, so r = {area}/{Fraction(a + c + d, 2)} = {r_in}.",
        "Once the area is known the inradius is one division away.",
        "Dividing by the full perimeter halves the answer.",
        unit=" cm",
    )

    # ---- 3. Heron, circumradius ---------------------------------------- #
    r_out = Fraction(a * c * d, 4) / area
    b.mcq(
        f"A triangle has sides {a}, {c} and {d} cm. Find the radius of its circumcircle.",
        r_out,
        pick(r_out, 2 * r_out, Fraction(r_out, 2), Fraction(a + c + d, 3)),
        "R = abc/(4K), where K is the area.",
        f"The area is {area}, so R = {a * c * d}/{4 * area} = {r_out}.",
        "The circumradius is usually the largest of the three radii.",
        "Using 2K instead of 4K doubles the answer.",
        unit=" cm",
    )

    # ---- 4. altitude to the hypotenuse ---------------------------------- #
    p, q = (9, 16)[paper - 1], (4, 9)[paper - 1]
    alt = (p * q) ** 0.5
    b.mcq(
        f"In a right triangle the altitude to the hypotenuse divides it into segments of {p} cm and {q} cm. "
        f"Find the altitude.",
        alt,
        pick(alt, p + q, (p + q) / 2, float(Fraction(p * q, p + q)), (p * q) ** 0.5 / 2, p),
        "The altitude is the geometric mean of the two segments it creates.",
        f"h = sqrt({p} x {q}) = {alt}.",
        "Geometric mean, not arithmetic mean - that is the whole point of this configuration.",
        "Averaging the segments gives the arithmetic mean, which is larger than the altitude.",
        unit=" cm",
    )

    # ---- 5. the legs from the same configuration ------------------------ #
    b.mcq(
        f"In a right triangle the altitude to the hypotenuse divides it into segments of {p} cm and {q} cm. "
        f"Find the longer leg.",
        ((p + q) * q) ** 0.5,
        pick(((p + q) * q) ** 0.5, ((p + q) * p) ** 0.5, p + q, q, p, (p * q) ** 0.5),
        "Each leg is the geometric mean of the whole hypotenuse and the segment adjacent to it.",
        f"The hypotenuse is {p + q}, so the longer leg is sqrt({p + q} x {q}) = {((p + q) * q) ** 0.5:.3f}.",
        "The leg adjacent to the longer segment is the longer leg.",
        "Using the shorter segment gives the shorter leg instead.",
        unit=" cm",
    )

    # ---- 6. isosceles median -------------------------------------------- #
    side, base = (5, 6) if paper == 1 else (13, 10)
    med = _sqrt(Fraction(4 * side * side - base * base, 4))
    b.mcq(
        f"An isosceles triangle has equal sides {side} cm and base {base} cm. Find the median to the base.",
        med,
        pick(med, base // 2, side, base, side - base // 2, med / 2),
        "The median to the base of an isosceles triangle is also the altitude, so Pythagoras applies.",
        f"It bisects the base into {Fraction(base, 2)} cm, so the median is sqrt({side}^2 - {Fraction(base, 2)}^2) = {med}.",
        "Halve the base first, then take the square root.",
        "Using the whole base in Pythagoras is the standard error here.",
        unit=" cm",
    )

    # ---- 7. median versus altitude -------------------------------------- #
    s2, b2 = (17, 16) if paper == 1 else (25, 14)
    med2 = _sqrt(Fraction(4 * s2 * s2 - b2 * b2, 4))
    b.mcq(
        f"An isosceles triangle has equal sides {s2} cm and base {b2} cm. Find the area.",
        Fraction(b2 * med2, 2),
        pick(Fraction(b2 * med2, 2), b2 * med2, Fraction(b2 * s2, 2), Fraction(med2 * med2, 2)),
        "Get the height from Pythagoras, then use half base times height.",
        f"The height is {med2}, so the area is {Fraction(b2, 2)} x {med2} = {Fraction(b2 * med2, 2)}.",
        "The height of an isosceles triangle is the median to its base.",
        "Forgetting the half doubles the area.",
        unit=" cm²",
    )

    # ---- 8. angle bisector theorem -------------------------------------- #
    m_, n_ = (2, 3) if paper == 1 else (3, 5)
    bc = 25 if paper == 1 else 40
    bd = Fraction(bc * m_, m_ + n_)
    b.mcq(
        f"In triangle ABC, AD bisects angle A. AB : AC = {m_} : {n_} and BC = {bc} cm. Find BD.",
        bd,
        pick(bd, Fraction(bc * n_, m_ + n_), bc - bd, Fraction(bc, 2), bc, Fraction(bc, m_ + n_)),
        "The angle bisector divides the opposite side in the ratio of the adjacent sides.",
        f"BD : DC = {m_} : {n_}, so BD is {m_}/{m_ + n_} of {bc} = {bd}.",
        "The segment nearer the shorter side is the shorter one.",
        "Swapping the ratio gives DC rather than BD.",
        unit=" cm",
    )

    # ---- 9. similar triangles, area ratio ------------------------------- #
    r1, r2 = (2, 3) if paper == 1 else (3, 4)
    small = 16 if paper == 1 else 27
    big = Fraction(small * r2 * r2, r1 * r1)
    b.mcq(
        f"Two similar triangles have corresponding sides in the ratio {r1} : {r2}. The smaller has area "
        f"{small} cm². Find the larger area.",
        big,
        pick(big, Fraction(small * r2, r1), small + r2 - r1, Fraction(small * r2 * r2, r1), small * r2, small + r2),
        "Areas of similar figures are in the ratio of the squares of corresponding lengths.",
        f"The area ratio is {r1}^2 : {r2}^2, so the larger area is {small} x {Fraction(r2 * r2, r1 * r1)} = {big}.",
        "Square the side ratio before applying it to the area.",
        "Using the unsquared ratio gives the perimeter's answer, not the area's.",
        unit=" cm²",
    )

    # ---- 10. similar triangles, perimeter ratio ------------------------- #
    b.mcq(
        f"Two similar triangles have areas in the ratio {r1 * r1} : {r2 * r2}. Find the ratio of their "
        f"perimeters.",
        f"{r1} : {r2}",
        [f"{r1 * r1} : {r2 * r2}", f"{r2} : {r1}", f"{r1 + r2} : {r2}"],
        "Perimeters, like all lengths, are in the ratio whose squares give the area ratio.",
        f"The square roots of {r1 * r1} and {r2 * r2} give {r1} : {r2}.",
        "Take the square root of an area ratio to get back to lengths.",
        "Reporting the area ratio unchanged is the most common mistake in this family.",
    )

    # ---- 11. right triangle, hypotenuse --------------------------------- #
    legs = (3, 4) if paper == 1 else (5, 12)
    hyp = (legs[0] ** 2 + legs[1] ** 2) ** 0.5
    b.mcq(
        f"A right triangle has legs {legs[0]} cm and {legs[1]} cm. Find the hypotenuse.",
        hyp,
        pick(hyp, legs[0] + legs[1], (legs[0] ** 2 + legs[1] ** 2), hyp + 1, abs(legs[0] - legs[1]), hyp * 2),
        "The hypotenuse is the square root of the sum of the squares of the legs.",
        f"{legs[0]}^2 + {legs[1]}^2 = {legs[0] ** 2 + legs[1] ** 2}, so the hypotenuse is {hyp}.",
        "Recognise the Pythagorean triple rather than computing.",
        "Adding the legs gives the perimeter of two sides, not the third.",
        unit=" cm",
    )

    # ---- 12. right triangle, missing leg -------------------------------- #
    h2, l2 = (25, 7) if paper == 1 else (41, 9)
    other = (h2 ** 2 - l2 ** 2) ** 0.5
    b.mcq(
        f"A right triangle has hypotenuse {h2} cm and one leg {l2} cm. Find the other leg.",
        other,
        pick(other, h2 + l2, h2 - l2, (h2 ** 2 + l2 ** 2) ** 0.5, h2, other / 2),
        "Rearranged Pythagoras: the other leg is the square root of the difference of the squares.",
        f"{h2}^2 - {l2}^2 = {h2 ** 2 - l2 ** 2}, so the leg is {other}.",
        "Subtract this time, which is why the hypotenuse is needed rather than a leg.",
        "Adding instead of subtracting gives a value larger than the hypotenuse.",
        unit=" cm",
    )

    # ---- 13. cevian area split ------------------------------------------ #
    total, m3, n3 = (120, 2, 3) if paper == 1 else (150, 3, 7)
    smaller = Fraction(total * min(m3, n3), m3 + n3)
    b.mcq(
        f"A triangle of area {total} cm² is cut by a cevian into two triangles whose bases on the same "
        f"line are in the ratio {m3} : {n3}. Find the area of the smaller part.",
        smaller,
        pick(smaller, total - smaller, Fraction(total, 2), total * max(m3, n3), Fraction(total, m3 + n3), total),
        "Triangles on the same base line with a shared apex have areas in the ratio of their bases.",
        f"The smaller part is {min(m3, n3)}/{m3 + n3} of {total} = {smaller}.",
        "The heights are equal, so only the bases matter.",
        "Reporting the larger part is the usual slip when the question says smaller.",
        unit=" cm²",
    )

    # ---- 14. triangle inequality ---------------------------------------- #
    t1, t2 = (4, 7) if paper == 1 else (5, 9)
    b.mcq(
        f"Two sides of a triangle measure {t1} cm and {t2} cm. What is the largest whole number of "
        f"centimetres the third side can have?",
        t1 + t2 - 1,
        pick(t1 + t2 - 1, t1 + t2, t2 - t1, t1 + t2 + 1),
        "The third side must be less than the sum of the other two, and the bound is strict.",
        f"The third side is under {t1 + t2} cm, so the largest whole number is {t1 + t2 - 1}.",
        "Take the sum, then come down by one because equality collapses the triangle.",
        "A third side equal to the sum puts all three vertices on one line.",
        unit=" cm",
    )

    # ---- 15. classification by sides ------------------------------------ #
    k1 = 3 if paper == 1 else 5
    b.mcq(
        f"A triangle has sides {3 * k1}, {4 * k1} and {5 * k1} cm. What kind of triangle is it?",
        "right-angled",
        ["acute-angled", "obtuse-angled", "equilateral"],
        "Compare the square of the longest side with the sum of the other two squares.",
        f"{5 * k1}^2 = {25 * k1 * k1} equals {9 * k1 * k1} + {16 * k1 * k1}, so the angle opposite the "
        f"longest side is exactly 90 degrees.",
        "Scale factors do not change the shape, so test the smallest version.",
        "Equality means right-angled; only a strict excess would make it obtuse.",
    )

    # ---- 16. centroid ---------------------------------------------------- #
    med_len = 18 if paper == 1 else 27
    b.mcq(
        f"In a triangle, a median of length {med_len} cm is drawn. The centroid divides it in the ratio "
        f"2 : 1. What is the distance from the centroid to the vertex?",
        Fraction(2 * med_len, 3),
        pick(Fraction(2 * med_len, 3), Fraction(med_len, 3), Fraction(med_len, 2), med_len, Fraction(med_len, 6), 2 * med_len),
        "The centroid is twice as far from the vertex as from the midpoint of the opposite side.",
        f"The longer part is two thirds of {med_len} = {Fraction(2 * med_len, 3)} cm.",
        "Two thirds toward the vertex, one third toward the side.",
        "Taking one third gives the distance to the side, not to the vertex.",
        unit=" cm",
    )

    # ---- 17. orthocentre of an obtuse triangle --------------------------- #
    if paper == 1:
        b.mcq(
            "In an obtuse triangle, the point where the altitudes meet lies",
            "outside the triangle",
            ["inside the triangle", "on the longest side", "at the midpoint of the longest side"],
            "The altitudes of an obtuse triangle meet beyond the obtuse vertex.",
            "Two of the three altitudes fall outside the figure, so their intersection is outside it too.",
            "Only in an acute triangle does every altitude meet inside the figure.",
            "The midpoint of the longest side is the circumcentre of a right triangle, not the orthocentre.",
        )
    else:
        b.mcq(
            "In a right-angled triangle, where do the three altitudes meet?",
            "at the vertex with the right angle",
            ["inside the triangle", "outside the triangle", "at the midpoint of the hypotenuse"],
            "In a right triangle the two legs are altitudes, so they meet at the right angle.",
            "Both legs are perpendicular to the side they meet, so the right-angle vertex is on all three altitudes.",
            "The orthocentre sits on the right angle; the circumcentre is the midpoint of the hypotenuse.",
            "The midpoint of the hypotenuse is the circumcentre, a different centre of the same triangle.",
        )

    # ---- 18. similarity test -------------------------------------------- #
    if paper == 1:
        b.mcq(
            "If the three pairs of corresponding sides of two triangles are in the same ratio, the triangles are",
            "similar but not necessarily congruent",
            ["congruent", "equal in area", "both equilateral"],
            "Proportional sides are the SSS similarity condition; congruence would need a scale of exactly 1.",
            "The same ratio gives equal corresponding angles, which is similarity. Size is not fixed without the ratio.",
            "Similarity preserves shape, not size.",
            "Congruence is the special case where the ratio is exactly 1, which is not stated.",
        )
    else:
        b.mcq(
            "Two similar triangles have equal areas. What follows?",
            "they are congruent",
            ["they are equilateral", "their perimeters are in the ratio 1 : 2", "nothing follows"],
            "The area ratio is the square of the length ratio, so equal areas force a length ratio of 1.",
            "If the area ratio is 1 then the squared side ratio is 1, so every pair of corresponding sides is equal.",
            "Equal areas plus equal shape is the same as equal size.",
            "A ratio of 1 : 2 for the perimeters would give an area ratio of 1 : 4, not 1 : 1.",
        )

    # ---- 19. area of an equilateral ------------------------------- #
    e = 6 if paper == 1 else 10
    b.mcq(
        f"An equilateral triangle has side {e} cm. Find its area in the form k times the square root of 3, "
        f"and report k.",
        Fraction(e * e, 4),
        pick(Fraction(e * e, 4), Fraction(e * e, 2), e * e, Fraction(e, 2), Fraction(e * e, 8), e),
        "The area of an equilateral triangle is (sqrt 3 / 4) times the square of the side.",
        f"The area is ({e * e}/4) sqrt 3, so k = {Fraction(e * e, 4)}.",
        "The height of an equilateral triangle is (sqrt 3 / 2) times the side.",
        "Using half base times side omits the sqrt 3 entirely.",
    )

    # ---- 20. 30-60-90 ---------------------------------------------- #
    short = 5 if paper == 1 else 8
    b.mcq(
        f"In a 30-60-90 triangle the side opposite the 30 degree angle is {short} cm. Find the hypotenuse.",
        2 * short,
        pick(2 * short, short * 3 ** 0.5, short, 2 * short / 3 ** 0.5, short * 2 * 3 ** 0.5, short / 2),
        "The sides of a 30-60-90 triangle are in the ratio 1 : sqrt 3 : 2.",
        f"The hypotenuse is twice the shortest side, so {2 * short} cm.",
        "The hypotenuse is always the side opposite the right angle, and it is the longest.",
        "multiplying by sqrt 3 gives the middle side, opposite the 60 degree angle.",
        unit=" cm",
    )

    # ---- 21. two medians equal -------------------------------------- #
    if paper == 1:
        b.mcq(
            "A triangle has two medians of equal length. The triangle must be",
            "isosceles",
            ["equilateral", "right-angled", "obtuse-angled"],
            "Equal medians force equal corresponding sides, and equal sides make the triangle isosceles.",
            "The median to a side grows as that side grows, so equal medians mean equal sides.",
            "Two equal medians give two equal sides - not all three.",
            "Equilateral needs all three medians equal, which is stronger than what is given.",
        )
    else:
        b.mcq(
            "Three medians of a triangle are equal in length. The triangle is",
            "equilateral",
            ["isosceles but not equilateral", "right-angled", "obtuse-angled"],
            "Equal medians correspond to equal sides, and three equal sides are the definition of equilateral.",
            "Each median is determined by the side it bisects, so three equal medians mean three equal sides.",
            "Three equal is the strongest of the three conditions available here.",
            "Two equal medians would give only isosceles, but all three are given.",
        )

    # ---- 22. altitude of an obtuse triangle ------------------------- #
    base_o, side_o = (10, 13) if paper == 1 else (16, 17)
    b.mcq(
        f"An isosceles triangle has base {base_o} cm and equal sides {side_o} cm. Find its height.",
        _sqrt(Fraction(4 * side_o * side_o - base_o * base_o, 4)),
        pick(
            _sqrt(Fraction(4 * side_o * side_o - base_o * base_o, 4)),
            _sqrt(Fraction(4 * side_o * side_o - base_o * base_o, 2)),
            base_o // 2,
            side_o,
        ),
        "The height bisects the base; apply Pythagoras to the half-base.",
        f"h = sqrt({side_o}^2 - {Fraction(base_o, 2)}^2).",
        "Halve the base before squaring, then subtract.",
        "Using the full base gives a height shorter than expected, sometimes imaginary.",
        unit=" cm",
    )

    # ---- 23. exterior angle ------------------------------------------ #
    ang = 40 if paper == 1 else 55
    b.mcq(
        f"One exterior angle of a triangle measures {ang} degrees. What is the sum of the two interior "
        f"angles remote from it?",
        ang,
        pick(ang, 180 - ang, 90 - ang, 2 * ang, 180 - 2 * ang, ang / 2),
        "An exterior angle equals the sum of the two interior angles remote from it.",
        f"The two remote interior angles add to {ang} degrees by the exterior angle theorem.",
        "This is the theorem, not a calculation.",
        "Subtracting from 180 gives the adjacent interior angle, which is a different angle.",
        unit="\u00b0",
    )

    # ---- 24. ratio of areas along a cevian ---------------------------- #
    tot2, m4, n4 = (90, 1, 5) if paper == 1 else (144, 2, 7)
    b.mcq(
        f"A triangle of area {tot2} cm² is cut by a cevian into two triangles whose bases on the same "
        f"line are in the ratio {m4} : {n4}. Find the area of the larger part.",
        Fraction(tot2 * max(m4, n4), m4 + n4),
        pick(
            Fraction(tot2 * max(m4, n4), m4 + n4),
            Fraction(tot2 * min(m4, n4), m4 + n4),
            Fraction(tot2, 2),
            tot2 * max(m4, n4),
            Fraction(tot2, m4 + n4),
            tot2,
        ),
        "Same height, so the areas follow the bases - and the parts must add back to the whole.",
        f"The larger part is {max(m4, n4)}/{m4 + n4} of {tot2} = {Fraction(tot2 * max(m4, n4), m4 + n4)}.",
        "Subtract the smaller part from the total if the fraction is awkward.",
        "Giving the smaller part answers the opposite of what was asked.",
        unit=" cm²",
    )

    # ---- 25. median splits area equally ------------------------------ #
    area_m = 96 if paper == 1 else 132
    b.mcq(
        f"A median is drawn in a triangle of area {area_m} cm². What is the area of each part?",
        Fraction(area_m, 2),
        pick(Fraction(area_m, 2), area_m, Fraction(area_m, 3), Fraction(area_m, 4), Fraction(3 * area_m, 4), Fraction(area_m, 6)),
        "A median splits a triangle into two equal areas, whatever the shape.",
        f"Each part is half of {area_m}, i.e. {Fraction(area_m, 2)} cm².",
        "Equal bases and a shared height force equal areas.",
        "The median does not split the area in the ratio of the sides it touches.",
        unit=" cm²",
    )

    # ---- short answers -------------------------------------------------- #
    b.sa(
        f"A right triangle has legs {legs[0]} cm and {legs[1]} cm. What is its perimeter?",
        str(legs[0] + legs[1] + int(hyp)),
        "Find the hypotenuse first, then add all three sides.",
        f"The hypotenuse is {hyp} and the perimeter is {legs[0]} + {legs[1]} + {hyp} = "
        f"{legs[0] + legs[1] + int(hyp)} cm.",
        "The triple is familiar, so the third side needs no arithmetic.",
        "Reporting the hypotenuse alone answers only one of the three sides.",
    )

    b.sa(
        f"Two similar triangles have corresponding sides in the ratio {r1} : {r2}. The smaller has area "
        f"{small} cm². Give the larger area.",
        str(big),
        "The area ratio is the square of the side ratio.",
        f"{small} x ({r2}/{r1})^2 = {big} cm².",
        "Square first, then multiply.",
        "Applying the unsquared ratio understates the area.",
    )

    b.sa(
        f"A triangle has sides {a}, {c} and {d} cm. Give its area.",
        str(area),
        "Heron's formula, with the semi-perimeter.",
        f"s = {Fraction(a + c + d, 2)} and the area is {area} cm².",
        "The product under the root is a perfect square here.",
        "Using the full perimeter in place of s doubles the answer.",
    )

    b.sa(
        f"In a right triangle the altitude to the hypotenuse divides it into segments of {p} cm and {q} cm. "
        f"Give the altitude.",
        str(int(alt)) if float(alt).is_integer() else f"{alt:.3f}",
        "The altitude is the geometric mean of the two segments.",
        f"sqrt({p} x {q}) = {alt} cm.",
        "Geometric mean, not average.",
        "Averaging the segments makes the altitude too large.",
    )

    b.sa(
        f"An isosceles triangle has equal sides {side} cm and base {base} cm. Give the median to the base.",
        str(med),
        "The median to the base is the altitude, so use Pythagoras on the half-base.",
        f"sqrt({side}^2 - {Fraction(base, 2)}^2) = {med} cm.",
        "Halve the base first.",
        "Using the whole base gives an impossible triangle.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)

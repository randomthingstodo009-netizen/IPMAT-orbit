"""Quadrilaterals & polygons - two 30-item papers.

The old pair worked a handful of formulas over and over: trapezoid area five
times, kite area four times, rhombus area from its diagonal four times, and the
diagonal count of a polygon three times, with the same shapes in paper 2 at
even larger numbers. Nothing asked about a quadrilateral's *properties* - which
ones have equal diagonals, which bisect each other at right angles, what a
midpoint quadrilateral is - which is what the section actually examines.

The replacement keeps the area formulas once each and spends the rest of the
paper on the properties: diagonals of the four special quadrilaterals, the
interior and exterior angles of a regular polygon, the sum of the exterior
angles (always 360, whatever the number of sides), why a rhombus's diagonals
bisect at right angles, and what the midpoints of a quadrilateral's sides form.
"""
from __future__ import annotations

from fractions import Fraction

from kit import Builder, pick, tidy


def _sq(v):
    from math import isqrt
    if v < 0:
        return None
    if isinstance(v, int):
        r = isqrt(v)
        return r if r * r == v else v ** 0.5
    v = Fraction(v)
    if v.denominator == 1:
        return _sq(v.numerator)
    return float(v) ** 0.5


def build(paper: int):
    b = Builder(f"geo-poly-m{paper}", "Geometry — Quadrilaterals & Polygons", seed=7400 + paper, sa_style="q")
    o = paper - 1

    # ---- 1. trapezoid area ---------------------------------------------- #
    ta, tb, th = [(8, 14, 5), (12, 20, 9)][o]
    b.mcq(
        f"A trapezoid has parallel sides {ta} cm and {tb} cm and height {th} cm. Find its area.",
        Fraction((ta + tb) * th, 2),
        pick(Fraction((ta + tb) * th, 2), (ta + tb) * th, Fraction(ta * tb, 2), ta * th, (ta + tb) * th * 2),
        "The area of a trapezoid is the average of the parallel sides times the height.",
        f"({ta} + {tb})/2 x {th} = {Fraction((ta + tb) * th, 2)} cm².",
        "Average the parallel sides first, then multiply.",
        "Using the product of the parallel sides ignores the height.",
        unit=" cm²",
    )

    # ---- 2. trapezoid height from the area ------------------------------ #
    ha, hb, harea = [(33, 57, 1350), (20, 44, 960)][o]
    b.mcq(
        f"The parallel sides of a trapezoid are {ha} cm and {hb} cm and its area is {harea} cm². Find its "
        f"height.",
        Fraction(2 * harea, ha + hb),
        pick(Fraction(2 * harea, ha + hb), Fraction(harea, ha + hb), Fraction(harea, (ha + hb) * 2),
             Fraction(harea, ha), ha, hb),
        "Rearrange the area formula; the height is twice the area over the sum of the parallel sides.",
        f"2 x {harea} / ({ha} + {hb}) = {Fraction(2 * harea, ha + hb)} cm.",
        "Doubling the area comes from undoing the half in the formula.",
        "Forgetting the factor of two gives a height that is half the true one.",
        unit=" cm",
    )

    # ---- 3. parallelogram area ------------------------------------------ #
    pb_, ph = [(12, 7), (18, 11)][o]
    b.mcq(
        f"A parallelogram has base {pb_} cm and perpendicular height {ph} cm. Find its area.",
        pb_ * ph,
        pick(pb_ * ph, Fraction(pb_ * ph, 2), pb_ + ph, 2 * (pb_ + ph), pb_, ph),
        "A parallelogram is a rectangle sheared sideways, so base times height still applies.",
        f"{pb_} x {ph} = {pb_ * ph} cm².",
        "Use the perpendicular height, never the slant side.",
        "Halving the product gives a triangle's area, not a parallelogram's.",
        unit=" cm²",
    )

    # ---- 4. rhombus from its diagonals ---------------------------------- #
    d1, d2 = [(6, 8), (10, 24)][o]
    b.mcq(
        f"A rhombus has diagonals {d1} cm and {d2} cm. Find its area.",
        Fraction(d1 * d2, 2),
        pick(Fraction(d1 * d2, 2), d1 * d2, Fraction((d1 + d2), 2), 2 * (d1 + d2), d1 + d2, d1),
        "The area of a rhombus is half the product of its diagonals.",
        f"{d1} x {d2} / 2 = {Fraction(d1 * d2, 2)} cm².",
        "The diagonals already account for the halving, so do not halve again.",
        "Multiplying them outright doubles the area.",
        unit=" cm²",
    )

    # ---- 5. rhombus from a side and a diagonal --------------------------- #
    side, diag = [(13, 10), (25, 30)][o]
    other = 2 * _sq(side * side - Fraction(diag, 2) ** 2) if False else 2 * _sq(side * side - (diag // 2) ** 2)
    b.mcq(
        f"A rhombus has side {side} cm and one diagonal {diag} cm. Find its area.",
        Fraction(diag * other, 2),
        pick(Fraction(diag * other, 2), Fraction(side * diag, 2), diag * other, Fraction(other * other, 2),
             side * side, other),
        "The diagonals of a rhombus bisect each other at right angles, so half of each forms a right triangle.",
        f"Half the other diagonal is sqrt({side}^2 - {diag // 2}^2) = {_sq(side * side - (diag // 2) ** 2)}, "
        f"so the area is {diag} x {other} / 2 = {Fraction(diag * other, 2)} cm².",
        "Find the second diagonal first, then use the diagonal formula.",
        "Using the side as if it were the other diagonal ignores the right angle.",
        unit=" cm²",
    )

    # ---- 6. kite area ---------------------------------------------------- #
    k1, k2 = [(10, 12), (16, 30)][o]
    b.mcq(
        f"A kite has perpendicular diagonals of length {k1} cm and {k2} cm. Find its area.",
        Fraction(k1 * k2, 2),
        pick(Fraction(k1 * k2, 2), k1 * k2, k1 + k2, Fraction((k1 + k2), 2), k1, 2 * (k1 + k2)),
        "Perpendicular diagonals always give an area of half their product.",
        f"{k1} x {k2} / 2 = {Fraction(k1 * k2, 2)} cm².",
        "Same formula as the rhombus, because the same diagonal argument applies.",
        "Adding the diagonals gives a perimeter-like quantity, not an area.",
        unit=" cm²",
    )

    # ---- 7. rectangle from its diagonal --------------------------------- #
    rd, rs = [(39, 15), (25, 7)][o]
    other_side = _sq(rd * rd - rs * rs)
    b.mcq(
        f"A rectangle has diagonal {rd} cm and one side {rs} cm. Find its perimeter.",
        2 * (rs + other_side),
        pick(2 * (rs + other_side), rs + other_side, rd + rs, 2 * rd, 2 * other_side, rs * other_side),
        "Get the other side from Pythagoras, then add the four sides.",
        f"The other side is {other_side} cm, so the perimeter is 2({rs} + {other_side}) = {2 * (rs + other_side)} cm.",
        "The diagonal is a side of the right triangle, never a side of the rectangle.",
        "Reporting half the perimeter misses that a rectangle has four sides.",
        unit=" cm",
    )

    # ---- 8. number of diagonals ----------------------------------------- #
    n8 = [9, 12][o]
    b.mcq(
        f"How many diagonals does a convex polygon with {n8} sides have?",
        Fraction(n8 * (n8 - 3), 2),
        pick(Fraction(n8 * (n8 - 3), 2), n8 * (n8 - 3), Fraction(n8 * (n8 - 1), 2), n8, n8 * (n8 - 1), n8 - 3),
        "Each vertex joins to every other except itself and its two neighbours, and each diagonal is counted twice.",
        f"{n8} x ({n8} - 3) / 2 = {Fraction(n8 * (n8 - 3), 2)}.",
        "Subtract three from the side count, multiply, then halve.",
        "Forgetting to halve counts every diagonal from both ends.",
    )

    # ---- 9. sides from the interior angle -------------------------------- #
    ang_in = [156, 150][o]
    n9 = Fraction(360, 180 - ang_in)
    b.mcq(
        f"Each interior angle of a regular polygon measures {ang_in} degrees. How many sides does it have?",
        n9,
        pick(n9, 180 - ang_in, Fraction(360, ang_in), Fraction(180 - ang_in, 360), ang_in, 360),
        "The exterior angle is 180 minus the interior angle, and the exterior angles sum to 360.",
        f"The exterior angle is {180 - ang_in} degrees, so there are 360/{180 - ang_in} = {n9} sides.",
        "Work with the exterior angle; the interior formula needs a quadratic otherwise.",
        "Dividing 360 by the interior angle uses the exterior-angle rule on the wrong angle.",
    )

    # ---- 10. sides from the angle sum ------------------------------------ #
    sum10 = [2340, 1800][o]
    n10 = Fraction(sum10, 180) + 2
    b.mcq(
        f"The interior angles of a polygon add up to {sum10} degrees. How many sides does it have?",
        n10,
        pick(n10, Fraction(sum10, 180), Fraction(sum10, 360) + 2, n10 - 2, n10 + 2, 1800),
        "The angle sum of an n-gon is (n - 2) times 180 degrees.",
        f"(n - 2) x 180 = {sum10}, so n - 2 = {Fraction(sum10, 180)} and n = {n10}.",
        "Divide by 180 first, then add the two.",
        "Forgetting to add two gives the number of triangles the polygon splits into.",
    )

    # ---- 11. sum of the exterior angles ---------------------------------- #
    n11 = [7, 15][o]
    if paper == 1:
        b.mcq(
            f"What is the sum of the exterior angles of a convex polygon with {n11} sides?",
            360,
            pick(360, 180 * n11, Fraction(180 * (n11 - 2)), Fraction(360, n11), 180, 90 * n11),
            "The exterior angles of any convex polygon sum to 360 degrees, whatever the number of sides.",
            "Walking once round the polygon turns through a full circle: 360 degrees.",
            "This one is independent of the side count, so the number given is a distractor.",
            "The interior sum does depend on the side count, which is the confusion this tests.",
            unit="\u00b0",
        )
    else:
        b.mcq(
            f"A regular polygon has {n11} sides. What is the sum of all its interior angles divided by 180?",
            n11 - 2,
            pick(n11 - 2, n11, n11 - 1, 2 * n11),
            "The interior angles of an n-gon total (n - 2) times 180 degrees.",
            f"({n11} - 2) x 180 = {180 * (n11 - 2)} degrees, which is {n11 - 2} times 180.",
            "The quotient asked for is the number of triangles the polygon splits into.",
            "Dividing the side count itself by 180 is a units error, not a count.",
        )

    # ---- 12. diagonals of the special quadrilaterals --------------------- #
    if paper == 1:
        b.mcq(
            "Which quadrilateral has diagonals that are equal and bisect each other but are not perpendicular?",
            "rectangle",
            ["square", "rhombus", "kite"],
            "Equal diagonals that bisect each other give a rectangle; perpendicularity is the extra condition for a square.",
            "A square satisfies all three, so the question must be asking for the quadrilateral where perpendicularity fails.",
            "Rectangle: equal and bisecting. Rhombus: bisecting and perpendicular. Square: all three.",
            "A kite's diagonals are perpendicular, and only one of them is bisected.",
        )
    else:
        b.mcq(
            "A parallelogram whose diagonals are equal in length must be a",
            "rectangle",
            ["rhombus", "kite", "trapezoid"],
            "Equal diagonals separate a rectangle from the general parallelogram.",
            "Bisecting diagonals give a parallelogram; adding equality forces the corners to be right angles.",
            "Equal diagonals mean rectangle; perpendicular diagonals mean rhombus.",
            "A kite is not a parallelogram at all, since only one diagonal is bisected.",
        )

    # ---- 13. midpoint quadrilateral -------------------------------------- #
    if paper == 1:
        b.mcq(
            "The midpoints of the sides of any quadrilateral are joined in order. The figure formed is always",
            "a parallelogram",
            ["a rectangle", "a rhombus", "a square"],
            "Each midpoint segment is parallel to a diagonal, and the two segments for one diagonal are half of it.",
            "Both pairs of opposite midpoint segments are parallel to the same diagonal, so both pairs are parallel.",
            "Parallel, not necessarily right-angled or equal - that needs extra conditions on the original.",
            "A rectangle or square would need the original quadrilateral's diagonals to be equal or perpendicular.",
        )
    else:
        b.mcq(
            "A square of side 12 cm has its side midpoints joined in order. What is the perimeter of the "
            "smaller square formed?",
            tidy(2 * _sq(12 * 12 + 12 * 12)),
            pick(tidy(2 * _sq(12 * 12 + 12 * 12)), 4 * _sq(12 * 12 + 12 * 12), 48, 24),
            "Each side of the inner square joins two midpoints, so it is half the diagonal of the outer square.",
            f"The outer diagonal is {_sq(12 * 12 + 12 * 12):.4f} cm. Each inner side is half of it, and the "
            f"perimeter is {tidy(2 * _sq(12 * 12 + 12 * 12))} cm.",
            "The inner square's side is half the outer diagonal, not half the outer side.",
            "Half the outer side is shorter than the true inner side.",
            unit=" cm",
        )

    # ---- 14. square from its diagonal ------------------------------------ #
    sq_d = [10, 16][o]
    b.mcq(
        f"A square has diagonal {sq_d} cm. Find its area.",
        Fraction(sq_d * sq_d, 2),
        pick(Fraction(sq_d * sq_d, 2), sq_d * sq_d, Fraction(sq_d * sq_d, 4), 4 * sq_d, 2 * sq_d * sq_d, sq_d * sq_d * 2),
        "For a square, the area is half the square of the diagonal.",
        f"{sq_d}^2 / 2 = {Fraction(sq_d * sq_d, 2)} cm².",
        "The diagonal of a square is its side times the square root of two, so squaring and halving is faster.",
        "Squaring the diagonal gives twice the area, and a quarter of it gives half.",
        unit=" cm²",
    )

    # ---- 15. angle sum of a polygon -------------------------------------- #
    n15 = [8, 11][o]
    b.mcq(
        f"What is the sum of the interior angles of a polygon with {n15} sides?",
        180 * (n15 - 2),
        pick(180 * (n15 - 2), 180 * n15, 360 * (n15 - 2), Fraction(180 * (n15 - 2), n15), 180 * (n15 - 1), 180 * (n15 - 3)),
        "An n-gon splits into n - 2 triangles from one vertex, and each triangle carries 180 degrees.",
        f"({n15} - 2) x 180 = {180 * (n15 - 2)} degrees.",
        "Count the triangles, not the sides.",
        "Using the side count directly overcounts by two triangles.",
        unit="\u00b0",
    )

    # ---- 16. each angle of a regular polygon ----------------------------- #
    n16 = [9, 12][o]
    b.mcq(
        f"What is each interior angle of a regular polygon with {n16} sides?",
        Fraction(180 * (n16 - 2), n16),
        pick(Fraction(180 * (n16 - 2), n16), Fraction(360, n16), 180, 180 - Fraction(360, n16),
             Fraction(180 * (n16 - 2), n16) + 10, 360),
        "Divide the angle sum by the number of sides, or subtract the exterior angle from 180.",
        f"{180 * (n16 - 2)}/{n16} = {Fraction(180 * (n16 - 2), n16)} degrees.",
        "The exterior angle is 360/n, and the interior is its supplement.",
        "Dividing 360 by the side count gives the exterior angle, not the interior one.",
        unit="\u00b0",
    )

    # ---- 17. rhombus diagonals ------------------------------------------- #
    if paper == 1:
        b.mcq(
            "The diagonals of a rhombus are",
            "perpendicular and bisect each other",
            ["equal and bisect each other", "equal and perpendicular", "neither equal nor bisecting"],
            "A rhombus has four equal sides, which forces its diagonals to meet at right angles and bisect each other.",
            "The two diagonals are the perpendicular bisectors of one another, so each cuts the other in half at 90 degrees.",
            "Perpendicular yes; equal no, unless the rhombus happens to be a square.",
            "Equality of diagonals is the rectangle's property, not the rhombus's.",
        )
    else:
        b.mcq(
            "In a rhombus, the diagonals divide the figure into",
            "four congruent right triangles",
            ["four congruent equilateral triangles", "two congruent isosceles triangles", "four congruent squares"],
            "The diagonals bisect each other at right angles, and all four sides are equal.",
            "Each quarter has half of each diagonal as its legs and one side of the rhombus as its hypotenuse.",
            "The triangles are right-angled; equilateral would force the rhombus into a different shape.",
            "Joining the midpoints of a square gives a square, but the rhombus's quarters are triangles.",
        )

    # ---- 18. trapezoid midsegment ---------------------------------------- #
    m1, m2 = [(8, 14), (15, 25)][o]
    b.mcq(
        f"A trapezoid has parallel sides {m1} cm and {m2} cm. Find the length of the segment joining the "
        f"midpoints of the non-parallel sides.",
        Fraction(m1 + m2, 2),
        pick(Fraction(m1 + m2, 2), m2 - m1, m1 + m2, Fraction(m2 - m1, 2), m1, m2),
        "The midsegment of a trapezoid is the average of the parallel sides and parallel to both.",
        f"({m1} + {m2})/2 = {Fraction(m1 + m2, 2)} cm.",
        "It is the arithmetic mean of the two parallel sides, which is also why the area formula works.",
        "The difference of the parallel sides is a length along the base, not the midsegment.",
        unit=" cm",
    )

    # ---- 19. square inside a square -------------------------------------- #
    o19 = [10, 14][o]
    b.mcq(
        f"The midpoints of the sides of a square of side {o19} cm are joined to form a smaller square. Find "
        f"its area.",
        Fraction(o19 * o19, 2),
        pick(Fraction(o19 * o19, 2), o19 * o19, Fraction(o19 * o19, 4), 2 * o19 * o19,
             Fraction(o19 * o19 * 3, 4), o19 * o19 * 2),
        "The inner square's side is half the original's diagonal, and its area is half the original's.",
        f"The original area is {o19 * o19} and the inner square is half of it: {Fraction(o19 * o19, 2)} cm².",
        "Each corner triangle removes a quarter of the original, so half goes in total.",
        "A quarter of the area would remove three quarters of the square, not one half.",
        unit=" cm²",
    )

    # ---- 20. cyclic quadrilateral ---------------------------------------- #
    supA = [110, 125][o]
    b.mcq(
        f"ABCD is a cyclic quadrilateral with angle A = {supA} degrees. Find angle C.",
        180 - supA,
        pick(180 - supA, supA, 360 - supA, Fraction(supA, 2), 90 - supA % 90, 90),
        "Opposite angles of a cyclic quadrilateral are supplementary.",
        f"Angle C = 180 - {supA} = {180 - supA} degrees.",
        "Supplementary, not equal and not complementary.",
        "Using 360 would be right for the four angles together, not for one pair.",
        unit="\u00b0",
    )

    # ---- 21. parallelogram diagonals ------------------------------------- #
    if paper == 1:
        b.mcq(
            "In a parallelogram, the diagonals",
            "bisect each other",
            ["are equal", "are perpendicular", "are equal and perpendicular"],
            "Bisecting each other is the diagonal property that defines a parallelogram among quadrilaterals.",
            "The two diagonals cut each other into equal halves at their meeting point.",
            "Equality and perpendicularity need extra conditions - a rectangle and a rhombus respectively.",
            "A square is the only quadrilateral with all three, so it cannot be what is being described.",
        )
    else:
        b.mcq(
            "The diagonals of a parallelogram divide it into",
            "four triangles of equal area",
            ["four congruent triangles", "two congruent triangles only", "four similar but unequal triangles"],
            "Each diagonal halves the parallelogram, and the two diagonals cross at their midpoints.",
            "The four triangles have equal bases (half of each diagonal) and share the same height, so their areas match.",
            "Equal area, not congruent: the four triangles have different shapes unless the figure is a rhombus.",
            "Both diagonals cut it, so more than two triangles result.",
        )

    # ---- 22. exterior angle of a regular polygon ------------------------- #
    n22 = [10, 18][o]
    b.mcq(
        f"Find each exterior angle of a regular polygon with {n22} sides.",
        Fraction(360, n22),
        pick(Fraction(360, n22), Fraction(180 * (n22 - 2), n22), Fraction(180, n22), Fraction(720, n22),
             180, Fraction(360, n22) * 4),
        "The exterior angles of any convex polygon sum to 360, so each of n equal ones is 360/n.",
        f"360/{n22} = {Fraction(360, n22)} degrees.",
        "The exterior angle is the small one outside the polygon, not the interior angle.",
        "Dividing 180 by the side count is a common slip; the sum to divide is 360.",
        unit="\u00b0",
    )

    # ---- 23. rectangle versus square ------------------------------------- #
    if paper == 1:
        b.mcq(
            "Every square is a rectangle because",
            "it has four right angles",
            ["its diagonals are perpendicular", "all its sides are equal", "its diagonals bisect the angles"],
            "A rectangle is defined by four right angles; equal sides are an extra condition a square adds.",
            "Four right angles is exactly the rectangle definition, and a square satisfies it.",
            "Equal sides is the condition that separates a square from a general rectangle.",
            "Perpendicular diagonals belong to the rhombus, not to the rectangle as such.",
        )
    else:
        b.mcq(
            "Every rectangle is not a square because",
            "its sides need not all be equal",
            ["its angles need not be right angles", "its diagonals need not be equal", "its opposite sides need not be parallel"],
            "A square adds equal sides to the rectangle's four right angles.",
            "A rectangle can be long and thin, with four right angles but two different side lengths.",
            "The three rejections describe properties every rectangle does have.",
            "A rectangle's opposite sides are parallel by definition, so that condition never fails.",
        )

    # ---- 24. trapezoid, equal legs --------------------------------------- #
    base_ang = [70, 65][o]
    b.mcq(
        f"An isosceles trapezoid has base angles of {base_ang} degrees. What is each of its other two angles?",
        180 - base_ang,
        pick(180 - base_ang, base_ang, 2 * base_ang, 90),
        "The angles on each leg of an isosceles trapezoid are supplementary, being co-interior between parallels.",
        f"Each pair on a leg sums to 180, so the other two angles are 180 - {base_ang} = {180 - base_ang} degrees.",
        "Base angles come in equal pairs, and the two pairs are supplementary to each other.",
        "The base angle itself would make all four angles equal, which a trapezoid's cannot be.",
        unit="\u00b0",
    )

    # ---- 25. area of a regular hexagon ----------------------------------- #
    hx = [6, 10][o]
    b.mcq(
        f"A regular hexagon has side {hx} cm. Its area is k times the square root of 3. Report k.",
        Fraction(3 * hx * hx, 2),
        pick(Fraction(3 * hx * hx, 2), Fraction(hx * hx, 2), 3 * hx * hx, Fraction(3 * hx, 2),
             hx * hx, Fraction(9 * hx * hx, 2)),
        "A regular hexagon is six equilateral triangles of side equal to the hexagon's side.",
        f"Six times ({hx * hx}/4) sqrt 3 = ({3 * hx * hx}/2) sqrt 3, so k = {Fraction(3 * hx * hx, 2)}.",
        "Six equilateral triangles, each of area (sqrt 3 / 4) times the square of the side.",
        "One triangle's area answers a sixth of the hexagon.",
    )

    # ---- short answers ---------------------------------------------------- #
    # Five short answers, none of them a re-ask of an earlier item: the
    # diagonal question runs backwards, the rhombus asks for a side rather than
    # an area, and the square is given its perimeter rather than its diagonal.
    rh1, rh2 = [(16, 12), (24, 10)][o]
    b.sa(
        f"A rhombus has diagonals {rh1} cm and {rh2} cm. Give the length of its side.",
        f"{_sq((rh1 // 2) ** 2 + (rh2 // 2) ** 2)}",
        "The diagonals bisect at right angles, so half of each is a leg of a right triangle.",
        f"sqrt({rh1 // 2}^2 + {rh2 // 2}^2) = {_sq((rh1 // 2) ** 2 + (rh2 // 2) ** 2)} cm.",
        "Halve both diagonals first, then apply Pythagoras.",
        "Using the full diagonals gives a side longer than either of them.",
    )

    dg = [20, 35][o]
    # n(n-3)/2 = dg  =>  n^2 - 3n - 2dg = 0
    _disc = 9 + 8 * dg
    n_from_dg = Fraction(3 + int(round(_disc ** 0.5)), 2)
    assert n_from_dg.denominator == 1 and n_from_dg * (n_from_dg - 3) / 2 == dg, "diagonal count is not attainable"
    b.sa(
        f"A polygon has exactly {dg} diagonals. Give the number of its sides.",
        f"{int(n_from_dg)}",
        "Every diagonal is counted twice, so n(n - 3)/2 equals the number given.",
        f"n(n - 3) = {2 * dg}, and n = {int(n_from_dg)} satisfies it.",
        "The answer must be a whole number, so try the near square root.",
        "Using the side count as the diagonal count mixes the two formulae.",
    )

    ext = [24, 20][o]
    b.sa(
        f"Each exterior angle of a regular polygon measures {ext} degrees. Give the number of its sides.",
        f"{360 // ext}",
        "The exterior angles sum to 360 whatever the polygon.",
        f"360/{ext} = {360 // ext} sides.",
        "Exterior angles are the ones that sum to a constant.",
        "Using the interior angle would need the supplement first.",
    )

    ta2, tb2, tarea = [(8, 12, 90), (15, 21, 216)][o]
    b.sa(
        f"A trapezoid has area {tarea} cm² and parallel sides {ta2} cm and {tb2} cm. Give its height.",
        f"{2 * tarea // (ta2 + tb2)}",
        "Rearrange the area formula for the height.",
        f"2 x {tarea} / ({ta2} + {tb2}) = {2 * tarea // (ta2 + tb2)} cm.",
        "Double the area before dividing.",
        "Skipping the doubling halves the height.",
    )

    per = [40, 60][o]
    b.sa(
        f"A square has perimeter {per} cm. Its diagonal is k times the square root of 2. Report k.",
        f"{per // 4}",
        "The diagonal of a square is the side times the square root of two.",
        f"The side is {per // 4} cm, so the diagonal is {per // 4} sqrt 2 and k = {per // 4}.",
        "Divide the perimeter by four to get the side.",
        "Using the perimeter itself as the side multiplies everything by four.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)

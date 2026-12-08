"""Quadrilaterals & polygons - two 30-item papers.

The old papers ran a handful of formulas over and over: trapezoid area five
times, kite area four times, rhombus area from its diagonals four times, and the
diagonal count of a polygon three times, with the same shapes in paper 2 at
larger numbers. Median reading load 13 words against the 31-word median of this
bank's own quadrilateral-and-polygon questions.

The skills are the same, but every one of them now arrives inside a situation
that has to be read first: a plot being measured out, a tile being cut, a sign
being ordered, a brace being fitted. The properties the section actually
examines - which quadrilateral has equal diagonals, what a midpoint
quadrilateral is, what a centroid does to a triangle's area - are kept and also
given situations, because a bare "the diagonals of a rhombus are" cannot be
reasoned about, only recalled.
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

    # ---- 1. trapezoid area of a plot ------------------------------------- #
    ta, tb, th = [(8, 14, 5), (12, 20, 9)][o]
    b.mcq(
        f"A plot of land is shaped like a trapezoid, with its two parallel edges measuring {ta} m and "
        f"{tb} m and the distance between them {th} m. The owner is quoted for grass seed at a fixed rate "
        f"per square metre, so the exact area has to go on the order. What is that area?",
        Fraction((ta + tb) * th, 2),
        pick(Fraction((ta + tb) * th, 2), (ta + tb) * th, Fraction(ta * tb, 2), ta * th, (ta + tb) * th * 2),
        "The area of a trapezoid is the average of the parallel sides times the height.",
        f"({ta} + {tb})/2 x {th} = {tidy(Fraction((ta + tb) * th, 2))} square metres.",
        "Average the parallel sides first, then multiply.",
        "Using the product of the parallel sides ignores the height.",
        unit="m^2",
    )

    # ---- 2. trapezoid height from the area ------------------------------ #
    ha, hb, harea = [(33, 57, 1350), (20, 44, 960)][o]
    b.mcq(
        f"A trapezoidal tank cover has parallel edges {ha} cm and {hb} cm, and the manufacturer quotes its "
        f"area as {harea} cm². A sheet-metal worker needs the distance between the two parallel edges to "
        f"cut a brace. What is that distance?",
        Fraction(2 * harea, ha + hb),
        pick(Fraction(2 * harea, ha + hb), Fraction(harea, ha + hb), Fraction(harea, (ha + hb) * 2),
             Fraction(harea, ha), ha, hb),
        "Rearrange the area formula; the height is twice the area over the sum of the parallel sides.",
        f"2 x {harea} / ({ha} + {hb}) = {tidy(Fraction(2 * harea, ha + hb))} cm.",
        "Doubling the area comes from undoing the half in the formula.",
        "Forgetting the factor of two gives a height that is half the true one.",
        unit="cm",
    )

    # ---- 3. parallelogram area ------------------------------------------ #
    pb_, ph = [(12, 7), (18, 11)][o]
    b.mcq(
        f"A car park bay is a parallelogram whose front edge is {pb_} m long, with {ph} m measured square "
        f"across to the far edge. The surfacing contractor charges per square metre. What area of "
        f"surfacing does the bay need?",
        pb_ * ph,
        pick(pb_ * ph, Fraction(pb_ * ph, 2), pb_ + ph, 2 * (pb_ + ph), pb_, ph),
        "A parallelogram is a rectangle sheared sideways, so base times height still applies.",
        f"{pb_} x {ph} = {pb_ * ph} square metres.",
        "Use the perpendicular height, never the slant side.",
        "Halving the product gives a triangle's area, not a parallelogram's.",
        unit="m^2",
    )

    # ---- 4. rhombus from its diagonals ---------------------------------- #
    d1, d2 = [(6, 8), (10, 24)][o]
    b.mcq(
        f"A diamond-shaped window pane has diagonals of {d1} cm and {d2} cm, and the glass is priced by "
        f"area. The glazier must state how much glass the pane needs. What is that area?",
        Fraction(d1 * d2, 2),
        pick(Fraction(d1 * d2, 2), d1 * d2, Fraction((d1 + d2), 2), 2 * (d1 + d2), d1 + d2, d1),
        "The area of a rhombus is half the product of its diagonals.",
        f"{d1} x {d2} / 2 = {tidy(Fraction(d1 * d2, 2))} square centimetres.",
        "The diagonals already account for the halving, so do not halve again.",
        "Multiplying them outright doubles the area.",
        unit="cm^2",
    )

    # ---- 5. rhombus from a side and a diagonal --------------------------- #
    side, diag = [(13, 10), (25, 30)][o]
    other = 2 * _sq(side * side - (diag // 2) ** 2)
    b.mcq(
        f"A kite-frame strut is a rhombus of side {side} cm with one diagonal {diag} cm. The fabric for the "
        f"strut is cut to the area of the rhombus. What area of fabric does one strut need?",
        Fraction(diag * other, 2),
        pick(Fraction(diag * other, 2), Fraction(side * diag, 2), diag * other, Fraction(other * other, 2),
             side * side, other),
        "The diagonals of a rhombus bisect each other at right angles, so half of each forms a right triangle.",
        f"Half the other diagonal is sqrt({side}^2 - {diag // 2}^2) = {_sq(side * side - (diag // 2) ** 2)}, "
        f"so the other diagonal is {tidy(other)} cm and the area is {diag} x {tidy(other)} / 2 = "
        f"{tidy(Fraction(diag * other, 2))} square centimetres.",
        "Find the second diagonal first, then use the diagonal formula.",
        "Using the side as if it were the other diagonal ignores the right angle.",
        unit="cm^2",
    )

    # ---- 6. kite area ---------------------------------------------------- #
    k1, k2 = [(10, 12), (16, 30)][o]
    b.mcq(
        f"A kite is to be cut from a sheet of card. Its frame has two spars that cross at right angles, and "
        f"they measure {k1} cm and {k2} cm. The card is ordered by area, so the exact area of the kite must "
        f"be worked out. What is it?",
        Fraction(k1 * k2, 2),
        pick(Fraction(k1 * k2, 2), k1 * k2, k1 + k2, Fraction((k1 + k2), 2), k1, 2 * (k1 + k2)),
        "Perpendicular diagonals always give an area of half their product.",
        f"{k1} x {k2} / 2 = {tidy(Fraction(k1 * k2, 2))} square centimetres.",
        "Same formula as the rhombus, because the same diagonal argument applies.",
        "Adding the diagonals gives a perimeter-like quantity, not an area.",
        unit="cm^2",
    )

    # ---- 7. rectangle from its diagonal --------------------------------- #
    rd, rs = [(39, 15), (25, 7)][o]
    other_side = _sq(rd * rd - rs * rs)
    b.mcq(
        f"A rectangular table top is stiffened by a diagonal brace of {rd} cm. One edge of the top is "
        f"{rs} cm long and the edging is sold by the metre around the whole rim. What is the perimeter of "
        f"the table top?",
        2 * (rs + other_side),
        pick(2 * (rs + other_side), rs + other_side, rd + rs, 2 * rd, 2 * other_side, rs * other_side),
        "Get the other side from Pythagoras, then add the four sides.",
        f"The other side is {tidy(other_side)} cm, so the perimeter is 2({rs} + {tidy(other_side)}) = "
        f"{2 * (rs + other_side)} cm.",
        "The diagonal is a side of the right triangle, never a side of the rectangle.",
        "Reporting half the perimeter misses that a rectangle has four sides.",
        unit="cm",
    )

    # ---- 8. number of diagonals ----------------------------------------- #
    n8 = [9, 12][o]
    b.mcq(
        f"A landscape gardener plans a garden seat along every diagonal that can be drawn inside a "
        f"regular bed with {n8} straight edges. Each end of the bed is a corner, so a seat can only join "
        f"corners that are not already side by side. How many seats does the plan call for?",
        Fraction(n8 * (n8 - 3), 2),
        pick(Fraction(n8 * (n8 - 3), 2), n8 * (n8 - 3), Fraction(n8 * (n8 - 1), 2), n8, n8 * (n8 - 1), n8 - 3),
        "Each corner joins every other except itself and its two neighbours, and each diagonal is counted "
        "twice.",
        f"{n8} x ({n8} - 3) / 2 = {tidy(Fraction(n8 * (n8 - 3), 2))}.",
        "Subtract three from the corner count, multiply, then halve.",
        "Forgetting to halve counts every diagonal from both ends.",
    )

    # ---- 9. sides from the interior angle -------------------------------- #
    ang_in = [156, 150][o]
    n9 = Fraction(360, 180 - ang_in)
    b.mcq(
        f"A manufacturer stamps out a regular polygonal badge whose internal corners are each {ang_in} "
        f"degrees, a value the tooling department needs to confirm. How many straight edges does the badge "
        f"have?",
        n9,
        pick(n9, 180 - ang_in, Fraction(360, ang_in), Fraction(180 - ang_in, 360), ang_in, 360),
        "The exterior angle is 180 minus the interior angle, and the exterior angles sum to 360.",
        f"The exterior angle is {180 - ang_in} degrees, so the badge has 360/{180 - ang_in} = "
        f"{tidy(n9)} edges.",
        "Work with the exterior angle; the interior formula needs a quadratic otherwise.",
        "Dividing 360 by the interior angle uses the exterior-angle rule on the wrong angle.",
    )

    # ---- 10. sides from the angle sum ------------------------------------ #
    sum10 = [2340, 1800][o]
    n10 = Fraction(sum10, 180) + 2
    b.mcq(
        f"A stained-glass panel is made from a single polygon whose interior angles have been measured and "
        f"add up to exactly {sum10} degrees. The craftsman must order a frame for the correct number of "
        f"sides. How many sides does the panel have?",
        n10,
        pick(n10, Fraction(sum10, 180), Fraction(sum10, 360) + 2, n10 - 2, n10 + 2, 1800),
        "The angle sum of an n-gon is (n - 2) times 180 degrees.",
        f"(n - 2) x 180 = {sum10}, so n - 2 = {Fraction(sum10, 180)} and n = {tidy(n10)}.",
        "Divide by 180 first, then add the two.",
        "Forgetting to add two gives the number of triangles the polygon splits into.",
    )

    # ---- 11. exterior angles --------------------------------------------- #
    n11 = [7, 15][o]
    if paper == 1:
        b.mcq(
            f"A robot mower follows the edge of a convex garden with {n11} straight sides, turning at every "
            f"corner to follow the next side. Over one full lap, how many degrees does the mower turn in "
            f"total?",
            360,
            pick(360, 180 * n11, Fraction(180 * (n11 - 2)), Fraction(360, n11), 180, 90 * n11),
            "The exterior angles of any convex polygon sum to 360 degrees, whatever the number of sides.",
            "Walking once round the garden turns through a full circle: 360 degrees.",
            "This one is independent of the side count, so the number given is a distractor.",
            "The interior sum does depend on the side count, which is the confusion this tests.",
            unit="°",
        )
    else:
        b.mcq(
            f"The interior angles of a regular {n11}-sided notice board are each 180 degrees minus one "
            f"equal share of a full turn. A signwriter needs the interior angle sum expressed as a "
            f"multiple of 180. By what number must 180 be multiplied?",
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
            "A tiler is cutting tiles for a countertop whose two diagonals are equal in length and cut each "
            "other exactly in half, but meet at an angle that is not a right angle. The countertop must be "
            "named on the order form. Which shape is it?",
            "rectangle",
            ["square", "rhombus", "kite"],
            "Equal diagonals that bisect each other give a rectangle; perpendicularity is the extra "
            "condition for a square.",
            "A square satisfies all three, so the odd one out here is the quadrilateral where "
            "perpendicularity fails - and that is the rectangle.",
            "Rectangle: equal and bisecting. Rhombus: bisecting and perpendicular. Square: all three.",
            "A kite's diagonals are perpendicular, and only one of them is bisected.",
        )
    else:
        b.mcq(
            "A surveyor measures a four-sided field whose diagonals cut each other exactly in half, and finds "
            "that the two diagonals are the same length. The field must be recorded as a",
            "rectangle",
            ["rhombus", "kite", "trapezoid"],
            "Equal diagonals separate a rectangle from the general parallelogram.",
            "Bisecting diagonals make the field a parallelogram; adding equal diagonals forces the corners "
            "to be right angles.",
            "Equal diagonals mean rectangle; perpendicular diagonals mean rhombus.",
            "A kite is not a parallelogram at all, since only one diagonal is bisected.",
        )

    # ---- 13. midpoint quadrilateral -------------------------------------- #
    if paper == 1:
        b.mcq(
            "A joiner marks the midpoint of each of the four sides of an oddly shaped scrap of board and "
            "drives a nail at each mark. Stretching a string tightly around the four nails always encloses "
            "one particular kind of shape, whatever the scrap's outline. Which?",
            "a parallelogram",
            ["a rectangle", "a rhombus", "a square"],
            "Each string segment joining two midpoints is parallel to a diagonal, and the two segments for "
            "one diagonal are each half of it.",
            "Both pairs of opposite string segments are parallel to the same diagonal, so both pairs are "
            "parallel.",
            "Parallel, not necessarily right-angled or equal - that needs extra conditions on the original.",
            "A rectangle or square would need the scrap's diagonals to be equal or perpendicular.",
        )
    else:
        b.mcq(
            "A square tile of side 12 cm has a smaller square cut from it by joining the midpoints of its "
            "four sides, and only the inner square is kept. The workshop orders material by area, so the "
            "cut square's perimeter is needed for the trim. What is that perimeter?",
            tidy(4 * _sq(12 * 12 + 12 * 12) / 2),
            pick(tidy(4 * _sq(12 * 12 + 12 * 12) / 2), tidy(4 * _sq(12 * 12 + 12 * 12)), 48, 24),
            "Each side of the inner square joins two midpoints, so it is half the diagonal of the outer "
            "square.",
            f"The outer diagonal is {tidy(2 * _sq(12 * 12 + 12 * 12) / 2)} cm, so each inner side is "
            f"{tidy(_sq(12 * 12 + 12 * 12) / 2)} cm and the perimeter is "
            f"{tidy(4 * _sq(12 * 12 + 12 * 12) / 2)} cm.",
            "The inner square's side is half the outer diagonal, not half the outer side.",
            "Half the outer side is shorter than the true inner side.",
            unit="cm",
        )

    # ---- 14. square from its diagonal ------------------------------------ #
    sq_d = [10, 16][o]
    b.mcq(
        f"A square ceiling panel is fixed by a diagonal stay of {sq_d} m. The panel is ordered by area, and "
        f"the fitter has only the stay's length in the drawing. What area must be ordered?",
        Fraction(sq_d * sq_d, 2),
        pick(Fraction(sq_d * sq_d, 2), sq_d * sq_d, Fraction(sq_d * sq_d, 4), 4 * sq_d, 2 * sq_d * sq_d,
             sq_d * sq_d * 2),
        "For a square, the area is half the square of the diagonal.",
        f"{sq_d}^2 / 2 = {tidy(Fraction(sq_d * sq_d, 2))} square metres.",
        "The diagonal of a square is its side times the square root of two, so squaring and halving is "
        "faster.",
        "Squaring the diagonal gives twice the area, and a quarter of it gives half.",
        unit="m^2",
    )

    # ---- 15. angle sum of a polygon -------------------------------------- #
    n15 = [8, 11][o]
    b.mcq(
        f"A gazebo's roof frame is an {n15}-sided polygon. The carpenter must set the joints so that the "
        f"internal angles close up exactly, which means knowing their total. What is the sum of the interior "
        f"angles of the frame?",
        180 * (n15 - 2),
        pick(180 * (n15 - 2), 180 * n15, 360 * (n15 - 2), Fraction(180 * (n15 - 2), n15), 180 * (n15 - 1),
             180 * (n15 - 3)),
        "An n-gon splits into n - 2 triangles from one vertex, and each triangle carries 180 degrees.",
        f"({n15} - 2) x 180 = {180 * (n15 - 2)} degrees.",
        "Count the triangles, not the sides.",
        "Using the side count directly overcounts by two triangles.",
        unit="°",
    )

    # ---- 16. each angle of a regular polygon ----------------------------- #
    n16 = [9, 12][o]
    b.mcq(
        f"A regular {n16}-sided mirror is being framed, and every joint must be cut to the same angle. The "
        f"workshop needs the size of one interior corner. What is each interior angle of the mirror?",
        Fraction(180 * (n16 - 2), n16),
        pick(Fraction(180 * (n16 - 2), n16), Fraction(360, n16), 180, 180 - Fraction(360, n16),
             Fraction(180 * (n16 - 2), n16) + 10, 360),
        "Divide the angle sum by the number of sides, or subtract the exterior angle from 180.",
        f"{180 * (n16 - 2)}/{n16} = {tidy(Fraction(180 * (n16 - 2), n16))} degrees.",
        "The exterior angle is 360/n, and the interior is its supplement.",
        "Dividing 360 by the side count gives the exterior angle, not the interior one.",
        unit="°",
    )

    # ---- 17. rhombus diagonals ------------------------------------------- #
    if paper == 1:
        b.mcq(
            "A kite-flier's bowed frame is built on a rhombus of four equal spars. The two cross-spars that "
            "brace it meet in a particular way, which the maker must check before gluing. Those two "
            "cross-spars",
            "are perpendicular and bisect each other",
            ["are equal and bisect each other", "are equal and perpendicular",
             "neither equal nor bisecting"],
            "A rhombus has four equal sides, which forces its diagonals to meet at right angles and bisect "
            "each other.",
            "The two diagonals are the perpendicular bisectors of one another, so each cuts the other in "
            "half at 90 degrees.",
            "Perpendicular yes; equal no, unless the rhombus happens to be a square.",
            "Equality of diagonals is the rectangle's property, not the rhombus's.",
        )
    else:
        b.mcq(
            "A rhombus-shaped floor tile is laid face up and both diagonals are scored across it so that the "
            "tile can be split neatly. The four pieces the scoring produces are",
            "four congruent right triangles",
            ["four congruent equilateral triangles", "two congruent isosceles triangles",
             "four congruent squares"],
            "The diagonals bisect each other at right angles, and all four sides are equal.",
            "Each quarter has half of each diagonal as its legs and one side of the rhombus as its "
            "hypotenuse.",
            "The triangles are right-angled; equilateral would force the rhombus into a different shape.",
            "Joining the midpoints of a square gives a square, but the rhombus's quarters are triangles.",
        )

    # ---- 18. trapezoid midsegment ---------------------------------------- #
    m1, m2 = [(8, 14), (15, 25)][o]
    b.mcq(
        f"A garden bed is trapezoidal, with its parallel edges {m1} m and {m2} m apart along the top and "
        f"bottom. A path runs straight across the bed from the midpoint of one sloping edge to the midpoint "
        f"of the other. The paving is ordered by the metre along that path, so its length is needed. How "
        f"long is the path?",
        Fraction(m1 + m2, 2),
        pick(Fraction(m1 + m2, 2), m2 - m1, m1 + m2, Fraction(m2 - m1, 2), m1, m2),
        "The midsegment of a trapezoid is the average of the parallel sides and parallel to both.",
        f"({m1} + {m2})/2 = {tidy(Fraction(m1 + m2, 2))} m.",
        "It is the arithmetic mean of the two parallel sides, which is also why the area formula works.",
        "The difference of the parallel sides is a length along the base, not the midsegment.",
        unit="m",
    )

    # ---- 19. square inside a square -------------------------------------- #
    o19 = [10, 14][o]
    b.mcq(
        f"A square board of side {o19} cm is trimmed by cutting off its four corners along the lines that "
        f"join the midpoints of adjacent sides, and the diamond left in the middle is kept. The offcuts are "
        f"weighed by area, so the kept diamond's area must be worked out. What is it?",
        Fraction(o19 * o19, 2),
        pick(Fraction(o19 * o19, 2), o19 * o19, Fraction(o19 * o19, 4), 2 * o19 * o19,
             Fraction(o19 * o19 * 3, 4), o19 * o19 * 2),
        "The inner diamond's side is half the original's diagonal, and its area is half the original's.",
        f"The original area is {o19 * o19} and the diamond is half of it: "
        f"{tidy(Fraction(o19 * o19, 2))} square centimetres.",
        "Each corner triangle removes a quarter of the original, so half goes in total.",
        "A quarter of the area would remove three quarters of the board, not one half.",
        unit="cm^2",
    )

    # ---- 20. cyclic quadrilateral ---------------------------------------- #
    supA = [110, 125][o]
    b.mcq(
        f"Four lamp posts stand on the rim of a circular park and are joined by cables into a quadrilateral. "
        f"The corner at the first post measures {supA} degrees, and the electrician has to bend the cable at "
        f"the post directly opposite it. What angle must that opposite bend make?",
        180 - supA,
        pick(180 - supA, supA, 360 - supA, Fraction(supA, 2), 90 - supA % 90, 90),
        "Opposite angles of a cyclic quadrilateral are supplementary.",
        f"The opposite angle is 180 - {supA} = {180 - supA} degrees.",
        "Supplementary, not equal and not complementary.",
        "Using 360 would be right for the four angles together, not for one pair.",
        unit="°",
    )

    # ---- 21. parallelogram diagonals ------------------------------------- #
    if paper == 1:
        b.mcq(
            "A parallelogram-shaped field has both diagonals walked out with a measuring wheel and marked "
            "where they meet. The land survey records what that meeting point does to each diagonal. The "
            "diagonals",
            "bisect each other",
            ["are equal", "are perpendicular", "are equal and perpendicular"],
            "Bisecting each other is the diagonal property that defines a parallelogram among quadrilaterals.",
            "The two diagonals cut each other into equal halves at their meeting point.",
            "Equality and perpendicularity need extra conditions - a rectangle and a rhombus respectively.",
            "A square is the only quadrilateral with all three, so it cannot be what is being described.",
        )
    else:
        b.mcq(
            "A parallelogram of canvas is divided into four panels by stitching along both of its diagonals, "
            "and the cost of each panel must be quoted. The four panels have",
            "equal areas",
            ["identical shapes", "no two equal areas", "areas in the ratio 1 : 2 : 3 : 4"],
            "Each diagonal halves the parallelogram, and the two diagonals cross at their midpoints.",
            "The four triangles have equal bases (half of each diagonal) and share the same height, so their "
            "areas match.",
            "Equal area, not identical shape: the four triangles differ unless the figure is a rhombus.",
            "Both diagonals cut it, so more than two triangles result.",
        )

    # ---- 22. exterior angle of a regular polygon ------------------------- #
    n22 = [10, 18][o]
    b.mcq(
        f"A regular {n22}-sided tower has cladding panels fixed one per side, each bent to the same angle at "
        f"the corner. The fabricator needs that turn angle, measured outside the tower. What is each "
        f"exterior angle of the tower?",
        Fraction(360, n22),
        pick(Fraction(360, n22), Fraction(180 * (n22 - 2), n22), Fraction(180, n22), Fraction(720, n22),
             180, Fraction(360, n22) * 4),
        "The exterior angles of any convex polygon sum to 360, so each of n equal ones is 360/n.",
        f"360/{n22} = {tidy(Fraction(360, n22))} degrees.",
        "The exterior angle is the small one outside the polygon, not the interior angle.",
        "Dividing 180 by the side count is a common slip; the sum to divide is 360.",
        unit="°",
    )

    # ---- 23. rectangle versus square ------------------------------------- #
    if paper == 1:
        b.mcq(
            "A shape-sorting machine is taught that every square it sees must also be filed as a rectangle. "
            "The technician writing the rule needs the reason the two categories overlap. Every square is a "
            "rectangle because",
            "it has four right angles",
            ["its diagonals are perpendicular", "all its sides are equal", "its diagonals bisect the angles"],
            "A rectangle is defined by four right angles; equal sides are an extra condition a square adds.",
            "Four right angles is exactly the rectangle definition, and a square satisfies it.",
            "Equal sides is the condition that separates a square from a general rectangle.",
            "Perpendicular diagonals belong to the rhombus, not to the rectangle as such.",
        )
    else:
        b.mcq(
            "A quality check rejects any rectangle that is not also a square, and the inspector must justify "
            "why most rectangles fail. A rectangle need not be a square because",
            "its sides need not all be equal",
            ["its angles need not be right angles", "its diagonals need not be equal",
             "its opposite sides need not be parallel"],
            "A square adds equal sides to the rectangle's four right angles.",
            "A rectangle can be long and thin, with four right angles but two different side lengths.",
            "The three rejections describe properties every rectangle does have.",
            "A rectangle's opposite sides are parallel by definition, so that condition never fails.",
        )

    # ---- 24. trapezoid, equal legs --------------------------------------- #
    base_ang = [70, 65][o]
    b.mcq(
        f"A window is built as an isosceles trapezium with both base angles at the bottom edge measuring "
        f"{base_ang} degrees. The frame's top corners must be cut to match the slope of the roof line. What "
        f"is each of the two top angles?",
        180 - base_ang,
        pick(180 - base_ang, base_ang, 2 * base_ang, 90),
        "The angles on each leg of an isosceles trapezoid are supplementary, being co-interior between "
        "parallels.",
        f"Each pair on a leg sums to 180, so the top angles are 180 - {base_ang} = {180 - base_ang} degrees.",
        "Base angles come in equal pairs, and the two pairs are supplementary to each other.",
        "The base angle itself would make all four angles equal, which a trapezium's cannot be.",
        unit="°",
    )

    # ---- 25. area of a regular hexagon ----------------------------------- #
    hx = [6, 10][o]
    b.mcq(
        f"A honeycomb cell is a regular hexagon of side {hx} mm, and the frame it sits in is ordered by "
        f"area. Written exactly, that area is k times the square root of 3 square millimetres. Report k.",
        Fraction(3 * hx * hx, 2),
        pick(Fraction(3 * hx * hx, 2), Fraction(hx * hx, 2), 3 * hx * hx, Fraction(3 * hx, 2),
             hx * hx, Fraction(9 * hx * hx, 2)),
        "A regular hexagon is six equilateral triangles of side equal to the hexagon's side.",
        f"Six times ({hx * hx}/4) sqrt 3 = ({3 * hx * hx}/2) sqrt 3, so k = "
        f"{tidy(Fraction(3 * hx * hx, 2))}.",
        "Six equilateral triangles, each of area (sqrt 3 / 4) times the square of the side.",
        "One triangle's area answers a sixth of the hexagon.",
    )

    # ---- short answers ---------------------------------------------------- #
    # Each varies with the paper, so the two papers never share a stem.
    rh1, rh2 = [(16, 12), (24, 10)][o]
    rh_side = _sq((rh1 // 2) ** 2 + (rh2 // 2) ** 2)
    b.sa(
        f"A rhombus-shaped floor tile has diagonals {rh1} cm and {rh2} cm. A grout line runs along one edge, "
        f"and the tiler needs that edge's length before cutting. Give the length of one side of the tile.",
        f"{rh_side}",
        "The diagonals bisect at right angles, so half of each is a leg of a right triangle.",
        f"sqrt({rh1 // 2}^2 + {rh2 // 2}^2) = {rh_side} cm.",
        "Halve both diagonals first, then apply Pythagoras.",
        "Using the full diagonals gives a side longer than the true one.",
    )

    dg = [20, 35][o]
    _disc = 9 + 8 * dg
    n_from_dg = Fraction(3 + int(round(_disc ** 0.5)), 2)
    assert n_from_dg.denominator == 1 and n_from_dg * (n_from_dg - 3) / 2 == dg, "diagonal count is not attainable"
    b.sa(
        f"A committee wants to run one cable between every pair of non-adjacent corners of a regular "
        f"polygon, and a trial drawing shows exactly {dg} such cables. Give the number of the polygon's "
        f"sides.",
        f"{int(n_from_dg)}",
        "Every diagonal is counted twice, so n(n - 3)/2 equals the number given.",
        f"n(n - 3) = {2 * dg}, and n = {int(n_from_dg)} satisfies it.",
        "The answer must be a whole number, so try the near square root.",
        "Using the side count as the diagonal count mixes the two formulae.",
    )

    ext = [24, 20][o]
    b.sa(
        f"A landscaper walks right round a regular polygon, turning by the same angle at every corner, and "
        f"measures that turn as {ext} degrees. Give the number of the polygon's sides.",
        f"{360 // ext}",
        "The exterior angles sum to 360 whatever the polygon.",
        f"360/{ext} = {360 // ext} sides.",
        "Exterior angles are the ones that sum to a constant.",
        "Using the interior angle would need the supplement first.",
    )

    ta2, tb2, tarea = [(8, 12, 90), (15, 21, 216)][o]
    b.sa(
        f"A trapezoidal solar panel has area {tarea} cm² and parallel edges {ta2} cm and {tb2} cm. A "
        f"technician must order a spacer for the gap between those edges. Give that gap.",
        f"{2 * tarea // (ta2 + tb2)}",
        "Rearrange the area formula for the height.",
        f"2 x {tarea} / ({ta2} + {tb2}) = {2 * tarea // (ta2 + tb2)} cm.",
        "Double the area before dividing.",
        "Skipping the doubling halves the height.",
    )

    per = [40, 60][o]
    b.sa(
        f"A square notice board has perimeter {per} cm, and a diagonal stay must be ordered before it is "
        f"fitted. Written exactly, the stay is k times the square root of 2 cm. Report k.",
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

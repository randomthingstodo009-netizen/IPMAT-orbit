"""2D mensuration - two 30-item papers.

The old pair was ten shapes repeated three times each, and the "variation"
between the repetitions was a doubled radius: the annulus appeared with (14, 7)
and then (28, 14), the quarter circle with 14 and then 28, the semicircle
perimeter with 7, 14 and 21. Paper 2 was the same list again at double size. A
candidate who knew six formulas could answer twenty-two of the thirty without
reading the numbers.

The replacement keeps each shape once - area, perimeter, and the composite
figures - and adds the questions the section actually contains: shaded regions,
a wire bent from one shape into another, the number of revolutions of a wheel,
painting costs at a rate, the percentage change in area when the dimensions
change, and the ratio between a square and its inscribed or circumscribed
circle. There are still ten formulas to know; there are now twenty-five
questions about them.
"""
from __future__ import annotations

from fractions import Fraction

from kit import Builder, pick, tidy

PI = Fraction(22, 7)


def _num(v):
    from fractions import Fraction as F
    if isinstance(v, F) and v.denominator != 1:
        return float(v)
    return v


def build(paper: int):
    b = Builder(f"geo-m2-m{paper}", "Geometry — 2D Mensuration", seed=7800 + paper, sa_style="q")
    o = paper - 1

    # ---- 1. triangle, half base times height ----------------------------- #
    tb, th = [(18, 11), (24, 17)][o]
    b.mcq(
        f"A triangular banner is cut with a base of {tb} cm measured along its lower edge and a "
        f"perpendicular height of {th} cm to that edge. The print shop charges by area, so the exact area "
        f"must go on the order. What is the area of the banner?",
        Fraction(tb * th, 2),
        pick(Fraction(tb * th, 2), tb * th, tb + th, tb, th, Fraction(tb * th, 4)),
        "Area of a triangle is half the base times the height drawn to it.",
        f"{tb} x {th} / 2 = {tb * th // 2} cm².",
        "Use the altitude that meets the named base, not another one.",
        "Omitting the half makes it a parallelogram's area.",
        unit=" cm²",
    )

    # ---- 2. circle area -------------------------------------------------- #
    r2 = [7, 14][o]
    b.mcq(
        f"A circular garden bed has a radius of {r2} m, and bark chippings are sold in bags that each "
        f"cover one square metre. The gardener needs the exact area to order, taking pi as 22/7. What is "
        f"the area of the bed?",
        PI * r2 * r2,
        pick(PI * r2 * r2, 2 * PI * r2, PI * r2, r2 * r2, 4 * PI * r2, Fraction(r2 * r2, 1)),
        "Area is pi times the square of the radius.",
        f"22/7 x {r2}^2 = {tidy(PI * r2 * r2)} cm².",
        "With a radius that is a multiple of 7 the 22/7 cancels exactly.",
        "Using 2 pi r gives the circumference, which is a length.",
        unit=" cm²",
    )

    # ---- 3. circumference ------------------------------------------------- #
    r3 = [21, 35][o]
    b.mcq(
        f"A circular running track has a radius of {r3} m. A groundskeeper must order edging strip to run "
        f"once round the outside, and the supplier works from the circumference. Taking pi as 22/7, what "
        f"length of strip is needed?",
        2 * PI * r3,
        pick(2 * PI * r3, PI * r3 * r3, PI * r3, 4 * PI * r3, r3 * r3, 8 * PI * r3),
        "Circumference is 2 pi r.",
        f"2 x 22/7 x {r3} = {tidy(2 * PI * r3)} cm.",
        "Cancel the 7 in the radius against the 7 in 22/7 first.",
        "pi r squared is the area, not the distance round.",
        unit=" cm",
    )

    # ---- 4. semicircle perimeter ----------------------------------------- #
    r4 = [7, 14][o]
    b.mcq(
        f"A semicircular window has its straight edge on the sill and a radius of {r4} cm. A frame is "
        f"needed around the whole edge, the straight bottom included. Taking pi as 22/7, how much framing "
        f"strip does the window need?",
        PI * r4 + 2 * r4,
        pick(PI * r4 + 2 * r4, PI * r4, 2 * PI * r4, PI * r4 + r4, 2 * r4, PI * r4 * 2 + 2 * r4),
        "The boundary is half a circumference plus the diameter.",
        f"22/7 x {r4} = {tidy(PI * r4)} for the arc, plus {2 * r4} for the diameter: {tidy(PI * r4 + 2 * r4)} cm.",
        "Half the circumference is pi r, not pi r squared.",
        "Forgetting the diameter leaves the arc alone, which is not the perimeter.",
        unit=" cm",
    )

    # ---- 5. quarter circle perimeter ------------------------------------- #
    # A quarter circle's *area* is exactly the 90-degree sector asked next, so
    # this asks for its boundary instead, which is a different quantity.
    r5 = [14, 28][o]
    b.mcq(
        f"A quarter-circle concrete apron is laid in a workshop corner, with its two straight sides along "
        f"the walls and a radius of {r5} m. A safety stripe is painted along the whole outer edge, which "
        f"is the curved arc plus the two walls it meets. Taking pi as 22/7, how long is that stripe?",
        PI * r5 / 2 + 2 * r5,
        pick(PI * r5 / 2 + 2 * r5, PI * r5 / 2, PI * r5 + 2 * r5, PI * r5 / 2 + r5),
        "A quarter circle's boundary is a quarter of the circumference plus the two radii.",
        f"22/7 x {r5} / 2 = {tidy(PI * r5 / 2)} for the arc, plus {2 * r5} for the two radii: "
        f"{tidy(PI * r5 / 2 + 2 * r5)} cm.",
        "A quarter of 2 pi r is pi r over two.",
        "Counting one radius instead of two leaves the arc plus a single side.",
        unit=" cm",
    )

    # ---- 6. sector area with a stated angle ------------------------------ #
    r6, ang6 = [(14, 90), (21, 120)][o]
    b.mcq(
        f"A pizza slice is cut as a sector of radius {r6} cm with an angle of {ang6} degrees at the point. "
        f"The kitchen prices each slice by area, taking pi as 22/7. What is the area of one such slice?",
        PI * r6 * r6 * Fraction(ang6, 360),
        pick(PI * r6 * r6 * Fraction(ang6, 360), PI * r6 * r6, PI * r6 * Fraction(ang6, 180),
             Fraction(r6 * r6, 2), r6 * r6, PI * r6 * r6 * Fraction(ang6, 720)),
        "The area scales with the angle, being that fraction of the full circle.",
        f"({ang6}/360) x 22/7 x {r6}^2 = {tidy(PI * r6 * r6 * Fraction(ang6, 360))} cm².",
        "Write the angle over 360 first; the fraction often simplifies.",
        "Using the angle over 180 doubles the answer.",
        unit=" cm²",
    )

    # ---- 7. annulus ------------------------------------------------------- #
    ro, ri = [(14, 7), (21, 14)][o]
    b.mcq(
        f"A washer is stamped from sheet metal as a ring with an outer radius of {ro} mm and a hole of "
        f"radius {ri} mm. The metal is bought by mass proportional to area, so the ring's area is needed. "
        f"Taking pi as 22/7, what is that area?",
        PI * (ro * ro - ri * ri),
        pick(PI * (ro * ro - ri * ri), PI * (ro * ro + ri * ri), PI * ro * ro, PI * (ro - ri) ** 2,
             PI * ri * ri, 2 * PI * (ro + ri)),
        "Subtract the inner circle's area from the outer's.",
        f"22/7 x ({ro}^2 - {ri}^2) = {tidy(PI * (ro * ro - ri * ri))} cm².",
        "Factor the difference of squares before multiplying by pi.",
        "Adding the squares would double-count the inner region.",
        unit=" cm²",
    )

    # ---- 8. circular track ------------------------------------------------ #
    a8, b8 = [(42, 56), (35, 70)][o]
    b.mcq(
        f"An athletics track is laid as a ring: the inside edge of the running surface is at radius {a8} m "
        f"and the outside edge at {b8} m. The surface is ordered by area, taking pi as 22/7. What area of "
        f"tracking has to be supplied?",
        PI * (b8 * b8 - a8 * a8),
        pick(PI * (b8 * b8 - a8 * a8), PI * (b8 * b8 + a8 * a8), PI * b8 * b8, 2 * PI * (b8 - a8),
             PI * a8 * a8, PI * (b8 - a8) ** 2),
        "The track is an annulus: outer area minus inner area.",
        f"22/7 x ({b8}^2 - {a8}^2) = {tidy(PI * (b8 * b8 - a8 * a8))} m².",
        "The width of the track alone does not give the area; the radii do.",
        "2 pi times the width is a length, not an area.",
        unit=" m²",
    )

    # ---- 9. path around a rectangle -------------------------------------- #
    L9, B9, w9 = [(20, 12, 2), (24, 15, 3)][o]
    path = (L9 + 2 * w9) * (B9 + 2 * w9) - L9 * B9
    b.mcq(
        f"A rectangular lawn measures {L9} m by {B9} m, and a paved path of constant width {w9} m runs "
        f"right around it, along all four sides. The paving contractor prices by area, so the path's own "
        f"area is needed. What is it?",
        path,
        pick(path, 2 * w9 * (L9 + B9), (L9 + w9) * (B9 + w9) - L9 * B9, L9 * B9, 4 * w9 * w9,
             (L9 + w9) * (B9 + w9)),
        "The outer rectangle includes the path on all four sides, so each dimension grows by twice the width.",
        f"({L9} + {2 * w9}) x ({B9} + {2 * w9}) - {L9} x {B9} = {path} m².",
        "Add the width twice - once on each side - before multiplying.",
        "Adding the width only once misses the corners.",
        unit=" m²",
    )

    # ---- 10. border inside a rectangle ----------------------------------- #
    L10, B10, w10 = [(30, 20, 4), (36, 24, 5)][o]
    inner = (L10 - 2 * w10) * (B10 - 2 * w10)
    b.mcq(
        f"A rectangular garden measuring {L10} m by {B10} m has a flower bed of constant width {w10} m "
        f"running all the way round inside its boundary, with lawn in the middle. The nursery supplies "
        f"plants per square metre of bed, so the bed's area is needed. What is it?",
        L10 * B10 - inner,
        pick(L10 * B10 - inner, L10 * B10, 2 * w10 * (L10 + B10), inner, 4 * w10 * w10, L10 * B10 - 2 * inner),
        "Subtract the inner rectangle, which is smaller by twice the width in each direction.",
        f"{L10} x {B10} - ({L10 - 2 * w10}) x ({B10 - 2 * w10}) = {L10 * B10 - inner} m².",
        "Inner dimensions shrink by twice the width, not by the width.",
        "Using the full area ignores that the middle is not planted.",
        unit=" m²",
    )

    # ---- 11. circle in a square ------------------------------------------ #
    s11 = [14, 28][o]
    b.mcq(
        f"A round table top is cut from a square sheet of side {s11} cm, and the four corners are thrown "
        f"away as offcuts. The workshop records waste by area, so the total area of those four corners is "
        f"needed. Taking pi as 22/7, what is that area?",
        Fraction(s11 * s11) - PI * Fraction(s11, 2) ** 2,
        pick(Fraction(s11 * s11) - PI * Fraction(s11, 2) ** 2, Fraction(s11 * s11) - PI * s11 * s11,
             PI * Fraction(s11, 2) ** 2, Fraction(s11 * s11, 4), Fraction(s11 * s11, 2),
             PI * Fraction(s11, 2) ** 2 / 2),
        "The inscribed circle has the square's side as its diameter, so its radius is half the side.",
        f"{s11}^2 - 22/7 x {Fraction(s11, 2)}^2 = {tidy(Fraction(s11 * s11) - PI * Fraction(s11, 2) ** 2)} cm².",
        "The radius is half the side, not the side.",
        "Using the side as the radius makes the circle larger than the square.",
        unit=" cm²",
    )

    # ---- 12. square in a circle ------------------------------------------ #
    r12 = [7, 14][o]
    b.mcq(
        f"A square tile is cut to fit exactly inside a circular recess of radius {r12} cm, with all four "
        f"corners touching the rim. The tile is ordered by area, so the square's area is needed. What is "
        f"it?",
        2 * r12 * r12,
        pick(2 * r12 * r12, 4 * r12 * r12, r12 * r12, Fraction(r12 * r12, 2), 2 * r12, 8 * r12 * r12),
        "The circle's diameter is the square's diagonal, so the square's area is half the square of the "
        "diagonal.",
        f"The diagonal is {2 * r12}, so the area is {2 * r12}^2 / 2 = {2 * r12 * r12} cm².",
        "Area from the diagonal is half the square of it, which here is 2 r squared.",
        "Using the radius as the side gives a quarter of the true area.",
        unit=" cm²",
    )

    # ---- 13. area from a percentage change ------------------------------- #
    up, down = [(20, 10), (25, 20)][o]
    factor = (1 + Fraction(up, 100)) * (1 - Fraction(down, 100))
    b.mcq(
        f"A plot is surveyed twice. Between the surveys its length has increased by {up}% and its breadth "
        f"has decreased by {down}%, and the land registry needs the net effect recorded. What is the "
        f"percentage change in the plot's area?",
        tidy((factor - 1) * 100),
        pick(tidy((factor - 1) * 100), up - down, up + down, 0, 100 - up - down, up),
        "Multiply the two scale factors; the percentage change is the product minus one.",
        f"{1 + Fraction(up, 100)} x {1 - Fraction(down, 100)} = {tidy(factor)}, so the area "
        f"{'increases' if factor > 1 else 'decreases'} by {tidy(abs((factor - 1) * 100))}%.",
        "The two percentages do not simply subtract, because they act on different dimensions.",
        "Subtracting the percentages ignores the product of the changes.",
        unit="%",
    )

    # ---- 14. equal perimeters, square and circle ------------------------- #
    side14 = [11, 22][o]
    # r = perimeter / (2 pi) = 4s / (2 pi) = 2s / pi. With a side that is a
    # multiple of 11 the answer is a clean whole number, which a candidate can
    # check against the "to two decimal places" wording instead of trusting it.
    r14 = Fraction(2 * side14, 1) / PI
    b.mcq(
        f"A length of fence is to be re-used as a circular enclosure instead of a square one. The square it "
        f"formerly made had a side of {side14} m, and the same total length of fence will go round the "
        f"circle. Taking pi as 22/7, what radius should the new enclosure be given, to two decimal places?",
        r14,
        pick(r14, Fraction(4 * side14, 1) / (2 * PI), Fraction(side14, 1) / PI, side14,
             Fraction(side14, 2), Fraction(side14, 1) * 2),
        "Set the two perimeter formulas equal and solve for the radius.",
        f"The perimeter is {4 * side14} cm, so r = {4 * side14}/(2 x 22/7) = {tidy(r14)} cm.",
        "Cancel 2 pi against the perimeter before dividing.",
        "Using the side rather than the perimeter leaves the radius four times too small.",
        unit=" cm",
    )

    # ---- 15. tiles -------------------------------------------------------- #
    L15, B15, t15 = [(12, 10, 2), (18, 16, 2)][o]
    b.mcq(
        f"A hall floor measures {L15} m by {B15} m and is to be covered with square tiles of side {t15} m, "
        f"with no cutting needed at the edges. The supplier takes orders in whole tiles, so the exact count "
        f"is needed. How many tiles does the job require?",
        Fraction(L15 * B15, t15 * t15),
        pick(Fraction(L15 * B15, t15 * t15), Fraction(L15 * B15, t15), L15 * B15, Fraction(L15 + B15, t15),
             t15 * t15, L15 * B15 * t15),
        "Divide the floor's area by one tile's area.",
        f"{L15 * B15} / {t15 * t15} = {L15 * B15 // (t15 * t15)} tiles.",
        "Both the floor and the tile are measured in square units.",
        "Dividing by the side rather than the square of the side counts a row, not a floor.",
    )

    # ---- 16. painting cost ------------------------------------------------ #
    L16, B16 = [(15, 10), (20, 12)][o]
    rate = [25, 30][o]
    b.mcq(
        f"A contractor is quoting for a wall measuring {L16} m by {B16} m. The rate is {rate} rupees per "
        f"square metre, and the client wants the total figure before signing. What does the job cost?",
        L16 * B16 * rate,
        pick(L16 * B16 * rate, 2 * (L16 + B16) * rate, L16 * B16, (L16 + B16) * rate, L16 * rate, B16 * rate),
        "The cost is the area in square metres times the rate.",
        f"{L16} x {B16} = {L16 * B16} m², at {rate} each that is {L16 * B16 * rate}.",
        "Area first, then multiply by the rate.",
        "Using the perimeter charges for the edges of the wall instead of its surface.",
    )

    # ---- 17. wheel revolutions -------------------------------------------- #
    wr = [35, 70][o]
    dist = [1100, 2200][o]
    b.mcq(
        f"A road-roller's drum has a radius of {wr} cm and is driven over {dist} m of new tarmac. The "
        f"operator's log records complete turns of the drum, so the count of whole revolutions is needed. "
        f"Taking pi as 22/7, how many complete revolutions does it make?",
        Fraction(dist * 100, int(2 * PI * wr)),
        pick(Fraction(dist * 100, int(2 * PI * wr)), Fraction(dist * 100, int(PI * wr)),
             Fraction(dist, int(2 * PI * wr)), Fraction(dist * 1000, int(2 * PI * wr)), dist, int(2 * PI * wr)),
        "One revolution covers the circumference, so divide the distance by it.",
        f"The circumference is {tidy(2 * PI * wr)} cm, and {dist} m is {dist * 100} cm, so there are "
        f"{dist * 100 // int(2 * PI * wr)} revolutions.",
        "Convert metres to centimetres before dividing.",
        "Using pi r instead of 2 pi r counts half-revolutions.",
    )

    # ---- 18. wire bent into another shape --------------------------------- #
    wr2 = [7, 14][o]
    b.mcq(
        f"A length of fencing is first bent into a circle of radius {wr2} m, then unpicked and re-bent into "
        f"a square, using every centimetre both times. The crew needs the square's side before driving the "
        f"posts. Taking pi as 22/7, how long is each side?",
        Fraction(int(2 * PI * wr2), 4),
        pick(Fraction(int(2 * PI * wr2), 4), Fraction(int(2 * PI * wr2), 2), Fraction(int(PI * wr2), 4),
             Fraction(int(2 * PI * wr2), 8), wr2, wr2 * 2),
        "The wire keeps its length, so the circle's circumference becomes the square's perimeter.",
        f"Circumference = 2 x 22/7 x {wr2} = {tidy(2 * PI * wr2)} cm, so each side is "
        f"{tidy(Fraction(int(2 * PI * wr2), 4))} cm.",
        "Equate the two perimeters, not the two areas.",
        "Dividing the circumference by 2 gives half a square.",
        unit=" cm",
    )

    # ---- 19. area of a rectangular field with a diagonal walk ------------ #
    a19, b19 = [(40, 30), (48, 36)][o]
    diag = (a19 * a19 + b19 * b19) ** 0.5
    b.mcq(
        f"A rectangular playing field measures {a19} m by {b19} m. A groundsman plans a straight run from "
        f"one corner to the opposite one and must order a hose that reaches. How long is that corner-to-"
        f"corner distance?",
        diag,
        pick(diag, a19 + b19, Fraction(a19 + b19, 2), a19 * b19, a19, b19),
        "The diagonal of a rectangle is the hypotenuse of a right triangle on its sides.",
        f"sqrt({a19}^2 + {b19}^2) = {diag} m.",
        "The sides are 3-4-5 in disguise, so the diagonal needs no square root.",
        "Adding the sides gives the semi-perimeter, not the diagonal.",
        unit=" m",
    )

    # ---- 20. area between two concentric squares ------------------------- #
    out20, in20 = [(10, 6), (16, 10)][o]
    b.mcq(
        f"A square paving slab of side {out20} cm has a square hole of side {in20} cm cut centrally through "
        f"it. The remaining frame is weighed by area, so the area between the two squares is needed. What "
        f"is it?",
        out20 * out20 - in20 * in20,
        pick(out20 * out20 - in20 * in20, out20 * out20, 4 * (out20 - in20), Fraction(out20 * out20, 2),
             in20 * in20, out20 * out20 - in20),
        "Subtract the inner square's area from the outer's.",
        f"{out20}^2 - {in20}^2 = {out20 * out20 - in20 * in20} cm².",
        "Factor the difference of squares if the numbers are large.",
        "The perimeter difference is a length, not an area.",
        unit=" cm²",
    )

    # ---- 21. cut corners -------------------------------------------------- #
    L21, B21, c21 = [(20, 14, 4), (30, 20, 5)][o]
    b.mcq(
        f"A rectangular card {L21} cm by {B21} cm has an identical square of side {c21} cm removed from "
        f"every one of its four corners, so that it can be folded into a tray. The card's remaining area "
        f"determines how much is thrown away. What is that remaining area?",
        L21 * B21 - 4 * c21 * c21,
        pick(L21 * B21 - 4 * c21 * c21, L21 * B21 - c21 * c21, L21 * B21, L21 * B21 - 2 * c21 * c21,
             L21 * B21 - 4 * c21, c21 * c21),
        "Four corners are removed, each a square of the given side.",
        f"{L21 * B21} - 4 x {c21 * c21} = {L21 * B21 - 4 * c21 * c21} cm².",
        "Count four corners, not one.",
        "Removing one square instead of four leaves a much larger area.",
        unit=" cm²",
    )

    # ---- 22. perimeter from area and one side ----------------------------- #
    area22, side22 = [(216, 18), (384, 24)][o]
    b.mcq(
        f"A rectangular poster is known to cover {area22} square centimetres, and one of its edges is "
        f"{side22} cm long. The framer quotes by the distance round the poster. What is its perimeter?",
        2 * (side22 + area22 // side22),
        pick(2 * (side22 + area22 // side22), side22 + area22 // side22, area22 // side22, 4 * side22,
             side22, area22),
        "Get the other side by division, then add all four sides.",
        f"The other side is {area22 // side22} cm, so the perimeter is 2({side22} + {area22 // side22}) = "
        f"{2 * (side22 + area22 // side22)} cm.",
        "Division gives the missing side; do not stop there.",
        "Reporting the sum of two sides is half the perimeter.",
        unit=" cm",
    )

    # ---- 23. area of a trapezium-shaped field ---------------------------- #
    a23, b23, h23 = [(30, 50, 20), (24, 40, 30)][o]
    b.mcq(
        f"A farmer's field is trapezium-shaped, with two parallel boundaries of {a23} m and {b23} m and "
        f"{h23} m measured square across between them. Fertiliser is bought per square metre, so the field's "
        f"area must be quoted. What is that area?",
        Fraction((a23 + b23) * h23, 2),
        pick(Fraction((a23 + b23) * h23, 2), (a23 + b23) * h23, a23 * h23, Fraction(a23 * b23, 2),
             b23 * h23, a23 * b23),
        "A trapezium's area is the average of the parallel sides times the distance between them.",
        f"({a23} + {b23})/2 x {h23} = {(a23 + b23) * h23 // 2} m².",
        "Average the parallel sides first.",
        "Using one parallel side only makes it a parallelogram.",
        unit=" m²",
    )

    # ---- 24. shaded region: square minus quadrant ------------------------ #
    s24 = [14, 28][o]
    b.mcq(
        f"A square lawn of side {s24} m has a quarter-circle sprinkler zone drawn from one corner, reaching "
        f"the two far corners. The owner wants the area the sprinkler cannot reach. Taking pi as 22/7, what "
        f"is that area?",
        Fraction(s24 * s24) - PI * s24 * s24 / 4,
        pick(Fraction(s24 * s24) - PI * s24 * s24 / 4, Fraction(s24 * s24) - PI * s24 * s24,
             PI * s24 * s24 / 4, Fraction(s24 * s24, 2), Fraction(s24 * s24, 4),
             PI * s24 * s24 / 2),
        "The quarter circle has the full side as its radius, since its centre is a corner of the square.",
        f"{s24}^2 - 22/7 x {s24}^2 / 4 = {tidy(Fraction(s24 * s24) - PI * s24 * s24 / 4)} cm².",
        "A quarter circle centred on a corner reaches the two opposite corners.",
        "Using half the side as the radius shrinks the quarter circle.",
        unit=" cm²",
    )

    # ---- 25. ratio of areas, similar figures ----------------------------- #
    r25 = [2, 3][o]
    b.mcq(
        f"A circular tank is replaced by a larger one whose radius is exactly {r25} times the old radius. "
        f"The paint order is based on surface area, so the factor by which the area grows has to be quoted. "
        f"What is that factor?",
        r25 * r25,
        pick(r25 * r25, r25, 2 * r25, r25 * r25 * r25, r25 + 1, 2 * r25 * r25),
        "Area scales with the square of a linear dimension.",
        f"The radius grows by {r25}, so the area grows by {r25}^2 = {r25 * r25}.",
        "Lengths scale linearly, areas quadratically, volumes cubically.",
        "Multiplying by the factor itself treats area as a length.",
    )

    # ---- short answers ---------------------------------------------------- #
    # Five short answers, each an inverse of an MCQ rather than a second copy
    # of it: the circumference from the area, the distance from the
    # revolutions, the side of a triangle from the square it shares a
    # perimeter with, and a percentage change where only one dimension moves.
    b.sa(
        f"A circular table top is quoted in a catalogue as covering {tidy(PI * r2 * r2)} square centimetres. "
        f"An edging strip is to be bought for its rim, and the radius is not printed. Taking pi as 22/7, "
        f"give the circumference that the strip must cover.",
        f"{tidy(2 * PI * r2)}",
        "Recover the radius from the area, then double pi r.",
        f"r^2 = {tidy(PI * r2 * r2)} x 7/22 = {r2 * r2}, so r = {r2} and the circumference is {tidy(2 * PI * r2)} cm.",
        "The radius is a multiple of 7, so the 22/7 cancels cleanly both ways.",
        "Reporting the area's own number confuses a squared quantity with a length.",
    )

    b.sa(
        f"A roller's log records {dist * 100 // int(2 * PI * wr)} complete revolutions of a drum whose radius "
        f"is {wr} cm. The site diary needs the ground covered, in metres. Taking pi as 22/7, give that "
        f"distance.",
        f"{dist}",
        "Multiply the circumference by the number of revolutions, then convert to metres.",
        f"{tidy(2 * PI * wr)} cm per revolution x {dist * 100 // int(2 * PI * wr)} = {dist * 100} cm, which is "
        f"{dist} m.",
        "One revolution is one circumference, so this is a single multiplication.",
        "Forgetting to divide by 100 leaves the answer in centimetres.",
    )

    pb_sa, ph_sa = [(16, 9), (22, 13)][o]
    b.sa(
        f"A parallelogram-shaped solar panel has a base of {pb_sa} cm and a perpendicular height of "
        f"{ph_sa} cm. The installer quotes by area, so the panel's area is needed. Give the area, in square "
        f"centimetres.",
        f"{pb_sa * ph_sa}",
        "Base times perpendicular height, with no halving.",
        f"{pb_sa} x {ph_sa} = {pb_sa * ph_sa} cm².",
        "A parallelogram is a sheared rectangle, so the area formula is shared with it.",
        "Halving gives a triangle's area, not a parallelogram's.",
    )

    sq_sa = [12, 18][o]
    b.sa(
        f"A length of craft wire is bent into a square of side {sq_sa} cm, then straightened and bent into "
        f"an equilateral triangle with nothing left over. The pattern needs the triangle's side. Give that "
        f"side, in centimetres.",
        f"{4 * sq_sa // 3}",
        "Equate the two perimeters, then divide the triangle's by three.",
        f"The perimeter is {4 * sq_sa} cm, so the triangle's side is {4 * sq_sa}/3 = {4 * sq_sa // 3} cm.",
        "The shared quantity is the perimeter, not the area.",
        "Dividing by two counts a rectangle's sides rather than a triangle's.",
    )

    up_sa = [25, 40][o]
    b.sa(
        f"A rectangular field is extended along one side only: its length grows by {up_sa}% while its breadth "
        f"stays exactly as it was. The parish record must state the effect on the area. Give the percentage "
        f"increase in the area.",
        f"{up_sa}",
        "Only one dimension moves, so the area moves by exactly that factor.",
        f"The area scales by 1 + {up_sa}/100, so the increase is {up_sa}%.",
        "When one dimension is fixed, length and area change by the same percentage.",
        "Squaring the factor would be right if both dimensions grew.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)

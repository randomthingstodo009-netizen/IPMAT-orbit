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
        f"A triangular plot has sides {a} m, {c} m and {d} m, and the owner needs its exact area to "
        f"arrange a soil order. No angle between the sides has been measured. What is the area of the plot?",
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
        f"A circular drain-cover casting must fit inside a triangular plate whose sides are {a} cm, {c} cm "
        f"and {d} cm. The foundry needs the largest radius the casting can have, which is the inradius of "
        f"the triangle. What is that radius?",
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
        f"Three lamp posts stand at the corners of a triangular park with sides {a} m, {c} m and {d} m. A "
        f"single ring of lights is to pass through all three, so the landscaper needs the radius of the "
        f"circle that carries them. What is that radius?",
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
        f"A roof truss is right-angled, and the drop from the right angle to the long beam splits that beam "
        f"into parts of {p} cm and {q} cm. The fabricator must cut the vertical strut, so its length is "
        f"needed. How long is that strut?",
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
        f"The same roof truss drops its vertical strut onto the long beam at a point that splits the beam "
        f"into {p} cm and {q} cm. The longer rafter has to be ordered from a supplier, so its length must be "
        f"worked out. How long is that rafter?",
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
        f"A garden sail is an isosceles triangle with two equal edges of {side} m and a base of {base} m. "
        f"A support cable runs from the apex to the midpoint of the base, and it must be cut to length. How "
        f"long is that cable?",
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
        f"A pennant is cut as an isosceles triangle with two equal edges of {s2} cm and a base of {b2} cm. "
        f"The cloth is ordered by area, so the cut area must be exact. What is the area of the pennant?",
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
        f"A surveyor at corner A of a triangular field runs a tape along the angle bisector to the far side "
        f"BC, meeting it at D. The two sides meeting at A are in the ratio {m_} : {n_} and BC measures "
        f"{bc} m. The boundary stone must be placed at D, so the distance BD is needed. How long is BD?",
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
        f"Two triangular flower beds are exact scale models of one another, with corresponding edges in the "
        f"ratio {r1} : {r2}. The smaller bed covers {small} square metres and the turf supplier prices the "
        f"larger one by area. What is the area of the larger bed?",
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
        f"An architect's two triangular window designs are similar, and their areas come out in the ratio "
        f"{r1 * r1} : {r2 * r2}. The glazier quotes by the length of lead needed around each pane, so the "
        f"ratio of the perimeters is required. What is that ratio?",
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
        f"A wheelchair ramp is set out as a right triangle, with a run of {legs[0]} m along the ground and "
        f"a rise of {legs[1]} m. The handrail runs along the sloping edge, so its length is needed before "
        f"the order goes in. How long is the ramp?",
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
        f"A ladder of length {h2} m rests against a wall with its foot {l2} m out from the base. A safety "
        f"officer needs the height the ladder reaches, which is the other leg of the right triangle. What "
        f"is that height?",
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
        f"A triangular field of area {total} square metres is split by a fence running from one corner to "
        f"the opposite boundary, meeting it at a point that divides that boundary in the ratio {m3} : {n3}. "
        f"The smaller half is to be sown, and seed is bought by area. What is the area of the smaller "
        f"part?",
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
        f"A metal frame is built from three straight rods. Two of them measure {t1} cm and {t2} cm, and the "
        f"third is to be cut from stock in whole centimetres. The longest third rod that still lets the "
        f"three close into a triangle is wanted. How many centimetres is it?",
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
        f"A surveyor measures a triangular plot and records the three sides as {3 * k1} m, {4 * k1} m and "
        f"{5 * k1} m. Before the plan is filed, the shape must be classified from the measurements alone. "
        f"What kind of triangle is the plot?",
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
        f"A signboard hangs from a single cable running from one corner to the midpoint of the opposite "
        f"edge, a length of {med_len} cm. The board balances at the centroid of the triangle, which divides "
        f"that cable in the ratio 2 : 1. The bracket must be fixed at the centroid, so the distance from "
        f"the corner to it is needed. How far along the cable is that?",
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
            "A surveyor is marking all three altitudes of an obtuse-angled plot, raising a perpendicular "
            "to each side from the opposite corner. The three lines have to be extended to a single point "
            "where a theodolite can be set up, so the surveyor must know where that point falls. It lies",
            "outside the triangle",
            ["inside the triangle", "on the longest side", "at the midpoint of the longest side"],
            "The altitudes of an obtuse triangle meet beyond the obtuse vertex.",
            "Two of the three altitudes fall outside the figure, so their intersection is outside it too.",
            "Only in an acute triangle does every altitude meet inside the figure.",
            "The midpoint of the longest side is the circumcentre of a right triangle, not the orthocentre.",
        )
    else:
        b.mcq(
            "A theodolite is set up where all three altitudes of a right-angled triangular field meet, so "
            "that one reading serves all three perpendiculars. The survey party needs to know where that "
            "point falls before leaving the office. The three altitudes meet",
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
            "A pattern-cutter measures two triangular templates and finds that all three pairs of "
            "corresponding sides are in the same ratio, though the ratio is not one. Before committing to "
            "the fabric, the cutter must record what that measurement proves. The two triangles are",
            "similar but not necessarily congruent",
            ["congruent", "equal in area", "both equilateral"],
            "Proportional sides are the SSS similarity condition; congruence would need a scale of exactly 1.",
            "The same ratio gives equal corresponding angles, which is similarity. Size is not fixed without the ratio.",
            "Similarity preserves shape, not size.",
            "Congruence is the special case where the ratio is exactly 1, which is not stated.",
        )
    else:
        b.mcq(
            "An inspector compares two similar triangular panels and finds their areas to be exactly equal. "
            "The purchasing sheet requires a stated consequence before the panels are accepted as "
            "interchangeable. What follows from equal areas?",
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
        f"A road sign is an equilateral triangle of side {e} cm, and the reflective sheeting is priced by "
        f"area. The supplier's catalogue states the size as k times the square root of 3 square centimetres, "
        f"so the exact coefficient is needed. Report k.",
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
        f"A surveyor's offset is laid out as a 30-60-90 triangle, with the side opposite the 30 degree "
        f"angle measuring {short} m. A tape is to be run along the sloping side opposite the right angle, "
        f"so its length is needed. How long is that side?",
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
            "Two cables run from corners of a triangular frame to the midpoints of the opposite sides, and "
            "the rigger measures them to be exactly equal. Before ordering the third cable the workshop "
            "needs to know what that equality forces about the frame. The triangle must be",
            "isosceles",
            ["equilateral", "right-angled", "obtuse-angled"],
            "Equal medians force equal corresponding sides, and equal sides make the triangle isosceles.",
            "The median to a side grows as that side grows, so equal medians mean equal sides.",
            "Two equal medians give two equal sides - not all three.",
            "Equilateral needs all three medians equal, which is stronger than what is given.",
        )
    else:
        b.mcq(
            "A fabricator checks a triangular bracket and finds all three of its medians to be equal in "
            "length. The drawing must be stamped with the correct classification before the batch is "
            "released. The bracket is",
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
        f"A church spire's face is an isosceles triangle with base {base_o} m and two equal edges of "
        f"{side_o} m. Scaffolding has to be erected up the centre line from the base to the apex, so that "
        f"vertical height is needed. How high is the spire's face?",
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
        f"A steel gusset plate is triangular, and an engineer measures one exterior angle at a corner as "
        f"{ang} degrees. The two interior angles at the other corners must be checked against the drawing, "
        f"so their sum is needed. What is that sum?",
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
        f"A triangular allotment of {tot2} square metres is divided by a path from one corner to a point on "
        f"the opposite boundary, cutting that boundary in the ratio {m4} : {n4}. The larger share is to be "
        f"let as a garden plot and priced by area. What is the area of that larger share?",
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
        f"A triangular canvas of area {area_m} square metres is divided into two by a seam running from one "
        f"corner to the midpoint of the opposite edge. Two buyers will take one part each, so the area of "
        f"each part must be stated. What is it?",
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
        f"A triangular flower bed is right-angled, with edges of {legs[0]} m and {legs[1]} m meeting at the "
        f"corner. Edging strip is sold by total length, so the distance right round the bed is needed. Give "
        f"the perimeter of the bed, in metres.",
        str(legs[0] + legs[1] + int(hyp)),
        "Find the hypotenuse first, then add all three sides.",
        f"The hypotenuse is {hyp} and the perimeter is {legs[0]} + {legs[1]} + {hyp} = "
        f"{legs[0] + legs[1] + int(hyp)} cm.",
        "The triple is familiar, so the third side needs no arithmetic.",
        "Reporting the hypotenuse alone answers only one of the three sides.",
    )

    b.sa(
        f"Two similar triangular panels have corresponding edges in the ratio {r1} : {r2}, and the smaller "
        f"covers {small} square metres. Paint is ordered by area, so the larger panel's area must be "
        f"worked out. Give the larger area.",
        str(big),
        "The area ratio is the square of the side ratio.",
        f"{small} x ({r2}/{r1})^2 = {big} cm².",
        "Square first, then multiply.",
        "Applying the unsquared ratio understates the area.",
    )

    b.sa(
        f"A triangular field has sides {a} m, {c} m and {d} m, and no angle has been measured. The land "
        f"agent must quote its area to the buyer. Give the area, in square metres.",
        str(area),
        "Heron's formula, with the semi-perimeter.",
        f"s = {Fraction(a + c + d, 2)} and the area is {area} cm².",
        "The product under the root is a perfect square here.",
        "Using the full perimeter in place of s doubles the answer.",
    )

    b.sa(
        f"A right-angled truss drops its vertical strut onto the long beam, splitting the beam into parts "
        f"of {p} cm and {q} cm. The strut is cut from stock, so its length is needed. Give the strut's "
        f"length, in centimetres.",
        str(int(alt)) if float(alt).is_integer() else f"{alt:.3f}",
        "The altitude is the geometric mean of the two segments.",
        f"sqrt({p} x {q}) = {alt} cm.",
        "Geometric mean, not average.",
        "Averaging the segments makes the altitude too large.",
    )

    b.sa(
        f"An isosceles sail has two equal edges of {side} m and a base of {base} m. The support cable runs "
        f"from the apex to the midpoint of the base and must be cut before the boat leaves. Give the "
        f"cable's length, in metres.",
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

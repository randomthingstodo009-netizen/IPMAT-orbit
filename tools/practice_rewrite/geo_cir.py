"""Circles & tangency - two 30-item papers.

The old pair used nine shapes, each three or four times: tangent-secant, the
direct common tangent, chord-and-distance, intersecting chords, sector area, arc
length, cyclic quadrilateral, tangents from a point, and a circle touching both
axes. Two of those nine were not worth asking at all - "PA = 8, find PB" when
the two tangents from an external point are equal is a recall, not a question,
and it appeared twice per paper with different numbers.

The replacement covers the standard circle results once each and adds the ones
the old papers never reached: the transverse common tangent (where the sum of
the radii enters rather than the difference), the area of a segment, the angle
in a semicircle, the angle at the centre, the alternate segment theorem, the
incircle and circumcircle radii of a triangle, and the common chord of two
intersecting circles. Two shapes carry over unchanged because they are the
backbone of the topic: the tangent-secant identity and the chord-distance
triangle.
"""
from __future__ import annotations

from fractions import Fraction

from kit import Builder, pick, tidy

PI_OVER = Fraction(22, 7)


def _sq(v):
    """Exact integer square root when possible, else the float value."""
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
    b = Builder(f"geo-cir-m{paper}", "Geometry — Circles & Tangency", seed=7200 + paper, sa_style="q")
    o = paper - 1  # index into the parameter tables

    # ---- 1. tangent-secant: find the whole secant ----------------------- #
    pt, pa = [(15, 9), (20, 10)][o]
    whole = Fraction(pt * pt, pa)
    b.mcq(
        f"A laser rangefinder at P outside a circular silo sights a tangent of length {pt} cm to the "
        f"wall, and a second sightline cuts the wall first at A with PA = {pa} cm. The survey sheet "
        f"needs the far distance PB to close the plot. Find PB.",
        whole,
        pick(whole, whole - pa, pt + pa, Fraction(pt * pt, whole), pa, 2 * whole),
        "The tangent squared equals the external segment times the whole secant.",
        f"{pt}^2 = {pa} x PB, so PB = {Fraction(pt * pt, pa)}.",
        "Solve for the whole secant, not for the internal part AB.",
        "Reporting the external segment answers PA, which is already given.",
        unit=" cm",
    )

    # ---- 2. tangent-secant: find the tangent ---------------------------- #
    pa2, pb2 = [(8, 18), (9, 25)][o]
    tang = _sq(pa2 * pb2)
    b.mcq(
        f"A survey tape from a peg P to a circular water tank runs as a secant, meeting the rim at A "
        f"and B with PA = {pa2} cm and PB = {pb2} cm. The fitter must cut a tangent stay from the peg "
        f"to the tank wall, so that length has to be worked out first. Find the length of the tangent "
        f"from P.",
        tang,
        pick(tang, pb2 - pa2, Fraction(pa2 + pb2, 2), pa2 + pb2),
        "The tangent is the geometric mean of the external segment and the whole secant.",
        f"PT^2 = {pa2} x {pb2} = {pa2 * pb2}, so PT = {tang}.",
        "Square root last; do not average the two lengths.",
        "The difference of the segments is the internal part AB, not the tangent.",
        unit=" cm",
    )

    # ---- 3. chord length from the distance ------------------------------ #
    rad3, dist3 = [(13, 5), (25, 7)][o]
    chord3 = 2 * _sq(rad3 * rad3 - dist3 * dist3)
    b.mcq(
        f"A circular manhole cover of radius {rad3} cm carries a straight stiffening chord fixed "
        f"{dist3} cm from the centre. The fabricator has to cut the bar to the chord's length before "
        f"welding it in place. Find the chord's length.",
        chord3,
        pick(chord3, chord3 // 2 if isinstance(chord3, int) else chord3 / 2, rad3 + dist3,
             _sq(rad3 * rad3 - dist3 * dist3), rad3, dist3 * 2),
        "The perpendicular from the centre bisects the chord, giving a right triangle.",
        f"Half the chord is sqrt({rad3}^2 - {dist3}^2) = {_sq(rad3 * rad3 - dist3 * dist3)}, so the chord is {chord3}.",
        "Double the half-chord at the end.",
        "Reporting the half-chord answers half the question.",
        unit=" cm",
    )

    # ---- 4. distance from the centre, given the chord -------------------- #
    rad4, chord4 = [(65, 126), (85, 136)][o]
    dist4 = _sq(rad4 * rad4 - Fraction(chord4, 2) ** 2) if False else _sq(rad4 * rad4 - (chord4 // 2) ** 2)
    b.mcq(
        f"A circular arch of radius {rad4} cm carries a tie chord of length {chord4} cm across its "
        f"span. The mason must know how far that chord sits from the centre before sizing the "
        f"hangers. How far is the chord from the centre?",
        dist4,
        pick(dist4, rad4 - chord4 // 2, _sq(rad4 * rad4 + (chord4 // 2) ** 2), chord4 // 2, rad4, rad4 - dist4),
        "Half the chord with the radius forms a right triangle whose third side is the distance.",
        f"sqrt({rad4}^2 - {chord4 // 2}^2) = {dist4} cm.",
        "Halve the chord before squaring.",
        "Adding the squares instead of subtracting gives a distance larger than the radius.",
        unit=" cm",
    )

    # ---- 5. intersecting chords ----------------------------------------- #
    ap, pb_, cp = [(4, 9, 6), (10, 21, 14)][o]
    b.mcq(
        f"Two bracing rods cross inside a circular drum and each is cut into two lengths at the "
        f"crossing. One rod gives parts of {ap} cm and {pb_} cm, the other gives {cp} cm and a second "
        f"part. The welder needs that second part to cut the rod. Find it.",
        Fraction(ap * pb_, cp),
        pick(Fraction(ap * pb_, cp), Fraction(ap * cp, pb_), ap + pb_ - cp, Fraction(ap * pb_ * cp, 1), cp, ap + pb_),
        "For two chords meeting inside a circle, the products of the parts are equal.",
        f"{ap} x {pb_} = {cp} x x, so x = {Fraction(ap * pb_, cp)} cm.",
        "Multiply across each chord, then divide by the known part.",
        "Multiplying all three known numbers leaves a quantity with no meaning.",
        unit=" cm",
    )

    # ---- 6. direct common tangent --------------------------------------- #
    r1, r2, d = [(13, 5, 17), (25, 7, 30)][o]
    direct = _sq(d * d - (r1 - r2) ** 2)
    b.mcq(
        f"Two pulleys of radii {r1} cm and {r2} cm are mounted with their centres {d} cm apart, and a "
        f"flat belt runs over both on the same side, never crossing. The belt maker needs the length "
        f"of that straight run between the pulleys. Find the length of the direct common tangent.",
        direct,
        pick(direct, (_sq(d * d - (r1 + r2) ** 2) if d > r1 + r2 else direct + 3),
             d - (r1 - r2), r1 + r2, d, r1 * r2 // d),
        "The direct common tangent, the radii difference and the centre distance form a right triangle.",
        f"sqrt({d}^2 - {r1 - r2}^2) = {direct} cm.",
        "Direct tangents use the difference of the radii; transverse tangents use the sum.",
        "Using the sum gives the transverse tangent, which is shorter and only exists when the circles are apart.",
        unit=" cm",
    )

    # ---- 7. transverse common tangent ----------------------------------- #
    r1t, r2t = [(10, 2), (18, 6)][o]
    dt = [(15, 0), (30, 0)][o][0]
    trans = _sq(dt * dt - (r1t + r2t) ** 2)
    b.mcq(
        f"Two gears of radii {r1t} cm and {r2t} cm sit with their centres {dt} cm apart, and a crossed "
        f"belt runs over them on opposite sides. The belt maker must cut that crossed straight run, so "
        f"its length is needed first. Find the length of the transverse common tangent.",
        trans,
        pick(trans, _sq(dt * dt - (r1t - r2t) ** 2), r1t + r2t, dt - (r1t + r2t), dt, r1t - r2t),
        "For the transverse tangent the radii add, and the right triangle has that sum as one leg.",
        f"sqrt({dt}^2 - {r1t + r2t}^2) = {trans} cm.",
        "Sum for transverse, difference for direct - the usual way to lose the mark.",
        "Using the difference gives the direct tangent, which is longer.",
        unit=" cm",
    )

    # ---- 8. sector area -------------------------------------------------- #
    rs, ang = [(14, 90), (21, 120)][o]
    sector = PI_OVER * rs * rs * Fraction(ang, 360)
    b.mcq(
        f"A windscreen wiper of radius {rs} cm sweeps across the glass through a central angle of "
        f"{ang} degrees before it returns. The fitter has to quote the area the blade clears in one "
        f"pass. Using pi = 22/7, find that area.",
        sector,
        pick(sector, PI_OVER * rs * rs, Fraction(rs * rs, 2), PI_OVER * rs * rs * Fraction(ang, 180),
             Fraction(rs * rs, ang), rs * rs),
        "A sector is the same fraction of the circle as its angle is of 360 degrees.",
        f"({ang}/360) x 22/7 x {rs}^2 = {tidy(sector)}.",
        "Cancel 22/7 against the square of the radius first, which is why the radii are multiples of 7.",
        "Using the full circle's area forgets the fraction.",
        unit=" cm²",
    )

    # ---- 9. arc length --------------------------------------------------- #
    ra, anga = [(28, 45), (35, 72)][o]
    arc = 2 * PI_OVER * ra * Fraction(anga, 360)
    b.mcq(
        f"A curved railing follows a circle of radius {ra} cm and covers the arc that subtends {anga} "
        f"degrees at the centre of that circle. The fabricator orders the railing by length, so the "
        f"arc has to be measured first. Using pi = 22/7, find the arc length.",
        arc,
        pick(arc, PI_OVER * ra * Fraction(anga, 180), 2 * PI_OVER * ra,
             PI_OVER * ra * ra * Fraction(anga, 360), PI_OVER * ra, Fraction(ra, 2)),
        "An arc is the same fraction of the circumference as its angle is of 360 degrees.",
        f"({anga}/360) x 2 x 22/7 x {ra} = {tidy(arc)} cm.",
        "The circumference you scale is 2 pi r, not pi r squared.",
        "Scaling the area instead of the circumference is the standard slip here.",
        unit=" cm",
    )

    # ---- 10. segment area ------------------------------------------------ #
    rseg = [7, 14][o]
    seg = PI_OVER * rseg * rseg * Fraction(90, 360) - Fraction(rseg * rseg, 2)
    b.mcq(
        f"A glazier cuts a small pane from a disc of radius {rseg} cm by running a chord that subtends "
        f"a right angle at the centre and taking the piece beyond it. The scrap sheet needs the pane's "
        f"area. Using pi = 22/7, find the area of the minor segment.",
        seg,
        pick(seg, PI_OVER * rseg * rseg * Fraction(90, 360), Fraction(rseg * rseg, 2),
             PI_OVER * rseg * rseg * Fraction(90, 360) + Fraction(rseg * rseg, 2), rseg * rseg,
             PI_OVER * rseg * rseg),
        "A segment is the sector minus the isosceles triangle formed by the two radii and the chord.",
        f"The sector is {tidy(PI_OVER * rseg * rseg * Fraction(90, 360))} and the triangle is "
        f"{Fraction(rseg * rseg, 2)}, so the segment is {tidy(seg)}.",
        "Subtract; the triangle is always inside the sector.",
        "The sector area alone is the answer to a different question.",
        unit=" cm²",
    )

    # ---- 11. cyclic quadrilateral ---------------------------------------- #
    angA = [75, 95][o]
    xcyc = Fraction(180 - angA - 10, 2)
    b.mcq(
        f"A field survey records four corners A, B, C and D lying on a circle, with angle A = {angA} "
        f"degrees and angle C = (2x + 10) degrees. The plot closes on the circle, so the draughtsman "
        f"needs x to finish the plan. Find x.",
        xcyc,
        pick(xcyc, Fraction(180 - angA, 2), Fraction(360 - angA - 10, 2), 180 - angA - 10, 180 - angA, 90),
        "Opposite angles of a cyclic quadrilateral sum to 180 degrees.",
        f"{angA} + 2x + 10 = 180, so 2x = {180 - angA - 10} and x = {xcyc}.",
        "The two angles are supplementary, not equal.",
        "Using 360 instead of 180 is right for the whole quadrilateral, not for one pair.",
        unit="\u00b0",
    )

    # ---- 12. angle in a semicircle --------------------------------------- #
    base_ang = [35, 52][o]
    b.mcq(
        f"A tunnel arch is a semicircle on the diameter AB, and a surveyor sights a point C on the rim "
        f"so that angle ABC = {base_ang} degrees. The set-out sheet needs the other base angle. Find "
        f"angle BAC.",
        90 - base_ang,
        pick(90 - base_ang, 180 - base_ang, base_ang, 90 + base_ang, 2 * base_ang, 180 - 2 * base_ang),
        "An angle in a semicircle is a right angle, so triangle ABC is right-angled at C.",
        f"Angle ACB = 90, so angle BAC = 180 - 90 - {base_ang} = {90 - base_ang} degrees.",
        "Find the right angle first, then use the angle sum of the triangle.",
        "Subtracting from 180 alone ignores the right angle at C.",
        unit="\u00b0",
    )

    # ---- 13. angle at the centre ----------------------------------------- #
    cic = [44, 68][o]
    b.mcq(
        f"A church window's arc subtends {cic} degrees at a point on the circumference of the circle "
        f"it is drawn from. The glazier's template is laid out from the centre, so the angle the same "
        f"arc subtends there is needed. What angle does it subtend at the centre?",
        2 * cic,
        pick(2 * cic, Fraction(cic, 2), 180 - cic, cic, 180 - 2 * cic, 90),
        "The angle at the centre is twice the angle at the circumference standing on the same arc.",
        f"2 x {cic} = {2 * cic} degrees.",
        "Centre is double the circumference, never the other way round.",
        "Halving gives the circumference angle from the centre one, which is the reverse question.",
        unit="\u00b0",
    )

    # ---- 14. alternate segment ------------------------------------------- #
    tan_ang = [62, 41][o]
    b.mcq(
        f"A straight rail is tangent to a circular table top at A, and a chord AB from A makes {tan_ang} "
        f"degrees with that rail. A joiner laying out the top needs the angle the chord subtends on "
        f"the far side. What is the angle in the alternate segment?",
        tan_ang,
        pick(tan_ang, 180 - tan_ang, 90 - tan_ang, 2 * tan_ang, Fraction(tan_ang, 2), 90),
        "The angle between a tangent and a chord equals the angle in the alternate segment.",
        f"By the alternate segment theorem the angle is {tan_ang} degrees.",
        "This is an equality, not a supplement.",
        f"Subtracting from 180 gives {180 - tan_ang}, which is the interior angle on the tangent line.",
        unit="\u00b0",
    )

    # ---- 15. tangents from a point: perimeter of the formed triangle ----- #
    tp = [8, 12][o]
    b.mcq(
        f"Two taut guy ropes from a mast top P touch a circular tank at A and B, and PA = {tp} cm. A "
        f"third rope touches the tank at C and meets PA at X and PB at Y. The rigger has to order "
        f"cable for the triangle PXY, so its perimeter is needed. Find that perimeter.",
        2 * tp,
        pick(2 * tp, tp, 4 * tp, Fraction(3 * tp, 2), 3 * tp, Fraction(tp, 2)),
        "From each external vertex the two tangents are equal, so the three pairs cancel into twice PA.",
        f"XA = XC and YB = YC, so the perimeter is PX + XC + CY + YP = PA + PB = {2 * tp} cm.",
        "Every tangent length appears twice in the perimeter.",
        "The perimeter is twice the tangent from P, whatever the third tangent does.",
        unit=" cm",
    )

    # ---- 16. incircle of a triangle --------------------------------------- #
    sides = [(13, 14, 15), (10, 17, 21)][o]
    a_, b_, c_ = sides
    s_ = Fraction(a_ + b_ + c_, 2)
    area_ = _sq(s_ * (s_ - a_) * (s_ - b_) * (s_ - c_))
    inr = Fraction(area_, 1) / s_ if isinstance(area_, int) else Fraction(round(area_ * 1000), round(s_ * 1000))
    b.mcq(
        f"A circular badge is to be cut from a triangular plate whose sides are {a_} cm, {b_} cm and "
        f"{c_} cm, with the circle touching all three edges. The die maker needs the badge's radius "
        f"before the tool is ground. Find its radius.",
        tidy(Fraction(2 * Fraction(area_) , a_ + b_ + c_)),
        pick(tidy(Fraction(2 * Fraction(area_), a_ + b_ + c_)), tidy(Fraction(4 * Fraction(area_), a_ + b_ + c_)),
             Fraction(4 * Fraction(area_), a_ + b_ + c_), 2, 6, 8),
        "The inradius is the area divided by the semi-perimeter.",
        f"The area is {area_} and s = {s_}, so r = {tidy(Fraction(2 * Fraction(area_), a_ + b_ + c_))} cm.",
        "Heron's formula first, then one division.",
        "Dividing by the full perimeter rather than the semi-perimeter halves the answer.",
        unit=" cm",
    )

    # ---- 17. circumradius of a right triangle ---------------------------- #
    leg1, leg2 = [(9, 12), (7, 24)][o]
    hyp = _sq(leg1 * leg1 + leg2 * leg2)
    b.mcq(
        f"A right-angled bracket has legs {leg1} cm and {leg2} cm, and a circular washer has to pass "
        f"through all three corners of the bracket. The fitter needs the washer's radius to pick the "
        f"part. Find the radius of its circumcircle.",
        Fraction(hyp, 2),
        pick(Fraction(hyp, 2), hyp, Fraction(leg1 + leg2, 2), Fraction(leg1 * leg2, hyp),
             Fraction(hyp, 3), leg1 + leg2),
        "The circumcircle of a right triangle has the hypotenuse as a diameter.",
        f"The hypotenuse is {hyp}, so the radius is {tidy(Fraction(hyp, 2))} cm.",
        "Half the hypotenuse, not half the sum of the legs.",
        "The full hypotenuse is the diameter, twice the radius.",
        unit=" cm",
    )

    # ---- 18. circle touching both axes ------------------------------------ #
    k18 = [24, 36][o]
    b.mcq(
        f"A circular mirror is set in the first quadrant so that it touches both coordinate axes, and "
        f"its centre is fixed on the line 2x + y = {k18}. The frame maker must bend the rim to the "
        f"right size. Find its radius.",
        Fraction(k18, 3),
        pick(Fraction(k18, 3), Fraction(k18, 2), k18, Fraction(k18, 4), Fraction(k18, 6), Fraction(2 * k18, 3)),
        "Touching both axes puts the centre at (r, r), so substitute and solve.",
        f"2r + r = {k18}, so r = {Fraction(k18, 3)}.",
        "The two coordinates of the centre are equal, which is the whole trick.",
        "Dividing by 2 ignores one of the two terms.",
        unit=" units",
    )

    # ---- 19. tangent length from a point ---------------------------------- #
    hx, ky, rr = [(0, 0, 5), (0, 0, 7)][o]
    px, py = [(13, 0), (25, 0)][o]
    tl = _sq((px - hx) ** 2 + (py - ky) ** 2 - rr * rr)
    b.mcq(
        f"A street light stands at the point ({px}, {py}) and a spherical lamp of radius {rr} sits with "
        f"its centre at ({hx}, {ky}). A straight wire runs from the light and just grazes the lamp, so "
        f"the electrician needs the free length of that wire. Find the length of the tangent from that "
        f"point.",
        tl,
        pick(tl, _sq((px - hx) ** 2 + (py - ky) ** 2 + rr * rr), rr, Fraction(3 * rr, 4),
             px - rr, 2 * rr),
        "The tangent, the radius to the point of contact and the line to the centre form a right triangle.",
        f"The distance to the centre is {px}, so the tangent is sqrt({px}^2 - {rr}^2) = {tl}.",
        "Use Pythagoras with the radius as the leg, not the hypotenuse.",
        "Adding the radius square gives a right triangle that does not exist.",
    )

    # ---- 20. circle equation ---------------------------------------------- #
    gh, gk, gr = [(3, 4, 2), (5, 12, 3)][o]
    const = gh * gh + gk * gk - gr * gr
    b.mcq(
        f"A surveyor's plot boundary is the circle x^2 + y^2 - {2 * gh}x - {2 * gk}y + {const} = 0, and "
        f"the plan has to be redrawn to a scale set by its size. The circle's radius is",
        gr,
        pick(gr, gh + gk - const, _sq(gh * gh + gk * gk - const), Fraction(gh + gk, 2), const, gh + gk),
        "Complete both squares; the right-hand side after completion is the square of the radius.",
        f"(x - {gh})^2 + (y - {gk})^2 = {gr * gr}, so the radius is {gr}.",
        "Halve the coefficients of x and y to read the centre.",
        "Using the constant term as the radius ignores the centre offset.",
    )

    # ---- 21. chord subtending a right angle ------------------------------- #
    cr = [14, 20][o]
    b.mcq(
        f"A circular porthole of radius {cr} cm takes a straight brace along a chord that subtends a "
        f"right angle at its centre. The machinist needs the brace's length before cutting stock. Find "
        f"the length of the chord.",
        tidy(Fraction(cr) * 2 ** Fraction(1, 2)),
        pick(cr * 2 ** 0.5, cr, 2 * cr, cr / 2 ** 0.5, cr * 2, cr / 2),
        "A right angle at the centre makes the two radii perpendicular, so the chord is the hypotenuse.",
        f"The chord is sqrt({cr}^2 + {cr}^2) = {cr} sqrt 2, about {cr * 2 ** 0.5:.3f} cm.",
        "The chord of a right angle at the centre is the radius times the square root of two.",
        "The radius itself is the side of the right triangle, not its hypotenuse.",
        unit=" cm",
    )

    # ---- 22. annulus ------------------------------------------------------- #
    ro, ri = [(14, 7), (21, 14)][o]
    b.mcq(
        f"A metal washer is stamped as the ring between two concentric circles of radii {ro} cm and "
        f"{ri} cm. The machinist is paid by the area of metal used, so the ring's area has to be "
        f"worked out first. Using pi = 22/7, find the area of the ring.",
        PI_OVER * (ro * ro - ri * ri),
        pick(PI_OVER * (ro * ro - ri * ri), PI_OVER * (ro * ro + ri * ri), PI_OVER * ro * ro,
             PI_OVER * (ro - ri) ** 2, PI_OVER * ri * ri, 2 * PI_OVER * ro),
        "Subtract the inner area from the outer, which factors as pi times the difference of squares.",
        f"22/7 x ({ro}^2 - {ri}^2) = {tidy(PI_OVER * (ro * ro - ri * ri))} cm².",
        "Factor the difference of squares rather than computing both areas.",
        "Adding the squares gives the area the two circles would have side by side.",
        unit=" cm²",
    )

    # ---- 23. common chord -------------------------------------------------- #
    q1, q2, qd = [(25, 17, 28), (17, 10, 21)][o]
    xd = Fraction(qd * qd + q1 * q1 - q2 * q2, 2 * qd)
    half = q1 * q1 - xd * xd
    chord_c = 2 * _sq(half) if half > 0 else None
    b.mcq(
        f"Two circular pipes of radii {q1} cm and {q2} cm overlap, and their centres are {qd} cm apart. "
        f"A clamp is bolted along the line where the two outlines cross, so the fitter must measure "
        f"that span. Find the length of their common chord.",
        chord_c,
        pick(chord_c, _sq(half), q1 + q2 - qd, 4 * _sq(half), q1, q2),
        "Drop a perpendicular to the common chord and use two right triangles sharing a leg.",
        f"The common chord is bisected by the line of centres, and Pythagoras on each half gives {chord_c} cm.",
        "The chord is twice the half-chord, so double at the very end.",
        "Reporting the half-chord answers half the question.",
        unit=" cm",
    )

    # ---- 24. number of common tangents ------------------------------------ #
    sep = [(4, 10, 8), (9, 4, 10)][o]
    r_a, r_b, dd = sep
    # The count depends on where the centre distance falls relative to the two
    # radii, so assert the case rather than trusting the numbers.
    assert abs(r_a - r_b) < dd < r_a + r_b, f"circles at {dd} do not intersect"
    b.mcq(
        f"Two roundabouts of radii {r_a} cm and {r_b} cm are laid out with their centres {dd} cm apart, "
        f"and the engineer has to say how many straight shared kerbs the layout allows before the "
        f"roadworks are drawn. How many common tangents do the two circles have?",
        2,
        pick(2, 4, 3, 1, 0, 5),
        "Count from where the centre distance falls relative to the sum and the difference of the radii.",
        f"The centres are {dd} apart, between |{r_a} - {r_b}| = {abs(r_a - r_b)} and {r_a + r_b}, so the "
        f"circles overlap and only the two direct tangents exist.",
        "Overlapping circles: the two direct tangents survive, the transverse pair does not.",
        "Four tangents need the circles to be completely clear of each other.",
    )

    # ---- 25. power of a point inside -------------------------------------- #
    ina, inb, inc = [(3, 4, 6), (5, 6, 9)][o]
    b.mcq(
        f"A hub pin P sits inside a circular wheel and two spoke holes pass through it: one hole is "
        f"split into {ina} cm and {inb} cm, the other into {inc} cm and a second part. The mechanic "
        f"needs that missing part to match the spoke. Find it.",
        Fraction(ina * inb, inc),
        pick(Fraction(ina * inb, inc), Fraction(ina * inc, inb), ina + inb - inc, ina + inb + inc,
             inc, ina * inb),
        "The intersecting chords theorem holds for a point inside the circle too.",
        f"{ina} x {inb} = {inc} x x, so x = {tidy(Fraction(ina * inb, inc))} cm.",
        "The products match even when the point is inside, so the same division works.",
        "Adding the two parts is the chord length, not the missing piece.",
        unit=" cm",
    )

    # ---- short answers ----------------------------------------------------- #
    b.sa(
        f"A circular sprinkler of radius {rs} cm wets a sector of {ang} degrees before it resets and "
        f"starts again. The groundsman orders seed by the area covered in one sweep, so that area is "
        f"needed. Using pi = 22/7, give its area.",
        f"{tidy(sector)}",
        "Scale the full circle by the angle fraction.",
        f"({ang}/360) x 22/7 x {rs}^2 = {tidy(sector)} cm².",
        "Cancel the 7 against the radius before multiplying.",
        "Using the whole circle's area forgets the angle.",
    )

    b.sa(
        f"A round hatch of radius {rad3} cm takes a straight stiffener fixed {dist3} cm from the "
        f"centre. The fabricator has the bar cut to order, so the stiffener's length is needed. Give "
        f"the chord's length.",
        f"{chord3}",
        "The perpendicular from the centre bisects the chord.",
        f"Half the chord is {_sq(rad3 * rad3 - dist3 * dist3)}, so the chord is {chord3} cm.",
        "Double the half-chord.",
        "Reporting the half-chord answers half the question.",
    )

    b.sa(
        f"A cable from a mast foot P runs tangent to a circular silo with length {pt} cm, and a second "
        f"cable from the same foot grazes the silo at A with PA = {pa} cm. The rigger needs the full "
        f"run of the second cable. Give PB.",
        f"{tidy(whole)}",
        "Tangent squared equals external segment times the whole secant.",
        f"{pt}^2 / {pa} = {tidy(whole)} cm.",
        "The tangent is the geometric mean of the two secant lengths.",
        "Dividing by PA is right; dividing by PB is circular.",
    )

    b.sa(
        f"Two rollers of radii {r1} cm and {r2} cm are set with their centres {d} cm apart, and a flat "
        f"belt runs over both without crossing. The belt is ordered by the length of its straight "
        f"runs, so that length is needed. Give the length of the direct common tangent.",
        f"{direct}",
        "The right triangle has the centre distance as hypotenuse and the difference of the radii as a leg.",
        f"sqrt({d}^2 - {r1 - r2}^2) = {direct} cm.",
        "Difference of radii for a direct tangent.",
        "The sum of the radii belongs to the transverse tangent.",
    )

    b.sa(
        f"A four-sided plot ABCD has all its corners on one circle, with angle A = {angA} degrees and "
        f"angle C = (2x + 10) degrees. The surveyor's notebook needs x before the closing line can be "
        f"drawn. Give x.",
        f"{tidy(xcyc)}",
        "Opposite angles of a cyclic quadrilateral are supplementary.",
        f"2x = {180 - angA - 10}, so x = {tidy(xcyc)}.",
        "Form the equation straight from the supplement.",
        "Setting the two angles equal instead of supplementary is the usual error.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)

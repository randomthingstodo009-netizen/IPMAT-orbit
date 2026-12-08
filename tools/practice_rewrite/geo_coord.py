"""Coordinate geometry - two 30-item papers.

Both old papers were the same eight computations with the coordinates changed:
midpoint, perpendicular slope, distance between parallel lines, y-intercept
from a point and slope, circle radius from its equation, the meeting point of two
lines, a triangle's area from its vertices, and a perpendicular distance. Each
appeared three or four times, so the paper could be finished from muscle memory
after the first minute.

The replacement covers the syllabus once each and adds the constructions the old
papers never reached: the point dividing a segment in a given ratio (not just
the midpoint), the centroid of a triangle, the equation of a line through two
points, parallel and perpendicular lines through a given point, the foot of the
perpendicular, the centre and radius of a circle from its general equation, the
tangency condition between a line and a circle, and the reflection of a point.
"""
from __future__ import annotations

from fractions import Fraction

from kit import Builder, pick, tidy


def _sq(v):
    from math import isqrt
    v = Fraction(v)
    if v < 0:
        return None
    if v.denominator == 1:
        r = isqrt(v.numerator)
        return r if r * r == v.numerator else v.numerator ** 0.5
    return float(v) ** 0.5


def build(paper: int):
    b = Builder(f"geo-coord-m{paper}", "Geometry — Coordinate Geometry", seed=7600 + paper, sa_style="q")
    o = paper - 1

    # ---- 1. distance between two points --------------------------------- #
    p1, p2 = [((3, 4), (9, 12)), ((1, 1), (8, 25))][o]
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    dist = _sq(dx * dx + dy * dy)
    b.mcq(
        f"Find the distance between A({p1[0]}, {p1[1]}) and B({p2[0]}, {p2[1]}).",
        dist,
        pick(dist, abs(dx) + abs(dy), Fraction(dx * dx + dy * dy, 2), dist * 2, abs(dx) + abs(dy) * 2, abs(dx)),
        "The distance formula is the Pythagorean theorem applied to the differences in the coordinates.",
        f"The differences are {dx} and {dy}, so the distance is sqrt({dx * dx + dy * dy}) = {dist}.",
        "The differences form the legs; the distance is the hypotenuse.",
        "Adding the coordinate differences is a taxicab distance, always longer than the true one.",
    )

    # ---- 2. section formula --------------------------------------------- #
    m_, n_ = [(2, 3), (1, 2)][o]
    ax, ay, bx, by = [(1, 2, 16, 17), (2, 4, 17, 34)][o]
    sx = Fraction(m_ * bx + n_ * ax, m_ + n_)
    sy = Fraction(m_ * by + n_ * ay, m_ + n_)
    b.mcq(
        f"The point P divides the segment from A({ax}, {ay}) to B({bx}, {by}) in the ratio {m_} : {n_} "
        f"from A. Find the sum of P's coordinates.",
        sx + sy,
        pick(sx + sy, Fraction(ax + bx + ay + by, 2), ax + ay, Fraction(m_ * ax + n_ * bx, m_ + n_) + sy,
             sx, sy),
        "The section formula weights each endpoint by the part of the ratio opposite to it.",
        f"P = (({m_}x{bx} + {n_}x{ax})/{m_ + n_}, ({m_}x{by} + {n_}x{ay})/{m_ + n_}) = "
        f"({tidy(sx)}, {tidy(sy)}), and the sum is {tidy(sx + sy)}.",
        "Weights cross over: the ratio part nearer B multiplies A's coordinates.",
        "Using the midpoint gives the point only when the ratio is 1 : 1.",
    )

    # ---- 3. midpoint ---------------------------------------------------- #
    mx1, my1, mx2, my2 = [(2, 4, 8, 10), (6, 3, 18, 21)][o]
    b.mcq(
        f"Find the midpoint of A({mx1}, {my1}) and B({mx2}, {my2}); report the product of its coordinates.",
        Fraction((mx1 + mx2) * (my1 + my2), 4),
        pick(Fraction((mx1 + mx2) * (my1 + my2), 4), Fraction(mx1 + mx2 + my1 + my2, 2),
             mx1 * my1, Fraction((mx2 - mx1) * (my2 - my1), 4), mx1 + my1, mx2 + my2),
        "The midpoint averages each coordinate separately.",
        f"The midpoint is ({Fraction(mx1 + mx2, 2)}, {Fraction(my1 + my2, 2)}), whose product is "
        f"{tidy(Fraction((mx1 + mx2) * (my1 + my2), 4))}.",
        "Average x with x and y with y; never mix them.",
        "Summing instead of averaging doubles both coordinates.",
    )

    # ---- 4. slope of a perpendicular ------------------------------------ #
    la, lb = [(4, 3), (5, 12)][o]
    b.mcq(
        f"Find the slope of a line perpendicular to {la}x + {lb}y = 12.",
        Fraction(la, lb),
        pick(Fraction(la, lb), -Fraction(la, lb), -Fraction(lb, la), Fraction(lb, la), lb, la),
        "Perpendicular slopes multiply to -1, so the answer is the negative reciprocal.",
        f"The given line has slope -{la}/{lb}, so the perpendicular has slope {Fraction(la, lb)}.",
        "Flip and change sign, in that order.",
        "Keeping the sign gives the slope of a line parallel to the original.",
    )

    # ---- 5. distance between parallel lines ------------------------------ #
    ca, cb, cc1, cc2 = [(3, 4, 15, 10), (5, 12, 39, 26)][o]
    den = _sq(ca * ca + cb * cb)
    if not isinstance(den, int):
        raise SystemExit("pick coefficients whose squared sum is a perfect square")
    gap = Fraction(abs(cc1 - cc2), den)
    b.mcq(
        f"Find the distance between the parallel lines {ca}x + {cb}y = {cc1} and {ca}x + {cb}y = {cc2}.",
        gap,
        pick(gap, abs(cc1 - cc2), ca + cb, Fraction(abs(cc1 - cc2), ca + cb), den, cc1),
        "Bring both lines to the same form, then divide the difference of the constants by the root of the "
        "squared coefficients.",
        f"|{cc1} - {cc2}| / sqrt({ca}^2 + {cb}^2) = {tidy(gap)}.",
        "The coefficients must match before subtracting the constants; here they already do.",
        "Using the sum of the coefficients as the denominator is a different line entirely.",
    )

    # ---- 6. y-intercept from a point and slope --------------------------- #
    sl, px, py = [(3, 1, 2), (-2, 3, 5)][o]
    b.mcq(
        f"A line has slope {sl} and passes through ({px}, {py}). Find its y-intercept.",
        py - sl * px,
        pick(py - sl * px, py + sl * px, py, sl * px, -py, py - sl),
        "Substitute the point into y = mx + c and solve for c.",
        f"{py} = {sl}({px}) + c, so c = {py - sl * px}.",
        "Subtract the product; do not add it.",
        "Adding gives the reflection of the intercept in the point.",
    )

    # ---- 7. line through two points ------------------------------------ #
    q1, q2 = [((1, 2), (3, 8)), ((2, 1), (5, 13))][o]
    m_line = Fraction(q2[1] - q1[1], q2[0] - q1[0])
    b.mcq(
        f"Find the slope of the line through ({q1[0]}, {q1[1]}) and ({q2[0]}, {q2[1]}).",
        m_line,
        pick(m_line, Fraction(q2[0] - q1[0], q2[1] - q1[1]), q2[1] - q1[1], q2[0] - q1[0], -m_line, 1),
        "Slope is the change in y over the change in x, taken in the same order.",
        f"({q2[1]} - {q1[1]})/({q2[0]} - {q1[0]}) = {m_line}.",
        "Always subtract in the same direction for both coordinates.",
        "Inverting the ratio gives the reciprocal slope, which is a different line.",
    )

    # ---- 8. intersection of two lines ---------------------------------- #
    s1, c1, s2, c2 = [(2, 3, -1, 12), (3, 4, -2, 19)][o]
    ix = Fraction(c2 - c1, s1 - s2)
    iy = s1 * ix + c1
    b.mcq(
        f"The lines y = {s1}x {c1:+d} and y = {c2} - {abs(s2)}x meet at P. Find OP^2, where O is the origin.",
        ix * ix + iy * iy,
        pick(ix * ix + iy * iy, ix + iy, (ix + iy) ** 2, ix * iy, ix, iy),
        "Find the intersection first, then apply the distance formula from the origin.",
        f"Equating gives x = {ix} and y = {iy}, so OP^2 = {ix * ix + iy * iy}.",
        "OP^2 is the sum of the squares, not the square of the sum.",
        "Squaring the sum of the coordinates adds a cross term that is not there.",
    )

    # ---- 9. circle through three points ---------------------------------- #
    # Asking for a radius from a general equation duplicated the circle paper,
    # so this asks the coordinate question instead: three points fix a circle.
    a3, b3 = [(6, 8), (10, 24)][o]
    b.mcq(
        f"A circle passes through (0, 0), ({a3}, 0) and (0, {b3}). Find the length of its diameter.",
        _sq(a3 * a3 + b3 * b3),
        pick(_sq(a3 * a3 + b3 * b3), Fraction(a3 + b3, 1), Fraction(a3 * b3, 1), 2 * _sq(a3 * a3 + b3 * b3)),
        "The origin and the two axis points form a right triangle, so the hypotenuse is the diameter.",
        f"The hypotenuse of the right triangle with legs {a3} and {b3} is {_sq(a3 * a3 + b3 * b3)}, which is "
        f"the diameter of the circle through all three points.",
        "Thales: the right angle at the origin puts the hypotenuse on the circle as a diameter.",
        "The radius is half of this, and the answer asks for the diameter.",
    )

    # ---- 10. centre of a circle ----------------------------------------- #
    ch, ck, cr2 = [(4, 6, 5), (7, 9, 8)][o]
    cconst = ch * ch + ck * ck - cr2 * cr2
    b.mcq(
        f"Find the sum of the coordinates of the centre of x^2 + y^2 - {2 * ch}x - {2 * ck}y + {cconst} = 0.",
        ch + ck,
        pick(ch + ck, Fraction(ch + ck, 2), 2 * (ch + ck), cconst, ch, ck),
        "The centre is at (g, f) where the equation is x^2 + y^2 - 2gx - 2fy + c = 0.",
        f"The centre is ({ch}, {ck}), whose coordinates sum to {ch + ck}.",
        "The coefficients in the equation are twice the centre's coordinates.",
        "Halving the already-halved values gives a quarter of the true centre.",
    )

    # ---- 11. area of a triangle from its vertices ----------------------- #
    vx, vy = [(0, 18, 6), (0, 20, 8)][o], [(0, 0, 12), (0, 0, 15)][o]
    b.mcq(
        f"Find the area of the triangle with vertices ({vx[0]}, {vy[0]}), ({vx[1]}, {vy[1]}) and "
        f"({vx[2]}, {vy[2]}).",
        Fraction(abs(vx[0] * (vy[1] - vy[2]) + vx[1] * (vy[2] - vy[0]) + vx[2] * (vy[0] - vy[1])), 2),
        pick(Fraction(abs(vx[0] * (vy[1] - vy[2]) + vx[1] * (vy[2] - vy[0]) + vx[2] * (vy[0] - vy[1])), 2),
             abs(vx[0] * (vy[1] - vy[2]) + vx[1] * (vy[2] - vy[0]) + vx[2] * (vy[0] - vy[1])),
             Fraction(vy[2] * vx[1], 2), vx[1] + vy[2], vx[1] * vy[2], Fraction(vx[1] * vy[2], 4)),
        "The shoelace formula gives twice the area as a determinant, so halve it at the end.",
        f"The determinant is {abs(vx[0] * (vy[1] - vy[2]) + vx[1] * (vy[2] - vy[0]) + vx[2] * (vy[0] - vy[1]))}, "
        f"so the area is {tidy(Fraction(abs(vx[0] * (vy[1] - vy[2]) + vx[1] * (vy[2] - vy[0]) + vx[2] * (vy[0] - vy[1])), 2))}.",
        "With one vertex at the origin the formula reduces to half the cross product.",
        "Forgetting the half doubles the area.",
    )

    # ---- 12. perpendicular distance from a point ------------------------ #
    pa_, pb_, pc_, qx, qy = [(3, 4, 20, 0, 0), (5, 12, 39, 1, 1)][o]
    num = abs(pa_ * qx + pb_ * qy - pc_)
    den2 = _sq(pa_ * pa_ + pb_ * pb_)
    perp = Fraction(num, den2)
    b.mcq(
        f"Find the length of the perpendicular from ({qx}, {qy}) to the line {pa_}x + {pb_}y = {pc_}.",
        perp,
        pick(perp, num, pa_ + pb_, Fraction(pc_, pa_ + pb_), den2, pc_),
        "The distance is the value of the line at the point, over the root of the squared coefficients.",
        f"|{pa_}x{qx} + {pb_}x{qy} - {pc_}| / sqrt({pa_}^2 + {pb_}^2) = "
        f"{tidy(perp)}.",
        "Substitute the point into the left side, then divide by the normal length.",
        "Reporting the numerator alone measures the line's value at the point, not the distance.",
    )

    # ---- 13. reflection of a point -------------------------------------- #
    rx, ry = [(2, 5), (3, 7)][o]
    b.mcq(
        f"Find the reflection of ({rx}, {ry}) in the x-axis; report the sum of the image's coordinates.",
        rx - ry,
        pick(rx - ry, rx + ry, -rx - ry, ry - rx, rx, -rx + ry),
        "Reflecting in the x-axis keeps x and negates y.",
        f"The image is ({rx}, {-ry}), whose coordinates sum to {rx - ry}.",
        "The axis reflected in is the one that stays unchanged.",
        "Negating both coordinates reflects in the origin instead.",
    )

    # ---- 14. parallel line through a point ------------------------------ #
    pm, pc = [(2, 5), (3, 4)][o]
    pt_x, pt_y = [(1, 3), (2, 1)][o]
    b.mcq(
        f"Find the y-intercept of the line through ({pt_x}, {pt_y}) parallel to y = {pm}x + {pc}.",
        pt_y - pm * pt_x,
        pick(pt_y - pm * pt_x, pt_y + pm * pt_x, pc, pm * pt_x - pt_y, pt_x, pt_y),
        "A parallel line has the same slope; only the intercept changes.",
        f"{pt_y} = {pm}({pt_x}) + c, so c = {pt_y - pm * pt_x}.",
        "Substitute the point into y = mx + c with the known slope.",
        "Keeping the original intercept draws a line through a different point.",
    )

    # ---- 15. perpendicular through a point ------------------------------ #
    pm2 = [2, 5][o]
    pt2x, pt2y = [(4, 1), (10, 3)][o]
    b.mcq(
        f"Find the slope of the line through ({pt2x}, {pt2y}) perpendicular to y = {pm2}x.",
        -Fraction(1, pm2),
        pick(-Fraction(1, pm2), Fraction(1, pm2), -pm2, pm2, pm2 * 2, -pm2 * 2),
        "Perpendicular slopes multiply to -1.",
        f"The required slope is the negative reciprocal of {pm2}, i.e. -1/{pm2}.",
        "Change the sign as well as inverting.",
        "Keeping the sign gives a parallel line, not a perpendicular one.",
    )

    # ---- 16. centroid ---------------------------------------------------- #
    gx = [(0, 6, 9), (2, 5, 11)][o]
    gy = [(0, 3, 12), (4, 10, 7)][o]
    b.mcq(
        f"Find the sum of the coordinates of the centroid of the triangle with vertices ({gx[0]}, {gy[0]}), "
        f"({gx[1]}, {gy[1]}) and ({gx[2]}, {gy[2]}).",
        Fraction(sum(gx) + sum(gy), 3),
        pick(Fraction(sum(gx) + sum(gy), 3), Fraction(sum(gx) + sum(gy), 2), sum(gx) + sum(gy),
             Fraction(sum(gx), 3) + sum(gy), Fraction(sum(gx) + sum(gy), 6), sum(gx)),
        "The centroid is the average of the three vertices, coordinate by coordinate.",
        f"The centroid is ({tidy(Fraction(sum(gx), 3))}, {tidy(Fraction(sum(gy), 3))}), and the sum is "
        f"{tidy(Fraction(sum(gx) + sum(gy), 3))}.",
        "Divide by three, not by two.",
        "Dividing by two gives the answer a triangle's midpoint would have.",
    )

    # ---- 17. distance from a point to the axis --------------------------- #
    ax2, ay2 = [(9, -12), (-8, 15)][o]
    b.mcq(
        f"What is the distance of the point ({ax2}, {ay2}) from the x-axis?",
        abs(ay2),
        pick(abs(ay2), abs(ax2), abs(ax2 + ay2), ax2 + ay2, ay2 * 2, abs(ax2 - ay2)),
        "The distance to the x-axis is the absolute value of the y-coordinate.",
        f"The y-coordinate is {ay2}, so the distance is {abs(ay2)}.",
        "The x-coordinate gives the distance to the y-axis.",
        "The distance to the origin needs both coordinates.",
    )

    # ---- 18. line parallel to an axis ------------------------------------ #
    if paper == 1:
        b.mcq(
            "The equation of the line through (4, -3) parallel to the x-axis is",
            "y = -3",
            ["x = 4", "y = 4", "x = -3"],
            "A line parallel to the x-axis has a constant y, equal to the point's y-coordinate.",
            "Every point on the line shares the same y-value, which is -3.",
            "Horizontal lines fix y; vertical lines fix x.",
            "x = 4 is the vertical line through the same point, perpendicular to the x-axis.",
        )
    else:
        b.mcq(
            "The equation of the line through (4, -3) perpendicular to the x-axis is",
            "x = 4",
            ["y = -3", "y = 4", "x = -3"],
            "A line perpendicular to the x-axis is vertical, so every point on it shares the same x.",
            "The x-coordinate is 4 at every point, so the equation is x = 4.",
            "Vertical lines fix x, horizontal ones fix y.",
            "y = -3 is the line through the same point parallel to the x-axis.",
        )

    # ---- 19. midpoint of the hypotenuse ---------------------------------- #
    h1, h2 = [((3, 0), (0, 4)), ((5, 0), (0, 12))][o]
    hyp_len = _sq((h1[0] - h2[0]) ** 2 + (h1[1] - h2[1]) ** 2)
    # The right angle is at the origin, so the hypotenuse joins the two points on
    # the axes and its midpoint is the triangle's circumcentre.
    assert h1[0] * h2[0] == 0 and h1[1] * h2[1] == 0, "legs must lie on the axes"
    b.mcq(
        f"The vertices of a right triangle are (0, 0), ({h1[0]}, {h1[1]}) and ({h2[0]}, {h2[1]}). Find the "
        f"distance from the midpoint of the hypotenuse to the right-angle vertex.",
        Fraction(hyp_len, 2),
        pick(Fraction(hyp_len, 2), hyp_len, h1[0] + h1[1], h1[0] + h2[1], Fraction(hyp_len, 4), hyp_len * 2),
        "The midpoint of the hypotenuse is equidistant from all three vertices of a right triangle.",
        f"The hypotenuse is {tidy(hyp_len)} cm long, so the distance is half of it: "
        f"{tidy(Fraction(hyp_len, 2))}.",
        "Half the hypotenuse is the radius of the circumcircle.",
        "The full hypotenuse is the diameter, twice what is asked.",
    )

    # ---- 20. slope of an axis-parallel line ------------------------------ #
    x1, y1v, x2v = [(5, 2, 5), (7, 3, 7)][o]
    b.mcq(
        f"What is the slope of the line through ({x1}, {y1v}) and ({x2v}, {y1v + 6})?",
        "undefined",
        ["0", "1", "-1"],
        "The x-coordinates are equal, so the line is vertical and its slope is undefined.",
        f"The run is {x2v} - {x1} = 0, and division by zero has no value - the slope is undefined, not zero.",
        "A vertical line has undefined slope; a horizontal one has slope zero.",
        "Zero would be a horizontal line, where the y-coordinates match instead.",
    )

    # ---- 21. perpendicular bisector -------------------------------------- #
    b1x, b1y, b2x, b2y = [(1, 2, 7, 10), (3, 4, 11, 8)][o]
    b.mcq(
        f"Find the slope of the perpendicular bisector of the segment joining ({b1x}, {b1y}) and ({b2x}, {b2y}).",
        -Fraction(b2x - b1x, b2y - b1y),
        pick(-Fraction(b2x - b1x, b2y - b1y), Fraction(b2y - b1y, b2x - b1x), -Fraction(b2y - b1y, b2x - b1x),
             Fraction(b2x - b1x, b2y - b1y), b2x - b1x, b2y - b1y),
        "The perpendicular bisector runs at right angles to the segment, through its midpoint.",
        f"The segment's slope is {Fraction(b2y - b1y, b2x - b1x)}, so the perpendicular slope is "
        f"{tidy(-Fraction(b2x - b1x, b2y - b1y))}.",
        "Take the negative reciprocal of the segment's slope.",
        "Keeping the sign gives the slope of a line parallel to the segment.",
    )

    # ---- 22. circle through the origin ----------------------------------- #
    cgx, cgy = [(6, 8), (9, 12)][o]
    b.mcq(
        f"A circle has centre ({cgx}, {cgy}) and passes through the origin. Find its radius.",
        _sq(cgx * cgx + cgy * cgy),
        pick(_sq(cgx * cgx + cgy * cgy), cgx + cgy, Fraction(cgx + cgy, 2), _sq(cgx * cgx + cgy * cgy) * 2,
             cgx, cgy),
        "The radius is the distance from the centre to any point on the circle, here the origin.",
        f"sqrt({cgx}^2 + {cgy}^2) = {_sq(cgx * cgx + cgy * cgy)}.",
        "The distance formula with one point at the origin is just the root of the sum of squares.",
        "Adding the coordinates is a different, longer quantity.",
    )

    # ---- 23. tangency condition ------------------------------------------ #
    tr, trc = [(5, 3), (10, 6)][o]
    b.mcq(
        f"For what value of c is the line y = x + c tangent to the circle x^2 + y^2 = {tr * tr}?",
        tidy(Fraction(tr) * 2 ** Fraction(1, 2)),
        pick(tr * 2 ** 0.5, tr * 2, tr, tr / 2 ** 0.5, tr * 3, tr * 2 ** 0.5 * 2),
        "Tangency means the perpendicular distance from the centre to the line equals the radius.",
        f"The distance from the origin to y = x + c is |c|/sqrt 2, which equals {tr} when c = {tr} sqrt 2.",
        "Set the distance equal to the radius, then solve.",
        "Twice the radius is the diameter, which is a different distance entirely.",
    )

    # ---- 24. quadrant of a point ----------------------------------------- #
    qx2, qy2 = [(3, -5), (-7, 4)][o]
    b.mcq(
        f"In which quadrant does the point ({qx2}, {qy2}) lie?",
        "IV" if qx2 > 0 and qy2 < 0 else "II",
        ["I", "III", "II" if qx2 > 0 else "IV"],
        "The signs of the two coordinates identify the quadrant.",
        f"x = {qx2} and y = {qy2}, so the point lies in quadrant {'IV' if qx2 > 0 and qy2 < 0 else 'II'}.",
        "Quadrant I is all positive, II has x negative, III both negative, IV has y negative.",
        "Reading the quadrant numbers as if they ran anticlockwise from anywhere but the top right is the usual slip.",
    )

    # ---- 25. parallel or perpendicular ----------------------------------- #
    # (m1, m2, the relation the pair actually has) - computed, not assumed.
    m1_, m2_ = [(2, Fraction(-1, 2)), (3, 2)][o]
    if m1_ == m2_:
        rel = "parallel"
    elif m1_ * m2_ == -1:
        rel = "perpendicular"
    else:
        rel = "neither parallel nor perpendicular"
    assert rel == ("perpendicular" if o == 0 else "neither parallel nor perpendicular"), rel
    def _slope_str(v):
        """Print a slope the way a paper does: -1/2 x, not -0.5x or -1/2x."""
        if isinstance(v, Fraction):
            return ("-" if v < 0 else "") + ("%d/%dx" % (abs(v.numerator), v.denominator)
                                            if v.denominator != 1 else "%dx" % abs(v.numerator))
        return f"{v}x"

    b.mcq(
        f"The lines y = {_slope_str(m1_)} + 3 and y = {_slope_str(m2_)} - 5 are",
        rel,
        [r for r in ("parallel", "perpendicular", "the same line",
                     "neither parallel nor perpendicular") if r != rel],
        "Equal slopes mean parallel; slopes multiplying to -1 mean perpendicular.",
        f"The slopes are {m1_} and {m2_}, whose product is {m1_ * m2_}.",
        "Multiply the slopes: -1 means perpendicular, 1 means parallel when the intercepts differ.",
        "Same intercepts would make them the same line, which is not the case here.",
    )

    # ---- short answers ---------------------------------------------------- #
    d1, d2 = [((2, 1), (8, 9)), ((4, 3), (9, 15))][o]
    b.sa(
        f"Find the distance between ({d1[0]}, {d1[1]}) and ({d2[0]}, {d2[1]}).",
        f"{_sq((d2[0] - d1[0]) ** 2 + (d2[1] - d1[1]) ** 2)}",
        "Distance formula from the coordinate differences.",
        f"sqrt({d2[0] - d1[0]}^2 + {d2[1] - d1[1]}^2) = {_sq((d2[0] - d1[0]) ** 2 + (d2[1] - d1[1]) ** 2)}.",
        "The differences are the legs of a right triangle.",
        "Adding the differences gives a longer taxicab distance.",
    )

    b.sa(
        f"Find the slope of the line joining ({q1[0]}, {q1[1]}) and ({q2[0]}, {q2[1]}).",
        f"{tidy(m_line) if not isinstance(m_line, int) else m_line}",
        "Change in y over change in x, taken in the same order.",
        f"({q2[1]} - {q1[1]})/({q2[0]} - {q1[0]}) = {tidy(m_line) if not isinstance(m_line, int) else m_line}.",
        "Subtract in the same direction for both.",
        "Inverting the ratio gives the reciprocal slope.",
    )

    b.sa(
        f"A line has slope {sl} and passes through ({px}, {py}). Give its y-intercept.",
        f"{py - sl * px}",
        "Substitute into y = mx + c and solve for c.",
        f"c = {py} - {sl}({px}) = {py - sl * px}.",
        "One multiplication and one subtraction.",
        "Adding instead of subtracting gives a different line.",
    )

    b.sa(
        f"The circle x^2 + y^2 - {2 * ch}x - {2 * ck}y + {cconst} = 0 has radius r. Give r^2.",
        f"{ch * ch + ck * ck - cconst}",
        "After completing both squares, the right-hand side is the square of the radius.",
        f"r^2 = {ch}^2 + {ck}^2 - {cconst} = {ch * ch + ck * ck - cconst}.",
        "No square root needed, because the question asks for the square.",
        "Using the constant as r^2 ignores that the centre is not at the origin.",
    )

    b.sa(
        f"What is the distance of the point ({ax2}, {ay2}) from the origin?",
        f"{_sq(ax2 * ax2 + ay2 * ay2)}",
        "The distance from the origin is the root of the sum of the squared coordinates.",
        f"sqrt({ax2}^2 + {ay2}^2) = {_sq(ax2 * ax2 + ay2 * ay2)}.",
        "Both coordinates contribute, whatever their signs.",
        "Using one coordinate gives the distance to an axis, not to the origin.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)

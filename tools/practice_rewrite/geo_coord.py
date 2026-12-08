"""Coordinate geometry - two 30-item papers.

The old papers were bare computations ("Find the distance between A(3, 4) and
B(9, 12)") that repeated the same eight skills three or four times each, so the
median reading load was 11 words against the 31-word median of the real
coordinate-geometry questions in this bank. A candidate could finish the set in
minutes without reading anything.

Every item is now a situation that has to be read before it can be solved - a
surveyor's plot, a fibre run split in a given ratio, a cable laid parallel to an
existing line, a drone's clearances, a canopy balanced on its centroid - and the
skill is the same coordinate geometry the syllabus asks for. The nine skills the
old paper never reached are now present: the section formula, the centroid, the
line through a given point parallel or perpendicular to another, the perpendicular
foot on a line, the intercepted segment between the axes, and the tangency
condition for a line and a circle.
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


def _signed(v):
    """Print a constant with its sign attached, so a negative reads '- 39' not '+ -39'."""
    return f"{v:+d}".replace("+", "+ ").replace("-", "- ")


def _slope_str(v):
    """Print a slope the way a paper does: -1/2 x, not -0.5x or -1/2x."""
    if isinstance(v, Fraction):
        body = ("%d/%d" % (abs(v.numerator), v.denominator)
                if v.denominator != 1 else "%d" % abs(v.numerator))
        return ("-" if v < 0 else "") + body
    return f"{v}"


def build(paper: int):
    b = Builder(f"geo-coord-m{paper}", "Geometry — Coordinate Geometry", seed=7600 + paper, sa_style="q")
    o = paper - 1

    # ---- 1. distance between two points on a site plan ------------------- #
    p1, p2 = [((3, 4), (9, 12)), ((1, 1), (8, 25))][o]
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    dist = _sq(dx * dx + dy * dy)
    b.mcq(
        f"A surveyor is marking out a rectangular plot on a site plan and records two opposite corners at "
        f"({p1[0]}, {p1[1]}) and ({p2[0]}, {p2[1]}) in metres. A fence post is needed at each corner, and a "
        f"straight service trench must join these two. How long will that trench be?",
        dist,
        pick(dist, abs(dx) + abs(dy), Fraction(dx * dx + dy * dy, 2), dist * 2, abs(dx) + abs(dy) * 2, abs(dx)),
        "The distance formula is the Pythagorean theorem applied to the differences in the coordinates.",
        f"The differences are {dx} and {dy}, so the distance is sqrt({dx * dx + dy * dy}) = {dist}.",
        "The differences form the legs; the distance is the hypotenuse.",
        "Adding the coordinate differences is a taxicab distance, always longer than the true one.",
        unit="m",
    )

    # ---- 2. section formula --------------------------------------------- #
    m_, n_ = [(2, 3), (1, 2)][o]
    ax, ay, bx, by = [(1, 2, 16, 17), (2, 4, 17, 34)][o]
    sx = Fraction(m_ * bx + n_ * ax, m_ + n_)
    sy = Fraction(m_ * by + n_ * ay, m_ + n_)
    b.mcq(
        f"A fibre-optic cable runs from the junction at A({ax}, {ay}) to the cabinet at B({bx}, {by}). A "
        f"technician taps into it at the point P, splitting the run in the ratio {m_} : {n_} measured from "
        f"A. What is the sum of the coordinates of P on the plan?",
        sx + sy,
        pick(sx + sy, Fraction(ax + bx + ay + by, 2), ax + ay,
             Fraction(m_ * ax + n_ * bx, m_ + n_) + sy, sx, sy),
        "The section formula weights each endpoint by the part of the ratio opposite to it.",
        f"P = (({m_})({bx}) + ({n_})({ax}))/{m_ + n_} = {tidy(sx)} and "
        f"(({m_})({by}) + ({n_})({ay}))/{m_ + n_} = {tidy(sy)}, so the sum is {tidy(sx + sy)}.",
        "Weights cross over: the ratio part nearer B multiplies A's coordinates.",
        "Using the midpoint gives the point only when the ratio is 1 : 1.",
    )

    # ---- 3. midpoint ---------------------------------------------------- #
    mx1, my1, mx2, my2 = [(2, 4, 8, 10), (6, 3, 18, 21)][o]
    mid_prod = Fraction((mx1 + mx2) * (my1 + my2), 4)
    b.mcq(
        f"Two support brackets are bolted to a wall grid at ({mx1}, {my1}) and ({mx2}, {my2}). A crossbar "
        f"hangs from the midpoint of the two brackets, and the fitter must order it by position. What is "
        f"the product of the coordinates of that midpoint?",
        mid_prod,
        pick(mid_prod, Fraction(mx1 + mx2 + my1 + my2, 2), mx1 * my1,
             Fraction((mx2 - mx1) * (my2 - my1), 4), mx1 + my1, mx2 + my2),
        "The midpoint averages each coordinate separately.",
        f"The midpoint is ({Fraction(mx1 + mx2, 2)}, {Fraction(my1 + my2, 2)}), whose product is "
        f"{tidy(mid_prod)}.",
        "Average x with x and y with y; never mix them.",
        "Summing instead of averaging doubles both coordinates.",
    )

    # ---- 4. slope of a perpendicular ------------------------------------ #
    la, lb = [(4, 3), (5, 12)][o]
    b.mcq(
        f"A drainage channel must leave a footpath at right angles. The footpath's edge follows "
        f"{la}x + {lb}y = 12 on the engineer's plan. What slope should the channel be given on that same "
        f"plan?",
        Fraction(la, lb),
        pick(Fraction(la, lb), -Fraction(la, lb), -Fraction(lb, la), Fraction(lb, la), lb, la),
        "Perpendicular slopes multiply to -1, so the answer is the negative reciprocal.",
        f"The footpath has slope -{la}/{lb}, so a line at right angles has slope {Fraction(la, lb)}.",
        "Flip and change sign, in that order.",
        "Keeping the sign gives the slope of a line parallel to the footpath.",
    )

    # ---- 5. distance between parallel lines ------------------------------ #
    ca, cb, cc1, cc2 = [(3, 4, 15, 10), (5, 12, 39, 0)][o]
    den = _sq(ca * ca + cb * cb)
    if not isinstance(den, int):
        raise SystemExit("pick coefficients whose squared sum is a perfect square")
    gap = Fraction(abs(cc1 - cc2), den)
    b.mcq(
        f"Two straight service roads on a development plan follow {ca}x + {cb}y = {cc1} and "
        f"{ca}x + {cb}y = {cc2}. The planner must state the constant width of the corridor between them, "
        f"so that nothing is built inside it. What is that width?",
        gap,
        pick(gap, abs(cc1 - cc2), ca + cb, Fraction(abs(cc1 - cc2), ca + cb), den, cc1 + 1),
        "Bring both lines to the same form, then divide the difference of the constants by the root of the "
        "squared coefficients.",
        f"The two lines already share their coefficients, so the width is |{cc1} - {cc2}| / "
        f"sqrt({ca}^2 + {cb}^2) = {tidy(gap)}.",
        "The coefficients must match before subtracting the constants; here they already do.",
        "Using the sum of the coefficients as the denominator is a different line entirely.",
    )

    # ---- 6. y-intercept from a point and slope --------------------------- #
    sl, px, py = [(3, 1, 2), (-2, 3, 5)][o]
    b.mcq(
        f"A taxi meter's fare is a straight-line function of the distance covered. On a test run the graph "
        f"has slope {sl} and passes through the point ({px}, {py}). The vertical intercept is the fixed "
        f"charge the meter starts at. What is that fixed charge?",
        py - sl * px,
        pick(py - sl * px, py + sl * px, py, sl * px, -py, py - sl),
        "Substitute the point into y = mx + c and solve for c.",
        f"{py} = ({sl})({px}) + c, so c = {py - sl * px}.",
        "Subtract the product; do not add it.",
        "Adding gives the reflection of the intercept in the point.",
    )

    # ---- 7. line through two points ------------------------------------ #
    q1, q2 = [((1, 2), (3, 8)), ((2, 1), (5, 13))][o]
    m_line = Fraction(q2[1] - q1[1], q2[0] - q1[0])
    b.mcq(
        f"A survey map shows a straight cycle track running through the points ({q1[0]}, {q1[1]}) and "
        f"({q2[0]}, {q2[1]}). An engineer has to quote the track's gradient in the council report. What is "
        f"the slope of the line through those two points?",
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
        f"Two searchlight beams sweep across a night sky along the lines y = {s1}x {c1:+d} and "
        f"y = {c2} - {abs(s2)}x. The beams cross at the point P, and a camera at the origin O must be "
        f"focused on that crossing. What is OP^2?",
        ix * ix + iy * iy,
        pick(ix * ix + iy * iy, ix + iy, (ix + iy) ** 2, ix * iy, ix, iy),
        "Find the intersection first, then apply the distance formula from the origin.",
        f"Equating gives x = {ix} and y = {iy}, so OP^2 = {tidy(ix * ix + iy * iy)}.",
        "OP^2 is the sum of the squares, not the square of the sum.",
        "Squaring the sum of the coordinates adds a cross term that is not there.",
    )

    # ---- 9. circle through three points ---------------------------------- #
    a3, b3 = [(6, 8), (10, 24)][o]
    diam = _sq(a3 * a3 + b3 * b3)
    b.mcq(
        f"A round table top is to be cut so that its rim passes through the origin of a workshop grid and "
        f"through the two points ({a3}, 0) and (0, {b3}) in centimetres. The carpenter needs the rim's "
        f"diameter. What is the length of that diameter?",
        diam,
        pick(diam, Fraction(a3 + b3, 1), Fraction(a3 * b3, 1), 2 * diam, Fraction(diam, 2)),
        "The origin and the two axis points form a right triangle, so the hypotenuse is the diameter.",
        f"The hypotenuse of the right triangle with legs {a3} and {b3} is {diam}, which is the diameter of "
        f"the circle through all three points.",
        "Thales: the right angle at the origin puts the hypotenuse on the circle as a diameter.",
        "The radius is half of this, and the question asks for the diameter.",
        unit="cm",
    )

    # ---- 10. centre of a circle ----------------------------------------- #
    ch, ck, cr2 = [(4, 6, 5), (7, 9, 8)][o]
    cconst = ch * ch + ck * ck - cr2 * cr2
    b.mcq(
        f"A fountain's rim follows the circle x^2 + y^2 - {2 * ch}x - {2 * ck}y + {cconst} = 0 on a park "
        f"plan drawn in metres. A lawn is to be laid symmetrically about the fountain, so the landscaper "
        f"needs its centre. What is the sum of the coordinates of that centre?",
        ch + ck,
        pick(ch + ck, Fraction(ch + ck, 2), 2 * (ch + ck), cconst, ch, ck),
        "The centre is at (g, f) where the equation is x^2 + y^2 - 2gx - 2fy + c = 0.",
        f"The centre is ({ch}, {ck}), whose coordinates sum to {ch + ck}.",
        "The coefficients in the equation are twice the centre's coordinates.",
        "Halving the already-halved values gives a quarter of the true centre.",
    )

    # ---- 11. area of a triangle from its vertices ----------------------- #
    vx, vy = [(0, 18, 6), (0, 20, 8)][o], [(0, 0, 12), (0, 0, 15)][o]
    det = abs(vx[0] * (vy[1] - vy[2]) + vx[1] * (vy[2] - vy[0]) + vx[2] * (vy[0] - vy[1]))
    area = Fraction(det, 2)
    b.mcq(
        f"A triangular garden has its three corners marked on a plan at ({vx[0]}, {vy[0]}), "
        f"({vx[1]}, {vy[1]}) and ({vx[2]}, {vy[2]}), with the grid in metres. Grass seed is ordered per "
        f"square metre, so the landscaper must state the exact area. What is the area of the garden?",
        area,
        pick(area, det, Fraction(vy[2] * vx[1], 2), vx[1] + vy[2], vx[1] * vy[2], Fraction(vx[1] * vy[2], 4)),
        "The shoelace formula gives twice the area as a determinant, so halve it at the end.",
        f"The determinant is {det}, so the area is {tidy(area)}.",
        "With one vertex at the origin the formula reduces to half the cross product.",
        "Forgetting the half doubles the area.",
        unit="m^2",
    )

    # ---- 12. perpendicular distance from a point ------------------------ #
    pa_, pb_, pc_, qx, qy = [(3, 4, 20, 0, 0), (5, 12, 39, -2, 3)][o]
    num = abs(pa_ * qx + pb_ * qy - pc_)
    den2 = _sq(pa_ * pa_ + pb_ * pb_)
    perp = Fraction(num, den2)
    b.mcq(
        f"A straight highway runs along {pa_}x + {pb_}y = {pc_} on a land survey, with the axes in "
        f"kilometres. A lamp post stands at ({qx}, {qy}) and a rule forbids building within a fixed "
        f"distance of the road. What is the perpendicular distance from the lamp post to the highway?",
        perp,
        pick(perp, num, pa_ + pb_, Fraction(pc_, pa_ + pb_), den2, pc_ + 1),
        "The distance is the value of the line at the point, over the root of the squared coefficients.",
        f"|{pa_}({qx}) + {pb_}({qy}) - {pc_}| / sqrt({pa_}^2 + {pb_}^2) = {tidy(perp)}.",
        "Substitute the point into the left side, then divide by the normal length.",
        "Reporting the numerator alone measures the line's value at the point, not the distance.",
    )

    # ---- 13. reflection of a point -------------------------------------- #
    rx, ry = [(2, 5), (3, 7)][o]
    b.mcq(
        f"A dancer stands at the point ({rx}, {ry}) on a mirrored rehearsal floor laid out on a coordinate "
        f"grid. The lighting engineer marks where the reflection in the x-axis will appear. What is the "
        f"sum of the coordinates of that reflected point?",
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
        f"A power cable is to be laid from the point ({pt_x}, {pt_y}) so that it runs parallel to an "
        f"existing line y = {pm}x + {pc}. The crew needs to know where the new cable will cross the "
        f"y-axis. What is that y-intercept?",
        pt_y - pm * pt_x,
        pick(pt_y - pm * pt_x, pt_y + pm * pt_x, pc, pm * pt_x - pt_y, pt_x, pt_y),
        "A parallel line has the same slope; only the intercept changes.",
        f"{pt_y} = ({pm})({pt_x}) + c, so c = {pt_y - pm * pt_x}.",
        "Substitute the point into y = mx + c with the known slope.",
        "Keeping the original intercept puts the cable through a different point.",
    )

    # ---- 15. perpendicular through a point ------------------------------ #
    pm2 = [2, 5][o]
    pt2x, pt2y = [(4, 1), (10, 3)][o]
    b.mcq(
        f"A side path branches off from the point ({pt2x}, {pt2y}) at right angles to a main drive whose "
        f"line is y = {pm2}x. A groundsman has to set the side path's gradient on his instruments. What "
        f"slope should he set?",
        -Fraction(1, pm2),
        pick(-Fraction(1, pm2), Fraction(1, pm2), -pm2, pm2, pm2 * 2, -pm2 * 2),
        "Perpendicular slopes multiply to -1.",
        f"The required slope is the negative reciprocal of {pm2}, i.e. -1/{pm2}.",
        "Change the sign as well as inverting.",
        "Keeping the sign gives a parallel path, not a perpendicular one.",
    )

    # ---- 16. centroid ---------------------------------------------------- #
    gx = [(0, 6, 9), (2, 5, 11)][o]
    gy = [(0, 3, 12), (4, 10, 7)][o]
    b.mcq(
        f"Three posts at ({gx[0]}, {gy[0]}), ({gx[1]}, {gy[1]}) and ({gx[2]}, {gy[2]}) hold up a "
        f"triangular canopy, which is balanced at the centroid of the three posts. The rigger must fix "
        f"the cable at that point. What is the sum of the centroid's coordinates?",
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
        f"A drone hovers at the point ({ax2}, {ay2}) on a survey grid measured in metres. A boundary wall "
        f"runs exactly along the x-axis and the drone must keep a quoted clearance. What is the drone's "
        f"distance from that wall?",
        abs(ay2),
        pick(abs(ay2), abs(ax2), abs(ax2 + ay2), ax2 + ay2, ay2 * 2, abs(ax2 - ay2)),
        "The distance to the x-axis is the absolute value of the y-coordinate.",
        f"The y-coordinate is {ay2}, so the distance is {abs(ay2)}.",
        "The x-coordinate gives the distance to the y-axis.",
        "The distance to the origin needs both coordinates.",
        unit="m",
    )

    # ---- 18. line parallel to an axis ------------------------------------ #
    if paper == 1:
        b.mcq(
            "A conveyor belt passes through the point (4, -3) on a packing hall grid and runs exactly "
            "parallel to the x-axis. The maintenance sheet must state its line. Which equation describes "
            "the belt?",
            "y = -3",
            ["x = 4", "y = 4", "x = -3"],
            "A line parallel to the x-axis has a constant y, equal to the point's y-coordinate.",
            "Every point on the belt shares the same y-value, which is -3, so the line is y = -3.",
            "Horizontal lines fix y; vertical lines fix x.",
            "x = 4 is the vertical line through the same point, at right angles to the belt.",
        )
    else:
        b.mcq(
            "A lift shaft runs through the point (-2, 5) on a building grid and stands exactly "
            "perpendicular to the x-axis. The drawing must state its line. Which equation describes the "
            "shaft?",
            "x = -2",
            ["y = 5", "x = 5", "y = -2"],
            "A line perpendicular to the x-axis is vertical, so every point on it shares the same x.",
            "The x-coordinate is -2 at every point, so the line is x = -2.",
            "Vertical lines fix x, horizontal ones fix y.",
            "y = 5 is the line through the same point parallel to the x-axis.",
        )

    # ---- 19. midpoint of the hypotenuse ---------------------------------- #
    h1, h2 = [((3, 0), (0, 4)), ((5, 0), (0, 12))][o]
    hyp_len = _sq((h1[0] - h2[0]) ** 2 + (h1[1] - h2[1]) ** 2)
    assert h1[0] * h2[0] == 0 and h1[1] * h2[1] == 0, "legs must lie on the axes"
    b.mcq(
        f"A triangular sail has corners at the origin, ({h1[0]}, {h1[1]}) and ({h2[0]}, {h2[1]}), with the "
        f"right angle at the origin. A reinforcing thread runs from the corner at the origin to the "
        f"midpoint of the opposite edge. How long is that thread?",
        Fraction(hyp_len, 2),
        pick(Fraction(hyp_len, 2), hyp_len, h1[0] + h1[1], h1[0] + h2[1], Fraction(hyp_len, 4), hyp_len * 2),
        "The midpoint of the hypotenuse is equidistant from all three vertices of a right triangle.",
        f"The opposite edge is {tidy(hyp_len)} long, so the thread is half of it: {tidy(Fraction(hyp_len, 2))}.",
        "Half the hypotenuse is the radius of the circumcircle.",
        "The full hypotenuse is the diameter, twice what is asked.",
    )

    # ---- 20. slope of an axis-parallel line ------------------------------ #
    x1, y1v, x2v = [(5, 2, 5), (7, 3, 7)][o]
    b.mcq(
        f"Two guide rails of a lifting frame pass through the points ({x1}, {y1v}) and ({x2v}, {y1v + 6}) "
        f"on a workshop grid. An apprentice has to record the slope of the line through them on the "
        f"inspection sheet. What is that slope?",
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
        f"Two towns sit at ({b1x}, {b1y}) and ({b2x}, {b2y}) on a regional map, and a new road is to be "
        f"the perpendicular bisector of the segment joining them, so that both towns stay equally far "
        f"from it. What slope must the new road be given?",
        -Fraction(b2x - b1x, b2y - b1y),
        pick(-Fraction(b2x - b1x, b2y - b1y), Fraction(b2y - b1y, b2x - b1x), -Fraction(b2y - b1y, b2x - b1x),
             Fraction(b2x - b1x, b2y - b1y), b2x - b1x, b2y - b1y),
        "The perpendicular bisector runs at right angles to the segment, through its midpoint.",
        f"The segment's slope is {Fraction(b2y - b1y, b2x - b1x)}, so the road's slope is "
        f"{tidy(-Fraction(b2x - b1x, b2y - b1y))}.",
        "Take the negative reciprocal of the segment's slope.",
        "Keeping the sign gives the slope of a road parallel to the segment.",
    )

    # ---- 22. circle through the origin ----------------------------------- #
    cgx, cgy = [(6, 8), (9, 12)][o]
    rad = _sq(cgx * cgx + cgy * cgy)
    b.mcq(
        f"A circular pond has its centre at ({cgx}, {cgy}) on a garden plan, and its rim passes exactly "
        f"through the origin where the path begins. A rope is to run from the centre to the rim. What "
        f"length must the rope be?",
        rad,
        pick(rad, cgx + cgy, Fraction(cgx + cgy, 2), rad * 2, cgx, cgy),
        "The radius is the distance from the centre to any point on the circle, here the origin.",
        f"sqrt({cgx}^2 + {cgy}^2) = {rad}.",
        "The distance formula with one point at the origin is just the root of the sum of squares.",
        "Adding the coordinates is a different, longer quantity.",
        unit="m",
    )

    # ---- 23. tangency condition ------------------------------------------ #
    # The distance from the origin to 4x + 3y = c is |c|/5, so grazing a circle
    # of radius r needs c = 5r exactly - no surd in the printed answer.
    tr, trsq = [(5, 25), (10, 100)][o]
    b.mcq(
        f"A laser beam travels along the line 4x + 3y = c across a workshop floor. It must just graze a "
        f"circular mirror whose rim is x^2 + y^2 = {trsq}. The engineer needs the positive value of c that "
        f"puts the beam exactly on the rim. What is that value?",
        5 * tr,
        pick(5 * tr, tr, trsq, 2 * tr, 4 * tr, 5 * tr + 5),
        "Tangency means the perpendicular distance from the centre to the line equals the radius.",
        f"The radius is {tr} and the distance from the origin to 4x + 3y = c is |c|/sqrt(16 + 9) = |c|/5, "
        f"so |c| = 5 times {tr} = {5 * tr}.",
        "Divide the constant by the normal's length to read the distance off.",
        f"{tr} is the radius, which the constant equals only if the normal were already a unit vector.",
    )

    # ---- 24. quadrant of a point ----------------------------------------- #
    qx2, qy2 = [(3, -5), (-7, 4)][o]
    quad = "IV" if qx2 > 0 and qy2 < 0 else "II"
    b.mcq(
        f"A courier's delivery point sits at ({qx2}, {qy2}) on a city grid divided into the four usual "
        f"quadrants. The dispatch note has to record which quadrant the drop is in. Which quadrant is it?",
        quad,
        [q for q in ("I", "II", "III", "IV") if q != quad],
        "The signs of the two coordinates identify the quadrant.",
        f"x = {qx2} and y = {qy2}, so the point lies in quadrant {quad}.",
        "Quadrant I is all positive, II has x negative, III both negative, IV has y negative.",
        "The quadrants run anticlockwise starting from the top right, which is the usual slip.",
    )

    # ---- 25. parallel or perpendicular ----------------------------------- #
    m1_, m2_ = [(2, Fraction(-1, 2)), (3, 2)][o]
    if m1_ == m2_:
        rel = "parallel"
    elif m1_ * m2_ == -1:
        rel = "perpendicular"
    else:
        rel = "neither parallel nor perpendicular"
    assert rel == ("perpendicular" if o == 0 else "neither parallel nor perpendicular"), rel
    b.mcq(
        f"Two rails in a machine frame follow the lines y = {_slope_str(m1_)}x + 3 and "
        f"y = {_slope_str(m2_)}x - 5. Before the frame is bolted down, the fitter must record the relation "
        f"between them. The two rails are",
        rel,
        [r for r in ("parallel", "perpendicular", "the same line",
                     "neither parallel nor perpendicular") if r != rel],
        "Equal slopes mean parallel; slopes multiplying to -1 mean perpendicular.",
        f"The slopes are {m1_} and {m2_}, whose product is {m1_ * m2_}.",
        "Multiply the slopes: -1 means perpendicular, equal slopes mean parallel.",
        "Same intercepts would make them the same line, which is not the case here.",
    )

    # ---- short answers ---------------------------------------------------- #
    d1, d2 = [((0, 0), (7, 24)), ((0, 0), (20, 21))][o]
    hop = _sq((d2[0] - d1[0]) ** 2 + (d2[1] - d1[1]) ** 2)
    b.sa(
        f"A survey drone lifts from the origin of a grid and flies in a straight line to the point "
        f"({d2[0]}, {d2[1]}) measured in metres. The flight log records the distance covered. What is that "
        f"distance, in metres?",
        f"{hop}",
        "The distance from the origin is the root of the sum of the squared coordinates.",
        f"sqrt({d2[0]}^2 + {d2[1]}^2) = {hop}.",
        "Recognising a Pythagorean triple saves the square root.",
        "Using one coordinate gives the distance to an axis, not to the origin.",
    )

    # Each short answer varies with the paper, so the two papers never share a stem.
    pipe = [(5, 3, 2), (9, -3, 4)][o]
    px2, py2, ps = pipe
    p_ans = Fraction(px2) - Fraction(py2, ps)
    b.sa(
        f"A straight pipeline passes through the point ({px2}, {py2}) on a site plan and has slope {ps}. The "
        f"crew must know where it will cross the x-axis so that the trench can be marked. At what value of x "
        f"does the pipeline cross the x-axis?",
        f"{float(p_ans):g}",
        "Put y = 0 in y - y0 = s(x - x0) and solve for x.",
        f"0 - {py2} = {ps}(x - {px2}) gives x = {px2} - {py2}/{ps} = {p_ans}.",
        "Set y = 0 immediately; the intercept form does the rest.",
        "Setting x = 0 instead finds the y-intercept, which is a different point.",
    )

    # The perpendicular foot varies: one paper lands on a whole-number point,
    # the other on a fraction, and the road differs, so the stems cannot match.
    mast = [(1, 1, 3, 4, 32), (2, 3, 1, 2, 12)][o]
    mx0, my0, ra, rb, rc = mast
    t = Fraction(rc - ra * mx0 - rb * my0, ra * ra + rb * rb)
    foot_sum = (mx0 + t * ra) + (my0 + t * rb)
    b.sa(
        f"A cable must be laid from a mast at ({mx0}, {my0}) to the nearest point on a straight road whose "
        f"line is {ra}x + {rb}y = {rc}. The junction has to be ordered by coordinate. Give the sum of the "
        f"coordinates of that nearest point on the road.",
        f"{float(foot_sum):g}",
        "The nearest point is the foot of the perpendicular; move from the mast along the line's normal.",
        f"The offset is ({rc} - {ra}({mx0}) - {rb}({my0}))/({ra}^2 + {rb}^2) = {t}, so the foot is "
        f"({mx0} + {t}*{ra}, {my0} + {t}*{rb}) and the coordinates sum to {foot_sum}.",
        "The normal divided by its own squared length steps straight to the foot.",
        "Finding the midpoint of some segment instead of the perpendicular foot gives a point off the road.",
    )

    rope = [(3, 4, 12), (5, 12, 60)][o]
    ra2, rb2, rc2 = rope
    rope_len = (Fraction(rc2, ra2) ** 2 + Fraction(rc2, rb2) ** 2) ** Fraction(1, 2)
    b.sa(
        f"A rope is stretched between the two points where the line {ra2}x + {rb2}y = {rc2} cuts the "
        f"coordinate axes. Riggers need the rope's length before they cut it. How long is the rope?",
        f"{float(rope_len):g}",
        "Find both intercepts, then apply the distance formula between them.",
        f"The intercepts are ({Fraction(rc2, ra2)}, 0) and (0, {Fraction(rc2, rb2)}), and the distance "
        f"between them is {rope_len}.",
        "The intercepts of x/a + y/b = 1 are (a, 0) and (0, b); the segment is the hypotenuse.",
        "Adding the intercepts instead of using Pythagoras gives a value that is too long.",
    )

    # The ring's centre and radius are chosen first, and the constant term is
    # derived from them, so the printed equation and r^2 cannot disagree.
    ring_g, ring_f, ring_r2 = [(3, 4, 64), (2, 3, 25)][o]
    ring_c = ring_g * ring_g + ring_f * ring_f - ring_r2
    b.sa(
        f"A circular ring's outline follows x^2 + y^2 - {2 * ring_g}x - {2 * ring_f}y "
        f"{_signed(ring_c)} = 0 on a workshop drawing. The machinist needs the square of the ring's radius. "
        f"Give r^2.",
        f"{ring_r2}",
        "Complete both squares; the constant left on the right is r^2.",
        f"r^2 = {ring_g}^2 + {ring_f}^2 - ({ring_c}) = {ring_r2}.",
        "No square root is needed, because the question asks for the square.",
        "Reading the constant term as r^2 ignores that the centre is not at the origin.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)

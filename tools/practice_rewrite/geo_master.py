"""Geometry Master Mocks 01 and 02 - the cumulative revision papers.

These two are the geometry equivalents of the Algebra Master Mock: a paper a
candidate works after finishing the eight topic sets, mixing every area of the
section at exam pace, with 20 MCQ followed by 10 short answers.

They replace pairs that were not cumulative revision at all. The twelve testable
questions were drawn verbatim from the topic sets - "find the chord length" from
the circle paper, "find the y-intercept" from the coordinate paper, the annulus
from 2D mensuration, the cone volume from 3D - so a candidate who had done the
topic sets recognised most of the paper on sight. Two items were worse than
duplicates: "PA = 48, find PB" tests nothing but the theorem's name, and "each
exterior angle is 360/18 degrees, how many sides?" carries its own answer.

What is kept is the *shape* of a master mock: one or two questions from each of
the eight topics, at the difficulty the real paper uses, with distractors drawn
from the errors that topic is known for. What is new is that the questions are
recombinations rather than copies, and that every paper mixes its topics in a
different order so neither is a memory test on the other.
"""
from __future__ import annotations

from fractions import Fraction

from kit import Builder, pick, tidy

# 20 multiple choice, 10 short answer: the master mock splits two thirds / one
# third, unlike the topic mocks at 25 / 5.
EXPECT = (30, 10)
PAPERS = 2

PI = Fraction(22, 7)
SQ3 = 3 ** 0.5


def _sq(v):
    v = Fraction(v)
    if v < 0:
        return None
    if v.denominator == 1:
        n = int(v)
        r = int(n ** 0.5)
        return r if r * r == n else n ** 0.5
    return float(v) ** 0.5


def _heron(a, b, c):
    s = Fraction(a + b + c, 2)
    return _sq(s * (s - a) * (s - b) * (s - c))


def build(paper: int):
    prefix = f"geo-master{paper}"
    b = Builder(prefix, "Geometry — Master Mock", seed=8400 + paper, sa_style="s")
    o = paper - 1

    # ======================= MCQ SECTION (20) ============================ #

    # ---- 1. polygon angle sum -------------------------------------------- #
    n1 = [12, 15][o]
    b.mcq(
        f"The interior angles of a convex polygon add up to {180 * (n1 - 2)} degrees. How many sides does it "
        f"have?",
        n1,
        pick(n1, n1 - 2, n1 + 2, Fraction(180 * (n1 - 2), 360), 360, 180),
        "The angle sum of an n-gon is (n - 2) times 180.",
        f"(n - 2) x 180 = {180 * (n1 - 2)}, so n - 2 = {n1 - 2} and n = {n1}.",
        "Divide by 180 first, then add two.",
        "The quotient before adding two is the number of triangles, not the number of sides.",
    )

    # ---- 2. cyclic quadrilateral ----------------------------------------- #
    ca = [105, 125][o]
    b.mcq(
        f"ABCD is a cyclic quadrilateral. Angle A is {ca} degrees and angle C is 2x degrees. Find x.",
        Fraction(180 - ca, 2),
        pick(Fraction(180 - ca, 2), 180 - ca, Fraction(360 - ca, 2), Fraction(ca, 2), ca, 180),
        "Opposite angles of a cyclic quadrilateral sum to 180 degrees.",
        f"{ca} + 2x = 180, so 2x = {180 - ca} and x = {Fraction(180 - ca, 2)}.",
        "The supplement of A gives 2x directly, so halve at the end.",
        "Using 360 for a pair of opposite angles is wrong; that is the total for all four.",
    )

    # ---- 3. triangle area, Heron ----------------------------------------- #
    tri = [(13, 14, 15), (10, 17, 21)][o]
    area3 = _heron(*tri)
    b.mcq(
        f"A triangle has sides {tri[0]} cm, {tri[1]} cm and {tri[2]} cm. Find its area.",
        area3,
        pick(area3, area3 * 2, Fraction(tri[0] * tri[1], 2), tri[0] + tri[1] + tri[2], tri[2],
             Fraction(area3, 2)),
        "Use Heron's formula with the semi-perimeter.",
        f"s = {Fraction(sum(tri), 2)}, and the root of s(s-a)(s-b)(s-c) is {area3}.",
        "Look for a perfect square under the root before expanding.",
        "Using half the product of two sides needs the included angle, which is not given.",
        unit=" cm²",
    )

    # ---- 4. inradius ------------------------------------------------------ #
    tri4 = [(6, 8, 10), (9, 12, 15)][o]
    area4 = _heron(*tri4)
    r4 = Fraction(2 * Fraction(area4), sum(tri4))
    b.mcq(
        f"A right triangle has legs {tri4[0]} cm and {tri4[1]} cm and hypotenuse {tri4[2]} cm. Find the "
        f"radius of its incircle.",
        tidy(r4),
        pick(tidy(r4), tidy(r4 * 2), Fraction(tri4[2], 2), Fraction(tri4[0] + tri4[1], 2),
             tri4[0], tri4[1]),
        "For a right triangle the inradius is half the sum of the legs minus the hypotenuse.",
        f"({tri4[0]} + {tri4[1]} - {tri4[2]})/2 = {tidy(r4)} cm.",
        "Area over the semi-perimeter gives the same number, and the area is half the product of the legs.",
        "Twice the inradius is the diameter, which no side of this triangle equals.",
        unit=" cm",
    )

    # ---- 5. circle: chord from distance ---------------------------------- #
    c5r, c5d = [(17, 8), (25, 7)][o]
    chord5 = 2 * _sq(c5r * c5r - c5d * c5d)
    b.mcq(
        f"A chord of a circle of radius {c5r} cm is {c5d} cm from the centre. Find the length of the chord.",
        chord5,
        pick(chord5, Fraction(chord5, 2), c5r + c5d, _sq(c5r * c5r - c5d * c5d), c5r, c5d),
        "The perpendicular from the centre bisects the chord, so half the chord is a leg of a right triangle.",
        f"Half the chord is {tidy(Fraction(chord5, 2))}, so the chord is {chord5} cm.",
        "Double the half-chord at the end.",
        "Reporting the half-chord answers half the question.",
        unit=" cm",
    )

    # ---- 6. two circles, tangents ---------------------------------------- #
    # Non-intersecting here, so all four common tangents exist - the case the
    # overlapping-circles version in the topic set does not cover.
    r6a, r6b, d6 = [(9, 3, 20), (12, 5, 25)][o]
    assert d6 > r6a + r6b, "circles must be clear of each other"
    b.mcq(
        f"Two circles have radii {r6a} cm and {r6b} cm and their centres are {d6} cm apart. How many common "
        f"tangents do they have?",
        4,
        pick(4, 3, 2, 1, 0, 5),
        "Disjoint circles have two direct tangents and two transverse ones.",
        f"The centres are {d6} cm apart, more than the {r6a + r6b} cm the radii add to, so the circles do not "
        f"touch and all four tangents exist.",
        "Two plus two: direct pair and transverse pair.",
        "Three would be right only if the circles touched externally.",
    )

    # ---- 7. coordinate: section formula ---------------------------------- #
    m7, n7 = [(1, 3), (3, 1)][o]
    ax, ay, bx, by = [(2, 3, 10, 19), (4, 1, 16, 13)][o]
    sx = Fraction(m7 * bx + n7 * ax, m7 + n7)
    sy = Fraction(m7 * by + n7 * ay, m7 + n7)
    b.mcq(
        f"The point P divides the segment from A({ax}, {ay}) to B({bx}, {by}) in the ratio {m7} : {n7} from A. "
        f"Find the sum of P's coordinates.",
        sx + sy,
        pick(sx + sy, Fraction(ax + bx + ay + by, 2), sx, sy, Fraction(m7 * ax + n7 * bx, m7 + n7) + sy,
             ax + ay),
        "The section formula weights each endpoint by the opposite part of the ratio.",
        f"P = ({tidy(sx)}, {tidy(sy)}), so the coordinates sum to {tidy(sx + sy)}.",
        "The weights cross: the part nearer B multiplies A's coordinates.",
        "The midpoint is the answer only when the ratio is 1 : 1.",
    )

    # ---- 8. coordinate: line equation ------------------------------------ #
    s8, c8 = [(3, 0), (-2, 5)][o]
    px8, py8 = [(4, 1), (3, 2)][o]
    b.mcq(
        f"A line with slope {s8} passes through ({px8}, {py8}). What is its x-intercept?",
        tidy(Fraction(-py8, s8) + px8),
        pick(tidy(Fraction(-py8, s8) + px8), py8 - s8 * px8, tidy(Fraction(py8, s8)), px8,
             py8, -px8),
        "Put y = 0 in y = mx + c and solve for x, or use the point directly.",
        f"0 = {s8}x + c with c = {py8 - s8 * px8}, so x = {tidy(Fraction(-py8, s8) + px8)}.",
        "The x-intercept is where the line crosses the axis, not where it crosses the y-axis.",
        "Reporting the y-intercept answers a different question.",
    )

    # ---- 9. coordinate: circle ------------------------------------------- #
    g9, f9, cc9 = [(4, 3, 9), (8, 6, 0)][o]
    rad9 = _sq(g9 * g9 + f9 * f9 - cc9)
    b.mcq(
        f"The circle x^2 + y^2 - {2 * g9}x - {2 * f9}y{'' if cc9 == 0 else ' + ' + str(cc9)} = 0 has radius",
        rad9,
        pick(rad9, g9 + f9 - cc9, _sq(g9 * g9 + f9 * f9 + cc9), Fraction(g9 + f9, 2), cc9, g9 + f9),
        "Complete both squares; the right-hand side is the square of the radius.",
        f"(x - {g9})^2 + (y - {f9})^2 = {g9 * g9 + f9 * f9 - cc9}, so the radius is {rad9}.",
        "Halve the x and y coefficients to find the centre first.",
        "Adding the constant instead of subtracting gives the wrong square.",
    )

    # ---- 10. mensuration 2D: annulus ------------------------------------- #
    ro10, ri10 = [(16, 9), (20, 13)][o]
    b.mcq(
        f"An annulus has outer radius {ro10} cm and inner radius {ri10} cm. Using pi = 22/7, find its area.",
        PI * (ro10 * ro10 - ri10 * ri10),
        pick(PI * (ro10 * ro10 - ri10 * ri10), PI * (ro10 * ro10 + ri10 * ri10), PI * ro10 * ro10,
             PI * (ro10 - ri10) ** 2, PI * ri10 * ri10, 2 * PI * ro10),
        "Subtract the inner disc from the outer.",
        f"22/7 x ({ro10}^2 - {ri10}^2) = {tidy(PI * (ro10 * ro10 - ri10 * ri10))} cm².",
        "Factor the difference of squares before multiplying by pi.",
        "Adding the squares counts the inner disc twice.",
        unit=" cm²",
    )

    # ---- 11. mensuration 2D: sector from arc length ---------------------- #
    r11, arc11 = [(21, 33), (28, 44)][o]
    theta11 = Fraction(arc11, r11)
    area11 = Fraction(1, 2) * r11 * arc11
    b.mcq(
        f"A sector of a circle of radius {r11} cm has arc length {arc11} cm. Using pi = 22/7, find its area.",
        area11,
        pick(area11, Fraction(arc11, r11), r11 * arc11, Fraction(arc11 * arc11, r11), r11, arc11),
        "The sector's area is half the radius times the arc length.",
        f"({r11} x {arc11})/2 = {area11} cm².",
        "Arc length times radius over two, which is the same as the angle fraction times the circle.",
        "Forgetting the half doubles the area.",
        unit=" cm²",
    )

    # ---- 12. mensuration 3D: cone total surface -------------------------- #
    r12, h12 = [(7, 24), (14, 48)][o]
    slant12 = _sq(r12 * r12 + h12 * h12)
    b.mcq(
        f"A cone has base radius {r12} cm and height {h12} cm. Using pi = 22/7, find its total surface area.",
        PI * r12 * (slant12 + r12),
        pick(PI * r12 * (slant12 + r12), PI * r12 * slant12, PI * r12 * r12,
             PI * r12 * (slant12 + 2 * r12), PI * slant12 * slant12, PI * r12 * r12 * 2),
        "Total surface is the curved area plus the base: pi r l plus pi r squared.",
        f"The slant is {slant12}, so 22/7 x {r12} x ({slant12} + {r12}) = {tidy(PI * r12 * (slant12 + r12))} cm².",
        "Factor out pi r and add the slant to the radius.",
        "The curved area alone leaves the base unpainted.",
        unit=" cm²",
    )

    # ---- 13. mensuration 3D: sphere into a cylinder ---------------------- #
    rs13 = [6, 9][o]
    rc13 = [3, 2][o]
    v_sph = Fraction(4 * PI * rs13 ** 3, 3)
    h13 = v_sph / (PI * rc13 * rc13)
    b.mcq(
        f"A solid sphere of radius {rs13} cm is melted and recast into a cylinder of radius {rc13} cm. Using "
        f"pi = 22/7, find the height of the cylinder.",
        h13,
        pick(h13, Fraction(4 * rs13, 3), rs13, Fraction(2 * rs13, 3), Fraction(4 * rs13, 9),
             2 * rs13),
        "Volume is conserved; the pi cancels between the sphere and the cylinder.",
        f"Sphere = {tidy(v_sph)} cm³, and dividing by the base area pi x {rc13}^2 gives {tidy(h13)} cm.",
        "Write the two volumes, cancel pi, then divide.",
        "The radius of the sphere is not the height of the cylinder.",
        unit=" cm",
    )

    # ---- 14. mensuration 3D: cuboid in ratio ----------------------------- #
    ratio = [(2, 3, 6), (1, 2, 3)][o]
    k14 = [(2,), (3,)][o][0]
    b.mcq(
        f"The dimensions of a cuboid are in the ratio {ratio[0]} : {ratio[1]} : {ratio[2]} and its volume is "
        f"{ratio[0] * k14 * ratio[1] * k14 * ratio[2] * k14} cm^3. Find its total surface area.",
        2 * k14 * k14 * (ratio[0] * ratio[1] + ratio[1] * ratio[2] + ratio[0] * ratio[2]),
        pick(2 * k14 * k14 * (ratio[0] * ratio[1] + ratio[1] * ratio[2] + ratio[0] * ratio[2]),
             k14 * k14 * (ratio[0] * ratio[1] + ratio[1] * ratio[2] + ratio[0] * ratio[2]),
             ratio[0] * k14 * ratio[1] * k14 * ratio[2] * k14, 6 * k14 * k14 * ratio[0] * ratio[1],
             ratio[0] * ratio[1] * ratio[2], k14),
        "The volume fixes the scale factor: it is the cube root of volume over the product of the ratio terms.",
        f"Volume = {ratio[0] * ratio[1] * ratio[2]}k^3, so k = {k14} and the sides are "
        f"{ratio[0] * k14}, {ratio[1] * k14} and {ratio[2] * k14}.",
        "Get k first, then apply the surface formula to the real dimensions.",
        "Using the ratio numbers as the dimensions ignores k.",
        unit=" cm²",
    )

    # ---- 15. trigonometry: elevation, 30 degrees -------------------------- #
    d15 = [60, 45][o]
    b.mcq(
        f"From a point {d15} m from the foot of a tower on level ground, the angle of elevation of the top is "
        f"30 degrees. The height of the tower is k times the square root of 3. Find k.",
        Fraction(d15, 3),
        pick(Fraction(d15, 3), d15, Fraction(d15, 2), 3 * d15, Fraction(d15, 4), 2 * d15),
        "The height is the distance times tan 30, which is the distance over the root of three.",
        f"h = {d15}/sqrt 3 = {Fraction(d15, 3)} sqrt 3.",
        "At 30 degrees the shadow is longer than the tower.",
        "Using the distance itself would be right only at 45 degrees.",
    )

    # ---- 16. trigonometry: walking towards the tower ---------------------- #
    # 60 degrees near and 30 degrees far, so the arithmetic is not the 45/30
    # pair the trigonometry set already owns: h(sqrt 3 - 1/sqrt 3) = gap.
    gap16 = [40, 80][o]
    b.mcq(
        f"The top of a tower is seen at 30 degrees from one point on level ground and at 60 degrees from a "
        f"point {gap16} m nearer to the tower. The height of the tower is k times the square root of 3. Find k.",
        Fraction(gap16, 2),
        pick(Fraction(gap16, 2), gap16, Fraction(gap16, 3), 2 * gap16, Fraction(gap16, 4), gap16 * 3),
        "The two distances are h/sqrt 3 and h sqrt 3, and the gap between them is the distance walked.",
        f"h sqrt 3 - h/sqrt 3 = {gap16}, so 2h = {gap16} sqrt 3 and h = {Fraction(gap16, 2)} sqrt 3.",
        "Rationalise: the difference of the two distances is 2h over the root of three.",
        "The gap is the difference of the two distances, not the height itself.",
    )

    # ---- 17. similar triangles ------------------------------------------- #
    ratio17 = [(3, 5), (2, 7)][o]
    b.mcq(
        f"Two similar triangles have corresponding sides in the ratio {ratio17[0]} : {ratio17[1]}. What is the "
        f"ratio of their areas?",
        f"{ratio17[0] ** 2} : {ratio17[1] ** 2}",
        [f"{ratio17[0]} : {ratio17[1]}", f"{ratio17[0] ** 3} : {ratio17[1] ** 3}",
         f"{ratio17[1] ** 2} : {ratio17[0] ** 2}"],
        "Areas of similar figures are in the ratio of the squares of corresponding lengths.",
        f"The square of {ratio17[0]} to the square of {ratio17[1]} is {ratio17[0] ** 2} : {ratio17[1] ** 2}.",
        "Square each side of the length ratio.",
        "The unsquared ratio is the perimeter ratio, not the area ratio.",
    )

    # ---- 18. triangle inequality ----------------------------------------- #
    sides18 = [(7, 9), (11, 14)][o]
    b.mcq(
        f"Two sides of a triangle measure {sides18[0]} cm and {sides18[1]} cm. What is the largest whole number "
        f"of centimetres the third side can have?",
        sides18[0] + sides18[1] - 1,
        pick(sides18[0] + sides18[1] - 1, sides18[0] + sides18[1], sides18[1] - sides18[0],
             sides18[0] + sides18[1] + 1, sides18[0], sides18[1]),
        "The third side is strictly less than the sum of the other two.",
        f"The bound is under {sides18[0] + sides18[1]}, so the largest whole number is "
        f"{sides18[0] + sides18[1] - 1}.",
        "Come down by one, since equality collapses the triangle.",
        "The difference of the sides is the lower bound, not the upper one.",
        unit=" cm",
    )

    # ---- 19. parallelogram area from a slant side ------------------------- #
    base19, side19, off19 = [(12, 5, 3), (16, 10, 6)][o]
    height19 = _sq(side19 * side19 - off19 * off19)
    b.mcq(
        f"A parallelogram has base {base19} cm and one slant side {side19} cm. The slant side leans so that its "
        f"horizontal offset is {off19} cm. Find the area of the parallelogram.",
        tidy(base19 * height19),
        pick(tidy(base19 * height19), base19 * side19, Fraction(base19 * side19, 2), base19 + side19,
             base19 * base19, off19),
        "The perpendicular height comes from Pythagoras on the slant side and its offset.",
        f"height = sqrt({side19}^2 - {off19}^2) = {tidy(height19)}, so the area is "
        f"{base19} x {tidy(height19)} = {tidy(base19 * height19)} cm².",
        "Only the vertical component of the slant side is the height.",
        "Multiplying by the slant side itself overstates the area.",
        unit=" cm²",
    )

    # ---- 20. regular hexagon area ----------------------------------------- #
    slen = [8, 10][o]
    k20 = Fraction(3 * slen * slen, 2)
    b.mcq(
        f"A regular hexagon has side {slen} cm. Its area is k times the square root of 3. Find k.",
        k20,
        pick(k20, Fraction(slen * slen, 2), 3 * slen * slen, Fraction(3 * slen, 2),
             slen * slen, Fraction(9 * slen * slen, 2)),
        "A regular hexagon is six equilateral triangles whose side is the hexagon's side.",
        f"Six triangles of area ({slen}^2/4) sqrt 3 make ({3 * slen * slen}/2) sqrt 3, so k = {k20}.",
        "Six times one equilateral triangle, each being (sqrt 3 / 4) times the square of the side.",
        "One triangle's coefficient answers a sixth of the hexagon.",
    )

    # ======================= SHORT ANSWER SECTION (10) ==================== #

    # ---- 1. count the diagonals ------------------------------------------ #
    # The reverse of "given the diagonals, find the sides", which the polygon
    # set already asks; asking the forward direction keeps the master fresh.
    n_dg = [14, 20][o]
    b.sa(
        f"Give the total number of diagonals of a polygon with {n_dg} sides.",
        f"{n_dg * (n_dg - 3) // 2}",
        "Each vertex joins every non-adjacent vertex, and each diagonal is counted from both ends.",
        f"{n_dg} x ({n_dg} - 3)/2 = {n_dg * (n_dg - 3) // 2} diagonals.",
        "Halve the product, since each diagonal has two endpoints.",
        "Forgetting the half counts every diagonal twice.",
    )

    # ---- 2. path area ---------------------------------------------------- #
    L2, B2, w2 = [(30, 18, 3), (40, 25, 5)][o]
    path2 = (L2 + 2 * w2) * (B2 + 2 * w2) - L2 * B2
    b.sa(
        f"A {w2} cm wide path surrounds a rectangle of {L2} cm by {B2} cm. Give the area of the path.",
        f"{path2}",
        "The outer rectangle grows by twice the width in each direction.",
        f"({L2} + {2 * w2})({B2} + {2 * w2}) - {L2} x {B2} = {path2} cm².",
        "Add the width twice before multiplying.",
        "Adding it once omits the four corner squares.",
    )

    # ---- 3. altitude to the hypotenuse ----------------------------------- #
    p3, q3 = [(9, 16), (16, 25)][o]
    b.sa(
        f"In a right triangle the altitude to the hypotenuse divides it into segments of {p3} cm and {q3} cm. "
        f"Give the altitude.",
        f"{int((p3 * q3) ** 0.5)}",
        "The altitude is the geometric mean of the two segments.",
        f"sqrt({p3} x {q3}) = {int((p3 * q3) ** 0.5)} cm.",
        "Geometric mean, not arithmetic mean.",
        "Averaging the segments makes the altitude too large.",
    )

    # ---- 4. cone volume -------------------------------------------------- #
    r4c, h4c = [(7, 24), (14, 9)][o]
    b.sa(
        f"A cone has radius {r4c} cm and height {h4c} cm. Using pi = 22/7, give its volume.",
        f"{tidy(PI * r4c * r4c * h4c / 3)}",
        "A cone is one third of the cylinder with the same base and height.",
        f"22/7 x {r4c}^2 x {h4c}/3 = {tidy(PI * r4c * r4c * h4c / 3)} cm³.",
        "One factor of three, applied once.",
        "Omitting the third triples the answer.",
    )

    # ---- 5. perpendicular distance --------------------------------------- #
    la5, lb5, lc5 = [(3, 4, 24), (5, 12, 52)][o]
    num5 = abs(lc5)
    den5 = _sq(la5 * la5 + lb5 * lb5)
    b.sa(
        f"Find the perpendicular distance from the origin to the line {la5}x + {lb5}y = {lc5}.",
        f"{tidy(Fraction(num5, den5))}",
        "The distance is the constant over the root of the squared coefficients.",
        f"{lc5}/sqrt({la5}^2 + {lb5}^2) = {tidy(Fraction(num5, den5))}.",
        "No substitution is needed at the origin; the numerator is just the constant.",
        "Dividing by the sum of the coefficients instead of their root of squares is wrong.",
    )

    # ---- 6. arc length ---------------------------------------------------- #
    r6a2, ang6 = [(35, 72), (42, 45)][o]
    b.sa(
        f"A circle of radius {r6a2} cm has an arc subtending {ang6} degrees at the centre. Using pi = 22/7, "
        f"give the arc length.",
        f"{tidy(2 * PI * r6a2 * Fraction(ang6, 360))}",
        "The arc is that fraction of the circumference.",
        f"({ang6}/360) x 2 x 22/7 x {r6a2} = {tidy(2 * PI * r6a2 * Fraction(ang6, 360))} cm.",
        "Scale 2 pi r, not the area.",
        "Scaling the area gives square centimetres for a length.",
    )

    # ---- 7. shadow -------------------------------------------------------- #
    sh7 = [36, 52][o]
    b.sa(
        f"A vertical tower casts a shadow {sh7} m long when the sun's elevation is 45 degrees. Give the height "
        f"of the tower.",
        f"{sh7}",
        "At 45 degrees the height equals the shadow.",
        f"h = {sh7} x tan 45 = {sh7} m.",
        "No arithmetic needed at 45 degrees.",
        "Doubling the shadow would need a tangent of two.",
    )

    # ---- 8. kite ---------------------------------------------------------- #
    k8, k8b = [(35, 42), (24, 40)][o]
    b.sa(
        f"A kite has perpendicular diagonals of length {k8} cm and {k8b} cm. Give its area.",
        f"{k8 * k8b // 2}",
        "Perpendicular diagonals give half their product as the area.",
        f"{k8} x {k8b}/2 = {k8 * k8b // 2} cm².",
        "The same formula as the rhombus, for the same reason.",
        "Multiplying without halving doubles the answer.",
    )

    # ---- 9. circumradius -------------------------------------------------- #
    tri9 = [(13, 14, 15), (10, 17, 21)][o]
    a9 = _heron(*tri9)
    b.sa(
        f"A triangle has sides {tri9[0]} cm, {tri9[1]} cm and {tri9[2]} cm. Give the radius of its "
        f"circumcircle.",
        f"{tidy(Fraction(tri9[0] * tri9[1] * tri9[2], 4) / Fraction(a9))}",
        "The circumradius is the product of the sides over four times the area.",
        f"The area is {a9}, so R = {tri9[0] * tri9[1] * tri9[2]}/(4 x {a9}) = "
        f"{tidy(Fraction(tri9[0] * tri9[1] * tri9[2], 4) / Fraction(a9))} cm.",
        "Get the area by Heron first; the rest is one division.",
        "Using twice the area rather than four times halves the radius.",
    )

    # ---- 10. tank volume in litres ---------------------------------------- #
    tl10, tw10, td10 = [(5, 4, 3), (8, 5, 2)][o]
    b.sa(
        f"A cuboidal tank measures {tl10} m by {tw10} m by {td10} m. Give its capacity in litres.",
        f"{tl10 * tw10 * td10 * 1000}",
        "One cubic metre holds 1000 litres.",
        f"{tl10} x {tw10} x {td10} = {tl10 * tw10 * td10} m³, which is {tl10 * tw10 * td10 * 1000} litres.",
        "Convert at the end, once the cubic metres are known.",
        "Reporting the cubic metres leaves the conversion undone.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)

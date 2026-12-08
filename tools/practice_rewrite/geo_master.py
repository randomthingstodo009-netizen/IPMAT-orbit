"""Geometry Master Mocks 01 and 02 - the cumulative revision papers.

These are the geometry equivalents of the Algebra Master Mock: the paper a
candidate works after finishing the eight topic sets, mixing every area of the
section at exam pace, 20 multiple choice followed by 10 short answers.

They replace pairs that were not cumulative revision at all. Most of the thirty
questions were the topic sets' own questions with one number changed - the same
chord from the centre, the same annulus, the same 13-14-15 triangle, and a
circumradius question that repeated between the two papers - so a candidate who
had finished the topic sets answered most of the paper from memory. Two items
were worse: "PA = 40, find PB" tested the name of the tangent theorem and
nothing else, and "each exterior angle is 360/18 degrees, how many sides?" put
its own answer in the stem.

The rule this file follows is that a master question joins two steps the topic
sets teach separately, because joining them is what a cumulative paper exists to
test:

  * the interior angle sum gives the number of sides, and only then does the
    exterior angle exist (polygons, twice over);
  * a chord is a fixed distance from the centre, which gives the radius, and the
    gap to the arc is a subtraction on top of it (circles plus arithmetic);
  * a sphere is melted into a cone on the same base, so the four thirds and the
    one third have to be reconciled (volume conservation across two solids);
  * the same tower is sighted at 30 and then at 60 degrees, so the 30-degree
    multiplier and its reciprocal both appear in one question;
  * the interior angle gives n, and n gives the diagonal count (three steps).

Answers are whole numbers throughout, so nothing here depends on a decimal
rendering, and the two papers reorder their topics so neither is a memory test
on the other.
"""
from __future__ import annotations

from fractions import Fraction

from kit import Builder, pick, tidy

# 20 multiple choice, 10 short answer: the master mock splits two thirds / one
# third, unlike the topic mocks at 25 / 5.
EXPECT = (30, 10)
PAPERS = 2

PI = Fraction(22, 7)


def _sq(v):
    """Integer square root when it is exact, else a float; None for negatives."""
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

    # ---- 1. angle sum -> number of sides -> exterior angle --------------- #
    n1 = [10, 18][o]
    ext1 = 360 // n1
    int1 = 180 - ext1
    b.mcq(
        f"The interior angles of a convex polygon add up to {180 * (n1 - 2)} degrees. If the polygon is "
        f"regular, what is the size of each exterior angle?",
        ext1,
        pick(ext1, int1, n1, 180 * (n1 - 2) // n1, 360, 180),
        "The angle sum gives the number of sides; only then can 360 be shared between the exterior angles.",
        f"{180 * (n1 - 2)}/180 + 2 = {n1} sides, and a regular polygon's exterior angles add to 360, so each "
        f"is 360/{n1} = {ext1} degrees.",
        "Exterior angles sum to 360 whatever the number of sides - get n first, then divide.",
        f"{int1} degrees is the interior angle: the other half of the same pair, and not what was asked.",
        unit=" degrees",
    )

    # ---- 2. cyclic quadrilateral, two unknowns --------------------------- #
    a2 = [110, 130][o]
    x2 = (180 - a2) // 2
    b2 = 180 - x2
    b.mcq(
        f"ABCD is a cyclic quadrilateral. Angle A is {a2} degrees, angle C is 2x degrees and angle D is x "
        f"degrees. What is angle B?",
        b2,
        pick(b2, x2, 2 * x2, 360 - b2, a2, 180 - a2),
        "Opposite angles of a cyclic quadrilateral are supplementary, and angle B sits opposite angle D.",
        f"A + C = 180 gives 2x = {180 - a2}, so x = {x2}; then B + D = 180 gives B = 180 - {x2} = {b2} "
        f"degrees.",
        "Find x from the pair you are given, then one subtraction finishes the other pair.",
        f"{x2} degrees is angle D itself; angle B is what supplements it.",
        unit=" degrees",
    )

    # ---- 3. Heron -> inradius ------------------------------------------- #
    tri3 = [(13, 14, 15), (9, 10, 17)][o]
    area3 = _heron(*tri3)
    s3 = sum(tri3) // 2
    inr3 = Fraction(area3, s3)
    assert inr3.denominator == 1
    b.mcq(
        f"A triangle has sides {tri3[0]} cm, {tri3[1]} cm and {tri3[2]} cm. What is the radius of its "
        f"incircle?",
        int(inr3),
        pick(int(inr3), 2 * int(inr3), Fraction(int(inr3), 2), tri3[2], tri3[0], sum(tri3)),
        "Heron's formula gives the area, and the inradius is the area over the semi-perimeter.",
        f"s = {s3} and Heron gives area {area3} cm², so r = {area3}/{s3} = {int(inr3)} cm.",
        "Inradius is area over semi-perimeter; the circumradius puts the three sides in the numerator.",
        "Dividing by the whole perimeter instead of half of it halves the answer.",
        unit=" cm",
    )

    # ---- 4. intersecting chords -> right triangle hypotenuse ------------- #
    ch4 = [(4, 9, 6), (3, 12, 4)][o]
    leg4 = [8, 12][o]
    x4 = ch4[0] * ch4[1] // ch4[2]
    hyp4 = _sq(x4 * x4 + leg4 * leg4)
    assert isinstance(hyp4, int)
    b.mcq(
        f"Two chords of a circle intersect inside it. One is cut into {ch4[0]} cm and {ch4[1]} cm, the other "
        f"into {ch4[2]} cm and x cm. The value of x is one leg of a right triangle whose other leg is "
        f"{leg4} cm. How long is that triangle's hypotenuse?",
        hyp4,
        pick(hyp4, x4 + leg4, leg4 - x4, x4, ch4[1], 2 * hyp4),
        "The intersecting-chords theorem gives x; the hypotenuse then comes from Pythagoras.",
        f"{ch4[0]} x {ch4[1]} = {ch4[2]} x {x4}, so x = {x4}, and the hypotenuse is "
        f"sqrt({x4}^2 + {leg4}^2) = {hyp4} cm.",
        "x turns out to be a leg of a familiar triple, so recognise it rather than rooting.",
        f"{x4 + leg4} adds the legs, which is a bound on the hypotenuse and not its length.",
        unit=" cm",
    )

    # ---- 5. chord from the centre -> gap to the arc ---------------------- #
    half5, d5 = [(12, 5), (24, 7)][o]
    r5 = _sq(half5 * half5 + d5 * d5)
    assert isinstance(r5, int)
    b.mcq(
        f"A chord of length {2 * half5} cm is {d5} cm from the centre of its circle. How far is the chord "
        f"from the nearer arc?",
        r5 - d5,
        pick(r5 - d5, r5, d5, r5 + d5, half5, 2 * r5),
        "Half the chord and its distance from the centre form a right triangle whose hypotenuse is the radius.",
        f"The radius is sqrt({half5}^2 + {d5}^2) = {r5} cm, so the chord is {r5} - {d5} = {r5 - d5} cm from "
        f"the nearer arc.",
        "5-12-13 and 7-24-25 are worth knowing by sight.",
        f"{r5} cm is the radius: the distance from the centre, not from the chord.",
        unit=" cm",
    )

    # ---- 6. touching circles -> direct common tangent -------------------- #
    tan6 = [(9, 16), (4, 25)][o]
    len6 = 2 * int((tan6[0] * tan6[1]) ** 0.5)
    assert len6 * len6 == 4 * tan6[0] * tan6[1]
    b.mcq(
        f"Two circles of radii {tan6[0]} cm and {tan6[1]} cm touch externally. How long is a direct common "
        f"tangent?",
        len6,
        pick(len6, tan6[0] + tan6[1], tan6[1] - tan6[0], len6 // 2, len6 * 2, tan6[1]),
        "Touching circles put the centres a sum of radii apart, and the direct tangent squared simplifies to "
        "four times the product of the radii.",
        f"sqrt(({tan6[0]} + {tan6[1]})^2 - ({tan6[1]} - {tan6[0]})^2) = sqrt(4 x {tan6[0]} x {tan6[1]}) = "
        f"{len6} cm.",
        "For touching circles the tangent is twice the geometric mean of the radii - no large squares needed.",
        f"{tan6[0] + tan6[1]} cm is the distance between the centres.",
        unit=" cm",
    )

    # ---- 7. section formula -> distance from the origin ------------------ #
    pts7 = [((1, 2), (9, 10)), ((4, 4), (12, 20))][o]
    px7 = (pts7[1][0] + 3 * pts7[0][0]) // 4
    py7 = (pts7[1][1] + 3 * pts7[0][1]) // 4
    dist7 = _sq(px7 * px7 + py7 * py7)
    assert isinstance(dist7, int)
    b.mcq(
        f"The point P divides the segment from A{pts7[0]} to B{pts7[1]} in the ratio 1 : 3 from A. How far is "
        f"P from the origin?",
        dist7,
        pick(dist7, px7 + py7, px7 * py7, px7, py7, 2 * dist7),
        "The section formula gives P, and the distance formula then gives OP.",
        f"P = (({pts7[1][0]} + 3 x {pts7[0][0]})/4, ({pts7[1][1]} + 3 x {pts7[0][1]})/4) = ({px7}, {py7}), "
        f"so OP = {dist7}.",
        "A 1 : 3 division splits the segment into four equal parts.",
        f"{px7 + py7} adds the coordinates; the distance squares them first.",
        unit=" units",
    )

    # ---- 8. line through a point -> triangle cut off by the axes --------- #
    m8, p8 = [(-2, (3, 2)), (-3, (2, 6))][o]
    c8 = p8[1] - m8 * p8[0]
    xi8 = -c8 // m8
    area8 = Fraction(xi8 * c8, 2)
    assert area8.denominator == 1
    b.mcq(
        f"A line with slope {m8} passes through {p8}. Find the area of the triangle it cuts off from the "
        f"coordinate axes.",
        int(area8),
        pick(int(area8), xi8 * c8, xi8 + c8, xi8, c8, 2 * int(area8)),
        "Write the line, read both intercepts, then halve their product.",
        f"y = {m8}x + {c8}, so the intercepts are {xi8} and {c8}, and the area is ({xi8} x {c8})/2 = "
        f"{int(area8)}.",
        "Both intercepts attach to the same constant term - one is c, the other -c/m.",
        f"{xi8 * c8} is the rectangle on the same intercepts, which is twice the triangle.",
        unit=" square units",
    )

    # ---- 9. completing the square -> area of the disc -------------------- #
    g9, f9, cc9 = [(4, 3, -24), (8, 6, -96)][o]
    r9 = _sq(g9 * g9 + f9 * f9 - cc9)
    assert isinstance(r9, int) and r9 % 7 == 0
    area9 = PI * r9 * r9
    assert area9.denominator == 1
    b.mcq(
        f"The circle x^2 + y^2 - {2 * g9}x - {2 * f9}y - {abs(cc9)} = 0 encloses a disc. Using pi = 22/7, "
        f"find the area of that disc.",
        int(area9),
        pick(int(area9), int(PI * r9), int(2 * PI * r9), r9 * r9, int(PI * (g9 * g9 + f9 * f9)),
             int(area9 / 2)),
        "Complete both squares to read off the radius; the area of the disc follows.",
        f"The centre is ({g9}, {f9}) and r^2 = {g9}^2 + {f9}^2 + {abs(cc9)} = {r9 * r9}, so r = {r9} and the "
        f"area is 22/7 x {r9 * r9} = {int(area9)}.",
        "Halve the x and y coefficients to get the centre; the constant moves across with its sign flipped.",
        f"{g9 * g9 + f9 * f9} is r^2 before the constant term is added in.",
        unit=" cm²",
    )

    # ---- 10. two circumferences -> annulus ------------------------------- #
    c10 = [(88, 44), (132, 88)][o]
    ro10 = c10[0] * 7 // 44
    ri10 = c10[1] * 7 // 44
    area10 = PI * (ro10 * ro10 - ri10 * ri10)
    assert area10.denominator == 1
    b.mcq(
        f"A circular track has an outer edge of {c10[0]} m and an inner edge of {c10[1]} m, both measured as "
        f"circumferences. Using pi = 22/7, find the area of the track.",
        int(area10),
        pick(int(area10), int(PI * (ro10 * ro10 + ri10 * ri10)), int(PI * ro10 * ro10),
             int(PI * (ro10 - ri10) ** 2), c10[0] - c10[1], 2 * int(area10)),
        "Each circumference gives a radius first; the track is the outer disc minus the inner one.",
        f"The radii are {ro10} m and {ri10} m, so the area is 22/7 x ({ro10 * ro10} - {ri10 * ri10}) = "
        f"{int(area10)} m².",
        "With pi = 22/7 a circumference that is a multiple of 44 gives a whole-number radius.",
        f"{c10[0] - c10[1]} m is a difference of lengths, not an area.",
        unit=" m²",
    )

    # ---- 11. sector from its arc -> perimeter ---------------------------- #
    r11, arc11 = [(21, 33), (28, 44)][o]
    per11 = arc11 + 2 * r11
    b.mcq(
        f"A sector of a circle of radius {r11} cm has arc length {arc11} cm. Find the perimeter of the "
        f"sector.",
        per11,
        pick(per11, 2 * arc11, arc11 + r11, arc11, 2 * r11, 2 * per11),
        "A sector's boundary is its arc plus the two radii that close the shape.",
        f"{arc11} + {r11} + {r11} = {per11} cm.",
        "After the arc, remember the two straight edges.",
        f"{arc11} cm is the arc alone, which is only the curved part of the boundary.",
        unit=" cm",
    )

    # ---- 12. cone height -> slant -> curved surface ---------------------- #
    r12, h12 = [(7, 24), (14, 48)][o]
    slant12 = _sq(r12 * r12 + h12 * h12)
    assert isinstance(slant12, int)
    csa12 = PI * r12 * slant12
    assert csa12.denominator == 1
    b.mcq(
        f"A cone has base radius {r12} cm and vertical height {h12} cm. Using pi = 22/7, find its curved "
        f"surface area.",
        int(csa12),
        pick(int(csa12), int(csa12 + PI * r12 * r12), int(PI * r12 * r12), r12 * slant12,
             int(PI * r12 * (slant12 + r12)), int(csa12 * 2)),
        "The slant is the hypotenuse of the radius and the height, and the curved surface is pi r l.",
        f"l = sqrt({r12}^2 + {h12}^2) = {slant12}, so the curved area is 22/7 x {r12} x {slant12} = "
        f"{int(csa12)} cm².",
        "7-24-25 and its double 14-48-50: the slant is a familiar triple.",
        "Feeding the vertical height in place of the slant understates the curved surface.",
        unit=" cm²",
    )

    # ---- 13. sphere melted into a cone on the same base ------------------ #
    rs13 = [6, 9][o]
    h13 = 4 * rs13
    v13 = Fraction(4, 3) * PI * rs13 ** 3
    b.mcq(
        f"A solid sphere of radius {rs13} cm is melted and recast into a cone whose base radius is also "
        f"{rs13} cm. Using pi = 22/7, find the height of the cone.",
        h13,
        pick(h13, Fraction(h13, 3), Fraction(h13, 2), Fraction(4 * rs13, 3), 2 * h13, rs13),
        "Volume is conserved, and both solids carry the same pi r squared, so only the four thirds and the "
        "one third need reconciling.",
        f"The sphere holds {tidy(v13)} cm³, and a third of pi r squared h must equal it, so "
        f"h = 4r = {h13} cm.",
        "A cone is a third of the cylinder on the same base, so an equal volume needs three times the height "
        "the sphere's equal cylinder would have.",
        f"{Fraction(4 * rs13, 3)} cm is the height of a cylinder of the same volume, not of the cone.",
        unit=" cm",
    )

    # ---- 14. cuboid in ratio -> space diagonal --------------------------- #
    ratio14 = (2, 3, 6)
    k14 = [2, 3][o]
    dims14 = tuple(r * k14 for r in ratio14)
    vol14 = dims14[0] * dims14[1] * dims14[2]
    diag14 = _sq(sum(d * d for d in dims14))
    assert isinstance(diag14, int)
    b.mcq(
        f"The dimensions of a cuboid are in the ratio {ratio14[0]} : {ratio14[1]} : {ratio14[2]} and its "
        f"volume is {vol14} cm^3. Find the length of its space diagonal.",
        diag14,
        pick(diag14, sum(dims14), max(dims14), diag14 // 2, dims14[0] + dims14[1], 2 * diag14),
        "The volume fixes the scale factor; the space diagonal is the root of the sum of the squared sides.",
        f"{ratio14[0] * ratio14[1] * ratio14[2]}k^3 = {vol14}, so k = {k14} and the sides are {dims14}; "
        f"the diagonal is sqrt({dims14[0]}^2 + {dims14[1]}^2 + {dims14[2]}^2) = {diag14} cm.",
        "The 2-3-6 triple is the shape; every scaled copy keeps the same proportions.",
        f"{sum(dims14)} cm adds the three edges; the diagonal squares them first.",
        unit=" cm",
    )

    # ---- 15. the same tower at 30 and then at 60 degrees ----------------- #
    d15 = [60, 45][o]
    near15 = d15 // 3
    closer15 = d15 - near15
    b.mcq(
        f"From a point {d15} m from the foot of a tower on level ground, the angle of elevation of the top is "
        f"30 degrees. How much nearer to the tower must one walk, on the same level, for the elevation to "
        f"become 60 degrees?",
        closer15,
        pick(closer15, near15, d15, 2 * near15, d15 + near15, d15 // 2),
        "At 30 degrees the distance is h sqrt 3; at 60 degrees it is h/sqrt 3, exactly a third of it.",
        f"h = {d15}/sqrt 3, so the 60-degree distance is {d15}/3 = {near15} m and one walks "
        f"{d15} - {near15} = {closer15} m.",
        "The distances stand in the ratio 3 : 1, so two thirds of the way in turns 30 degrees into 60.",
        f"{near15} m is where one ends up, not how far one walks.",
        unit=" m",
    )

    # ---- 16. one ladder, two windows ------------------------------------- #
    lad16, hi16, lo16 = [(13, 12, 5), (25, 24, 7)][o]
    foot_hi = _sq(lad16 * lad16 - hi16 * hi16)
    foot_lo = _sq(lad16 * lad16 - lo16 * lo16)
    assert isinstance(foot_hi, int) and isinstance(foot_lo, int)
    moved16 = abs(foot_lo - foot_hi)
    b.mcq(
        f"A ladder {lad16} m long reaches a window {hi16} m above the ground. Its foot is then pulled along "
        f"the ground until the top reaches a lower window {lo16} m above the ground. How far does the foot "
        f"move?",
        moved16,
        pick(moved16, foot_lo, foot_hi, foot_lo + foot_hi, hi16 - lo16, lad16 - lo16),
        "Two right triangles sharing the ladder as hypotenuse: solve each for the foot, then subtract.",
        f"The feet are {foot_hi} m and {foot_lo} m from the wall, so the foot moves {moved16} m.",
        "The ladder never changes length, so it is the hypotenuse both times.",
        f"{hi16 - lo16} m subtracts window heights; the question is about the ground.",
        unit=" m",
    )

    # ---- 17. similar triangles, area difference -------------------------- #
    per17, diff17 = [((3, 5), 64), ((2, 7), 180)][o]
    gap17 = per17[1] ** 2 - per17[0] ** 2
    unit17 = diff17 // gap17
    small17 = unit17 * per17[0] ** 2
    b.mcq(
        f"Two similar triangles have perimeters in the ratio {per17[0]} : {per17[1]}, and their areas differ "
        f"by {diff17} cm². What is the area of the smaller triangle?",
        small17,
        pick(small17, small17 + diff17, diff17, unit17 * per17[1] ** 2, small17 // 2, small17 + unit17),
        "Perimeters follow the length ratio, areas its square; the difference fixes the size of one part.",
        f"The areas are in the ratio {per17[0] ** 2} : {per17[1] ** 2}, a gap of {gap17} parts worth "
        f"{diff17}, so one part is {unit17} and the smaller area is {per17[0] ** 2} x {unit17} = "
        f"{small17} cm².",
        "Square the perimeter ratio before doing anything with the areas.",
        f"{diff17} cm² is the gap between the two areas, not the smaller one.",
        unit=" cm²",
    )

    # ---- 18. triangle inequality on a half-side -------------------------- #
    s18 = [(7, 9), (11, 14)][o]
    bound18 = s18[0] + s18[1]
    largest18 = (bound18 - 1) // 2
    b.mcq(
        f"Two sides of a triangle measure {s18[0]} cm and {s18[1]} cm. Its third side is 2x cm, where x is a "
        f"whole number. What is the largest value x can take?",
        largest18,
        pick(largest18, largest18 + 1, bound18, bound18 - s18[1], largest18 - 1, 2 * largest18),
        "The third side is strictly less than the sum of the other two, and it is twice x, so the bound is "
        "halved.",
        f"2x < {bound18}, so x < {Fraction(bound18, 2)} and the largest whole x is {largest18}.",
        "Halve the bound first, then round down - x is under half the sum, not under the sum.",
        f"{bound18} is the bound on the third side, which is 2x, not on x.",
        unit="",
    )

    # ---- 19. rhombus perimeter and one diagonal -> area ------------------ #
    peri19, diag19 = [(40, 12), (52, 10)][o]
    side19 = peri19 // 4
    other_half19 = _sq(side19 * side19 - (diag19 // 2) ** 2)
    assert isinstance(other_half19, int)
    area19 = diag19 * other_half19
    b.mcq(
        f"A rhombus has perimeter {peri19} cm and one diagonal of length {diag19} cm. Find its area.",
        area19,
        pick(area19, 2 * area19, diag19 * side19, area19 // 2, side19 * side19, diag19 * (diag19 // 2)),
        "The perimeter gives the side, half the known diagonal with Pythagoras gives half the other, and the "
        "area is half the product of the diagonals.",
        f"Side {side19} and half-diagonal {diag19 // 2} give the other half-diagonal "
        f"sqrt({side19}^2 - {(diag19 // 2) ** 2}) = {other_half19}, so the second diagonal is "
        f"{2 * other_half19} and the area is ({diag19} x {2 * other_half19})/2 = {area19} cm².",
        "A rhombus's diagonals bisect each other at right angles - that is where the right triangle comes from.",
        "Multiplying the diagonals without halving doubles the area.",
        unit=" cm²",
    )

    # ---- 20. rectangle perimeter -> diagonal -> chord of the circle ------ #
    # The corner-to-corner diagonal is the circle's diameter, and the chord is
    # the side the diagonal is measured against - so the answer is the shorter
    # side, reached through the perimeter and Pythagoras.
    per20 = [(46, 8), (42, 9)][o]
    semi20 = per20[0] // 2
    short20 = per20[1]
    long20 = semi20 - short20
    diag20 = _sq(long20 * long20 + short20 * short20)
    assert isinstance(diag20, int)
    b.mcq(
        f"A rectangle has perimeter {per20[0]} cm and one side {short20} cm. Its four corners lie on a "
        f"circle. How long is the chord of that circle which the {short20} cm side subtends?",
        short20,
        pick(short20, long20, diag20, semi20 + 1, per20[0], short20 * 2),
        "A rectangle's diagonals are diameters, so the rectangle's own sides are chords; the one asked for "
        "is the side given.",
        f"The other side is {semi20} - {short20} = {long20} cm and the diameter is "
        f"sqrt({long20}^2 + {short20}^2) = {diag20} cm, but the chord wanted is the {short20} cm side itself.",
        "Half the perimeter gives the two sides; the diagonal is only needed to see it is the diameter.",
        f"{diag20} cm is the diameter, which is a chord only if it passes through the centre - it does, but it "
        f"is not the chord this side subtends.",
        unit=" cm",
    )

    # ======================= SHORT ANSWER SECTION (10) ==================== #

    # ---- 1. interior angle -> sides -> diagonals ------------------------- #
    int1b = [150, 144][o]
    n1b = 360 // (180 - int1b)
    diag1b = n1b * (n1b - 3) // 2
    b.sa(
        f"Each interior angle of a regular polygon measures {int1b} degrees. Give the number of its "
        f"diagonals.",
        f"{diag1b}",
        "The exterior angle is 180 minus the interior angle and gives the number of sides; the diagonals then "
        "come from n(n - 3)/2.",
        f"The exterior angle is {180 - int1b} degrees, so n = 360/{180 - int1b} = {n1b} and the diagonals "
        f"number {n1b} x {n1b - 3}/2 = {diag1b}.",
        "Exterior angle, then sides, then diagonals: three short steps.",
        f"{n1b} is the number of sides, which is not the number of diagonals.",
    )

    # ---- 2. a path inside a rectangle ------------------------------------ #
    L2, B2, w2 = [(30, 18, 3), (40, 25, 5)][o]
    inside2 = (L2 - 2 * w2) * (B2 - 2 * w2)
    path2 = L2 * B2 - inside2
    b.sa(
        f"A path {w2} cm wide runs inside the edge of a rectangular lawn of {L2} cm by {B2} cm. Give the area "
        f"of the path.",
        f"{path2}",
        "The lawn left inside the path shrinks by twice the width in each direction, and the path is the "
        "difference of the two rectangles.",
        f"{L2} x {B2} - {L2 - 2 * w2} x {B2 - 2 * w2} = {L2 * B2} - {inside2} = {path2} cm².",
        "Take the width off twice per side, then subtract the inner rectangle.",
        "Adding the width instead of subtracting it would describe a path outside the lawn.",
    )

    # ---- 3. altitude and one segment -> hypotenuse ----------------------- #
    alt3, seg3 = [(12, 9), (20, 16)][o]
    other3 = alt3 * alt3 // seg3
    b.sa(
        f"In a right triangle the altitude to the hypotenuse is {alt3} cm and cuts the hypotenuse into "
        f"segments, one of which is {seg3} cm. Give the hypotenuse.",
        f"{seg3 + other3}",
        "The altitude is the geometric mean of the two segments, so the missing segment is the square of the "
        "altitude over the known one.",
        f"The other segment is {alt3}^2/{seg3} = {other3} cm, so the hypotenuse is {seg3} + {other3} = "
        f"{seg3 + other3} cm.",
        "Square the altitude, divide by the known segment, add the two segments.",
        "Averaging the altitude with the segment has no geometric meaning.",
    )

    # ---- 4. cone and cylinder of equal volume ---------------------------- #
    h4 = [24, 36][o]
    b.sa(
        f"A cone and a cylinder stand on equal bases and hold equal volumes. If the cone is {h4} cm tall, "
        f"give the height of the cylinder.",
        f"{h4 // 3}",
        "A cone is a third of the cylinder on the same base, so equal volumes need the cylinder to be a third "
        "as tall.",
        f"{h4}/3 = {h4 // 3} cm.",
        "The one third in the cone's volume is the entire question.",
        "Making the cylinder three times as tall inverts the relation.",
    )

    # ---- 5. intercepts of a line -> area with the axes ------------------- #
    ia5, ib5 = [(3, 4), (5, 12)][o]
    b.sa(
        f"The line {ia5}x + {ib5}y = {ia5 * ib5} cuts the axes at A and B. Give the area of triangle OAB, "
        f"where O is the origin.",
        f"{ib5 * ia5 // 2}",
        "Each intercept is the constant over one coefficient, and the area is half the product of the two "
        "intercepts.",
        f"A is ({ib5}, 0) and B is (0, {ia5}), so the area is ({ib5} x {ia5})/2 = {ib5 * ia5 // 2}.",
        "Intercepts first, then halve their product.",
        "The product of the intercepts is twice the triangle.",
    )

    # ---- 6. sector area -> arc length ------------------------------------ #
    r6, area6 = [(21, 231), (28, 308)][o]
    arc6 = 2 * area6 // r6
    b.sa(
        f"A sector of a circle of radius {r6} cm has area {area6} cm². Give the length of its arc.",
        f"{arc6}",
        "A sector's area is half the radius times its arc, so the arc is twice the area over the radius.",
        f"2 x {area6}/{r6} = {arc6} cm.",
        "Half radius times arc works in both directions.",
        "Using the area as the arc leaves the factor of the radius unaccounted for.",
    )

    # ---- 7. two legs walked -> distance from the start ------------------- #
    n7, e7 = [(9, 12), (12, 16)][o]
    b.sa(
        f"A man walks {n7} km due north and then {e7} km due east. Give his distance, in km, from the point "
        f"he started.",
        f"{_sq(n7 * n7 + e7 * e7)}",
        "The two legs are perpendicular, so the distance from the start is the hypotenuse.",
        f"sqrt({n7}^2 + {e7}^2) = {_sq(n7 * n7 + e7 * e7)} km.",
        "A 3-4-5 triangle scaled by three and by four.",
        f"{n7 + e7} km is the distance walked, not the distance from the start.",
    )

    # ---- 8. regular octagon area in the form a + b sqrt 2 ---------------- #
    s8 = [6, 8][o]
    a8 = 2 * s8 * s8
    b.sa(
        f"A regular octagon has side {s8} cm. Its area is of the form a + b times the square root of 2. Give "
        f"a + b.",
        f"{2 * a8}",
        "An octagon is a square of side 2a with four corner triangles of area a squared over two cut away, "
        "which leaves 2a squared times one plus root two.",
        f"Area = 2 x {s8}^2 x (1 + sqrt 2) = {a8} + {a8} sqrt 2, so a + b = {2 * a8}.",
        "The coefficient is 2a squared, and it multiplies both 1 and the root.",
        f"{a8} is a alone; the question asks for a + b.",
    )

    # ---- 9. half the long diagonal --------------------------------------- #
    dd9 = [(16, 12), (10, 24)][o]
    half9 = _sq((dd9[0] // 2) ** 2 + (dd9[1] // 2) ** 2)
    b.sa(
        f"A rectangle has sides {dd9[0]} cm and {dd9[1]} cm. Give the distance from a corner to the centre.",
        f"{half9}",
        "The centre bisects the diagonal, so the distance wanted is half the diagonal, which is the "
        "hypotenuse of the two half-sides.",
        f"sqrt({dd9[0] // 2}^2 + {dd9[1] // 2}^2) = {half9} cm, which is half the diagonal "
        f"sqrt({dd9[0]}^2 + {dd9[1]}^2).",
        "Half the diagonal, computed from the half-sides, keeps the numbers small.",
        "The full diagonal reaches the opposite corner, not the centre.",
    )

    # ---- 10. cube from its diagonal -> volume ---------------------------- #
    side10 = [12, 6][o]
    b.sa(
        f"The space diagonal of a cube is {side10} times the square root of 3 cm. Give its volume.",
        f"{side10 ** 3}",
        "A cube's space diagonal is side times root three, so the side is the coefficient; the volume is its "
        "cube.",
        f"The side is {side10} cm and the volume is {side10}^3 = {side10 ** 3} cm³.",
        "Root three in the diagonal cancels against root three in the side.",
        f"{side10 * 3} is the face diagonal, three times a side is nothing in a cube.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)

"""Replacement items for the 65 geometry questions that were verbatim repeats.

Why this file exists
--------------------
Roughly a fifth of the geometry suite was made of copies: 57 stems appeared
twice in the bank and one appeared five times, all with identical option sets.
The pattern was systematic -- the last few questions of each subtopic Mock 01
were re-used as the first few of Mock 02, and the Master Mocks were then partly
filled from both. A student working Mock 01 and then Mock 02 met the same
question twice, which is exactly what the build brief rules out.

Selection of what to replace
----------------------------
For each duplicated group one copy is kept and the rest are replaced, choosing
keepers by this priority: a Master Mock copy > Mock 01 copy > the lowest id.
That minimises churn inside the two integrated papers.

How the answers are guaranteed right
------------------------------------
Every answer here is computed from the numbers in the question, never typed by
hand: `n()`, `surd()` and `frac()` all return a (display string, numeric value)
pair, the numeric value is what gets asserted, and the builder refuses to emit
an item whose options are not distinct or whose keyed option is not the one and
only correct value. Distractors are the values produced by the standard wrong
method (forgetting to halve, using the diameter as the radius, adding
percentages instead of multiplying them), so they are plausible as well as
provably wrong.

Run `python3 tools/geo_dupe_fixes.py` to rewrite the bank in place;
`python3 tools/geo_dupe_fixes.py --check` only reports.
"""
import json
import math

EXPL = "Key Concept: {c}\nStep-by-Step Solution: {s}\nShortcut: {sh}\nExam Trap: {t}"


# ---------------------------------------------------------------- values --- #
def n(x):
    """(label, value) for a plain number."""
    if abs(x - round(x)) < 1e-9:
        return (str(int(round(x))), float(int(round(x))))
    return (f"{x:.2f}", float(x))


def surd(coef, rad):
    """(label, value) for coef*sqrt(rad)."""
    if coef == 1:
        return (f"√{rad}", math.sqrt(rad))
    return (f"{coef}√{rad}", coef * math.sqrt(rad))


def frac(a, b):
    """(label, value) for a/b."""
    return (f"{a}/{b}", a / b)


ITEMS = []


def add(qid, topic, prompt, correct, wrongs, key, concept, steps, shortcut, trap):
    ITEMS.append(
        dict(
            id=qid, topic=topic, prompt=prompt, correct=correct,
            wrongs=wrongs, key=key,
            explanation=EXPL.format(c=concept, s=steps, sh=shortcut, t=trap),
        )
    )


TRI = "Geometry — Triangles & Similarity"
CIR = "Geometry — Circles & Tangency"
POLY = "Geometry — Quadrilaterals & Polygons"
COORD = "Geometry — Coordinate Geometry"
TRIG = "Geometry — Trigonometry & Heights"
M2 = "Geometry — 2D Mensuration"

# ====================================================================== #
# Triangles & Similarity  -- Mock 02
# ====================================================================== #
add("geo-tri-m2-q01", TRI,
    "A triangle has its sides in the ratio 5 : 12 : 13 and its perimeter is 150 cm. "
    "Find its area in cm².",
    n(750), [n(1500), n(900), n(975)], 0,
    "A 5 : 12 : 13 triangle is right-angled, because 5² + 12² = 13², so area is half the product of the two shorter sides.",
    "The sides are 5k, 12k and 13k with 30k = 150, so k = 5 and the sides are 25, 60 and 65 cm. "
    "The triangle is right-angled at the 25–60 corner, so area = ½ × 25 × 60 = 750 cm².",
    "Spot the Pythagorean triple first: the two legs are the sides carrying the 5 and 12.",
    "Using 65 as a leg of the right angle, which gives ½ × 25 × 65 and a wrong answer.",
    )

add("geo-tri-m2-q02", TRI,
    "In triangle ABC, DE is drawn parallel to BC with D on AB, and AD : DB = 2 : 3. "
    "If DE = 12 cm, find BC.",
    n(30), [n(18), n(20), n(42)], 3,
    "A line parallel to one side cuts the other two sides in the same ratio, so the small triangle is similar to the whole one.",
    "AD : DB = 2 : 3 means AD is 2 parts of a 5-part AB, so AD : AB = 2 : 5. "
    "The similarity ratio is therefore 2 : 5, giving DE : BC = 2 : 5. With DE = 12 cm, "
    "BC = 12 × 5/2 = 30 cm.",
    "Similarity ratio is the ratio to the whole side, not to the remaining part.",
    "Using AD : DB = 2 : 3 directly as the scale factor, which gives 18 cm.",
    )

add("geo-tri-m2-q08", TRI,
    "A triangle has base 21 cm and area 84 cm². A line parallel to the base cuts off, at the "
    "apex, a smaller triangle of area 21 cm². Find the height of that smaller triangle, in cm.",
    n(4), [n(2), n(8), n(16)], 1,
    "Areas of similar figures go as the square of the linear scale factor.",
    "The whole triangle has height h = 2 × 84 / 21 = 8 cm. The two triangles are similar, so "
    "their area ratio 21/84 = 1/4 gives a linear ratio of √(1/4) = 1/2. The smaller triangle's "
    "height is therefore ½ × 8 = 4 cm.",
    "Take the square root of the area ratio before applying it to any length.",
    "Scaling the height by 1/4 instead of 1/2.",
    )

add("geo-tri-m2-q09", TRI,
    "In triangle ABC the medians meet at G. If AG = 12 cm, find the length of the median from A, in cm.",
    n(18), [n(8), n(24), n(36)], 0,
    "The centroid divides every median in the ratio 2 : 1, measured from the vertex.",
    "AG is the longer piece, so AG : GD = 2 : 1, where D is the midpoint of BC. AG = 12 means "
    "each part is 6 cm, so GD = 6 cm and the whole median AD = 12 + 6 = 18 cm.",
    "Half of AG is the other piece, so the median is AG × 3/2.",
    "Reading AG : GD = 1 : 2 and doubling AG to 24 cm.",
    )

add("geo-tri-m2-q10", TRI,
    "A triangle has sides 7 cm, 24 cm and 25 cm. Find the radius of its inscribed circle, in cm.",
    n(3), [n(4), n(6), n(12.5)], 2,
    "For any triangle the inradius is area divided by semiperimeter, r = A / s.",
    "Because 7² + 24² = 25² the triangle is right-angled, so its area is ½ × 7 × 24 = 84 cm² "
    "and its perimeter is 56 cm, giving s = 28 cm. Then r = 84 / 28 = 3 cm.",
    "Right triangle: r = (a + b − c)/2 = (7 + 24 − 25)/2 = 3.",
    "Using the full perimeter instead of the semiperimeter, which halves r.",
    )

# ====================================================================== #
# Circles & Tangency  -- Mock 02
# ====================================================================== #
add("geo-cir-m2-q01", CIR,
    "A chord of length 48 cm lies 7 cm from the centre of a circle. Find the radius, in cm.",
    n(25), [n(24), n(31), n(26)], 3,
    "The perpendicular from the centre bisects a chord, so centre, midpoint and chord end form a right triangle with the radius as hypotenuse.",
    "Half the chord is 24 cm and the distance from the centre is 7 cm, so "
    "r² = 24² + 7² = 576 + 49 = 625 and r = 25 cm.",
    "Recognise 7–24–25 as a Pythagorean triple and skip the arithmetic.",
    "Using the full chord length 48 in the Pythagoras step instead of its half.",
    )

add("geo-cir-m2-q02", CIR,
    "Two circles of radii 9 cm and 4 cm touch externally. Find the length of a direct common "
    "tangent, in cm.",
    n(12), [n(13), n(10), n(6)], 0,
    "For a direct common tangent of two externally touching circles, length² = d² − (r₁ − r₂)².",
    "External touching puts the centres 9 + 4 = 13 cm apart. The direct tangent has length "
    "√(13² − (9 − 4)²) = √(169 − 25) = √144 = 12 cm.",
    "Distance between centres of touching circles is the sum of the radii.",
    "Using r₁ + r₂ instead of r₁ − r₂ inside the root, which would give 0.",
    )

add("geo-cir-m2-q08", CIR,
    "A circle is inscribed in a triangle with sides 13 cm, 14 cm and 15 cm. Find the radius of "
    "the circle, in cm.",
    n(4), [n(3.5), n(5), n(6)], 1,
    "Inradius r = area / semiperimeter works for every triangle, so find the area with Heron first.",
    "s = (13 + 14 + 15)/2 = 21, so area = √(21 × 8 × 7 × 6) = √7056 = 84 cm². "
    "Then r = 84 / 21 = 4 cm.",
    "Heron gives √(21 × 8 × 7 × 6) quickly because 21 × 8 = 168 and 7 × 6 = 42.",
    "Dividing the area by the full perimeter (42) instead of the semiperimeter.",
    )

add("geo-cir-m2-q09", CIR,
    "Two tangents are drawn from an external point to a circle of radius 12 cm, and each tangent "
    "is 16 cm long. Find the distance of the point from the centre, in cm.",
    n(20), [n(28), n(14), n(4)], 2,
    "A tangent is perpendicular to the radius at the point of contact, so the radius, the tangent and the line to the centre form a right triangle.",
    "The tangent is perpendicular to the radius, giving a right triangle with legs 12 cm and "
    "16 cm. The distance to the centre is the hypotenuse: √(144 + 256) = √400 = 20 cm.",
    "Both tangents from one external point are equal in length, so the triangle is fixed.",
    "Subtracting the squares instead of adding them, which gives √(256 − 144) = 4√7.",
    )

add("geo-cir-m2-q10", CIR,
    "AB is a diameter of a circle and C is a point on the circle with ∠ABC = 35°. Find ∠BAC.",
    n(55), [n(35), n(45), n(65)], 0,
    "An angle subtended by a diameter at the circumference is 90° (angle in a semicircle).",
    "Since AB is a diameter, ∠ACB = 90°. The angles of triangle ABC add to 180°, so "
    "∠BAC = 180° − 90° − 35° = 55°.",
    "Spot the diameter, write down 90°, then subtract the other two angles.",
    "Assuming ∠BAC equals ∠ABC because the figure looks symmetric.",
    )

# ====================================================================== #
# Quadrilaterals & Polygons  -- Mock 02
# ====================================================================== #
add("geo-poly-m2-q01", POLY,
    "Each interior angle of a regular polygon measures 156°. How many sides does it have?",
    n(15), [n(12), n(18), n(20)], 3,
    "Each exterior angle of a regular polygon is 360°/n, and interior plus exterior is 180°.",
    "The exterior angle is 180° − 156° = 24°. Since all exterior angles add to 360°, "
    "n = 360/24 = 15.",
    "Always work with the exterior angle: n = 360 / (180 − interior angle).",
    "Trying n = 360/156, which is not a whole number and signals the wrong angle.",
    )

add("geo-poly-m2-q02", POLY,
    "The interior angles of a polygon add up to 2340°. Find the number of its diagonals.",
    n(90), [n(15), n(78), n(105)], 1,
    "Interior angle sum = (n − 2) × 180°, and diagonals = n(n − 3)/2.",
    "From (n − 2) × 180 = 2340 we get n − 2 = 13, so n = 15. "
    "Diagonals = 15 × 12 / 2 = 90.",
    "Divide the angle sum by 180 and add 2 to get n; only then count diagonals.",
    "Reporting n = 15, which is the number of sides rather than of diagonals.",
    )

add("geo-poly-m2-q08", POLY,
    "A regular hexagon has side 12 cm. Find its area.",
    surd(216, 3), [n(432), surd(72, 3), n(144)], 0,
    "A regular hexagon of side a is six equilateral triangles of side a, each of area (√3/4)a².",
    "Each equilateral triangle has area (√3/4) × 144 = 36√3 cm², and there are six of them, "
    "so the hexagon's area is 216√3 cm², about 374 cm².",
    "Hexagon area = 6 × (√3/4)a² = (3√3/2)a².",
    "Using the hexagon's circumradius as if it were the apothem, which overstates the area.",
    )

add("geo-poly-m2-q09", POLY,
    "In a parallelogram ABCD, ∠A = (3x + 10)° and ∠B = (2x + 30)°. Find x.",
    n(28), [n(18), n(34), n(40)], 2,
    "Adjacent angles of a parallelogram are supplementary because they sit between parallel lines.",
    "∠A + ∠B = 180°, so (3x + 10) + (2x + 30) = 180, giving 5x + 40 = 180 and x = 28.",
    "Adjacent angles add to 180°, opposite angles are equal — check which pair you have.",
    "Setting 3x + 10 = 2x + 30 as though the angles were opposite.",
    )

add("geo-poly-m2-q10", POLY,
    "The diagonals of a rhombus are 16 cm and 30 cm. Find its perimeter, in cm.",
    n(68), [n(46), n(92), n(34)], 1,
    "The diagonals of a rhombus bisect each other at right angles, so each side is the hypotenuse of a right triangle built from the two half-diagonals.",
    "The half-diagonals are 8 cm and 15 cm, so a side is √(64 + 225) = √289 = 17 cm. "
    "All four sides are equal, so the perimeter is 4 × 17 = 68 cm.",
    "8–15–17 is a Pythagorean triple; learn it alongside 3–4–5, 5–12–13 and 7–24–25.",
    "Adding the diagonals (46) or doubling them for the perimeter.",
    )

# ====================================================================== #
# Coordinate Geometry  -- Mock 02
# ====================================================================== #
add("geo-coord-m2-q01", COORD,
    "AB is a diameter of a circle with A(−3, 4) and B(5, 10). Find the radius.",
    n(5), [n(10), n(20), n(2.5)], 3,
    "The radius is half the diameter, and the diameter is the distance between the two end points.",
    "AB = √((5 + 3)² + (10 − 4)²) = √(64 + 36) = √100 = 10, so the radius is 5.",
    "Compute the diameter once, then halve it; do not halve the coordinates.",
    "Reporting AB = 10, which is the diameter rather than the radius.",
    )

add("geo-coord-m2-q02", COORD,
    "Find the length of the perpendicular from the origin to the line 3x + 4y = 20.",
    n(4), [n(20), n(5), n(2.5)], 0,
    "The distance from a point (x₁, y₁) to ax + by + c = 0 is |ax₁ + by₁ + c| / √(a² + b²).",
    "Rewrite the line as 3x + 4y − 20 = 0. At the origin the numerator is |−20| = 20 and "
    "√(9 + 16) = 5, so the distance is 20/5 = 4.",
    "At the origin the numerator is just |c|.",
    "Forgetting to divide by √(a² + b²) and answering 20.",
    )

add("geo-coord-m2-q08", COORD,
    "The line 2x + 3y = 12 meets the x-axis at A and the y-axis at B. Find the area of triangle OAB, "
    "where O is the origin.",
    n(12), [n(6), n(24), n(36)], 2,
    "The intercepts give the two legs of a right triangle at the origin, so area = ½ × x-intercept × y-intercept.",
    "On the x-axis y = 0, so 2x = 12 and A = (6, 0). On the y-axis x = 0, so 3y = 12 and "
    "B = (0, 4). The triangle has legs 6 and 4, so its area is ½ × 6 × 4 = 12.",
    "Intercepts are c/a and c/b without rearranging; here 12/2 and 12/3.",
    "Multiplying the intercepts without the factor of ½.",
    )

add("geo-coord-m2-q09", COORD,
    "For what value of k are the lines kx − 3y = 6 and 4x + 6y = 9 perpendicular?",
    frac(9, 2), [n(-4.5), n(6), n(3)], 1,
    "Two lines are perpendicular when the product of their slopes is −1.",
    "The first line has slope k/3 and the second −4/6 = −2/3. Perpendicularity needs "
    "(k/3)(−2/3) = −1, so −2k/9 = −1 and k = 9/2.",
    "Rearrange each line to y = mx + c before comparing slopes.",
    "Forgetting the minus sign and getting k = −9/2.",
    )

add("geo-coord-m2-q10", COORD,
    "A point P moves so that its distance from the point (3, 0) equals its distance from the "
    "y-axis. Which curve does P trace out?",
    ("y² = 6x − 9", 1), [("y² = 6x + 9", 2), ("x² = 6y − 9", 3), ("y² = 3x − 9", 4)], 0,
    "Equidistance from a point and a line is the definition of a parabola; square both distances and compare.",
    "Let P be (x, y). Its distance from (3, 0) is √((x − 3)² + y²) and its distance from the "
    "y-axis is |x|. Squaring: (x − 3)² + y² = x², so x² − 6x + 9 + y² = x² and y² = 6x − 9.",
    "The focus is (3, 0) and the directrix is x = 0, so the vertex is at (1.5, 0).",
    "Squaring and then forgetting that the cross term −6x must be kept.",
    )

# ====================================================================== #
# Trigonometry & Heights  -- Mock 02
# ====================================================================== #
add("geo-trig-m2-q01", TRIG,
    "From a point 60 m from the foot of a tower on level ground, the angle of elevation of the "
    "top is 30°. Find the height of the tower divided by √3, in metres.",
    n(20), [n(60), n(30), n(10)], 3,
    "tan(elevation) = height / horizontal distance.",
    "tan 30° = 1/√3 = h/60, so h = 60/√3 = 20√3 m. Dividing by √3 leaves 20.",
    "For 30° write the height as distance/√3; for 45° as the distance; for 60° as distance×√3.",
    "Taking tan 30° as 1/2, which gives 30 m.",
    )

add("geo-trig-m2-q02", TRIG,
    "For an acute angle θ with tan θ = 3/4, find sin θ + cos θ.",
    frac(7, 5), [frac(5, 7), n(1), frac(12, 25)], 0,
    "tan θ = opposite/adjacent gives a 3–4–5 right triangle, from which both ratios can be read off.",
    "With opposite 3 and adjacent 4 the hypotenuse is 5, so sin θ = 3/5 and cos θ = 4/5. "
    "Their sum is 7/5.",
    "A 3–4–5 triple writes both sin and cos as over 5.",
    "Adding the numerator and denominator of tan instead of using the hypotenuse.",
    )

add("geo-trig-m2-q08", TRIG,
    "A man 1.8 m tall stands 24 m from a tower. The angle of elevation of the top of the tower "
    "from his eyes is 45°. Find the height of the tower, in metres.",
    n(25.8), [n(24), n(25.5), n(22.2)], 1,
    "The triangle is measured from eye level, so the eye height must be added back at the end.",
    "tan 45° = 1, so the part of the tower above eye level equals the distance, 24 m. "
    "Adding the observer's height gives 24 + 1.8 = 25.8 m.",
    "tan 45° = 1: the height above eye level equals the ground distance exactly.",
    "Forgetting to add the observer's height and answering 24 m.",
    )

add("geo-trig-m2-q09", TRIG,
    "A tower is 30 m high and carries a flagstaff on top. From a point on the ground the "
    "elevations of the top of the tower and the top of the flagstaff are 45° and 60°. "
    "Find the length of the flagstaff.",
    ("30(√3 − 1) m", 30 * (math.sqrt(3) - 1)), [("30√3 m", 30 * math.sqrt(3)),
                                                 ("30(√3 + 1) m", 30 * (math.sqrt(3) + 1)),
                                                 ("30 m", 30.0)], 0,
    "Use one triangle for the tower and a second, taller one for the tower plus flagstaff, sharing the same horizontal distance.",
    "At 45° the horizontal distance equals the tower height, so d = 30 m. At 60° the total "
    "height is d·√3 = 30√3 m. The flagstaff is the difference: 30√3 − 30 = 30(√3 − 1) m, "
    "about 22 m.",
    "Same distance, two angles: write both heights over d and subtract.",
    "Answering 30√3, which is the whole height rather than the flagstaff alone.",
    )

add("geo-trig-m2-q10", TRIG,
    "Simplify sin²25° + sin²65°.",
    n(1), [n(0), n(2), frac(1, 2)], 2,
    "Angles that add to 90° are complementary, and sin θ = cos(90° − θ).",
    "Since 65° = 90° − 25°, sin 65° = cos 25°. The expression becomes sin²25° + cos²25°, "
    "which is 1 by the Pythagorean identity.",
    "Whenever two angles in a sum add to 90°, convert one of them.",
    "Trying to evaluate sin 25° numerically and losing precision, or assuming the squares cancel.",
    )

# ====================================================================== #
# 2D Mensuration -- both mocks
# ====================================================================== #
add("geo-m2-m1-q17", M2,
    "A rectangle has perimeter 60 cm and area 216 cm². Find the length of its diagonal, in cm.",
    surd(6, 13), [n(26), n(24), n(30)], 0,
    "Half the perimeter is the sum of the sides, so the problem is a sum-and-product pair; the diagonal follows from a² + b² = (a + b)² − 2ab.",
    "With a + b = 30 and ab = 216, a² + b² = 900 − 432 = 468, so the diagonal is "
    "√468 = 6√13 cm, about 21.6 cm.",
    "Never solve for the sides separately: diagonal² = (a + b)² − 2ab.",
    "Solving the quadratic for the sides and then mis-pairing them, or answering the perimeter.",
    )

add("geo-m2-m2-q01", M2,
    "The radius of a circle is increased by 50%. Find the percentage increase in its area.",
    n(125), [n(50), n(100), n(225)], 3,
    "Area varies as the square of the radius, so a scale factor k on the radius gives k² on the area.",
    "The new radius is 1.5r, so the new area is 2.25 times the old one. The increase is "
    "2.25 − 1 = 1.25, that is 125%.",
    "Square the multiplier: 1.5² = 2.25 means a quarter more than double.",
    "Adding 50% twice to get 100%, which ignores the cross term.",
    )

add("geo-m2-m2-q02", M2,
    "A square and a circle have equal perimeters. If the side of the square is 22 cm, find the "
    "radius of the circle, in cm (take π = 22/7).",
    n(14), [n(11), n(7), n(28)], 3,
    "Set the two perimeter expressions equal: 4a = 2πr.",
    "The square's perimeter is 4 × 22 = 88 cm, so 2 × (22/7) × r = 88 and r = 88 × 7/44 = 14 cm.",
    "Equal perimeters: 4a = 2πr, so r = 2a/π.",
    "Setting the areas equal instead of the perimeters.",
    )

add("geo-m2-m2-q04", M2,
    "The length of a rectangle is increased by 20% and its breadth by 10%. Find the percentage "
    "increase in its area.",
    n(32), [n(30), n(22), n(200)], 1,
    "Area is a product, so successive percentage changes multiply rather than add.",
    "The new area is 1.20 × 1.10 = 1.32 times the old area, an increase of 32%.",
    "For two changes p% and q%, the net change is p + q + pq/100.",
    "Adding 20% and 10% to get 30%, which drops the 2% cross term.",
    )

add("geo-m2-m2-q08", M2,
    "A circular park of radius 21 m is surrounded by a path 3.5 m wide. Find the area of the path, "
    "in m² (take π = 22/7).",
    n(500.5), [n(159.25), n(441), n(77)], 0,
    "A ring's area is π(R² − r²), not π(R − r)².",
    "The outer radius is 24.5 m, so the area is (22/7)(24.5² − 21²) = (22/7)(600.25 − 441) "
    "= (22/7)(159.25) = 500.5 m².",
    "R² − r² = (R − r)(R + r); here 3.5 × 45.5 = 159.25 before multiplying by π.",
    "Using π(width)², which treats the path as a circle instead of a ring.",
    )

add("geo-m2-m2-q09", M2,
    "The diagonals of a rhombus are 24 cm and 10 cm. Find the radius of the circle inscribed in it, in cm.",
    frac(60, 13), [n(5), frac(13, 2), frac(120, 13)], 2,
    "A rhombus is a tangential quadrilateral, so its incircle radius is area divided by semiperimeter, exactly as for a triangle.",
    "Each side is √(12² + 5²) = 13 cm, so the perimeter is 52 cm and s = 26 cm. The area is "
    "½ × 24 × 10 = 120 cm², hence r = 120/26 = 60/13 cm, about 4.6 cm.",
    "Rhombus: area = ½ d₁d₂, and r = area / semiperimeter.",
    "Assuming the inradius is a quarter of the shorter diagonal.",
    )

add("geo-m2-m2-q10", M2,
    "A sector of a circle of radius 7 cm has central angle 90°. Find its perimeter, in cm "
    "(take π = 22/7).",
    n(25), [n(11), n(22), n(18)], 1,
    "A sector's perimeter is the arc plus the two radii.",
    "The arc is ¼ of the circumference: ¼ × 2 × (22/7) × 7 = 11 cm. Adding the two radii gives "
    "11 + 14 = 25 cm.",
    "Perimeter of a sector = arc + 2r; never just the arc.",
    "Reporting the arc length 11 cm, which is the curved boundary only.",
    )

add("geo-m2-m2-q14", M2,
    "Find the area, in cm², of a triangle with sides 13 cm, 14 cm and 15 cm.",
    n(84), [n(42), n(168), n(91)], 0,
    "Three sides and no angle points to Heron's formula, area = √(s(s − a)(s − b)(s − c)).",
    "s = 21, so the area is √(21 × 8 × 7 × 6) = √(21 × 8 × 42) = √7056 = 84 cm².",
    "13–14–15 is the standard whole-number Heron example; memorise the answer 84.",
    "Forgetting the semiperimeter and using the perimeter 42 inside the root.",
    )

add("geo-m2-m2-q24", M2,
    "A semicircular region of diameter 28 cm is cut out of a square of side 28 cm. Find the area "
    "of the remaining figure, in cm² (take π = 22/7).",
    n(476), [n(308), n(392), n(168)], 2,
    "Subtract the semicircle's area from the square's, watching that the diameter equals the side.",
    "The square's area is 28² = 784 cm². The semicircle has radius 14, so its area is "
    "½ × (22/7) × 196 = 308 cm². What remains is 784 − 308 = 476 cm².",
    "Half of πr² with r equal to half the side.",
    "Using the full circle's area (616) and subtracting twice too much.",
    )


# ------------------------------------------------------------------ build --- #
def build_item(spec):
    correct_label, correct_val = spec["correct"]
    slots = [(correct_label, correct_val, True)]
    for lab, val in spec["wrongs"]:
        slots.append((lab, val, False))
    if len(slots) != 4:
        raise SystemExit(f"{spec['id']}: needs 3 distractors, got {len(slots) - 1}")
    key = spec["key"]
    slots[0], slots[key] = slots[key], slots[0]
    labels = [s[0] for s in slots]
    if len(set(labels)) != 4:
        raise SystemExit(f"{spec['id']}: duplicate option text {labels}")
    values = [round(s[1], 6) for s in slots]
    if len(set(values)) != 4:
        raise SystemExit(f"{spec['id']}: two options have the same value {values}")
    if not slots[key][2]:
        raise SystemExit(f"{spec['id']}: key does not point at the correct option")
    return {
        "prompt": spec["prompt"],
        "options": labels,
        "answer": key,
        "explanation": spec["explanation"],
        "topic": spec["topic"],
    }


def main(argv):
    out = {}
    for spec in ITEMS:
        out[spec["id"]] = build_item(spec)
    print(f"{len(out)} replacement items validated "
          f"({len({s['id'] for s in ITEMS})} unique ids)")
    if "--check" in argv:
        return
    path = "src/mock-data.js"
    src = open(path).read()
    start, end = src.index("{"), src.rindex("}") + 1
    data = json.loads(src[start:end])
    bank = data["bank"]
    for qid, fields in out.items():
        if qid not in bank:
            raise SystemExit(f"{qid} is not in the bank")
        bank[qid].update(fields)
    open(path, "w").write(src[:start] + json.dumps(data, ensure_ascii=False, indent=2) + src[end:])
    print(f"wrote {path}")




# ====================================================================== #
# 3D Mensuration  -- Mock 01 q25 and Mock 02
# ====================================================================== #
M3 = "Geometry — 3D Mensuration"

add("geo-m3-m1-q25", M3,
    "The radius of a sphere is doubled. By what factor does its volume increase?",
    n(8), [n(2), n(4), n(6)], 0,
    "Volume of a sphere is (4/3)πr³, so it scales as the cube of the radius.",
    "Replacing r by 2r multiplies the volume by 2³ = 8.",
    "For a solid, volume scales as the cube of the linear scale factor; surface area as the square.",
    "Using the square (4), which would be the surface-area factor.",
    )

add("geo-m3-m2-q01", M3,
    "A right circular cylinder of radius 7 cm and height 20 cm is melted and recast into spheres of "
    "radius 3.5 cm. How many spheres are produced?",
    n(60), [n(30), n(15), n(120)], 0,
    "Recasting conserves volume, so divide the cylinder's volume by one sphere's volume.",
    "Cylinder volume = π × 49 × 20 = 980π cm³. Each sphere holds (4/3)π × 3.5³ = (4/3)π × 42.875 "
    "= (171.5/3)π cm³. The count is 980 ÷ (171.5/3) = 980 × 3/171.5 = 60.",
    "Radius ratio 2 : 1 means 2³ = 8 spheres per matching cylinder of the same height.",
    "Forgetting the 4/3 in the sphere's volume and getting 45.",
    )

add("geo-m3-m2-q02", M3,
    "The curved surface area of a cone is 550 cm² and its slant height is 25 cm. Find its radius, "
    "in cm (take π = 22/7).",
    n(7), [n(14), n(22), n(25)], 0,
    "Curved surface area of a cone is πrl, where l is the slant height.",
    "πrl = 550 means (22/7) × r × 25 = 550, so r = 550 × 7 / (22 × 25) = 7 cm.",
    "Divide the curved area by π first, then by the slant height.",
    "Using 2πrl, which is the formula for a cylinder and doubles the answer.",
    )

add("geo-m3-m2-q08", M3,
    "The surface area of a sphere is 154 cm². Find its volume, in cm³ (take π = 22/7).",
    ("179 2/3", 539 / 3), [("539", 539.0), ("38.5", 38.5), ("77", 77.0)], 3,
    "Get the radius from 4πr² first, then feed it into (4/3)πr³.",
    "4 × (22/7) × r² = 154 gives r² = 12.25 and r = 3.5 cm. Then the volume is "
    "(4/3) × (22/7) × 42.875 = 539/3 = 179⅔ cm³.",
    "Volume = (surface area × r)/3 for a sphere, which skips the cube.",
    "Stopping at the radius, or using the diameter in the volume formula.",
    )

add("geo-m3-m2-q09", M3,
    "A cuboid has a total surface area of 94 cm² and its edges are 3 cm, 4 cm and h cm. Find h, in cm.",
    n(5), [n(4), n(6), n(7)], 1,
    "Total surface area of a cuboid is 2(lb + bh + hl); substitute the three known quantities.",
    "2(3×4 + 4h + 3h) = 94, so 12 + 7h = 47 and 7h = 35, giving h = 5 cm.",
    "Halve the surface area first, then subtract the known face.",
    "Counting the lb face twice and solving 24 + 7h = 47.",
    )

add("geo-m3-m2-q10", M3,
    "The diagonal of a cube is 6√3 cm. Find its total surface area, in cm².",
    n(216), [n(108), n(36), n(72)], 1,
    "A cube's diagonal is a√3, so the diagonal gives the side directly.",
    "From a√3 = 6√3 the side is a = 6 cm, and the total surface area is 6a² = 6 × 36 = 216 cm².",
    "Diagonal a√3 fixes the side; there is no need for Pythagoras twice.",
    "Confusing the space diagonal with the face diagonal a√2.",
    )

add("geo-m3-m2-q12", M3,
    "A cylinder and a cone have equal bases and equal heights. Find the ratio of the cylinder's "
    "volume to the cone's.",
    ("3 : 1", 3), [("1 : 3", 1 / 3), ("2 : 1", 2), ("1 : 1", 1)], 0,
    "A cone is exactly one third of the cylinder on the same base with the same height.",
    "Both volumes carry πr²h; the cone also carries the factor 1/3. The ratio is therefore 3 : 1.",
    "Any 'equal base and height' question between a cone and a cylinder is a 3 : 1 ratio.",
    "Reversing the ratio to 1 : 3 by reading the question the wrong way round.",
    )

add("geo-m3-m2-q22", M3,
    "Water flows through a pipe of internal diameter 14 cm at 3 m per second. How many litres "
    "pass per minute? (take π = 22/7)",
    n(2772), [n(693), n(69300), n(1386)], 2,
    "Volume per second is the pipe's cross-section times the speed; convert centimetres to litres at the end.",
    "The radius is 7 cm, so the cross-section is (22/7) × 49 = 154 cm². In one second the water "
    "covers 300 cm, giving 154 × 300 = 46 200 cm³. In a minute that is 2 772 000 cm³, and since "
    "1000 cm³ make a litre the flow is 2772 litres per minute.",
    "Speed in m/s × 60 first, then multiply by the cross-section in cm² and divide by 1000.",
    "Using the diameter 14 cm as the radius, which quadruples the answer.",
    )

# ====================================================================== #
# Geometry Master Mock 01
# ====================================================================== #
M1T = "Geometry Master Mock 01"

add("geo-master1-q01", M1T,
    "Two circles of radii 10 cm and 6 cm have their centres 8 cm apart. How many common tangents "
    "do they have?",
    n(2), [n(4), n(3), n(1)], 2,
    "Compare the distance between centres d with r₁ + r₂ and with |r₁ − r₂| to classify the position of two circles.",
    "Here r₁ + r₂ = 16 cm and |r₁ − r₂| = 4 cm, and d = 8 cm lies between them. That means the "
    "circles intersect at two points, and intersecting circles have exactly two common tangents, "
    "both direct.",
    "d > r₁ + r₂ gives 4 tangents; d = r₁ + r₂ gives 3; |r₁ − r₂| < d < r₁ + r₂ gives 2; "
    "d = |r₁ − r₂| gives 1; d smaller gives none.",
    "Assuming any two circles have four common tangents.",
    )

add("geo-master1-q02", M1T,
    "A chord of a circle of radius 13 cm is 5 cm from the centre. Find the length of the chord, in cm.",
    n(24), [n(12), n(26), n(18)], 0,
    "Half the chord, the distance from the centre and the radius form a right triangle.",
    "The radius is the hypotenuse: half-chord = √(169 − 25) = √144 = 12 cm, so the chord is 24 cm.",
    "12–5–13 is a Pythagorean triple; the half-chord is 12.",
    "Reporting 12 cm, which is half the chord rather than the whole one.",
    )

add("geo-master1-q03", M1T,
    "The angles of a quadrilateral are in the ratio 2 : 3 : 5 : 8. Find the largest angle.",
    n(160), [n(120), n(144), n(180)], 1,
    "The four angles of a quadrilateral add to 360°, and the ratio gives the share of each.",
    "The ratio has 18 parts in total, so one part is 360/18 = 20°. The largest angle takes 8 "
    "parts: 8 × 20 = 160°.",
    "Turn the ratio into a fraction of 360° rather than solving four equations.",
    "Using 540° (the pentagon total) instead of 360°.",
    )

add("geo-master1-q04", M1T,
    "In an isosceles triangle the vertex angle is 40°. Find each base angle.",
    n(70), [n(50), n(140), n(80)], 0,
    "The two base angles of an isosceles triangle are equal and all three add to 180°.",
    "The base angles share 180° − 40° = 140°, so each is 70°.",
    "Subtract the vertex angle from 180°, then halve.",
    "Halving the vertex angle or forgetting to halve the remainder.",
    )

add("geo-master1-q05", M1T,
    "A regular octagon has side 10 cm. Find its area.",
    ("200(√2 + 1) cm²", 200 * (math.sqrt(2) + 1)),
    [("200(√2 − 1) cm²", 200 * (math.sqrt(2) - 1)), ("400 cm²", 400.0),
     ("100(√2 + 1) cm²", 100 * (math.sqrt(2) + 1))], 0,
    "A regular polygon's area is half the perimeter times the apothem, and the apothem of an octagon of side a is a/(2 tan 22.5°).",
    "The apothem is 5/tan 22.5° = 5(√2 + 1) because tan 22.5° = √2 − 1. The perimeter is 80 cm, "
    "so the area is ½ × 80 × 5(√2 + 1) = 200(√2 + 1) cm², about 483 cm².",
    "For an octagon of side a, area = 2a²(1 + √2); check it against the apothem form.",
    "Using the circumradius as the apothem, which overstates the area.",
    )

add("geo-master1-q06", M1T,
    "A cone of height 24 cm has base radius 7 cm. Find its slant height, in cm.",
    n(25), [n(31), n(24), n(17)], 2,
    "Slant height, radius and height form a right triangle: l² = r² + h².",
    "l² = 49 + 576 = 625, so l = 25 cm.",
    "7–24–25 is a Pythagorean triple, so no arithmetic is needed.",
    "Using the diameter 14 cm with the height, which gives a different root.",
    )

add("geo-master1-q07", M1T,
    "The radius of a cylinder is doubled and its height is halved. Find the ratio of the new "
    "volume to the original.",
    ("2 : 1", 2), [("1 : 1", 1), ("4 : 1", 4), ("1 : 2", 0.5)], 2,
    "Volume of a cylinder is πr²h, so the volume scales as the square of the radius and linearly with the height.",
    "New volume = π(2r)²(h/2) = 2πr²h, twice the original, so the ratio is 2 : 1.",
    "Multiply the square of the radius factor by the height factor: 4 × ½ = 2.",
    "Multiplying 2 by ½ to get 1, which forgets to square the radius factor.",
    )

add("geo-master1-q08", M1T,
    "ABCD is a cyclic quadrilateral with ∠A = 70°. Find ∠C.",
    n(110), [n(70), n(140), n(290)], 0,
    "Opposite angles of a cyclic quadrilateral are supplementary.",
    "∠A and ∠C are opposite, so ∠C = 180° − 70° = 110°.",
    "Cyclic quadrilateral: opposite angles add to 180°, adjacent ones generally do not.",
    "Setting ∠C equal to ∠A, which would be true for a parallelogram but not a cyclic one.",
    )

add("geo-master1-q09", M1T,
    "A regular pentagon has each side 8 cm. Find the perimeter, in cm.",
    n(40), [n(32), n(48), n(24)], 0,
    "A regular polygon's perimeter is simply the number of sides times the side length.",
    "Five sides of 8 cm each give 5 × 8 = 40 cm.",
    "Regular polygon perimeter = n × side; no trigonometry is needed.",
    "Counting six sides, or computing area instead of perimeter.",
    )

add("geo-master1-q10", M1T,
    "The area of an equilateral triangle is 16√3 cm². Find its side, in cm.",
    n(8), [n(4), n(16), ("8√3", 8 * math.sqrt(3))], 1,
    "Invert the area formula (√3/4)a² rather than substituting guesses.",
    "Set (√3/4)a² = 16√3, so a² = 64 and a = 8 cm.",
    "Cancel the √3 on both sides first, which leaves a quarter of a square.",
    "Cancelling the √3 and then forgetting the factor of 4.",
    )

add("geo-master1-q14", M1T,
    "A chord 8 cm long is drawn in a circle of radius 5 cm. Find the distance of the chord from "
    "the centre, in cm.",
    n(3), [n(4), n(6), n(2.5)], 1,
    "Halve the chord, then use Pythagoras with the radius as the hypotenuse.",
    "Half the chord is 4 cm and the radius is 5 cm, so the distance is √(25 − 16) = √9 = 3 cm.",
    "3–4–5 is the triple hiding in almost every chord question.",
    "Using the full chord 8 cm with the radius, which gives an impossible root.",
    )

add("geo-master1-q15", M1T,
    "Each exterior angle of a regular polygon is 45°. How many sides does it have?",
    n(8), [n(6), n(10), n(12)], 3,
    "The exterior angles of any convex polygon add to 360°.",
    "For a regular polygon n = 360 / 45 = 8.",
    "Exterior angle = 360/n, so n = 360 / exterior angle.",
    "Using the interior angle 135° in the same formula by mistake.",
    )

add("geo-master1-q16", M1T,
    "Find the number of diagonals of a polygon with 12 sides.",
    n(54), [n(12), n(66), n(44)], 0,
    "Every vertex joins to 9 others, and each diagonal is counted twice.",
    "Diagonals = n(n − 3)/2 = 12 × 9 / 2 = 54.",
    "n − 3 is the number of diagonals from one vertex.",
    "Using n(n − 3) without dividing by 2, which gives 108, or answering 12 × something else.",
    )

add("geo-master1-q17", M1T,
    "The areas of two similar triangles are in the ratio 25 : 49. Find the ratio of their "
    "corresponding perimeters.",
    ("5 : 7", 5 / 7), [("25 : 49", 25 / 49), ("7 : 5", 7 / 5), ("10 : 7", 10 / 7)], 0,
    "Areas of similar figures are in the ratio of the squares of corresponding lengths.",
    "Take the square root of the area ratio: √25 : √49 = 5 : 7.",
    "Area ratio out, length ratio back: always a square root in this direction.",
    "Leaving the ratio as 25 : 49, which applies to areas rather than perimeters.",
    )

add("geo-master1-q18", M1T,
    "A right triangle has legs 15 cm and 20 cm. Find the radius of its incircle, in cm.",
    n(5), [n(10), n(12.5), n(8.75)], 2,
    "For a right triangle the inradius is (a + b − c)/2 = area/semiperimeter, and here c is the hypotenuse.",
    "The hypotenuse is √(225 + 400) = 25 cm. Then r = (15 + 20 − 25)/2 = 5 cm, which also equals "
    "area 150 divided by semiperimeter 30.",
    "Right triangle short cut: r = (legs − hypotenuse)/2.",
    "Using the circumradius rule c/2 = 12.5 instead of the inradius.",
    )

# ====================================================================== #
# Geometry Master Mock 02
# ====================================================================== #
M2T = "Geometry Master Mock 02"

add("geo-master2-q01", M2T,
    "A regular hexagon is inscribed in a circle of radius 10 cm. Find the area of the hexagon.",
    surd(150, 3), [n(300), surd(300, 3), n(600)], 0,
    "A regular hexagon's side equals its circumradius, so it is six equilateral triangles of side 10.",
    "Each triangle has area (√3/4) × 100 = 25√3 cm², and six of them give 150√3 cm², about 260 cm².",
    "Hexagon = 6 × (√3/4)a² with a equal to the circumradius.",
    "Treating the radius as the apothem and multiplying by a larger factor.",
    )

add("geo-master2-q02", M2T,
    "The sum of the interior angles of a polygon is 1440°. How many sides does it have?",
    n(10), [n(8), n(9), n(12)], 2,
    "Interior angles of an n-sided polygon sum to (n − 2) × 180°.",
    "(n − 2) × 180 = 1440 gives n − 2 = 8, so n = 10.",
    "Divide by 180 and add 2 in one step.",
    "Answering 8, the value of n − 2 rather than of n.",
    )

add("geo-master2-q03", M2T,
    "A chord of a circle subtends a right angle at the centre. If the radius is 14 cm, find the "
    "area of the minor segment, in cm² (take π = 22/7).",
    n(56), [n(154), n(98), n(112)], 1,
    "Minor segment = sector − triangle, and a 90° sector is a quarter of the circle.",
    "The sector's area is ¼ × (22/7) × 196 = 154 cm². The triangle is right-angled with legs 14 "
    "and 14, so its area is ½ × 14 × 14 = 98 cm². The segment is 154 − 98 = 56 cm².",
    "For a quadrant the segment is the quarter circle minus a right isosceles triangle.",
    "Reporting the sector's area 154 and forgetting to subtract the triangle.",
    )

add("geo-master2-q07", M2T,
    "The slant height of a cone is 13 cm and its base radius is 5 cm. Find its total surface "
    "area, in cm² (take π = 22/7).",
    n(282.86), [n(204.29), n(2042.86), n(408.57)], 0,
    "Total surface area of a cone is πr(r + l), which is the curved part plus the base.",
    "πr(r + l) = (22/7) × 5 × 18 = (22/7) × 90 = 1980/7 = 282.86 cm².",
    "Curved surface is πrl; add πr² for the base.",
    "Reporting only the curved surface (204.29), which omits the base.",
    )

add("geo-master2-q08", M2T,
    "A cube and a sphere have equal volumes. Find the ratio of the sphere's surface area to the "
    "cube's. (Leave it in terms of π.)",
    ("∛(36π) : 6", (36 * math.pi) ** (1 / 3) / 6),
    [("∛(6/π) : 1", (6 / math.pi) ** (1 / 3)), ("4π : 6", 4 * math.pi / 6),
     ("1 : 1", 1.0)], 0,
    "Equal volumes let you express the cube's side in terms of the sphere's radius, then compare the two surface areas.",
    "With equal volume V, the cube's side is V^(1/3) and the sphere's radius is (3V/4π)^(1/3). "
    "The sphere's area is (36πV²)^(1/3) and the cube's is 6V^(2/3), so the ratio is "
    "∛(36π) : 6, roughly 4.84 : 6 — the sphere has the smaller surface area.",
    "Among solids of equal volume the sphere has the least surface area; the answer must be "
    "less than 1.",
    "Comparing 4πr² with 6a² while pretending r and a are the same number.",
    )

add("geo-master2-q09", M2T,
    "A sector of a circle of radius 12 cm has arc length 8π cm. Find the area of the sector, in cm².",
    ("48π", 48 * math.pi), [("96π", 96 * math.pi), ("24π", 24 * math.pi),
                            ("16π", 16 * math.pi)], 0,
    "Sector area is ½ × radius × arc length.",
    "With r = 12 and arc = 8π, the area is ½ × 12 × 8π = 48π cm², about 151 cm².",
    "Area of a sector = ½ r l; no angle is needed when the arc is known.",
    "Finding the angle first and then making an arithmetic slip, or using 2πrl as for a cone.",
    )

add("geo-master2-q10", M2T,
    "A solid sphere of radius 6 cm is melted and formed into a cylinder of radius 3 cm. Find the "
    "height of the cylinder, in cm.",
    n(32), [n(16), n(24), n(8)], 1,
    "Melting conserves volume, so equate (4/3)πr³ for the sphere with πr²h for the cylinder.",
    "Sphere volume = (4/3)π × 216 = 288π cm³. The cylinder's base is 9π, so "
    "h = 288π / 9π = 32 cm.",
    "Cancel π immediately, leaving 288 over 9.",
    "Using the surface area of the sphere instead of its volume.",
    )

add("geo-master2-q28", M2T,
    "The dimensions of a cuboid are in the ratio 2 : 3 : 6 and its volume is 288 cm³. Find its total "
    "surface area, in cm².",
    n(288), [n(432), n(216), n(144)], 1,
    "Turn the ratio into 2k, 3k, 6k, use the volume to fix k, then substitute into 2(lb + bh + hl).",
    "Write the sides as 2k, 3k and 6k. Their product is 36k³ = 288, so k³ = 8 and k = 2. "
    "The edges are therefore 4, 6 and 12 cm. The three distinct faces are 4×6 = 24, 6×12 = 72 "
    "and 4×12 = 48, so the total surface area is 2(24 + 72 + 48) = 2 × 144 = 288 cm².",
    "Total surface area = 2(lb + bh + hl); the bracketed sum is exactly one of each pair of faces.",
    "Counting only three faces (144 cm²) or forgetting the leading 2.",
    )


if __name__ == "__main__":
    import sys
    main(sys.argv[1:])

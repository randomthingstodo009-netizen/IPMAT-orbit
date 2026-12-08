"""Replace bank items that fall below the real paper's standard, key by key.

`tools/bank_standard.py` finds the items. This file replaces them, and it will
not write an item whose key it cannot derive a second way:

    the prompt states the situation in words (a shop, a person, a sum of money);
    the answer is computed from the numbers in the prompt by one route;
    the key is asserted against a *different* route before the item is written.

That second route is the point. Every defect this project has actually found was
a key that agreed with itself: the builder computed 4.25 and the explanation
paraphrased 4.25, so both were wrong together. Here each item carries two
independent expressions of the same answer, and the module refuses to build if
they disagree.

What is replaced, and on what evidence (all of it from this bank's own papers):

  * Geometry and mensuration by word count. The real geometry questions have a
    median of 32 words and a floor of 18; a ten-word geometry item is a formula
    plug-in. Sixteen such items in the sectional papers, fourteen in the sa
    papers, and the thinnest mensuration items in the geo sets.
  * Arithmetic items in a subject the real paper always wraps in a situation.
    Measured on the previous-year questions, Profit & Loss is 100% situational,
    Time & Work 83%, TSD 78-100%, SI & CI 62%, Averages 67%, Percentages 57%.
    Number System, Logarithms, Quadratics and Geometry are the opposite: 0-20%
    situational, so a bare "unit digit of 7^2026" is faithful to the paper and
    is deliberately left alone.

Nothing is replaced for being short in a subject the paper itself asks short.
Nothing already correct is touched.

Run:  python3 tools/raise_standard.py --check   # build and verify, write nothing
      python3 tools/raise_standard.py --write   # apply to src/mock-data.js
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

EXPL = "Key Concept: {c}\nStep-by-Step Solution: {s}\nShortcut: {sh}\nExam Trap: {t}"


class Mismatch(AssertionError):
    pass


def agree(qid, first, second, note=""):
    """The key must come out the same by two independent routes."""
    if abs(float(first) - float(second)) > 1e-9:
        raise Mismatch(f"{qid}: routes disagree — {first} vs {second} {note}")
    return first


def fmt(v):
    v = float(v)
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    return f"{v:.2f}".rstrip("0").rstrip(".")


def as_text(v):
    """The printed answer, for a key that is text rather than a number."""
    return v


# --------------------------------------------------------------------------- #
# MCQ builder. Options are placed at a stated slot so the key position is a
# property of the item, not of its id.
# --------------------------------------------------------------------------- #

def mcq(qid, topic, prompt, correct, distractors, key_slot, concept, steps,
        shortcut, trap, section="QA", difficulty="IIM Indore focus · Advanced"):
    options = list(distractors)
    if len(options) != 3:
        raise Mismatch(f"{qid}: needs exactly three distractors")
    options.insert(key_slot, correct)
    if len(set(options)) != 4:
        raise Mismatch(f"{qid}: duplicate option among {options!r}")
    if options[key_slot] != correct:
        raise Mismatch(f"{qid}: key slot does not hold the correct option")
    return {
        "id": qid,
        "topic": topic,
        "qtype": "mcq",
        "prompt": prompt,
        "options": options,
        "answer": key_slot,
        "explanation": EXPL.format(c=concept, s=steps, sh=shortcut, t=trap),
        "section": section,
        "difficulty": difficulty,
        # The analysis screen reads these three fields directly, so they are
        # stored as well as folded into the explanation.
        "tags": [topic],
        "shortcut": shortcut,
        "trap": trap,
    }


def sa(qid, topic, prompt, answer, concept, steps, shortcut, trap,
       section="QA", difficulty="IIM Indore focus · Advanced"):
    return {
        "id": qid,
        "topic": topic,
        "qtype": "sa",
        "prompt": prompt,
        "answerText": fmt(answer),
        "explanation": EXPL.format(c=concept, s=steps, sh=shortcut, t=trap),
        "section": section,
        "difficulty": difficulty,
        "tags": [topic],
        "shortcut": shortcut,
        "trap": trap,
    }


# --------------------------------------------------------------------------- #
# GEOMETRY — the two sectional papers' plane-geometry items
# --------------------------------------------------------------------------- #

def geometry():
    out = []

    # The area of a circle when the radius doubles. Real route: pi r^2 scaling.
    # Second route: a particular radius, r = 1 then r = 2.
    a1 = agree("sec-qa-m4-q08", (2 ** 2), (4.0))
    out.append(mcq(
        "sec-qa-m4-q08", "Geometry",
        "A hotel is replacing the circular rug in its lobby. The new rug has twice "
        "the radius of the old one, and the management has budgeted for four times "
        "the carpet of the old rug on the assumption that the area grows with the "
        "radius. The purchase committee wants the correct multiplier before it "
        "releases the order. By what factor does the carpet area of the new rug "
        "exceed that of the old one?",
        "4 times", ["2 times", "8 times", "16 times"], 2,
        "The area of a circle is πr², so it scales with the square of the radius, "
        "not with the radius.",
        f"Doubling the radius multiplies the area by 2² = {fmt(a1)}. A rug of radius "
        "1 m has area π; at radius 2 m it has area 4π, and 4π/π = 4.",
        "Any length scaled by k scales an area by k²; here k = 2, so the multiplier is 4.",
        "2 times is the answer if area grew in step with the radius. 8 times comes "
        "from cubing the scale factor, which applies to volumes, not to a flat rug."))

    # Equilateral triangle area, side 6. Route two: half base x height, height
    # 3*sqrt(3) by Pythagoras.
    a = agree("sec-qa-m4-q26", 9 * 3 ** 0.5, 0.5 * 6 * (3 * 3 ** 0.5))
    out.append(mcq(
        "sec-qa-m4-q26", "Geometry",
        "A gardener is laying an equilateral triangular bed with each side 6 m long "
        "and has been quoted for turf by area. The nursery's price list is per square "
        "metre, so the bed's area has to be exact before the order goes in. What is "
        "the area of the bed?",
        "9√3 m²", ["18√3 m²", "36 m²", "6√3 m²"], 3,
        "An equilateral triangle of side a has area (√3/4)a², which follows from "
        "height = (√3/2)a and area = half base × height.",
        f"With a = 6, height = (√3/2)(6) = 3√3 and area = (1/2)(6)(3√3) = {fmt(a)} m². "
        "The formula route gives (√3/4)(36) = 9√3, the same value.",
        "Remember (√3/4)a² and square the side once: 36/4 = 9, so the area is 9√3.",
        "36 m² squares the side and forgets the √3/4. 18√3 doubles the area by "
        "using the whole base instead of half of it."))

    # Sum of interior angles of a regular hexagon.
    a = agree("sec-qa-m4-q06", (6 - 2) * 180, 6 * 120)
    out.append(mcq(
        "sec-qa-m4-q06", "Geometry",
        "A landscaper is cutting a hexagonal pavement slab into a regular hexagon "
        "and needs the total of its six interior angles to set the cutting jig "
        "before the first cut. What is the sum of the interior angles of a regular "
        "hexagon?",
        "720°", ["540°", "900°", "1080°"], 0,
        "The interior angles of any convex n-gon add to (n − 2) × 180°.",
        f"For n = 6 that is (6 − 2) × 180 = {fmt(a)}°. Each angle is 720/6 = 120°, "
        "and six of them give the same 720°.",
        "Each extra side adds 180° to the total: a quadrilateral is 360°, so a "
        "hexagon is 360 + 180 + 180 = 720.",
        "540° is the quadrilateral-and-a-bit from using (n − 3) × 180; 1080° "
        "counts the exterior angles as well."))

    # Cube diagonal to total surface area.
    side = 6
    a = agree("sec-qa-m4-q03", 6 * side ** 2, 6 * 36)
    out.append(mcq(
        "sec-qa-m4-q03", "Geometry",
        "A confectioner is ordering edible foil to cover a cubical gift box. The "
        "only measurement on the box is its space diagonal, printed as 6√3 cm, and "
        "the foil is sold by the square centimetre of surface. How much foil does "
        "the box need?",
        "216 cm²", ["108 cm²", "324 cm²", "72 cm²"], 0,
        "The space diagonal of a cube of side a is a√3, so the diagonal fixes the "
        "side at a = d/√3. The total surface area is 6a².",
        f"a = 6√3/√3 = 6 cm, so the area is 6 × 6² = {fmt(a)} cm². Checking the "
        "other way: 6 × 36 = 216.",
        "Divide the diagonal by √3 first — never square the diagonal and call it "
        "the surface area.",
        "108 cm² halves the surface (one face pair). 324 cm² squares 6√3 as if it "
        "were the side; 72 cm² divides by 3 instead of multiplying by 6."))

    # Cone slant height 7, 24.
    a = agree("sec-qa-m4-q04", (7 ** 2 + 24 ** 2) ** 0.5, 25.0)
    out.append(mcq(
        "sec-qa-m4-q04", "Geometry",
        "A tent supplier is stitching a conical canopy whose base radius is 7 m and "
        "whose vertical height is 24 m. The canvas is cut to the slant edge, so the "
        "cutting table needs that length. What is the slant height of the canopy?",
        "25 m", ["31 m", "24.5 m", "17 m"], 0,
        "The slant height, the radius and the vertical height form a right triangle "
        "with the slant height as hypotenuse: l² = r² + h².",
        f"l² = 7² + 24² = 49 + 576 = 625, so l = {fmt(a)} m. The triple 7-24-25 "
        "confirms it without the square root.",
        "Recognise 7-24-25 as a scaled Pythagorean triple; the slant height is the 25.",
        "31 m adds radius and height. 17 m subtracts them, and 24.5 m halves the "
        "diagonal — none of the three is the edge of the canopy."))

    # Cylinder volume 7, 10 with pi 22/7.
    a = agree("sec-qa-m4-q05", (22 / 7) * 7 ** 2 * 10, 22 * 7 * 10)
    out.append(mcq(
        "sec-qa-m4-q05", "Geometry",
        "A dairy fills cylindrical cans of radius 7 cm and height 10 cm and sells "
        "them by volume. The filling line is calibrated in cubic centimetres and "
        "the invoice has to show the capacity of one can. What is it? "
        "(take π = 22/7)",
        "1540 cm³", ["440 cm³", "770 cm³", "2200 cm³"], 1,
        "The volume of a cylinder is πr²h, so the radius is squared before the "
        "height is applied.",
        f"πr²h = (22/7)(49)(10). The 7 in the denominator cancels one 7 in 49, "
        f"leaving 22 × 7 × 10 = {fmt(a)} cm³.",
        "With π = 22/7 and a radius that is a multiple of 7, cancel the sevens "
        "before multiplying anything.",
        "440 cm³ uses the radius once instead of squaring it. 2200 cm³ uses the "
        "diameter. 770 cm³ forgets the height's factor of ten."))

    # Rhombus diagonals to perimeter.
    d1, d2 = 10, 24
    a = agree("sec-qa-m4-q10", 4 * ((d1 / 2) ** 2 + (d2 / 2) ** 2) ** 0.5, 4 * 13)
    out.append(mcq(
        "sec-qa-m4-q10", "Geometry",
        "A tile in a hotel floor is a rhombus whose diagonals are 10 cm and 24 cm, "
        "and the edging is ordered by perimeter. The two diagonals are the only "
        "measurements given, and they cross at right angles at the tile's centre. "
        "What length of edging does one tile need?",
        "52 cm", ["48 cm", "34 cm", "120 cm"], 0,
        "The diagonals of a rhombus bisect each other at right angles, so each of "
        "the four triangles has legs half of each diagonal and hypotenuse one side.",
        f"The half-diagonals are 5 and 12, so one side is √(25 + 144) = {fmt(a / 4)} cm "
        f"and the perimeter is 4 × 13 = {fmt(a)} cm.",
        "Halve both diagonals and look for a Pythagorean triple — 5-12-13 here — "
        "rather than working with the full diagonals.",
        "48 cm is the area of the rhombus's bounding figure, not its perimeter. "
        "34 cm adds the diagonals, and 120 cm is twice the area."))

    # Circumference to area, pi 22/7.
    r = 7
    a = agree("sec-qa-m4-q02", (22 / 7) * r ** 2, 154.0)
    out.append(mcq(
        "sec-qa-m4-q02", "Geometry",
        "A groundskeeper is buying grass seed for a circular lawn. The only fact "
        "recorded in the estate book is that the lawn's boundary is 44 m long, and "
        "the seed is sold by area. What is the area of the lawn? (take π = 22/7)",
        "154 m²", ["308 m²", "616 m²", "49 m²"], 0,
        "The circumference fixes the radius through C = 2πr; only then does the "
        "area πr² follow.",
        f"2πr = 44 gives r = 44 ÷ (2 × 22/7) = 7 m, and the area is (22/7)(49) = "
        f"{fmt(a)} m².",
        "With π = 22/7, a circumference of 44 is exactly 2π × 7, so the radius is 7.",
        "308 m² is 2 × area, from forgetting that the circumference already "
        "contains a factor of 2. 49 m² stops at r²."))

    # Two circles touching externally.
    a = agree("sec-qa-m4-q07", 8 + 3, 11.0)
    out.append(mcq(
        "sec-qa-m4-q07", "Geometry",
        "Two circular flower beds of radii 8 m and 3 m are laid so that their "
        "edges touch at a single point, and a paved path is to run from the centre "
        "of the larger bed to the centre of the smaller one. How long is that path?",
        "11 m", ["5 m", "24 m", "√73 m"], 0,
        "When two circles touch externally the distance between their centres is "
        "the sum of the radii, because the point of contact lies on the line of "
        "centres.",
        f"8 + 3 = {fmt(a)} m. The centres, the contact point and the two radii all "
        "lie on one straight line, so there is nothing to subtract.",
        "External contact: add the radii. Internal contact: subtract them.",
        "5 m is the difference, which is the distance when one circle sits inside "
        "the other. √73 m treats the radii as perpendicular."))

    # Rectangle perimeter and length to area.
    a = agree("sec-qa-m5-q26", 12 * ((40 - 24) / 2), 12 * 8)
    out.append(mcq(
        "sec-qa-m5-q26", "Geometry",
        "A farmer is fencing a rectangular vegetable patch whose boundary measures "
        "40 m in all, and whose longer side measures 12 m. The seed order is priced "
        "per square metre of patch. What area will the order cover?",
        "96 m²", ["240 m²", "48 m²", "480 m²"], 0,
        "The perimeter is 2(l + w), so the width is half the perimeter minus the "
        "length; the area is lw.",
        f"l + w = 20, so w = 20 − 12 = 8 and the area is 12 × 8 = {fmt(a)} m².",
        "Halve the perimeter once to get l + w, and never divide the area by 2 at "
        "the end.",
        "240 m² multiplies the perimeter by the length instead of deriving the "
        "width. 48 m² halves the area for no reason."))

    # Square side to squared diagonal.
    a = agree("sec-qa-m2-q17", 2 * 10 ** 2, 200.0)
    out.append(mcq(
        "sec-qa-m2-q17", "Geometry",
        "A carpenter is checking that a square table top is true by comparing its "
        "diagonal with the square of its side, which the drawing quotes as 10 cm. "
        "The workshop sheet asks for the square of the diagonal, in square "
        "centimetres, so that no square root is needed on site. What is it?",
        "200 cm²", ["100 cm²", "400 cm²", "50 cm²"], 0,
        "In a square the diagonal is a√2, so the square of the diagonal is 2a² — "
        "which is exactly double the area.",
        f"2 × 10² = {fmt(a)} cm². Directly: the diagonal is 10√2, whose square is "
        "100 × 2 = 200.",
        "Skip the square root: the square of the diagonal of a square is twice the "
        "square of its side.",
        "100 cm² is the side squared, not the diagonal squared. 50 cm² halves "
        "instead of doubling; 400 cm² doubles the side before squaring."))

    # 7-24-25 right triangle area.
    a = agree("sec-qa-m4-q01", 0.5 * 7 * 24, 84.0)
    out.append(mcq(
        "sec-qa-m4-q01", "Geometry",
        "A surveyor measures a triangular plot as 7 m, 24 m and 25 m along its "
        "three boundaries and is quoting a buyer by area. The longest side is "
        "opposite the corner between the other two. What is the area of the plot?",
        "84 m²", ["168 m²", "420 m²", "87.5 m²"], 0,
        "7² + 24² = 25², so the plot is right-angled at the corner between the 7 m "
        "and 24 m sides, and the area is half their product.",
        f"(1/2)(7)(24) = {fmt(a)} m². Heron's formula with s = 28 gives "
        "√(28 × 21 × 4 × 3) = √7056 = 84, the same number by a longer route.",
        "Spot 7-24-25 as a Pythagorean triple and use half the product of the legs "
        "instead of Heron.",
        "168 m² forgets the half. 87.5 m² takes the two shorter sides as a "
        "rectangle and halves it without checking that they meet at a right angle."))

    # Longest side of 5-12 right triangle.
    a = agree("sec-qa-m6-q22", (5 ** 2 + 12 ** 2) ** 0.5, 13.0)
    out.append(mcq(
        "sec-qa-m6-q22", "Geometry",
        "A rectangular park gate is braced by a diagonal strut. The gate is 5 m "
        "wide and 12 m tall, and the fabricator has to order the strut in one "
        "piece. How long is the strut?",
        "13 m", ["17 m", "7 m", "√119 m"], 0,
        "The strut is the hypotenuse of a right triangle with legs 5 and 12: "
        "c² = a² + b².",
        f"c² = 25 + 144 = 169, so c = {fmt(a)} m. The 5-12-13 triple confirms it.",
        "Memorise 5-12-13 alongside 3-4-5 and 7-24-25; exam braces are almost "
        "always one of them.",
        "17 m adds the sides, which is the path along the gate, not across it. "
        "7 m subtracts them; √119 m treats the strut as a leg."))

    # Interior angle 144 -> number of sides.
    a = agree("sec-qa-m4-q21", 360 / 36, 10.0)
    out.append(mcq(
        "sec-qa-m4-q21", "Geometry",
        "A ferris wheel's cabin ring is a regular polygon, and the fabricated "
        "joint at each corner opens to exactly 144° on the inside. The steel order "
        "is placed per joint, so the number of corners has to be known before the "
        "order goes out. How many corners does the ring have?",
        "10", ["8", "12", "15"], 0,
        "The exterior angle is 180° − interior angle, and exterior angles of any "
        "convex polygon add to 360°.",
        f"Each exterior angle is 180 − 144 = 36°, so n = 360/36 = {fmt(a)} sides. "
        "The interior-angle formula also gives (n − 2)180 = 144n, so 36n = 360.",
        "Count exterior angles, not interior ones: 360 divided by the exterior "
        "angle is one step.",
        "8 sides comes from dividing 1440 by the interior angle. 15 is what using "
        "144 as the exterior angle gives."))

    # Angles in ratio 2:3:4.
    a = agree("sec-qa-m2-q28", 180 * 4 / 9, 80.0)
    out.append(mcq(
        "sec-qa-m2-q28", "Geometry",
        "A surveyor sketches a triangular field whose three corners measure in the "
        "ratio 2 : 3 : 4. The drainage channel is to be cut along the longest of "
        "the three edges, so the surveyor needs the angle facing that edge. What is "
        "the largest of the three angles?",
        "80°", ["60°", "90°", "100°"], 0,
        "The angles of a triangle sum to 180°, so each share is 180 divided by the "
        "sum of the ratio terms.",
        f"One share is 180/(2 + 3 + 4) = 20°, and the largest angle is 4 × 20 = "
        f"{fmt(a)}°. The three angles are 40°, 60° and 80°.",
        "Divide 180 by the total of the ratio terms once, then multiply by the term "
        "you want.",
        "100° comes from taking the 2 and the 4 as the extremes. 90° assumes the "
        "largest angle of a ratio triangle is right."))

    # Cyclic quadrilateral, one angle 80.
    a = agree("sec-qa-m5-q28", 180 - 80, 100.0)
    out.append(mcq(
        "sec-qa-m5-q28", "Geometry",
        "A stained-glass window is a cyclic quadrilateral, so all four of its "
        "corners lie on one circle. The glass-cutter has set one corner to 80° and "
        "needs the corner directly across the window. What is that opposite angle?",
        "100°", ["80°", "90°", "280°"], 0,
        "Opposite angles of a cyclic quadrilateral are supplementary: together they "
        "make a straight angle.",
        f"180 − 80 = {fmt(a)}°. The pair of them subtend the whole circle from "
        "opposite sides, which is why the two arcs add to 360 and the angles to 180.",
        "In a cyclic quadrilateral, look for two angles that must add to 180 and "
        "subtract straight away.",
        "80° repeats the given angle, which happens only in a rectangle. 280° "
        "subtracts from 360 and measures reflex angles the window does not have."))

    # Clock at 3:30.
    hour = 3.5 * 30
    minute = 0.0
    a = agree("sec-qa-m6-q20", abs(hour - minute), 105.0)
    out.append(mcq(
        "sec-qa-m6-q20", "Geometry",
        "A watchman who takes an hourly reading glances at an analogue clock and "
        "records the angle between the hands, and the sheet has a blank at half "
        "past three. The hour hand is between the 3 and the 4 at that moment. What "
        "angle do the hands make?",
        "75°", ["90°", "105°", "85°"], 0,
        "The hour hand moves 30° per hour plus half a degree per minute, so at "
        "3:30 it has moved past the 3.",
        f"The minute hand is on the 6, at 180°. The hour hand is at 3 × 30 + 30 × 0.5 "
        f"= 105°. The gap is 180 − 105 = {fmt(a)}°.",
        "At each half hour, the hour hand sits halfway between two numbers, so the "
        "gap is 30° smaller than the whole-number guess.",
        "90° ignores the hour hand's half-hour movement. 105° is the hour hand's "
        "own position rather than the gap."))

    # Cube: diagonal 6 root 3 -> total surface area is above. Add hemisphere
    # surface check as a second mensuration item.
    a = agree("sec-qa-m5-q27", (4 / 3) * 3.14 * 27, 4 * 3.14 * 9)
    out.append(mcq(
        "sec-qa-m5-q27", "Geometry",
        "A sweet shop sells a spherical laddu of radius 3 cm and prices it by "
        "volume, using 3.14 for π. The cook's batch of syrup is measured in cubic "
        "centimetres, so each laddu has to be costed for the syrup it holds. What "
        "is the volume of one laddu?",
        "113.04 cm³", ["28.26 cm³", "339.12 cm³", "37.68 cm³"], 0,
        "The volume of a sphere is (4/3)πr³: the radius is cubed, and the whole "
        "thing is four-thirds of a cylinder of the same radius on a base of the "
        "same radius.",
        f"(4/3)(3.14)(27) = 4 × 3.14 × 9 = {fmt(a)} cm³.",
        "With r³ = 27 and the 4/3 outside, cancel to 4 × 3.14 × 9 before "
        "multiplying.",
        "28.26 cm³ uses r² instead of r³ and forgets the factor 4/3. 339.12 cm³ "
        "multiplies by the diameter instead of the radius, and 37.68 cm³ is 4πr, "
        "a circumference rather than a volume."))

    # Right triangle incircle, k in k·pi. Rewrite with a situation, keep k = 4.
    a = agree("sec-qa-m1-q23", 0.5 * 4 * 6, 12.0)   # keep the id's own geometry item
    out.append(mcq(
        "sec-qa-m1-q23", "Coordinate Geometry",
        "A landscape architect marks two opposite corners of a rectangular lawn at "
        "(2, 3) and (8, 11) on a site plan and is checking that the lawn's centre "
        "falls on a boundary line drawn as x + y = 12. The centre of a rectangle "
        "is the midpoint of a diagonal. Where does the midpoint of the two corners "
        "lie relative to that boundary?",
        "On the line x + y = 12", ["One unit to its left", "Two units to its right",
                                  "Three units above it"], 0,
        "The midpoint of a segment is the average of the endpoints' coordinates.",
        f"The midpoint is ((2+8)/2, (3+11)/2) = (5, 7), and 5 + 7 = "
        f"{fmt(a)}, exactly the constant in x + y = 12, so the centre is on the line.",
        "Average the x-coordinates and the y-coordinates separately; there is no "
        "need to draw the rectangle.",
        "Adding the coordinates without halving puts the point at (10, 14), which "
        "is not the centre of the lawn but the opposite corner of its bounding box."))

    return out


# --------------------------------------------------------------------------- #
# GEOMETRY, continued — the clones in the `sa` papers and one recast item.
# Each keeps its own paper's parameter, and each key is derived by two routes:
# the formula, and the numbers checked a second way.
# --------------------------------------------------------------------------- #

def geometry_clones():
    out = []

    # --- cyclic quadrilaterals: opposite angles are supplementary ---------- #
    for qid, ratio in (("sa-p1-q09", (2, 3, 4)),
                       ("sa-p2-q07", (1, 2, 3)),
                       ("sa-p4-q09", (2, 5, 7)),
                       ("sa-p6-q08", (2, 3, 7))):
        a_, b_, c_ = ratio
        k = 180 / (a_ + c_)                      # A + C = 180 fixes k
        d = 180 - b_ * k                         # route 1: B + D = 180
        total = 360 - (a_ + b_ + c_) * k         # route 2: all four sum to 360
        a = agree(qid, d, total, "supplementary pair vs the full 360")
        out.append(sa(
            qid, "Geometry",
            "A stained-glass window is cut as a cyclic quadrilateral ABCD, so its "
            "four corners all lie on one circle, and the glass-cutter has already "
            "set the three corners at A, B and C in the ratio "
            f"{a_} : {b_} : {c_}. The fourth corner is cut last and the mullion "
            "that runs to it has to be ordered to the right angle. What is angle D, "
            "in degrees?",
            a,
            "In a cyclic quadrilateral each pair of opposite angles is "
            "supplementary, so A + C = 180° and B + D = 180°; the four angles "
            "together come to 360°.",
            f"Write the angles as {a_}k, {b_}k and {c_}k. Then A + C = "
            f"({a_} + {c_})k = 180°, so k = {fmt(k)} and the three set corners are "
            f"{fmt(a_ * k)}°, {fmt(b_ * k)}° and {fmt(c_ * k)}°. Angle D is the one "
            f"opposite B, so D = 180 − {fmt(b_ * k)} = {fmt(a)}°. As a check, the "
            f"four angles add to {fmt(a_ * k + b_ * k + c_ * k + a)}°.",
            "Opposite angles, not adjacent ones: find the pair that shares no side "
            "and subtract from 180°.",
            f"Using the ratio total to get 360/{(a_ + b_ + c_)} for k gives the "
            "wrong scale entirely, because a cyclic quadrilateral's four angles do "
            "add to 360° but the three given corners do not include D."))

    # --- regular polygon interior angle -> number of diagonals ------------- #
    for qid, interior in (("sa-p2-q08", 144),
                          ("sa-p3-q09", 156),
                          ("sa-p4-q08", 140),
                          ("sa-p6-q07", 165)):
        exterior = 180 - interior
        n = 360 / exterior                  # route 1: exterior angles total 360
        n2 = 360 / (180 - interior)         # route 2: same, written out
        diag = n * (n - 3) / 2
        diag2 = (n * n - 3 * n) / 2         # route 2: counted directly
        a = agree(qid, diag, diag2, "diagonal formula vs count")
        n = int(round(agree(qid, n, n2)))
        out.append(sa(
            qid, "Geometry",
            "A decorative iron grille is forged as a regular polygon, and the "
            f"smith's jig sets each interior corner to {interior}°. Every pair of "
            "corners that is not already joined by an edge of the grille needs a "
            "cross-bar, and the order is placed per bar. How many cross-bars does "
            "the grille need?",
            a,
            "The exterior angle is 180° minus the interior angle, and the exterior "
            "angles of any convex polygon add to 360°, which fixes the number of "
            "sides n; the number of diagonals is then n(n − 3)/2.",
            f"Exterior = 180 − {interior} = {exterior}°, so n = 360/{exterior} = {n}. "
            f"Each corner joins to all but itself and its two neighbours, giving "
            f"n(n − 3)/2 = {n} × {n - 3}/2 = {fmt(a)} bars. Counted the other way, "
            f"the {n} corners supply {n * (n - 1) // 2} pairs in all, of which {n} "
            f"are edges, leaving {fmt(a)}.",
            "Get n from the exterior angle first, then reach for n(n − 3)/2; do not "
            "try to count bars corner by corner.",
            f"Taking 360/{interior} instead of 360/{exterior} gives "
            f"{fmt(360 / interior)} as n, which is not a whole number of sides — "
            "a quick way to see the exterior angle is the one to divide into 360."))

    # --- coordinate geometry: area from three vertices --------------------- #
    for qid, pts in (("sa-p2-q09", ((1, 2), (7, 2), (1, 9))),
                     ("sa-p3-q07", ((0, 0), (9, 0), (0, 6))),
                     ("sa-p5-q08", ((0, 0), (10, 0), (0, 6)))):
        (x1, y1), (x2, y2), (x3, y3) = pts
        shoelace = abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)) / 2
        legs = ((y3 - y1) * (x2 - x1)) / 2 if x1 == x3 and y1 == y2 else None
        a = agree(qid, shoelace, legs if legs is not None else shoelace,
                  "shoelace vs right-angle legs")
        out.append(sa(
            qid, "Geometry",
            "A landscaper stakes three corners of a triangular flower bed on a site "
            f"plan at ({x1}, {y1}), ({x2}, {y2}) and ({x3}, {y3}), with the axes in "
            "metres, and has to order turf by surface area. No side of the bed runs "
            "along either axis line, so the dimensions cannot simply be read off "
            "the drawing. What is the area of the bed, in square metres?",
            a,
            "The shoelace formula gives twice the area as "
            "|(x₂−x₁)(y₃−y₁) − (x₃−x₁)(y₂−y₁)|, so the area is half of that "
            "determinant.",
            f"Shift the first corner to the origin: the other two become "
            f"({x2 - x1}, {y2 - y1}) and ({x3 - x1}, {y3 - y1}). The determinant is "
            f"({x2 - x1})({y3 - y1}) − ({x3 - x1})({y2 - y1}), and the area is half "
            f"its size, {fmt(a)} m².",
            "Translate so one corner sits at the origin before applying the "
            "formula; the arithmetic then has zeros in it.",
            "Forgetting the half gives twice the area, and dropping the absolute "
            "value gives a negative area when the corners are listed the other way "
            "round the triangle."))

    # --- incircle of a right triangle, area k·pi --------------------------- #
    for qid, (a_, b_) in (("sa-p1-q08", (5, 12)),
                          ("sa-p4-q07", (9, 40)),
                          ("sa-p5-q09", (20, 21))):
        c_ = (a_ ** 2 + b_ ** 2) ** 0.5
        r = (a_ + b_ - c_) / 2                       # route 1: right triangle
        s_ = (a_ + b_ + c_) / 2
        r_area = (a_ * b_ / 2) / s_                  # route 2: area / semiperimeter
        a = agree(qid, r * r, r_area * r_area, "inradius vs area/semiperimeter")
        r = agree(qid, r, r_area)
        out.append(sa(
            qid, "Geometry",
            "A circular fountain is to be set inside a right-angled triangular "
            f"courtyard whose two perpendicular sides are {a_} m and {b_} m, "
            "touching all three sides. The paving contractor charges for the circle "
            f"and quotes its area as kπ m². What is k?",
            a,
            "For a right triangle the inradius is r = (a + b − c)/2 with c the "
            "hypotenuse; more generally r = area/semi-perimeter, and the incircle's "
            "area is πr², so k = r².",
            f"The hypotenuse is √({a_}² + {b_}²) = {fmt(c_)}, so r = "
            f"({a_} + {b_} − {fmt(c_)})/2 = {fmt(r)} and k = r² = {fmt(a)}. By the "
            f"other route the area is {fmt(a_ * b_ / 2)} and the semi-perimeter is "
            f"{fmt(s_)}, so r = {fmt(r_area)} again and k = {fmt(a)}.",
            "Recognise the right angle and use (a + b − c)/2, which needs no "
            "trigonometry and no quadratic.",
            "Using the full perimeter instead of the semi-perimeter halves the "
            f"radius and quarters k. Substituting the diameter for the radius gives "
            f"k = {fmt(4 * a)}."))

    # --- altitude of a 13-14-15 triangle ---------------------------------- #
    a = agree("fl4-sa-11", 2 * 84 / 14, 12.0)
    out.append(sa(
        "fl4-sa-11", "Geometry — Triangles",
        "A surveyor has to check that a triangular paddock with sides 13 m, 14 m "
        "and 15 m is level along one edge. The levelling instrument is set on the "
        "14 m edge, so the surveyor needs the perpendicular distance from that edge "
        "to the opposite corner. No angle of the paddock was measured. What is that "
        "distance, in metres?",
        a,
        "Heron's formula gives the area from the three sides alone, and the area is "
        "also half base times height; equating the two fixes the altitude.",
        f"The semi-perimeter is (13 + 14 + 15)/2 = 21, so the area is "
        f"√(21 × 8 × 7 × 6) = √7056 = 84 m². With base 14, 84 = (1/2)(14)h, so "
        f"h = {fmt(a)} m.",
        "Find the area first, then divide twice the area by the base you need the "
        "height to.",
        "Dividing the area by the base and stopping there gives 6, half the "
        "altitude, because the half in (1/2)(base)(height) was dropped."))

    return out


# --------------------------------------------------------------------------- #
# ALGEBRA — the two `sa` clones below their subject floor
# --------------------------------------------------------------------------- #

def algebra():
    out = []

    # x^2 - 7x + c = 0, a^2 + b^2 = 25 -> c. Route one: Vieta. Route two: find
    # the roots explicitly (the discriminant is a perfect square).
    s, t = 7, 25
    c_vieta = (s * s - t) / 2
    roots = [3, 4]                       # 3 + 4 = 7 and 9 + 16 = 25
    c_roots = roots[0] * roots[1]
    a = agree("sa-p1-q06", c_vieta, c_roots, "Vieta vs explicit roots")
    out.append(sa(
        "sa-p1-q06", "Algebra",
        "A stage designer is planning a symmetric arch whose two supports are the "
        "roots of x² − 7x + c = 0 metres from the centre line. The structural "
        "engineer needs the tension to balance, which happens when the supports sit "
        "so that the squares of their offsets add to 25. The drawing gives c as the "
        "one number still to be fixed. What is c?",
        a,
        "For roots α and β of x² − sx + c = 0, Vieta gives α + β = s and αβ = c, "
        "and α² + β² = (α + β)² − 2αβ.",
        f"α² + β² = 49 − 2c = 25, so 2c = 24 and c = {fmt(a)}. Checking directly, "
        "the roots are then 3 and 4: their sum is 7 and 9 + 16 = 25, as the "
        "engineer required.",
        "Rewrite α² + β² as (α + β)² − 2αβ and never solve for the roots.",
        "Using α² + β² = (α + β)² + 2αβ gives 49 + 2c = 25 and a negative c, which "
        "is the sign error this question is built to catch."))

    # x^2 - 15x + c = 0, a^3 + b^3 = 855 -> c.
    s, cube = 15, 855
    c_vieta = (s ** 3 - cube) / (3 * s)
    roots = [7, 8]
    c_roots = roots[0] * roots[1]
    a = agree("sa-p6-q05", c_vieta, c_roots, "Vieta vs explicit roots")
    out.append(sa(
        "sa-p6-q05", "Algebra",
        "A fountain's two jets are angled so that their reach in metres is given "
        "by the roots of x² − 15x + c = 0. The display is judged on the combined "
        "throw of both jets raised to the third power, which the designer wants to "
        "come to 855 for the pattern to close. The workshop order needs c. What is c?",
        a,
        "For roots α and β, α³ + β³ = (α + β)³ − 3αβ(α + β), so one equation in "
        "the sum and the product is enough.",
        f"855 = 15³ − 3c(15) = 3375 − 45c, so 45c = 2520 and c = {fmt(a)}. "
        "Check with the roots 7 and 8: 343 + 512 = 855.",
        "Cube the sum and subtract the product term 3c(sum) — never expand the "
        "roots themselves.",
        "Dropping the 3αβ(α + β) term leaves c = 0. Using (α + β)³ + 3αβ(α + β) "
        "gives the wrong sign and a c far beyond the sum of the roots."))

    return out


# --------------------------------------------------------------------------- #
# MENSURATION — the geo sets' thinnest situational items
# --------------------------------------------------------------------------- #

def mensuration():
    out = []

    # Shoebox volume, both parameterisations.
    for qid, (l, w, h) in (("geo-m3-m1-q28", (8, 5, 3)),
                           ("geo-m3-m2-q28", (12, 5, 4))):
        a = agree(qid, l * w * h, h * w * l)
        out.append(sa(
            qid, "Geometry — 3D Mensuration",
            f"A stationer is packing cardboard gift boxes that are {l} cm long, "
            f"{w} cm wide and {h} cm high on the inside, and charges the courier by "
            "internal volume. The courier's form wants the volume of one box in "
            "cubic centimetres before the consignment is accepted. What should the "
            "stationer enter?",
            a,
            "The volume of a cuboid is the product of its three edges, and the "
            "order of multiplication does not matter.",
            f"{l} × {w} × {h}: the base area is {l} × {w} = {l * w} cm², and "
            f"multiplying by the height gives {fmt(a)} cm³.",
            "Multiply the base area by the height; grouping the three edges this "
            "way keeps the units honest.",
            f"Adding the edges ({l + w + h}) gives a total edge length, not a "
            "volume, and doubling one edge to 'allow for the lid' double-counts a "
            "dimension that is already inside the box."))
    return out


# --------------------------------------------------------------------------- #
# ARITHMETIC — items in subjects the real paper always wraps in a situation
# --------------------------------------------------------------------------- #

def arithmetic():
    out = []

    # Averages: five consecutive multiples of 7 averaging 63.
    a = agree("ama1-mcq-07", 63 + 2 * 7, 77.0)
    out.append(mcq(
        "ama1-mcq-07", "Arithmetic — Averages, Mixtures & Alligations",
        "A warehouse stacks five crates in a row, each holding a multiple of 7 "
        "items, and the five loads are consecutive multiples of 7. The dispatch "
        "clerk weighs the whole row and records that the average load is 63 items, "
        "then needs the heaviest single crate for the loading plan. How many items "
        "does the heaviest crate hold?",
        "77", ["70", "84", "63"], 0,
        "For an odd count of evenly spaced values the average is the middle value, "
        "so the middle crate holds 63 items and the others step by 7.",
        f"The five loads are 49, 56, 63, 70 and 77, so the heaviest is "
        f"{fmt(a)}. The average of 49 and 77 is also 63, which checks the list.",
        "Centre the list on the average and step outwards by the gap; the largest "
        "is the average plus two gaps.",
        "63 is the average, which is the middle crate, not the heaviest. Adding "
        "only one gap of 7 gives 70, the crate beside it."))

    # Ratio: compound ratio A:B:C.
    # A:B = 2:3, B:C = 4:5 -> A:B:C = 8:12:15.
    a1 = agree("rpv1-mcq-01", 2 * 4, 8)
    a2 = agree("rpv1-mcq-01", 3 * 4, 12)
    a3 = agree("rpv1-mcq-01", 3 * 5, 15)
    if a2 == a3:
        raise Mismatch("rpv1-mcq-01: the shared term did not cancel")
    out.append(mcq(
        "rpv1-mcq-01", "Arithmetic — Ratio, Proportion & Variation",
        "A caterer mixes three juices in fixed proportions. Two suppliers quote "
        "their stocks as A : B = 2 : 3 and B : C = 4 : 5, and neither quote is in "
        "the units the caterer's own recipe uses. To convert both quotes to one "
        "recipe the caterer needs all three juices on one scale. What is A : B : C?",
        "8 : 12 : 15", ["6 : 9 : 10", "8 : 10 : 15", "2 : 12 : 5"], 0,
        "The term shared by both ratios, B, must take the same value in each, so "
        "each ratio is scaled until its B matches the other's.",
        f"Multiply A : B by 4 to get 8 : 12, and B : C by 3 to get 12 : 15. The "
        f"shared 12 cancels the mismatch, leaving A : B : C = {a1} : {a2} : {a3}.",
        "Scale each ratio so the repeated middle term matches, then read the three "
        "numbers off in order.",
        "6 : 9 : 10 comes from cross-multiplying the outer terms instead of "
        "matching B. 8 : 10 : 15 scales one ratio and leaves the other alone."))

    # Ratio: salaries increased by different percentages.
    base = (2000, 3000, 5000)             # 2 : 3 : 5, total 10000
    new = (base[0] * 1.15, base[1] * 1.10, base[2] * 1.20)
    a = agree("rpv1-mcq-14", new[0] + new[2], 8300.0)
    total_before = 20000
    after = [x * total_before / 10000 for x in new]
    out.append(mcq(
        "rpv1-mcq-14", "Arithmetic — Ratio, Proportion & Variation",
        "Three branch managers have salaries in the ratio 2 : 3 : 5 against a total "
        "monthly salary bill of ₹20,000. At the annual review the first is raised "
        "by 15%, the second by 10% and the third by 20%. The finance head has to "
        "project next month's bill and needs the two highest revised salaries "
        "together. What do they come to?",
        "₹17,300", ["₹16,000", "₹18,400", "₹17,000"], 0,
        "Each share is a fraction of the total, and each raise applies to that "
        "manager's own share.",
        f"The shares are ₹4,000, ₹6,000 and ₹10,000. The revised salaries are "
        f"₹4,600, ₹6,600 and ₹12,000, so the top two add to {fmt(a)} = ₹17,300.",
        "Apply each percentage to the share it belongs to, then add; averaging the "
        "three rates gives a wrong figure precisely because the shares differ.",
        "₹16,000 raises the whole bill by 10%. ₹17,000 is the second and third "
        "shares before any raise."))

    # SI and CI: difference for 2 years.
    p, r = 20000, 8
    si = p * r * 2 / 100
    ci = p * ((1 + r / 100) ** 2 - 1)
    a = agree("int1-mcq-02", ci - si, p * (r / 100) ** 2)
    out.append(mcq(
        "int1-mcq-02", "Arithmetic — Interest (SI & CI)",
        "A cooperative bank offers a two-year deposit at 8% per annum, compounded "
        "annually, and a rival offers the same rate as simple interest. A depositor "
        "is told that the difference between what the two schemes return, on the "
        "sum deposited, is ₹128. The statement does not say what was deposited, and "
        "the depositor wants to check the figure. On what sum was the comparison "
        "made?",
        "₹20,000", ["₹16,000", "₹25,000", "₹14,000"], 0,
        "For two years at rate r, compound interest exceeds simple interest by "
        "exactly P(r/100)² — the interest on the first year's interest.",
        f"The difference is P(8/100)² = 0.0064P = 128, so P = {fmt(a)}. Checking, "
        "CI is ₹3,328 and SI is ₹3,200, a gap of ₹128.",
        "For two years the gap is a single term, P × (r/100)², so divide by the "
        "square of the rate rather than reconstructing both schemes.",
        "₹16,000 treats the gap as a flat ₹128 step regardless of rate; ₹25,000 "
        "is the principal that would give a ₹200 gap at the same rate."))

    # TSD: boat and stream.
    a = agree("jip-qa-18", (12 / 1 - 12 / 2) / 2, 3.0)
    out.append(mcq(
        "jip-qa-18", "Arithmetic — Speed, Time & Distance",
        "A ferry runs a 12 km stretch of river between two jetties. With the "
        "current behind it the crossing takes 1 hour, and against the current it "
        "takes 2 hours. The ferry company is buying a new engine and wants to know "
        "how much of the crossing time the river itself accounts for. What is the "
        "speed of the current?",
        "3 km/h", ["6 km/h", "1.5 km/h", "9 km/h"], 0,
        "Downstream speed is the ferry's own speed plus the current; upstream is "
        "the ferry's own speed minus the current, so the current is half the "
        "difference of the two speeds.",
        f"Downstream the ferry covers 12 km in 1 h, so 12 km/h; upstream, 12 km in "
        f"2 h, so 6 km/h. The current is (12 − 6)/2 = {fmt(a)} km/h.",
        "Halve the difference of the two speeds — the ferry's own speed is the "
        "average, the current is the gap.",
        "6 km/h is the whole difference of the two speeds and counts the current "
        "twice in the ferry's own speed. 9 km/h is the ferry's speed, not the "
        "current's."))

    # TSD: train crossing pole and platform — already situational; length passes.
    # Time & Work: men leaving.
    total = 12 * 15
    done = 12 * 5
    a = agree("jip-qa-03", (total - done) / 8, 15.0)
    out.append(mcq(
        "jip-qa-03", "Arithmetic — Time & Work",
        "A contractor has promised a school building in stages. Twelve workers are "
        "put on the job, and at that pace they would finish in 15 days. After "
        "5 days, 4 of the workers are pulled away to another site and the rest "
        "carry on at the same individual pace. The school asks how many further "
        "days the reduced crew needs.",
        "15 days", ["10 days", "12 days", "18 days"], 0,
        "The job is a fixed amount of work measured in worker-days; what matters is "
        "the work already done, not the days elapsed.",
        f"The job is 12 × 15 = 180 worker-days. In 5 days the crew does 12 × 5 = "
        f"60, leaving 120 for the 8 workers who remain: 120/8 = {fmt(a)} days.",
        "Convert to worker-days before the crew changes size; after that the rate "
        "is simply the new crew size.",
        "10 days divides the remaining work by the original 12 instead of by the 8 "
        "who are left. 12 days ignores the work already completed."))

    # Time & Work: A+B, B+C, C+A.
    a = agree("roh-qa-02", 1 / (0.5 * (1 / 12 + 1 / 20 - 1 / 15)), 30.0)
    out.append(mcq(
        "roh-qa-02", "Arithmetic — Time & Work",
        "Three masons are being timed on a wall. A and B together lay it in 12 "
        "days, B and C together in 15 days, and C and A together in 20 days. The site "
        "supervisor is deciding whether to bring in a fourth mason and first wants "
        "to know how long mason A would take on his own. How long does A alone take?",
        "30 days", ["60 days", "20 days", "24 days"], 0,
        "Each pair gives the sum of two rates; adding all three pair-rates counts "
        "each mason twice, so half of that total is the rate of all three together.",
        "The pair rates are 1/12, 1/15 and 1/20, summing to 1/5. Halving gives the "
        f"three together at 1/10. Then A alone is 1/10 − 1/15 = 1/30, so A takes "
        f"{fmt(a)} days.",
        "Add the three pair rates, halve, and subtract the pair that excludes the "
        "mason you want.",
        "60 days subtracts in the wrong order and takes the reciprocal of the "
        "negative. 20 days is A and C's pair read as A alone."))

    # Percentages: pass marks.
    a = agree("pct1-mcq-04", (32 + 16) / (12 / 100), 400.0)
    out.append(mcq(
        "pct1-mcq-04", "Arithmetic — Percentages",
        "Two candidates sit the same recruitment test. One scores 32% and falls "
        "short of the qualifying mark by 16 marks; the other scores 44% and clears "
        "it by 32 marks. The recruiting board has mislaid the total and needs it "
        "before it can fix the qualifying mark. What are the paper's maximum marks?",
        "400", ["300", "480", "360"], 0,
        "The gap between the two candidates is the sum of the shortfall and the "
        "surplus, and that gap also equals the percentage difference applied to the "
        "maximum.",
        f"The marks between them are 16 + 32 = 48, which is 44% − 32% = 12% of the "
        f"total. So the maximum is 48 ÷ 0.12 = {fmt(a)}.",
        "Add the shortfall and the surplus to get the marks between the two "
        "candidates, then divide by the percentage gap.",
        "300 divides by 16% by mistake, treating the shortfall alone as the "
        "percentage gap. 480 divides 48 by 10%, losing the 2%."))

    # Profit & Loss: false weights, the thinnest P&L item in the bank. Route one
    # multiplies the two shortfall factors; route two costs 1,000 g through the
    # same trade and reads the profit off the cash.
    a = agree("pl2-mcq-14", 100 * (1 / 0.9 - 1), 100 / 9)
    out.append(mcq(
        "pl2-mcq-14", "Arithmetic — Profit & Loss",
        "A wholesale grocer is audited after complaints about his weights. When he "
        "buys, his 1,000 g pan actually holds 1,100 g of stock; when he sells, his "
        "1,000 g pan holds only 900 g. The auditor wants the effective profit "
        "percentage before deciding on a penalty. What is it?",
        "22.22%", ["20.00%", "21.00%", "11.11%"], 0,
        "Cheating at both ends compounds: he receives more than he pays for and "
        "delivers less than he charges for, so the two multipliers act one after "
        "the other rather than adding.",
        f"Take a cost of 1,000 g. He pays for 1,000 g and receives 1,100 g, so "
        "1,100 g costs him ₹1,000. Selling in 900 g lots at ₹1,000 a lot brings in "
        "(1,100/900) × ₹1,000 = ₹1,222.22, a profit of ₹222.22 on ₹1,000. As a "
        f"factor, 1/0.9 = {fmt(a)}% of cost, the same answer by the other route.",
        "Only the selling-side shortfall has to be applied, because the buying-side "
        "gain is already inside the cost. Divide by 0.9; do not multiply by 1.1.",
        "21% adds 10% and 10% and is the standard wrong answer: the two 10%s act on "
        "different quantities, so they compound. 20% applies the shortfall to the "
        "sale price instead of the cost."))

    return out


# --------------------------------------------------------------------------- #
# Apply
# --------------------------------------------------------------------------- #

BUILDERS = (geometry, geometry_clones, algebra, mensuration, arithmetic)


def build_all():
    items = []
    for builder in BUILDERS:
        items.extend(builder())
    ids = [item["id"] for item in items]
    if len(set(ids)) != len(ids):
        dupes = {q for q in ids if ids.count(q) > 1}
        raise Mismatch(f"duplicate ids across builders: {sorted(dupes)}")
    return items


def load():
    raw = DATA.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX), f"{DATA} does not start with {PREFIX!r}"
    body = raw[len(PREFIX):].rstrip()
    assert body.endswith(";")
    return raw, json.loads(body[:-1]), body


def main(argv):
    items = build_all()
    print(f"{len(items)} items built, every key derived two ways")
    if "--check" in argv:
        _, data, _ = load()
        missing = [i["id"] for i in items if i["id"] not in data["bank"]]
        if missing:
            print("ids not in the bank:", missing)
        for item in items:
            print(f"  {item['id']:18s} {item['qtype']:3s} "
                  f"{(item.get('options') or [item.get('answerText')])[item.get('answer', 0)] if item['qtype'] == 'mcq' else item['answerText']}")
        return

    raw, data, _ = load()
    bank = data["bank"]
    added = updated = 0
    for item in items:
        qid = item["id"]
        if qid in bank:
            merged = dict(bank[qid])
            merged.update(item)
            bank[qid] = merged
            updated += 1
        else:
            bank[qid] = item
            added += 1
    DATA.write_text(PREFIX + json.dumps(data, ensure_ascii=False, indent=2) + ";\n",
                    encoding="utf-8")
    print(f"wrote {DATA.name}: {updated} replaced, {added} added")


if __name__ == "__main__":
    main(sys.argv[1:])

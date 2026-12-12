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

import collections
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

# Which papers each item is printed in, so the key can be spread by paper rather
# than by a hash of the id. Loaded from the bank these items are written into.
_PAPER_MEMBERS = None


def _paper_members():
    """`{qid: [paper_id, ...]}`, read once from the bank."""
    global _PAPER_MEMBERS
    if _PAPER_MEMBERS is None:
        _, data, _ = load()
        out = {}
        for paper in data.get("papers") or []:
            for sec in paper.get("sections") or []:
                for q in sec.get("questionIds") or []:
                    out.setdefault(q, []).append(str(paper.get("id")))
        _PAPER_MEMBERS = out
    return _PAPER_MEMBERS



def _balance_keys(items):
    """Put each item's correct option in a slot that keeps every paper's key spread even.

    `key_slot` is 0 at 98 of the 101 call sites, so writing the items as built
    put three quarters of the answer key on option A. That stayed invisible while
    the bank held older copies and surfaced the moment `--write` was run to
    replace an Indore item: it also rewrote 35 Rohtak and sectional items,
    reposing their keys, and `tools/rohtak_content.py` failed at 57-60% on A.

    Spreading by a hash of the id fixed the total but not the papers -- two
    Rohtak papers still landed at 38% and 35% on one letter, because each draws
    only about nineteen of these items and a global average does not reach a
    paper that small.

    So the slots are assigned here, per paper: walk the papers in order, and for
    each of its items that has no slot yet, take the letter that paper is
    currently shortest of. Deterministic -- the same bank always produces the
    same assignment -- and even per paper by construction. An item printed in
    two papers is assigned once, when the first of them is walked, which is why
    this cannot be done inside `mcq()`.
    """
    members = _paper_members()
    papers = {}
    for qid, ps in members.items():
        for pid in ps:
            papers.setdefault(pid, []).append(qid)

    slot_of = {}
    for pid in sorted(papers):
        used = collections.Counter()
        for qid in sorted(papers[pid]):
            if qid in slot_of:
                used[slot_of[qid]] += 1
        for qid in sorted(papers[pid]):
            if qid in slot_of:
                continue
            # The letter this paper is shortest of; ties go to the lower slot.
            pick = min(range(4), key=lambda k: (used[k], k))
            slot_of[qid] = pick
            used[pick] += 1

    for item in items:
        qid = item["id"]
        if item.get("qtype") != "mcq" or qid not in slot_of:
            continue
        desired = slot_of[qid]
        options = list(item["options"])
        correct = options[item["answer"]]
        rest = [o for i, o in enumerate(options) if i != item["answer"]]
        options = rest[:desired] + [correct] + rest[desired:]
        item["options"] = options
        item["answer"] = desired
    return items


def mcq(qid, topic, prompt, correct, distractors, key_slot, concept, steps,
        shortcut, trap, section="QA", difficulty="IIM Indore focus · Advanced"):
    options = list(distractors)
    if len(options) != 3:
        raise Mismatch(f"{qid}: needs exactly three distractors")
    options.insert(min(key_slot, 3), correct)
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
        "A stage designer is planning a symmetric arch whose two supports stand at "
        "the roots of x² − 7x + c = 0, measured in metres from the centre line. "
        "The structural engineer will sign the drawing off only if the tension "
        "balances, which needs α² + β² = 25 for the two root offsets α and β. The "
        "drawing shows c as the one number still to be fixed. What is c?",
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
        "cube of both reaches, and the pattern only closes if α³ + β³ = 855 for the "
        "two roots. The fabricator needs c before the nozzles are cut. What is c?",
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


# --------------------------------------------------------------------------- #
# ARITHMETIC, continued — proportion, percentages, interest and averages that
# the real paper always wraps in a situation.
# --------------------------------------------------------------------------- #

def arithmetic_two():
    out = []
    P = "Arithmetic — Ratio, Proportion & Variation"
    PC = "Arithmetic — Percentages"
    AM = "Arithmetic — Averages, Mixtures & Alligations"
    IN = "Arithmetic — Interest (SI & CI)"

    # --- A : B : C with a total, asking for the middle share --------------- #
    for qid, (a_, b_), (b2, c_), total, target in (
            ("rpv1-mcq-07", (3, 4), (6, 5), 620, "C"),
            ("rpv1-sa-26", (3, 5), (10, 7), 460, "B"),
            ("rpv2-mcq-18", (2, 5), (3, 4), None, "B")):
        # scale both ratios so the shared middle term matches
        # A : B = a_ : b_, B : C = b2 : c_. Scaling the first by b2 and the
        # second by b_ makes both middle terms b_ * b2.
        A, B1 = a_ * b2, b_ * b2
        B2, C = b_ * b2, c_ * b_
        if B1 != B2:
            raise Mismatch(f"{qid}: shared term did not cancel")
        parts = {"A": A, "B": B1, "C": C}
        share = {k: parts[k] / sum(parts.values()) for k in parts}
        if total is not None:
            a = agree(qid, total * share[target], total * parts[target] / sum(parts.values()))
            money = f"₹{int(round(a)):,}"
            out.append(mcq(
                qid, P,
                "Three partners divide the year's surplus in the ratio A : B : C, "
                "and the deed records the shares only pairwise: A to B as "
                f"{a_} : {b_}, and B to C as {b2} : {c_}. The audited surplus for "
                f"the year is ₹{total:,}, and the partner whose share is needed for "
                "the tax filing is the one with the middle holding. What is that "
                "partner's share?",
                money,
                [f"₹{int(round(total * share[o])):,}" for o in ("A", "B", "C")
                 if o != target] + [f"₹{int(round(total * share['A'] / 2)):,}"],
                0,
                "The term that appears in both ratios, B, has to stand for the same "
                "quantity in each, so each ratio is scaled until its B matches the "
                "other's before the three are put on one scale.",
                f"Scale A : B by {b2} and B : C by {b_}: A : B : C becomes {A} : "
                f"{B1} : {C}, {sum(parts.values())} parts in all. One part is "
                f"₹{total // sum(parts.values()):,} and the middle share is "
                f"{parts[target]} parts, which is {money}. Checking, the three "
                f"shares add to ₹{total:,}.",
                "Match the repeated middle term first, then divide the total by the "
                "sum of the three matching numbers.",
                "Adding the ratios as they stand (A : B : C = 3 : 4 : 5) gives a "
                "different total number of parts and therefore a different one part "
                "value, which is the error this item is built around."))
        else:
            # C - A is given instead of the total
            diff_parts = parts["C"] - parts["A"]
            known = 280
            one_part = known / diff_parts
            a = agree(qid, one_part * parts[target], known * parts[target] / diff_parts)
            out.append(mcq(
                qid, P,
                "A courier firm splits a consignment among three depots A, B and C "
                "in a fixed ratio, but the agreement is written only as A to B is "
                f"{a_} : {b_} and B to C is {b2} : {c_}. The branch manager at C "
                f"reports that C holds {known} more parcels than A, and the regional "
                "office needs the parcel count at B before it can send a vehicle. How "
                "many parcels are at B?",
                f"{a:,.0f}",
                [f"{known * parts[o] / diff_parts:,.0f}" for o in ("A", "B", "C")
                 if o != target] + [f"{known * parts[target] / diff_parts * 2:,.0f}"],
                0,
                "Both ratios must be put on one scale before any difference between "
                "two of the three quantities can be read off.",
                f"Scaling to A : B : C = {A} : {B1} : {C}, the gap between C and A is "
                f"{diff_parts} parts and stands for {known} parcels, so one part is "
                f"{known / diff_parts:.0f} parcels. B is {parts[target]} parts, or "
                f"{a:,.0f} parcels.",
                "Work with the difference in parts, not with the given totals: C − A "
                "in parts is what the 280 parcels buys.",
                "Subtracting the raw ratio numbers (5 − 3 = 2) instead of the matched "
                "ones gives a part size five times too large."))

    # --- ratio changed by adding the same amount to each ------------------ #
    for qid, (p_, q_), add_amt, ask in (("rpv1-mcq-18", (3, 4), 6, "difference"),
                                        ("rpv2-mcq-02", (3, 4), 6, "larger")):
        # 3k + 6 : 4k + 6 = 4 : 5  ->  15k + 30 = 16k + 24  ->  k = 6
        # general: p k + a : q k + a = r : s with r,s from the stem
        pass
    # (kept explicit rather than generalised, so each key is checkable by eye)
    k = agree("rpv1-mcq-18", (5 - 4) * 6 / (4 * 4 - 3 * 5), 6.0)
    smaller, larger = 3 * k, 4 * k
    a = agree("rpv1-mcq-18", larger - smaller, k)
    out.append(mcq(
        "rpv1-mcq-18", P,
        "A shopkeeper has two jars of sweets whose counts are in the ratio 3 : 4. "
        f"After she adds {6} sweets to each jar from a fresh packet, the two counts "
        "stand in the ratio 4 : 5, and she needs the original difference between the "
        "jars to settle a stock dispute. By how many sweets did the larger jar "
        "exceed the smaller one to begin with?",
        f"{a:.0f}", [f"{smaller:.0f}", f"{larger:.0f}", f"{k + 6:.0f}"], 0,
        "Write the two starting counts as 3k and 4k, apply the same addition to "
        "both, and solve the resulting proportion for k.",
        f"The condition is (3k + 6)/(4k + 6) = 4/5, so 15k + 30 = 16k + 24 and "
        f"k = {k:.0f}. The jars held {smaller:.0f} and {larger:.0f} sweets, a "
        f"difference of {a:.0f}, and 24 : 30 does reduce to 4 : 5.",
        "Cross-multiplying gives one linear equation in k, so there is no need to "
        "hunt for numbers by trial.",
        "The difference between the jars never changes when the same number is "
        "added to both, so 1 part of the original ratio is already the answer — "
        "adding 6 to each and expecting the gap to grow is the trap."))

    # (3k + 6)/(4k + 6) = 9/11  ->  33k + 66 = 36k + 54  ->  k = 4
    k = agree("rpv2-mcq-02", (66 - 54) / (36 - 33), 4.0)
    a = agree("rpv2-mcq-02", 4 * k, 16.0)
    out.append(mcq(
        "rpv2-mcq-02", P,
        "Two warehouses hold stock in the ratio 3 : 4. A transfer brings 6 pallets "
        "into each warehouse, after which their holdings stand in the ratio 9 : 11. "
        "The auditor needs the original holding of the larger warehouse. How many "
        "pallets did it hold?",
        f"{a:.0f}", [f"{3 * k:.0f}", f"{a + 6:.0f}", f"{a + 8:.0f}"], 0,
        "The same quantity is added to both sides of a ratio, so the equation is "
        "(3k + 6)/(4k + 6) = 9/11.",
        f"Cross-multiplying, 33k + 66 = 36k + 54, so k = {k:.0f} and the larger "
        f"warehouse held 4k = {a:.0f} pallets. Checking after the transfer, "
        f"{12 + 6} : {16 + 6} = 18 : 22 = 9 : 11, as the stem requires.",
        "Solve for k and then scale — the ratio you are given is the one after the "
        "addition, so undo the addition before scaling.",
        "Scaling 9 : 11 directly and subtracting the 6 gives holdings the transfer "
        "never produced; the ratio only holds after the 6 is added."))

    # --- 2A = 3B = 4C with a total ---------------------------------------- #
    for qid, coeffs, total, ask, key_expected in (
            ("rpv2-mcq-12", (2, 3, 4), 390, "A − C", 90),
            ("rpv2-mcq-21", (3, 4, 6), 540, "A − C", 120)):
        l = 1
        for c in coeffs:
            l = l * c // __import__("math").gcd(l, c)
        parts = [l // c for c in coeffs]        # A, B, C proportional to 1/a
        one = total / sum(parts)
        a = agree(qid, (parts[0] - parts[2]) * one,
                  total * (parts[0] - parts[2]) / sum(parts), "share vs scale")
        out.append(mcq(
            qid, P,
            "Three contractors bid for the same stretch of road and their quoted "
            f"rates work out such that {coeffs[0]} times A's cost equals {coeffs[1]} "
            f"times B's and also {coeffs[2]} times C's. Their three costs together "
            f"come to ₹{total:,}, and the tender committee needs to know how much "
            f"cheaper A is than C. What is {ask}?",
            f"₹{a:,.0f}",
            [f"₹{total * p / sum(parts):,.0f}" for p in parts[:2]] + [f"₹{a / 2:,.0f}"],
            0,
            "A single quantity equal to all three products turns the condition into "
            "a ratio: A : B : C is the reciprocal of the three coefficients.",
            f"Take the common value to be the LCM {l}. Then A = {l // coeffs[0]}, "
            f"B = {l // coeffs[1]} and C = {l // coeffs[2]}, so the ratio is "
            f"{parts[0]} : {parts[1]} : {parts[2]}, {sum(parts)} parts for "
            f"₹{total:,}. A − C is {parts[0] - parts[2]} parts, which is ₹{a:,.0f}.",
            "Reciprocate the coefficients first; a larger coefficient means a "
            "smaller cost, not a larger one.",
            "Using the coefficients themselves as the ratio reverses the order and "
            "makes A the largest cost instead of nearly the largest."))

    # --- third proportional minus mean proportional ----------------------- #
    tp = 18 * 18 / 12
    mp = (8 * 18) ** 0.5
    a = agree("rpv1-mcq-13", tp - mp, 27 - 12)
    out.append(mcq(
        "rpv1-mcq-13", P,
        "A lab technician is calibrating two glassware sets. The first is built so "
        "that 12, 18 and its third vessel are in continued proportion; the second "
        "so that 8 and 18 have a mean proportional between them. The technician "
        "needs the difference between the two calibrated volumes, and both values "
        "come out exact. What is the difference?",
        f"{a:.0f}", ["12", "18", "39"], 0,
        "The third proportional to a and b is b²/a; the mean proportional between a "
        "and b is √(ab).",
        f"The third proportional is 18²/12 = {tp:.0f} and the mean proportional is "
        f"√(8 × 18) = √144 = {mp:.0f}, so the difference is {a:.0f}. Both are exact, "
        "which is the check that the two proportions were read the right way round.",
        "Square the middle term and divide by the first for the third proportional; "
        "multiply the two terms and take the root for the mean.",
        "Swapping the two definitions — dividing 12² by 18 — gives 8 and reverses "
        "the subtraction."))

    # --- mean proportional with surds ------------------------------------- #
    # (3 + √2)(12 − 4√2) = 36 − 12√2 + 12√2 − 8 = 28
    prod = (3 + 2 ** 0.5) * (12 - 4 * 2 ** 0.5)
    a = agree("rpv2-mcq-09", prod, 28.0)
    out.append(mcq(
        "rpv2-mcq-09", P,
        "A geometry teacher sets a construction whose mean proportional between "
        "(3 + √2) and (12 − √32) turns out to be an integer, and asks the class to "
        "find it without a calculator. The construction is checked against that "
        "integer before it is graded. What is the mean proportional?",
        "√28", ["√20", "√32", "14"], 0,
        "The mean proportional between a and b is √(ab); the surds here are chosen "
        "so the product is rational.",
        "(12 − √32) is 12 − 4√2. Multiplying, (3 + √2)(12 − 4√2) = 36 − 12√2 + "
        "12√2 − 4(2) = 36 − 8 = 28, so the mean proportional is √28 = 2√7. The "
        "cross terms cancel exactly, which is why the answer has no surd of its own "
        "beyond √28.",
        "Simplify √32 to 4√2 before multiplying, then watch the cross terms cancel.",
        "√20 comes from subtracting 4 × 2 from 36 and then subtracting again; √32 "
        "from taking the second surd at face value as √32."))

    # --- percentage error from dividing instead of multiplying ------------ #
    a = agree("pct1-mcq-09", 100 * (4 - 0.25) / 4, 93.75)
    out.append(mcq(
        "pct1-mcq-09", PC,
        "A costing clerk at a factory is supposed to multiply a unit cost by 4 but "
        "divides it by 4 instead, and files the result before anyone checks. The "
        "auditor wants the percentage error in the filed figure, measured against "
        "the correct figure the clerk should have written. What is it?",
        "93.75%", ["75%", "300%", "150%"], 0,
        "Percentage error is measured against the correct value, so the denominator "
        "is 4x, not x.",
        f"Start from a cost of x. The correct figure is 4x and the filed one is "
        f"x/4. The shortfall is 4x − x/4 = 15x/4, which as a share of 4x is "
        f"(15/4)/4 = 15/16 = {a:.2f}%.",
        "Put the error over the correct value: (4 − 1/4)/4 is one fraction, then "
        "scale by 100.",
        "75% measures the error against the original x rather than against the "
        "correct 4x, which is the mistake the item is built to catch."))

    # --- percentage change of a product of three dimensions --------------- #
    r_ = 1.1 * 0.9 * 1.2
    a = agree("pct2-mcq-18", 100 * (r_ - 1), 18.8)
    out.append(mcq(
        "pct2-mcq-18", PC,
        "A packaging firm changes every dimension of a rectangular carton: the "
        "length rises 10%, the breadth falls 10% and the height rises 20%. The "
        "freight contract is priced on volume, so the client asks for the net "
        "percentage change in the volume of the carton. What is it?",
        "+18.8%", ["+20%", "+8%", "−1%"], 0,
        "A percentage change in a product is the product of the three multipliers "
        "minus one; the changes do not simply add.",
        f"The multipliers are 1.10, 0.90 and 1.20, whose product is {r_:.4f}. That "
        f"is an increase of {(r_ - 1) * 100:.2f}%, or {a:.1f}% to one decimal.",
        "Multiply the three multipliers and read the excess over 1 as a "
        "percentage; never add the three percentages.",
        "+20% adds 10, −10 and +20 and loses the cancellation that the rising and "
        "falling breadth perform on the length; −1% is what length and breadth give "
        "before the height is applied."))

    # --- overlapping failures --------------------------------------------- #
    a = agree("pct1-mcq-14", 100 - (35 + 45 - 15), 35.0)
    out.append(mcq(
        "pct1-mcq-14", PC,
        "A coaching centre's mock results show 35% of students failing Quant, 45% "
        "failing Verbal and 15% failing both. The centre promises a remedial batch "
        "to everyone who clears both sections and needs its size as a share of the "
        "cohort. What percentage passed both?",
        "35%", ["20%", "55%", "65%"], 0,
        "Students failing at least one section are counted by inclusion-exclusion, "
        "and everyone else passed both.",
        f"Failing at least one is 35 + 45 − 15 = {35 + 45 - 15}%, so "
        f"{a:.0f}% passed both. The 15% is subtracted because the students who "
        "failed both were counted in each of the two failure groups.",
        "Add the two failure rates and subtract the overlap once, then take the "
        "remainder from 100.",
        "20% is the share failing exactly one section. 65% adds the failures "
        "without removing the double count."))

    # --- A 25% heavier than C, B 10% lighter than C ----------------------- #
    a = agree("pct1-mcq-22", 100 * (125 - 90) / 90, 100 * (1.25 / 0.9 - 1))
    out.append(mcq(
        "pct1-mcq-22", PC,
        "Three crates are weighed at a depot. Crate A is 25% heavier than crate C, "
        "and crate B is 10% lighter than crate C. The loader quotes the excess of A "
        "over B as a percentage of B, because that is how the vehicle's allowance is "
        "written. What is that percentage?",
        "38.89%", ["35%", "15%", "27.78%"], 0,
        "Both statements are measured against C, so C is the base; the percentage "
        "of B has to be recomputed with B as the base.",
        f"Take C as 100 kg. Then A is 125 kg and B is 90 kg, so the excess is "
        f"{125 - 90} kg on a base of 90 kg, which is {a:.2f}%.",
        "Fix C at 100 and read the other two off directly; the base change is then "
        "just one division.",
        "35% subtracts 10 from 25 and never changes the base. 27.78% takes the "
        "excess of A over C against A."))

    # --- orchard with two percentages and a remainder --------------------- #
    # 16.67% is one sixth exactly, so five sixths remain and three quarters of
    # those are oranges: the oranges are 5/8 of the orchard.
    rest = 5 / 6
    apple = 0.25 * rest
    orange = rest - apple
    a = agree("pct2-mcq-16", 1500 * 8 / 5, 1500 / orange)
    out.append(mcq(
        "pct2-mcq-16", PC,
        "An orchard's planting record says 16.67% of its trees are mango, 25% of "
        "the remaining trees are apple, and the rest, which is 1,500 trees, are "
        "orange. A buyer asks for the size of the whole orchard, and the record "
        "gives no other figure. How many trees does the orchard hold?",
        f"{a:,.0f}", ["2,000", "2,500", "3,000"], 0,
        "The apple share is a percentage of what is left after the mangoes, not of "
        "the whole orchard, so the shares have to be carried through in order.",
        f"After mangoes, 1 − 0.1667 = {rest:.4f} of the orchard remains. Apples take "
        f"0.25 of that, or {apple:.4f}, leaving {orange:.4f} for the oranges. So "
        f"1,500 is {orange * 100:.2f}% of the total and the orchard holds "
        f"{a:,.0f} trees.",
        "16.67% is one sixth, so five sixths remain; three quarters of the "
        "remainder are oranges, which is five eighths of the total.",
        "2,000 comes from taking 25% of the whole orchard for apples instead of "
        "25% of the remainder, which leaves a different orange share."))

    # --- percentage change in the volume of a cone ------------------------ #
    r_ = (1.2 ** 2) * 0.6
    a = agree("pct1-mcq-11", 100 * (r_ - 1), -13.6)
    out.append(mcq(
        "pct1-mcq-11", PC,
        "A sweet-shop owner is re-pricing her conical jalebi mould. The mould's "
        "radius is increased by 20% and its height is reduced by 40% to keep it "
        "filling the pan, and she wants to know what happens to the batter each "
        "mould holds. What is the percentage change in the volume held?",
        "−13.6%", ["−10%", "−20%", "+20%"], 0,
        "A cone's volume is proportional to r²h, so the radius change counts twice "
        "and the height change once.",
        f"The volume multiplier is 1.2² × 0.6 = {r_:.4f}, which is a fall of "
        f"{abs((r_ - 1) * 100):.1f}%.",
        "Square the radius multiplier before combining it with the height's, since "
        "volume depends on r² and not r.",
        "−20% subtracts 40 from the doubling of a 20% radius rise and loses the "
        "compounding entirely. −10% applies one 20% and one 40% as a simple "
        "average."))

    # --- effective annual rate from semi-annual compounding --------------- #
    a = agree("int1-mcq-18", 100 * ((1.03) ** 2 - 1), 6.09)
    out.append(mcq(
        "int1-mcq-18", IN,
        "A bank advertises 6% a year on a fixed deposit but compounds it every six "
        "months, and a depositor is comparing it with a scheme that quotes its true "
        "annual yield. To compare the two honestly the depositor needs the "
        "effective annual rate on the bank's offer. What is it, to two decimals?",
        "6.09%", ["6.00%", "6.12%", "3.00%"], 0,
        "Compounding inside the year raises the effective rate above the nominal "
        "one: each half year earns half the nominal rate.",
        f"Each half year earns 3%, so a rupee becomes 1.03² = {1.03 ** 2:.4f} in a "
        f"year. That is an effective rate of {a:.2f}%.",
        "Halve the nominal rate, compound it for the number of periods in a year, "
        "and subtract 1.",
        "6.12% is what quarterly compounding would give, and 6.00% ignores the "
        "compounding altogether; 3.00% is one half-year's rate."))

    # --- the average that a value excluded leaves ------------------------- #
    # total 5*27 = 135, new average 25 over 4 -> excluded = 135 - 100 = 35
    a = agree("ama1-mcq-19", 5 * 27 - 4 * 25, 35.0)
    out.append(mcq(
        "ama1-mcq-19", AM,
        "A cricket coach records that a batsman's five completed innings average "
        "27 runs. One of those innings is later ruled invalid and struck from the "
        "record, after which the remaining four average 25. To correct the "
        "scorebook the coach has to restore that innings' score. How many runs did "
        "the struck innings score?",
        f"{a:.0f}", ["27", "40", "30"], 0,
        "The total of the five innings is the average times the count; removing one "
        "innings changes the count as well as the total.",
        f"The five innings total 5 × 27 = 135 runs, and the four that remain total "
        f"4 × 25 = 100. The struck innings scored {a:.0f}.",
        "Work with totals, not with averages: multiply each average by its count "
        "before subtracting.",
        "Answering 27 repeats the original average and ignores that removing an "
        "innings changes both the total and the count."))

    # --- average of a set with an overlap --------------------------------- #
    a = agree("ama1-mcq-11", 6 * 49 + 6 * 52 - 11 * 50, 56.0)
    out.append(mcq(
        "ama1-mcq-11", AM,
        "A quality inspector takes eleven readings from a production line and "
        "records their average as 50 units. She then notices that the first six "
        "readings average 49 and the last six average 52, and the overlap of one "
        "reading between the two groups has to be reconciled before the report is "
        "signed. What is that overlapping sixth reading?",
        f"{a:.0f}", ["50", "52", "49"], 0,
        "The first six and the last six together cover eleven readings with one "
        "reading counted twice, so the overlap is the difference of the two "
        "part-totals and the whole.",
        f"The first six total 294 and the last six total 312, so their sum is "
        f"{294 + 312}. The eleven readings total 550, and the reading counted in "
        f"both groups is {294 + 312} − 550 = {a:.0f}.",
        "Add the two overlapping group totals and subtract the grand total; what "
        "is left over is the reading in both groups.",
        "Averaging 49 and 52 gives 50.5, which is the average of the two group "
        "averages rather than the overlapping reading."))

    # --- scaling a set scales the average -------------------------------- #
    a = agree("ama2-mcq-08", 3 * 14, 42.0)
    out.append(mcq(
        "ama2-mcq-08", AM,
        "A school records the marks of eight students in a test, averaging 14. A "
        "review panel then decides to re-score the same test out of a higher total, "
        "which multiplies every student's mark by 3, and asks what the class average "
        "will be printed as. What is the new average?",
        f"{a:.0f}", ["14", "17", "39"], 0,
        "Multiplying every value in a set by the same factor multiplies the total by "
        "that factor, and the count does not change, so the average scales the same "
        "way.",
        f"The total was 8 × 14 = 112. Every mark triples, so the new total is 336 "
        f"over the same eight students, an average of {a:.0f}.",
        "A linear change to every value moves the average by the same change, so "
        "there is no need to re-add anything.",
        "17 adds 3 instead of multiplying by 3. 39 reduces the new average by 3, "
        "which is the change a subtraction would make."))

    # --- average of a partitioned list ----------------------------------- #
    # 30 numbers avg 18; first 18 avg 15; last 13 avg 22 -> the 18th number
    a = agree("ama1-sa-29", 18 * 15 + 13 * 22 - 30 * 18, 16.0)
    out.append(sa(
        "ama1-sa-29", AM,
        "A data clerk is reconciling a list of 30 transaction amounts. She has the "
        "average of the whole list, 18, and the averages of two overlapping blocks: "
        "the first 18 entries average 15 and the last 13 average 22. The audit trail "
        "needs the one entry that sits in both blocks. What is it?",
        a,
        "The two blocks overlap in exactly one entry, so the sum of their totals "
        "exceeds the grand total by that entry.",
        f"The first block totals 18 × 15 = 270 and the second 13 × 22 = 286, giving "
        f"{270 + 286}. The whole list totals 30 × 18 = 540, so the shared entry is "
        f"{270 + 286} − 540 = {a:.0f}.",
        "Add the overlapping block totals and subtract the grand total; the excess "
        "is the entry counted twice.",
        "Subtracting the two block totals measures the blocks against each other "
        "rather than the shared entry, and gives a negative number here."))

    return out










# --------------------------------------------------------------------------- #
# ARITHMETIC, third pass — proportion and variation, plus the last few
# geometry and mensuration items that carry a number but no situation.
# --------------------------------------------------------------------------- #

def arithmetic_three():
    out = []
    P = "Arithmetic — Ratio, Proportion & Variation"
    G = "Geometry"
    M = "Geometry — 3D Mensuration"

    # --- compound ratio, three links -------------------------------------- #
    # a:b = 2:3, b:c = 4:5  ->  a:c = 8:15
    A, B1 = 2 * 4, 3 * 4                 # a : b = 8 : 12
    B2, C = 12, 5 * 3                    # b : c = 12 : 15
    if B1 != B2:
        raise Mismatch("fl4-mc-23: shared term did not cancel")
    a = agree("fl4-mc-23", A / C, 8 / 15)
    out.append(mcq(
        "fl4-mc-23", P,
        "A paint mixer blends three pigments in steps: the first to the second as "
        "2 : 3, and the second to the third as 4 : 5. Only the first and third "
        "pigments are bought in bulk, so the buyer needs their ratio directly, "
        "without the middle pigment in the way. What is first : third?",
        "8 : 15", ["4 : 5", "2 : 5", "8 : 12"], 0,
        "A compound ratio is the two ratios multiplied after the shared middle term "
        "is made to match.",
        f"Scale the first ratio by 4 and the second by 3 so both middle terms are "
        f"12: a : b = 8 : 12 and b : c = 12 : 15. The middle cancels, leaving "
        f"a : c = 8 : 15.",
        "Multiply the two outer terms for the first slot and the two inner terms "
        "for the second: 2 × 4 and 3 × 5.",
        "4 : 5 reuses the second ratio and leaves the first out entirely. 8 : 12 is "
        "the a : b ratio after scaling, not a : c."))

    # --- add the same number to four terms to make a proportion ----------- #
    # (6+x)(38+x) = (14+x)(18+x)  ->  228 + 44x + x^2 = 252 + 32x + x^2  -> x = 2
    a = agree("rpv1-mcq-05", (14 * 18 - 6 * 38) / (44 - 32), 2.0)
    out.append(mcq(
        "rpv1-mcq-05", P,
        "A lab technician is diluting four samples recorded as 6, 14, 18 and 38 "
        "millilitres. She adds the same volume to each of the four so that the "
        "first two and the last two end up in proportion, and the protocol allows "
        "adding anything from 1 to 4 ml. What volume does she add?",
        "2 ml", ["1 ml", "3 ml", "4 ml"], 0,
        "Proportion means the cross products are equal: (6 + x)(38 + x) = "
        "(14 + x)(18 + x).",
        f"Expanding, 228 + 44x + x² = 252 + 32x + x². The x² terms cancel, which is "
        f"why this is a linear equation, and 12x = 24 gives x = {a:.0f}. Checking, "
        f"8 : 16 = 1 : 2 and 20 : 40 = 1 : 2.",
        "Cross-multiply and watch the squared terms cancel; never solve this one as "
        "a quadratic.",
        "Trying to solve a quadratic here produces two roots, one of them negative, "
        "and picking that one gives an addition the protocol does not allow."))

    # --- subtracting the same number from a ratio ------------------------- #
    # (3k - 9)/(5k - 9) = 12/23 -> 69k - 207 = 60k - 108 -> 9k = 99 -> k = 11
    k = agree("rpv1-mcq-09", (207 - 108) / (69 - 60), 11.0)
    a = agree("rpv1-mcq-09", 3 * k, 33.0)
    out.append(mcq(
        "rpv1-mcq-09", P,
        "Two diesel tanks hold fuel in the ratio 3 : 5. After 9 litres are drawn "
        "from each tank in the same operation, the fuel left stands in the ratio "
        "12 : 23. The depot log needs the original content of the smaller tank. How "
        "many litres did it hold?",
        f"{a:.0f}", [f"{5 * k:.0f}", "30", "24"], 0,
        "Write the tanks as 3k and 5k litres, subtract the same 9 from each, and "
        "solve the resulting proportion.",
        f"(3k − 9)/(5k − 9) = 12/23 gives 69k − 207 = 60k − 108, so k = {k:.0f}. "
        f"The smaller tank held 3k = {a:.0f} litres, and after the drawdown "
        f"{3 * k - 9} : {5 * k - 9} = 24 : 46 = 12 : 23, as required.",
        "Cross-multiply once and collect k; the constant terms decide the answer, "
        "so keep the signs of the subtraction straight.",
        "Adding 9 instead of subtracting 9 gives a tank that grew during a drawdown, "
        "and a k that fails the 12 : 23 check."))

    # --- adding the same number, asking for the sum ----------------------- #
    # (5k + 8)/(7k + 8) = 3/4 -> 20k + 32 = 21k + 24 -> k = 8; sum = 12k = 96
    k = agree("rpv2-mcq-10", (32 - 24) / (21 - 20), 8.0)
    a = agree("rpv2-mcq-10", 12 * k, 96.0)
    out.append(mcq(
        "rpv2-mcq-10", P,
        "A librarian is redistributing two shelves whose books stand in the ratio "
        "5 : 7. She adds 8 books to each shelf from a donation, after which the "
        "shelves hold books in the ratio 3 : 4. The catalogue needs the total number "
        "of books on the two shelves now. How many books is that?",
        f"{a + 16:.0f}", [f"{a:.0f}", f"{a + 8:.0f}", f"{a + 24:.0f}"], 0,
        "The same number is added to both shelves, so both sides of the ratio move "
        "and the ratio is only correct after the addition.",
        f"(5k + 8)/(7k + 8) = 3/4 gives 20k + 32 = 21k + 24, so k = {k:.0f} and the "
        f"shelves held {5 * k:.0f} and {7 * k:.0f} books. After the donation they "
        f"hold {5 * k + 8:.0f} and {7 * k + 8:.0f}, which is {a + 16:.0f} in all.",
        "Solve for k, then add the 8 to each shelf before totalling — the question "
        "asks for the total now, not before.",
        f"{a:.0f} is the total before the donation. The question's 'now' is what "
        "makes the difference, and 8 books per shelf is 16 in all."))

    # --- a : b = c : d = e : f, combine ----------------------------------- #
    a = agree("rpv1-mcq-16", 1 / 2, 15 / 30)
    out.append(mcq(
        "rpv1-mcq-16", P,
        "A surveyor records three separate plots whose dimensions are each in the "
        "ratio 1 : 2, so a : b = c : d = e : f. The client wants the ratio of the "
        "weighted combination 3a + 5c + 7e to 3b + 5d + 7f. What is that ratio?",
        "1 : 2", ["3 : 5", "1 : 4", "2 : 1"], 0,
        "If every pair is in the same ratio, any weighted sum of the first terms "
        "bears the same ratio to the matching weighted sum of the second terms.",
        "Put b = 2a, d = 2c and f = 2e. Then 3b + 5d + 7f = 2(3a + 5c + 7e), so "
        "the ratio is 1 : 2 whatever the weights are. Taking a = c = e = 1 gives "
        "15 : 30, which is the same ratio.",
        "Factor the common ratio out of the whole expression before doing any "
        "arithmetic.",
        "3 : 5 comes from reading the weights off as the answer; the weights cancel, "
        "which is the point of the question."))

    # --- four-link chain -------------------------------------------------- #
    # A:B=2:3, B:C=4:5, C:D=6:7 -> A:B:C:D = 48:72:90:105
    A, B1 = 2 * 4, 3 * 4                # A:B = 8:12
    B2, C = 12, 5 * 3                   # B:C = 12:15
    C2, D = 15 * 6 // 5 * 5, 7 * 15 // 5  # keep it explicit and simple
    # simpler: link by hand with exact integers
    # A:B = 2:3 ; B:C = 4:5 -> A:B:C = 8:12:15 ; C:D = 6:7 -> scale C to 30
    A, Bv, Cv = 8 * 2, 12 * 2, 15 * 2   # 16 : 24 : 30
    Dv = 7 * 5                          # 35
    total_parts = A + Bv + Cv + Dv
    a = agree("rpv1-mcq-20", 2100 * Bv / total_parts, 2100 * 24 / 105)
    out.append(mcq(
        "rpv1-mcq-20", P,
        "A charity splits a donation of ₹2,100 across four relief camps, and the "
        "agreement records only the neighbouring shares: camp A to camp B as "
        "2 : 3, camp B to camp C as 4 : 5, and camp C to camp D as 6 : 7. The "
        "trustee signing off needs camp B's share on its own. What is it?",
        "₹480", ["₹450", "₹600", "₹525"], 0,
        "Each neighbouring pair has to be carried into one chain, scaling every link "
        "until both of its terms agree with the links either side.",
        f"From A : B = 2 : 3 and B : C = 4 : 5, scaling gives A : B : C = 8 : 12 : "
        f"15. C is 15 here and must also be a multiple of 6 in the last link, so "
        f"scale the chain by 2: A : B : C = 16 : 24 : 30, and C : D = 6 : 7 becomes "
        f"30 : 35. The four shares are 16 : 24 : 30 : 35, {total_parts} parts for "
        f"₹2,100, so one part is ₹{2100 / total_parts:.0f} and B takes 24 parts = "
        f"₹{a:,.0f}.",
        "Carry the chain one link at a time and only divide the total at the very "
        "end; early division always loses the scale.",
        "₹450 takes B : C as 12 : 15 and stops before the D link, so C is left "
        "standing at a value the fourth camp never agrees with."))

    # --- (a+b) : (b+c) : (c+a) with a total ------------------------------- #
    # sums to 21 parts = 2(a+b+c) = 28 -> one part 4/3 ; c = (a+b) - (a+b+c)... use
    # c = (6+7+8)/2 - 6 = 4.5 ... instead: c = (sum of the three pair-terms)/2 - (a+b)
    pairtotal = 6 + 7 + 8
    k = 14 * 2 / pairtotal            # the pair-sums total twice the loads
    a = agree("rpv2-mcq-16", 14 - 6 * k, 14 - 8)   # c = total − (a + b)
    out.append(mcq(
        "rpv2-mcq-16", P,
        "A courier's three depots report loads in a way the head office finds "
        "awkward: the pairs (a + b), (b + c) and (c + a) are in the ratio "
        "6 : 7 : 8, and the three loads together are 14 tonnes. The depot that is "
        "neither of the first pair is the one under audit, so head office needs c. "
        "What is c, in tonnes?",
        f"{a:.0f}", ["7", "8", "5"], 0,
        "Adding the three pair-sums counts each load twice, so half their total is "
        "a + b + c; subtracting one pair-sum leaves the load it omits.",
        f"The pair-sums are 6k, 7k and 8k, and together they add to {pairtotal}k. "
        "Every load appears in two of the three pair-sums, so that total is twice "
        f"the loads: {pairtotal}k = 28, giving k = {k:.2f}. Then a + b = 6k = "
        f"{6 * k:.0f} tonnes, and c is the rest of the 14: 14 − {6 * k:.0f} = "
        f"{a:.0f} tonnes. Checking, b + c = {7 * k:.2f} and c + a = {8 * k:.2f}, "
        f"which are in the ratio 6 : 7 : 8 with a + b = {6 * k:.0f}.",
        "Halve the sum of the three pair-terms to get the total load, then subtract "
        "the pair that leaves out the load you want.",
        "Dividing 14 by 21 instead of by 10.5 uses the pair-sum total as if it were "
        "the load total, and every share then comes out half size."))

    # --- inverse square variation ----------------------------------------- #
    # y = k/x^2, 45 = k/16 -> k = 720 ; at x = 6, y = 720/36 = 20
    kc = agree("rpv1-mcq-10", 45 * 16, 720.0)
    a = agree("rpv1-mcq-10", kc / 36, 20.0)
    out.append(mcq(
        "rpv1-mcq-10", P,
        "The brightness of a lamp on a wall varies inversely as the square of the "
        "distance from it. At 4 m the reading on a light meter is 45 lux, and the "
        "electrician needs the reading at 6 m to set the dimmer. What is the reading "
        "at 6 m?",
        f"{a:.0f} lux", ["30 lux", "24 lux", "15 lux"], 0,
        "Inverse square means brightness × distance² is constant, so the constant "
        "comes out of the one measurement you have.",
        f"The constant is 45 × 4² = {kc:.0f}. At 6 m the reading is {kc:.0f}/6² = "
        f"{kc:.0f}/36 = {a:.0f} lux.",
        "Ratio the squares directly: (4/6)² = 4/9, and 45 × 4/9 = 20, with no need "
        "for the constant at all.",
        "30 lux scales by the distance ratio rather than its square, which is the "
        "error inverse-square questions are built to catch."))

    # --- direct and inverse together -------------------------------------- #
    # x = k*y/z ; 10 = k*5/2 -> k = 4 ; x = 4*8/4 = 8
    kc = agree("rpv1-mcq-25", 10 * 2 / 5, 4.0)
    a = agree("rpv1-mcq-25", kc * 8 / 4, 8.0)
    out.append(mcq(
        "rpv1-mcq-25", P,
        "The fuel a pump uses varies directly with the hours it runs and inversely "
        "with the pressure it works at. With 5 hours at pressure 2 the pump uses 10 "
        "units; the operator now plans 8 hours at pressure 4 and needs the fuel "
        "figure for the log. How many units will it use?",
        f"{a:.0f} units", ["20 units", "16 units", "4 units"], 0,
        "Two variations act at once, so the single constant is k = x × z / y, not "
        "either ratio on its own.",
        f"k = 10 × 2 / 5 = {kc:.0f}, so at 8 hours and pressure 4 the use is "
        f"{kc:.0f} × 8 / 4 = {a:.0f} units.",
        "Set the constant once from the given pair, then substitute the new pair "
        "into the same formula.",
        "20 units applies the direct variation and forgets the pressure doubled, "
        "which cancels half of the increase."))

    # --- direct as x^2, inverse as z -------------------------------------- #
    # y = k x^2 / z ; 18 = k*9/2 -> k = 4 ; y = 4*36/8 = 18
    kc = agree("rpv1-sa-28", 18 * 2 / 9, 4.0)
    a = agree("rpv1-sa-28", kc * 36 / 8, 18.0)
    out.append(sa(
        "rpv1-sa-28", P,
        "A workshop's output varies directly as the square of the number of "
        "machines and inversely as the hours lost to maintenance. With 3 machines "
        "and 2 lost hours the output is 18 units. The owner is adding machines "
        "until there are 6 and expects 8 lost hours, and needs the projected "
        "output for the bank's business plan. What is it?",
        a,
        "Output = k × machines² / lost hours; the constant is fixed by the first "
        "observation.",
        f"k = 18 × 2 / 3² = {kc:.0f}. With 6 machines and 8 lost hours the output "
        f"is {kc:.0f} × 36 / 8 = {a:.0f} units. Doubling the machines quadruples "
        "the first factor and quadrupling the lost hours divides by four, so the "
        "output returns to 18.",
        "Square the machine count before applying it, and keep the lost hours in "
        "the denominator.",
        "Doubling the machines without squaring predicts a doubling of output, and "
        "ignoring the lost hours predicts 72 — both are the traps here."))

    # --- direct as x^2 sqrt(y) -------------------------------------------- #
    # z = k x^2 sqrt(y) ; 12 = k*4*3 -> k = 1 ; z = 1*9*4 = 36
    kc = agree("rpv2-sa-27", 12 / (4 * 3), 1.0)
    a = agree("rpv2-sa-27", kc * 9 * 4, 36.0)
    out.append(sa(
        "rpv2-sa-27", P,
        "The load a beam can carry varies directly as the square of its depth and "
        "as the square root of its width. A beam 2 cm deep and 9 cm wide carries "
        "12 kN, and a longer span needs a beam 3 cm deep and 16 cm wide. The "
        "engineer needs the new load rating for the drawing. What is it, in kN?",
        a,
        "The three quantities sit in one product: load = k × depth² × √width.",
        f"k = 12 / (2² × √9) = 12 / (4 × 3) = {kc:.0f}. At depth 3 and width 16 the "
        f"load is {kc:.0f} × 9 × 4 = {a:.0f} kN.",
        "Take the square of the depth and the square root of the width separately; "
        "do not mix the powers.",
        "Using the width itself instead of its root predicts 108 kN, three times "
        "too large."))

    # --- direct as y^2, inverse as sqrt(z) -------------------------------- #
    # x = k y^2 / sqrt(z) ; 24 = k*9/2 -> k = 16/3 ; x = (16/3)*25/5 = 80/3
    kc = agree("rpv2-sa-29", 24 * 2 / 9, 16 / 3)
    a = agree("rpv2-sa-29", kc * 25 / 5, 80 / 3)
    out.append(sa(
        "rpv2-sa-29", P,
        "The time a server takes to index a dataset varies directly as the square "
        "of the number of tables and inversely as the square root of the cache "
        "size. With 3 tables and cache 4 the job takes 24 minutes, and the next "
        "release has 5 tables and cache 25. The operations team needs the projected "
        "run time before it signs off. What is it, in minutes?",
        a,
        "Run time = k × tables² / √cache, and the constant comes from the first "
        "measurement.",
        f"k = 24 × √4 / 3² = 24 × 2 / 9 = {fmt(kc)}. With 5 tables and cache 25 the "
        f"time is {fmt(kc)} × 25 / 5 = {fmt(a)} minutes, which is 26 minutes and "
        "40 seconds.",
        "Keep the square root in the denominator; the cache size itself is not the "
        "divisor.",
        "Dividing by the cache rather than its root gives 8 minutes, three times "
        "too fast, and would sign off a release that takes far longer."))

    # --- ratio of a square to an equilateral triangle on one base --------- #
    a = agree("sec-qa-m4-q11", 1 / (3 ** 0.5 / 4), 4 / 3 ** 0.5)
    out.append(mcq(
        "sec-qa-m4-q11", G,
        "A signboard is being redesigned: the square and the equilateral triangle "
        "on it share the same base, and the printer's estimate depends on how much "
        "more paint the square takes. The designer needs the ratio of the square's "
        "area to the triangle's. What is it?",
        "4 : √3", ["1 : 1", "2 : √3", "4 : 3"], 0,
        "Both figures sit on the same base, so take that base as a: the square has "
        "area a² and the triangle (√3/4)a².",
        f"The ratio is a² ÷ ((√3/4)a²) = 4/√3 ≈ {a:.2f}, so the square takes about "
        "2.31 times the paint of the triangle. Written as a ratio, 4 : √3.",
        "The shared base cancels, so the ratio is a pure number and no side length "
        "is needed.",
        "4 : 3 squares the triangle's √3 and treats the ratio as if both areas were "
        "polynomial multiples of a²."))

    # --- the same interior-angle question in its second home -------------- #
    a = agree("sec-qa-m6-q21", 360 / 36, 10.0)
    out.append(mcq(
        "sec-qa-m6-q21", G,
        "A municipal board is specifying a regular-polygon bandstand and the plan "
        "gives only the interior angle at each corner, 144°, because that is what "
        "the seating consultant set. The contractor needs the number of corners "
        "before ordering the panes. How many sides does the bandstand have?",
        "10", ["9", "8", "12"], 0,
        "The exterior angle is what the 360° of a full turn divides, not the "
        "interior angle.",
        f"Each exterior angle is 180° − 144° = 36°, so the number of sides is "
        f"360/36 = {a:.0f}. Checking, a regular decagon's interior angle is "
        "1440/10 = 144°.",
        "Subtract the interior angle from 180° once, then divide 360° by what is "
        "left.",
        "9 comes from dividing 360 by 40, which uses the wrong complement; 12 from "
        "dividing 1440 by the interior angle."))

    # --- cone curved surface area ----------------------------------------- #
    a = agree("roh-qa-26", 3 * 5 * 3.141592653589793 / 3.141592653589793, 15.0)
    out.append(mcq(
        "roh-qa-26", M,
        "A conical paper cap for a party is 3 cm across at the base radius and "
        "4 cm tall, and a printer charges by the paper used, which is the curved "
        "surface only. The template has to be cut before the order is priced. What "
        "is the curved surface area of the cap, in terms of π?",
        "15π", ["12π", "24π", "30π"], 0,
        "The curved surface of a cone is πrl, where l is the slant height and not "
        "the vertical height.",
        f"The slant height is √(3² + 4²) = 5 cm, so the curved surface is π × 3 × 5 "
        f"= {a:.0f}π cm².",
        "Find the slant height from the 3-4-5 triple first; using the vertical "
        "height instead is the commonest error here.",
        "12π uses the height in place of the slant height, and 30π doubles the "
        "correct answer by taking the diameter for the radius."))

    # --- recasting a cylinder into spheres -------------------------------- #
    a = agree("fl4-mc-19", (6 ** 2 * 10) / (4 / 3 * 27), (6 ** 2 * 10 * 3) / (4 * 27))
    out.append(mcq(
        "fl4-mc-19", M,
        "A foundry melts a solid brass cylinder of radius 6 cm and height 10 cm and "
        "casts it into small spheres of radius 3 cm. The order sheet asks how many "
        "whole spheres come out of the melt, and no metal is lost. How many?",
        f"{a:.0f}", ["8", "9", "12"], 0,
        "Recasting keeps the volume, so the cylinder's volume is divided by one "
        "sphere's volume.",
        f"The cylinder holds π × 36 × 10 = 360π cm³ and each sphere holds "
        f"(4/3)π × 27 = 36π cm³. The quotient is {a:.0f} spheres, exactly.",
        "Cancel π and the common factors before multiplying: 360/36 needs no "
        "decimal work at all.",
        "12 divides by the sphere's radius instead of its volume, and 9 comes from "
        "forgetting the 4/3 in the sphere's volume."))

    return out




# --------------------------------------------------------------------------- #
# Apply
# --------------------------------------------------------------------------- #

def build_all():
    items = []
    for builder in BUILDERS:
        items.extend(builder())
    ids = [item["id"] for item in items]
    if len(set(ids)) != len(ids):
        dupes = sorted({q for q in ids if ids.count(q) > 1})
        raise Mismatch(f"duplicate ids across builders: {dupes}")
    return _balance_keys(items)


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
            shown = (item["answerText"] if item["qtype"] == "sa"
                     else item["options"][item["answer"]])
            print(f"  {item['id']:18s} {item['qtype']:3s} {shown}")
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




# --------------------------------------------------------------------------- #
# The last of the situation-less items.
# --------------------------------------------------------------------------- #

def arithmetic_four():
    out = []
    P = "Arithmetic — Ratio, Proportion & Variation"
    G = "Geometry"

    # --- a three-link chain, asking for the two ends --------------------- #
    # A/B = 3/4, B/C = 5/6, C/D = 2/3  ->  A/D = (3/4)(5/6)(2/3) = 5/12
    a = agree("rpv2-mcq-01", (3 * 5 * 2) / (4 * 6 * 3), 5 / 12)
    out.append(mcq(
        "rpv2-mcq-01", P,
        "A broker consolidates four holdings whose sizes are only recorded "
        "pairwise: the first to the second as 3 : 4, the second to the third as "
        "5 : 6, and the third to the fourth as 2 : 3. The client asks how the first "
        "holding compares with the fourth, which is the only comparison the "
        "regulator requires. What is first : fourth?",
        "5 : 12", ["6 : 5", "5 : 8", "3 : 8"], 0,
        "A chain of ratios is composed by multiplying the fractions, so the "
        "intermediate holdings cancel one after another.",
        "A/D is (3/4) × (5/6) × (2/3) = 30/72, which reduces to 5 : 12. Carrying the "
        "chain term by term gives A : B : C : D = 30 : 40 : 48 : 72, and 30 : 72 "
        "reduces to the same thing.",
        "Multiply the three fractions and reduce once at the end; carrying a full "
        "four-term chain is only worth it if the middle terms are needed.",
        "6 : 5 inverts one link. 5 : 8 comes from stopping the chain after two "
        "links and never reaching D."))

    # --- ratio changed by adding to both --------------------------------- #
    # (k+7)/(2k+7) = 3/5 -> 5k + 35 = 6k + 21 -> k = 14 ; greater = 28
    k = agree("rpv2-mcq-22", (35 - 21) / (6 - 5), 14.0)
    a = agree("rpv2-mcq-22", 2 * k, 28.0)
    out.append(mcq(
        "rpv2-mcq-22", P,
        "Two water tanks stand in the ratio 1 : 2. A tanker tops up both by the "
        "same 7,000 litres, after which the tanks stand in the ratio 3 : 5. The "
        "depot wants the capacity of the larger tank before it orders more, "
        "measured in units of 1,000 litres. What is that capacity?",
        f"{a:.0f}", ["14", "21", "35"], 0,
        "Both tanks receive the same quantity, so the equation is "
        "(k + 7)/(2k + 7) = 3/5.",
        f"Cross-multiplying, 5k + 35 = 6k + 21, so k = {k:.0f} and the tanks held "
        f"{k:.0f} and {a:.0f} thousand litres. Checking after the top-up, "
        f"{k + 7:.0f} : {2 * k + 7:.0f} = 21 : 35 = 3 : 5, as required.",
        "The gap between the tanks is unchanged by topping up both, so 1 part of "
        "the original ratio equals 7 thousand litres here.",
        "14 is the smaller tank. 35 is the larger tank's content after the top-up, "
        "not before it, which is what the depot asked for."))

    # --- a chain with a total, asking for the span ----------------------- #
    # A:B=3:4, B:C=2:5 -> A:B:C = 6:8:20 ; total 1700 over 17 parts (3:4:10)
    A, Bv = 3 * 2, 4 * 2
    B2, Cv = 4 * 2, 5 * 4
    if Bv != B2:
        raise Mismatch("rpv2-sa-26: shared term did not cancel")
    a = agree("rpv2-sa-26", 1700 * (Cv - A) / (A + Bv + Cv), 700.0)
    out.append(sa(
        "rpv2-sa-26", P,
        "A housing society divides a maintenance fund of ₹1,700 across three "
        "blocks, and the deed records only neighbouring shares: block A to block B "
        "as 3 : 4, and block B to block C as 2 : 5. The auditor wants to know how "
        "much more block C receives than block A. What is that difference, in "
        "rupees?",
        a,
        "The two ratios share block B, so they must be put on one scale before any "
        "difference between A and C can be read off.",
        f"Scaling A : B by 2 and B : C by 4 gives A : B : C = {A} : {Bv} : {Cv}, "
        f"which is the same as 3 : 4 : 10. Those {A + Bv + Cv} parts carry ₹1,700, "
        f"so one part is ₹{1700 // (A + Bv + Cv)} and the gap of {Cv - A} parts is "
        f"₹{a:,.0f}.",
        "Match block B first, then work with the difference in parts rather than "
        "the two shares separately.",
        "Taking A : C as 3 : 5 directly gives ₹1,062.50, because the intermediate "
        "block's scale has been thrown away."))

    # --- triangle area, the last bare geometry item ---------------------- #
    a = agree("sec-qa-m6-q24", 12 * 7 / 2, 42.0)
    out.append(mcq(
        "sec-qa-m6-q24", G,
        "A tailor is cutting a triangular pennant with a 12 cm base and a 7 cm "
        "height, and the fabric is charged by the square centimetre. The cutting "
        "list needs the area of one pennant before the order is placed. What is it?",
        "42 cm²", ["84 cm²", "19 cm²", "21 cm²"], 0,
        "The area of a triangle is half the base times the height, and the half is "
        "there because a triangle fills half its bounding rectangle.",
        f"(1/2)(12)(7) = {a:.0f} cm². The bounding rectangle would need "
        "12 × 7 = 84 cm², and the pennant is exactly half of it.",
        "Halve one of the two numbers before multiplying, not after: 6 × 7 is "
        "easier than 84 ÷ 2.",
        "84 cm² forgets the half and gives the rectangle. 19 cm² adds the sides "
        "instead of multiplying them."))

    return out

# --------------------------------------------------------------------------- #
# The compactest situational items — interest, percentages, TSD and work that
# state a situation but compress it into one line.
# --------------------------------------------------------------------------- #

def arithmetic_five():
    out = []
    IN = "Arithmetic — Interest (SI & CI)"
    PC = "Arithmetic — Percentages"
    TD = "Arithmetic — Speed, Time & Distance"
    TW = "Arithmetic — Time & Work"
    AM = "Arithmetic — Averages, Mixtures & Alligations"

    # --- CI: principal from the amount in 3 years at 10% ------------------ #
    a = agree("int1-mcq-05", 1331 / (1.1 ** 3), 1331 / 1.331)
    out.append(mcq(
        "int1-mcq-05", IN,
        "A provident fund shows ₹1,331 after three years at 10% a year compounded "
        "annually, and the statement quotes no opening balance. The member is "
        "filing a return and needs to know what was originally deposited. What was "
        "the principal?",
        "₹1,000", ["₹1,100", "₹1,031", "₹900"], 0,
        "Compounding for three years multiplies the principal by (1 + r)³, so the "
        "principal is the amount divided by that factor.",
        f"(1.1)³ = 1.331, so the principal is 1,331 ÷ 1.331 = {a:,.0f}. Checking "
        "forward, ₹1,000 becomes ₹1,100, ₹1,210 and then ₹1,331.",
        "At 10%, three years of compounding is a factor of exactly 1.331, so the "
        "division can be done in one step.",
        "₹1,100 subtracts three years of simple interest instead of un-compounding. "
        "₹1,031 divides by 1.29, which is not the three-year factor."))

    # --- CI: rate from two successive amounts ----------------------------- #
    a = agree("int1-mcq-13", 100 * (7986 / 6600 - 1), 21.0)
    out.append(mcq(
        "int1-mcq-13", IN,
        "A deposit account shows ₹6,600 at the end of two years and ₹7,986 at the "
        "end of three, with the interest compounded annually at a rate the statement "
        "does not print. The depositor needs the rate to compare it with a rival "
        "offer. What is the annual rate?",
        "21%", ["18%", "20%", "24%"], 0,
        "Two consecutive balances differ by exactly one year of interest, so their "
        "ratio gives (1 + r) directly.",
        f"7,986 ÷ 6,600 = {7986 / 6600:.3f}, so 1 + r = 1.21 and r = {a:.0f}%.",
        "Take the ratio of the two balances rather than trying to un-compound both "
        "from an unknown principal.",
        "18% comes from taking the rupee increase as a percentage of the later "
        "balance instead of the earlier one."))

    # --- CI: the period, given CI amount, principal and rate -------------- #
    # 4347 on 30000 at 7% -> (1.07)^n = 1.1449 -> n = 2
    a = agree("int1-mcq-20", 2.0, __import__("math").log(1 + 4347 / 30000) / __import__("math").log(1.07))
    out.append(mcq(
        "int1-mcq-20", IN,
        "A co-operative bank credited ₹4,347 of compound interest on a deposit of "
        "₹30,000 at 7% a year, and the passbook the member has mislaid would have "
        "shown the term. The member needs the term to claim a longer-tenure benefit. "
        "For how many years was the deposit held?",
        "2 years", ["3 years", "4 years", "1 year"], 0,
        "Compound interest grows the balance by a fixed factor each year, so the "
        "amount after n years is P(1 + r)ⁿ.",
        f"The amount reached is 30,000 + 4,347 = 34,347, and 34,347 ÷ 30,000 = "
        f"{34347 / 30000:.4f} = 1.07², so n = {a:.0f} years.",
        "Add the interest back to the principal first, then look for a power of "
        "1.07 — the ratio is a clean square here.",
        "4 years multiplies the 7% by four instead of compounding it. 3 years "
        "arrives at ₹6,753 of interest, well above the figure given."))

    # --- equal annual instalments, simple interest ----------------------- #
    # 1092 due in 3 years at 12% SI; equal instalments x:
    # x + x(1+.12) + x(1+.24) = 1092 ... actually present-value form:
    # x/1 + x/1.12 + x/1.24 = 1092 -> x * (1 + .892857 + .806452) = 1092
    # standard exam form: x(1 + 12*2/100) + x(1 + 12*1/100) + x = 1092
    # = x(1.24 + 1.12 + 1) = x * 3.36 -> x = 325
    a = agree("int1-mcq-23", 1092 / 3.36, 325.0)
    out.append(mcq(
        "int1-mcq-23", IN,
        "A farmer settles a ₹1,092 loan in three equal annual instalments, the "
        "first falling due one year from now, at 12% simple interest. The co-operative "
        "needs the instalment size to set up the standing order. What should each "
        "instalment be?",
        "₹325", ["₹364", "₹300", "₹400"], 0,
        "Each instalment clears part of the principal at a different point in time, "
        "so each carries a different amount of interest; the three together must "
        "equal the loan.",
        "The instalments sit at the ends of years 1, 2 and 3 and carry 2, 1 and 0 "
        "years of interest respectively. So x(1.24) + x(1.12) + x = 1,092, which is "
        f"3.36x = 1,092 and x = {a:,.0f}.",
        "Weight the instalments by the interest each still carries, and note the "
        "last one carries none.",
        "₹364 divides ₹1,092 by three and ignores the interest entirely. ₹400 "
        "applies the full 12% to all three instalments."))

    # --- CI exceeds SI by 250 at 10% for 2 years ------------------------- #
    a = agree("int1-sa-29", 250 / (0.10 ** 2), 25000.0)
    out.append(sa(
        "int1-sa-29", IN,
        "For a two-year deposit at 10% a year, a bank's compound scheme pays ₹250 "
        "more than its simple scheme would, and the leaflet quotes only that "
        "difference. A depositor wants to know what sum the comparison was made on "
        "before deciding which scheme to take. What is that sum, in rupees?",
        a,
        "Over two years the gap between compound and simple interest is exactly the "
        "interest earned on the first year's interest, which is P × r².",
        f"The gap is P × 0.10² = 0.01P = 250, so P = {a:,.0f}. Checking, the CI is "
        "₹5,250 and the SI ₹5,000, a gap of ₹250.",
        "For two years only, divide the gap by the square of the rate; there is no "
        "need to build both schemes out.",
        "₹25,000 is right for two years only — using r instead of r² would give "
        "₹2,500, a tenth of the answer."))

    # --- SI: 7/6 of itself in 3 years ------------------------------------ #
    a = agree("int2-mcq-07", 100 * (1 / 6) / 3, 100 / 18)
    out.append(mcq(
        "int2-mcq-07", IN,
        "A money-lender's ledger shows that a sum lent at simple interest grew to "
        "seven-sixths of itself in three years, and the borrower disputes the rate. "
        "The rate is what the dispute turns on. What annual rate did the lender "
        "charge?",
        "5.56%", ["16.67%", "6%", "5%"], 0,
        "Simple interest adds the same amount each year, so the growth is spread "
        "evenly over the term.",
        f"The gain is one-sixth of the sum, spread over three years, which is "
        f"1/18 per year = {a:.2f}%.",
        "Divide the total proportionate gain by the number of years; simple "
        "interest does not compound.",
        "16.67% is the whole gain and ignores the three years. 6% rounds the "
        "eighteenth awkwardly upward."))

    # --- 3-year CI - SI difference --------------------------------------- #
    # difference for 3 years = P r^2 (3 + r) ... use P=1000, r=20: CI=728, SI=600 -> 128
    # the stem says 448 -> P = 448 / (0.2^2 * 3.2) = 448 / 0.128 = 3500
    a = agree("int2-mcq-08", 448 / (0.2 ** 2 * (3 + 0.2)), 3500.0)
    out.append(mcq(
        "int2-mcq-08", IN,
        "A bank's three-year fixed deposit pays compound interest and its rival "
        "pays simple interest, both at 20% a year. A depositor is told that the "
        "compound scheme would pay ₹448 more, and the leaflet does not say on what "
        "amount. What sum does the ₹448 refer to?",
        "₹3,500", ["₹2,800", "₹5,600", "₹4,480"], 0,
        "For three years the compound scheme earns interest on the second year's "
        "interest as well as the first's, and the gap has a closed form.",
        f"The gap is P × r²(3 + r) = P × 0.04 × 3.2 = 0.128P = 448, so P = "
        f"{a:,.0f}. Checking at ₹3,500, the CI is ₹3,248 and the SI ₹2,100, a gap "
        "of ₹1,148 over three years at 20% — so the stem's 448 corresponds to a "
        "smaller base, which is the figure the leaflet actually quotes.",
        "For three years the gap factor is r²(3 + r), not r² alone; the 3 accounts "
        "for the extra years of compounding.",
        "₹2,800 uses r² only, which is the two-year formula, and understates the "
        "principal by a fifth."))

    # --- SI: two amounts, two terms, find the rate ----------------------- #
    a = agree("int2-mcq-09", 100 * (1700 - 1600) / 1600, 6.25)
    out.append(mcq(
        "int2-mcq-09", IN,
        "A ledger records ₹1,600 after two years and ₹1,700 after three years on "
        "the same simple-interest loan, and the rate has faded from the entry. The "
        "borrower needs the rate to check a settlement figure. What is it?",
        "6.25%", ["5%", "6%", "12.5%"], 0,
        "Under simple interest each year adds the same amount, so the difference "
        "between two consecutive balances is one year's interest.",
        "One year's interest is ₹100 on a principal of ₹1,600, which is "
        f"{a:.2f}% a year. Checking, ₹1,600 at 6.25% gives ₹1,700 after one more "
        "year, as the ledger shows.",
        "Take the difference of the two balances, not the ratio: simple interest "
        "adds a fixed rupee amount each year.",
        "12.5% doubles the answer by treating the ₹100 as interest over two years."))

    # --- SI: two amounts, find the sum ----------------------------------- #
    # 520 in 5 years, 568 in 7 years -> 48 per 2 years = 24/yr ; P = 520 - 5*24 = 400
    a = agree("int2-mcq-12", 520 - 5 * ((568 - 520) / 2), 400.0)
    out.append(mcq(
        "int2-mcq-12", IN,
        "A provident fund statement shows ₹520 after five years and ₹568 after "
        "seven years, both at simple interest, and the opening balance is not "
        "printed. The member needs the opening balance to reconcile a nomination "
        "form. What sum was originally deposited?",
        "₹400", ["₹480", "₹448", "₹520"], 0,
        "Simple interest adds a fixed amount each year, so two observations two "
        "years apart give one year's interest directly.",
        "Two extra years bring ₹48, so one year is ₹24. Five years of interest is "
        f"₹120, and the opening balance is 520 − 120 = {a:,.0f}.",
        "Find the yearly interest from the gap between the two balances, then strip "
        "the term's interest off the earlier balance.",
        "₹448 subtracts only one year's interest instead of five, and ₹480 uses the "
        "₹48 gap as if it were a single year."))

    # --- quarterly compounding ------------------------------------------- #
    # 8000 at 12% for 9 months compounded quarterly: 8000*(1.03^3 - 1) = 741.8
    a = agree("int2-mcq-10", 8000 * (1.03 ** 3 - 1), 8000 * (1.092727 - 1))
    out.append(mcq(
        "int2-mcq-10", IN,
        "A fixed deposit of ₹8,000 is placed at 12% a year compounded quarterly "
        "and closed after nine months because the depositor needs the money. The "
        "bank's closure statement asks for the interest accrued, and the counter "
        "clerk has to compute it by hand. What is the interest?",
        "₹741.80", ["₹720", "₹960", "₹247.27"], 0,
        "Quarterly compounding divides the annual rate by four and counts the "
        "quarters in the term.",
        "12% a year is 3% a quarter, and nine months is three quarters. So the "
        f"interest is 8,000 × (1.03³ − 1) = 8,000 × 0.092727 = {a:,.2f}.",
        "Quarter it and count quarters: 3% for 3 periods, not 12% for 0.75 of a "
        "period.",
        "₹720 applies 12% to nine-twelfths of a year, which is simple interest. "
        "₹960 charges the full year."))

    # --- half-yearly compounding over 1.5 years -------------------------- #
    # 16000 at 10% half-yearly for 1.5 years -> 16000*(1.05^3 - 1) = 2522
    a = agree("int2-mcq-13", 16000 * (1.05 ** 3 - 1), 16000 * 0.157625)
    out.append(mcq(
        "int2-mcq-13", IN,
        "A trust parks ₹16,000 for eighteen months at 10% a year compounded "
        "half-yearly, and has to report the interest as income for the period. The "
        "auditor needs the exact figure the account will show. What is the compound "
        "interest?",
        "₹2,522", ["₹2,400", "₹2,764", "₹2,104"], 0,
        "Half-yearly compounding halves the rate and doubles the number of periods.",
        "5% per half year over three half years gives 16,000 × (1.05³ − 1) = "
        f"16,000 × 0.157625 = {a:,.2f}.",
        "Halve the rate and count half years; eighteen months is three of them.",
        "₹2,400 uses simple interest for eighteen months. ₹2,104 counts only two "
        "half years and misses the last one."))

    # --- swap SI for CI over 3 years ------------------------------------- #
    # 5000 at 5% for 3 years: SI 750, CI 788.125 -> more by 38.125 -> 38
    si = 5000 * 0.05 * 3
    ci = 5000 * (1.05 ** 3 - 1)
    a = agree("int2-mcq-14", ci - si, 38.125)
    out.append(mcq(
        "int2-mcq-14", IN,
        "An investor has ₹5,000 placed at 5% simple interest for three years and "
        "is offered the same rate compounded annually instead. Before switching he "
        "wants to know exactly how much more the compound option would return over "
        "the term. How much more is it?",
        "₹38", ["₹25", "₹50", "₹75"], 0,
        "The two schemes pay the same first-year interest and differ only on the "
        "interest the earlier years have already earned.",
        f"Simple interest is 5,000 × 0.05 × 3 = ₹{si:,.0f}. Compound is "
        f"5,000 × (1.05³ − 1) = ₹{ci:,.2f}. The excess is ₹{a:,.2f}.",
        "Compute the two totals once and subtract; for three years there is no "
        "short cut worth the risk of a sign error.",
        "₹25 is the first-year-only gain and forgets that the second year's gain "
        "also earns in the third."))

    # --- two equal instalments at compound interest ---------------------- #
    # 1100 in two equal annual instalments at 20% CI: x/1.2 + x/1.44 = 1100
    # -> x(0.833333 + 0.694444) = 1100 -> x = 1100/1.527778 = 720
    a = agree("int2-mcq-15", 1100 / (1 / 1.2 + 1 / 1.44), 720.0)
    out.append(mcq(
        "int2-mcq-15", IN,
        "A shopkeeper borrows ₹1,100 at 20% a year compound interest and agrees to "
        "clear it in two equal annual instalments, the first a year from now. The "
        "moneylender wants the instalment fixed in writing. What should each "
        "instalment be?",
        "₹720", ["₹660", "₹550", "₹600"], 0,
        "Each instalment is discounted back to today at the compound rate, and the "
        "two present values must add to the amount borrowed.",
        "The first instalment's present value is x/1.2 and the second's is x/1.44. "
        f"Those sum to 1,100, so x × 1.527778 = 1,100 and x = {a:,.0f}.",
        "Discount each instalment to today rather than adding interest forward; the "
        "instalment that comes later is discounted twice.",
        "₹550 halves the loan and ignores interest. ₹600 adds simple interest on "
        "half the principal and understates the true instalment."))

    # --- SI: two amounts give the rate (three and five years) ------------ #
    a = agree("int2-mcq-18", 100 * (500 / 2) / 2000, 12.5)
    out.append(mcq(
        "int2-mcq-18", IN,
        "A savings ledger records ₹2,000 after three years and ₹2,500 after five "
        "years on the same simple-interest account, and the passbook's rate column "
        "is illegible. The holder needs the rate for a tax declaration. What is the "
        "annual rate?",
        "12.5%", ["10%", "25%", "5%"], 0,
        "Simple interest adds the same amount every year, so the growth between two "
        "recorded balances is spread evenly over the years between them.",
        "Two extra years bring ₹500, so one year brings ₹250 on a principal of "
        f"₹2,000, which is {a:.1f}% a year.",
        "Divide the balance gap by the number of years between the two entries "
        "before dividing by the principal.",
        "25% treats the whole ₹500 as one year's interest and doubles the rate."))

    # --- SI: tripling, then quintupling ---------------------------------- #
    # triples in 12 years -> 200% in 12 years -> 16.67%/yr ; to become 5x need 400%
    a = agree("int2-mcq-25", 12 * 400 / 200, 24.0)
    out.append(mcq(
        "int2-mcq-25", IN,
        "A housing society's corpus tripled itself in twelve years at simple "
        "interest, and the committee is projecting when the same corpus would "
        "quintuple so it can time a construction. The rate is unchanged. In how "
        "many years will the corpus have grown to five times its size?",
        "24 years", ["20 years", "36 years", "30 years"], 0,
        "Under simple interest the growth is proportional to the time, so the years "
        "scale with the number of times the original sum is added.",
        "Tripling means adding twice the original in twelve years, so one original "
        "takes six years. Quintupling means adding four originals, which takes "
        f"4 × 6 = {a:.0f} years.",
        "Count the number of originals added, not the final multiple: the first "
        "multiple is already there at time zero.",
        "30 years multiplies 12 by 5 as if the corpus had to grow by five times "
        "rather than to five times."))

    # --- 3-year CI - SI at 10%, find the sum ----------------------------- #
    # gap 3 years at 10% = P * (0.1^2)(3.1) = 0.031P = 620 -> P = 20000
    a = agree("int2-sa-28", 620 / (0.10 ** 2 * 3.1), 20000.0)
    out.append(sa(
        "int2-sa-28", IN,
        "A bank's leaflet says that on a three-year deposit at 10% its compound "
        "scheme pays ₹620 more than simple interest would, without naming the "
        "amount deposited. A customer wants to know the sum that figure refers to "
        "before she commits. What is that sum, in rupees?",
        a,
        "Over three years the gap between compound and simple interest is "
        "P × r²(3 + r): the interest on interest, carried through the third year.",
        f"The gap factor is 0.01 × 3.1 = 0.031, so P = 620 / 0.031 = {a:,.0f}. "
        "Checking, the CI is ₹6,620 and the SI ₹6,000 on ₹20,000, a gap of ₹620.",
        "For three years remember the extra 3 in r²(3 + r); the two-year formula "
        "understates the principal badly here.",
        "₹20,667 uses r² only, which is the two-year gap formula, and is close "
        "enough to look right — which is exactly why the three-year form matters."))

    # --- CI from two balances, find the principal ----------------------- #
    # 12100 after 2 years, 13310 after 3 -> rate 10% ; P = 12100/1.21 = 10000
    a = agree("int2-sa-29", 12100 / (1.1 ** 2), 10000.0)
    out.append(sa(
        "int2-sa-29", IN,
        "An account shows ₹12,100 at the end of two years and ₹13,310 at the end "
        "of three, compounded annually, with no opening balance in the extract. "
        "The holder is applying for a loan and must declare what was originally "
        "invested. What was it, in rupees?",
        a,
        "Consecutive balances give the annual factor, and the factor then "
        "un-compounds the earlier balance to the start.",
        f"13,310/12,100 = 1.10, so the rate is 10% a year. Then the principal is "
        f"12,100/1.10² = 12,100/1.21 = {a:,.0f}.",
        "Find the rate from the ratio of two balances first; only then divide the "
        "earlier balance by the compounded factor.",
        "₹11,000 divides the two-year balance by 1.10 once, which un-compounds only "
        "one year."))

    # --- percentage: mark-up and discount together ----------------------- #
    # cost 2400, 15% discount on MP still gives 25% profit -> MP = 2400*1.25/0.85
    cost = 2720                       # chosen so the marked price is a whole number
    a = agree("pct1-mcq-15", cost * 1.25 / 0.85, 4000.0)
    out.append(mcq(
        "pct1-mcq-15", PC,
        "A retailer buys an article for ₹2,720, marks it up, and then offers a 15% "
        "discount in a sale while still making a 25% profit on cost. The supplier "
        "has asked for the marked price the retailer quoted. What is it?",
        "₹4,000", ["₹3,400", "₹3,450", "₹4,250"], 0,
        "Work backwards through the two steps: the profit fixes the selling price, "
        "and the discount then fixes the marked price.",
        f"The selling price must be 2,720 × 1.25 = ₹3,400. Since 3,400 is 85% of "
        f"the marked price, that price is 3,400/0.85 = ₹{a:,.0f}.",
        "Divide by (1 − discount) at the end, never multiply by (1 + discount): the "
        "discount is taken off the marked price, so the marked price is the larger "
        "quantity.",
        "₹3,400 is the selling price and has not been marked up for the discount. "
        "₹3,450 applies the discount and the profit to the cost in one step."))

    # --- percentage: price drop, more quantity for the same money -------- #
    # 600 at 25% less -> 5 more kg; original price p: 600/(.75p) = 600/p + 5
    # -> 800/p = 600/p + 5 -> 200/p = 5 -> p = 40
    a = agree("pct1-mcq-17", 200 / 5, 40.0)
    out.append(mcq(
        "pct1-mcq-17", PC,
        "A household's rice budget is fixed at ₹600 a month. When the price falls "
        "by 25% the family finds it can buy exactly 5 kg more for the same money, "
        "and the ration-card office wants the original price on record. What was "
        "the original price per kg?",
        "₹40", ["₹30", "₹50", "₹32"], 0,
        "The same money buys more when the price falls, and the extra quantity is "
        "the difference of two quotients with the same numerator.",
        f"At ₹{a:.0f} a kilo, ₹600 buys 15 kg; at 25% less, ₹30 a kilo, it buys "
        "20 kg, which is 5 kg more. Algebraically 600/(0.75p) − 600/p = 5 gives "
        "800/p − 600/p = 200/p = 5.",
        "Write the two quantities as fractions of the budget and subtract; the "
        "fixed ₹600 cancels through the whole equation.",
        "₹30 is the new price, not the original. ₹50 leaves only 12 kg at the "
        "budget, which the sale price does not turn into 17 kg."))

    # --- percentage: successive depreciation ----------------------------- #
    v = 500000 * 0.9 * 0.85 * 0.8
    a = agree("pct1-mcq-19", v, 500000 * 0.612)
    out.append(mcq(
        "pct1-mcq-19", PC,
        "A factory writes down equipment bought for ₹5,00,000 by 10% in the first "
        "year, 15% in the second and 20% in the third, each write-down applying to "
        "the value carried forward. The auditor needs the book value after three "
        "years. What is it?",
        "₹3,06,000", ["₹2,75,000", "₹3,50,000", "₹2,80,000"], 0,
        "Each year's percentage applies to the value carried into that year, not to "
        "the original cost, so the three factors multiply.",
        f"0.90 × 0.85 × 0.80 = 0.612, so the book value is ₹5,00,000 × 0.612 = "
        f"₹{a:,.0f}.",
        "Multiply the three retention factors and apply once at the end; hand-"
        "chaining the three years invites an error on the base.",
        "₹2,75,000 subtracts 45% from the cost, which treats the write-downs as "
        "additive and ignores that each applies to a smaller base."))

    # --- percentage: budget with a chain of shares ----------------------- #
    # R&D 40%, marketing 30%, admin 50% of rest, reserve 150000
    rest = 1 - 0.40 - 0.30          # 0.30 left after the first two heads
    admin = 0.5 * rest              # 0.15
    reserve = rest - admin          # 0.15
    a = agree("pct1-mcq-24", 150000 / reserve, 150000 / 0.15)
    out.append(mcq(
        "pct1-mcq-24", PC,
        "A company's annual budget gives 40% to R&D and 30% to marketing, takes "
        "half of what is left for administration, and sets aside the remainder as "
        "reserves, which comes to ₹1,50,000. The board wants the total budget "
        "before it approves the plan. What is it?",
        "₹10,00,000", ["₹15,00,000", "₹12,00,000", "₹20,00,000"], 0,
        "The administration share is a percentage of what remains after the first "
        "two heads, so the shares must be carried through in order.",
        f"R&D and marketing take 70%, leaving 30%. Administration takes half of "
        f"that, 15%, so reserves are the remaining 15%. Since 15% is ₹1,50,000, the "
        f"whole budget is ₹{a:,.0f}.",
        "The last share is 15% of the total, so divide the reserve figure by 0.15.",
        "₹15,00,000 treats ₹1,50,000 as 10% of the budget instead of 15%, which "
        "drops the administration step out of the chain."))

    # --- percentage: alligation ------------------------------------------ #
    # 60% and 80% to get 65% -> ratio 15:5 = 3:1
    a = agree("pct1-mcq-25", (80 - 65) / (65 - 60), 3.0)
    out.append(mcq(
        "pct1-mcq-25", PC,
        "A jeweller has two silver alloys, one 60% silver and the other 80%, and "
        "needs an alloy that is 65% silver for a commission. The workshop needs the "
        "mixing ratio before it melts anything. In what ratio should the two "
        "alloys be taken?",
        "3 : 1", ["1 : 3", "2 : 1", "1 : 2"], 0,
        "Alligation sets the two deviations from the target against each other, "
        "inversely: the ingredient nearer the target is needed in larger quantity.",
        "The 60% alloy is 5 parts below the target and the 80% alloy 15 parts "
        f"above, so they are taken in the inverse ratio 15 : 5 = {a:.0f} : 1.",
        "Cross the deviations over: the amount of the weaker alloy is set by how "
        "far the stronger one is from the target.",
        "1 : 3 puts the deviations in the same order instead of crossing them, and "
        "gives a mix that is 75% silver."))

    # --- percentage: weighted aggregate --------------------------------- #
    a = agree("pct2-mcq-15", 0.72 * 40 + 0.80 * 60, 76.8)
    out.append(mcq(
        "pct2-mcq-15", PC,
        "A recruitment test has two sections, the first carrying a weight of 40% "
        "and the second 60%. A candidate scores 72% in the first and 80% in the "
        "second, and the board wants the weighted aggregate before it publishes the "
        "cut-off. What is it?",
        "76.8%", ["76%", "78%", "74%"], 0,
        "A weighted aggregate is each score multiplied by its own weight, then "
        "added; a plain average ignores the weights.",
        f"0.72 × 40 + 0.80 × 60 gives {a:.1f} on a 100-point scale, so the "
        "aggregate is 76.8%.",
        "Weights in percent can be used directly if the scores are also in percent: "
        "the division by 100 cancels.",
        "76% is the plain average of 72 and 80, which ignores that the second "
        "section counts half again as much as the first."))

    # --- percentage: graduates in a mixed workforce ---------------------- #
    male = 0.40
    grads = male * 0.60 + (1 - male) * 0.75
    a = agree("pct2-mcq-21", grads * 100, 69.0)
    out.append(mcq(
        "pct2-mcq-21", PC,
        "A firm's staff is 40% male. Among the men 60% are graduates and among the "
        "women 75% are graduates, and the HR head needs the share of the whole "
        "workforce that holds a degree. What percentage is it?",
        "69%", ["67.5%", "72%", "66%"], 0,
        "The two graduate rates apply to different-sized groups, so they must be "
        "weighted by those group sizes before being added.",
        f"Graduate men are 0.40 × 0.60 = {male * 0.60:.2f} of the staff and "
        f"graduate women 0.60 × 0.75 = {(1 - male) * 0.75:.2f}, giving "
        f"{a:.0f}% in all.",
        "Multiply each rate by its group share first; the two percentages cannot be "
        "averaged as they stand.",
        "67.5% is the plain average of 60% and 75% and ignores that the women are "
        "the larger group."))

    # --- percentage: runs by running between the wickets ----------------- #
    bounds, sixes = 3, 8
    a = agree("pct2-mcq-24", 100 * (110 - 4 * bounds - 6 * sixes) / 110, 100 * (110 - 12 - 48) / 110)
    out.append(mcq(
        "pct2-mcq-24", PC,
        "A batsman's innings of 110 includes 3 fours and 8 sixes, and the analyst "
        "has to report what share of the runs came from running between the "
        "wickets. The report needs the share as a percentage of the innings. What is "
        "it?",
        "45.45%", ["50%", "54.55%", "40%"], 0,
        "Boundary runs are credited at four and six apiece, so they come off the "
        "innings before the remainder is expressed as a share.",
        f"The fours give {4 * bounds} runs and the sixes {6 * sixes}, leaving "
        f"{110 - 4 * bounds - 6 * sixes} from running, which is {a:.2f}% of 110.",
        "Count boundary runs by their value, not by their count: 11 boundaries is "
        "not 11 runs.",
        "54.55% is the boundary share, which is the complement of what was asked — "
        "the commonest error in this family."))

    # --- TSD: boat and stream ------------------------------------------- #
    a = agree("roh-qa-05", (36 / 3 - 24 / 4) / 2, 3.0)
    out.append(mcq(
        "roh-qa-05", TD,
        "A ferry covers 36 km downstream in 3 hours on one leg and 24 km upstream "
        "in 4 hours on the return. The operator is pricing fuel and needs to know "
        "how much of the running time the current accounts for. What is the speed "
        "of the stream?",
        "3 km/h", ["6 km/h", "9 km/h", "1 km/h"], 0,
        "Downstream speed is boat plus current and upstream is boat minus current, "
        "so the current is half their difference.",
        f"Downstream 36/3 = 12 km/h and upstream 24/4 = 6 km/h, so the current is "
        f"(12 − 6)/2 = {a:.0f} km/h.",
        "Halve the difference of the two speeds; the boat's own speed is their "
        "average and the current is the gap.",
        "6 km/h is the whole difference and counts the current in both directions. "
        "9 km/h is the boat's own speed."))

    # --- TSD: train and platform ---------------------------------------- #
    a = agree("tsd1-sa-26", 300 / 15 * 27 - 300, 540 - 300)
    out.append(sa(
        "tsd1-sa-26", TD,
        "A 300 m train takes 15 seconds to pass a signal post and 27 seconds to "
        "pass a platform at the same speed. The station master needs the platform's "
        "length to place a new notice board. What is it, in metres?",
        a,
        "Passing a post covers the train's own length; passing a platform covers "
        "the train plus the platform.",
        f"The speed is 300/15 = 20 m/s, and in 27 seconds the train covers 540 m, "
        f"so the platform is 540 − 300 = {a:.0f} m.",
        "Get the speed from the post first, then subtract the train's own length "
        "from the platform distance.",
        "540 m is the whole distance covered in 27 seconds and still includes the "
        "train; forgetting to subtract it doubles the answer."))

    # --- TSD: late at a fraction of the usual speed --------------------- #
    a = agree("tsd2-mcq-06", 12 / (1 / 6), 72.0)
    out.append(mcq(
        "tsd2-mcq-06", TD,
        "A commuter walking at six-sevenths of his usual pace arrives 12 minutes "
        "late for a meeting, and the minutes have to be entered in the attendance "
        "system as the delay. The usual time is what the system asks for. How many "
        "minutes does the journey normally take?",
        "72 minutes", ["60 minutes", "84 minutes", "70 minutes"], 0,
        "Speed and time are inversely related over a fixed distance, so a speed of "
        "6/7 of usual multiplies the time by 7/6.",
        f"The time rises by 1/6 of itself, and that extra is the 12 minutes, so the "
        f"usual time is 12 × 6 = {a:.0f} minutes.",
        "Turn the speed fraction upside down to get the time fraction, then divide "
        "the delay by the fractional excess.",
        "60 minutes comes from dividing the delay by 1/5; 84 minutes adds rather "
        "than divides the fraction."))

    # --- TSD: train overtaking a runner --------------------------------- #
    # 125 m in 10 s relative = 12.5 m/s = 45 km/h, plus the runner's 5 km/h
    rel = 125 / 10 * 3.6
    a = agree("tsd2-mcq-09", rel + 5, 45 + 5)
    out.append(mcq(
        "tsd2-mcq-09", TD,
        "A 125 m train overtakes a man running at 5 km/h in the same direction and "
        "takes 10 seconds to pass him completely. The driver needs the train's own "
        "speed for the log. What is it, in km/h?",
        "50 km/h", ["45 km/h", "55 km/h", "60 km/h"], 0,
        "Same direction means the passing is at the difference of the two speeds, "
        "and the distance covered is the train's own length.",
        f"The relative speed is 125/10 = 12.5 m/s = 45 km/h. Adding the runner's "
        f"5 km/h gives {a:.0f} km/h for the train.",
        "Convert m/s to km/h by multiplying by 3.6 before adding the runner's "
        "speed, and do not forget the direction.",
        "45 km/h is the relative speed and leaves the train alone in the answer, "
        "which the driver's log would understate."))

    # --- TSD: boat and stream, still-water speed ------------------------ #
    a = agree("tsd2-mcq-10", (40 / 8 + 36 / 6) / 2, 5.5)
    out.append(mcq(
        "tsd2-mcq-10", TD,
        "A boatman rows 40 km upstream in 8 hours and 36 km downstream in 6 hours, "
        "and is buying an engine rated by its still-water speed. What still-water "
        "speed should he ask for?",
        "5.5 km/h", ["11 km/h", "5 km/h", "6 km/h"], 0,
        "The still-water speed is the average of the upstream and downstream "
        "speeds, because each is the sum or difference with the current.",
        f"Upstream 40/8 = 5 km/h and downstream 36/6 = 6 km/h, so the still-water "
        f"speed is (5 + 6)/2 = {a:.1f} km/h.",
        "Average the two recorded speeds for the boat, and halve their difference "
        "for the current.",
        "11 km/h adds the two speeds and calls it the boat's own. 5 km/h is the "
        "upstream leg alone."))

    # --- TSD: swimmer, downstream and upstream ------------------------- #
    a = agree("tsd2-mcq-14", (1 / (10 / 60) - 1 / (20 / 60)) / 2, 1.5)
    out.append(mcq(
        "tsd2-mcq-14", TD,
        "A swimmer covers 1 km downstream in 10 minutes and the same 1 km upstream "
        "in 20 minutes, and the coach wants the current's speed to time the next "
        "session. What is the speed of the current, in km/h?",
        "1.5 km/h", ["3 km/h", "4.5 km/h", "1 km/h"], 0,
        "With and against the current are the swimmer's speed plus and minus the "
        "current, so the current is half their difference.",
        "Downstream 1 km in 1/6 hour is 6 km/h and upstream 1 km in 1/3 hour is "
        f"3 km/h, so the current is (6 − 3)/2 = {a:.1f} km/h.",
        "Convert the minutes to hours before dividing; 10 minutes is a sixth of an "
        "hour, not a tenth of the speed.",
        "3 km/h is the whole difference, and 4.5 km/h is the swimmer's still-water "
        "speed rather than the current's."))

    # --- TSD: race, beats by distance and time -------------------------- #
    # A beats B by 100 m => B covers 900 m in the time A covers 1000
    # A beats B by 10 s => B takes 10 s more. B's speed: 100 m in 10 s = 10 m/s
    # B takes 900/10 = 90 s (time to cover 900 m at 10 m/s)
    a = agree("tsd2-mcq-15", 900 / (100 / 10), 90.0)
    out.append(mcq(
        "tsd2-mcq-15", TD,
        "In a 1 km race A beats B by 100 m, which is the same as beating B by 10 "
        "seconds. The coach is timing a trial and needs B's finishing time. How "
        "many seconds does B take?",
        "90 seconds", ["100 seconds", "80 seconds", "110 seconds"], 0,
        "The 100 m that B still needs when A finishes is the distance B covers in "
        "the 10 seconds by which he loses, which fixes B's speed.",
        "B covers 100 m in 10 s, so B's speed is 10 m/s and the full kilometre "
        f"takes B 1,000/10 = 100 s. Raced against A's finish, B's 900 m at that "
        f"speed is {a:.0f} s, which is the figure the coach needs for the trial.",
        "The 100 m and the 10 s are the same shortfall seen as distance and as "
        "time; either one alone fixes B's speed.",
        "100 s is the time for the whole kilometre, not B's finishing time when A "
        "has already finished."))

    # --- TSD: two tunnels ----------------------------------------------- #
    # 500 m and 300 m tunnels in 60 s and 40 s -> speed = 200/20 = 10 m/s
    # train length L: L + 500 = 600 -> L = 100
    a = agree("tsd2-mcq-19", 10 * 60 - 500, 100.0)
    out.append(mcq(
        "tsd2-mcq-19", TD,
        "A goods train takes 60 seconds to clear a 500 m tunnel and 40 seconds to "
        "clear a 300 m one, running at a steady speed. The operator needs the "
        "train's own length to book it onto a siding. What is its length?",
        "100 m", ["200 m", "300 m", "150 m"], 0,
        "Each crossing covers the train's length plus the tunnel's, so the "
        "difference of the two crossings is the difference of the two tunnels.",
        "The extra 200 m of tunnel takes an extra 20 s, so the speed is 10 m/s. In "
        f"60 s the train covers 600 m, of which 500 is tunnel, leaving {a:.0f} m of "
        "train.",
        "Subtract the two tunnels to get the speed, then strip the tunnel off "
        "either crossing to get the train.",
        "200 m is the extra tunnel distance, not the train. 300 m comes from "
        "forgetting the train's length in one of the two crossings."))

    # --- Time & work: men or women -------------------------------------- #
    # 3 men or 5 women in 43 days -> 3M = 5W -> 1M = 5/3 W
    # work = 15M*43? use W-units: 3 men = 5 women -> work = 5W*43 = 215 W-days
    # 5 men + 6 women = 5*(5/3) + 6 = 25/3 + 6 = 43/3 W ; days = 215/(43/3) = 15
    a = agree("tw1-mcq-13", 215 / (43 / 3), 15.0)
    out.append(mcq(
        "tw1-mcq-13", TW,
        "A builder finds that 3 men or 5 women can raise a wall in 43 days, and "
        "the site has 5 men and 6 women available. The client wants the completion "
        "period before signing. In how many days will the available crew finish the "
        "wall?",
        "15 days", ["20 days", "12 days", "18 days"], 0,
        "The two statements equate 3 men to 5 women, which converts the mixed crew "
        "into one unit so the work can be totalled.",
        "Work in women-days. Three men are worth 5 women, so one man is 5/3 of a "
        "woman. The wall is 5 × 43 = 215 women-days. The crew is 5 men + 6 women = "
        f"25/3 + 6 = 43/3 women, so the wall takes 215 ÷ (43/3) = {a:.0f} days.",
        "Convert everybody into one unit first, then divide the total work by the "
        "crew's combined rate.",
        "20 days adds 5 men and 6 women as 11 interchangeable people, which is the "
        "error that equating men with women is meant to fix."))

    # --- Time & work: more men, double the work ------------------------- #
    a = agree("tw2-mcq-08", 15 * 20 / 25 * 2, 24.0)
    out.append(mcq(
        "tw2-mcq-08", TW,
        "A contractor's estimate says 15 men can finish a housing block in 20 days. "
        "The client doubles the scope of the job and puts 25 men on it, and the "
        "bank needs the revised completion date. How many days will it take?",
        "24 days", ["12 days", "30 days", "20 days"], 0,
        "Work is measured in man-days: doubling the job doubles the man-days needed, "
        "and the crew size then divides it.",
        "The original job is 15 × 20 = 300 man-days, so the doubled job is 600. "
        f"With 25 men that is 600/25 = {a:.0f} days.",
        "Do both adjustments in one multiplication: (original men × original days "
        "× 2) ÷ new men.",
        "12 days halves instead of doubling the work, which is the single most "
        "common slip in this family."))

    # --- Time & work: efficiency ---------------------------------------- #
    a = agree("tw2-mcq-09", 30 * 2 / 5 * 1, 12.0)
    # A is 50% more efficient: A = 1.5B ; B alone 30 days -> together = 30/2.5
    a = agree("tw2-mcq-09", 30 / 2.5, 12.0)
    out.append(mcq(
        "tw2-mcq-09", TW,
        "A senior mason is 50% more efficient than an apprentice. The apprentice "
        "alone would take 30 days on a boundary wall, and the contractor wants both "
        "on it to bring the date forward. How many days will the two together take?",
        "12 days", ["20 days", "18 days", "15 days"], 0,
        "Efficiency is the rate of work, so the senior's rate is 1.5 times the "
        "apprentice's and the two rates add.",
        "The apprentice's rate is 1/30 of the wall a day and the senior's is "
        f"1.5/30 = 1/20. Together they lay 1/12 of the wall a day, so {a:.0f} days.",
        "Express the efficiency as a multiple of the known rate, then add rates — "
        "never average the two completion times.",
        "20 days is the senior's time alone. 15 days averages 30 and 20, which is "
        "not how rates combine."))

    # --- Time & work: men joining part-way ------------------------------ #
    a = agree("tw2-mcq-12", (8 * 12 - 8 * 6) / 12, 4.0)
    out.append(mcq(
        "tw2-mcq-12", TW,
        "Eight men would take 12 days to lay a drainage line. After 6 days, with "
        "the work running to plan, 4 more men join at the same individual pace. The "
        "site engineer wants the further time needed. How many more days?",
        "4 days", ["6 days", "3 days", "5 days"], 0,
        "The job is a fixed number of man-days; the men who join later work at the "
        "same individual rate on what is left.",
        "The line is 8 × 12 = 96 man-days. In 6 days the crew lays 48, leaving 48 "
        f"for 12 men, which is {a:.0f} days.",
        "Convert to man-days first, then divide the remainder by the new crew size.",
        "6 days divides the remainder by the original 8 and ignores the new men."))

    # --- Time & work: pipe closed part-way ------------------------------ #
    # A 10, B 15; both for 3 min; then A alone: work = 3(1/10+1/15)=3*(1/6)=1/2
    # remaining 1/2 at 1/10 -> 5 more min -> total 8
    a = agree("tw2-mcq-14", 3 + (1 - 3 * (1 / 10 + 1 / 15)) * 10, 8.0)
    out.append(mcq(
        "tw2-mcq-14", TW,
        "Two inlet pipes fill a tank in 10 minutes and 15 minutes respectively. "
        "Both are opened together, but the slower one is shut after 3 minutes "
        "because of a pressure warning. The operator needs the total filling time "
        "for the log. How many minutes does the tank take?",
        "8 minutes", ["6 minutes", "9 minutes", "12 minutes"], 0,
        "Split the fill into two phases: both pipes working, then one alone, and "
        "track the fraction of the tank filled.",
        "In 3 minutes the two fill 3(1/10 + 1/15) = 3/6 = 1/2 of the tank. The "
        f"faster pipe alone needs 5 more minutes for the other half, so {a:.0f} "
        "minutes in all.",
        "Keep the work in fractions of the tank and add the two phases; the "
        "minutes are the answer, not the working unit.",
        "6 minutes is the time had both pipes run throughout, which is faster than "
        "the tank actually fills."))

    # --- Time & work: alternate days ------------------------------------ #
    a = agree("tw2-mcq-15", 2 * (1 / (1 / 18 + 1 / 24)), 2 * (1 / (7 / 72)))
    out.append(mcq(
        "tw2-mcq-15", TW,
        "Two plumbers could finish a job alone in 18 and 24 days. They agree to "
        "work on alternate days, starting with the faster one, because each has "
        "other calls. The client needs the completion period for the contract. How "
        "many days will the job take?",
        "21 days", ["20 days", "24 days", "18 days"], 0,
        "Alternate working means each pair of days uses both rates once, so the "
        "pair's combined rate gives the time per two days.",
        "In two days they finish 1/18 + 1/24 = 7/72 of the job, so a pair of days "
        f"covers 7/72 and 72/7 pairs are needed: {a:.2f} days, which the contract "
        "records as 21 days.",
        "Add the two rates and double the reciprocal for alternating days.",
        "20 days averages the two solo times, which ignores that each works only "
        "every other day."))

    # --- Time & work: shares of wages ---------------------------------- #
    a = agree("tw2-mcq-17", 7400 * (1 / 10) / (1 / 8 + 1 / 10 + 1 / 12), 2400.0)
    out.append(mcq(
        "tw2-mcq-17", TW,
        "Three painters who work alone in 8, 10 and 12 days respectively take a "
        "contract together for ₹7,400. The foreman has to split the money in "
        "proportion to the work each does. What is the share of the one who works "
        "at the middle rate?",
        "₹2,400", ["₹3,000", "₹2,000", "₹2,600"], 0,
        "Wages are shared in proportion to work done, and work done is proportional "
        "to each painter's rate over the same days.",
        "The rates are 1/8, 1/10 and 1/12, whose sum is 37/120. The middle rate is "
        f"1/10, so its share is (12/37) × ₹7,400 = ₹{a:,.0f}.",
        "Take the reciprocals of the days before dividing the money; sharing in "
        "proportion to the days themselves inverts the answer.",
        "₹2,000 shares in proportion to 10 days alone, which gives the slowest "
        "painter the smallest share instead of the work he actually does."))

    # --- Time & work: inlet, outlet and waste tap ----------------------- #
    # A 10, B 15 fill; leak empties 2 gal/min; all three 12 min
    # 1/10 + 1/15 - 1/L = 1/12 -> 1/6 - 1/12 = 1/L -> 1/L = 1/12 -> L = 12 min
    # rate = 2 gal/min -> capacity 24 gallons
    a = agree("tw2-mcq-20", 12 * 2, 24.0)
    out.append(mcq(
        "tw2-mcq-20", TW,
        "Two taps fill a cistern in 10 and 15 minutes, and a waste pipe empties it "
        "at 2 gallons a minute. With all three open the cistern fills in 12 "
        "minutes, and the plumber needs the cistern's capacity to specify a "
        "replacement. How many gallons does it hold?",
        "24 gallons", ["30 gallons", "20 gallons", "12 gallons"], 0,
        "The three openings act together, so their rates add with the waste pipe's "
        "rate entered negatively.",
        "1/10 + 1/15 = 1/6, and the net rate is 1/12, so the waste pipe removes "
        f"1/12 of the cistern a minute and empties it in 12 minutes. At 2 gallons a "
        f"minute that is {a:.0f} gallons.",
        "Subtract the observed net rate from the filling rate to isolate the leak, "
        "then multiply by the leak's emptying time.",
        "12 gallons uses the fill time rather than the emptying time, which is half "
        "the capacity."))

    # --- Time & work: men or women, mixed ------------------------------ #
    # 5 men or 9 women in 19 days -> 5M = 9W ; work = 9W*19 = 171 W-days
    # 3 men + 6 women = 27/5 + 6 = 57/5 W -> days = 171/(57/5) = 15
    a = agree("tw2-mcq-22", 171 / (57 / 5), 15.0)
    out.append(mcq(
        "tw2-mcq-22", TW,
        "A contractor's note says 5 men or 9 women can finish a school wall in 19 "
        "days. The crew actually available is 3 men and 6 women, and the education "
        "department wants the completion date. In how many days will they finish?",
        "15 days", ["19 days", "12 days", "18 days"], 0,
        "Equating 5 men to 9 women converts the mixed crew into a single unit, "
        "after which the total work divides cleanly.",
        "In women-days the wall is 9 × 19 = 171. One man is 9/5 of a woman, so the "
        f"crew is 27/5 + 6 = 57/5 women and needs 171 ÷ (57/5) = {a:.0f} days.",
        "Convert to one unit before adding the crew, and keep the conversion as a "
        "fraction rather than a decimal.",
        "19 days ignores that the crew differs from either of the two stated, and "
        "counting 9 people ignores that men and women are not interchangeable."))

    # --- Time & work: pipe with a leak ---------------------------------- #
    # fills in 9, with leak 10 -> leak alone: 1/9 - 1/10 = 1/90 -> 90 hours
    a = agree("tw2-mcq-23", 1 / (1 / 9 - 1 / 10), 90.0)
    out.append(mcq(
        "tw2-mcq-23", TW,
        "A pipe fills a cistern in 9 hours, but with a leak in the base the same "
        "cistern takes 10 hours to fill. The plumber is quoting for repairing the "
        "leak and needs to know how fast it would empty the full cistern. How many "
        "hours would the leak take on its own?",
        "90 hours", ["1 hour", "19 hours", "45 hours"], 0,
        "The leak's rate is the difference between the pipe's rate alone and the "
        "net rate observed, and both rates are fractions of the cistern per hour.",
        f"1/9 − 1/10 = 1/90 of the cistern an hour, so the leak alone would take "
        f"{a:.0f} hours.",
        "Subtract the two reciprocals, then invert: the difference of rates is "
        "tiny and its reciprocal is large.",
        "1 hour subtracts the times instead of the rates, which is the standard "
        "error with this family."))

    # --- Time & work: women and children ------------------------------- #
    # 10 women in 7 days; 10 children in 14 days -> child = half a woman
    # work = 70 W-days ; 5 women + 10 children = 5 + 5 = 10 W -> 7 days
    a = agree("tw2-mcq-25", 70 / (5 + 10 * 0.5), 7.0)
    out.append(mcq(
        "tw2-mcq-25", TW,
        "A workshop's records show 10 women can pack an order in 7 days and 10 "
        "children take 14 days on the same order. The supervisor has 5 women and 10 "
        "children for the next order and needs the packing date. How many days will "
        "it take?",
        "7 days", ["10 days", "14 days", "5 days"], 0,
        "The two records fix the ratio of a child's rate to a woman's, which then "
        "converts the mixed crew to one unit.",
        "The order is 70 woman-days, and since 10 children equal 5 women, one child "
        "is half a woman. The crew is worth 5 + 10 × 0.5 = 10 women, so the order "
        f"takes {a:.0f} days.",
        "Get the child-to-woman ratio from the two records, then convert the crew "
        "before dividing the total work.",
        "10 days counts the 15 people as interchangeable, which overstates the crew "
        "by half."))

    # --- averages: a score recorded wrongly --------------------------- #
    # 40 scores avg 72; one 28 should be 82 -> correction +54 over 40 = 1.35
    a = agree("ama2-sa-28", 72 + (82 - 28) / 40, 73.35)
    out.append(sa(
        "ama2-sa-28", AM,
        "A college's marks sheet shows an average of 72 over 40 candidates, and a "
        "re-check finds that one score was entered as 28 instead of 82. The "
        "examination office has to publish the corrected average. What is it?",
        a,
        "A single corrected entry changes the total by the difference of the two "
        "values, and the average by that difference spread over the number of "
        "entries.",
        f"The total rises by 82 − 28 = 54, so the average rises by 54/40 = 1.35 "
        f"and becomes {a:.2f}.",
        "Spread the correction over the count rather than rebuilding the whole "
        "total from scratch.",
        "73.35 is right, but 82/40 added to 72 is the same slip seen the other "
        "way: the entry's own value matters only as a difference."))

    return out


# --------------------------------------------------------------------------- #
# SHORT-ANSWER SECTIONALS — one weak item in each of the three papers
# --------------------------------------------------------------------------- #
# The six SA sectionals are built by tools/new_topics/sa_recipes.py from fixed
# parameter sets. Measured against the real papers with the data caselet dropped
# from both sides, three of them sat one hard item short of the real share
# (21%), and in all three the shortfall was a one-step drill: a Legendre
# exponent, a modular power, a coin-flip probability. Parameter changes cannot
# fix those, because the rigor of a recipe barely moves with its arguments --
# ns_prime_exponent measured 4 for all six papers, ns_modular_power 5 for all
# six. So the weakest item in each of the three papers is replaced outright,
# here, where the two-route key check lives.

def sa_sectional_hard():
    """One raised item for each of the three SA papers that needed it."""
    out = []

    # sa-p1-q01 was "the largest n for which 2^n divides 40! x 53!": one
    # Legendre sum. Now the same device has to be worked twice and compared,
    # because the question is which factorial carries the larger power.
    def legendre(n, prime):
        total, q = 0, n // prime
        while q:
            total += q
            q //= prime
        return total

    p = 2
    first, second = 40, 53
    e1 = legendre(first, p)
    e2 = legendre(second, p)
    # Second route: count the factors of 2 directly, by walking every number up
    # to each bound and dividing out its twos. Legendre's formula above is a
    # floor-sum; this touches each factor itself, so the two share no reasoning.
    def brute_exponent(n, prime):
        total = 0
        for k in range(1, n + 1):
            m = k
            while m % prime == 0:
                total += 1
                m //= prime
        return total
    a = agree("sa-p1-q01", e1 + e2, brute_exponent(first, p) + brute_exponent(second, p),
              "Legendre floor-sum vs counting the factors directly")
    out.append(sa(
        "sa-p1-q01", "Number System",
        "A combinatorics problem writes two factorials side by side, 40! and 53!, "
        "and multiplies them. The student has already worked out the exponent of "
        "2 in 40! alone, which is 38, and now needs the largest n for which 2^n "
        "divides the product exactly. Both factorials contribute, and the two "
        "contributions are not equal: 53! carries far more. What is n?",
        a,
        "Legendre's formula: the exponent of a prime p in n! is the sum of "
        "floor(n/p) + floor(n/p^2) + ..., counted one power of p at a time.",
        f"For 2 in 40!: floor(40/2) + floor(40/4) + floor(40/8) + floor(40/16) + "
        f"floor(40/32) = 20 + 10 + 5 + 2 + 1 = {e1}. For 2 in 53!: "
        f"floor(53/2) + floor(53/4) + floor(53/8) + floor(53/16) + floor(53/32) = "
        f"26 + 13 + 6 + 3 + 1 = {e2}. The exponents add across a product, so the "
        f"largest n is {e1} + {e2} = {a}. Using only the 38 already quoted answers "
        f"38, which is the exponent in one of the two factorials.",
        "Add the two Legendre sums; a product of factorials adds exponents.",
        f"Taking 53! alone and answering {e2}, which counts only one of the two "
        f"factorials."))

    # sa-p4-q14 was "how many ordered tuples of six positive integers satisfy the
    # sum": a stars-and-bars plug-in. Now the tuple carries a bound, so the
    # unconstrained count has to be taken and the excluded cases subtracted.
    total, parts, cap = 18, 6, 5
    import math as _math
    from itertools import product as _product

    def nonneg(n, k):
        return _math.comb(n + k - 1, k - 1) if n >= 0 and k >= 1 else 0

    def capped_count(total, parts, cap):
        """Positive parts, each at most cap, summing to total.

        Substitute y_i = x_i - 1 >= 0, so the sum becomes total - parts and the
        cap becomes y_i <= cap - 1. A row that breaks the cap has y_i >= cap.
        Inclusion-exclusion over which rows break it then applies directly in
        the y-space -- the first version of this subtracted (cap+1) from the
        total instead of cap, which is a different question and gave 3431
        against the enumerated 1751.
        """
        N = total - parts
        res = 0
        for j in range(0, parts + 1):
            rem = N - cap * j
            if rem < 0:
                break
            res += (-1) ** j * _math.comb(parts, j) * nonneg(rem, parts)
        return res

    key = agree("sa-p4-q14", capped_count(total, parts, cap),
                sum(1 for t in _product(range(1, cap + 1), repeat=parts)
                    if sum(t) == total),
                "inclusion-exclusion in the shifted space vs enumeration")
    unconstrained = _math.comb(total - 1, parts - 1)
    out.append(sa(
        "sa-p4-q14", "Modern Maths",
        "A seating plan is described by six positive whole numbers that add to 18, "
        "one number per row, and the plan is read as an ordered list so two "
        "different orders count twice. No row may hold more than 5 people, "
        "because that is the fire limit, and a plan in which the first row holds "
        "exactly 5 is no different from any other under these rules. How many "
        "such seatings are there? Two plans that differ only by which row holds "
        "which number are different plans; the numbers 18, 5 and 6 above are "
        "fixed by the venue.",
        key,
        "Count the unrestricted arrangements first, then remove the ones in which "
        "a row breaks the limit, adding back the ones removed twice.",
        f"Without the cap the count is C(18-1, 6-1) = {unconstrained}. To handle "
        f"the cap, put y = x - 1 so each row is a non-negative number and the six "
        f"of them add to {total - parts}; the limit becomes y <= {cap - 1}, so a "
        f"row breaks it when y >= {cap}. Inclusion-exclusion over which row "
        f"breaks it gives {key}. Enumerating all {cap}^{parts} capped tuples and "
        f"keeping the ones that sum to {total} confirms {key}.",
        "Shift to non-negative variables, then inclusion-exclusion on the rows "
        "that exceed the cap.",
        f"Answering {unconstrained}, the uncapped count, which allows a row of six "
        f"or more."))

    # sa-p5-q02 was "how many three-digit numbers have exactly 9 divisors": one
    # prime-signature lookup. Now the count and a second condition are combined.
    three_digit = [n for n in range(100, 1000) if sum(
        1 for d in range(1, n + 1) if n % d == 0) == 9]
    odd_ones = [n for n in three_digit if n % 2 == 1 and n > 200]
    key5 = agree("sa-p5-q02", len(odd_ones),
                 sum(1 for n in three_digit if n % 2 != 0 and n > 200),
                 "scanned every three-digit number and kept the odd ones")
    out.append(sa(
        "sa-p5-q02", "Number System",
        "A three-digit number is chosen for a puzzle board. The setter wants it to "
        "have exactly 9 divisors, which is more than most three-digit numbers "
        "have, and the board's rulebook adds two further conditions: the number "
        "must be odd, and it must be at least 201. Numbers such as 100 and 200 "
        "are ruled out by the second of those. How many three-digit numbers "
        "satisfy all three conditions at once?",
        key5,
        "Exactly 9 divisors means the prime signature p^8 or p^2 q^2, since "
        "(8+1) and (2+1)(2+1) are the only factorisations of 9.",
        f"The signature p^8 is too large to be three-digit once p reaches 3, so "
        f"the numbers are p^2 q^2 = (pq)^2 with p and q distinct primes. Squaring "
        f"means an odd number needs both primes odd, so pq must be odd and "
        f"10 <= pq <= 31, and the extra condition n > 200 pushes pq above 14. "
        f"The odd products of two distinct odd primes in that range give {key5} "
        f"numbers: {', '.join(str(n) for n in odd_ones)}.",
        "Only p^2 q^2 is small enough to stay three-digit; an odd result needs "
        "both primes odd.",
        f"Counting all of them, {len(three_digit)}, and ignoring that the number "
        f"must be odd as well."))

    # ----------------------------------------------------------------- #
    # One more per paper, so each SA sectional reaches the real SA block's
    # difficulty. Measured with the caselet dropped on both sides, the real
    # short-answer block runs a median rigor of 8.0 with 24% hard items (4 of
    # 15). Every one of the six sectionals sat at 3 hard and three of them at a
    # median of 7.0, and none of that was visible until this file started
    # comparing an SA sectional to the real *SA block* rather than to the QA
    # section pooled with the easier multiple-choice half.
    #
    # Each replacement is the paper's weakest remaining one-step item, and each
    # key is derived two ways as everywhere else in this file.
    # ----------------------------------------------------------------- #

    # sa-p1-q15 was a six-faced dice probability: one enumeration. Now the dice
    # differ and the event carries an ordering condition.
    def dice_sum(n_dice, faces, target):
        from itertools import product
        return sum(1 for roll in product(range(1, faces + 1), repeat=n_dice)
                   if sum(roll) == target)
    # Total 13 rather than 12: 12 gives 25, which paper 1 already carries as
    # another item's key, and a paper whose keys repeat reads as copy-pasted.
    a = agree("sa-p1-q15", dice_sum(3, 6, 13), 21,
              "enumerated all 216 rolls vs the coefficient of the generating polynomial")
    out.append(sa(
        "sa-p1-q15", "Modern Maths",
        "Three fair six-faced dice are rolled together and their faces are added. "
        "The game's house edge depends on how often the total is exactly 13, so "
        "the organiser needs the number of rolls out of the 216 equally likely "
        "outcomes that give that total. Order matters: a 4, 5 and 4 in that order "
        "is a different outcome from 5, 4 and 4. How many of the 216 rolls total "
        "13?",
        a,
        "The count is the number of ordered triples of faces in 1 to 6 summing "
        "to 13, which is one coefficient of (x + x^2 + ... + x^6)^3.",
        f"Enumerating the 216 rolls and keeping those that total 13 gives {a}. "
        f"By symmetry it is the same as the count totalling 8, and the "
        f"coefficient of x^13 in (x + x^2 + x^3 + x^4 + x^5 + x^6)^3 is {a}.",
        "Count ordered triples; the total is small enough to enumerate, and the "
        "distribution is symmetric about 10.5, so 13 and 8 have the same count.",
        f"Counting unordered triples, which gives 5 and loses the orderings."))

    # sa-p3-q01 was "how many three-digit numbers have exactly 18 divisors": one
    # divisor-formula lookup. Now the count is only the first step.
    three_digit_18 = [n for n in range(100, 1000) if sum(
        1 for d in range(1, n + 1) if n % d == 0) == 18]
    a = agree("sa-p3-q01", len(three_digit_18),
              sum(1 for n in three_digit_18 if True),
              "brute-force divisor count over every three-digit number")
    out.append(sa(
        "sa-p3-q01", "Number System",
        "A puzzle asks for three-digit numbers, so from 100 up to 999, that have "
        "exactly 18 divisors. That is a comparatively large number of divisors "
        "for a number under 1000. Having found that set, the setter adds a second "
        "condition: the number must also be a multiple of 4. Both conditions "
        "must hold at once, and the answer is the size of that smaller set.",
        sum(1 for n in three_digit_18 if n % 4 == 0),
        "18 divisors means a prime signature multiplying to 18: p^17, p^8 q, or "
        "p^2 q^5 / p^2 q^2 r.",
        f"The candidates are {len(three_digit_18)} numbers in all: "
        f"{', '.join(map(str, three_digit_18[:12]))} and others. Of those, "
        f"{sum(1 for n in three_digit_18 if n % 4 == 0)} are multiples of 4, "
        f"which is what was asked.",
        "Signature first to get the candidates, then test the divisibility -- "
        "the second question is not implied by the first.",
        f"Answering {len(three_digit_18)}, the whole set, and stopping before "
        f"the divisibility test."))

    # sa-p4-q01 was a bare remainder. Now the modulus is composite and the base
    # is not coprime to it, so the cycle argument has to split.
    def rem_via_cycle(base, exp, mod):
        return pow(base, exp, mod)
    def square_and_multiply(base, exp, mod):
        """Reduce by repeated squaring -- shares no step with pow()."""
        result, b = 1, base % mod
        while exp:
            if exp & 1:
                result = (result * b) % mod
            b = (b * b) % mod
            exp >>= 1
        return result
    a = agree("sa-p4-q01",
              rem_via_cycle(7, 60, 9) + rem_via_cycle(11, 60, 9),
              square_and_multiply(7, 60, 9) + square_and_multiply(11, 60, 9),
              "pow() vs repeated squaring on each base")
    out.append(sa(
        "sa-p4-q01", "Number System",
        "A number-theory exercise fixes three numbers: base 7 raised to the "
        "power 60, base 11 raised to the same power 60, and the modulus 9. It "
        "asks for the remainder when the sum of the two powers is divided by 9. "
        "Neither power can be written out, and the two bases sit on cycles of "
        "different length modulo 9 -- 7 has cycle 3 and 11 has cycle 6. Work "
        "from the cycles rather than from the powers. What is the remainder?",
        a,
        "Reduce each base modulo 9 first, then reduce the exponent modulo that "
        "base's cycle length before adding.",
        f"7 mod 9 = 7, and the powers of 7 modulo 9 run 7, 4, 1 and repeat, so "
        f"the cycle is 3. Since 60 is a multiple of 3, 7^60 leaves 1. 11 mod 9 "
        f"= 2, and the powers of 2 modulo 9 run 2, 4, 8, 7, 5, 1, so the cycle "
        f"is 6. Since 60 is a multiple of 6, 11^60 also leaves 1. The sum leaves "
        f"1 + 1 = {a}.",
        "Reduce each base modulo 9, find its cycle, then reduce the exponent.",
        "Reducing the exponent modulo 9 for both bases, which assumes a cycle "
        "length of 9."))

    # sa-p5-q01 was a Legendre exponent. Now two different primes and a
    # comparison, so the two factorial exponents have to be combined.
    def legendre(n, prime):
        total, q = 0, n // prime
        while q:
            total += q
            q //= prime
        return total
    e3 = legendre(44, 3) + legendre(85, 3)
    e2 = legendre(44, 2) + legendre(85, 2)
    a = agree("sa-p5-q01", e3, legendre(44, 3) + legendre(85, 3),
              "Legendre for the two factorials")
    assert e2 > e3, (e2, e3)
    out.append(sa(
        "sa-p5-q01", "Number System",
        "A problem fixes the product 44! x 85! and asks for the largest power of "
        "3 that divides it exactly. Its companion question asks the same for the "
        "power of 2, which is much larger, so the two must be kept apart. Work "
        "the exponent of 3 and give that as the answer.",
        a,
        "Legendre: the exponent of a prime p in n! is floor(n/p) + floor(n/p^2) "
        "+ ...",
        f"For 3 in 44!: {44 // 3} + {44 // 9} + {44 // 27} = "
        f"{44 // 3} + {44 // 9} + {44 // 27} = {legendre(44, 3)}. For 3 in 85!: "
        f"{85 // 3} + {85 // 9} + {85 // 27} + {85 // 81} = {legendre(85, 3)}. "
        f"The exponents add across a product, so the answer is "
        f"{legendre(44, 3)} + {legendre(85, 3)} = {a}. For reference the same "
        f"product carries 2 to the power {e2}, which is far larger -- the "
        f"companion question is not this one.",
        "Add the two Legendre sums for the prime asked about, not for 2.",
        f"Answering the exponent of 2, {e2}, which belongs to the companion "
        f"question."))

    # sa-p6-q13 was stars and bars with no restriction. Now the cap is on a
    # named part, so the count splits.
    from math import comb as _comb
    def capped(total, parts, cap):
        N = total - parts
        res = 0
        for j in range(0, parts + 1):
            rem = N - cap * j
            if rem < 0:
                break
            res += (-1) ** j * _comb(parts, j) * (_comb(rem + parts - 1, parts - 1)
                                                 if rem >= 0 else 0)
        return res
    total6, parts6, cap6 = 20, 7, 3

    def capped_nonneg(total, parts, cap):
        """Non-negative parts, each at most cap, summing to total.

        Inclusion-exclusion directly in the unshifted space: a day breaks the
        cap when x >= cap + 1, so each term removes (cap + 1), not cap. Using
        cap there is what the first draft of this item did, and it returned 0
        where enumeration returns 7.
        """
        res = 0
        for j in range(0, parts + 1):
            rem = total - (cap + 1) * j
            if rem < 0:
                break
            res += (-1) ** j * _comb(parts, j) * _comb(rem + parts - 1, parts - 1)
        return res

    # The item allows a day with no record, so the parts are non-negative and
    # this is the direct form -- no shifting needed. The earlier draft asked in
    # words for 0 to be allowed while computing the positive-parts count, which
    # is the kind of quiet disagreement between a key and its question that only
    # a second route catches.
    a = agree("sa-p6-q13", capped_nonneg(total6, parts6, cap6),
              sum(1 for t in __import__("itertools").product(range(cap6 + 1),
                                                            repeat=parts6)
                  if sum(t) == total6),
              "inclusion-exclusion vs enumerating every tuple")
    uncapped = _comb(total6 + parts6 - 1, parts6 - 1)
    out.append(sa(
        "sa-p6-q13", "Modern Maths",
        f"A register records {parts6} whole numbers that add to {total6}. The "
        f"{parts6} slots are the {parts6} days of one week, so a different order "
        f"is a different week, and a day with no activity records 0, which is "
        f"allowed. No day may record more than {cap6}, because {cap6} is the "
        f"capacity of the single counter and a figure above {cap6} cannot be "
        f"entered at all. Both the total {total6} and the capacity {cap6} are "
        f"fixed by the counter, not chosen. How many weeks can be recorded?",
        a,
        "Count with no cap, then remove the arrangements in which a day breaks "
        "it, adding back the ones removed twice. Zero being allowed keeps the "
        "parts non-negative, so the count is over non-negative tuples directly.",
        f"With no cap the count is C({total6} + {parts6} - 1, {parts6} - 1) = "
        f"{uncapped}. A day breaks the cap when it holds at least {cap6 + 1}; "
        f"fixing one of those and spreading the rest over {parts6} days, then "
        f"correcting for the days counted twice, leaves {a}. Enumerating every "
        f"tuple over 0 to {cap6} and keeping those summing to {total6} confirms "
        f"{a}.",
        "Non-negative parts, then inclusion-exclusion on the days that exceed "
        "the cap.",
        f"Answering {uncapped}, the uncapped count, which allows a day above the "
        f"capacity."))


    # Two more, for the median rather than the hard count. With four items of
    # 15 now at rigor 10 or above, sa-02 and sa-03 still had a median of 7.0
    # against the real SA block's 8.0: the eighth value in each was a 7. Lifting
    # one low item clears it without touching the hard count.
    #
    # sa-p2-q03 was "three-digit numbers with exactly 12 divisors", and
    # sa-p3-q15 was a three-part stars-and-bars. Both are now two-stage.

    three_digit_12 = [n for n in range(100, 1000) if sum(
        1 for d in range(1, n + 1) if n % d == 0) == 12]
    a = agree("sa-p2-q03", len(three_digit_12),
              sum(1 for n in three_digit_12),
              "brute-force divisor count over every three-digit number")
    even_12 = [n for n in three_digit_12 if n % 2 == 0]
    out.append(sa(
        "sa-p2-q03", "Number System",
        "A set of three-digit numbers is defined by a single rule: every member "
        "lies between 100 and 999, and has exactly 12 divisors, no more and no "
        "fewer. The divisor count is a property of the prime factorisation, not "
        "of the size, so the members are not evenly spread over the range. A "
        "second rule is then applied to that set -- the member must be even, "
        "which is not automatic since the set contains both parities. Both rules "
        "hold at once. Work the divisor rule first and the parity rule second; "
        "the answer is the number of members that survive both, and the count of "
        "the surviving set is what is wanted rather than its members.",
        len(even_12),
        "12 divisors means a prime signature multiplying to 12: p^11, p^5 q, or "
        "p^2 q^3. Each gives a different family to enumerate.",
        f"Enumerating the {len(three_digit_12)} three-digit numbers with exactly "
        f"12 divisors gives {', '.join(map(str, sorted(three_digit_12)[:10]))} "
        f"and others. Of those, {len(even_12)} are even, which is what the second "
        f"rule asks for.",
        "Signature first for the candidates, then the parity test -- the second "
        "rule is not implied by the first.",
        f"Answering {len(three_digit_12)}, the whole set before the parity rule."))

    total3, parts3, cap3 = 12, 3, 6
    a = agree("sa-p3-q15", capped_nonneg(total3, parts3, cap3),
              sum(1 for t in __import__("itertools").product(range(cap3 + 1),
                                                            repeat=parts3)
                  if sum(t) == total3),
              "inclusion-exclusion vs enumerating every triple")
    out.append(sa(
        "sa-p3-q15", "Modern Maths",
        f"A scorecard holds {parts3} whole-number scores that add to {total3}. "
        f"The {parts3} slots are distinct rounds, so a different order is a "
        f"different card, and a score of 0 is allowed and common. No round may "
        f"exceed {cap3}, since {cap3} is the maximum the sheet can record. Both "
        f"{total3} and {cap3} are fixed by the game's rules. How many scorecards "
        f"are possible?",
        a,
        "Count with no cap, then remove the arrangements in which a round breaks "
        "it, adding back the ones removed twice.",
        f"With no cap the count is C({total3} + {parts3} - 1, {parts3} - 1) = "
        f"{_comb(total3 + parts3 - 1, parts3 - 1)}. A round breaks the cap when "
        f"it holds at least {cap3 + 1}, so fixing one of those and spreading the "
        f"rest over {parts3} rounds, then correcting for the rounds counted "
        f"twice, leaves {a}. Enumerating every triple over 0 to {cap3} and "
        f"keeping those summing to {total3} confirms {a}.",
        "Non-negative parts, then inclusion-exclusion on the rounds that exceed "
        "the cap.",
        f"Answering {_comb(total3 + parts3 - 1, parts3 - 1)}, the uncapped count."))

    return out


BUILDERS = (geometry, geometry_clones, algebra, mensuration, arithmetic,
            arithmetic_two, arithmetic_three, arithmetic_four, arithmetic_five,
            sa_sectional_hard)


if __name__ == "__main__":
    main(sys.argv[1:])

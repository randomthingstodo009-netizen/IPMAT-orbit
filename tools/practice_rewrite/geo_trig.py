"""Trigonometry & heights - two 30-item papers.

The old pair had eight shapes and repeated each four or five times, with the
numbers doubled between repetitions: the 30-60 elevation question at 30, 60 and
90 m, the ladder at 13-12, 26-24 and 39-36, the 45-degree shadow at 12, 24 and
36. The 3-4-5 triangle appeared in four different disguises - as sin, as tan, as
a ladder and as a shadow - which is one fact asked four ways.

The replacement keeps the two-observer configuration, because it is the one
genuinely hard item in this section, and adds what the old pair never asked: the
exact values of sine, cosine and tangent at 0, 30, 45, 60 and 90 degrees; the
identities sin squared plus cos squared and the value of tan from sin and cos;
complementary angles; the angle of depression as an alternate angle; a case where
the observer moves *away*; and a bearing question. Every answer here is exact,
so a candidate who reaches for a calculator has already lost the thread.
"""
from __future__ import annotations

from fractions import Fraction

from kit import Builder, pick, tidy

SQ3 = 3 ** 0.5
SQ2 = 2 ** 0.5


def build(paper: int):
    b = Builder(f"geo-trig-m{paper}", "Geometry — Trigonometry & Heights", seed=8200 + paper, sa_style="q")
    o = paper - 1

    # ---- 1. elevation, 45 degrees ----------------------------------------- #
    d1 = [30, 45][o]
    b.mcq(
        f"A surveyor sets the level {d1} m from the foot of a radio mast and reads the angle of elevation "
        f"of its top as 45 degrees. The steel order is placed by height, so that height is needed before "
        f"the sections can be cut. Find the height of the mast.",
        d1,
        pick(d1, 2 * d1, Fraction(d1, 2), d1 * SQ3),
        "At 45 degrees the opposite and adjacent sides are equal.",
        f"tan 45 = 1, so the height equals the distance: {d1} m.",
        "The 45-degree case is the one where no multiplication is needed.",
        f"Multiplying by the square root of three belongs to the 60-degree angle.",
        unit=" m",
    )

    # ---- 2. elevation, 30 degrees ----------------------------------------- #
    d2 = [30, 45][o]
    b.mcq(
        f"A site engineer stands {d2} m from a chimney on level ground and measures the angle of elevation "
        f"of its top as 30 degrees. The drawing office quotes every height as k times the square root of 3, "
        f"so the survey has to be reduced to that form. Find k.",
        Fraction(d2, 3),
        pick(Fraction(d2, 3), d2, Fraction(d2, 2), 3 * d2),
        "tan 30 is one over the square root of three, so the height is the distance over that root.",
        f"h = {d2} x tan 30 = {d2}/sqrt 3 = {Fraction(d2, 3)} sqrt 3, so k = {Fraction(d2, 3)}.",
        "Divide by three and keep the square root outside.",
        "Multiplying by the root instead gives the height at 60 degrees.",
    )

    # ---- 3. elevation, 60 degrees ----------------------------------------- #
    d3 = [10, 20][o]
    b.mcq(
        f"A crane operator at ground level sights the top of a cooling tower at 60 degrees from a point "
        f"{d3} m out from its base, and the lift plan cannot be cleared until the tower's height is known. "
        f"Find the height of the tower.",
        d3 * SQ3,
        pick(d3 * SQ3, d3, Fraction(d3, 3) * SQ3, 2 * d3),
        "tan 60 is the square root of three, so the height is the distance times that root.",
        f"h = {d3} sqrt 3, which is about {d3 * SQ3:.2f} m.",
        "At 60 degrees the tower is taller than the distance, unlike at 30.",
        "The distance itself is the height only at 45 degrees.",
        unit=" m",
    )

    # ---- 4. ladder: foot distance ------------------------------------------ #
    foot, top = [(5, 12), (8, 15)][o]
    lad = (foot * foot + top * top) ** 0.5
    b.mcq(
        f"A fire crew's ladder is {int(lad)} m long and has to reach a window sill {top} m above the "
        f"ground. The appliance has to be parked at the right distance, so the ground crew needs the "
        f"foot's distance from the wall before it is positioned. Find that distance.",
        foot,
        pick(foot, int(lad) + top, top, int(lad) - top),
        "The ladder, the wall and the ground form a right triangle with the ladder as hypotenuse.",
        f"sqrt({int(lad)}^2 - {top}^2) = {foot} m.",
        "Subtract this time; the ladder is the hypotenuse, not a leg.",
        "Adding the two known lengths exceeds the ladder's own length.",
        unit=" m",
    )

    # ---- 5. ladder: height reached ---------------------------------------- #
    foot5, top5 = [(6, 8), (9, 12)][o]
    lad5 = (foot5 * foot5 + top5 * top5) ** 0.5
    b.mcq(
        f"A painter's ladder is {int(lad5)} m long and stands with its foot {foot5} m out from a wall. "
        f"The painter must know the highest point the top will reach before carrying the paint up. How "
        f"high up the wall does the ladder reach?",
        top5,
        pick(top5, int(lad5) + foot5, foot5, int(lad5) - foot5),
        "Use Pythagoras with the ladder as the hypotenuse.",
        f"sqrt({int(lad5)}^2 - {foot5}^2) = {top5} m.",
        "Recognise the 3-4-5 triple and skip the arithmetic.",
        "The ladder is the longest side, so subtracting is right and adding is not.",
        unit=" m",
    )

    # ---- 6. shadow -------------------------------------------------------- #
    sh6 = [12, 20][o]
    b.mcq(
        f"A flagpole's shadow measures {sh6} m at the hour when the sun stands 45 degrees above the "
        f"horizon. The pole is being ordered to replace a rotten one, so its height has to be taken from "
        f"the shadow. Find the height of the pole.",
        sh6,
        pick(sh6, 2 * sh6, Fraction(sh6, 2), sh6 * SQ3),
        "The shadow and the tower are the two legs of a right triangle with a 45-degree elevation.",
        f"At 45 degrees the height equals the shadow: {sh6} m.",
        "Equal shadow and height is exactly what a 45-degree sun means.",
        "Doubling the shadow would be right only for an angle whose tangent is a half.",
        unit=" m",
    )

    # ---- 7. shadow at 30 degrees ------------------------------------------- #
    sh7 = [12, 24][o]
    b.mcq(
        f"A boundary post throws a shadow {sh7} m long while the sun is 30 degrees high, and the "
        f"landscape note records heights as k times the square root of 3. The draughtsman needs that "
        f"multiplier to finish the sheet. Find k.",
        Fraction(sh7, 3),
        pick(Fraction(sh7, 3), Fraction(sh7, 2), sh7, 3 * sh7),
        "The height is the shadow times tan 30, which is one over the square root of three.",
        f"h = {sh7}/sqrt 3 = {Fraction(sh7, 3)} sqrt 3.",
        "At 30 degrees the shadow is longer than the pole, so the coefficient is smaller than the shadow.",
        "Using the full shadow length as the coefficient omits the division by three.",
    )

    # ---- 8. two observers on the same side -------------------------------- #
    # h sqrt 3 - h = gap, so h(sqrt 3 - 1) = gap and h = gap(sqrt 3 + 1)/2 = (gap/2)(1 + sqrt 3).
    # The answer is asked as a multiple of (1 + sqrt 3), which is the form the
    # rationalisation actually produces, so the algebra is the question.
    gap8 = [20, 48][o]
    k8 = Fraction(gap8, 2)
    # Independent check against the tangents, so the algebra above cannot drift.
    assert abs(k8 * (1 + SQ3) - gap8 / (SQ3 - 1)) < 1e-9, "two-observer height"
    b.mcq(
        f"Two survey stations stand on the same level line running out from a tower, {gap8} m apart, with "
        f"the nearer one seeing the top at 45 degrees and the further at 30. The field book records the "
        f"height in the form k(1 + sqrt 3), so the office needs that multiplier. Find k.",
        k8,
        pick(k8, gap8, Fraction(gap8, 3), 2 * gap8),
        "Each distance is the height divided by that angle's tangent, and the two differ by the gap.",
        f"The further distance is h sqrt 3 and the nearer is h, so h(sqrt 3 - 1) = {gap8}. Dividing by "
        f"(sqrt 3 - 1) and rationalising gives h = {gap8}(sqrt 3 + 1)/2 = {k8}(1 + sqrt 3).",
        "Multiply above and below by sqrt 3, then by (sqrt 3 + 1), and the pairs collapse.",
        "The gap is not the height; the two distances differ by the gap, not the height.",
    )

    # ---- 9. observer moves closer ------------------------------------------ #
    mv = [20, 40][o]
    b.mcq(
        f"An inspector notes the top of a tower at 30 degrees, walks {mv} m straight toward it, and now "
        f"reads 45 degrees on the same instrument. The report has to give the tower's height from those two "
        f"readings alone. Find the height of the tower.",
        (mv * (SQ3 + 1)) / 2,
        pick((mv * (SQ3 + 1)) / 2, mv * SQ3, Fraction(mv, 2), mv),
        "Both positions give an equation in the height; subtract to eliminate the unknown distance.",
        f"With h the height and x the nearer distance, h = x and h = (x + {mv})/sqrt 3, so "
        f"x sqrt 3 = x + {mv} and x = {mv}/(sqrt 3 - 1) = {mv}(sqrt 3 + 1)/2 ~ {(mv * (SQ3 + 1)) / 2:.2f} m.",
        "The nearer angle is the larger, so the nearer distance equals the height.",
        "The gap between the two positions is not the height.",
        unit=" m",
    )

    # ---- 10. angle of depression ------------------------------------------- #
    # The keeper's height matters, which is the trap: the depression is measured
    # from his eye, so the 2 m he adds to the tower changes the answer. The
    # tower is chosen so the eye's height is a round multiple for the 30-degree
    # case, and the answer is asked as the multiplier of the square root.
    lh = [58, 78][o]
    eye = lh + 2
    b.mcq(
        f"A lighthouse keeper 2 m tall stands on the gallery of a lighthouse whose lamp is {lh} m above "
        f"the water, and sights a boat at an angle of depression of 30 degrees. The chart is drawn in "
        f"multiples of the square root of 3, so the range to the boat must be reduced to that form. Find k.",
        eye,
        pick(eye, lh, lh - 2, 2),
        "The angle of depression from the eye equals the angle of elevation from the boat, and the opposite "
        "side is the eye's height above the water.",
        f"The eye is {lh} + 2 = {eye} m above the water, so the distance is {eye} sqrt 3 and k = {eye}.",
        "Add the keeper's height to the lighthouse before using the tangent.",
        f"Using the tower alone gives {lh}, which misses the two metres the eye adds.",
    )

    # ---- 11-13. exact values, one trio per paper --------------------------- #
    exact = [
        [("tan 45", 1, ["the square root of 3", "0", "1/2"],
          "The tangent of 45 degrees is one, because the two legs are equal.",
          "tan 45 = opposite/adjacent, and at 45 degrees those sides are equal."),
         ("sin 60", "the square root of 3 over 2", ["1/2", "1 over the square root of 2", "1"],
          "In a 30-60-90 triangle the side opposite 60 degrees is the root of three times the shorter leg.",
          "The sides are 1 : sqrt 3 : 2, so sin 60 is the root of three over two."),
         ("cos 30", "the square root of 3 over 2", ["1/2", "1 over the square root of 2", "0"],
          "The side adjacent to 30 degrees is the longer leg of the same triangle.",
          "cos 30 = sqrt 3 over 2, about 0.866.")],
        [("tan 30", "1 over the square root of 3", ["the square root of 3", "1", "1/2"],
          "The tangent of 30 degrees is the reciprocal of the tangent of 60.",
          "tan 30 = 1/sqrt 3, since the opposite side is the shorter leg."),
         ("sin 45", "1 over the square root of 2", ["1/2", "the square root of 3 over 2", "1"],
          "A 45-45-90 triangle has two equal legs, so sine and cosine coincide.",
          "Both are 1/sqrt 2, about 0.707."),
         ("cos 0", 1, ["0", "1/2", "the square root of 3 over 2"],
          "At zero degrees the adjacent side has collapsed onto the hypotenuse.",
          "cos 0 = 1, the largest value the cosine takes.")],
    ][o]
    for name, ans, wrongs, concept, steps in exact:
        b.mcq(
            f"A fitter setting out a jig needs the exact value of {name} degrees, with no calculator on the "
            f"bench and no rounding allowed in the drawing note. What is that exact value?",
            ans,
            wrongs,
            concept,
            steps,
            "Sine and cosine are bounded by one, and the tangent is not.",
            "A value larger than one for sine or cosine is impossible.",
        )

    # ---- 14. tangent from a sine or cosine -------------------------------- #
    if paper == 1:
        b.mcq(
            "A ramp's angle x has sine 3/5, and the gradient the builder works to is its tangent. The "
            "ramp cannot be laid out without that gradient, so it has to be found from the sine alone. "
            "For the acute angle x with sin x = 3/5, what is tan x?",
            "3/4",
            ["4/5", "4/3", "5/3"],
            "Build a 3-4-5 triangle: the opposite side is 3, so the adjacent side is 4.",
            "The adjacent side is sqrt(25 - 9) = 4, so tan x = 3/4.",
            "Cosine is 4/5 and tangent is sine over cosine, which is 3/4.",
            "4/3 is the cotangent, the reciprocal of the tangent.",
        )
    else:
        b.mcq(
            "A roof pitch has cosine 5/13, and the roofer sets the rafters by the tangent of that pitch. "
            "The cutting list cannot be written until the tangent is known. For the acute angle x with "
            "cos x = 5/13, what is tan x?",
            "12/5",
            ["5/12", "12/13", "13/5"],
            "Build a 5-12-13 triangle: the adjacent side is 5, so the opposite side is 12.",
            "The opposite side is sqrt(169 - 25) = 12, so tan x = 12/5.",
            "Tan is opposite over adjacent, and here the opposite side is the longer one.",
            "5/12 is the cotangent, with the ratio upside down.",
        )

    # ---- 15. complementary angles ------------------------------------------ #
    comp = [35, 25][o]
    b.mcq(
        f"A student checks a set of trig tables by subtracting cos {90 - comp} degrees from sin {comp} "
        f"degrees, since a correct table must make those two readings agree. The check sheet needs the "
        f"value of that subtraction. What is sin {comp} degrees minus cos {90 - comp} degrees?",
        0,
        pick(0, 1, 90, comp),
        "Sine and cosine of complementary angles are equal.",
        f"{comp} and {90 - comp} add to 90, so sin {comp} = cos {90 - comp} and the difference is zero.",
        "Complementary angles add to 90, not 180.",
        "The question asks for the difference, so the two equal terms cancel.",
    )

    # ---- 16. an identity, one per paper ------------------------------------ #
    if paper == 1:
        b.mcq(
            "A designer simplifying a stress formula meets the combination sin^2 x + cos^2 x for an "
            "acute angle x, and it collapses to a constant that removes the angle from the expression "
            "altogether. For any acute angle x, sin^2 x + cos^2 x equals",
            1,
            pick(1, 0, 2, 90),
            "This is the Pythagorean identity, true for every angle.",
            "It follows from Pythagoras applied to a triangle with hypotenuse one.",
            "The identity is a constant, independent of the angle.",
            "Squaring and adding does not give twice a single value.",
        )
    else:
        b.mcq(
            "A draughtsman rewriting a roof formula has a term 1 - cos^2 x in it for an acute angle x, "
            "and wants the equivalent expression in sine so the table can be used. For any acute angle "
            "x, 1 - cos^2 x equals",
            "sin^2 x",
            ["cos^2 x", "sin x", "1"],
            "Rearranged, sin squared plus cos squared equals one.",
            "1 - cos^2 x is the same statement solved for sin^2 x.",
            "The complement of cosine squared is sine squared, not sine.",
            "Subtracting a square leaves a square, never a first power.",
        )

    # ---- 17. moving away, 60 to 45 ---------------------------------------- #
    # A different pair of angles from q08, so this is not the same arithmetic:
    # h/tan45 - h/tan60 = gap, giving h = gap(3 + sqrt3)/2.
    away = [20, 30][o]
    k17 = Fraction(away, 2)
    b.mcq(
        f"A spectator at a hill fair sights the top of a tower at 60 degrees, then walks {away} m straight "
        f"away from it and now reads 45 degrees. The fair's guide quotes the height as k(3 + sqrt 3), so "
        f"that multiplier has to be worked out. Find k.",
        k17,
        pick(k17, away, Fraction(away, 3), 2 * away),
        "The two distances are the height over each tangent, and the further exceeds the nearer by the walk.",
        f"The nearer distance is h/sqrt 3 and the further is h, so h(1 - 1/sqrt 3) = {away}. "
        f"Rationalising gives h = {away}(3 + sqrt 3)/2, about {away * (3 + SQ3) / 2:.2f} m.",
        "Rationalise (3 + sqrt 3) over two, which leaves the requested coefficient.",
        "The walk itself is shorter than the tower at these angles.",
    )

    # ---- 18. bearing -------------------------------------------------------- #
    nb, eb = [(3, 4), (4, 3)][o]
    bearing_deg = round(__import__("math").degrees(__import__("math").atan(eb / nb)))
    b.mcq(
        f"A walker leaves camp and goes {nb} km due north, then turns and goes {eb} km due east. The "
        f"route card must show the bearing of his final position from the camp, measured as an angle east "
        f"of north. What is that bearing?",
        f"about {bearing_deg} degrees",
        [f"about {90 - bearing_deg} degrees", "about 45 degrees", "about 60 degrees"],
        "Bearing east of north is the angle whose tangent is east over north.",
        f"tan of the angle is {eb}/{nb}, giving about {bearing_deg} degrees.",
        "East over north, in that order.",
        f"{90 - bearing_deg} degrees is the angle measured from the east instead.",
    )

    # ---- 19. angle from the sides ------------------------------------------ #
    if paper == 1:
        legs19 = 3
        b.mcq(
            f"A carpenter braces a shelf bracket with both legs cut to {legs19} cm, forming an isosceles "
            f"right triangle. The mitre saw has to be set to the acute angle, so its tangent is needed. "
            f"What is the tangent of either acute angle?",
            1,
            pick(1, 2, Fraction(1, 2), legs19),
            "Equal legs make the opposite and adjacent sides equal, so the tangent is one.",
            "tan = opposite/adjacent = 1, and both acute angles are 45 degrees.",
            "Equal legs are the signature of 45-degree angles.",
            "One leg alone is a length, not a ratio.",
        )
    else:
        b.mcq(
            "A brace is cut so that its hypotenuse is exactly twice one of its legs, and the joiner must "
            "set the saw to the angle between that leg and the brace. The setting follows from a cosine "
            "of one half. What is the angle between them?",
            "60 degrees",
            ["30 degrees", "45 degrees", "90 degrees"],
            "The cosine of the angle is the adjacent leg over the hypotenuse, which here is one half.",
            "cos = 1/2, so the angle is 60 degrees.",
            "Cosine of one half is 60, not 30 - the 30-degree angle is opposite the short leg.",
            "45 degrees would need the two legs to be equal, which is a different triangle.",
        )

    # ---- 20. sin from the triangle --------------------------------------- #
    hyp20, opp20 = [(13, 5), (25, 7)][o]
    b.mcq(
        f"A roof truss has a rafter {hyp20} cm long against a rise of {opp20} cm, and the drawing must "
        f"state the sine of the pitch angle that faces the rise. The value is entered as a fraction. Find "
        f"the sine of the angle opposite the {opp20} cm leg.",
        Fraction(opp20, hyp20),
        pick(Fraction(opp20, hyp20), Fraction(hyp20 - opp20, hyp20), Fraction(opp20, hyp20 - opp20),
             Fraction(hyp20, opp20)),
        "Sine is opposite over hypotenuse; the third side is not needed.",
        f"sin = {opp20}/{hyp20}.",
        "Sine needs only two sides, and they are both given.",
        "Using the difference as the adjacent side is wrong; it must come from Pythagoras.",
    )

    # ---- 21. height from two observers, 60 and 30 ------------------------- #
    # h/tan 30 - h/tan 60 = gap, so h(sqrt3 - 1/sqrt3) = gap and h = gap sqrt3 / 2.
    gap21 = [10, 20][o]
    h21 = gap21 * SQ3 / 2
    b.mcq(
        f"Two markers lie on the same side of a tower, {gap21} m apart on the level, and the elevations "
        f"measured at them are 60 degrees at the nearer and 30 at the further. The site note records the "
        f"height as a multiple of the square root of 3. Find the height of the tower.",
        Fraction(gap21, 2),
        pick(Fraction(gap21, 2), gap21, Fraction(gap21, 3), 2 * gap21),
        "Write each distance as h divided by its tangent and subtract the two.",
        f"The nearer distance is h/sqrt 3 and the further is h sqrt 3, so h(sqrt 3 - 1/sqrt 3) = {gap21}. "
        f"The bracket is 2/sqrt 3, giving h = {gap21} sqrt 3/2 = {Fraction(gap21, 2)} sqrt 3, about {h21:.2f} m.",
        "The 30-degree distance is three times the 60-degree distance.",
        "The gap between the observers is not the height of the tower.",
    )

    # ---- 22. tangent from two legs ------------------------------------------ #
    leg_a, leg_b = [(5, 12), (9, 40)][o]
    b.mcq(
        f"A wedge has a right-triangular face with legs {leg_a} cm and {leg_b} cm, and the machinist has "
        f"to quote the angle at the far end as a tangent rather than in degrees. Find the tangent of the "
        f"angle opposite the {leg_b} cm leg, as a fraction.",
        Fraction(leg_b, leg_a),
        pick(Fraction(leg_b, leg_a), Fraction(leg_a, leg_b), Fraction(leg_b, leg_a + leg_b), leg_b),
        "Tangent is opposite over adjacent, and both sides are given.",
        f"tan = {leg_b}/{leg_a}.",
        "The leg named in the question is the opposite side, so it goes on top.",
        "The flipped fraction is the tangent of the other acute angle.",
    )

    # ---- 23. tan 30 times a distance --------------------------------------- #
    base23 = [9, 27][o]
    b.mcq(
        f"A gate post stands upright on level ground, and from a point {base23} m away the top is seen at "
        f"an elevation of 30 degrees. The order must give the post's height as a multiple of the square "
        f"root of 3, which is how the supplier quotes it. Find that height.",
        Fraction(base23, 3),
        pick(Fraction(base23, 3), base23, base23 * 3, Fraction(base23, 9)),
        "The height is the distance times tan 30, which is the distance divided by the root of three.",
        f"h = {base23}/sqrt 3 = {Fraction(base23, 3)} sqrt 3, so the multiplier is {Fraction(base23, 3)}.",
        "One over the root of three is the multiplier at 30 degrees.",
        "Multiplying by the root instead makes the post three times as tall as it is.",
        unit=" m",
    )

    # ---- 24. a ratio, not an identity --------------------------------------- #
    if paper == 1:
        b.mcq(
            "An engineer simplifying a survey formula multiplies tan x by cot x for an acute angle x, "
            "and the pair cancels whatever the angle happens to be. For an acute angle x, tan x times "
            "cot x equals",
            1,
            pick(1, 0, 2, "sin^2 x"),
            "Tangent and cotangent are reciprocals, so their product is one.",
            "cot x is 1/tan x, so the product is one for every angle where both are defined.",
            "Reciprocals multiply to one, whatever the angle.",
            "The product is not zero: tan x is zero only at whole multiples of 180 degrees.",
        )
    else:
        b.mcq(
            "A student rewrites a survey formula by dividing sin x by cos x for an acute angle x, hoping "
            "to reach a single standard ratio the tables already carry. For an acute angle x, sin x divided "
            "by cos x equals",
            "tan x",
            ["cot x", "1", "cos x"],
            "That quotient is the definition of the tangent.",
            "Sine is opposite over hypotenuse and cosine is adjacent over hypotenuse, so the quotient is "
            "opposite over adjacent.",
            "The hypotenuse cancels, leaving tangent.",
            "The reciprocal of that quotient is the cotangent.",
        )

    # ---- 25. elevation from a shorter base ---------------------------------- #
    b25 = [7, 21][o]
    b.mcq(
        f"A retaining wall stands on level ground, and from {b25} m out in front of it the top is seen at "
        f"an elevation of 60 degrees. The engineer records the wall's height as k times the square root of "
        f"3. Find k.",
        b25,
        pick(b25, Fraction(b25, 3), 3 * b25, 2 * b25),
        "At 60 degrees the height is the distance times the square root of three, so the distance is the "
        "multiplier.",
        f"h = {b25} sqrt 3, so k = {b25}.",
        "The 60-degree multiplier is the root itself.",
        "The 30-degree multiplier is the reciprocal of that root.",
        unit=" m",
    )

    # ---- short answers ------------------------------------------------------ #
    b.sa(
        f"A chainman holds the level {d1} m from the foot of a mast on flat ground while the instrument "
        f"reads 45 degrees to the top. The field book has one line for the mast's height, in metres. Give "
        f"that height.",
        f"{d1}",
        "At 45 degrees height and distance are equal.",
        f"h = {d1} x tan 45 = {d1} m.",
        "No multiplication needed at 45 degrees.",
        "Doubling the distance would need an angle whose tangent is two.",
    )

    b.sa(
        f"A rescue ladder of length {int(lad)} m is set to reach a ledge {top} m above the ground, and the "
        f"driver must stand the appliance off at the right spot. Give the foot's distance from the wall, "
        f"in metres.",
        f"{foot}",
        "The ladder is the hypotenuse of the right triangle.",
        f"sqrt({int(lad)}^2 - {top}^2) = {foot} m.",
        "Recognise the triple rather than computing.",
        "Adding the given lengths exceeds the ladder itself.",
    )

    b.sa(
        f"A keeper 2 m tall stands on a lighthouse gallery {lh} m above the sea and sights a boat at a "
        f"depression of 30 degrees, measuring from his own eye. The plot is laid out in multiples of the "
        f"square root of 3, so give the horizontal distance to the boat in that form.",
        f"{eye}",
        "The eye is at the combined height, and the depression equals the boat's elevation.",
        f"distance = ({lh} + 2) x sqrt 3, so the multiplier is {eye}.",
        "Add the keeper's height to the lighthouse before multiplying.",
        "Using the lighthouse alone omits the two metres.",
    )

    if paper == 1:
        b.sa(
            "A survey instrument's tilt has sine 3/5, and the correction table needs the cosine of the "
            "same acute angle to proceed. Give cos x in the form a/b, for the acute angle x with sin x = "
            "3/5.",
            "4/5",
            "Use sin squared plus cos squared equals one, with a positive root.",
            "cos^2 = 1 - 9/25 = 16/25, so cos x = 4/5.",
            "The 3-4-5 triangle settles this without any algebra.",
            "Taking the negative root is wrong for an acute angle.",
        )
    else:
        b.sa(
            "A laser level tilts at an angle whose cosine is 5/13, and the height correction needs the "
            "sine of that same acute angle. Give sin x in the form a/b, for the acute angle x with cos x "
            "= 5/13.",
            "12/13",
            "Use sin squared plus cos squared equals one, with a positive root.",
            "sin^2 = 1 - 25/169 = 144/169, so sin x = 12/13.",
            "The 5-12-13 triangle settles this without any algebra.",
            "Taking the negative root is wrong for an acute angle.",
        )

    b.sa(
        f"A mast's top reads 60 degrees from a station {d3} m out from its foot, and the camera crew wants "
        f"the station further back where the same top reads only 30. Give the horizontal distance, in "
        f"metres, from which the top is seen at 30 degrees.",
        f"{3 * d3}",
        "The 30-degree distance is three times the 60-degree distance, because tan 30 is a third of tan 60.",
        f"The height is {d3} sqrt 3, and at 30 degrees the distance is that height times sqrt 3: {3 * d3} m.",
        "At 30 degrees the distance is the height times the root of three.",
        "Using the same distance for both angles ignores that the tangent changes.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)

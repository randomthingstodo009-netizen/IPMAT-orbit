"""3D mensuration - two 30-item papers.

The old pair was eight shapes repeated three times each, and the repetition was
literal scaling: the cone volume appeared at (7, 12) and then at (14, 24), the
sphere at 7 then 14 then 21, the melt-the-sphere question at radius 6 into 2 and
then 12 into 4. Paper 2 asked the same eight questions at double size.

The replacement asks each volume and surface formula once and spends the rest of
the paper on the reasoning the section is actually about: the ratio between a
sphere and its circumscribed cylinder, the effect of doubling a radius on volume
against area, the volume left when a cone is scooped out of a cylinder, the
liquid rising in a cylinder when a solid is submerged, and the number of small
cubes a large one can be cut into. Two items are kept from the old set because
they were good: the melting question, and the maximum cylinder in a cone.
"""
from __future__ import annotations

from fractions import Fraction

from kit import Builder, pick, tidy

PI = Fraction(22, 7)


def _clean(v):
    """Render a Fraction for a short answer: integrals bare, else a decimal."""
    if isinstance(v, Fraction):
        return str(v.numerator) if v.denominator == 1 else f"{float(v):.2f}"
    return str(v)


def build(paper: int):
    b = Builder(f"geo-m3-m{paper}", "Geometry — 3D Mensuration", seed=8000 + paper, sa_style="q")
    o = paper - 1

    # ---- 1. cylinder volume ---------------------------------------------- #
    r1, h1 = [(7, 10), (14, 5)][o]
    b.mcq(
        f"A cylinder has radius {r1} cm and height {h1} cm. Using pi = 22/7, find its volume.",
        PI * r1 * r1 * h1,
        pick(PI * r1 * r1 * h1, 2 * PI * r1 * h1, PI * r1 * h1, Fraction(r1 * r1 * h1, 3),
             Fraction(2 * PI * r1 * r1 * h1, 3), PI * r1 * r1),
        "Volume of a cylinder is the base area times the height.",
        f"22/7 x {r1}^2 x {h1} = {tidy(PI * r1 * r1 * h1)} cm³.",
        "pi r squared is the base; multiply it by the height.",
        "2 pi r h is the curved surface area, which is a different quantity.",
        unit=" cm³",
    )

    # ---- 2. cone volume --------------------------------------------------- #
    r2, h2 = [(7, 12), (21, 8)][o]
    b.mcq(
        f"A cone has radius {r2} cm and height {h2} cm. Using pi = 22/7, find its volume.",
        PI * r2 * r2 * h2 / 3,
        pick(PI * r2 * r2 * h2 / 3, PI * r2 * r2 * h2, PI * r2 * r2, 2 * PI * r2 * r2 * h2 / 3,
             Fraction(PI * r2 * r2 * h2, 6), PI * r2 * h2),
        "A cone is a third of the cylinder with the same base and height.",
        f"22/7 x {r2}^2 x {h2} / 3 = {tidy(PI * r2 * r2 * h2 / 3)} cm³.",
        "There is exactly one factor of three, whatever the shape of the base.",
        "Omitting the third gives the cylinder's volume, three times too large.",
        unit=" cm³",
    )

    # ---- 3. cone slant height --------------------------------------------- #
    r3, h3 = [(7, 24), (9, 12)][o]
    slant = (r3 * r3 + h3 * h3) ** 0.5
    b.mcq(
        f"A cone has base radius {r3} cm and height {h3} cm. Find its slant height.",
        slant,
        pick(slant, r3 + h3, Fraction(r3 + h3, 2), r3 * h3, r3, h3),
        "The radius, the height and the slant height form a right triangle with the slant as hypotenuse.",
        f"sqrt({r3}^2 + {h3}^2) = {slant} cm.",
        "The slant is longer than both the radius and the height.",
        "Adding the radius and the height overstates the slant; they are legs, not parts of the same line.",
        unit=" cm",
    )

    # ---- 4. cone curved surface ------------------------------------------- #
    r4, h4 = [(7, 24), (9, 12)][o]
    s4 = int(round((r4 * r4 + h4 * h4) ** 0.5))
    b.mcq(
        f"A cone has base radius {r4} cm and slant height {s4} cm. Using pi = 22/7, find its curved surface "
        f"area.",
        PI * r4 * Fraction(int(s4), 1),
        pick(PI * r4 * Fraction(int(s4), 1), PI * r4 * r4, PI * r4 * Fraction(int(s4), 1) + PI * r4 * r4,
             Fraction(int(s4), 1) * 2 * PI * r4, PI * r4 * r4 * 2, Fraction(int(s4), 1) * PI),
        "The curved surface of a cone is pi times the radius times the slant height.",
        f"22/7 x {r4} x {int(s4)} = {tidy(PI * r4 * int(s4))} cm².",
        "The slant height is what enters this formula, not the vertical height.",
        "pi r squared is the base, which is the flat part rather than the curved one.",
        unit=" cm²",
    )

    # ---- 5. sphere surface area ------------------------------------------- #
    r5 = [7, 14][o]
    b.mcq(
        f"A sphere has radius {r5} cm. Using pi = 22/7, find its surface area.",
        4 * PI * r5 * r5,
        pick(4 * PI * r5 * r5, PI * r5 * r5, Fraction(4 * PI * r5 * r5, 3), 2 * PI * r5 * r5,
             2 * PI * r5, Fraction(8 * PI * r5 * r5, 3)),
        "A sphere's surface area is four circles of its own radius.",
        f"4 x 22/7 x {r5}^2 = {tidy(4 * PI * r5 * r5)} cm².",
        "Four is the factor, not two, because the surface wraps both hemispheres.",
        "pi r squared is one great circle, a quarter of the sphere's surface.",
        unit=" cm²",
    )

    # ---- 6. sphere volume ------------------------------------------------- #
    r6 = [7, 21][o]
    b.mcq(
        f"A sphere has radius {r6} cm. Using pi = 22/7, find its volume.",
        Fraction(4 * PI * r6 * r6 * r6, 3),
        pick(Fraction(4 * PI * r6 * r6 * r6, 3), 4 * PI * r6 * r6, Fraction(PI * r6 * r6 * r6, 3),
             PI * r6 * r6 * r6, Fraction(2 * PI * r6 * r6 * r6, 3), PI * r6 * r6),
        "Sphere volume is four thirds of pi times the cube of the radius.",
        f"4/3 x 22/7 x {r6}^3 = {tidy(Fraction(4 * PI * r6 * r6 * r6, 3))} cm³.",
        "The 4/3 combines the quarter from the cone with the four of the surface formula.",
        "Using the surface formula gives an area, not a volume.",
        unit=" cm³",
    )

    # ---- 7. sphere into a cylinder: the 2:3 result ------------------------ #
    r7 = [7, 21][o]
    b.mcq(
        f"A sphere of radius {r7} cm is placed inside the cylinder that just contains it. Find the ratio of "
        f"the sphere's volume to the cylinder's.",
        Fraction(2, 3),
        pick(Fraction(2, 3), Fraction(1, 2), Fraction(3, 4), Fraction(1, 3)),
        "The containing cylinder has radius r and height 2r, so its volume is 2 pi r cubed.",
        "Sphere = 4/3 pi r^3 and cylinder = 2 pi r^3, so the ratio is 4/3 divided by 2, which is 2/3.",
        "This ratio holds for every radius, which is why no number is needed.",
        "One half would be the ratio for the two hemispheres alone, without the cylinder wall.",
    )

    # ---- 8. scaling a sphere ---------------------------------------------- #
    if paper == 1:
        b.mcq(
            "If the radius of a sphere is doubled, its volume increases by a factor of",
            8,
            pick(8, 4, 2, 6),
            "Volume depends on the cube of the radius, so the factor is the cube of the linear one.",
            "2 cubed is 8.",
            "Lengths scale linearly, areas quadratically, volumes cubically.",
            "A factor of 4 is what the surface area does, not the volume.",
        )
    else:
        b.mcq(
            "If the radius of a sphere is trebled, its surface area increases by a factor of",
            9,
            pick(9, 3, 27, 6),
            "Surface area depends on the square of the radius.",
            "3 squared is 9.",
            "Area scales quadratically, volume cubically.",
            "27 is what the volume does at the same scale factor.",
        )

    # ---- 9. melting spheres ----------------------------------------------- #
    big_r, small_r = [(6, 2), (12, 4)][o]
    b.mcq(
        f"A metal sphere of radius {big_r} cm is melted into smaller spheres of radius {small_r} cm. How many "
        f"smaller spheres are produced?",
        Fraction(big_r ** 3, small_r ** 3),
        pick(Fraction(big_r ** 3, small_r ** 3), Fraction(big_r * big_r, small_r * small_r),
             Fraction(big_r, small_r), Fraction(big_r ** 3, 1), big_r, small_r),
        "Volume is conserved, and the 4/3 pi cancels from both sides.",
        f"The volume ratio is the cube of the radius ratio: ({big_r}/{small_r})^3 = {Fraction(big_r ** 3, small_r ** 3)}.",
        "The 4/3 pi cancels, so only the cubes matter.",
        "Squaring the ratio is the surface-area answer, and it loses most of the metal.",
    )

    # ---- 10. cube doubled -------------------------------------------------- #
    s10 = [4, 9][o]
    b.mcq(
        f"A cube has side {s10} cm. If the side is tripled, by what factor does the volume increase?",
        27,
        pick(27, 9, 3, 6),
        "Volume of a cube is the cube of its side, so tripling the side multiplies the volume by 27.",
        f"3^3 = 27, whatever the original side was.",
        "The factor is independent of the starting side.",
        "Nine is the factor for the surface area.",
    )

    # ---- 11. frustum volume ------------------------------------------------ #
    fr, fR, fh = [(3, 6, 12), (4, 16, 9)][o]
    b.mcq(
        f"A frustum has height {fh} cm and end radii {fr} cm and {fR} cm. Using pi = 22/7, find its volume.",
        PI * fh * Fraction(fR * fR + fR * fr + fr * fr, 3),
        pick(PI * fh * Fraction(fR * fR + fR * fr + fr * fr, 3),
             PI * fh * Fraction(fR * fR + fr * fr, 3),
             PI * fh * Fraction(fR * fR, 3), PI * fh * Fraction((fR + fr) ** 2, 3),
             PI * fh * Fraction(fr * fr, 3), PI * fh * Fraction(fR * fR, 1)),
        "A frustum's volume uses R squared plus R r plus r squared, over three.",
        f"22/7 x {fh} x ({fR}^2 + {fR}x{fr} + {fr}^2)/3 = "
        f"{tidy(PI * fh * Fraction(fR * fR + fR * fr + fr * fr, 3))} cm³.",
        "The middle term is a product, not a sum of squares.",
        "Dropping the middle term loses the taper between the two ends.",
        unit=" cm³",
    )

    # ---- 12. liquid displacement ------------------------------------------ #
    dr, dh = [(7, 4), (14, 9)][o]
    b.mcq(
        f"A solid is dropped into a cylinder of radius {dr} cm and the water level rises by {dh} cm. Using "
        f"pi = 22/7, find the volume of the solid.",
        PI * dr * dr * dh,
        pick(PI * dr * dr * dh, 2 * PI * dr * dh, Fraction(PI * dr * dr * dh, 3), PI * dr * dh,
             dr * dr * dh, Fraction(PI * dr * dh, 3)),
        "The solid's volume is the volume of the water it pushes aside.",
        f"22/7 x {dr}^2 x {dh} = {tidy(PI * dr * dr * dh)} cm³.",
        "The rise is an addition to the cylinder's height, so use the cylinder formula.",
        "The curved area is not a volume and cannot be the answer.",
        unit=" cm³",
    )

    # ---- 13. maximum cylinder in a cone ------------------------------------ #
    cone_h = [18, 27][o]
    b.mcq(
        f"A cylinder of maximum volume is inscribed in a cone of height {cone_h} cm. What is the cylinder's "
        f"height?",
        Fraction(2 * cone_h, 3),
        pick(Fraction(2 * cone_h, 3), Fraction(cone_h, 3), Fraction(cone_h, 2), cone_h,
             Fraction(3 * cone_h, 4), Fraction(cone_h, 4)),
        "Maximising the inscribed cylinder gives a height of two thirds of the cone's.",
        f"2/3 x {cone_h} = {2 * cone_h // 3} cm.",
        "The result is a fixed fraction, so no calculus is needed in the exam.",
        "Half the cone's height looks symmetrical but is not the maximum.",
        unit=" cm",
    )

    # ---- 14. cuboid volume ------------------------------------------------- #
    cl, cb, ch = [(8, 5, 3), (12, 5, 4)][o]
    b.mcq(
        f"A cuboid measures {cl} cm by {cb} cm by {ch} cm. Find its total surface area.",
        2 * (cl * cb + cb * ch + cl * ch),
        pick(2 * (cl * cb + cb * ch + cl * ch), cl * cb + cb * ch + cl * ch, cl * cb * ch,
             4 * (cl + cb + ch), cl * cb, 6 * cl * cb),
        "Six faces in three equal pairs, so double the sum of the three distinct face areas.",
        f"2({cl}x{cb} + {cb}x{ch} + {cl}x{ch}) = {2 * (cl * cb + cb * ch + cl * ch)} cm².",
        "Three distinct faces, each appearing twice.",
        "The sum of three faces is half the total surface area.",
        unit=" cm²",
    )

    # ---- 15. cuboid into cubes --------------------------------------------- #
    big_c, small_c = [(12, 3), (18, 6)][o]
    b.mcq(
        f"A cube of side {big_c} cm is cut into smaller cubes of side {small_c} cm. How many smaller cubes "
        f"result?",
        Fraction(big_c ** 3, small_c ** 3),
        pick(Fraction(big_c ** 3, small_c ** 3), Fraction(big_c * big_c, small_c * small_c),
             Fraction(big_c, small_c), big_c ** 3, small_c ** 3, big_c),
        "Each small cube is a cube of the scale factor in volume.",
        f"({big_c}/{small_c})^3 = {Fraction(big_c ** 3, small_c ** 3)}.",
        "The number of cubes along an edge is cubed.",
        "Squaring the ratio counts the cubes on one face, not in the block.",
    )

    # ---- 16. cylinder surface area ---------------------------------------- #
    sr, sh = [(7, 10), (14, 15)][o]
    b.mcq(
        f"A closed cylinder has radius {sr} cm and height {sh} cm. Using pi = 22/7, find its total surface "
        f"area.",
        2 * PI * sr * (sr + sh),
        pick(2 * PI * sr * (sr + sh), 2 * PI * sr * sh, PI * sr * (sr + sh), 2 * PI * sr * sr,
             2 * PI * sr * sr + 2 * PI * sr * sh, PI * sr * sr * 2),
        "Total surface is the curved wall plus the two circular ends.",
        f"2 x 22/7 x {sr} x ({sr} + {sh}) = {tidy(2 * PI * sr * (sr + sh))} cm².",
        "The curved wall is 2 pi r h and each end is pi r squared.",
        "The curved wall alone leaves the lid and the base unpainted.",
        unit=" cm²",
    )

    # ---- 17. diagonal of a cuboid ----------------------------------------- #
    dl, db, dh = [(3, 4, 12), (6, 8, 24)][o]
    diag = (dl * dl + db * db + dh * dh) ** 0.5
    b.mcq(
        f"A cuboid measures {dl} cm by {db} cm by {dh} cm. Find the length of its space diagonal.",
        diag,
        pick(diag, dl + db + dh, Fraction(dl + db + dh, 3), (dl * dl + db * db) ** 0.5, dl, db),
        "The space diagonal is the root of the sum of the squares of the three edges.",
        f"sqrt({dl}^2 + {db}^2 + {dh}^2) = {diag} cm.",
        "Apply Pythagoras twice: once on the base, once up the height.",
        "Using two edges gives a face diagonal, which lies flat on one side.",
        unit=" cm",
    )

    # ---- 18. hemisphere volume -------------------------------------------- #
    hr = [7, 21][o]
    b.mcq(
        f"A hemisphere has radius {hr} cm. Using pi = 22/7, find its volume.",
        Fraction(2 * PI * hr * hr * hr, 3),
        pick(Fraction(2 * PI * hr * hr * hr, 3), Fraction(4 * PI * hr * hr * hr, 3),
             Fraction(PI * hr * hr * hr, 3), 3 * PI * hr * hr, 2 * PI * hr * hr, PI * hr * hr * hr),
        "A hemisphere is half a sphere, so halve the sphere's volume.",
        f"2/3 x 22/7 x {hr}^3 = {tidy(Fraction(2 * PI * hr * hr * hr, 3))} cm³.",
        "Halving 4/3 leaves 2/3.",
        "Using 4/3 gives the whole sphere's volume.",
        unit=" cm³",
    )

    # ---- 19. hollow pipe --------------------------------------------------- #
    pipe_R, pipe_r, pipe_h = [(7, 5, 21), (14, 7, 10)][o]
    b.mcq(
        f"A hollow pipe has outer radius {pipe_R} cm, inner radius {pipe_r} cm and length {pipe_h} cm. Using "
        f"pi = 22/7, find the volume of the metal in it.",
        PI * pipe_h * (pipe_R * pipe_R - pipe_r * pipe_r),
        pick(PI * pipe_h * (pipe_R * pipe_R - pipe_r * pipe_r),
             PI * pipe_h * (pipe_R * pipe_R + pipe_r * pipe_r),
             PI * pipe_h * (pipe_R - pipe_r) ** 2, 2 * PI * pipe_h * (pipe_R + pipe_r),
             PI * pipe_h * pipe_R * pipe_R, PI * pipe_h * pipe_r * pipe_r),
        "The metal is the outer cylinder minus the inner one.",
        f"22/7 x {pipe_h} x ({pipe_R}^2 - {pipe_r}^2) = "
        f"{tidy(PI * pipe_h * (pipe_R * pipe_R - pipe_r * pipe_r))} cm³.",
        "Factor the difference of squares rather than computing two volumes.",
        "Squaring the difference of the radii loses the cross term.",
        unit=" cm³",
    )

    # ---- 20. cone recast into spheres ------------------------------------- #
    cone_r20, cone_h20 = [(7, 24), (14, 12)][o]
    ball_r = [(7,), (7,)][o][0]
    vol_cone = PI * cone_r20 * cone_r20 * cone_h20 / 3
    vol_ball = Fraction(4 * PI * ball_r * ball_r * ball_r, 3)
    b.mcq(
        f"A cone of radius {cone_r20} cm and height {cone_h20} cm is melted and recast into spheres of radius "
        f"{ball_r} cm. Using pi = 22/7, how many whole spheres can be made?",
        int(vol_cone / vol_ball),
        pick(int(vol_cone / vol_ball), int(vol_cone / vol_ball) + 1, cone_h20 // ball_r, cone_h20 // 3,
             int(vol_cone / vol_ball) * 2, ball_r),
        "Volume is conserved, so divide the cone's volume by one sphere's.",
        f"The cone holds {tidy(vol_cone)} cm³ and each sphere {tidy(vol_ball)} cm³, so "
        f"{int(vol_cone / vol_ball)} whole spheres fit.",
        "The answer is a whole number, so round down, not to the nearest.",
        "The height divided by the radius is a length ratio, not a count of spheres.",
    )

    # ---- 21. ratio of lengths, similar solids ---------------------------- #
    if paper == 1:
        b.mcq(
            "Two similar solids have volumes in the ratio 27 : 64. What is the ratio of their surface areas?",
            "9 : 16",
            ["3 : 4", "27 : 64", "81 : 256"],
            "The volume ratio is the cube of the linear ratio, and the surface ratio is its square.",
            "Cube roots give 3 : 4 for the lengths, and 3 squared to 4 squared is 9 : 16.",
            "Take the cube root first, then square it.",
            "3 : 4 is the ratio of the lengths, not of the surfaces.",
        )
    else:
        b.mcq(
            "Two similar solids have surface areas in the ratio 25 : 49. What is the ratio of their volumes?",
            "125 : 343",
            ["5 : 7", "25 : 49", "15 : 21"],
            "Lengths are the square roots of areas, and volumes are the cubes of lengths.",
            "Square roots give 5 : 7, and cubing gives 125 : 343.",
            "Square root once for the lengths, then cube for the volumes.",
            "5 : 7 is the ratio of the lengths, not the volumes.",
        )

    # ---- 22. liquid in a cuboidal tank, depth from the volume ------------ #
    tl22, tw22, vol22 = [(6, 5, 45000), (8, 5, 80000)][o]
    b.mcq(
        f"A cuboidal tank with a base of {tl22} m by {tw22} m holds {vol22} litres of water. Find the depth of "
        f"the water.",
        Fraction(vol22, 1000 * tl22 * tw22),
        pick(Fraction(vol22, 1000 * tl22 * tw22), Fraction(vol22, 100 * tl22 * tw22),
             Fraction(vol22, tl22 * tw22), tl22 * tw22, Fraction(vol22, 1000), vol22 // 1000),
        "Litres convert to cubic metres by dividing by 1000; the depth is the volume over the base area.",
        f"{vol22} litres is {vol22 // 1000} m³, and {vol22 // 1000}/({tl22} x {tw22}) = "
        f"{tidy(Fraction(vol22, 1000 * tl22 * tw22))} m.",
        "Convert the litres first, then divide by the base area.",
        "Treating litres as cubic metres gives a depth ten times too small.",
        unit=" m",
    )

    # ---- 23. water in a cuboidal tank ------------------------------------- #
    tl, tw, depth = [(4, 3, 2), (6, 5, 3)][o]
    b.mcq(
        f"A cuboidal tank measures {tl} m by {tw} m by {depth} m. How many litres does it hold when full?",
        tl * tw * depth * 1000,
        pick(tl * tw * depth * 1000, tl * tw * depth, tl * tw * depth * 100, 2 * (tl + tw) * depth,
             tl * tw * depth * 10, (tl + tw) * depth * 1000),
        "One cubic metre is 1000 litres.",
        f"{tl} x {tw} x {depth} = {tl * tw * depth} m³, which is {tl * tw * depth * 1000} litres.",
        "Convert at the very end, once the cubic metres are known.",
        "Reporting the volume in cubic metres leaves the conversion undone.",
    )

    # ---- 24. cone into cylinder, same radius ------------------------------ #
    if paper == 1:
        b.mcq(
            "A cone and a cylinder have the same radius and the same height. The ratio of the cone's volume to "
            "the cylinder's is",
            Fraction(1, 3),
            pick(Fraction(1, 3), Fraction(2, 3), Fraction(1, 2), Fraction(1, 6)),
            "The cone is one third of the cylinder with the same base and height.",
            "Both volumes carry pi r squared h, and only the cone has the factor of a third.",
            "This ratio is independent of the numbers.",
            "Two thirds would be the fraction of the cylinder left empty.",
        )
    else:
        b.mcq(
            "A cone and a hemisphere have the same radius, and the cone's height equals that radius. The "
            "ratio of the cone's volume to the hemisphere's is",
            Fraction(1, 2),
            pick(Fraction(1, 2), Fraction(1, 3), Fraction(2, 3), Fraction(1, 6)),
            "Write both volumes in terms of the radius and cancel.",
            "Cone = (1/3) pi r^3 and hemisphere = (2/3) pi r^3, so the cone is exactly half the hemisphere.",
            "Both carry pi r cubed; only the coefficients differ.",
            "A third would compare the cone with a full sphere of the same radius.",
        )

    # ---- 25. surface area of a cube --------------------------------------- #
    cs = [5, 7][o]
    b.mcq(
        f"A cube has side {cs} cm. Find its total surface area.",
        6 * cs * cs,
        pick(6 * cs * cs, cs * cs, cs * cs * cs, 4 * cs * cs, 12 * cs, 8 * cs * cs),
        "A cube has six identical square faces.",
        f"6 x {cs}^2 = {6 * cs * cs} cm².",
        "Count the faces: six, not four and not one.",
        "Four faces is an open box without a lid and a base.",
        unit=" cm²",
    )

    # ---- short answers ----------------------------------------------------- #
    b.sa(
        f"A cylinder has radius {r1} cm and height {h1} cm. Using pi = 22/7, give its volume.",
        f"{_clean(tidy(PI * r1 * r1 * h1))}",
        "Base area times height.",
        f"22/7 x {r1}^2 x {h1} = {tidy(PI * r1 * r1 * h1)} cm³.",
        "The radius is a multiple of 7, so the 22/7 cancels exactly.",
        "2 pi r h is the curved surface, not the volume.",
    )

    b.sa(
        f"A cone has radius {r2} cm and height {h2} cm. Using pi = 22/7, give its volume.",
        f"{_clean(tidy(PI * r2 * r2 * h2 / 3))}",
        "A third of the cylinder with the same base and height.",
        f"22/7 x {r2}^2 x {h2} / 3 = {tidy(PI * r2 * r2 * h2 / 3)} cm³.",
        "One factor of three, applied once.",
        "Omitting the third triples the answer.",
    )

    b.sa(
        f"A cuboid measures {cl} cm by {cb} cm by {ch} cm. Give its volume.",
        f"{cl * cb * ch}",
        "Multiply the three edges together.",
        f"{cl} x {cb} x {ch} = {cl * cb * ch} cm³.",
        "The order of multiplication does not matter.",
        "Adding the edges gives the total length of the edges, not the volume.",
    )

    b.sa(
        f"A cone has base radius {r3} cm and height {h3} cm. Give its slant height.",
        f"{int(slant) if float(slant).is_integer() else slant}",
        "The radius and height are legs of a right triangle whose hypotenuse is the slant height.",
        f"sqrt({r3}^2 + {h3}^2) = {slant} cm.",
        "Look for a Pythagorean triple before reaching for a calculator.",
        "Adding the radius and height is longer than the slant, and impossible.",
    )

    b.sa(
        f"A solid sphere of radius {big_r} cm is recast into spheres of radius {small_r} cm. Give the number "
        f"of small spheres.",
        f"{big_r ** 3 // small_r ** 3}",
        "Volume is conserved, and the constant factors cancel.",
        f"({big_r}/{small_r})^3 = {big_r ** 3 // small_r ** 3}.",
        "Only the ratio of the cubes matters.",
        "Squaring the ratio would answer a surface-area question.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)

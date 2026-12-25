"""Polygon Angles v2: slicing polygons, interior sum 180(n - 2), exterior
turns summing to 360°, regular polygons, existence tests, algebra and
fitting polygons together (stages 1-18), then harder diagrams (stage 19).

Role: generate · Part of: questionbank/angles · Pure

Built to docs/ANGLES_POLYGONS.txt. Uses exact Fraction arithmetic for
exterior/interior angles and linear_model for algebraic stages.
"""

from fractions import Fraction
import math

from . import angles_polygons_plan as plan
from . import angles_foundations as af
from . import geometry_constructions as geo
from . import ladder_kit
from .geometry_figure import figure


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION
SAME_STAGES = (1,)        # stage 19 was added after them

need = af.need
deg = af.deg
check_linear = af.check_linear


POLY_NAMES = {
    3: "triangle",
    4: "quadrilateral",
    5: "pentagon",
    6: "hexagon",
    7: "heptagon",
    8: "octagon",
    9: "nonagon",
    10: "decagon",
    12: "dodecagon",
}


def poly_name(n):
    return POLY_NAMES.get(n, "%d-sided polygon" % n)


def fmt_angle(val):
    """Format an exact Fraction or int angle with degree symbol."""
    f = Fraction(val)
    if f.denominator == 1:
        return "%d°" % f.numerator
    # Clean decimal for halves/quarters (e.g., 22.5°, 157.5°)
    dec = float(f)
    if (f * 2).denominator == 1:
        return "%.1f°" % dec
    return "%g°" % dec


def question(code, prompt, result, steps=(), figure=None, worked=None):
    lines = list(prompt)
    item = {
        "form": plan.form_id("angles." + code),
        "expression": lines[0],
        "prompt": lines,
        "result": str(result),
        "steps": list(steps),
    }
    if figure is not None:
        item["figure"] = figure
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def fan_fig(sides, show_diagonals=True, show_origin=True, numbered=True):
    return {
        "kind": "polygon_fan",
        "sides": sides,
        "show_diagonals": show_diagonals,
        "show_origin": show_origin,
        "numbered": numbered,
    }


def ext_fig(sides, mode="single", ext_label=None, int_label=None):
    fig = {
        "kind": "polygon_exterior",
        "sides": sides,
        "mode": mode,
    }
    if ext_label is not None:
        fig["ext_label"] = ext_label
    if int_label is not None:
        fig["int_label"] = int_label
    return fig


def fit_fig(polygons, gap_label=None):
    fig = {
        "kind": "polygon_fit",
        "polygons": list(polygons),
    }
    if gap_label is not None:
        fig["gap_label"] = gap_label
    return fig


# ---- Section 01: Slicing (Stages 1-4) ---------------------------------

def s01_counting_triangles(rng):
    # Progressive support withdrawal: Q1-Q2 diagonals, Q3 origin dot, Q4 plain
    ns = (4, 5, 6, 7) if rng is None else (4, 5, 6, rng.choice((7, 8)))
    return [
        question("poly_slice",
                 ["How many triangles are formed when you draw all diagonals "
                  "from one vertex of a %s?" % poly_name(ns[0])],
                 "%d triangles." % (ns[0] - 2),
                 ["%d − 2 = %d triangles." % (ns[0], ns[0] - 2)],
                 fan_fig(ns[0], show_diagonals=True, show_origin=True,
                         numbered=True)),
        question("poly_slice",
                 ["How many triangles are formed from one vertex of a %s?"
                  % poly_name(ns[1])],
                 "%d triangles." % (ns[1] - 2),
                 ["%d − 2 = %d triangles." % (ns[1], ns[1] - 2)],
                 fan_fig(ns[1], show_diagonals=True, show_origin=True,
                         numbered=True)),
        question("poly_slice",
                 ["How many triangles are formed from the marked vertex of "
                  "this %s?" % poly_name(ns[2])],
                 "%d triangles." % (ns[2] - 2),
                 ["Draw diagonals from the marked vertex: %d − 2 = %d."
                  % (ns[2], ns[2] - 2)],
                 fan_fig(ns[2], show_diagonals=False, show_origin=True,
                         numbered=False)),
        question("poly_slice",
                 ["How many triangles are formed from one vertex of a %s?"
                  % poly_name(ns[3])],
                 "%d triangles." % (ns[3] - 2),
                 ["%d − 2 = %d triangles." % (ns[3], ns[3] - 2)],
                 fan_fig(ns[3], show_diagonals=False, show_origin=False,
                         numbered=False)),
    ]


def s02_interior_sum(rng):
    ns = (4, 5, 6, 8) if rng is None else (4, 5, rng.choice((6, 7)),
                                           rng.choice((8, 9, 10)))
    rows = []
    for n in ns:
        tris = n - 2
        total = tris * 180
        rows.append(question(
            "poly_sum",
            ["Find the sum of the interior angles of a %s." % poly_name(n)],
            deg(total),
            ["%d triangles × 180° = %d°" % (tris, total)],
            fan_fig(n, show_diagonals=(n <= 5), show_origin=True,
                    numbered=False),
        ))
    return rows


def s03_generalising(rng):
    if rng is None:
        n1, n2 = 9, 12
    else:
        n1 = rng.choice((7, 8, 9, 10))
        n2 = rng.choice((11, 12, 14, 15))
    return [
        question("poly_formula",
                 ["How many triangles are formed from one vertex of a %s "
                  "(%d sides)?" % (poly_name(n1), n1)],
                 "%d triangles." % (n1 - 2),
                 ["%d − 2 = %d." % (n1, n1 - 2)]),
        question("poly_formula",
                 ["How many triangles are formed from one vertex of a "
                  "%d-sided polygon?" % n2],
                 "%d triangles." % (n2 - 2),
                 ["%d − 2 = %d." % (n2, n2 - 2)]),
        question("poly_reason",
                 ["Explain why an n-sided convex polygon splits into n − 2 "
                  "triangles from one vertex."],
                 "From one vertex you can draw n − 3 diagonals (skipping "
                 "itself and its two neighbours), dividing the polygon into "
                 "n − 2 triangles.",
                 ["Each diagonal adds one triangle: 1 + (n − 3) = n − 2."]),
        question("poly_formula",
                 ["Write a formula for the sum of the interior angles of an "
                  "n-sided polygon."],
                 "180(n − 2)°",
                 ["(n − 2) triangles × 180° = 180(n − 2)°."]),
    ]


def s04_irregular(rng):
    if rng is None:
        p1 = (100, 110, 120, 90)
        q2 = (72, 115, 98)
        h3_sum = 590
        n4 = 5
    else:
        a, b, c, d = (rng.randrange(85, 130, 5), rng.randrange(90, 130, 5),
                      rng.randrange(95, 135, 5), rng.randrange(80, 125, 5))
        need(60 <= 540 - (a + b + c + d) <= 150)
        p1 = (a, b, c, d)
        qa, qb, qc = (rng.randint(65, 105), rng.randint(75, 120),
                      rng.randint(80, 115))
        need(55 <= 360 - (qa + qb + qc) <= 135)
        q2 = (qa, qb, qc)
        h3_sum = rng.randrange(560, 645, 5)
        n4 = rng.choice((5, 6))
    x1 = 540 - sum(p1)
    x2 = 360 - sum(q2)
    x3 = 720 - h3_sum
    avg4 = 180 * (n4 - 2) // n4
    return [
        question("poly_irregular",
                 ["A pentagon has interior angles %d°, %d°, %d°, %d° and x."
                  % p1, "Find x."],
                 deg(x1),
                 ["Pentagon sum = 540°; 540° − %d° = %d°." % (sum(p1), x1)]),
        question("poly_irregular",
                 ["A quadrilateral has interior angles %d°, %d°, %d° and x."
                  % q2, "Find x."],
                 deg(x2),
                 ["Quadrilateral sum = 360°; 360° − %d° = %d°."
                  % (sum(q2), x2)]),
        question("poly_irregular",
                 ["Five interior angles of a hexagon total %d°." % h3_sum,
                  "Find the sixth interior angle."],
                 deg(x3),
                 ["Hexagon sum = 720°; 720° − %d° = %d°." % (h3_sum, x3)]),
        question("poly_reason",
                 ["An irregular %s has interior angle sum %d°."
                  % (poly_name(n4), 180 * (n4 - 2)),
                  "Must each angle be %d°?" % avg4],
                 "No — the sum is fixed at %d°, but individual angles only "
                 "equal %d° if all angles are equal."
                 % (180 * (n4 - 2), avg4),
                 ["An irregular polygon can have unequal angles with the "
                  "same total."]),
    ]


# ---- Section 02: Turning around a polygon (Stages 5-7) ----------------

def s05_what_is_exterior(rng):
    if rng is None:
        i2, i3, e4 = 120, 145, 24
    else:
        # Match the regular polygon shown to its true interior angle.
        i2 = rng.choice((90, 108, 120, 135, 140, 144))
        i3 = rng.randrange(125, 160, 5)
        e4 = rng.randrange(18, 65, 2)
    return [
        question("poly_ext_pair",
                 ["One side of a triangle is extended straight on.",
                  "How is the exterior angle related to the adjacent interior "
                  "angle?"],
                 "They lie on a straight line and sum to 180°.",
                 ["Interior + exterior = 180°."],
                 ext_fig(3, mode="single", ext_label="e", int_label="i")),
        question("poly_ext_pair",
                 ["A polygon has an interior angle of %d°. Find the adjacent "
                  "exterior angle." % i2],
                 deg(180 - i2),
                 ["180° − %d° = %d°." % (i2, 180 - i2)],
                 ext_fig(360 // (180 - i2), mode="single",
                         ext_label="x", int_label=deg(i2))),
        question("poly_ext_pair",
                 ["A polygon has an interior angle of %d°. Find the adjacent "
                  "exterior angle." % i3],
                 deg(180 - i3),
                 ["180° − %d° = %d°." % (i3, 180 - i3)]),
        question("poly_ext_pair",
                 ["A polygon has an exterior angle of %d°. Find the adjacent "
                  "interior angle." % e4],
                 deg(180 - e4),
                 ["180° − %d° = %d°." % (e4, 180 - e4)]),
    ]


def s06_walking(rng):
    return [
        question("poly_walk",
                 ["Walk once around the outside of a square, turning at each "
                  "corner.", "Through what angle do you turn at one corner?"],
                 "90°",
                 ["Each exterior turn of a square is 90°."],
                 ext_fig(4, mode="walk")),
        question("poly_walk",
                 ["Add all four exterior turns around the square."],
                 "360°",
                 ["4 × 90° = 360° (one complete turn)."]),
        question("poly_walk",
                 ["Walk once around an equilateral triangle.",
                  "State each exterior turn and the total turn."],
                 "Three turns of 120°, totalling 360°.",
                 ["Interior 60° gives exterior 180° − 60° = 120°; "
                  "3 × 120° = 360°."],
                 ext_fig(3, mode="walk")),
        question("poly_reason",
                 ["Explain why walking once around any irregular convex "
                  "polygon also produces a total turn of 360°."],
                 "You finish facing the exact same direction you started, "
                 "having made one complete revolution of 360°.",
                 ["One full turn is 360° regardless of the number of sides."],
                 dict(ext_fig(6, mode="walk"),
                      interior_angles=[105, 135, 110, 125, 115, 130])),
    ]


def s07_irregular_ext(rng):
    if rng is None:
        e1 = (75, 85, 110)
        e2 = (50, 60, 70, 80)
        h3_sum = 302
    else:
        a, b, c = (rng.randrange(65, 110, 5), rng.randrange(70, 115, 5),
                   rng.randrange(75, 120, 5))
        need(55 <= 360 - (a + b + c) <= 130)
        e1 = (a, b, c)
        p, q, r, s = (rng.randrange(45, 75, 5), rng.randrange(50, 80, 5),
                      rng.randrange(55, 85, 5), rng.randrange(60, 90, 5))
        need(45 <= 360 - (p + q + r + s) <= 125)
        e2 = (p, q, r, s)
        h3_sum = rng.randint(275, 325)
    x1 = 360 - sum(e1)
    x2 = 360 - sum(e2)
    x3 = 360 - h3_sum
    return [
        question("poly_ext_sum",
                 ["A quadrilateral has exterior angles %d°, %d°, %d° and x."
                  % e1, "Find x."],
                 deg(x1),
                 ["360° − %d° = %d°." % (sum(e1), x1)]),
        question("poly_ext_sum",
                 ["A pentagon has exterior angles %d°, %d°, %d°, %d° and x."
                  % e2, "Find x."],
                 deg(x2),
                 ["360° − %d° = %d°." % (sum(e2), x2)]),
        question("poly_ext_sum",
                 ["Five exterior angles of a hexagon total %d°." % h3_sum,
                  "Find the sixth exterior angle."],
                 deg(x3),
                 ["360° − %d° = %d°." % (h3_sum, x3)]),
        question("poly_reason",
                 ["A student divides 360° by 5 to find an exterior angle of "
                  "an irregular pentagon.",
                  "Explain why this does not give an individual exterior "
                  "angle."],
                 "Dividing by 5 assumes all five exterior angles are equal, "
                 "which is only true for a regular (or equiangular) pentagon.",
                 ["360° ÷ 5 = 72° is the mean, not necessarily any actual "
                  "angle."]),
    ]


# ---- Section 03: The exterior angle as a tool (Stages 8-12) -----------

def s08_sharing_turn(rng):
    ns = (3, 4, 5, 6) if rng is None else (3, 4, 5, rng.choice((6, 8, 9, 10)))
    rows = []
    for n in ns:
        e = Fraction(360, n)
        rows.append(question(
            "poly_reg_ext",
            ["Find one exterior angle of a regular %s." % poly_name(n)],
            fmt_angle(e),
            ["360° ÷ %d = %s." % (n, fmt_angle(e))],
            ext_fig(n, mode="single", ext_label="e") if n <= 6 else None,
        ))
    return rows


def s09_finding_interior(rng):
    ns = (5, 8, 10, 12) if rng is None else (5, 8, rng.choice((9, 10)),
                                             rng.choice((12, 15, 18)))
    rows = []
    for idx, n in enumerate(ns):
        e = Fraction(360, n)
        i = 180 - e
        if idx < 3:
            prompt = ["For a regular %s, find the exterior angle first, then "
                      "the interior angle." % poly_name(n)]
        else:
            prompt = ["Find one interior angle of a regular %s." % poly_name(n)]
        rows.append(question(
            "poly_reg_int", prompt,
            "Exterior %s, interior %s." % (fmt_angle(e), fmt_angle(i)),
            ["e = 360° ÷ %d = %s; i = 180° − %s = %s."
             % (n, fmt_angle(e), fmt_angle(e), fmt_angle(i))],
        ))
    return rows


def s10_finding_sides(rng):
    es = (60, 45, 24, 18) if rng is None else (
        rng.choice((60, 72, 90)), rng.choice((40, 45, 36)),
        rng.choice((24, 30, 20)), rng.choice((18, 15, 12)))
    rows = []
    for e in es:
        n = 360 // e
        rows.append(question(
            "poly_sides_ext",
            ["A regular polygon has an exterior angle of %d°." % e,
             "How many sides does it have?"],
            "%d sides." % n,
            ["n = 360° ÷ %d° = %d." % (e, n)],
        ))
    return rows


def s11_reversing(rng):
    if rng is None:
        i1, i3, i4 = 120, 150, 165
    else:
        i1 = rng.choice((108, 120, 135))
        i3 = rng.choice((144, 150, 156))
        i4 = rng.choice((160, 162, 165, 168))
    e1, n1 = 180 - i1, 360 // (180 - i1)
    e3, n3 = 180 - i3, 360 // (180 - i3)
    e4, n4 = 180 - i4, 360 // (180 - i4)
    return [
        question("poly_sides_int",
                 ["A regular polygon has an interior angle of %d°." % i1,
                  "Find its exterior angle."],
                 deg(e1),
                 ["180° − %d° = %d°." % (i1, e1)]),
        question("poly_sides_int",
                 ["For the same regular polygon (exterior angle %d°), find "
                  "the number of sides." % e1],
                 "%d sides." % n1,
                 ["360° ÷ %d° = %d." % (e1, n1)]),
        question("poly_sides_int",
                 ["A regular polygon has an interior angle of %d°." % i3,
                  "Find the exterior angle and the number of sides."],
                 "Exterior %d°, %d sides." % (e3, n3),
                 ["e = 180° − %d° = %d°; n = 360° ÷ %d° = %d."
                  % (i3, e3, e3, n3)]),
        question("poly_sides_int",
                 ["A regular polygon has an interior angle of %d°." % i4,
                  "Find the exterior angle and the number of sides."],
                 "Exterior %d°, %d sides." % (e4, n4),
                 ["e = 180° − %d° = %d°; n = 360° ÷ %d° = %d."
                  % (i4, e4, e4, n4)]),
    ]


def s12_independent(rng):
    if rng is None:
        n1, e2, i3, n4 = 18, 12, 156, 16
    else:
        n1 = rng.choice((15, 18, 20, 24))
        e2 = rng.choice((10, 12, 15, 18))
        i3 = rng.choice((144, 150, 156, 160, 162))
        # Half-degree angles introduce decimal answers deliberately.
        n4 = rng.choice((16, 48, 80, 144))
    e1 = Fraction(360, n1)
    i1 = 180 - e1
    n2 = 360 // e2
    n3 = 360 // (180 - i3)
    e4 = Fraction(360, n4)
    i4 = 180 - e4
    return [
        question("poly_reg_mixed",
                 ["Find one interior angle of a regular %d-sided polygon."
                  % n1],
                 fmt_angle(i1),
                 ["e = 360° ÷ %d = %s; i = 180° − %s = %s."
                  % (n1, fmt_angle(e1), fmt_angle(e1), fmt_angle(i1))]),
        question("poly_reg_mixed",
                 ["A regular polygon has exterior angle %d°. Find the number "
                  "of sides." % e2],
                 "%d sides." % n2,
                 ["360° ÷ %d° = %d." % (e2, n2)]),
        question("poly_reg_mixed",
                 ["A regular polygon has interior angle %d°. Find the number "
                  "of sides." % i3],
                 "%d sides." % n3,
                 ["e = 180° − %d° = %d°; n = 360° ÷ %d° = %d."
                  % (i3, 180 - i3, 180 - i3, n3)]),
        question("poly_reg_mixed",
                 ["Find the exterior and interior angle of a regular %d-sided "
                  "polygon." % n4],
                 "Exterior %s, interior %s." % (fmt_angle(e4), fmt_angle(i4)),
                 ["e = 360° ÷ %d = %s; i = 180° − %s = %s."
                  % (n4, fmt_angle(e4), fmt_angle(e4), fmt_angle(i4))]),
    ]


# ---- Section 04: Judgement and reasoning (Stages 13-18) ---------------

def s13_can_exist(rng):
    if rng is None:
        bad_e, ok_i1, ok_i2, bad_i = 25, 165, 140, 155
    else:
        bad_e = rng.choice((25, 28, 35, 50, 55))
        ok_i1 = rng.choice((162, 165, 168))
        ok_i2 = rng.choice((135, 140, 144, 150))
        bad_i = rng.choice((155, 145, 130, 152))
        need(360 % (180 - bad_i) != 0)
    n_ok1 = 360 // (180 - ok_i1)
    n_ok2 = 360 // (180 - ok_i2)
    e_bad4 = 180 - bad_i
    return [
        question("poly_exist",
                 ["Can a regular polygon have an exterior angle of %d°?"
                  % bad_e],
                 "Impossible — %d × %d° = %d°, leaving %d°. "
                 "A whole number of these turns cannot make 360°."
                 % (360 // bad_e, bad_e, (360 // bad_e) * bad_e,
                    360 % bad_e),
                 ["%d does not divide 360 evenly." % bad_e]),
        question("poly_exist",
                 ["Can a regular polygon have an interior angle of %d°?"
                  % ok_i1],
                 "Possible — exterior %d°, so 360° ÷ %d° = %d sides."
                 % (180 - ok_i1, 180 - ok_i1, n_ok1),
                 ["e = 180° − %d° = %d°; n = %d."
                  % (ok_i1, 180 - ok_i1, n_ok1)]),
        question("poly_exist",
                 ["Can a regular polygon have an interior angle of %d°?"
                  % ok_i2],
                 "Possible — exterior %d°, so 360° ÷ %d° = %d sides."
                 % (180 - ok_i2, 180 - ok_i2, n_ok2),
                 ["e = 180° − %d° = %d°; n = %d."
                  % (ok_i2, 180 - ok_i2, n_ok2)]),
        question("poly_exist",
                 ["Can a regular polygon have an interior angle of %d°?"
                  % bad_i],
                 "Impossible — exterior angle is %d°, which does not divide "
                 "360° evenly." % e_bad4,
                 ["e = 180° − %d° = %d°; 360 ÷ %d is not a whole number."
                  % (bad_i, e_bad4, e_bad4)]),
    ]


def s14_returning_sum(rng):
    if rng is None:
        n1, n2, n3, bad = 7, 10, 13, 1000
    else:
        n1 = rng.choice((6, 7, 8))
        n2 = rng.choice((9, 10, 11))
        n3 = rng.choice((12, 13, 14, 15))
        bad = rng.choice((800, 1000, 1150, 1300))
        need(bad % 180 != 0)
    return [
        question("poly_sides_sum",
                 ["The interior angles of a polygon sum to %d°."
                  % (180 * (n1 - 2)), "How many sides does it have?"],
                 "%d sides." % n1,
                 ["%d ÷ 180 = %d triangles; %d + 2 = %d sides."
                  % (180 * (n1 - 2), n1 - 2, n1 - 2, n1)]),
        question("poly_sides_sum",
                 ["The interior angles of a polygon sum to %d°."
                  % (180 * (n2 - 2)), "How many sides does it have?"],
                 "%d sides." % n2,
                 ["%d ÷ 180 + 2 = %d sides." % (180 * (n2 - 2), n2)]),
        question("poly_sides_sum",
                 ["The interior angles of a polygon sum to %d°."
                  % (180 * (n3 - 2)), "How many sides does it have?"],
                 "%d sides." % n3,
                 ["%d ÷ 180 + 2 = %d sides." % (180 * (n3 - 2), n3)]),
        question("poly_reason",
                 ["Explain why no polygon can have an interior angle sum of "
                  "%d°." % bad],
                 "%d is not a whole multiple of 180, so 180(n − 2) = %d has "
                 "no whole-number solution." % (bad, bad),
                 ["Interior angle sums must be multiples of 180°."]),
    ]


def s15_algebra(rng):
    if rng is None:
        k1, k2, d3, d4 = 2, 8, 120, 150
    else:
        k1 = rng.choice((2, 3, 4))
        k2 = rng.choice((5, 8, 9, 11))
        d3 = rng.choice((90, 100, 108, 120))
        d4 = rng.choice((132, 140, 144, 150))
        need(180 % (k1 + 1) == 0 and 360 % (180 // (k1 + 1)) == 0)
        need(180 % (k2 + 1) == 0 and 360 % (180 // (k2 + 1)) == 0)
        need((180 - d3) % 2 == 0 and 360 % ((180 - d3) // 2) == 0)
        need((180 - d4) % 2 == 0 and 360 % ((180 - d4) // 2) == 0)

    e1 = 180 // (k1 + 1)
    e2 = 180 // (k2 + 1)
    e3 = (180 - d3) // 2
    e4 = (180 - d4) // 2
    check_linear("x + %d*x" % k1, "180", e1)
    check_linear("x + %d*x" % k2, "180", e2)
    check_linear("x + x + %d" % d3, "180", e3)
    check_linear("x + x + %d" % d4, "180", e4)
    return [
        question("poly_algebra",
                 ["In a regular polygon, the interior angle is %d times the "
                  "exterior angle." % k1,
                  "Form an equation, find the exterior angle and the number "
                  "of sides."],
                 "%de = 180, e = %d°, n = %d." % (k1 + 1, e1, 360 // e1),
                 ["e + %de = 180 gives e = %d°; n = 360 ÷ %d = %d."
                  % (k1, e1, e1, 360 // e1)]),
        question("poly_algebra",
                 ["In a regular polygon, the interior angle is %d times the "
                  "exterior angle." % k2,
                  "Form an equation, find the exterior angle and the number "
                  "of sides."],
                 "%de = 180, e = %d°, n = %d." % (k2 + 1, e2, 360 // e2),
                 ["e + %de = 180 gives e = %d°; n = 360 ÷ %d = %d."
                  % (k2, e2, e2, 360 // e2)]),
        question("poly_algebra",
                 ["In a regular polygon, the interior angle is %d° greater "
                  "than the exterior angle." % d3,
                  "Form an equation, find the exterior angle and the number "
                  "of sides."],
                 "2e + %d = 180, e = %d°, n = %d." % (d3, e3, 360 // e3),
                 ["2e = %d gives e = %d°; n = 360 ÷ %d = %d."
                  % (180 - d3, e3, e3, 360 // e3)]),
        question("poly_algebra",
                 ["In a regular polygon, the interior angle is %d° greater "
                  "than the exterior angle." % d4,
                  "Form an equation, find the exterior angle and the number "
                  "of sides."],
                 "2e + %d = 180, e = %d°, n = %d." % (d4, e4, 360 // e4),
                 ["2e = %d gives e = %d°; n = 360 ÷ %d = %d."
                  % (180 - d4, e4, e4, 360 // e4)]),
    ]


def s16_fitting(rng):
    # Preserve Q3-Q4 as a linked pair
    if rng is None:
        p3a, p3b = 4, 6
    else:
        p3a, p3b = rng.choice(((4, 6), (3, 12), (4, 8), (6, 12), (8, 8)))
    i3a = 180 - 360 // p3a
    i3b = 180 - 360 // p3b
    gap3 = 360 - i3a - i3b
    # The missing polygon must have this exact interior angle.
    exterior = 180 - gap3
    need(exterior > 0 and 360 % exterior == 0)
    fit_n = 360 // exterior
    need(fit_n >= 3)
    return [
        question("poly_fit",
                 ["Three regular hexagons meet at a vertex.",
                  "Show that they fit together with no gap."],
                 "3 × 120° = 360° (no gap).",
                 ["Each interior angle of a regular hexagon is 120°."],
                 fit_fig((6, 6, 6))),
        question("poly_fit",
                 ["Three regular pentagons meet at a vertex.",
                  "Find the size of the remaining gap."],
                 "36°",
                 ["3 × 108° = 324°; 360° − 324° = 36°."],
                 fit_fig((5, 5, 5), gap_label="x")),
        question("poly_fit",
                 ["A regular %s and a regular %s share an edge."
                  % (poly_name(p3a), poly_name(p3b)),
                  "Find the remaining angle around their shared vertex."],
                 deg(gap3),
                 ["360° − %d° − %d° = %d°." % (i3a, i3b, gap3)],
                 fit_fig((p3a, p3b), gap_label="x")),
        question("poly_fit",
                 ["Which regular polygon has an interior angle of %d° and "
                  "would fill that gap exactly?" % gap3],
                 "A regular %s (%d sides)." % (poly_name(fit_n), fit_n),
                 ["Exterior = 180° − %d° = %d°; n = 360° ÷ %d° = %d."
                  % (gap3, 180 - gap3, 180 - gap3, fit_n)]),
    ]


def s17_what_can_we_find(rng):
    if rng is None:
        n1, e3 = 8, 24
    else:
        n1 = rng.choice((6, 8, 9, 10, 12))
        e3 = rng.choice((15, 18, 20, 24, 30))
    e1 = 360 // n1
    i1 = 180 - e1
    s1 = 180 * (n1 - 2)
    n3 = 360 // e3
    return [
        question("poly_explore",
                 ["A regular %s has %d sides." % (poly_name(n1), n1),
                  "Find its exterior angle, interior angle and total "
                  "interior angle sum."],
                 "Exterior %d°, interior %d°, total interior %d°."
                 % (e1, i1, s1),
                 ["e = 360 ÷ %d = %d°; i = 180 − %d = %d°; sum = %d × %d = %d°."
                  % (n1, e1, e1, i1, n1, i1, s1)]),
        question("poly_explore",
                 ["Now suppose the %s is irregular." % poly_name(n1),
                  "Which angle totals are still known, and what is no longer "
                  "determined?"],
                 "Interior sum %d° and exterior sum 360° are still known; "
                 "individual angles are no longer determined." % s1,
                 ["Totals depend only on n, not on regularity."]),
        question("poly_explore",
                 ["A convex polygon has all exterior angles equal to %d°."
                  % e3, "Find the number of sides."],
                 "%d sides." % n3,
                 ["360° ÷ %d° = %d." % (e3, n3)]),
        question("poly_reason",
                 ["Does having all angles equal prove that a polygon is "
                  "regular? Give a counterexample."],
                 "No — a non-square rectangle has all angles equal to 90° "
                 "but unequal side lengths.",
                 ["Regular requires both equal angles and equal sides."]),
    ]


def s18_challenge(rng):
    return [
        question("poly_challenge",
                 ["If you double the number of sides of a regular polygon, "
                  "what happens to its exterior angle?"],
                 "It halves (360° ÷ 2n = ½ × 360° ÷ n).",
                 ["The same 360° turn is shared among twice as many corners."]),
        question("poly_challenge",
                 ["A student claims that doubling the number of sides also "
                  "doubles the interior angle.",
                  "Disprove this using a square and a regular octagon."],
                 "A square has interior angle 90°, while a regular octagon "
                 "has interior angle 135° (not 180°).",
                 ["Interior angles approach 180° as n grows; they never "
                  "double from 90°."]),
        question("poly_challenge",
                 ["Which regular polygons can tessellate alone edge-to-edge "
                  "with the same number meeting at each vertex? Justify."],
                  "Equilateral triangles (6 × 60°), squares (4 × 90°) and "
                  "regular hexagons (3 × 120°) each make 360°. "
                  "Three pentagons leave 36° and four overlap. "
                  "For n > 6, two angles fall short of 360° and three exceed it.",
                  ["At least three polygons must meet. Each interior angle "
                   "must divide 360° exactly.",
                   "A regular pentagon has interior angle 108°.",
                   "For n > 6 each interior angle exceeds 120°, so three "
                   "already exceed a full turn."]),
        question("poly_challenge",
                 ["Prove that the interior angles of a regular n-gon sum to "
                  "180(n − 2)° starting from the exterior angle 360° ÷ n."],
                 "Each interior angle is 180 − 360/n, so n angles sum to "
                 "n(180 − 360/n) = 180n − 360 = 180(n − 2)°.",
                 ["Expand n(180 − 360/n) and factor out 180."]),
    ]


# ---- Section 05: Harder diagrams (Stage 19) ----------------------------

def inside(sides):
    return 180 - Fraction(360, sides)


def built_on(sides, below=False):
    """A regular polygon on the edge from (0, 0) to (1, 0), corner by corner.

    The first corner after (1, 0) comes third.
    """
    turn = 360 / sides * (-1 if below else 1)
    corners, heading = [(0.0, 0.0), (1.0, 0.0)], 0
    while len(corners) < sides:
        heading += turn
        corners.append(geo.polar(corners[-1], 1, heading))
    return corners


# Two polygons whose shared corner leaves a gap that fits a label.
GAPS = tuple((m, n) for m in (4, 5, 6, 8) for n in (6, 8, 9, 10)
             if m < n and 75 <= 360 - inside(m) - inside(n) <= 120)
# (sides seen, sides hidden)
HIDDEN = tuple((m, n) for m in (4, 5, 6) for n in range(8, 21)
               if inside(n).denominator == 1
               and 64 <= 360 - inside(m) - inside(n) <= 136)
EXTENDED = (9, 10, 12, 15, 18, 20)


def edges(names):
    return [a + b for a, b in zip(names, names[1:] + names[:1])]


def s19_harder_diagrams(rng):
    if rng is None:
        (m, n), (b, d), (seen, hidden), many = (6, 9), (118, 104), (5, 10), 9
    else:
        (m, n), (seen, hidden) = rng.choice(GAPS), rng.choice(HIDDEN)
        b, d = rng.randrange(96, 142, 2), rng.randrange(96, 142, 2)
        many = rng.choice(EXTENDED)
        need(b != d and 96 <= 360 - b - d <= 156 and hidden != many)

    # Q1: polygons above and below AB. C and D are the next corners after B.
    gap = 360 - inside(m) - inside(n)
    base = (180 - gap) / 2
    upper, lower = built_on(m), built_on(n, below=True)
    top = "AB" + "CEFGHIJKLMNO"[:m - 2]
    low = "AB" + "DPQRSTUVWXYZ"[:n - 2]
    points = dict(zip(top, upper))
    points.update(zip(low, lower))
    pair = figure(
        points, edges(top) + [e for e in edges(low) if e != "AB"] + ["CD"],
        names_visible="ABCD", angles=[{"vertices": "BCD", "label": "x"}],
        fills=[{"vertices": top, "tone": "green"},
               {"vertices": low, "tone": "peach"}])

    # Q2: a pentagon ABCDE with AB parallel to ED.
    c = 360 - b - d
    p = {"A": (0, 0), "B": (2.4, 0)}
    p["C"] = geo.polar(p["B"], 1.7, 180 - b)
    p["D"] = geo.polar(p["C"], 1.7, 360 - b - c)
    p["E"] = (min(p["D"][0] - 1.4, 0.5), p["D"][1])
    need(p["D"][0] - p["E"][0] > 1.2 and p["E"][0] > -1.1)
    between = figure(
        p, edges("ABCDE"), names_visible="ABCDE",
        parallels=[{"edges": ["AB", "ED"]}],
        angles=[{"vertices": "ABC", "label": deg(b)},
                {"vertices": "CDE", "label": deg(d)},
                {"vertices": "BCD", "label": "x"}])

    # Q3: one whole polygon, two sides of a hidden one, and triangle BCD.
    space = 360 - inside(seen) - inside(hidden)
    small = (180 - space) / 2
    upper, lower = built_on(seen), built_on(hidden, below=True)
    names = "AB" + "CEFGHIJK"[:seen - 2]
    points = dict(zip(names, upper))
    points["D"] = lower[2]
    part = figure(
        points, edges(names) + ["BD", "CD"], names_visible="ABCD",
        angles=[{"vertices": "BCD", "label": fmt_angle(small)}],
        ticks=[{"edges": ["AB", "BC", "BD"]}],
        fills=[{"vertices": names, "tone": "green"}])

    # Q4: AB, BC and CD are sides, and AB and DC meet at P.
    turn = Fraction(360, many)
    peak = 180 - 2 * turn
    points = {"B": (0, 0), "C": (1, 0),
              "A": geo.polar((0, 0), 1, 180 + float(turn)),
              "D": geo.polar((1, 0), 1, -float(turn))}
    points["P"] = (0.5, 0.5 * math.tan(math.radians(float(turn))))
    meeting = figure(
        points, ["AB", "BC", "CD", {"ends": "BP", "role": "construction"},
                 {"ends": "CP", "role": "construction"}],
        names_visible="ABCDP",
        angles=[{"vertices": "BPC", "label": fmt_angle(peak)}])

    return [
        question("poly_gap",
                 ["A regular %s and a regular %s share the side AB." % (
                     poly_name(m), poly_name(n)),
                  "Find angle BCD, marked x."], "x = " + fmt_angle(base),
                 ["Interior angles: %s and %s" % (fmt_angle(inside(m)),
                                                 fmt_angle(inside(n))),
                  "CBD = 360° − %s − %s = %s" % (
                      fmt_angle(inside(m)), fmt_angle(inside(n)),
                      fmt_angle(gap)),
                  "BC = AB = BD, so triangle BCD is isosceles.",
                  "x = (180° − %s) ÷ 2 = %s" % (fmt_angle(gap),
                                               fmt_angle(base))], pair),
        question("poly_between",
                 ["ABCDE is a pentagon. AB is parallel to ED.",
                  "Find angle BCD, marked x."], "x = " + deg(c),
                 ["The angles of a pentagon add up to 540°.",
                  "Angles EAB and AED add up to 180° (co-interior angles).",
                  "x = 540° − 180° − %d° − %d° = %d°" % (b, d, c)], between),
        question("poly_hidden",
                 ["AB is a side of a regular %s. It is also a side of a "
                  "regular polygon with n sides." % poly_name(seen),
                  "BD is the next side of that polygon. Angle BCD = %s. "
                  "Find n." % fmt_angle(small)], "n = %d" % hidden,
                 ["BC = BD, so CBD = 180° − 2 × %s = %s" % (
                     fmt_angle(small), fmt_angle(space)),
                  "Angle ABC = %s" % fmt_angle(inside(seen)),
                  "Angle ABD = 360° − %s − %s = %s" % (
                      fmt_angle(inside(seen)), fmt_angle(space),
                      fmt_angle(inside(hidden))),
                  "Exterior angle = %s, so n = 360 ÷ %s = %d" % (
                      fmt_angle(Fraction(360, hidden)),
                      str(fmt_angle(Fraction(360, hidden))).rstrip("°"),
                      hidden)], part),
        question("poly_extended",
                 ["AB, BC and CD are three sides of a regular polygon. AB "
                  "and DC are extended to meet at P.",
                  "Angle BPC = %s. How many sides does the polygon have?"
                  % fmt_angle(peak)], "%d sides" % many,
                 ["Angles PBC and PCB are exterior angles, so they are "
                  "equal.",
                  "(180° − %s) ÷ 2 = %s" % (fmt_angle(peak),
                                           fmt_angle(turn)),
                  "360 ÷ %s = %d" % (fmt_angle(turn).rstrip("°"), many)],
                 meeting),
    ]


# ---- Assembly ---------------------------------------------------------

BUILDERS = (
    s01_counting_triangles, s02_interior_sum, s03_generalising, s04_irregular,
    s05_what_is_exterior, s06_walking, s07_irregular_ext,
    s08_sharing_turn, s09_finding_interior, s10_finding_sides,
    s11_reversing, s12_independent,
    s13_can_exist, s14_returning_sum, s15_algebra, s16_fitting,
    s17_what_can_we_find, s18_challenge, s19_harder_diagrams,
)

signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "angles.polygons", BUILDERS, plan.STAGES, seed, plan.expected_form)
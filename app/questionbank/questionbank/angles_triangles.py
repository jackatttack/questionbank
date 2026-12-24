"""Triangles and Quadrilaterals v1: triangle angle sum, reflection and
isosceles symmetry, exterior angles, quadrilaterals and algebra (stages 1-18).

Role: generate · Part of: questionbank/angles · Pure

Built to docs/ANGLES_TRIANGLES.txt. Every builder takes rng: None returns the
authored Set A; a Random gives a fresh set preserving each position's
teaching purpose. Algebraic stages verify every equation with linear_model.
"""

from . import angles_triangles_plan as plan
from . import angles_foundations as af
from . import angles_parallel as ap
from . import ladder_kit


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

need = af.need
deg = af.deg
lin_expr = af.lin_expr
lin_source = af.lin_source
check_linear = af.check_linear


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


def tri_fig(angles, labels, vertex_names=None, ticks=(), right=None,
            rotate=0, flip=False, parallel_apex=False, symmetry_line=False,
            shade_halves=None, extend_c=None, shared=False):
    a, b, c = angles
    need(a > 0 and b > 0 and c > 0 and a + b + c == 180)
    fig = {
        "kind": "angle_triangle",
        "angles": [a, b, c],
        "labels": list(labels),
    }
    if vertex_names:
        fig["vertex_names"] = list(vertex_names)
    if ticks:
        fig["ticks"] = list(ticks)
    if right is not None:
        fig["right"] = right
    if rotate:
        fig["rotate"] = rotate
    if flip:
        fig["flip"] = True
    if parallel_apex:
        fig["parallel_apex"] = True
    if symmetry_line:
        fig["symmetry_line"] = True
    if shade_halves:
        fig["shade_halves"] = shade_halves
    if extend_c is not None:
        fig["extend_c"] = dict(extend_c)
    if shared:
        fig["shared"] = True
    return fig


def quad_fig(shape, angles, labels, diagonal=False, diag_labels=None,
             vertex_names=None):
    need(len(angles) == 4 and sum(angles) == 360 and all(x > 0 for x in angles))
    fig = {
        "kind": "parallel_quad",
        "shape": shape,
        "angles": list(angles),
        "labels": list(labels),
    }
    if diagonal:
        fig["diagonal"] = True
    if diag_labels:
        fig["diag_labels"] = dict(diag_labels)
    if vertex_names:
        fig["vertex_names"] = list(vertex_names)
    return fig


# ---- Section 01: The triangle total (Stages 1-4) ----------------------

def s01_corners(rng):
    if rng is None:
        t1 = (45, 60, 75)
        t2 = (30, 40, 110)
    else:
        a1 = rng.randrange(35, 65, 5)
        b1 = rng.randrange(45, 75, 5)
        c1 = 180 - a1 - b1
        need(35 <= c1 <= 85 and len({a1, b1, c1}) == 3)
        t1 = (a1, b1, c1)
        a2 = rng.randrange(25, 45, 5)
        b2 = rng.randrange(30, 50, 5)
        c2 = 180 - a2 - b2
        need(c2 >= 95)
        t2 = (a2, b2, c2)
    f1 = tri_fig(t1, [deg(x) for x in t1])
    f2 = tri_fig(t2, [deg(x) for x in t2])
    return [
        question("tri_sum",
                 ["Add the three angles of the triangle: %d°, %d° and %d°." % t1],
                 "180°",
                 ["%d° + %d° + %d° = 180°" % t1],
                 f1),
        question("tri_sum",
                 ["If you place copies of the three corners of this triangle "
                  "side by side around a point, what angle do they make?"],
                 "A straight angle (180°).",
                 ["The three corners fit together to form a straight line."]),
        question("tri_sum",
                 ["Repeat with a triangle whose angles are %d°, %d° and %d°." % t2],
                 "180°",
                 ["%d° + %d° + %d° = 180°" % t2],
                 f2),
        question("tri_reason",
                 ["Does checking two triangles prove that every triangle has "
                  "angles summing to 180°?"],
                 "No — examples suggest a pattern, but a general proof is "
                 "needed for all triangles.",
                 ["A proof must work for any triangle, not just two cases."]),
    ]


def s02_why_180(rng):
    if rng is None:
        a, b, c = 65, 50, 65
    else:
        b = rng.randint(42, 72)
        c = rng.randint(42, 72)
        a = 180 - b - c
        need(40 <= a <= 85)
    fig = tri_fig((a, b, c), ("a", "b", "c"), vertex_names=("A", "B", "C"),
                  parallel_apex=True, shared=True)
    return [
        question("tri_proof",
                 ["Identify the two parallel lines in the diagram."],
                 "The line through apex A and the base BC.",
                 ["The matching arrows mark the apex line parallel to BC."],
                 fig),
        question("tri_proof",
                 ["Which angle at A equals base angle b, and why?"],
                 "The left angle between the parallel line and AB (alternate "
                 "angles are equal).",
                 ["AB is a transversal between the parallel line and BC."],
                 fig),
        question("tri_proof",
                 ["Which angle at A equals base angle c, and why?"],
                 "The right angle between the parallel line and AC (alternate "
                 "angles are equal).",
                 ["AC is a transversal between the parallel line and BC."],
                 fig),
        question("tri_proof",
                 ["Explain why a + b + c = 180° for every triangle."],
                 "The transported angles b and c sit either side of a on the "
                 "straight line through A, so they total 180°.",
                 ["Angles on a straight line sum to 180°."],
                 fig),
    ]


def s03_third_angle(rng):
    if rng is None:
        p1, p2, p3, p4 = (60, 70), (45, 80), (112, 32), (90, 27)
    else:
        a1, b1 = rng.randint(40, 75), rng.randint(45, 80)
        need(30 <= 180 - a1 - b1 <= 85)
        p1 = (a1, b1)
        a2, b2 = rng.randint(35, 70), rng.randint(50, 85)
        need(30 <= 180 - a2 - b2 <= 80)
        p2 = (a2, b2)
        a3, b3 = rng.randint(98, 130), rng.randint(20, 48)
        need(20 <= 180 - a3 - b3 <= 55)
        p3 = (a3, b3)
        p4 = (90, rng.randint(20, 68))

    rows = []
    for idx, (u, v) in enumerate((p1, p2, p3, p4)):
        x = 180 - u - v
        rot = (0, 20, -15, 0)[idx]
        right = 0 if u == 90 else None
        lbls = (None if u == 90 else deg(u), deg(v), "x")
        rows.append(question(
            "tri_find", ["Find x."], deg(x),
            ["%d° + %d° = %d°; 180° − %d° = %d°" % (u, v, u + v, u + v, x)],
            tri_fig((u, v, x), lbls, right=right, rotate=rot),
        ))
    return rows


def s04_right_triangles(rng):
    if rng is None:
        a1, a2, a3 = 30, 48, 76
    else:
        a1, a2, a3 = rng.sample(range(18, 78, 2), 3)
    return [
        question("tri_right", ["Find the other acute angle x."], deg(90 - a1),
                 ["90° − %d° = %d°" % (a1, 90 - a1)],
                 tri_fig((90 - a1, 90, a1), ("x", None, deg(a1)), right=1)),
        question("tri_right", ["Find the other acute angle x."], deg(90 - a2),
                 ["90° − %d° = %d°" % (a2, 90 - a2)],
                 tri_fig((90 - a2, 90, a2), ("x", None, deg(a2)), right=1,
                         rotate=25)),
        question("tri_right", ["Find the other acute angle x."], deg(90 - a3),
                 ["90° − %d° = %d°" % (a3, 90 - a3)],
                 tri_fig((90 - a3, 90, a3), ("x", None, deg(a3)), right=1,
                         flip=True)),
        question("tri_reason",
                 ["Explain why a triangle cannot contain two right angles."],
                 "Two right angles already total 180°, leaving 0° for the "
                 "third angle.",
                 ["Every angle of a triangle must be greater than 0°."]),
    ]


# ---- Section 02: Symmetry (Stages 5-10) -------------------------------

def s05_two_copies(rng):
    if rng is None:
        base = 55
    else:
        base = rng.randint(42, 72)
    half_apex = 90 - base
    apex = 2 * half_apex
    fig = tri_fig((apex, base, base), (None, deg(base), None),
                  vertex_names=("A", "B", "C"), symmetry_line=True,
                  shade_halves="both", shared=True)
    return [
        question("tri_reflect",
                 ["In right-angled triangle ABD, angle D = 90° and angle "
                  "B = %d°. Find angle BAD." % base],
                 deg(half_apex),
                 ["90° − %d° = %d°" % (base, half_apex)],
                 fig),
        question("tri_reflect",
                 ["Reflect triangle ABD across AD to form ACD.",
                  "Which angle matches ABD, and what is its size?"],
                 "Angle ACD = %d°." % base,
                 ["Reflection preserves angles: ACD mirrors ABD."],
                 fig),
        question("tri_reflect",
                 ["Find the full apex angle BAC of the assembled triangle "
                  "ABC."],
                 deg(apex),
                 ["%d° + %d° = %d°" % (half_apex, half_apex, apex)],
                 fig),
        question("tri_reflect",
                 ["Explain why AB and AC have the same length."],
                 "AB and AC are matching sides under reflection across AD.",
                 ["Reflection preserves lengths."],
                 fig),
    ]


def s06_recovering_halves(rng):
    base = 58 if rng is None else rng.randint(45, 72)
    apex = 180 - 2 * base
    fig = tri_fig((apex, base, base), (None, None, None),
                  vertex_names=("A", "B", "C"), ticks=(0, 2),
                  symmetry_line=True, shared=True)
    return [
        question("tri_symmetry",
                 ["Where does the line of symmetry of isosceles triangle ABC "
                  "(AB = AC) go?"],
                 "From apex A straight down to the midpoint D of base BC.",
                 ["It folds AB onto AC and B onto C."],
                 fig),
        question("tri_symmetry",
                 ["Name the two equal halves of the base BC."],
                 "BD and CD.",
                 ["D is the midpoint of BC."],
                 fig),
        question("tri_symmetry",
                 ["Explain why the symmetry line AD meets BC at 90°."],
                 "Angles ADB and ADC are equal and lie on the straight line "
                 "BC, so each is 180° ÷ 2 = 90°.",
                 ["Equal adjacent angles on a straight line are 90° each."],
                 fig),
        question("tri_symmetry",
                 ["Explain why the base angles B and C must be equal."],
                 "Triangle ABD reflects directly onto triangle ACD, mapping "
                 "angle B onto angle C.",
                 ["Matching angles under reflection are equal."],
                 fig),
    ]


def s07_base_known(rng):
    if rng is None:
        b1, b2, b3, b4 = 50, 65, 38, 72
    else:
        b1, b2, b3, b4 = rng.sample(range(34, 78, 2), 4)
    return [
        question("iso_base", ["Find the other base angle and the apex angle."],
                 "Other base angle %d°, apex %d°." % (b1, 180 - 2 * b1),
                 ["180° − 2 × %d° = %d°" % (b1, 180 - 2 * b1)],
                 tri_fig((180 - 2 * b1, b1, b1), ("x", deg(b1), "y"),
                         ticks=(0, 2))),
        question("iso_base", ["Find the other base angle and the apex angle."],
                 "Other base angle %d°, apex %d°." % (b2, 180 - 2 * b2),
                 ["180° − 2 × %d° = %d°" % (b2, 180 - 2 * b2)],
                 tri_fig((180 - 2 * b2, b2, b2), ("x", deg(b2), "y"),
                         ticks=(0, 2))),
        question("iso_base", ["Find the other base angle and the apex angle."],
                 "Other base angle %d°, apex %d°." % (b3, 180 - 2 * b3),
                 ["180° − 2 × %d° = %d°" % (b3, 180 - 2 * b3)],
                 tri_fig((180 - 2 * b3, b3, b3), ("x", deg(b3), "y"),
                         ticks=(0, 2))),
        question("error",
                 ["An isosceles triangle has a base angle of %d°." % b4,
                  "A student calculates (180° − %d°) ÷ 2 = %d°."
                  % (b4, (180 - b4) // 2),
                  "Explain the mistake and find the correct apex angle."],
                 "The given angle is a base angle, not the apex. The other "
                 "base angle is also %d°, so the apex is %d°."
                 % (b4, 180 - 2 * b4),
                 ["180° − %d° − %d° = %d°." % (b4, b4, 180 - 2 * b4)],
                 tri_fig((180 - 2 * b4, b4, b4), ("x", deg(b4), None),
                         ticks=(0, 2))),
    ]


def s08_apex_known(rng):
    if rng is None:
        a1, a2, a3 = 40, 86, 112
    else:
        a1 = rng.randrange(30, 70, 2)
        a2 = rng.randrange(72, 100, 2)
        a3 = rng.randrange(104, 136, 2)
    return [
        question("iso_apex", ["Find each base angle x."],
                 "%d° each." % ((180 - a1) // 2),
                 ["(180° − %d°) ÷ 2 = %d°" % (a1, (180 - a1) // 2)],
                 tri_fig((a1, (180 - a1) // 2, (180 - a1) // 2),
                         (deg(a1), "x", "x"), ticks=(0, 2))),
        question("iso_apex", ["Find each base angle x."],
                 "%d° each." % ((180 - a2) // 2),
                 ["(180° − %d°) ÷ 2 = %d°" % (a2, (180 - a2) // 2)],
                 tri_fig((a2, (180 - a2) // 2, (180 - a2) // 2),
                         (deg(a2), "x", "x"), ticks=(0, 2))),
        question("iso_apex", ["Find each base angle x."],
                 "%d° each." % ((180 - a3) // 2),
                 ["(180° − %d°) ÷ 2 = %d°" % (a3, (180 - a3) // 2)],
                 tri_fig((a3, (180 - a3) // 2, (180 - a3) // 2),
                         (deg(a3), "x", "x"), ticks=(0, 2))),
        question("tri_reason",
                 ["Explain why you halve 180° − A to find a base angle when "
                  "the apex angle A is known."],
                 "The remaining angle sum 180° − A is shared equally between "
                 "the two matching base angles.",
                 ["Base + Base + A = 180°, so 2 × Base = 180° − A."]),
    ]


def s09_which_equal(rng):
    if rng is None:
        g, b4 = 48, 54
    else:
        g = rng.randrange(36, 76, 2)
        b4 = rng.randrange(42, 74, 2)
    base_from_apex = (180 - g) // 2
    apex_from_base = 180 - 2 * g
    apex4 = 180 - 2 * b4
    return [
        question("iso_mixed",
                 ["AB = AC and angle B = %d°. Find angles C and A." % g],
                 "C = %d°, A = %d°." % (g, apex_from_base),
                 ["Angles opposite AB and AC are C and B, so C = %d°." % g,
                  "A = 180° − 2 × %d° = %d°." % (g, apex_from_base)],
                 tri_fig((apex_from_base, g, g), ("A", deg(g), "C"),
                         vertex_names=("A", "B", "C"), ticks=(0, 2),
                         rotate=35)),
        question("iso_mixed",
                 ["AB = BC and angle B = %d°. Find angles A and C." % g],
                 "A = %d°, C = %d°." % (base_from_apex, base_from_apex),
                 ["B is the apex between equal sides AB and BC.",
                  "(180° − %d°) ÷ 2 = %d°." % (g, base_from_apex)],
                 tri_fig((base_from_apex, g, base_from_apex),
                         ("A", deg(g), "C"),
                         vertex_names=("A", "B", "C"), ticks=(0, 1),
                         rotate=-25)),
        question("iso_mixed",
                 ["AC = BC and angle A = %d°. Find angles B and C." % g],
                 "B = %d°, C = %d°." % (g, apex_from_base),
                 ["C is the apex between AC and BC, so B = A = %d°." % g,
                  "C = 180° − 2 × %d° = %d°." % (g, apex_from_base)],
                 tri_fig((g, g, apex_from_base), (deg(g), "B", "C"),
                         vertex_names=("A", "B", "C"), ticks=(1, 2),
                         rotate=110)),
        question("iso_mixed",
                 ["Angles A and C are both %d°. Identify the equal sides and "
                  "find angle B." % b4],
                 "BC = AB; B = %d°." % apex4,
                 ["The equal sides sit opposite the equal angles A and C.",
                  "B = 180° − 2 × %d° = %d°." % (b4, apex4)],
                 tri_fig((b4, apex4, b4), (deg(b4), "B", deg(b4)),
                         vertex_names=("A", "B", "C"), rotate=20, flip=True)),
    ]


def s10_equilateral(rng):
    bad = 95 if rng is None else rng.randrange(92, 116, 2)
    return [
        question("tri_special",
                 ["Explain why all three angles of an equilateral triangle "
                  "must be equal."],
                 "Every pair of sides is equal, so any two angles match by "
                 "isosceles symmetry.",
                 ["All three sides equal implies all three angles equal."],
                 tri_fig((60, 60, 60), (None, None, None), ticks=(0, 1, 2))),
        question("tri_special",
                 ["Find the size of each angle in an equilateral triangle."],
                 "60°",
                 ["180° ÷ 3 = 60°."]),
        question("tri_special",
                 ["An isosceles right-angled triangle has a 90° angle "
                  "between its two equal sides.", "Find the two acute angles."],
                 "45° each.",
                 ["(180° − 90°) ÷ 2 = 45°."],
                 tri_fig((45, 90, 45), ("x", None, "x"), ticks=(0, 1),
                         right=1)),
        question("tri_reason",
                 ["Can an isosceles triangle have a base angle of %d°?" % bad],
                 "No — two base angles of %d° already sum to %d°, which "
                 "exceeds 180°." % (bad, 2 * bad),
                 ["Base angles of an isosceles triangle must each be less "
                  "than 90°."]),
    ]


# ---- Section 03: Exterior angles (Stages 11-13) -----------------------

def s11_extending(rng):
    if rng is None:
        i1, i2, e3 = 65, 110, 135
    else:
        i1 = rng.randint(40, 78)
        i2 = rng.randint(102, 135)
        e3 = rng.randint(110, 148)
    return [
        question("ext_pair",
                 ["The interior angle at C is %d°. Find the adjacent "
                  "exterior angle x." % i1],
                 deg(180 - i1),
                 ["180° − %d° = %d°" % (i1, 180 - i1)],
                 tri_fig((55, 125 - i1, i1), (None, None, deg(i1)),
                         extend_c={"label": "x"})),
        question("ext_pair",
                 ["The interior angle at C is %d°. Find the adjacent "
                  "exterior angle x." % i2],
                 deg(180 - i2),
                 ["180° − %d° = %d°" % (i2, 180 - i2)],
                 tri_fig((35, 145 - i2, i2), (None, None, deg(i2)),
                         extend_c={"label": "x"})),
        question("ext_pair",
                 ["The exterior angle at C is %d°. Find the adjacent "
                  "interior angle x." % e3],
                 deg(180 - e3),
                 ["180° − %d° = %d°" % (e3, 180 - e3)],
                 tri_fig((65, e3 - 65, 180 - e3), (None, None, "x"),
                         extend_c={"label": deg(e3)})),
        question("tri_reason",
                 ["Explain why an interior angle of a triangle and its "
                  "adjacent exterior angle always sum to 180°."],
                 "Extending the side forms a straight line, so the two "
                 "adjacent angles make a straight angle of 180°.",
                 ["Angles on a straight line sum to 180°."]),
    ]


def s12_recovering_ext(rng):
    if rng is None:
        a, b = 45, 65
    else:
        a = rng.randint(35, 70)
        b = rng.randint(40, 75)
        need(a + b <= 140)
    c = 180 - a - b
    ext = 180 - c
    fig = tri_fig((a, b, c), (deg(a), deg(b), "C"),
                  vertex_names=("A", "B", "C"),
                  extend_c={"label": "e"}, shared=True)
    return [
        question("ext_discover", ["Find interior angle C."], deg(c),
                 ["180° − %d° − %d° = %d°" % (a, b, c)], fig),
        question("ext_discover", ["Find the exterior angle e at C."], deg(ext),
                 ["180° − %d° = %d°" % (c, ext)], fig),
        question("ext_discover", ["Add the two remote angles A and B."],
                 deg(a + b),
                 ["%d° + %d° = %d°" % (a, b, a + b)], fig),
        question("ext_proof",
                 ["Prove in general that exterior angle e = A + B."],
                 "C = 180° − A − B, so e = 180° − C = 180° − (180° − A − B) "
                 "= A + B.",
                 ["Both C + e and C + A + B equal 180°, so e = A + B."],
                 fig),
    ]


def s13_applying_ext(rng):
    if rng is None:
        r1a, r1b = 40, 75
        e2, r2 = 128, 58
        e3 = 116
        e4, wrong = 130, 65
    else:
        r1a = rng.randint(32, 68)
        r1b = rng.randint(38, 74)
        need(r1a + r1b <= 142)
        e2 = rng.randint(105, 145)
        r2 = rng.randint(35, e2 - 35)
        e3 = rng.randrange(96, 144, 2)
        e4 = rng.randrange(110, 148, 2)
        wrong = e4 // 2
    return [
        question("ext_apply", ["Find the exterior angle x."], deg(r1a + r1b),
                 ["%d° + %d° = %d°" % (r1a, r1b, r1a + r1b)],
                 tri_fig((r1a, r1b, 180 - r1a - r1b),
                         (deg(r1a), deg(r1b), None),
                         extend_c={"label": "x"})),
        question("ext_apply", ["Find the missing remote interior angle x."],
                 deg(e2 - r2),
                 ["%d° − %d° = %d°" % (e2, r2, e2 - r2)],
                 tri_fig((r2, e2 - r2, 180 - e2), (deg(r2), "x", None),
                         extend_c={"label": deg(e2)})),
        question("ext_apply",
                 ["The two remote interior angles are equal and the exterior "
                  "angle is %d°." % e3, "Find each remote angle x."],
                 "%d° each." % (e3 // 2),
                 ["%d° ÷ 2 = %d°" % (e3, e3 // 2)],
                 tri_fig((e3 // 2, e3 // 2, 180 - e3), ("x", "x", None),
                         ticks=(1, 2), extend_c={"label": deg(e3)})),
        question("error",
                 ["A triangle has an exterior angle of %d°." % e4,
                  "A student claims the adjacent interior angle is %d°."
                  % wrong, "Explain the error and find the correct angle."],
                 "Incorrect — adjacent interior and exterior sum to 180°, so "
                 "the interior angle is %d°." % (180 - e4),
                 ["180° − %d° = %d° (the student halved %d° instead)."
                  % (e4, 180 - e4, e4)],
                 tri_fig((60, e4 - 60, 180 - e4), (None, None, "x"),
                         extend_c={"label": deg(e4)})),
    ]


# ---- Section 04: Quadrilaterals and algebra (Stages 14-18) ------------

def s14_two_triangles(rng):
    if rng is None:
        q3 = (70, 85, 110)
        q4 = 125
    else:
        a = rng.randint(60, 95)
        b = rng.randint(70, 105)
        c = rng.randint(85, 125)
        need(55 <= 360 - a - b - c <= 130)
        q3 = (a, b, c)
        q4 = rng.randint(105, 145)
    x3 = 360 - sum(q3)
    x4 = 360 - 180 - q4
    return [
        question("quad_sum",
                 ["Draw one diagonal inside a convex quadrilateral.",
                  "How many triangles does it split the quadrilateral into?"],
                 "Two triangles.",
                 ["One diagonal joins two opposite vertices, forming two "
                  "triangles."],
                 quad_fig("convex", (80, 100, 85, 95), ("", "", "", "")),
                 worked=quad_fig("convex", (80, 100, 85, 95),
                                 ("", "", "", ""), diagonal=True)),
        question("quad_sum",
                 ["Use the two triangles to find the sum of the interior "
                  "angles of any quadrilateral."],
                 "360°",
                 ["2 × 180° = 360°."]),
        question("quad_sum", ["Find x."], deg(x3),
                 ["%d° + %d° + %d° = %d°; 360° − %d° = %d°"
                  % (q3[0], q3[1], q3[2], sum(q3), sum(q3), x3)],
                 quad_fig("convex", (q3[0], q3[1], q3[2], x3),
                          (deg(q3[0]), deg(q3[1]), deg(q3[2]), "x"))),
        question("quad_sum", ["Find x."], deg(x4),
                 ["90° + 90° + %d° = %d°; 360° − %d° = %d°"
                  % (q4, 180 + q4, 180 + q4, x4)],
                 quad_fig("convex", (90, 90, q4, x4),
                          ("90°", "90°", deg(q4), "x"))),
    ]


def s15_special_quads(rng):
    if rng is None:
        p1, t2a, t2b, ka, kc, rh = 72, 62, 74, 80, 110, 120
    else:
        p1 = rng.randint(52, 82)
        t2a = rng.randint(52, 80)
        t2b = rng.randint(52, 82)
        need(t2a != t2b)
        ka = rng.randrange(60, 100, 2)
        kc = rng.randrange(90, 130, 2)
        need((360 - ka - kc) % 2 == 0 and 50 <= (360 - ka - kc) // 2 <= 125)
        rh = rng.randrange(104, 140, 2)
    kb = (360 - ka - kc) // 2
    return [
        question("quad_special",
                 ["A parallelogram has one angle of %d°. Find the remaining "
                  "three angles." % p1],
                 "%d°, %d°, %d°." % (180 - p1, p1, 180 - p1),
                 ["Co-interior angles sum to 180°; opposite angles are equal."],
                 quad_fig("parallelogram", (p1, 180 - p1, p1, 180 - p1),
                          (deg(p1), "a", "b", "c"))),
        question("quad_special",
                 ["A trapezium has parallel top and bottom edges and lower "
                  "angles %d° and %d°." % (t2a, t2b),
                  "Find the two upper angles."],
                 "%d° and %d°." % (180 - t2a, 180 - t2b),
                 ["180° − %d° = %d° and 180° − %d° = %d°."
                  % (t2a, 180 - t2a, t2b, 180 - t2b)],
                 quad_fig("trapezium", (t2a, t2b, 180 - t2b, 180 - t2a),
                          (deg(t2a), deg(t2b), "y", "x"))),
        question("quad_special",
                 ["Kite ABCD has AB = AD and CB = CD, with A = %d° and "
                  "C = %d°." % (ka, kc), "Find angles B and D."],
                 "B = %d°, D = %d°." % (kb, kb),
                 ["By symmetry B = D; (360° − %d° − %d°) ÷ 2 = %d°."
                  % (ka, kc, kb)],
                 quad_fig("kite", (ka, kb, kc, kb),
                          (deg(ka), "B", deg(kc), "D"),
                          vertex_names=("A", "B", "C", "D"))),
        question("quad_special",
                 ["A rhombus has an angle of %d°. A diagonal splits that "
                  "angle into two parts." % rh,
                  "Find each part and explain why they are equal."],
                 "%d° each — the diagonal is a line of symmetry (forming two "
                 "congruent isosceles triangles)." % (rh // 2),
                 ["%d° ÷ 2 = %d°." % (rh, rh // 2)],
                 quad_fig("rhombus", (180 - rh, rh, 180 - rh, rh),
                          ("", deg(rh), "", ""), diagonal=True)),
    ]


def s16_forming_equations(rng):
    if rng is None:
        k1 = (1, 2, 3)
        c2 = 30
        c3 = 20
        k4 = (1, 2, 3, 4)
    else:
        k1 = rng.choice(((1, 2, 3), (1, 1, 4), (1, 2, 6), (2, 3, 4)))
        c2 = rng.choice((15, 24, 30, 36, 45))
        c3 = rng.choice((20, 28, 36, 44))
        k4 = rng.choice(((1, 2, 3, 4), (1, 2, 2, 3), (1, 2, 4, 5), (2, 3, 4, 6)))

    x1 = 180 // sum(k1)
    x2 = (180 - c2) // 3
    x3 = (180 - c3) // 4
    x4 = 360 // sum(k4)
    need(360 % sum(k4) == 0)
    need(all(0 < k * x4 < 180 for k in k4))

    check_linear("+".join("%d*x" % k for k in k1), "180", x1)
    check_linear("x + x + x + %d" % c2, "180", x2)
    check_linear("x + x + %d + 2*x" % c3, "180", x3)
    check_linear("+".join("%d*x" % k for k in k4), "360", x4)

    l1 = tuple(lin_expr(k, 0) for k in k1)
    l4 = tuple(lin_expr(k, 0) for k in k4)
    return [
        question("tri_algebra",
                 ["A triangle has angles %s, %s and %s." % l1,
                  "Find x and all three angles."],
                 "x = %d; angles %d°, %d°, %d°."
                 % (x1, k1[0] * x1, k1[1] * x1, k1[2] * x1),
                 ["%dx = 180, so x = %d." % (sum(k1), x1)],
                 tri_fig((k1[0] * x1, k1[1] * x1, k1[2] * x1), l1)),
        question("tri_algebra",
                 ["An isosceles triangle has base angles x and apex angle "
                  "x + %d." % c2, "Find x and all three angles."],
                 "x = %d; angles %d°, %d°, %d°." % (x2, x2, x2, x2 + c2),
                 ["3x + %d = 180 gives x = %d." % (c2, x2)],
                 tri_fig((x2 + c2, x2, x2), ("x + %d" % c2, "x", "x"),
                         ticks=(0, 2))),
        question("tri_algebra",
                 ["A triangle has angles x, x + %d and 2x." % c3,
                  "Find x and all three angles."],
                 "x = %d; angles %d°, %d°, %d°." % (x3, x3, x3 + c3, 2 * x3),
                 ["4x + %d = 180 gives x = %d." % (c3, x3)],
                 tri_fig((x3, x3 + c3, 2 * x3), ("x", "x + %d" % c3, "2x"))),
        question("quad_algebra",
                 ["A quadrilateral has angles %s, %s, %s and %s." % l4,
                  "Find x and all four angles."],
                 "x = %d; angles %d°, %d°, %d°, %d°."
                 % (x4, k4[0] * x4, k4[1] * x4, k4[2] * x4, k4[3] * x4),
                 ["%dx = 360, so x = %d." % (sum(k4), x4)],
                 quad_fig("convex", tuple(k * x4 for k in k4), l4)),
    ]


def s17_what_can_we_find(rng):
    if rng is None:
        a1, a2, d3 = 40, 60, 32
    else:
        a1 = rng.randrange(36, 84, 2)
        a2 = rng.randrange(45, 85, 5)
        d3 = rng.randint(24, 62)
    b1 = (180 - a1) // 2
    ext1 = 180 - b1
    comp3 = 90 - d3
    return [
        question("tri_explore",
                 ["Isosceles triangle ABC has AB = AC and apex angle A = %d°."
                  % a1, "Find both base angles and their exterior angles."],
                 "Base angles %d° each; exterior angles %d° each."
                 % (b1, ext1),
                 ["(180° − %d°) ÷ 2 = %d°; exterior = 180° − %d° = %d°."
                  % (a1, b1, b1, ext1)],
                 tri_fig((a1, b1, b1), (deg(a1), "B", "C"),
                         vertex_names=("A", "B", "C"), ticks=(0, 2),
                         extend_c={"label": "e"})),
        question("tri_explore",
                 ["A triangle has one angle of %d° and no other information."
                  % a2, "What can you establish about the other two angles?"],
                 "They sum to %d°, but their individual values cannot be "
                 "determined." % (180 - a2),
                 ["180° − %d° = %d°." % (a2, 180 - a2)],
                 tri_fig((a2, 60, 120 - a2), (deg(a2), "?", "?"))),
        question("tri_explore",
                 ["Rectangle ABCD has diagonal AC with angle BAC = %d°." % d3,
                  "Find angles CAD, ACB and ACD."],
                 "CAD = %d°, ACB = %d°, ACD = %d°." % (comp3, comp3, d3),
                 ["Corner A is 90° so CAD = 90° − %d° = %d°; alternate "
                  "angles give ACD = %d° and ACB = %d°."
                  % (d3, comp3, d3, comp3)],
                 quad_fig("rectangle_diag", (90, 90, 90, 90),
                          ("", "", "", ""), diagonal=True,
                          diag_labels={"BAC": deg(d3)},
                          vertex_names=("A", "B", "C", "D"))),
        question("tri_explore",
                 ["Two triangles share one side of unknown length.",
                  "Does that alone mean any of their angles must be equal?"],
                  "No. An equilateral triangle and a right-angled isosceles "
                  "triangle can share a side. Their angles are 60°, 60°, 60° "
                  "and 45°, 45°, 90°, so none match.",
                  ["One counterexample is enough to disprove the claim."]),
    ]


def s18_review(rng):
    if rng is None:
        a1 = 74
        e2, r2 = 118, 39
        b3, c3, x3 = 10, -10, 30
        amb4 = 40
    else:
        a1 = rng.randrange(44, 108, 2)
        e2 = rng.randint(104, 146)
        r2 = rng.randint(32, e2 - 35)
        # Choose the solution first, then balance the two constants.
        # Keep the third expression a subtraction with a positive angle.
        x3 = rng.randint(27, 35)
        b3 = rng.choice((10, 15, 20, 25))
        c3 = 180 - 6 * x3 - b3
        need(c3 < 0 and 3 * x3 + c3 >= 30)
        # At 60 degrees the apex and base cases coincide.
        amb4 = rng.choice(tuple(a for a in range(34, 78, 2) if a != 60))

    base1 = (180 - a1) // 2
    rem2 = e2 - r2
    check_linear("x + %d + 2*x + 3*x - %d" % (b3, -c3), "180", x3)
    ang3 = (x3 + b3, 2 * x3, 3 * x3 + c3)
    b4_as_apex = (180 - amb4) // 2
    a4_as_base = 180 - 2 * amb4
    return [
        question("tri_review",
                 ["An isosceles triangle has apex angle %d°. Find each base "
                  "angle." % a1],
                 "%d° each." % base1,
                 ["(180° − %d°) ÷ 2 = %d°." % (a1, base1)],
                 tri_fig((a1, base1, base1), (deg(a1), "x", "x"),
                         ticks=(0, 2))),
        question("tri_review",
                 ["A triangle has exterior angle %d° and one remote interior "
                  "angle %d°." % (e2, r2), "Find the other remote angle."],
                 deg(rem2),
                 ["%d° − %d° = %d°." % (e2, r2, rem2)],
                 tri_fig((r2, rem2, 180 - e2), (deg(r2), "x", None),
                         extend_c={"label": deg(e2)})),
        question("tri_review",
                 ["A triangle has angles x + %d, 2x and 3x − %d."
                  % (b3, -c3), "Find x and all three angles."],
                 "x = %d; angles %d°, %d°, %d°." % (x3, ang3[0], ang3[1], ang3[2]),
                  ["%s = 180, so 6x = %d and x = %d."
                   % (lin_expr(6, b3 + c3), 6 * x3, x3)],
                 tri_fig(ang3, ("x + %d" % b3, "2x", "3x − %d" % (-c3)))),
        question("tri_review",
                 ["An isosceles triangle has one angle of %d°." % amb4,
                  "Find all possible sets of three angles."],
                 "%d°, %d°, %d° (if %d° is the apex) or %d°, %d°, %d° (if "
                 "%d° is a base angle)."
                 % (amb4, b4_as_apex, b4_as_apex, amb4,
                    amb4, amb4, a4_as_base, amb4),
                 ["Case 1 (apex %d°): (180° − %d°) ÷ 2 = %d°."
                  % (amb4, amb4, b4_as_apex),
                  "Case 2 (base %d°): 180° − 2 × %d° = %d°."
                  % (amb4, amb4, a4_as_base)]),
    ]


# ---- Assembly ---------------------------------------------------------

BUILDERS = (
    s01_corners, s02_why_180, s03_third_angle, s04_right_triangles,
    s05_two_copies, s06_recovering_halves, s07_base_known, s08_apex_known,
    s09_which_equal, s10_equilateral,
    s11_extending, s12_recovering_ext, s13_applying_ext,
    s14_two_triangles, s15_special_quads, s16_forming_equations,
    s17_what_can_we_find, s18_review,
)

signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "angles.triangles", BUILDERS, plan.STAGES, seed, plan.expected_form)
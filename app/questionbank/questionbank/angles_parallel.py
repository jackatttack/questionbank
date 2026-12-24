"""Parallel Lines v1: identical crossings, angle families, F/Z/C reasons,
limitations, proving parallelism, algebra and shapes (stages 1-20).

Role: generate · Part of: questionbank/angles · Pure

Built to docs/ANGLES_PARALLEL.txt. Sector identifiers at each crossing
follow clockwise order from the acute sector above-right of a rising
transversal: 1 (acute), 2 (obtuse), 3 (acute), 4 (obtuse). Upper crossing U,
lower crossing L (and middle M for three parallel lines).

Every algebraic equation is verified with linear_model.
"""

from fractions import Fraction

from . import angles_parallel_plan as plan
from . import angles_foundations as af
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


def pfig(acute, labels=None, shaded=(), marks=True, non_parallel=False,
         rotate=0, flip=False, highlight=None, parallels=2,
         line_names=None, transversal_name=None, crossing_names=None,
         shared=False, lower_acute=None):
    fig = {
        "kind": "parallel_lines",
        "acute": acute,
        "labels": dict(labels or {}),
        "shaded": list(shaded),
        "marks": marks,
        "parallels": parallels,
    }
    if non_parallel:
        # A different lower opening defines the actual line direction.
        # Unspecified examples are illustrative counterexamples.
        if lower_acute is None:
            lower_acute = acute + 7 if acute <= 80 else acute - 7
        need(0 < lower_acute < 90 and lower_acute != acute)
        fig["non_parallel"] = True
        fig["lower_acute"] = lower_acute
    if rotate:
        fig["rotate"] = rotate
    if flip:
        fig["flip"] = True
    if highlight:
        fig["highlight"] = highlight
    if line_names:
        fig["line_names"] = list(line_names)
    if transversal_name:
        fig["transversal_name"] = transversal_name
    if crossing_names:
        fig["crossing_names"] = list(crossing_names)
    if shared:
        fig["shared"] = True
    return fig


def multi_fig(acute1, acute2, labels=None, meet_between=False,
              shaded=False, shared=False):
    fig = {
        "kind": "parallel_multi",
        "acute1": acute1,
        "acute2": acute2,
        "labels": dict(labels or {}),
        "meet_between": meet_between,
        "shaded": shaded,
    }
    if shared:
        fig["shared"] = True
    return fig


def quad_fig(shape, angles, labels):
    return {
        "kind": "parallel_quad",
        "shape": shape,
        "angles": list(angles),
        "labels": list(labels),
    }


ALL_8 = ("U1", "U2", "U3", "U4", "L1", "L2", "L3", "L4")
UPPER_4 = ("U1", "U2", "U3", "U4")


# ---- Section 03: Identical crossings (Stages 1-6) ---------------------

def s01_structure(rng):
    if rng is None:
        acute, names = 65, ("AB", "CD", "EF", "U", "L")
    else:
        acute = rng.randint(45, 76)
        names = rng.choice((
            ("AB", "CD", "EF", "U", "L"),
            ("PQ", "RS", "TU", "M", "N"),
            ("GH", "JK", "LM", "X", "Y"),
        ))
    p1, p2, tr, c1, c2 = names
    fig = pfig(acute, highlight="structure",
               line_names=(p1, p2), transversal_name=tr,
               crossing_names=(c1, c2), shared=True)
    return [
        question("parallel_structure",
                 ["Identify the two parallel lines."],
                 "%s and %s." % (p1, p2),
                 ["The matching arrows mark %s and %s as parallel." % (p1, p2)],
                 fig),
        question("parallel_structure",
                 ["Identify the transversal (the line crossing both)."],
                 tr,
                 ["Line %s crosses both parallel lines." % tr],
                 fig),
        question("parallel_structure",
                 ["Name the two intersections."],
                 "%s and %s." % (c1, c2),
                 ["%s meets %s at %s and %s at %s." % (tr, p1, c1, p2, c2)],
                 fig),
        question("parallel_structure",
                 ["Describe what is the same about the crossings at %s and %s."
                  % (c1, c2)],
                 "The two parallel lines have the same direction and the "
                 "transversal meets both at the same angle.",
                 ["Translating one crossing along the transversal lands "
                  "directly on the other."],
                 fig),
    ]


def s02_four_from_one(rng):
    if rng is None:
        acute = 65
    else:
        acute = rng.randint(34, 78)
    obtuse = 180 - acute
    fig = af.crossing_fig(0, acute, (deg(acute), "U2", "U3", "U4"),
                          shaded=(0, 1, 2, 3), shared=True)
    return [
        question("crossing_build",
                 ["Find U2."],
                 deg(obtuse),
                 ["U1 and U2 lie on a straight line: 180° − %d° = %d°"
                  % (acute, obtuse)],
                 fig),
        question("crossing_build",
                 ["Find U3 using U2."],
                 deg(acute),
                 ["U2 and U3 lie on a straight line: 180° − %d° = %d°"
                  % (obtuse, acute)],
                 fig),
        question("crossing_build",
                 ["Find U4."],
                 deg(obtuse),
                 ["U3 and U4 lie on a straight line: 180° − %d° = %d°"
                  % (acute, obtuse)],
                 fig),
        question("crossing_pattern",
                 ["Explain how one given angle was enough to find all four."],
                 "Successive adjacent angles on a straight line total 180°.",
                 ["Each straight-line step fixes the next angle around the "
                  "crossing."],
                 fig),
    ]


def s03_copying(rng):
    if rng is None:
        acute = 65
    else:
        acute = rng.randint(36, 78)
    obtuse = 180 - acute
    fig = pfig(acute,
               labels={"U1": deg(acute), "U2": deg(obtuse),
                       "U3": deg(acute), "U4": deg(obtuse),
                       "L1": "L1", "L2": "L2", "L3": "L3", "L4": "L4"},
               shaded=UPPER_4, crossing_names=("U", "L"), shared=True)
    return [
        question("parallel_copy",
                 ["Which angle at L sits in the exact same position as U1?"],
                 "L1",
                 ["Slide the upper crossing straight down the transversal "
                  "onto L."],
                 fig),
        question("parallel_copy",
                 ["Find L1."],
                 deg(acute),
                 ["Identical crossing to U: L1 = U1 = %d°." % acute],
                 fig),
        question("parallel_copy",
                 ["Find L2."],
                 deg(obtuse),
                 ["L2 = U2 = %d° (or 180° − %d°)." % (obtuse, acute)],
                 fig),
        question("parallel_copy",
                 ["Find L3 and L4."],
                 "L3 = %d°, L4 = %d°." % (acute, obtuse),
                 ["The lower crossing repeats %d°, %d°, %d°, %d°."
                  % (acute, obtuse, acute, obtuse)],
                 fig),
    ]


def s04_eight_angles(rng):
    if rng is None:
        acute = 48
    else:
        acute = rng.randint(32, 76)
    obtuse = 180 - acute
    fig = pfig(acute,
               labels={"U1": deg(acute), "U2": "U2", "U3": "U3", "U4": "U4",
                       "L1": "L1", "L2": "L2", "L3": "L3", "L4": "L4"},
               shared=True)
    return [
        question("parallel_copy",
                 ["Complete the four angles at the upper crossing (U1 to U4)."],
                 "%d°, %d°, %d°, %d°." % (acute, obtuse, acute, obtuse),
                 ["Adjacent angles on a line sum to 180°."],
                 fig),
        question("parallel_copy",
                 ["Complete the four angles at the lower crossing (L1 to L4)."],
                 "%d°, %d°, %d°, %d°." % (acute, obtuse, acute, obtuse),
                 ["The lower crossing is identical to the upper crossing."],
                 fig),
        question("parallel_families",
                 ["How many distinct angle sizes occur in the whole diagram?"],
                 "Two (%d° and %d°)." % (acute, obtuse),
                 ["Four acute angles of %d° and four obtuse angles of %d°."
                  % (acute, obtuse)],
                 fig),
        question("parallel_limit",
                 ["What would change if the given angle U1 were 90°?"],
                 "All eight angles would be 90° (only one angle size).",
                 ["180° − 90° = 90°, so acute and obtuse merge into right "
                  "angles."],
                 fig),
    ]


def s05_two_families(rng):
    if rng is None:
        a1, o3 = 38, 127
    else:
        a1 = rng.randint(28, 74)
        o3 = rng.randint(105, 154)
    o1 = 180 - a1
    a3 = 180 - o3
    return [
        question("parallel_families",
                 ["One acute angle is %d°. Identify every angle equal to it."
                  % a1],
                 "All four acute angles (U1, U3, L1, L3) are %d°." % a1,
                 ["All four green acute sectors match."],
                 pfig(a1, labels={"U1": deg(a1), "U3": "U3",
                                  "L1": "L1", "L3": "L3"},
                      shaded=ALL_8)),
        question("parallel_families",
                 ["In the same diagram (acute angle %d°), find the size of "
                  "every obtuse angle." % a1],
                 "%d° (all four obtuse angles)." % o1,
                 ["180° − %d° = %d°" % (a1, o1)]),
        question("parallel_families",
                 ["One obtuse angle is %d°. Find the size of every acute "
                  "angle." % o3],
                 "%d° (all four acute angles)." % a3,
                 ["180° − %d° = %d°" % (o3, a3)],
                 pfig(a3, labels={"U2": deg(o3), "L1": "x"}, shaded=ALL_8)),
        question("parallel_families",
                 ["Explain why any acute angle and any obtuse angle on this "
                  "transversal total 180°."],
                 "All acute angles are equal, all obtuse angles are equal, "
                 "and an adjacent pair on a straight line sums to 180°.",
                 ["Every acute-obtuse pair has the same sum as an adjacent "
                  "pair."]),
    ]


def s06_no_colour(rng):
    if rng is None:
        a1, o2, o3, a4 = 71, 114, 142, 59
        rots = (0, 20, -25, 90)
    else:
        a1 = rng.randint(35, 78)
        o2 = rng.randint(104, 152)
        o3 = rng.randint(106, 155)
        a4 = rng.randint(32, 76)
        rots = (0, rng.choice((20, -20, 90)),
                rng.choice((-25, 30, 90)), rng.choice((90, -30, 25)))
    return [
        question("parallel_find", ["Find x."], deg(a1),
                 ["Both are acute on the same transversal: x = %d°." % a1],
                 pfig(a1, labels={"U3": deg(a1), "L1": "x"}, rotate=rots[0])),
        question("parallel_find", ["Find x."], deg(180 - o2),
                 ["Acute and obtuse on the same transversal: 180° − %d° = %d°."
                  % (o2, 180 - o2)],
                 pfig(180 - o2, labels={"L2": deg(o2), "U1": "x"},
                      rotate=rots[1])),
        question("parallel_find", ["Find x."], deg(o3),
                 ["Both are obtuse on the same transversal: x = %d°." % o3],
                 pfig(180 - o3, labels={"U4": deg(o3), "L2": "x"},
                      rotate=rots[2], flip=True)),
        question("parallel_find", ["Find x."], deg(180 - a4),
                 ["180° − %d° = %d°." % (a4, 180 - a4)],
                 pfig(a4, labels={"L3": deg(a4), "U2": "x"}, rotate=rots[3])),
    ]


# ---- Section 04: Naming the relationships (Stages 7-11) ---------------

def s07_corresponding(rng):
    if rng is None:
        a1, o2, a3 = 65, 118, 42
    else:
        a1 = rng.randint(35, 78)
        o2 = rng.randint(105, 150)
        a3 = rng.randint(30, 75)
    return [
        question("corresponding", ["Find x."], deg(a1),
                 ["Corresponding angles are equal: x = %d°." % a1],
                 pfig(a1, labels={"U1": deg(a1), "L1": "x"},
                      shaded=("U1", "L1"), highlight="F")),
        question("corresponding", ["Find x."], deg(o2),
                 ["Corresponding angles are equal: x = %d°." % o2],
                 pfig(180 - o2, labels={"U2": deg(o2), "L2": "x"},
                      shaded=("U2", "L2"))),
        question("corresponding", ["Find x."], deg(a3),
                 ["Corresponding angles are equal: x = %d°." % a3],
                 pfig(a3, labels={"L3": deg(a3), "U3": "x"},
                      shaded=("L3", "U3"), rotate=15)),
        question("parallel_reason",
                 ["Explain why corresponding angles on parallel lines are "
                  "equal."],
                 "They sit in the same relative position at two identical "
                 "crossings.",
                 ["Sliding one crossing along the transversal maps one angle "
                  "directly onto the other."]),
    ]


def s08_alternate(rng):
    if rng is None:
        a1, o2, a3 = 56, 128, 73
    else:
        a1 = rng.randint(34, 76)
        o2 = rng.randint(108, 152)
        a3 = rng.randint(32, 78)
    return [
        question("alternate", ["Find x."], deg(a1),
                 ["Alternate angles are equal: x = %d°." % a1],
                 pfig(a1, labels={"U3": deg(a1), "L1": "x"},
                      shaded=("U3", "L1"), highlight="Z")),
        question("alternate", ["Find x."], deg(o2),
                 ["Alternate angles are equal: x = %d°." % o2],
                 pfig(180 - o2, labels={"U2": deg(o2), "L4": "x"},
                      shaded=("U2", "L4"))),
        question("alternate", ["Find x."], deg(a3),
                 ["Alternate angles are equal: x = %d°." % a3],
                 pfig(a3, labels={"L1": deg(a3), "U3": "x"},
                      shaded=("L1", "U3"), rotate=-20)),
        question("parallel_reason",
                 ["Explain why alternate angles are equal using a "
                  "corresponding pair and vertically opposite angles."],
                 "U3 equals U1 (vertically opposite), and U1 equals L1 "
                 "(corresponding), so U3 = L1.",
                 ["Two equality steps connect the alternate pair."]),
    ]


def s09_co_interior(rng):
    if rng is None:
        a1, o2, o3 = 62, 134, 107
    else:
        a1 = rng.randint(34, 78)
        o2 = rng.randint(106, 152)
        o3 = rng.randint(102, 148)
    return [
        question("co_interior", ["Find x."], deg(180 - a1),
                 ["Co-interior angles sum to 180°: 180° − %d° = %d°."
                  % (a1, 180 - a1)],
                 pfig(a1, labels={"U3": deg(a1), "L4": "x"},
                      shaded=("U3", "L4"))),
        question("co_interior", ["Find x."], deg(180 - o2),
                 ["Co-interior angles sum to 180°: 180° − %d° = %d°."
                  % (o2, 180 - o2)],
                 pfig(180 - o2, labels={"U2": deg(o2), "L1": "x"},
                      shaded=("U2", "L1"), highlight="C")),
        question("co_interior", ["Find x."], deg(180 - o3),
                 ["Co-interior angles sum to 180°: 180° − %d° = %d°."
                  % (o3, 180 - o3)],
                 pfig(180 - o3, labels={"L4": deg(o3), "U3": "x"},
                      shaded=("L4", "U3"), rotate=20)),
        question("parallel_reason",
                 ["Explain why co-interior angles sum to 180° using a "
                  "corresponding angle and a straight line."],
                 "L1 equals U1 (corresponding), and U1 + U2 = 180° on a "
                 "straight line, so L1 + U2 = 180°.",
                 ["Replace one angle with its corresponding partner on the "
                  "straight line."]),
    ]


def s10_naming_reason(rng):
    acute = 64 if rng is None else rng.randint(45, 76)
    r3 = 0 if rng is None else rng.choice((0, 25, -20))
    r4 = 0 if rng is None else rng.choice((0, 90, 20))
    return [
        question("parallel_name",
                 ["Name the relationship between angles a and b."],
                 "Corresponding angles (equal).",
                 ["Same relative position at each crossing."],
                 pfig(acute, labels={"U1": "a", "L1": "b"},
                      shaded=("U1", "L1"), highlight="F")),
        question("parallel_name",
                 ["Name the relationship between angles a and b."],
                 "Alternate angles (equal).",
                 ["Opposite sides of the transversal between the parallels."],
                 pfig(acute, labels={"U3": "a", "L1": "b"},
                      shaded=("U3", "L1"), highlight="Z")),
        question("parallel_name",
                 ["Name the relationship between angles a and b."],
                 "Co-interior angles (sum to 180°).",
                 ["Same side of the transversal between the parallels."],
                 pfig(acute, labels={"U2": "a", "L1": "b"},
                      shaded=("U2", "L1"), rotate=r3)),
        question("parallel_name",
                 ["Name the relationship between angles a and b."],
                 "Vertically opposite angles (equal).",
                 ["Opposite each other at the same crossing."],
                 pfig(acute, labels={"U1": "a", "U3": "b"},
                      shaded=("U1", "U3"), rotate=r4)),
    ]


def s11_finding_reasons(rng):
    if rng is None:
        a1, o2, a3, a4 = 54, 119, 43, 68
    else:
        a1 = rng.randint(32, 78)
        o2 = rng.randint(104, 152)
        a3 = rng.randint(30, 76)
        a4 = rng.randint(34, 78)
    return [
        question("parallel_reason", ["Find x and give a reason."],
                 "%d° (corresponding angles are equal)." % a1,
                 ["Same position at both parallel crossings."],
                 pfig(a1, labels={"U1": deg(a1), "L1": "x"})),
        question("parallel_reason", ["Find x and give a reason."],
                 "%d° (alternate angles are equal)." % o2,
                 ["Opposite sides of the transversal between the parallels."],
                 pfig(180 - o2, labels={"U2": deg(o2), "L4": "x"}, rotate=15)),
        question("parallel_reason", ["Find x and give a reason."],
                 "%d° (co-interior angles sum to 180°)." % (180 - a3),
                 ["180° − %d° = %d°." % (a3, 180 - a3)],
                 pfig(a3, labels={"U3": deg(a3), "L4": "x"}, rotate=-15)),
        question("parallel_reason", ["Find x and give a reason."],
                 "%d° (corresponding angle is %d°, then angles on a straight "
                 "line sum to 180°)." % (180 - a4, a4),
                 ["U1 = %d° (corresponding), then U4 = 180° − %d° = %d°."
                  % (a4, a4, 180 - a4)],
                 pfig(a4, labels={"L1": deg(a4), "U4": "x"})),
    ]


# ---- Section 05: Investigating limitations (Stages 12-14) -------------

def s12_does_rule_apply(rng):
    a1 = 62 if rng is None else rng.randint(36, 78)
    a2 = 62 if rng is None else rng.randint(40, 76)
    return [
        question("parallel_limit",
                 ["The two lines are marked parallel. Find x."],
                 "%d° (corresponding angles on parallel lines are equal)." % a1,
                 ["Parallel arrows confirm the crossings are identical."],
                 pfig(a1, labels={"U1": deg(a1), "L1": "x"}, marks=True)),
        question("parallel_limit",
                 ["No parallel information is given. Can you find x?"],
                 "No — equality cannot be inferred without knowing the lines "
                 "are parallel.",
                 ["Without parallel lines, the two crossings need not match."],
                 pfig(a2, labels={"U1": deg(a2), "L1": "x"},
                      marks=False, non_parallel=True)),
        question("parallel_limit",
                 ["Two parallel lines are crossed by a perpendicular "
                  "transversal.", "Find all eight angles."],
                 "All eight angles are 90°.",
                 ["A perpendicular transversal makes 90° at every sector."],
                 pfig(90, labels={"U1": "90°"}, marks=True)),
        question("parallel_limit",
                 ["A student claims that any two lines crossed by a third "
                  "line produce equal corresponding angles.",
                  "Explain what condition is missing."],
                 "The two lines must be parallel; if they tilt toward each "
                 "other, the corresponding angles are different.",
                 ["Draw two lines that meet: the transversal crosses them at "
                  "different angles."]),
    ]


def s13_multi_transversal(rng):
    if rng is None:
        a1, a2 = 40, 65
    else:
        a1 = rng.randrange(32, 56, 2)
        a2 = rng.randrange(a1 + 16, 80, 2)
    o1, o2 = 180 - a1, 180 - a2
    fig = multi_fig(a1, a2, labels={"T1_U1": deg(a1), "T2_U1": deg(a2)},
                    shaded=True, shared=True)
    return [
        question("multi_transversal",
                 ["Find the obtuse angles on the first transversal."],
                 deg(o1),
                 ["180° − %d° = %d°" % (a1, o1)],
                 fig),
        question("multi_transversal",
                 ["Find the obtuse angles on the second transversal."],
                 deg(o2),
                 ["180° − %d° = %d°" % (a2, o2)],
                 fig),
        question("multi_transversal",
                 ["Are all acute angles in the diagram equal?"],
                 "No — %d° and %d° are different." % (a1, a2),
                 ["Each transversal has its own acute angle."],
                 fig),
        question("multi_transversal",
                 ["Explain why the 'all acute angles are equal' shortcut "
                  "needs qualification."],
                 "It applies separately to each transversal crossing the "
                 "parallel lines.",
                 ["Different transversals meet the parallel lines at "
                  "different angles."],
                 fig),
    ]


def s14_prove_parallel(rng):
    if rng is None:
        a1, o2, a3, bad_o = 64, 115, 73, 108
    else:
        a1 = rng.randint(36, 78)
        o2 = rng.randint(105, 148)
        a3 = rng.randint(42, 78)
        bad_o = 180 - a3 + rng.choice((-3, -2, 2, 3, 4))
    o3 = 180 - a3
    return [
        question("prove_parallel",
                 ["Are the two lines parallel? Give a reason."],
                 "Yes — corresponding angles are equal (%d° = %d°)." % (a1, a1),
                 ["Equal corresponding angles guarantee parallel lines."],
                 pfig(a1, labels={"U1": deg(a1), "L1": deg(a1)}, marks=False)),
        question("prove_parallel",
                 ["Are the two lines parallel? Give a reason."],
                 "Yes — alternate angles are equal (%d° = %d°)." % (o2, o2),
                 ["Equal alternate angles guarantee parallel lines."],
                 pfig(180 - o2, labels={"U2": deg(o2), "L4": deg(o2)},
                      marks=False)),
        question("prove_parallel",
                 ["Are the two lines parallel? Give a reason."],
                 "Yes — co-interior angles sum to 180° (%d° + %d° = 180°)."
                 % (a3, o3),
                 ["%d° + %d° = 180°." % (a3, o3)],
                 pfig(a3, labels={"U3": deg(a3), "L4": deg(o3)}, marks=False)),
        question("prove_parallel",
                 ["Are the two lines parallel? Give a reason."],
                 "No — co-interior angles sum to %d°, not 180°." % (a3 + bad_o),
                 ["%d° + %d° = %d° ≠ 180°." % (a3, bad_o, a3 + bad_o)],
                 pfig(a3, labels={"U3": deg(a3), "L4": deg(bad_o)},
                      marks=False, non_parallel=True,
                      lower_acute=180 - bad_o)),
    ]


# ---- Section 06: Algebra and connections (Stages 15-20) ---------------


def algebra_figure(relationship, first_angle, first_label, second_label):
    """Place algebra on sectors whose actual openings match the solution.

    Sector numbering follows angles_scene._sector_angles. Sectors 1 and
    3 are acute, 2 and 4 obtuse. The sector pair also preserves the
    intended relationship when the first angle exceeds 90 degrees.
    """
    need(0 < first_angle < 180)
    acute = min(first_angle, 180 - first_angle)
    pairs = {
        "corresponding": (("U1", "L1"), ("U2", "L2")),
        "alternate": (("U3", "L1"), ("U2", "L4")),
        "co-interior": (("U3", "L4"), ("U2", "L1")),
    }
    first, second = pairs[relationship][int(first_angle > 90)]
    return pfig(acute, labels={first: first_label, second: second_label})


def s15_writing_equations(rng):
    if rng is None:
        c1, m2, c2, m3, c3, a4, b4, c4, d4 = 68, 3, 75, 2, 70, 3, 5, 5, -15
    else:
        c1 = rng.randrange(40, 80, 2)
        m2 = rng.choice((2, 3, 4))
        c2 = m2 * rng.randrange(18, 32, 2)
        m3 = rng.choice((2, 3))
        c3 = rng.randrange(50, 110, 5)
        a4, c4 = rng.choice(((3, 5), (2, 4), (3, 6)))
        x4 = rng.randrange(10, 24, 2)
        b4 = rng.randrange(4, 16, 2)
        d4 = a4 * x4 + b4 - c4 * x4
        need(d4 < 0)

    check_linear("x", str(c1), c1)
    check_linear("%d*x" % m2, str(c2), Fraction(c2, m2))
    check_linear("%d*x + %d" % (m3, c3), "180", Fraction(180 - c3, m3))
    check_linear(lin_source(a4, b4), lin_source(c4, d4),
                 Fraction(b4 - d4, c4 - a4))
    e4a, e4b = lin_expr(a4, b4), lin_expr(c4, d4)
    return [
        question("parallel_equation",
                 ["Write an equation for x from the corresponding angles."],
                 "x = %d" % c1,
                 ["Corresponding angles on parallel lines are equal."],
                 algebra_figure("corresponding", c1, "x", deg(c1))),
        question("parallel_equation",
                 ["Write an equation for x from the alternate angles."],
                 "%dx = %d" % (m2, c2),
                 ["Alternate angles on parallel lines are equal."],
                 algebra_figure("alternate", c2, lin_expr(m2, 0), deg(c2))),
        question("parallel_equation",
                 ["Write an equation for x from the co-interior angles."],
                 "%dx + %d = 180" % (m3, c3),
                 ["Co-interior angles on parallel lines sum to 180°."],
                 algebra_figure("co-interior", 180 - c3,
                                lin_expr(m3, 0), deg(c3))),
        question("parallel_equation",
                 ["Write an equation for x from the corresponding angles."],
                 "%s = %s" % (e4a, e4b),
                 ["Corresponding angles on parallel lines are equal."],
                 algebra_figure("corresponding",
                                a4 * ((b4 - d4) // (c4 - a4)) + b4,
                                e4a, e4b)),
    ]


def s16_solving_equal(rng):
    if rng is None:
        m1, c1 = 2, 84
        a2, b2, c2 = 3, 5, 80
        a3, b3, c3, d3, x3 = 4, 8, 6, -12, 10
        a4, b4, c4, d4, x4 = 5, -10, 2, 35, 15
    else:
        m1 = rng.choice((2, 3, 4))
        x1 = rng.randrange(18, 42, 2)
        c1 = m1 * x1
        need(36 <= c1 <= 150)
        a2 = rng.choice((2, 3, 4))
        x2 = rng.randrange(15, 32, 5)
        b2 = rng.randrange(5, 20, 5)
        c2 = a2 * x2 + b2
        need(40 <= c2 <= 145)
        a3, c3 = rng.choice(((3, 5), (4, 6), (2, 5)))
        x3 = rng.randrange(8, 22, 2)
        b3 = rng.randrange(4, 18, 2)
        d3 = a3 * x3 + b3 - c3 * x3
        need(30 <= a3 * x3 + b3 <= 150 and d3 != 0)
        a4, c4 = rng.choice(((5, 2), (4, 1), (6, 3)))
        x4 = rng.randrange(12, 26, 1)
        b4 = -rng.randrange(5, 20, 5)
        d4 = a4 * x4 + b4 - c4 * x4
        need(35 <= a4 * x4 + b4 <= 150 and d4 > 0)

    x1 = c1 // m1
    x2 = (c2 - b2) // a2
    ang3 = a3 * x3 + b3
    ang4 = a4 * x4 + b4
    check_linear("%d*x" % m1, str(c1), x1)
    check_linear(lin_source(a2, b2), str(c2), x2)
    check_linear(lin_source(a3, b3), lin_source(c3, d3), x3)
    check_linear(lin_source(a4, b4), lin_source(c4, d4), x4)

    e2 = lin_expr(a2, b2)
    e3a, e3b = lin_expr(a3, b3), lin_expr(c3, d3)
    e4a, e4b = lin_expr(a4, b4), lin_expr(c4, d4)
    return [
        question("parallel_solve",
                 ["Alternate angles are %dx and %d°. Find x and the angle."
                  % (m1, c1)],
                 "x = %d, angle %d°." % (x1, c1),
                 ["%dx = %d, so x = %d." % (m1, c1, x1)],
                 algebra_figure("alternate", c1, lin_expr(m1, 0), deg(c1))),
        question("parallel_solve",
                 ["Corresponding angles are %s and %d°. Find x and the angle."
                  % (e2, c2)],
                 "x = %d, angle %d°." % (x2, c2),
                 ["%s = %d gives %dx = %d, so x = %d."
                  % (e2, c2, a2, c2 - b2, x2)],
                 algebra_figure("corresponding", c2, e2, deg(c2))),
        question("parallel_solve",
                 ["Alternate angles are %s and %s. Find x and the angle."
                  % (e3a, e3b)],
                 "x = %d, angle %d°." % (x3, ang3),
                 ["%s = %s gives x = %d; substitute: %d°."
                  % (e3a, e3b, x3, ang3)],
                 algebra_figure("alternate", ang3, e3a, e3b)),
        question("parallel_solve",
                 ["Corresponding angles are %s and %s. Find x and the angle."
                  % (e4a, e4b)],
                 "x = %d, angle %d°." % (x4, ang4),
                 ["%s = %s gives x = %d; substitute: %d°."
                  % (e4a, e4b, x4, ang4)],
                 algebra_figure("corresponding", ang4, e4a, e4b)),
    ]


def s17_solving_supplementary(rng):
    if rng is None:
        k1 = 2
        b2, d2, x2 = 20, 40, 60
        a3, b3, c3, d3, x3 = 3, -5, 2, 10, 35
        a4, b4, c4, d4, x4 = 4, 15, 2, 9, 26
    else:
        k1 = rng.choice((2, 3, 4, 5))
        x2 = rng.randrange(45, 75, 5)
        b2 = rng.randrange(10, 30, 5)
        d2 = 180 - 2 * x2 - b2
        need(d2 > 0)
        a3, c3 = rng.choice(((3, 2), (4, 1), (3, 3)))
        x3 = rng.randrange(20, 40, 5)
        b3 = -rng.randrange(5, 16, 5)
        d3 = 180 - (a3 + c3) * x3 - b3
        need(5 <= d3 <= 35)
        need(30 <= a3 * x3 + b3 <= 150 and 30 <= c3 * x3 + d3 <= 150)
        a4, c4 = rng.choice(((4, 2), (3, 2), (5, 1)))
        x4 = rng.randrange(18, 30, 2)
        b4 = rng.randrange(6, 20, 3)
        d4 = 180 - (a4 + c4) * x4 - b4
        need(3 <= d4 <= 30)
        need(30 <= a4 * x4 + b4 <= 150 and 30 <= c4 * x4 + d4 <= 150)

    x1 = 180 // (k1 + 1)
    ang2a, ang2b = x2 + b2, x2 + d2
    ang3a, ang3b = a3 * x3 + b3, c3 * x3 + d3
    ang4a, ang4b = a4 * x4 + b4, c4 * x4 + d4

    check_linear("x + %d*x" % k1, "180", x1)
    check_linear("x + %d + x + %d" % (b2, d2), "180", x2)
    check_linear(lin_source(a3, b3) + " + " + lin_source(c3, d3), "180", x3)
    check_linear(lin_source(a4, b4) + " + " + lin_source(c4, d4), "180", x4)

    e3a, e3b = lin_expr(a3, b3), lin_expr(c3, d3)
    e4a, e4b = lin_expr(a4, b4), lin_expr(c4, d4)
    return [
        question("parallel_solve",
                 ["Co-interior angles are x and %dx. Find x and both angles."
                  % k1],
                 "x = %d, angles %d° and %d°." % (x1, x1, k1 * x1),
                 ["%dx = 180, so x = %d." % (k1 + 1, x1)],
                 algebra_figure("co-interior", x1, "x", lin_expr(k1, 0))),
        question("parallel_solve",
                 ["Co-interior angles are x + %d and x + %d. Find x and both "
                  "angles." % (b2, d2)],
                 "x = %d, angles %d° and %d°." % (x2, ang2a, ang2b),
                 ["2x + %d = 180, so x = %d." % (b2 + d2, x2)],
                 algebra_figure("co-interior", ang2a,
                                lin_expr(1, b2), lin_expr(1, d2))),
        question("parallel_solve",
                 ["Co-interior angles are %s and %s. Find x and both angles."
                  % (e3a, e3b)],
                 "x = %d, angles %d° and %d°." % (x3, ang3a, ang3b),
                 ["%s + %s = 180 gives x = %d." % (e3a, e3b, x3)],
                 algebra_figure("co-interior", ang3a, e3a, e3b)),
        question("parallel_solve",
                 ["Co-interior angles are %s and %s. Find x and both angles."
                  % (e4a, e4b)],
                 "x = %d, angles %d° and %d°." % (x4, ang4a, ang4b),
                 ["%s + %s = 180 gives x = %d." % (e4a, e4b, x4)],
                 algebra_figure("co-interior", ang4a, e4a, e4b)),
    ]


def s18_inside_shapes(rng):
    if rng is None:
        p1, t2a, t2b, iso3 = 68, 70, 55, 62
    else:
        p1 = rng.randint(48, 80)
        t2a = rng.randint(52, 82)
        t2b = rng.randint(46, 78)
        need(t2a != t2b)
        iso3 = rng.randint(50, 78)
    return [
        question("parallel_shape",
                 ["A parallelogram has one angle of %d°." % p1,
                  "Find the remaining three angles in order."],
                 "%d°, %d°, %d°." % (180 - p1, p1, 180 - p1),
                 ["Co-interior angles between parallel sides sum to 180°."],
                 quad_fig("parallelogram",
                          (p1, 180 - p1, p1, 180 - p1),
                          (deg(p1), "a", "b", "c"))),
        question("parallel_shape",
                 ["A trapezium has parallel top and bottom edges.",
                  "The lower angles are %d° and %d°. Find the upper angles."
                  % (t2a, t2b)],
                 "%d° and %d°." % (180 - t2a, 180 - t2b),
                 ["Each side is a transversal between the parallel bases.",
                  "180° − %d° = %d° and 180° − %d° = %d°."
                  % (t2a, 180 - t2a, t2b, 180 - t2b)],
                 quad_fig("trapezium",
                          (t2a, t2b, 180 - t2b, 180 - t2a),
                          (deg(t2a), deg(t2b), "y", "x"))),
        question("parallel_shape",
                 ["An isosceles trapezium has one lower angle of %d°." % iso3,
                  "Find the remaining three angles."],
                 "%d°, %d°, %d°." % (iso3, 180 - iso3, 180 - iso3),
                 ["By symmetry the other lower angle is %d°; upper angles "
                  "are 180° − %d° = %d°." % (iso3, iso3, 180 - iso3)],
                 quad_fig("isosceles_trapezium",
                          (iso3, iso3, 180 - iso3, 180 - iso3),
                          (deg(iso3), "a", "b", "c"))),
        question("parallel_reason",
                 ["Explain why opposite angles in a parallelogram are always "
                  "equal."],
                 "Both opposite angles are co-interior with the same adjacent "
                 "angle, so both equal 180° minus that angle.",
                 ["A + B = 180° and C + B = 180°, so A = C."]),
    ]


def s19_what_can_we_find(rng):
    if rng is None:
        a1, a2, a3, b4a, b4b = 47, 52, 63, 40, 65
    else:
        a1 = rng.randint(32, 76)
        a2 = rng.randint(36, 74)
        a3 = rng.randint(38, 76)
        b4a = rng.randrange(35, 58, 5)
        b4b = rng.randrange(48, 72, 5)
        need(b4a != b4b and b4a + b4b <= 135)
    apex4 = 180 - b4a - b4b
    return [
        question("parallel_explore",
                 ["One transversal crosses two parallel lines with U1 = %d°."
                  % a1, "Find every remaining angle."],
                 "All four acute angles are %d°; all four obtuse angles are "
                 "%d°." % (a1, 180 - a1),
                 ["180° − %d° = %d°." % (a1, 180 - a1)],
                 pfig(a1, labels={"U1": deg(a1)})),
        question("parallel_explore",
                 ["Two different transversals cross two parallel lines.",
                  "Only the first transversal has a given acute angle of %d°."
                  % a2, "What can you find, and what stays undetermined?"],
                 "First transversal: %d° and %d°. Second transversal: angles "
                 "cannot be determined without more information."
                 % (a2, 180 - a2),
                 ["Parallel rules do not transfer from one transversal to a "
                  "different transversal."],
                 multi_fig(a2, 70, labels={"T1_U1": deg(a2)})),
        question("parallel_explore",
                 ["Three parallel lines are crossed by one transversal with "
                  "acute angle %d°." % a3, "Find every angle in the diagram."],
                 "Six acute angles of %d° and six obtuse angles of %d°."
                 % (a3, 180 - a3),
                 ["All three crossings are identical."],
                 pfig(a3, labels={"U1": deg(a3)}, parallels=3)),
        question("parallel_explore",
                 ["Two transversals meet between two parallel lines, forming "
                  "a triangle with base angles %d° and %d°." % (b4a, b4b),
                  "Find the apex angle and the adjacent angles at the apex "
                  "and bases."],
                 "Apex %d° (opposite %d°, adjacent %d°); base families "
                 "%d°/%d° and %d°/%d°."
                 % (apex4, apex4, 180 - apex4, b4a, 180 - b4a,
                    b4b, 180 - b4b),
                 ["Triangle sum: 180° − %d° − %d° = %d°."
                  % (b4a, b4b, apex4)],
                 multi_fig(b4a, b4b, labels={"B1": deg(b4a), "B2": deg(b4b)},
                           meet_between=True)),
    ]


def s20_review(rng):
    if rng is None:
        a1, o2 = 74, 128
        a3, b3, c3, d3, x3 = 3, 7, 5, -19, 13
        a4 = 64
    else:
        a1 = rng.randint(36, 78)
        o2 = rng.randint(106, 152)
        a3, c3 = rng.choice(((3, 5), (2, 4), (4, 6)))
        x3 = rng.randrange(10, 22, 1)
        b3 = rng.randrange(5, 17, 2)
        d3 = a3 * x3 + b3 - c3 * x3
        need(35 <= a3 * x3 + b3 <= 145 and d3 < 0)
        a4 = rng.randint(42, 76)

    ang3 = a3 * x3 + b3
    check_linear(lin_source(a3, b3), lin_source(c3, d3), x3)
    e3a, e3b = lin_expr(a3, b3), lin_expr(c3, d3)
    return [
        question("parallel_review", ["Find x and give a reason."],
                 "%d° (alternate angles on parallel lines are equal)." % a1,
                 ["Alternate angles match even when the diagram is rotated."],
                 pfig(a1, labels={"U3": deg(a1), "L1": "x"}, rotate=90)),
        question("parallel_review", ["Find x and give a reason."],
                 "%d° (co-interior angles on parallel lines sum to 180°)."
                 % (180 - o2),
                 ["180° − %d° = %d°." % (o2, 180 - o2)],
                 pfig(180 - o2, labels={"U2": deg(o2), "L1": "x"},
                      rotate=-20)),
        question("parallel_review",
                 ["Corresponding angles on parallel lines are %s and %s."
                  % (e3a, e3b), "Find x and the angle."],
                 "x = %d, angle %d°." % (x3, ang3),
                 ["%s = %s gives x = %d; angle = %d°." % (e3a, e3b, x3, ang3)],
                 algebra_figure("corresponding", ang3, e3a, e3b)),
        question("parallel_limit",
                 ["One angle is %d°. No parallel relationship is given." % a4,
                  "Can you find x? Explain."],
                 "Insufficient information — the lines are not stated to be "
                 "parallel.",
                 ["Never assume lines are parallel just because they look it."],
                 pfig(a4, labels={"U1": deg(a4), "L1": "x"},
                      marks=False, non_parallel=True)),
    ]


# ---- Assembly ---------------------------------------------------------

BUILDERS = (
    s01_structure, s02_four_from_one, s03_copying, s04_eight_angles,
    s05_two_families, s06_no_colour,
    s07_corresponding, s08_alternate, s09_co_interior, s10_naming_reason,
    s11_finding_reasons,
    s12_does_rule_apply, s13_multi_transversal, s14_prove_parallel,
    s15_writing_equations, s16_solving_equal, s17_solving_supplementary,
    s18_inside_shapes, s19_what_can_we_find, s20_review,
)

signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "angles.parallel", BUILDERS, plan.STAGES, seed, plan.expected_form)
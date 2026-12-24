"""Angle Foundations v1: turns, measurement, angle totals, one crossing and
algebra (stages 1-18).

Role: generate · Part of: questionbank/angles · Pure

Built to docs/ANGLES_FOUNDATIONS.txt. Every builder takes rng: None returns
the authored Set A; a Random gives a fresh set preserving each position's
teaching purpose.

Figures use "angle_rays" (ordered rays from a pivot in mathematical degrees:
0 = east, 90 = north, 180 = west, 270 = south; positive arc sweep is
anticlockwise, negative is clockwise) and "angle_pair" (two angle_rays side
by side). Algebraic stages verify every equation with linear_model.
"""

from fractions import Fraction
from random import Random

from . import angles_plan as plan
from . import ladder_kit
from . import linear_model


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

COMPASS = (("north", 90), ("east", 0), ("south", 270), ("west", 180))
COMPASS_SHORT = {"north": "N", "east": "E", "south": "S", "west": "W"}
TURN_NAMES = {90: "Quarter turn", 180: "Half turn",
              270: "Three-quarter turn", 360: "Full turn"}


# ---- Small shared pieces ---------------------------------------------

def need(condition):
    if not condition:
        raise ValueError("redraw")


def deg(value):
    return "%d°" % value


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


def rays_fig(rays, arcs, arm_lengths=None, ray_labels=None, measure=False,
             shared=False, title=None):
    fig = {
        "kind": "angle_rays",
        "rays": [round(r % 360, 4) for r in rays],
        "arcs": list(arcs),
    }
    if arm_lengths is not None:
        fig["arm_lengths"] = list(arm_lengths)
    if ray_labels:
        fig["ray_labels"] = list(ray_labels)
    if measure:
        fig["measure"] = True
    if shared:
        fig["shared"] = True
    if title:
        fig["title"] = title
    return fig


def arc(start, sweep, label=None, accent=True, directed=False, right=False,
        shade=None, radius=None):
    item = {"start": round(start % 360, 4), "sweep": round(sweep, 4),
            "accent": accent}
    if label is not None:
        item["label"] = str(label)
    if directed:
        item["directed"] = True
    if right:
        item["right"] = True
    if shade is not None:
        item["shade"] = shade
    if radius is not None:
        item["radius"] = radius
    return item


def pair_fig(left, right):
    return {"kind": "angle_pair", "left": left, "right": right}


def crossing_fig(base, acute, labels, shaded=(), shared=False):
    """Two straight lines crossing: four cyclic sectors A, B, C, D."""
    obtuse = 180 - acute
    rays = [base, base + acute, base + 180, base + 180 + acute]
    sweeps = (acute, obtuse, acute, obtuse)
    arcs = []
    for i, (start, sw) in enumerate(zip(rays, sweeps)):
        lbl = labels[i] if i < len(labels) else None
        if lbl is None and i not in shaded:
            continue
        shade = ("green" if i % 2 == 0 else "peach") if i in shaded else None
        arcs.append(arc(start, sw, lbl, accent=(i % 2 == 1), shade=shade))
    return rays_fig(rays, arcs, shared=shared)


def lin_expr(a, b):
    """Display string for ax + b, e.g. '3x + 10', 'x', '2x − 5'."""
    if a == 0:
        return str(b)
    head = "x" if a == 1 else "%dx" % a
    if b == 0:
        return head
    if b > 0:
        return "%s + %d" % (head, b)
    return "%s − %d" % (head, -b)


def lin_source(a, b):
    """linear_model source string for ax + b."""
    if a == 0:
        return str(b)
    head = "x" if a == 1 else "%d*x" % a
    if b == 0:
        return head
    if b > 0:
        return "%s + %d" % (head, b)
    return "%s - %d" % (head, -b)


def check_linear(left_src, right_src, expected_x):
    rec = linear_model.equation(left_src, right_src)
    need(rec["solution"]["kind"] == "unique")
    need(Fraction(rec["solution"]["value"]) == Fraction(expected_x))
    return rec


# ---- Section 01: Turns and measurement (Stages 1-7) -------------------

def s01_turns(rng):
    if rng is None:
        start_idx, cw = 0, True
    else:
        start_idx = rng.randrange(4)
        cw = rng.choice((True, False))

    direction = "clockwise" if cw else "anticlockwise"
    sign = -1 if cw else 1
    start_name, start_ang = COMPASS[start_idx]

    rows = []
    for steps, size in ((1, 90), (2, 180), (3, 270), (4, 360)):
        end_idx = (start_idx + steps) % 4 if cw else (start_idx - steps) % 4
        end_name, end_ang = COMPASS[end_idx]
        rays = [start_ang] if size == 360 else [start_ang, end_ang]
        rlabels = [{"angle": start_ang, "text": COMPASS_SHORT[start_name]}]
        if size != 360:
            rlabels.append({"angle": end_ang, "text": COMPASS_SHORT[end_name]})
        fig = rays_fig(rays, [arc(start_ang, sign * size, directed=True)],
                       ray_labels=rlabels)
        if size == 360:
            prompt = ["Face %s and turn %s until facing %s again after "
                      "exactly one revolution." % (start_name, direction, start_name)]
        else:
            prompt = ["Face %s and turn %s to %s."
                      % (start_name, direction, end_name)]
        rows.append(question("turn", prompt, TURN_NAMES[size],
                             ["%d out of 4 quarter turns." % steps], fig))
    return rows


def s02_turn_degrees(rng):
    if rng is None:
        specs = (("Half of a full turn", 1, 2),
                 ("A quarter of a full turn", 1, 4),
                 ("Three quarters of a full turn", 3, 4),
                 ("An eighth of a full turn", 1, 8))
    else:
        specs = (
            ("Half of a full turn", 1, 2),
            rng.choice((("A quarter of a full turn", 1, 4),
                        ("A third of a full turn", 1, 3),
                        ("A sixth of a full turn", 1, 6))),
            rng.choice((("Three quarters of a full turn", 3, 4),
                        ("Two thirds of a full turn", 2, 3),
                        ("Five sixths of a full turn", 5, 6))),
            rng.choice((("An eighth of a full turn", 1, 8),
                        ("A tenth of a full turn", 1, 10),
                        ("A twelfth of a full turn", 1, 12),
                        ("Three eighths of a full turn", 3, 8))),
        )
    rows = []
    for text, num, den in specs:
        ans = 360 * num // den
        fig = rays_fig([90, 90 - ans], [arc(90, -ans, directed=True)],
                       ray_labels=[{"angle": 90, "text": "start"}])
        rows.append(question(
            "turn_degrees",
            ["%s. How many degrees is this?" % text],
            deg(ans),
            ["%d/%d of 360° = %d°" % (num, den, ans)],
            fig,
        ))
    return rows


def s03_direction(rng):
    if rng is None:
        start_idx, step, given_cw = 0, 1, 140
    else:
        start_idx = rng.randrange(4)
        step = rng.choice((1, 3))
        given_cw = rng.randrange(50, 170, 5)
    start_name, start_ang = COMPASS[start_idx]
    end_idx = (start_idx + step) % 4
    end_name, end_ang = COMPASS[end_idx]
    cw_size = step * 90
    acw_size = 360 - cw_size
    rlabels = [{"angle": start_ang, "text": COMPASS_SHORT[start_name]},
               {"angle": end_ang, "text": COMPASS_SHORT[end_name]}]
    other = 360 - given_cw
    return [
        question("direction",
                 ["Turn clockwise from %s to %s. How many degrees?"
                  % (start_name, end_name)],
                 deg(cw_size),
                 ["Clockwise turn from %s to %s is %d°."
                  % (start_name, end_name, cw_size)],
                 rays_fig([start_ang, end_ang],
                          [arc(start_ang, -cw_size, directed=True)],
                          ray_labels=rlabels)),
        question("direction",
                 ["Turn anticlockwise from %s to %s. How many degrees?"
                  % (start_name, end_name)],
                 deg(acw_size),
                 ["360° − %d° = %d°" % (cw_size, acw_size)],
                 rays_fig([start_ang, end_ang],
                          [arc(start_ang, acw_size, directed=True)],
                          ray_labels=rlabels)),
        question("direction",
                 ["A clockwise turn is %d°." % given_cw,
                  "Find the alternative anticlockwise turn between those "
                  "same directions."],
                 deg(other),
                 ["360° − %d° = %d°" % (given_cw, other)],
                 rays_fig([90, 90 - given_cw],
                          [arc(90, -given_cw, deg(given_cw), directed=True),
                           arc(90, other, "?", accent=False, directed=True,
                               radius=38)])),
        question("direction_reason",
                 ["Explain why two rays meeting at a point can describe "
                  "two different angles."],
                 "You can turn clockwise or anticlockwise between the rays; "
                 "the chosen direction or region matters.",
                 ["Together the two turns make a full turn of 360°."]),
    ]


def s04_naming(rng):
    if rng is None:
        acute = (38, 82)
        special = (90, 180)
        obtuse = (115, 165)
        reflex = (210, 325)
        rot = (0, 20, 15, 30)
    else:
        acute = (rng.randint(20, 50), rng.randint(55, 85))
        special = (90, 180)
        obtuse = (rng.randint(95, 130), rng.randint(135, 170))
        reflex = (rng.randint(195, 250), rng.randint(265, 340))
        rot = tuple(rng.randrange(0, 360, 15) for _ in range(4))

    def two_fig(a, b, r):
        fa = rays_fig([r, r + a], [arc(r, a, deg(a), right=(a == 90))])
        fb = rays_fig([r + 25, r + 25 + b], [arc(r + 25, b, deg(b))])
        return pair_fig(fa, fb)

    return [
        question("classify",
                 ["Classify %d° and %d°." % acute],
                 "Both are acute (between 0° and 90°).",
                 ["0° < %d° < 90° and 0° < %d° < 90°." % acute],
                 two_fig(acute[0], acute[1], rot[0])),
        question("classify",
                 ["Classify %d° and %d°." % special],
                 "90° is a right angle; 180° is a straight angle.",
                 ["Quarter turn = 90° (right); half turn = 180° (straight)."],
                 two_fig(special[0], special[1], rot[1])),
        question("classify",
                 ["Classify %d° and %d°." % obtuse],
                 "Both are obtuse (between 90° and 180°).",
                 ["90° < %d° < 180° and 90° < %d° < 180°." % obtuse],
                 two_fig(obtuse[0], obtuse[1], rot[2])),
        question("classify",
                 ["Classify %d° and %d°." % reflex],
                 "Both are reflex (between 180° and 360°).",
                 ["180° < %d° < 360° and 180° < %d° < 360°." % reflex],
                 two_fig(reflex[0], reflex[1], rot[3])),
    ]


def s05_estimation(rng):
    if rng is None:
        items = (
            (32, (30, 90, 150), 30, 15, (0.95, 0.75)),
            (78, (20, 80, 160), 80, 130, (0.7, 1.0)),
            (124, (60, 120, 240), 120, 200, (1.0, 0.8)),
            (248, (70, 110, 250), 250, 40, (0.85, 0.95)),
        )
    else:
        a1 = rng.randint(25, 42)
        c1 = round(a1, -1)
        a2 = rng.randint(68, 84)
        c2 = round(a2, -1)
        a3 = rng.randint(112, 138)
        c3 = round(a3, -1)
        a4 = rng.randint(225, 265)
        c4 = round(a4, -1)
        items = (
            (a1, (c1, 90, 150), c1, rng.randrange(0, 360, 15), (0.95, 0.7)),
            (a2, (20, c2, 160), c2, rng.randrange(0, 360, 15), (0.7, 1.0)),
            (a3, (60, c3, 240), c3, rng.randrange(0, 360, 15), (1.0, 0.75)),
            (a4, (70, 110, c4), c4, rng.randrange(0, 360, 15), (0.8, 0.95)),
        )
    rows = []
    for exact, choices, best, rot, lengths in items:
        fig = rays_fig([rot, rot + exact], [arc(rot, exact)], arm_lengths=lengths)
        rows.append(question(
            "estimate",
            ["Choose the best estimate: %d°, %d° or %d°." % choices],
            "%d° (drawn angle is %d°)." % (best, exact),
            ["Compare with 90°, 180° and 270°."],
            fig,
        ))
    return rows


def s06_measuring(rng):
    if rng is None:
        specs = ((40, 0, False), (125, 0, False),
                 (65, 30, False), (235, 20, True))
    else:
        specs = (
            (rng.randrange(25, 75, 5), 0, False),
            (rng.randrange(105, 155, 5), 0, False),
            (rng.randrange(35, 80, 5), rng.randrange(20, 70, 5), False),
            (rng.randrange(210, 320, 5), rng.randrange(10, 50, 5), True),
        )
    rows = []
    for size, start, is_reflex in specs:
        fig = rays_fig([start, start + size], [arc(start, size)], measure=True)
        if is_reflex:
            small = 360 - size
            prompt = ["Measure the marked reflex angle by measuring the "
                      "smaller angle first."]
            steps = ["Smaller angle is %d°; 360° − %d° = %d°."
                     % (small, small, size),
                     "Accept %d° to %d°." % (size - 2, size + 2)]
        else:
            prompt = ["Measure the marked angle with a protractor."]
            steps = ["Accept %d° to %d°." % (size - 2, size + 2)]
        rows.append(question("measure", prompt, "%d° (±2°)" % size, steps, fig))
    return rows


def s07_arm_length(rng):
    if rng is None:
        eq1, eq2, small, big = 55, 45, 40, 70
    else:
        eq1 = rng.randrange(35, 75, 5)
        eq2 = rng.randrange(100, 145, 5)
        small = rng.randrange(30, 50, 5)
        big = small + rng.randrange(25, 45, 5)

    def make_pair(a1, len1, r1, a2, len2, r2):
        return pair_fig(
            rays_fig([r1, r1 + a1], [arc(r1, a1)], arm_lengths=(len1, len1),
                     title="A"),
            rays_fig([r2, r2 + a2], [arc(r2, a2)], arm_lengths=(len2, len2),
                     title="B"),
        )

    return [
        question("arm_length",
                 ["Angle A has short arms and Angle B has long arms.",
                  "Which angle is larger?"],
                 "Equal (both are %d°)." % eq1,
                 ["Both show the same amount of turn: %d°." % eq1],
                 make_pair(eq1, 0.55, 0, eq1, 1.0, 0)),
        question("arm_length",
                 ["Angle A is turned differently and has longer arms than "
                  "Angle B.", "Which angle is larger?"],
                 "Equal (both are %d°)." % eq2,
                 ["Rotation and arm length do not change the turn (%d°)." % eq2],
                 make_pair(eq2, 1.0, 20, eq2, 0.55, 145)),
        question("arm_length",
                 ["Angle A has longer arms than Angle B.",
                  "Which angle is larger?"],
                 "Angle B (%d° is larger than %d°)." % (big, small),
                 ["Angle A is %d° and Angle B is %d°." % (small, big)],
                 make_pair(small, 1.0, 10, big, 0.55, 25)),
        question("arm_length_reason",
                 ["Explain why extending the rays of an angle does not "
                  "change its size."],
                 "The amount of turn between the two rays is unchanged.",
                 ["An angle measures turn, not the length of the lines."]),
    ]


# ---- Section 02: Building from familiar totals (Stages 8-12) ----------

def s08_quarter_turn(rng):
    if rng is None:
        a1, a2, a3, err = 30, 52, 17, 32
        rots = (0, 0, 90, 0)
    else:
        vals = rng.sample(range(14, 76), 4)
        a1, a2, a3, err = vals
        rots = (0, rng.choice((0, 90)), rng.choice((90, 180, 270)), 0)

    def right_fig(a, rot):
        return rays_fig([rot, rot + a, rot + 90],
                        [arc(rot, 90, right=True, accent=False),
                         arc(rot, a, deg(a), accent=False),
                         arc(rot + a, 90 - a, "x", accent=True)])

    return [
        question("right_split", ["Find x."], deg(90 - a1),
                 ["90° − %d° = %d°" % (a1, 90 - a1)], right_fig(a1, rots[0])),
        question("right_split", ["Find x."], deg(90 - a2),
                 ["90° − %d° = %d°" % (a2, 90 - a2)], right_fig(a2, rots[1])),
        question("right_split", ["Find x."], deg(90 - a3),
                 ["90° − %d° = %d°" % (a3, 90 - a3)], right_fig(a3, rots[2])),
        question("error",
                 ["A student finds x by calculating 180° − %d° = %d°."
                  % (err, 180 - err),
                  "Explain the mistake and find the correct value of x."],
                 "The marked total is 90°, not 180°. x = %d°." % (90 - err),
                 ["The square corner marks a right angle (90°).",
                  "90° − %d° = %d°" % (err, 90 - err)],
                 right_fig(err, rots[3])),
    ]


def s09_straight_line(rng):
    if rng is None:
        a1, a2, a3 = 70, 125, 43
        r3, r4 = 35, 150
    else:
        a1 = rng.randint(35, 80)
        a2 = rng.randint(105, 155)
        a3 = rng.randint(28, 75)
        r3 = rng.randrange(25, 70, 5)
        r4 = rng.randrange(110, 165, 5)

    def line_fig(a, rot, lbl1, lbl2):
        return rays_fig([rot, rot + a, rot + 180],
                        [arc(rot, a, lbl1, accent=False),
                         arc(rot + a, 180 - a, lbl2, accent=True)])

    return [
        question("line_pair", ["Find x."], deg(180 - a1),
                 ["180° − %d° = %d°" % (a1, 180 - a1)],
                 line_fig(a1, 0, deg(a1), "x")),
        question("line_pair", ["Find x."], deg(180 - a2),
                 ["180° − %d° = %d°" % (a2, 180 - a2)],
                 line_fig(a2, 0, deg(a2), "x")),
        question("line_pair", ["Find x."], deg(180 - a3),
                 ["180° − %d° = %d°" % (a3, 180 - a3)],
                 line_fig(a3, r3, deg(a3), "x")),
        question("line_pair",
                 ["Two equal adjacent angles lie on a straight line.",
                  "Find the size of each angle."],
                 "90° each.",
                 ["180° ÷ 2 = 90°"],
                 line_fig(90, r4, "x", "x")),
    ]


def s10_several_on_line(rng):
    if rng is None:
        p1, p2, p3 = (30, 40), (72, 48), 35
        r2, r3 = 0, 25
    else:
        a, b = rng.randint(25, 60), rng.randint(30, 65)
        need(a + b <= 145)
        p1 = (a, b)
        c, d = rng.randint(35, 75), rng.randint(35, 75)
        need(c + d <= 145)
        p2 = (c, d)
        p3 = rng.randint(22, 65)
        r2 = rng.randrange(0, 45, 15)
        r3 = rng.randrange(15, 65, 10)

    x1 = 180 - p1[0] - p1[1]
    x2 = 180 - p2[0] - p2[1]
    x3 = 180 - 90 - p3
    return [
        question("line_multi", ["Find x."], deg(x1),
                 ["%d° + %d° = %d°" % (p1[0], p1[1], p1[0] + p1[1]),
                  "180° − %d° = %d°" % (p1[0] + p1[1], x1)],
                 rays_fig([0, p1[0], p1[0] + p1[1], 180],
                          [arc(0, p1[0], deg(p1[0]), accent=False),
                           arc(p1[0], p1[1], deg(p1[1]), accent=False),
                           arc(p1[0] + p1[1], x1, "x", accent=True)])),
        question("line_multi", ["Find x."], deg(x2),
                 ["%d° + %d° = %d°" % (p2[0], p2[1], p2[0] + p2[1]),
                  "180° − %d° = %d°" % (p2[0] + p2[1], x2)],
                 rays_fig([r2, r2 + p2[0], r2 + p2[0] + x2, r2 + 180],
                          [arc(r2, p2[0], deg(p2[0]), accent=False),
                           arc(r2 + p2[0], x2, "x", accent=True),
                           arc(r2 + p2[0] + x2, p2[1], deg(p2[1]),
                               accent=False)])),
        question("line_multi", ["Find x."], deg(x3),
                 ["90° + %d° = %d°" % (p3, 90 + p3),
                  "180° − %d° = %d°" % (90 + p3, x3)],
                 rays_fig([r3, r3 + 90, r3 + 90 + p3, r3 + 180],
                          [arc(r3, 90, right=True, accent=False),
                           arc(r3 + 90, p3, deg(p3), accent=False),
                           arc(r3 + 90 + p3, x3, "x", accent=True)])),
        question("line_multi",
                 ["Three equal adjacent angles lie on a straight line.",
                  "Find the size of each angle."],
                 "60° each.",
                 ["180° ÷ 3 = 60°"],
                 rays_fig([0, 60, 120, 180],
                          [arc(0, 60, "x"), arc(60, 60, "x"),
                           arc(120, 60, "x")])),
    ]


def s11_around_point(rng):
    if rng is None:
        a1, b1 = 100, 120
        q2 = (75, 65, 100)
        a3 = 45
        n_eq = 5
    else:
        a1 = rng.randrange(85, 135, 5)
        b1 = rng.randrange(95, 145, 5)
        need(a1 + b1 != 180 and 360 - a1 - b1 >= 70)
        p, q, r = (rng.randrange(55, 95, 5), rng.randrange(55, 95, 5),
                   rng.randrange(70, 115, 5))
        need(p + q != 180 and q + r != 180 and p + r != 180)
        need(70 <= 360 - p - q - r <= 145)
        q2 = (p, q, r)
        a3 = rng.randrange(30, 85, 5)
        n_eq = rng.choice((4, 5, 6, 8, 9))

    x1 = 360 - a1 - b1
    x2 = 360 - sum(q2)
    x3 = 360 - a3
    eq = 360 // n_eq
    eq_rays = [i * eq for i in range(n_eq)]
    eq_arcs = [arc(i * eq, eq, "x", accent=(i == 0)) for i in range(n_eq)]
    return [
        question("point_sum", ["Find x."], deg(x1),
                 ["%d° + %d° = %d°" % (a1, b1, a1 + b1),
                  "360° − %d° = %d°" % (a1 + b1, x1)],
                 rays_fig([0, a1, a1 + b1],
                          [arc(0, a1, deg(a1), accent=False),
                           arc(a1, b1, deg(b1), accent=False),
                           arc(a1 + b1, x1, "x", accent=True)])),
        question("point_sum", ["Find x."], deg(x2),
                 ["%d° + %d° + %d° = %d°" % (q2[0], q2[1], q2[2], sum(q2)),
                  "360° − %d° = %d°" % (sum(q2), x2)],
                 rays_fig([15, 15 + q2[0], 15 + q2[0] + q2[1], 15 + sum(q2)],
                          [arc(15, q2[0], deg(q2[0]), accent=False),
                           arc(15 + q2[0], q2[1], deg(q2[1]), accent=False),
                           arc(15 + q2[0] + q2[1], q2[2], deg(q2[2]),
                               accent=False),
                           arc(15 + sum(q2), x2, "x", accent=True)])),
        question("point_sum", ["Find the reflex angle x."], deg(x3),
                 ["360° − %d° = %d°" % (a3, x3)],
                 rays_fig([20, 20 + a3],
                          [arc(20, a3, deg(a3), accent=False),
                           arc(20 + a3, x3, "x", accent=True, radius=32)])),
        question("point_sum",
                 ["%d equal angles meet around a point." % n_eq,
                  "Find the size of each angle."],
                 "%d° each." % eq,
                 ["360° ÷ %d = %d°" % (n_eq, eq)],
                 rays_fig(eq_rays, eq_arcs)),
    ]


def s12_which_total(rng):
    if rng is None:
        a = 28
    else:
        a = rng.randint(18, 68)
    return [
        question("choose_total",
                 ["Write the total to use, then find x."],
                 "Total 90°, x = %d°." % (90 - a),
                 ["Marked right angle: 90° − %d° = %d°" % (a, 90 - a)],
                 rays_fig([0, a, 90],
                          [arc(0, 90, right=True, accent=False),
                           arc(0, a, deg(a), accent=False),
                           arc(a, 90 - a, "x", accent=True)])),
        question("choose_total",
                 ["Write the total to use, then find x."],
                 "Total 180°, x = %d°." % (180 - a),
                 ["Straight line: 180° − %d° = %d°" % (a, 180 - a)],
                 rays_fig([0, a, 180],
                          [arc(0, a, deg(a), accent=False),
                           arc(a, 180 - a, "x", accent=True)])),
        question("choose_total",
                 ["Write the total to use, then find x."],
                 "Total 360°, x = %d°." % (360 - a),
                 ["Full turn around a point: 360° − %d° = %d°" % (a, 360 - a)],
                 rays_fig([0, a],
                          [arc(0, a, deg(a), accent=False),
                           arc(a, 360 - a, "x", accent=True, radius=32)])),
        question("error",
                 ["A student says every pair of adjacent angles totals 180°.",
                  "Explain why this is not always true."],
                 "Only when the outside rays form a straight line.",
                 ["Adjacent angles can total 90°, 180°, 360° or any other "
                  "turn depending on the outside rays."]),
    ]


# ---- Section 03: One crossing, one rule (Stages 13-15) ----------------

def s13_what_can_we_find(rng):
    if rng is None:
        acute, base = 65, 0
    else:
        acute = rng.randint(32, 78)
        base = rng.randrange(0, 40, 10)
    obtuse = 180 - acute
    fig = crossing_fig(base, acute, (deg(acute), "B", "C", "D"),
                       shaded=(0, 1, 2, 3), shared=True)
    return [
        question("crossing_build",
                 ["Find B using a straight line."],
                 deg(obtuse),
                 ["A and B lie on a straight line: 180° − %d° = %d°"
                  % (acute, obtuse)],
                 fig),
        question("crossing_build",
                 ["Find C using B."],
                 deg(acute),
                 ["B and C lie on a straight line: 180° − %d° = %d°"
                  % (obtuse, acute)],
                 fig),
        question("crossing_build",
                 ["Find D using C."],
                 deg(obtuse),
                 ["C and D lie on a straight line: 180° − %d° = %d°"
                  % (acute, obtuse)],
                 fig),
        question("crossing_pattern",
                 ["Describe the pattern in the four angles around the "
                  "crossing."],
                 "Opposite angles match (they are equal); adjacent angles "
                 "add to 180°.",
                 ["Opposite angles at a crossing are called vertically "
                  "opposite angles."],
                 fig),
    ]


def s14_explaining(rng):
    if rng is None:
        acute, base = 42, 0
    else:
        acute = rng.randint(28, 76)
        base = rng.randrange(0, 45, 15)
    obtuse = 180 - acute
    fig = crossing_fig(base, acute, (deg(acute), "B", "C", None),
                       shaded=(0, 1, 2))
    return [
        question("crossing_build",
                 ["One angle at a crossing is %d°. Find its adjacent angle B."
                  % acute],
                 deg(obtuse),
                 ["180° − %d° = %d°" % (acute, obtuse)],
                 fig),
        question("crossing_build",
                 ["At the same crossing, find the opposite angle C."],
                 deg(acute),
                 ["180° − %d° = %d°" % (obtuse, acute)]),
        question("opposite_proof",
                 ["Explain in words why vertically opposite angles are "
                  "always equal."],
                 "Both angles add with the same adjacent angle to make 180°.",
                 ["If A + B = 180° and C + B = 180°, then A and C must be "
                  "equal."]),
        question("opposite_proof",
                 ["Let one angle at a crossing be x.",
                  "Use angles on a straight line to show the opposite angle "
                  "is also x."],
                 "Adjacent angle = 180° − x; opposite = 180° − (180° − x) = x.",
                 ["180° − (180° − x) = 180° − 180° + x = x."],
                 crossing_fig(base, 55, ("x", None, "?", None), shaded=(0, 2))),
    ]


def s15_independent(rng):
    if rng is None:
        a1, a2, a3, bad = 34, 125, 78, 80
        rots = (0, 20, 10, 0)
    else:
        a1 = rng.randint(24, 78)
        a2 = rng.randint(102, 158)
        a3 = rng.randint(35, 82)
        bad = rng.randrange(50, 85, 5)
        rots = tuple(rng.randrange(0, 50, 10) for _ in range(4))
    return [
        question("crossing_find", ["Find the opposite angle x."], deg(a1),
                 ["Vertically opposite angles are equal: x = %d°." % a1],
                 crossing_fig(rots[0], a1, (deg(a1), None, "x", None))),
        question("crossing_find", ["Find the adjacent angle x."], deg(180 - a2),
                 ["Angles on a straight line: 180° − %d° = %d°."
                  % (a2, 180 - a2)],
                 crossing_fig(rots[1], 180 - a2, ("x", deg(a2), None, None))),
        question("crossing_find",
                 ["One angle at a crossing is %d°." % a3,
                  "Find all three remaining angles in order around the point."],
                 "%d°, %d°, %d° cyclically." % (180 - a3, a3, 180 - a3),
                 ["Adjacent: 180° − %d° = %d°; opposite: %d°."
                  % (a3, 180 - a3, a3)],
                 crossing_fig(rots[2], a3, (deg(a3), "a", "b", "c"))),
        question("error",
                 ["A student says all four angles at a crossing are %d°." % bad,
                  "Explain the error and give the four correct angles."],
                 "Adjacent angles on a line must sum to 180°. The angles are "
                 "%d°, %d°, %d°, %d°." % (bad, 180 - bad, bad, 180 - bad),
                 ["%d° + %d° = %d° ≠ 180°." % (bad, bad, 2 * bad)]),
    ]


# ---- Section 04: Algebra and review (Stages 16-18) --------------------


def split_figure(first, total, first_label, second_label):
    """Draw the actual adjacent angles, including any enclosing right mark."""
    need(total in (90, 180) and 0 < first < total)
    arcs = []
    if total == 90:
        arcs.append(arc(0, 90, right=True, accent=False))
    arcs.append(arc(0, first, first_label))
    arcs.append(arc(first, total - first, second_label, False))
    return rays_fig([0, first, total], arcs)


def s16_writing_equations(rng):
    if rng is None:
        c1, k2, c3, m4, c4 = 70, 2, 10, 3, 40
    else:
        c1 = rng.randrange(35, 130, 5)
        k2 = rng.choice((2, 3, 4, 5))
        c3 = rng.randrange(10, 40, 2)
        m4 = rng.choice((2, 3, 4))
        c4 = (m4 - 1) * rng.randrange(15, 35, 5)

    check_linear("x + %d" % c1, "180", 180 - c1)
    check_linear("x + %d*x" % k2, "180", Fraction(180, k2 + 1))
    check_linear("x + x + %d" % c3, "90", Fraction(90 - c3, 2))
    check_linear("%d*x" % m4, "x + %d" % c4, Fraction(c4, m4 - 1))

    return [
        question("equation",
                 ["Adjacent angles x and %d° lie on a straight line." % c1,
                  "Write an equation for x."],
                 "x + %d = 180" % c1,
                 ["Angles on a straight line sum to 180°."],
                 split_figure(180 - c1, 180, "x", deg(c1))),
        question("equation",
                 ["Adjacent angles x and %dx lie on a straight line." % k2,
                  "Write an equation for x."],
                 "x + %dx = 180" % k2,
                 ["Angles on a straight line sum to 180°."],
                 split_figure(180 // (k2 + 1), 180, "x", lin_expr(k2, 0))),
        question("equation",
                 ["A marked right angle is split into x and x + %d." % c3,
                  "Write an equation for x."],
                 "x + x + %d = 90" % c3,
                 ["The two parts make a right angle of 90°."],
                 split_figure((90 - c3) // 2, 90, "x", lin_expr(1, c3))),
        question("equation",
                 ["Vertically opposite angles are %dx and x + %d." % (m4, c4),
                  "Write an equation for x."],
                 "%dx = x + %d" % (m4, c4),
                 ["Vertically opposite angles are equal."],
                 crossing_fig(0, m4 * c4 // (m4 - 1),
                              ("%dx" % m4, None, "x + %d" % c4, None))),
    ]


def s17_solving(rng):
    if rng is None:
        k1 = 2
        c2 = 40
        a3, b3, c3, d3, x3 = 3, 10, 2, -5, 35
        m4, c4 = 3, 40
    else:
        k1 = rng.choice((2, 3, 4, 5, 8))
        x2 = rng.randrange(45, 80, 5)
        c2 = 180 - 2 * x2
        need(c2 > 0)
        a3 = rng.choice((2, 3, 4))
        c3 = rng.choice((1, 2, 3))
        x3 = rng.randrange(20, 45, 5)
        b3 = rng.randrange(5, 25, 5)
        d3 = 180 - (a3 + c3) * x3 - b3
        need(-30 <= d3 <= 30 and d3 != 0)
        need(25 <= a3 * x3 + b3 <= 155 and 25 <= c3 * x3 + d3 <= 155)
        m4 = rng.choice((2, 3, 4))
        x4 = rng.randrange(15, 36, 5)
        c4 = (m4 - 1) * x4
        need(30 <= m4 * x4 <= 150)

    x1 = 180 // (k1 + 1)
    x2 = (180 - c2) // 2
    x4 = c4 // (m4 - 1)
    ang3_a, ang3_b = a3 * x3 + b3, c3 * x3 + d3
    opp4, adj4 = m4 * x4, 180 - m4 * x4

    check_linear("x + %d*x" % k1, "180", x1)
    check_linear("x + x + %d" % c2, "180", x2)
    check_linear(lin_source(a3, b3) + " + " + lin_source(c3, d3), "180", x3)
    check_linear("%d*x" % m4, "x + %d" % c4, x4)

    e3_a, e3_b = lin_expr(a3, b3), lin_expr(c3, d3)
    return [
        question("solve",
                 ["Angles x and %dx lie on a straight line." % k1,
                  "Find x and both angles."],
                 "x = %d; angles %d° and %d°." % (x1, x1, k1 * x1),
                 ["%dx = 180, so x = %d" % (k1 + 1, x1),
                  "Angles: %d° and %d°" % (x1, k1 * x1)],
                 split_figure(x1, 180, "x", lin_expr(k1, 0))),
        question("solve",
                 ["Angles x and x + %d lie on a straight line." % c2,
                  "Find x and both angles."],
                 "x = %d; angles %d° and %d°." % (x2, x2, x2 + c2),
                 ["2x + %d = 180, so 2x = %d, x = %d" % (c2, 180 - c2, x2),
                  "Angles: %d° and %d°" % (x2, x2 + c2)],
                 split_figure(x2, 180, "x", lin_expr(1, c2))),
        question("solve",
                 ["Angles %s and %s lie on a straight line." % (e3_a, e3_b),
                  "Find x and both angles."],
                 "x = %d; angles %d° and %d°." % (x3, ang3_a, ang3_b),
                 ["%s + %s = 180 gives %s = 180, so x = %d"
                  % (e3_a, e3_b, lin_expr(a3 + c3, b3 + d3), x3),
                  "Substitute back: %d° and %d°" % (ang3_a, ang3_b)],
                 split_figure(ang3_a, 180, e3_a, e3_b)),
        question("solve",
                 ["Vertically opposite angles are %dx and x + %d." % (m4, c4),
                  "Find x and all four angles at the crossing."],
                 "x = %d; opposite angles %d°, adjacent angles %d°."
                 % (x4, opp4, adj4),
                 ["%dx = x + %d gives %dx = %d, so x = %d"
                  % (m4, c4, m4 - 1, c4, x4),
                  "Opposite: %d°; adjacent: 180° − %d° = %d°"
                  % (opp4, opp4, adj4)],
                 crossing_fig(0, opp4,
                              ("%dx" % m4, None, "x + %d" % c4, None))),
    ]


def s18_exploration(rng):
    if rng is None:
        a1, a2, p3_a, p3_b, k4_a, k4_b = 38, 64, 90, 120, 4, 5
    else:
        a1 = rng.randint(25, 75)
        a2 = rng.randrange(36, 116, 2)
        p3_a = 90
        p3_b = rng.randrange(70, 150, 10)
        k4_a, k4_b = rng.choice(((4, 5), (2, 7), (3, 7), (1, 5), (2, 3)))

    adj1 = 180 - a1
    eq2 = (180 - a2) // 2
    rem3 = 360 - p3_a - p3_b
    x4 = 180 // (k4_a + k4_b)
    check_linear("%d*x + %d*x" % (k4_a, k4_b), "180", x4)
    ang4_a, ang4_b = k4_a * x4, k4_b * x4
    return [
        question("explore",
                 ["Two straight lines intersect. One angle is %d°." % a1,
                  "Find everything you can."],
                 "Remaining angles: %d°, %d°, %d°." % (adj1, a1, adj1),
                 ["Adjacent: 180° − %d° = %d°; opposite: %d°."
                  % (a1, adj1, a1)],
                 crossing_fig(15, a1, (deg(a1), None, None, None))),
        question("explore",
                 ["A straight line has three adjacent angles.",
                  "Two are equal and the third is %d°. Find all three angles."
                  % a2],
                 "%d°, %d°, %d°." % (eq2, eq2, a2),
                 ["180° − %d° = %d°; %d° ÷ 2 = %d°."
                  % (a2, 180 - a2, 180 - a2, eq2)],
                 rays_fig([0, eq2, 2 * eq2, 180],
                          [arc(0, eq2, "a"), arc(eq2, eq2, "a"),
                           arc(2 * eq2, a2, deg(a2), False)])),
        question("explore",
                 ["Four angles meet around a point. Two of them are %d° and "
                  "%d°." % (p3_a, p3_b),
                  "What can you establish about the remaining two angles?"],
                 "They sum to %d°; their individual values are not determined."
                 % rem3,
                 ["360° − %d° − %d° = %d°." % (p3_a, p3_b, rem3)],
                 rays_fig([0, p3_a, p3_a + p3_b, p3_a + p3_b + rem3 // 2],
                          [arc(0, p3_a, right=True, accent=False),
                           arc(p3_a, p3_b, deg(p3_b), False),
                           arc(p3_a + p3_b, rem3 // 2, "a"),
                           arc(p3_a + p3_b + rem3 // 2, rem3 - rem3 // 2, "b")])),
        question("explore",
                 ["Two intersecting lines have adjacent angles %s and %s."
                  % (lin_expr(k4_a, 0), lin_expr(k4_b, 0)),
                  "Find x and every angle at the crossing."],
                 "x = %d; angles %d° and %d° alternating."
                 % (x4, ang4_a, ang4_b),
                 ["%dx = 180, so x = %d" % (k4_a + k4_b, x4),
                  "%d° and %d° repeat at opposite angles." % (ang4_a, ang4_b)],
                 crossing_fig(0, ang4_a,
                              (lin_expr(k4_a, 0), lin_expr(k4_b, 0), None, None))),
    ]


# ---- Assembly ---------------------------------------------------------

BUILDERS = (
    s01_turns, s02_turn_degrees, s03_direction, s04_naming,
    s05_estimation, s06_measuring, s07_arm_length,
    s08_quarter_turn, s09_straight_line, s10_several_on_line,
    s11_around_point, s12_which_total,
    s13_what_can_we_find, s14_explaining, s15_independent,
    s16_writing_equations, s17_solving, s18_exploration,
)

signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "angles.foundations", BUILDERS, plan.STAGES, seed, plan.expected_form)
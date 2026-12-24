"""Tangent Theorems v1: contact, equal tangents and alternate segments.

Role: generate · Part of: questionbank/circle_theorems · Pure

Built to docs/CIRCLE_TANGENTS.txt. Every builder takes rng: None returns
the authored Set A; a Random gives a fresh set with the same teaching
purpose. Every picture starts with the tangent UT flat at the bottom of the
circle, touching at A, and is then turned or flipped as a whole.

Cases used by more than one stage are drawn once per seed in linked(),
each from its own random stream, so adding a case never changes another.
"""

from functools import partial
import math
from random import Random

from . import circle_tangents_plan as plan
from . import circle_theorems as ct
from . import geometry_circle as circle
from . import geometry_composite as shapes
from . import ladder_kit
from .geometry_figure import angle, figure, segment


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

need, deg, found = ct.need, ct.deg, ct.found
given, wanted = ct.given, ct.wanted


# ---- Settings (editable) ---------------------------------------------

FLAT = (0, False)              # no turn and no reflection
TURNS = tuple(range(0, 360, 15))

CONTACT = 270                  # A is at the bottom before any turn
REACH = 6.4                    # length of AU and AT when the radius is 5


# ---- Writing questions -----------------------------------------------

def question(code, prompt, result, steps, fig, worked=None):
    lines = [prompt] if isinstance(prompt, str) else list(prompt)
    item = {
        "form": plan.form_id(code),
        "expression": lines[0],
        "prompt": lines,
        "result": result,
        "steps": list(steps),
        "figure": fig,
    }
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def any_turn(rng):
    return rng.choice(TURNS), rng.random() < 0.5


def draw(points, edges, names, turn=FLAT, *, angles=(), fills=(), equal="",
         right=(), extra=(), dots="", through="A", parallel=""):
    """One picture. Points are turned together, so nothing changes shape.

    equal    lines to mark as equal, such as "OA OB"
    parallel lines to mark as parallel, such as "AB DC"
    extra    further lines with their own style or a printed length
    through  a point on the circle, used only to draw the circle
    """
    return figure(
        shapes.transform(points, *turn), edges.split() + list(extra),
        names_visible=names, circles=("O" + through,), angles=angles,
        fills=[{"vertices": v, "tone": tone} for v, tone in fills],
        ticks=[{"edges": equal.split()}] if equal else (),
        parallels=[{"edges": parallel.split()}] if parallel else (),
        rights=right,
        dots=dots + ("O" if "O" in names and "O" not in dots else ""))


# ---- One tangent -----------------------------------------------------

def tangent_points(t=None, **others):
    """UT touching at A. Angle TAB is t. others are positions, in degrees."""
    positions = dict(others, A=CONTACT)
    if t is not None:
        positions["B"] = CONTACT + 2 * t
    points = circle.place(positions)
    points["T"] = circle.along_tangent(CONTACT, REACH)
    points["U"] = circle.along_tangent(CONTACT, -REACH)
    return points


RIGHT = "A tangent is at right angles to the radius at the point of contact."
RADII = "OA = OB because both are radii, so triangle OAB is isosceles."


def draw_chord_angle(rng):
    """Stage 4 Q1-3, stage 5 Q1 and stage 6 Q1-2: (t, turn)."""
    t = rng.randint(28, 62)
    need(abs(t - 45) >= 3)
    return t, any_turn(rng)


def draw_discovery(rng):
    """Stages 11-13: (t, position of C, turn). AD is a diameter."""
    t = rng.randint(30, 60)
    need(abs(t - 45) >= 3)
    return t, rng.randint(122, 160), any_turn(rng)


def draw_two_tangents(rng):
    """Stage 7: (angle APB, turn)."""
    return rng.randrange(74, 106, 2), any_turn(rng)


def tangent_angle(rng, low, high):
    t = rng.randint(low, high)
    need(abs(t - 45) >= 2)
    return t


def third_point(rng, t):
    """C for triangle ABC, across AB from angle TAB, with uneven angles."""
    b = rng.randint(34, 146 - t)
    angles = (t, b, 180 - t - b)
    need(all(abs(v - 90) >= 5 for v in angles))
    need(min(abs(v - w) for v, w in zip(angles, angles[1:] + angles[:1]))
         >= 5)
    return 270 - 2 * b


def short_arc_point(rng, t):
    """E on the short arc AB, kept away from A, B and the middle."""
    share = rng.choice((0.36, 0.4, 0.44, 0.56, 0.6, 0.64))
    return CONTACT + round(2 * t * share)


def draw_follow(rng):
    """Stage 14, and separately stage 17 Q1-2: (t, C, turn)."""
    t = tangent_angle(rng, 32, 64)
    return t, third_point(rng, t), any_turn(rng)


def draw_both_ways(rng):
    """Stage 18 Q1 and stage 19 Q1: (t, C, turn)."""
    t = tangent_angle(rng, 30, 64)
    return t, third_point(rng, t), any_turn(rng)


def clearance(p, a, b):
    """Distance from p to the line ab. Positive on the left of a to b."""
    return (((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]))
            / math.dist(a, b))


def draw_inside(rng):
    """Stage 15: (t, C, a point X inside triangle ABC, turn)."""
    t = tangent_angle(rng, 34, 60)
    c = third_point(rng, t)
    p = circle.place({"A": CONTACT, "B": CONTACT + 2 * t, "C": c})
    x = (rng.randint(-30, 30) / 10, rng.randint(-30, 30) / 10)
    a, b, top = p["A"], p["B"], p["C"]
    need(clearance(x, a, b) >= 2.2)
    need(min(clearance(x, b, top), clearance(x, top, a)) >= 0.8)
    need(math.hypot(*x) >= 0.8 and math.dist(x, top) >= 2.2)
    return t, c, x, any_turn(rng)


def draw_two_sides(rng):
    """Stage 16, and separately stage 24 Q4: (t, C, E, turn)."""
    t = tangent_angle(rng, 44, 64)
    return t, third_point(rng, t), short_arc_point(rng, t), any_turn(rng)


def draw_explore(rng):
    """Stage 22: (angle APB, C, turn)."""
    c = rng.choice((-1, 1)) * rng.randint(10, 34) + 90
    return rng.randrange(74, 94, 2), c, any_turn(rng)


SET_A_CASES = {
    "chord_angle": (40, FLAT),
    "discovery": (40, 125, FLAT),
    "two_tangents": (80, FLAT),
    "follow": (40, 125, FLAT),
    "inside": (40, 125, (-0.85, 0.9), FLAT),
    "two_sides": (40, 125, 310, FLAT),
    "match": (40, 125, FLAT),
    "both_ways": (35, 125, FLAT),
    "explore": (80, 90, FLAT),
    "last_error": (40, 125, 310, FLAT),
}
CASES = {
    "chord_angle": draw_chord_angle,
    "discovery": draw_discovery,
    "two_tangents": draw_two_tangents,
    "follow": draw_follow,
    "inside": draw_inside,
    "two_sides": draw_two_sides,
    "match": draw_follow,
    "both_ways": draw_both_ways,
    "explore": draw_explore,
    "last_error": draw_two_sides,
}


def linked(seed):
    if seed == 0:
        return dict(SET_A_CASES)
    result = {}
    for name, make in CASES.items():
        rng = Random("circle.tangents.%s.%d" % (name, seed))
        while name not in result:
            try:
                result[name] = make(rng)
            except ValueError:
                continue
    return result


# ---- A. Recognising the tangent (Stages 1-3) -------------------------

def s01_where_does_it_touch(rng):
    if rng is None:
        crossing, missing, turn = 3.0, 6.0, FLAT
    else:
        crossing = rng.choice((1.6, 2.0, 2.4, 2.8, 3.2))
        missing = rng.choice((5.9, 6.1, 6.3))
        turn = any_turn(rng)
    points = tangent_points()
    half = math.sqrt(circle.RADIUS ** 2 - crossing ** 2)
    points.update({
        "P": (-REACH, crossing), "Q": (REACH, crossing),
        "B": (-half, crossing), "C": (half, crossing),
        "R": (-REACH, missing), "S": (REACH, missing)})
    return [
        question("tangent_contact",
                 "At which point does the line UT touch the circle?",
                 "A.", ["A is the only point where they meet."],
                 draw(points, "UT", "UAT", turn, dots="A")),
        question("tangent_contact",
                 "Which line is a tangent, PQ or UT? Explain how you know.",
                 "UT. It touches the circle at one point.",
                 ["PQ crosses the circle at two points."],
                 draw(points, "UT PQ", "UATPQ", turn, dots="A")),
        question("tangent_contact",
                 "Which part of the line PQ is a chord of the circle?",
                 "BC.", ["Both ends of BC are on the circle."],
                 draw(points, "UT PQ", "UATPQBC", turn, dots="ABC")),
        question("tangent_decide",
                 ["A student says that RS is a tangent because it does not "
                  "cross the circle.",
                  "Is the student correct? Explain."],
                 "No. A tangent must touch the circle at exactly one point. "
                 "RS does not meet it at all.",
                 ["A line can cross at two points, touch at one point or "
                  "miss the circle."],
                 draw(points, "RS", "RS", turn)),
    ]


def s02_which_radius(rng):
    if rng is None:
        b, c, turn = 350, 125, FLAT
    else:
        b, c = rng.randint(330, 380), rng.randint(110, 160)
        turn = any_turn(rng)
        # No other radius may look perpendicular to the tangent.
        need(abs(c - 90) >= 20 and circle.separation(b, c) <= 165)
    points = tangent_points(B=b, C=c)
    return [
        question("tangent_right", "Find angle OAT, marked x.",
                 found("OAT", 90), [RIGHT],
                 draw(points, "UT OA", "UATO", turn,
                      angles=(wanted("OAT"),))),
        question("tangent_right", "Find angle OAU, marked x.",
                 found("OAU", 90),
                 ["The tangent goes both ways from A, so both angles are "
                  "right angles."],
                 draw(points, "UT OA", "UATO", turn,
                      angles=(wanted("OAU"),))),
        question("tangent_contact",
                 "Which radius is at right angles to UT? Explain how you "
                 "know.",
                 "OA. It meets the tangent at the point of contact.",
                 ["B and C are on the circle, but the tangent does not touch "
                  "there."],
                 draw(points, "UT OA OB OC", "UATOBC", turn)),
        question("tangent_draw",
                 "Draw the radius that meets the tangent at a right angle. "
                 "Mark the right angle.",
                 "The radius OA, with a right angle at A.", [RIGHT],
                 draw(points, "UT", "UATO", turn, dots="A"),
                 worked=draw(points, "UT", "UATO", turn, right=("OAT",),
                             extra=(segment("OA", role="highlight"),))),
    ]


def acute(rng, count, low=30, high=66):
    """Different tangent angles, none of them close to 45°."""
    values = rng.sample([v for v in range(low, high + 1)
                         if abs(v - 45) >= 2], count)
    need(len({min(v, 90 - v) for v in values}) == count)
    return values


def s03_complete_the_right_angle(rng):
    if rng is None:
        sizes, turns = (40, 30, 52, 68), (FLAT, FLAT, FLAT, (110, False))
    else:
        sizes = acute(rng, 4)
        turns = [any_turn(rng) for _ in range(4)]
    result = []
    for index, (t, turn) in enumerate(zip(sizes, turns)):
        told, asked, size = (("OAB", "BAT", 90 - t) if index < 2
                             else ("BAT", "OAB", t))
        result.append(question(
            "tangent_right", "Find angle %s, marked x." % asked,
            found(asked, 90 - size),
            [RIGHT, "90° − %s = %s." % (deg(size), deg(90 - size))],
            draw(tangent_points(t), "UT OA AB", "UATOB", turn,
                 angles=(given(told, size), wanted(asked)))))
    return result


# ---- B. Hidden radii and triangles (Stages 4-6) ----------------------

def base_step(name, size):
    return "Base angles are equal, so %s = %s." % (name, deg(size))


def from_right(size):
    return RIGHT + " 90° − %s = %s." % (deg(size), deg(90 - size))


def triangle_picture(t, turn, *angles, helped=False, ticked=False):
    """UT with triangle OAB, shaded and ticked where support is given."""
    return draw(tangent_points(t), "UT OA OB AB", "UATOB", turn,
                angles=angles, fills=(("OAB", "green"),) if helped else (),
                equal="OA OB" if ticked else "")


def s04_another_radius(rng, link):
    t, turn = link["chord_angle"]
    if rng is None:
        t4, turn4 = 32, FLAT
    else:
        t4, turn4 = rng.randint(30, 42), any_turn(rng)
        need(t4 not in (t, 90 - t))
    base, base4 = 90 - t, 90 - t4
    return [
        question("circle_equal_radii",
                 "Which two sides of triangle OAB are equal? Explain why.",
                 "OA = OB. Both are radii of the same circle.",
                 ["Triangle OAB is isosceles."],
                 triangle_picture(t, turn, helped=True)),
        question("circle_isosceles", "Find angle OBA, marked x.",
                 found("OBA", base),
                 [RADII, base_step("OBA", base)],
                 triangle_picture(t, turn, given("OAB", base),
                                  wanted("OBA"), helped=True)),
        question("tangent_chain", "Find angle OBA, marked x.",
                 found("OBA", base),
                 [from_right(t) + " So OAB = %s." % deg(base),
                  RADII, base_step("OBA", base)],
                 triangle_picture(t, turn, given("BAT", t, "peach"),
                                  wanted("OBA"), helped=True, ticked=True)),
        question("tangent_chain", "Find angle AOB, marked x.",
                 found("AOB", 2 * t4),
                 [from_right(t4) + " So OAB = %s." % deg(base4),
                  RADII, base_step("OBA", base4),
                  "Angles in a triangle: 180° − %s − %s = %s."
                  % (deg(base4), deg(base4), deg(2 * t4))],
                 triangle_picture(t4, turn4, given("BAT", t4),
                                  wanted("AOB"))),
    ]


def s05_working_backwards(rng, link):
    t1, turn1 = link["chord_angle"]
    if rng is None:
        (t2, t3, t4), turns = (58, 48, 66), (FLAT,) * 3
    else:
        t2, t3, t4 = rng.randint(27, 63), rng.randint(30, 62), rng.randint(
            50, 60)
        need(len({t1, t2, t3, t4, 45}) == 5)
        turns = [any_turn(rng) for _ in range(3)]
    half = "(180° − %s) ÷ 2 = %s, so OAB = %s."

    def from_base(t, turn):
        return question(
            "tangent_chain", "Find angle BAT, marked x.", found("BAT", t),
            [RADII, base_step("OAB", 90 - t), from_right(90 - t)],
            triangle_picture(t, turn, given("OBA", 90 - t), wanted("BAT")))

    return [
        from_base(t1, turn1), from_base(t2, turns[0]),
        question("tangent_chain", "Find angle BAT, marked x.",
                 found("BAT", t3),
                 [RADII, half % (deg(2 * t3), deg(90 - t3), deg(90 - t3)),
                  from_right(90 - t3)],
                 triangle_picture(t3, turns[1], given("AOB", 2 * t3),
                                  wanted("BAT"))),
        question("tangent_chain", "Find the obtuse angle UAB, marked x.",
                 found("UAB", 180 - t4),
                 [RADII, half % (deg(2 * t4), deg(90 - t4), deg(90 - t4)),
                  "UAO is a right angle, so UAB = 90° + %s = %s."
                  % (deg(90 - t4), deg(180 - t4))],
                 triangle_picture(t4, turns[2], given("AOB", 2 * t4),
                                  wanted("UAB"))),
    ]


def missing_radius(t, turn, *angles, worked=False):
    """OA is left out. The key adds it in the highlight colour."""
    return draw(tangent_points(t), "UT AB OB", "UATOB", turn, angles=angles,
                extra=(segment("OA", role="highlight"),) if worked else ())


def s06_what_could_you_draw(rng, link):
    t, turn = link["chord_angle"]
    if rng is None:
        (t3, t4), turns = (36, 54), (FLAT, FLAT)
    else:
        t3, t4 = rng.randint(30, 62), rng.randint(28, 62)
        need(len({t, t3, t4, 45}) == 4)
        turns = [any_turn(rng) for _ in range(2)]
    join = "Draw OA. " + RADII

    def find_tangent_angle(t):
        return [join, base_step("OAB", 90 - t), from_right(90 - t)]

    return [
        question("tangent_draw",
                 "Which extra line would give you a right angle? Draw it on "
                 "the diagram.",
                 "The radius OA.", [RIGHT],
                 missing_radius(t, turn),
                 worked=missing_radius(t, turn, worked=True)),
        question("tangent_chain", "Find angle BAT, marked x.",
                 found("BAT", t), find_tangent_angle(t),
                 missing_radius(t, turn, given("OBA", 90 - t),
                                wanted("BAT")),
                 worked=missing_radius(t, turn, given("OBA", 90 - t),
                                       given("BAT", t),
                                       given("OAB", 90 - t), worked=True)),
        question("tangent_chain", "Find angle OBA, marked x.",
                 found("OBA", 90 - t3),
                 ["Draw OA. " + from_right(t3)
                  + " So OAB = %s." % deg(90 - t3),
                  RADII, base_step("OBA", 90 - t3)],
                 missing_radius(t3, turns[0], given("BAT", t3),
                                wanted("OBA"))),
        question("tangent_missing",
                 ["A student says there is not enough information to find the "
                  "angle between AB and the tangent, because OA is not "
                  "drawn.",
                  "Explain what the student could do, then find angle BAT, "
                  "marked x."],
                 "Join O to A. " + found("BAT", t4),
                 find_tangent_angle(t4),
                 missing_radius(t4, turns[1], given("OBA", 90 - t4),
                                wanted("BAT"))),
    ]


# ---- C. Two tangents (Stages 7-10) -----------------------------------

def two_tangents(apex=None, radius=circle.RADIUS, tangent=None):
    """O, A, B and P with tangents PA and PB.

    Give the angle APB, or a tangent length to go with the radius. If both
    are given, the radius is worked out so that PA has that length.
    """
    if apex is None:
        half = math.degrees(math.atan2(tangent, radius))
    else:
        half = (180 - apex) / 2
        if tangent is not None:
            radius = tangent / math.tan(math.radians(half))
    a, b = CONTACT - half, CONTACT + half
    points = circle.place({"A": a, "B": b}, radius)
    points["P"] = circle.external_point(a, b, radius)
    return points


def cm(size):
    return "%s cm" % size


def labelled(edge, text, away):
    return segment(edge, label=text, away=away)


HALVES = (("OAP", "green"), ("OBP", "peach"))
MIDDLE = segment("OP", role="highlight")
EQUAL = "Tangents from the same point to a circle are equal, so PA = PB."


def s07_cut_down_the_middle(rng, link):
    apex, turn = link["two_tangents"]
    points = two_tangents(apex)

    def kite(**options):
        return draw(points, "PA PB OA OB", "PABO", turn,
                    right=("OAP", "OBP"), **options)

    return [
        question("tangent_draw",
                 "Draw the two radii that meet the tangents. Mark the right "
                 "angles.",
                 "The radii OA and OB, with right angles at A and B.",
                 [RIGHT],
                 draw(points, "PA PB", "PABO", turn), worked=kite()),
        question("tangent_draw",
                 "Draw one line from P that cuts this shape into two "
                 "matching right-angled triangles.",
                 "The line PO.",
                 ["It is the line of symmetry of the shape."],
                 kite(), worked=kite(extra=(MIDDLE,), fills=HALVES)),
        question("tangent_halves",
                 "Look at the two shaded triangles. Which two sides are "
                 "radii? Which side belongs to both triangles?",
                 "OA and OB are radii. OP belongs to both triangles.",
                 ["OP is the longest side of each right-angled triangle."],
                 kite(extra=(MIDDLE,), fills=HALVES)),
        question("tangent_why",
                 "Explain why PA and PB must be the same length.",
                 "The two triangles are reflections of each other in OP, so "
                 "PA matches PB.",
                 ["In full: both have a right angle, OA = OB (radii) and OP "
                  "is shared, so the triangles are congruent (RHS).",
                  "Tangents drawn from the same point to a circle are equal "
                  "in length."],
                 kite(extra=(MIDDLE,), fills=HALVES, equal="OA OB")),
    ]


def s08_equal_lengths(rng):
    if rng is None:
        lengths, apexes, turns = (8, 13, 7.5, 17), (80, 100, 72, 96), (
            FLAT,) * 4
    else:
        whole = rng.sample(range(6, 20), 3)
        lengths = (whole[0], whole[1], rng.randint(4, 12) + 0.5, whole[2])
        apexes = rng.sample(range(72, 106, 4), 4)
        turns = [any_turn(rng) for _ in range(4)]
    one, two, half, last = lengths

    def picture(index, label=None):
        points = two_tangents(apexes[index], tangent=lengths[index])
        edges, extra = ["PA", "PB"], ()
        if label:
            edges.remove(label)
            extra = (labelled(label, cm(lengths[index]), "O"),)
        return draw(points, " ".join(edges), "PAB", turns[index],
                    extra=extra)

    return [
        question("tangent_length", "Find the length of PB.",
                 "PB = %s." % cm(one), [EQUAL], picture(0, "PA")),
        question("tangent_length", "Find the length of PA.",
                 "PA = %s." % cm(two), [EQUAL], picture(1, "PB")),
        question("tangent_length", "Find the total length PA + PB.",
                 "PA + PB = %s." % cm(int(2 * half)),
                 [EQUAL, "2 × %s = %d." % (half, 2 * half)],
                 picture(2, "PA")),
        question("tangent_length",
                 "PA + PB = %s. Find the length of PA." % cm(2 * last),
                 "PA = %s." % cm(last),
                 [EQUAL, "%d ÷ 2 = %d." % (2 * last, last)], picture(3)),
    ]


def s09_familiar_triangle(rng):
    if rng is None:
        apexes, turns = (80, 64, 104), (FLAT,) * 3
    else:
        apexes = (rng.randrange(72, 90, 2), rng.randrange(62, 90, 2),
                  rng.randrange(92, 108, 2))
        need(apexes[0] != apexes[1])
        turns = [any_turn(rng) for _ in range(3)]
    q1, q3, q4 = apexes

    def picture(index, *angles, helped=False):
        return draw(two_tangents(apexes[index]), "PA PB AB", "PAB",
                    turns[index], angles=angles,
                    fills=(("APB", "green"),) if helped else ())

    def base(index, name):
        q = apexes[index]
        size = (180 - q) // 2
        return question(
            "tangent_isosceles", "Find angle %s, marked x." % name,
            found(name, size),
            [EQUAL + " Triangle APB is isosceles.",
             "(180° − %s) ÷ 2 = %s." % (deg(q), deg(size))],
            picture(index, given("APB", q), wanted(name)))

    side = (180 - q4) // 2
    return [
        question("tangent_why", "Explain why triangle APB is isosceles.",
                 "PA = PB, because tangents from the same point to a circle "
                 "are equal.",
                 ["Here the equal sides are tangents, not radii."],
                 picture(0, helped=True)),
        base(0, "PAB"), base(1, "PBA"),
        # The curve leaves no room for a size at A, so it is given in words.
        question("tangent_isosceles",
                 "Angle PAB = %s. Find angle APB, marked x." % deg(side),
                 found("APB", q4),
                 [EQUAL + " So PBA = %s." % deg(side),
                  "Angles in a triangle: 180° − %s − %s = %s."
                  % (deg(side), deg(side), deg(q4))],
                 picture(2, wanted("APB"))),
    ]


def equal_tangent_equation(rng):
    """(x, (p, c), (q, d), length) with px + c = qx + d = length."""
    p, q = rng.choice(((3, 5), (2, 4), (4, 2), (5, 3), (2, 5), (3, 6)))
    x, length = rng.randint(3, 9), rng.randint(14, 38)
    c, d = length - p * x, length - q * x
    need(c and d and abs(c) <= 15 and abs(d) <= 15)
    need(x not in (abs(c), abs(d)))
    return x, (p, c), (q, d), length


def linear(k, c):
    return "%dx %s %d" % (k, "+" if c > 0 else "−", abs(c))


def solve_equal(x, one, two):
    """Working for px + c = qx + d, collecting x on the larger side."""
    (p, c), (q, d) = (one, two) if one[0] > two[0] else (two, one)
    k, total = p - q, d - c
    lines = ["%s = %s" % (linear(*one), linear(*two))]
    if k != 1:
        lines.append("%dx = %d, so x = %d ÷ %d = %d."
                     % (k, total, total, k, x))
    else:
        lines.append("x = %d." % x)
    return lines


def s10_which_equal_lengths(rng):
    if rng is None:
        apex, turns = 80, (FLAT,) * 4
        (r2, l2), (r3, l3) = (6, 9), (5, 12)
        x, one, two, length = 5, (3, 2), (5, -8), 17
    else:
        apex = rng.randrange(74, 104, 2)
        turns = [any_turn(rng) for _ in range(4)]
        pairs = []
        for _ in range(2):
            r = rng.randint(4, 11)
            pairs.append((r, rng.randint(r + 2, 2 * r)))
        (r2, l2), (r3, l3) = pairs
        need(r2 != r3 and l2 != l3 and l2 <= 1.8 * r2)
        x, one, two, length = equal_tangent_equation(rng)
    kite = "PA PB OA OB"
    sides = two_tangents(radius=r2, tangent=l2)
    outline = two_tangents(radius=r3, tangent=l3)
    algebra = two_tangents(
        radius=10 if rng is None else round(length / 1.6), tangent=length)
    return [
        question("tangent_pairs",
                 "Name two isosceles triangles. Explain why each one is "
                 "isosceles.",
                 "Triangle APB, because PA = PB (tangents from the same "
                 "point). Triangle AOB, because OA = OB (radii).",
                 ["The two tangents match each other and the two radii "
                  "match each other."],
                 draw(two_tangents(apex), kite + " AB", "PABO", turns[0])),
        question("tangent_length", "Find the lengths of PB and OB.",
                 "PB = %s and OB = %s." % (cm(l2), cm(r2)),
                 [EQUAL, "OA = OB because both are radii."],
                 draw(sides, "PB OB AB", "PABO", turns[1],
                      extra=(labelled("PA", cm(l2), "B"),
                             labelled("OA", cm(r2), "B")))),
        question("tangent_perimeter",
                 "Find the perimeter of the shape OAPB.",
                 "%s." % cm(2 * (r3 + l3)),
                 [EQUAL + " OA = OB because both are radii.",
                  "%d + %d + %d + %d = %d."
                  % (r3, l3, l3, r3, 2 * (r3 + l3))],
                 draw(outline, "PB OB", "PABO", turns[2],
                      extra=(labelled("PA", cm(l3), "B"),
                             labelled("OA", cm(r3), "B")))),
        question("tangent_algebra",
                 "Find x, then find the length of each tangent.",
                 "x = %d. PA = PB = %s." % (x, cm(length)),
                 [EQUAL] + solve_equal(x, one, two)
                 + ["%d × %d %s %d = %d."
                    % (one[0], x, "+" if one[1] > 0 else "−", abs(one[1]),
                       length)],
                 draw(algebra, "", "PAB", turns[3],
                      extra=(labelled("PA", "(%s) cm" % linear(*one), "O"),
                             labelled("PB", "(%s) cm" % linear(*two),
                                      "O")))),
    ]


# ---- D. Discovering the alternate segment theorem (Stages 11-13) -----

SEMI = "AD is a diameter, so ABD is an angle in a semicircle: 90°."
WHOLE = "UT AB AD BD"


def discovery_picture(link, edges, names, *angles, helped=False):
    t, c, turn = link["discovery"]
    return draw(tangent_points(t, D=90, C=c), edges, names, turn,
                angles=angles, fills=(("ABD", "green"),) if helped else ())


def s11_already_find(rng, link):
    t = link["discovery"][0]
    told = given("TAB", t, "peach")

    def picture(*angles):
        return discovery_picture(link, WHOLE, "UATOBD", told, *angles,
                                 helped=True)

    return [
        question("tangent_right", "Find angle OAB, marked x.",
                 found("OAB", 90 - t), [from_right(t)],
                 discovery_picture(link, "UT AB OA", "UATOB", told,
                                   wanted("OAB"))),
        question("tangent_discover",
                 "AO has been extended to D. Find angle ABD, marked x.",
                 found("ABD", 90), [SEMI], picture(wanted("ABD"))),
        question("tangent_discover",
                 "AD is a diameter. Find angle ADB, marked x.",
                 found("ADB", t),
                 [from_right(t) + " So DAB = %s." % deg(90 - t), SEMI,
                  "Angles in a triangle: 180° − 90° − %s = %s."
                  % (deg(90 - t), deg(t))],
                 picture(wanted("ADB"))),
        question("tangent_compare",
                 ["AD is a diameter. Compare angle TAB with angle ADB. What "
                  "do you notice?",
                  "Use angle DAB to explain why."],
                 "They are equal. Each one is 90° take away angle DAB.",
                 ["TAB and DAB make the right angle at A.",
                  "ADB and DAB are the two smaller angles in a right-angled "
                  "triangle."],
                 picture(wanted("ADB", None, "green"))),
    ]


ALTERNATE = ("The angle between a tangent and a chord equals the angle in "
             "the alternate segment.")


def s12_move_the_vertex(rng, link):
    t = link["discovery"][0]
    both = WHOLE + " AC BC"
    told = given("TAB", t)
    return [
        question("tangent_discover",
                 "Use the diameter AD to find angle ADB, marked x.",
                 found("ADB", t),
                 [from_right(t) + " So DAB = %s." % deg(90 - t), SEMI,
                  "180° − 90° − %s = %s." % (deg(90 - t), deg(t))],
                 discovery_picture(link, WHOLE, "UATOBD", told,
                                   wanted("ADB"))),
        question("tangent_discover",
                 "C is another point on the circle. Find angle ACB, marked "
                 "x.",
                 found("ACB", t),
                 ["Angles in the same segment are equal, so ACB = ADB."],
                 discovery_picture(link, both, "UATOBCD", given("ADB", t),
                                   wanted("ACB"))),
        question("tangent_compare",
                 "Explain why the marked angle ACB must equal angle TAB.",
                 "TAB = ADB, using the diameter. ADB = ACB, because they are "
                 "in the same segment. So TAB = ACB.",
                 ["Both angles are %s." % deg(t)],
                 discovery_picture(link, both, "UATOBCD",
                                   given("TAB", t, "peach"),
                                   wanted("ACB", None, "green"))),
        question("tangent_alternate",
                 "The diameter has been removed. Find angle ACB, marked x.",
                 found("ACB", t),
                 ["This is the alternate segment theorem. " + ALTERNATE],
                 discovery_picture(link, "UT AB AC BC", "UATBC", told,
                                   wanted("ACB"))),
    ]


def s13_recover_the_rule(rng, link):
    told = given("TAB", "t")

    def picture(*angles):
        return discovery_picture(link, WHOLE, "UATOBD", told, *angles)

    return [
        question("tangent_symbol",
                 "Write the marked angle DAB in terms of t.",
                 "Angle DAB = 90° − t.", [RIGHT],
                 picture(wanted("DAB", None))),
        question("tangent_compare", "Explain why angle ABD is 90°.",
                 "AD is a diameter, and the angle in a semicircle is a right "
                 "angle.",
                 ["This is true whatever the value of t."],
                 picture(wanted("ABD", None))),
        question("tangent_symbol",
                 "Find the marked angle ADB in terms of t.",
                 "Angle ADB = t.",
                 ["DAB = 90° − t and ABD = 90°.",
                  "180° − 90° − (90° − t) = t."],
                 picture(wanted("ADB", None))),
        question("tangent_compare",
                 "C is another point on the circle. Explain why the marked "
                 "angle ACB must also be t.",
                 "ACB = ADB, because both stand on chord AB in the same "
                 "segment. ADB = t, so ACB = t.",
                 [ALTERNATE],
                 discovery_picture(link, WHOLE + " AC BC", "UATOBCD", told,
                                   wanted("ACB", None))),
    ]


# ---- E. Recognising the correct triangle (Stages 14-17) --------------

INSCRIBED = "UT AB AC BC"
OTHER = "UT AB AE BE"
BOTH = "UT AB AC BC AE BE"


def inscribed(t, c, edges, turn, *angles, e=None, **options):
    """UT with triangle ABC, triangle ABE or both.

    C is across chord AB from ray AT. E is on the short arc, on the same
    side as AT.
    """
    others = {name: place for name, place in (("C", c), ("E", e))
              if name in edges}
    names = "UATB" + "".join(others)
    return draw(tangent_points(t, **others), edges, names, turn,
                angles=angles, **options)


def matched(size):
    return "Alternate segment theorem: " + size


def s14_follow_the_chord(rng, link):
    t, c, turn = link["follow"]

    def picture(edges=INSCRIBED, **options):
        return inscribed(t, c, edges, turn, wanted("TAB", None, "peach"),
                         **options)

    return [
        question("tangent_follow",
                 "Name the point where the tangent touches the circle.",
                 "A.", ["A is the only point where UT meets the circle."],
                 picture()),
        question("tangent_follow",
                 "Angle TAB is marked. It is between the tangent and which "
                 "chord?",
                 "AB.", ["The sides of angle TAB are AT and AB. AT is part "
                         "of the tangent."],
                 picture()),
        question("tangent_follow",
                 "The chord is highlighted. Name its two ends.",
                 "A and B.",
                 ["These are the outside letters of the angle to look for."],
                 picture("UT AC BC",
                         extra=(segment("AB", role="highlight"),))),
        question("tangent_match",
                 "Which angle in triangle ABC must equal the marked angle?",
                 "Angle ACB.",
                 ["Start and finish at the ends of the chord, A and B. The "
                  "third point, C, goes in the middle.", ALTERNATE],
                 picture()),
    ]


def s15_is_it_inscribed(rng, link):
    t, c, inside, turn = link["inside"]
    points = dict(tangent_points(t, C=c), X=inside)
    told = given("TAB", t)

    def picture(edges, names, *angles, **options):
        return draw(points, "UT AB " + edges, "UATB" + names, turn,
                    angles=(told,) + angles, **options)

    missing = ("X must be on the circle, in the segment on the other side of "
               "AB from angle TAB.")
    return [
        question("tangent_applies",
                 "Can you use the alternate segment theorem to find angle "
                 "ACB? Explain.",
                 "Yes. C is on the circle, on the other side of AB from "
                 "angle TAB. " + found("ACB", t),
                 [ALTERNATE],
                 picture("AC BC", "C", wanted("ACB", None, "green"),
                         fills=(("ABC", "green"),))),
        question("tangent_applies",
                 "Does the alternate segment theorem tell you that angle AXB "
                 "is %s? Explain." % deg(t),
                 "No. X is inside the circle, not on it.",
                 ["The theorem needs all three corners of the triangle to be "
                  "on the circle."],
                 picture("AX BX", "X", wanted("AXB", None, "peach"),
                         fills=(("ABX", "peach"),), dots="X")),
        question("tangent_applies",
                 "Which angle must be %s, ACB or AXB? Explain how you know."
                 % deg(t),
                 "ACB. A, B and C are all on the circle, but X is inside it.",
                 [ALTERNATE],
                 picture("AC BC AX BX", "CX", dots="X")),
        question("tangent_condition",
                 ["A student says that angle AXB is %s because A and B are "
                  "both on the circle." % deg(t),
                  "What has the student missed?"],
                 "The third corner matters too. " + missing,
                 ["We cannot find angle AXB from angle TAB alone."],
                 picture("AX BX", "X", dots="X")),
    ]


def in_words(name, size):
    """For a size with no clear space beside its angle in the drawing."""
    return "Angle %s = %s. " % (name, deg(size))


def straight(size):
    return ("Angles on a straight line: UAB = 180° − %s = %s."
            % (deg(size), deg(180 - size)))


def s16_which_side(rng, link):
    t, c, e, turn = link["two_sides"]
    told, near_e = given("TAB", t), angle("TAB")

    def picture(edges, *angles, **options):
        return inscribed(t, c, edges, turn, *angles, e=e, **options)

    return [
        question("tangent_alternate", "Find angle ACB, marked x.",
                 found("ACB", t),
                 [matched("ACB = TAB."),
                  "C is on the other side of AB from angle TAB."],
                 picture(INSCRIBED, told, wanted("ACB", "x", "green"),
                         fills=(("ABC", "green"),))),
        question("tangent_condition",
                 [in_words("TAB", t) + "A student says that angle AEB is "
                  "also %s because E is on the circle." % deg(t),
                  "Is the student correct? Explain."],
                 "No. E is on the same side of AB as angle TAB, so it is in "
                 "the wrong segment.",
                 ["Being on the circle is not enough. The point must be on "
                  "the other side of the chord from the tangent angle."],
                 picture(OTHER, near_e, wanted("AEB", None, "peach"),
                         fills=(("ABE", "peach"),))),
        question("tangent_two_angles",
                 in_words("TAB", t)
                 + "Find angle ACB, marked x, and angle AEB, marked y.",
                 "Angle ACB = %s, angle AEB = %s." % (deg(t), deg(180 - t)),
                 [matched("ACB = TAB = %s." % deg(t)),
                  "ACBE is a cyclic quadrilateral, so its opposite angles "
                  "add up to 180°.",
                  "180° − %s = %s." % (deg(t), deg(180 - t))],
                 picture(BOTH, near_e, wanted("ACB", "x", "green"),
                         wanted("AEB", "y", "peach"))),
        question("tangent_match",
                 "The other tangent angle, UAB, is now marked. Which angle in "
                 "triangle AEB is equal to it?",
                 "Angle AEB.",
                 ["E is on the other side of AB from angle UAB, so the "
                  "alternate segment theorem now matches them."],
                 picture(OTHER, wanted("UAB", None, "peach"))),
    ]


def s17_find_the_match(rng, link):
    t, c, turn = link["match"]
    if rng is None:
        (t3, c3, turn3), (t4, e4, turn4) = (55, 145, (0, True)), (
            40, 310, FLAT)
    else:
        t3 = tangent_angle(rng, 32, 66)
        c3, turn3 = third_point(rng, t3), any_turn(rng)
        t4 = tangent_angle(rng, 36, 64)
        e4, turn4 = short_arc_point(rng, t4), any_turn(rng)
    ask = "Name the angle that is equal to the marked angle %s."

    def pair(told, answer, fig):
        side = "C" if "C" in told + answer else "E"
        ray = "TAB" if side == "C" else "UAB"
        return question(
            "tangent_match", ask % told, "Angle %s." % answer,
            ["The chord is AB. %s is on the other side of it from angle %s."
             % (side, ray)], fig)

    return [
        pair("TAB", "ACB",
             inscribed(t, c, INSCRIBED, turn, wanted("TAB", None))),
        pair("ACB", "TAB",
             inscribed(t, c, INSCRIBED, turn, wanted("ACB", None))),
        pair("TAB", "ACB",
             inscribed(t3, c3, INSCRIBED, turn3, wanted("TAB", None))),
        pair("AEB", "UAB",
             inscribed(t4, None, OTHER, turn4, wanted("AEB", None), e=e4)),
    ]


# ---- F. Using the alternate segment theorem (Stages 18-21) -----------

def forward(t, c, turn, helped=False):
    return question(
        "tangent_alternate", "Find angle ACB, marked x.", found("ACB", t),
        [ALTERNATE, "So ACB = TAB."],
        inscribed(t, c, INSCRIBED, turn, given("TAB", t), wanted("ACB"),
                  fills=(("ABC", "green"),) if helped else ()))


def backward(t, c, turn):
    return question(
        "tangent_alternate", "Find angle TAB, marked x.", found("TAB", t),
        [ALTERNATE, "So TAB = ACB."],
        inscribed(t, c, INSCRIBED, turn, given("ACB", t), wanted("TAB")))


def three_triangles(rng, first):
    """Three more tangent angles, all different from the linked one."""
    sizes = rng.sample([v for v in range(30, 67) if abs(v - 45) >= 2], 3)
    need(first not in sizes)
    return [(t, third_point(rng, t), any_turn(rng)) for t in sizes]


def s18_to_the_triangle(rng, link):
    first = link["both_ways"]
    others = ((48, 125, FLAT), (62, 125, (90, False)), (29, 125, (0, True))
              ) if rng is None else three_triangles(rng, first[0])
    return [forward(*first, helped=True)] + [forward(*o) for o in others]


def s19_to_the_tangent(rng, link):
    first = link["both_ways"]
    others = ((56, 125, FLAT), (41, 125, (150, False)), (67, 125, (60, True))
              ) if rng is None else three_triangles(rng, first[0])
    return [backward(*first)] + [backward(*o) for o in others]


def other_side(t, e, turn, told, asked):
    """AEB = UAB = 180° − TAB. told and asked are two of the three."""
    big = 180 - t
    size = {"TAB": t, "UAB": big, "AEB": big}
    link = matched("%s = %s." % (("AEB", "UAB") if asked == "AEB"
                                 else ("UAB", "AEB")))
    if told == "TAB":
        steps = [straight(t), matched("AEB = UAB = %s." % deg(big))]
    elif asked == "TAB":
        steps = [matched("UAB = AEB = %s." % deg(big)),
                 "Angles on a straight line: 180° − %s = %s."
                 % (deg(big), deg(t))]
    else:
        steps = [link, "E is on the other side of AB from angle UAB."]
    ask, mark = "Find angle %s, marked x." % asked, given(told, size[told])
    if told == "TAB":
        ask, mark = in_words(told, t) + ask, angle(told)
    return question(
        "tangent_other", ask, found(asked, size[asked]), steps,
        inscribed(t, None, OTHER, turn, mark, wanted(asked), e=e))


def s20_the_other_angle(rng):
    if rng is None:
        cases = ((40, 310, FLAT), (55, 325, FLAT), (48, 318, FLAT),
                 (62, 332, FLAT))
    else:
        # A printed obtuse size at E needs the deeper segments.
        shallow = rng.sample([v for v in range(40, 65) if abs(v - 45) >= 2],
                             2)
        deep = rng.sample(range(56, 67), 2)
        need(len({*shallow, *deep}) == 4)
        sizes = shallow[0], deep[0], shallow[1], deep[1]
        cases = [(t, short_arc_point(rng, t), any_turn(rng)) for t in sizes]
    pairs = (("UAB", "AEB"), ("AEB", "UAB"), ("TAB", "AEB"), ("AEB", "TAB"))
    return [other_side(*case, *pair) for case, pair in zip(cases, pairs)]


def s21_complete_the_triangle(rng):
    if rng is None:
        sizes, turns = ((40, 65), (52, 70), (35, 82), (62, 48)), (FLAT,) * 4
    else:
        sizes = []
        for _ in range(4):
            t = tangent_angle(rng, 32, 64)
            sizes.append((t, (270 - third_point(rng, t)) // 2))
        need(len({t for t, _ in sizes}) == 4)
        turns = [any_turn(rng) for _ in range(4)]

    def total(first, second):
        return ("Angles in a triangle: 180° − %s − %s = %s."
                % (deg(first), deg(second), deg(180 - first - second)))

    def solve(index, told, asked, answer, steps):
        t, b = sizes[index]
        size = {"TAB": t, "ABC": b, "BAC": 180 - t - b}
        ask, shown = "Find angle %s, marked x." % asked, told
        if asked == "UAB":
            # BAC is part of UAB, so two labels there would be confusing.
            ask, shown = in_words("BAC", size["BAC"]) + ask, ("ABC",)
        return question(
            "tangent_triangle", ask, found(asked, answer), steps,
            inscribed(t, 270 - 2 * b, INSCRIBED, turns[index],
                      *(given(name, size[name]) for name in shown),
                      wanted(asked)))

    (t1, b1), (t2, b2), (t3, b3), (t4, b4) = sizes
    a1, a2, a3, a4 = (180 - t - b for t, b in sizes)
    return [
        solve(0, ("TAB", "ABC"), "BAC", a1,
              [matched("ACB = TAB = %s." % deg(t1)), total(t1, b1)]),
        solve(1, ("TAB", "BAC"), "ABC", b2,
              [matched("ACB = TAB = %s." % deg(t2)), total(t2, a2)]),
        solve(2, ("BAC", "ABC"), "TAB", t3,
              [total(a3, b3) + " So ACB = %s." % deg(t3),
               matched("TAB = ACB = %s." % deg(t3))]),
        solve(3, ("BAC", "ABC"), "UAB", 180 - t4,
              [total(a4, b4) + " So ACB = %s." % deg(t4),
               matched("TAB = ACB = %s." % deg(t4)), straight(t4)]),
    ]


# ---- G. Independent review (Stages 22-24) ----------------------------

def s22_what_can_we_find(rng, link):
    q, c, turn = link["explore"]
    s = (180 - q) // 2
    points = two_tangents(q)
    points.update(circle.place({"C": c}))

    def picture(*angles):
        return draw(points, "PA PB OA OB AB AC BC", "PABOC", turn,
                    angles=(given("APB", q),) + angles)

    return [
        question("tangent_pairs",
                 "Name two pairs of equal lengths. Give a reason for each "
                 "pair.",
                 "PA = PB, because tangents from the same point are equal. "
                 "OA = OB, because both are radii.",
                 ["Each pair makes an isosceles triangle with AB."],
                 picture()),
        question("tangent_explore",
                 "Name two right angles in the diagram. Explain how you "
                 "know.",
                 "Angle OAP = 90°, angle OBP = 90°.",
                 [RIGHT], picture()),
        question("tangent_explore", "Find angle PAB and angle PBA.",
                 "Angle PAB = %s, angle PBA = %s." % (deg(s), deg(s)),
                 [EQUAL, "(180° − %s) ÷ 2 = %s." % (deg(q), deg(s))],
                 picture()),
        question("tangent_routes",
                 "Find angle ACB, marked x, in two different ways.",
                 found("ACB", s),
                 ["First way: PAB = (180° − %s) ÷ 2 = %s. By the alternate "
                  "segment theorem, ACB = PAB." % (deg(q), deg(s)),
                  "Second way: angles in OAPB add up to 360°, so AOB = "
                  "360° − 90° − 90° − %s = %s." % (deg(q), deg(2 * s)),
                  ct.STAR_TREK + " %s ÷ 2 = %s." % (deg(2 * s), deg(s))],
                 picture(wanted("ACB"))),
    ]


def s23_which_fact(rng):
    if rng is None:
        t1, s, c3, (t4, e4) = 34, 53, 140, (49, 319)
        turns = (FLAT,) * 4
    else:
        t1 = tangent_angle(rng, 30, 60)
        s = tangent_angle(rng, 43, 58)
        t4 = tangent_angle(rng, 46, 64)
        need(len({t1, s, t4}) == 3)
        c3, e4 = third_point(rng, s), short_arc_point(rng, t4)
        turns = [any_turn(rng) for _ in range(4)]
    q, told = 180 - 2 * s, given("OBA", 90 - t1)
    return [
        question("tangent_chain", "Find angle TAB, marked x.",
                 found("TAB", t1),
                 ["Draw OA. " + RADII, base_step("OAB", 90 - t1),
                  from_right(90 - t1)],
                 missing_radius(t1, turns[0], told, wanted("TAB")),
                 worked=missing_radius(t1, turns[0], told,
                                       given("TAB", t1),
                                       given("OAB", 90 - t1), worked=True)),
        question("tangent_isosceles", "Find angle PBA, marked x.",
                 found("PBA", s),
                 [EQUAL + " Triangle APB is isosceles.",
                  "(180° − %s) ÷ 2 = %s." % (deg(q), deg(s))],
                 draw(two_tangents(q), "PA PB AB", "PAB", turns[1],
                      angles=(given("APB", q), wanted("PBA")))),
        forward(s, c3, turns[2]),
        other_side(t4, e4, turns[3], "TAB", "AEB"),
    ]


def matching_equation(rng, low, high, pairs, limit):
    """(x, (p, c), (q, d), size) with px + c = qx + d = size."""
    p, q = rng.choice(pairs)
    x, size = rng.randint(4, 16), rng.randint(low, high)
    c, d = size - p * x, size - q * x
    need(2 <= abs(c) <= limit and 2 <= abs(d) <= limit)
    need(x not in (abs(c), abs(d)))
    return x, (p, c), (q, d), size


def substituted(x, one, size, unit=""):
    return ("%d × %d %s %d = %d%s."
            % (one[0], x, "+" if one[1] > 0 else "−", abs(one[1]), size,
               unit))


def s24_explain(rng, link):
    if rng is None:
        x1, one, two, size1, r1 = 7, (4, -3), (2, 11), 25, 15
        x2, three, four, size2, c2 = 15, (3, 5), (5, -25), 50, 140
        turns, (t3, c3) = (FLAT,) * 3, (40, 125)
    else:
        x1, one, two, size1 = matching_equation(
            rng, 14, 38, ((4, 2), (5, 3), (2, 4), (3, 5)), 15)
        r1 = round(size1 / 1.6)
        x2, three, four, size2 = matching_equation(
            rng, 48, 62, ((3, 5), (2, 4), (5, 3), (4, 2)), 30)
        c2 = third_point(rng, size2)
        t3 = tangent_angle(rng, 32, 62)
        need(t3 != size2)
        c3 = third_point(rng, t3)
        turns = [any_turn(rng) for _ in range(3)]
    t4, c4, e4, turn4 = link["last_error"]
    outer = two_tangents(radius=r1, tangent=size1)
    return [
        question("tangent_algebra",
                 "Find x, then find the length of each tangent.",
                 "x = %d. PA = PB = %s." % (x1, cm(size1)),
                 [EQUAL] + solve_equal(x1, one, two)
                 + [substituted(x1, one, size1)],
                 draw(outer, "", "PAB", turns[0],
                      extra=(labelled("PA", "(%s) cm" % linear(*one), "O"),
                             labelled("PB", "(%s) cm" % linear(*two),
                                      "O")))),
        question("tangent_algebra",
                 ["Angle TAB = (%s)° and angle ACB = (%s)°."
                  % (linear(*three), linear(*four)),
                  "Find x, then find the size of each angle."],
                 "x = %d. Angle TAB = %s, angle ACB = %s."
                 % (x2, deg(size2), deg(size2)),
                 [matched("TAB = ACB.")] + solve_equal(x2, three, four)
                 + [substituted(x2, three, size2, "°")],
                 inscribed(size2, c2, INSCRIBED, turns[1],
                           wanted("TAB", None), wanted("ACB", None))),
        question("tangent_routes",
                 "Find angle ACB, marked x, in two different ways.",
                 found("ACB", t3),
                 ["First way: TAB = 90° − %s = %s. By the alternate segment "
                  "theorem, ACB = TAB." % (deg(90 - t3), deg(t3)),
                  "Second way: OA = OB, so OBA = %s and AOB = 180° − %s − "
                  "%s = %s." % (deg(90 - t3), deg(90 - t3), deg(90 - t3),
                                deg(2 * t3)),
                  ct.STAR_TREK + " %s ÷ 2 = %s." % (deg(2 * t3), deg(t3))],
                 draw(tangent_points(t3, C=c3), "UT AB OA OB AC BC",
                      "UATOBC", turns[2],
                      angles=(given("OAB", 90 - t3), wanted("ACB")))),
        question("tangent_two_angles",
                 [in_words("TAB", t4) + "A student says that angles ACB and "
                  "AEB must both be %s, because all the corners of both "
                  "triangles are on the circle." % deg(t4),
                  "Explain the mistake. Then find angle ACB, marked x, and "
                  "angle AEB, marked y."],
                 "C and E are on opposite sides of AB. Only C is in the "
                 "alternate segment for angle TAB. Angle ACB = %s, angle "
                 "AEB = %s." % (deg(t4), deg(180 - t4)),
                 [matched("ACB = TAB = %s." % deg(t4)),
                  "Opposite angles of cyclic quadrilateral ACBE add up to "
                  "180°. 180° − %s = %s." % (deg(t4), deg(180 - t4)),
                  "AEB also equals UAB, the other tangent angle."],
                 inscribed(t4, c4, BOTH, turn4, angle("TAB"),
                           wanted("ACB"), wanted("AEB", "y"), e=e4)),
    ]


# ---- Assembly --------------------------------------------------------

def builders(seed):
    link = linked(seed)
    return (
        s01_where_does_it_touch,
        s02_which_radius,
        s03_complete_the_right_angle,
        partial(s04_another_radius, link=link),
        partial(s05_working_backwards, link=link),
        partial(s06_what_could_you_draw, link=link),
        partial(s07_cut_down_the_middle, link=link),
        s08_equal_lengths,
        s09_familiar_triangle,
        s10_which_equal_lengths,
        partial(s11_already_find, link=link),
        partial(s12_move_the_vertex, link=link),
        partial(s13_recover_the_rule, link=link),
        partial(s14_follow_the_chord, link=link),
        partial(s15_is_it_inscribed, link=link),
        partial(s16_which_side, link=link),
        partial(s17_find_the_match, link=link),
        partial(s18_to_the_triangle, link=link),
        partial(s19_to_the_tangent, link=link),
        s20_the_other_angle,
        s21_complete_the_triangle,
        partial(s22_what_can_we_find, link=link),
        s23_which_fact,
        partial(s24_explain, link=link),
    )


signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "circle.tangents", builders(seed), plan.STAGES, seed,
        plan.expected_form, attempts=2000)

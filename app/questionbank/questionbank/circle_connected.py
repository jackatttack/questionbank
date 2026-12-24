"""Connected Circle Theorems v1: familiar geometry hidden in circles.

Role: generate · Part of: questionbank/circle_theorems · Pure

Built to docs/CIRCLE_CONNECTED.txt. Every builder takes rng: None returns
the authored Set A; a Random gives a fresh set with the same teaching
purpose. The drawing never shows a line the student is meant to discover.
The answer key adds it in the highlight colour.

Cases used by more than one stage are drawn once per seed in linked(),
each from its own random stream, so adding a case never changes another.
"""

from functools import partial
import math
from random import Random

from . import circle_connected_plan as plan
from . import circle_tangents as tangents
from . import circle_theorems as ct
from . import geometry_circle as circle
from . import geometry_composite as shapes
from . import ladder_kit
from .geometry_figure import figure, segment


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

need, deg, found, question = ct.need, ct.deg, ct.found, ct.question
given, wanted = ct.given, ct.wanted
draw, cm, any_turn = tangents.draw, tangents.cm, tangents.any_turn
FLAT = tangents.FLAT
UNEVEN = (-10, False)         # puts C at the top and AB on a slope


# ---- Reasons used more than once -------------------------------------

STAR_TREK = ct.STAR_TREK
SEMICIRCLE = "The angle in a semicircle is 90°."
SAME_SEGMENT = "Angles in the same segment are equal"


def triangle(*sizes):
    """The third angle of a triangle, worked in one line."""
    return ("Angles in a triangle: 180° − %s − %s = %s."
            % (*map(deg, sizes), deg(180 - sum(sizes))))


def halved(size, name):
    return STAR_TREK + " %s = %s ÷ 2 = %s." % (name, deg(size),
                                              deg(size / 2))


def doubled(size, name):
    return STAR_TREK + " %s = 2 × %s = %s." % (name, deg(size),
                                              deg(2 * size))


# ---- Constructions ---------------------------------------------------

def hidden(a, b):
    """OAC = a and OBC = b with O inside triangle ABC, so ACB = a + b."""
    return circle.place({"A": 270 - 2 * a, "B": 270 + 2 * b, "C": 90})


def outside(a, b):
    """OAC = a and OBC = b with OC outside angle ACB, so ACB = a − b."""
    return circle.place({"A": 270 - 2 * a, "B": 270 - 2 * b, "C": 90})


def crossing(positions):
    """A, B, C and D in order round the circle, with AC and BD at X."""
    points = circle.place(positions)
    points["X"] = circle.crossing_point(points["A"], points["C"],
                                          points["B"], points["D"])
    return points


def parallel_chords(p, q):
    """AB parallel to DC. Angles BAC, ACD, ABD and BDC are (p + q) ÷ 2."""
    return crossing({"A": 180 + p, "B": 360 - p, "C": q, "D": 180 - q})


def crossed_chords(start, across, u, v):
    """BAC = u and ACD = v. AB cuts off an arc of the given size."""
    end = start + across
    return crossing({"A": start, "B": end, "C": end + 2 * u,
                     "D": start - 2 * v})


def hexagon():
    return circle.place({name: 180 + 60 * i for i, name in
                         enumerate("ABCDEF")})


SIDES = "AB BC CD DE EF FA"


# ---- Cases shared between stages -------------------------------------

def uneven(a, b, gap=4):
    need(abs(a - b) >= gap)
    return a, b


def draw_explore(rng):
    """Stage 1: (angle CAB, position of D, turn). AB is a diameter."""
    size = rng.randint(28, 52)
    need(abs(size - 45) >= 3)
    d = rng.randint(2 * size + 28, 152)
    return size, d, any_turn(rng)


def draw_hidden(rng):
    """The hidden radius, met in stages 4, 5, 6 and 7: (a, b, turn)."""
    a, b = uneven(rng.randint(20, 40), rng.randint(20, 40))
    need(a + b <= 74)
    return a, b, any_turn(rng)


def draw_same_total(rng):
    """Three cases (a, b, turn) with one total. Stage 5 Q2-4 and later."""
    total = rng.randint(56, 74)
    first = rng.sample(range(22, 43), 3)
    pairs = [uneven(a, total - a) for a in first]
    need(all(22 <= b <= 42 for _, b in pairs))
    need(len({frozenset(pair) for pair in pairs}) == 3)
    return [(a, b, any_turn(rng)) for a, b in pairs]


def draw_outside(rng):
    """OC outside the angle, in stage 7 Q2-3 and later: (a, b, turn)."""
    a, b = rng.randint(48, 66), rng.randint(19, 32)
    need(24 <= a - b <= 45)
    return a, b, any_turn(rng)


def parallel_pair(rng):
    p, q = rng.randint(14, 60), rng.randint(14, 60)
    need((p + q) % 2 == 0 and abs(p - q) >= 12)
    need(26 <= (p + q) // 2 <= 42)
    return p, q


def draw_parallel(rng):
    """Stage 8 Q1-3 and stage 9 Q1-2: (p, q, turn)."""
    return (*parallel_pair(rng), any_turn(rng))


def draw_hexagon(rng):
    """Stage 11 and a later challenge: (radius in cm, turn)."""
    return rng.randint(4, 12), any_turn(rng)


def draw_tangent_chord(rng):
    """Stage 12: (angle TAB, turn)."""
    return tangents.tangent_angle(rng, 30, 56), any_turn(rng)


def draw_outer(rng):
    """Stage 13 Q1-3: (angle APB, turn)."""
    return rng.randrange(70, 88, 2), any_turn(rng)


def draw_area(rng):
    """Stage 15 Q1-3: (short side, long side, hypotenuse, turn)."""
    return (*rng.choice(AREAS), any_turn(rng))


SET_A_CASES = {
    "explore": (38, 132, FLAT),
    "hidden": (30, 20, FLAT),
    "same_total": [(38, 25, (90, False)), (35, 28, FLAT),
                   (27, 36, (60, True))],
    "outside": (55, 20, FLAT),
    "parallel": (40, 20, FLAT),
    "hexagon": (8, FLAT),
    "tangent_chord": (40, FLAT),
    "outer": (76, FLAT),
    "area": (9, 12, 15, FLAT),
}
CASES = {
    "explore": draw_explore,
    "hidden": draw_hidden,
    "same_total": draw_same_total,
    "outside": draw_outside,
    "parallel": draw_parallel,
    "hexagon": draw_hexagon,
    "tangent_chord": draw_tangent_chord,
    "outer": draw_outer,
    "area": draw_area,
}


def linked(seed):
    if seed == 0:
        return dict(SET_A_CASES)
    result = {}
    for name, make in CASES.items():
        rng = Random("circle.connected.%s.%d" % (name, seed))
        while name not in result:
            try:
                result[name] = make(rng)
            except ValueError:
                continue
    return result


# ---- A. What can we find? (Stages 1-2) -------------------------------

def s01_explore(rng, link):
    size, d, turn = link["explore"]
    points = circle.place({"A": 180, "B": 0, "C": 2 * size, "D": d})
    other = 90 - size

    def picture(*angles):
        return draw(points, "AB AC BC AD BD OC", "ABCDO", turn,
                    angles=(given("CAB", size),) + angles)

    return [
        question("connected_explore",
                 "Name two right angles in the diagram. Explain how you "
                 "know.",
                 "Angle ACB = 90°, angle ADB = 90°.",
                 ["AB is a diameter, so both are angles in a semicircle."],
                 picture()),
        question("connected_explore",
                 "Name two isosceles triangles. Say which sides are equal in "
                 "each one.",
                 "Triangle AOC, with OA = OC. Triangle BOC, with OB = OC.",
                 ["OA, OB and OC are all radii."], picture()),
        question("connected_explore",
                 "Find the sizes of three more angles that are not right "
                 "angles.",
                 "Any three correct angles. For example, angle ABC = %s, "
                 "angle ACO = %s, angle BCO = %s."
                 % (deg(other), deg(size), deg(other)),
                 ["ABC: 180° − 90° − %s = %s." % (deg(size), deg(other)),
                  "ACO = CAO and BCO = CBO, because the radii make isosceles "
                  "triangles.",
                  "Also AOC = %s and COB = %s."
                  % (deg(180 - 2 * size), deg(2 * size))],
                 picture()),
        question("connected_routes",
                 "Find angle COB, marked x, in two different ways.",
                 found("COB", 2 * size),
                 ["First way: " + doubled(size, "COB"),
                  "Second way: ACB = 90°, so ABC = 90° − %s = %s."
                  % (deg(size), deg(other)),
                  "OB = OC, so OCB = %s. " % deg(other)
                  + triangle(other, other)],
                 picture(wanted("COB"))),
    ]


def s02_first_step(rng):
    if rng is None:
        s1, c1, c2 = 50, 100, 53
        t, c3, s4, c4, d4 = 40, 125, 50, 100, 270
        turns = (UNEVEN, FLAT, FLAT, UNEVEN)
    else:
        s1 = rng.randint(38, 64)
        c1 = 90 + rng.choice((-1, 1)) * rng.randint(4, 24)
        c2 = rng.randint(28, 62)
        need(abs(c2 - 45) >= 3)
        t = tangents.tangent_angle(rng, 34, 62)
        c3 = tangents.third_point(rng, t)
        s4 = rng.randint(46, 64)
        need(s4 != s1)
        c4 = 90 + rng.choice((-1, 1)) * rng.randint(4, 24)
        d4 = 270 + rng.choice((-1, 1)) * rng.randint(4, s4 // 3)
        turns = [any_turn(rng) for _ in range(4)]
    b3 = ct.Fraction(270 - c3, 2)
    star = circle.place({"A": 270 - s1, "B": 270 + s1, "C": c1})
    half = circle.place({"A": 180, "B": 0, "C": 2 * c2})
    four = circle.place({"A": 270 - s4, "B": 270 + s4, "C": c4, "D": d4})
    return [
        question("connected_first",
                 "You want to find angle OAB, marked x. What could you find "
                 "first?",
                 "Angle AOB = %s, because it is twice angle ACB."
                 % deg(2 * s1),
                 ["Triangle OAB is isosceles, so angle AOB then gives you x.",
                  "Another good start is OA = OB, because both are radii."],
                 draw(star, "CA CB OA OB AB", "ABCO", turns[0],
                      angles=(given("ACB", s1), wanted("OAB")))),
        question("connected_first",
                 "AB is a diameter. You want to find angle ABC, marked x. "
                 "What could you find first?",
                 "Angle ACB = 90°, because AB is a diameter.",
                 [SEMICIRCLE, "The angles in triangle ABC then give you x."],
                 draw(half, "AB BC AC", "ABCO", turns[1],
                      angles=(given("CAB", c2), wanted("ABC")))),
        question("connected_first",
                 "UT is a tangent at A. You want to find angle BAC, marked "
                 "x. Which angle does the tangent help you find first?",
                 found("ACB", t),
                 [tangents.ALTERNATE, "You need angle ABC for the next step, "
                  "but not for this one."],
                 draw(tangents.tangent_points(t, C=c3), "UT AB BC AC",
                      "UATBC", turns[2],
                      angles=(given("TAB", t), given("ABC", b3),
                              wanted("BAC")))),
        question("connected_compare",
                 ["You want to find angle ADB, marked x. Alex says to draw "
                  "OA and OB. Sam says to look at the cyclic quadrilateral.",
                  "Are both ideas useful? Which is quicker?"],
                 "Yes, both work. Sam's is quicker. " + found("ADB",
                                                             180 - s4),
                 ["Sam: opposite angles add up to 180°, so ADB = 180° − %s = "
                  "%s." % (deg(s4), deg(180 - s4)),
                  "Alex: AOB = 2 × %s = %s, so the reflex angle is 360° − "
                  "%s = %s. Half of that is %s."
                  % (deg(s4), deg(2 * s4), deg(2 * s4), deg(360 - 2 * s4),
                     deg(180 - s4))],
                 draw(four, "CA CB DA DB AB", "ABCDO", turns[3],
                      angles=(given("ACB", s4), wanted("ADB")))),
    ]


# ---- B. Hidden isosceles triangles (Stages 3-5) ----------------------

def s03_equal_radii(rng):
    if rng is None:
        s1, c1, s2, c2, s3, s4 = 50, 90, 56, 100, 34, 56
        turns = (FLAT, UNEVEN, FLAT, FLAT)
    else:
        s1, s2 = rng.sample(range(36, 66), 2)
        c1, c2 = (90 + rng.choice((-1, 1)) * rng.randint(4, 24)
                  for _ in range(2))
        s3, s4 = rng.randint(26, 42), rng.randint(48, 64)
        need(s3 + s4 != 90 and 45 not in (s1, s2))
        turns = [any_turn(rng) for _ in range(4)]

    def star(s, c, turn, *angles):
        return draw(circle.place({"A": 270 - s, "B": 270 + s, "C": c}),
                    "OA OB AB AC CB", "ABCO", turn, angles=angles)

    def half(s, turn, *angles):
        """AB is a diameter and CAB = s."""
        return draw(circle.place({"A": 180, "B": 0, "C": 2 * s}),
                    "AB AC BC OC", "ABCO", turn, angles=angles)

    o3 = 90 - s3
    return [
        question("connected_radii", "Find angle OAB, marked x.",
                 found("OAB", 90 - s1),
                 [doubled(s1, "AOB"),
                  "OA = OB, so OAB = OBA. (180° − %s) ÷ 2 = %s."
                  % (deg(2 * s1), deg(90 - s1))],
                 star(s1, c1, turns[0], given("ACB", s1), wanted("OAB"))),
        question("connected_radii", "Find angle ACB, marked x.",
                 found("ACB", s2),
                 ["OA = OB, so OBA = %s. " % deg(90 - s2)
                  + triangle(90 - s2, 90 - s2),
                  halved(2 * s2, "ACB")],
                 star(s2, c2, turns[1], given("OAB", 90 - s2),
                      wanted("ACB"))),
        question("connected_radii",
                 "AB is a diameter. Find angle CAB, marked x.",
                 found("CAB", s3),
                 ["OB = OC, so OBC = %s. " % deg(o3) + triangle(o3, o3),
                  halved(2 * s3, "CAB"),
                  "Or use ACB = 90° and the angles in triangle ABC."],
                 half(s3, turns[2], given("BCO", o3), wanted("CAB"))),
        question("connected_radii",
                 "AB is a diameter. Find angle BCO, marked x.",
                 found("BCO", 90 - s4),
                 [SEMICIRCLE + " So ACB = 90°.",
                  "90° − %s = %s." % (deg(s4), deg(90 - s4)),
                  "Or use OA = OC and OB = OC to find the base angles."],
                 half(s4, turns[3], given("ACO", s4), wanted("BCO"))),
    ]


RADII = "CA CB OA OB"
OC = segment("OC", role="highlight")
TWO_TRIANGLES = (("AOC", "green"), ("BOC", "peach"))


def lower(a, b):
    return given("OAC", a), given("OBC", b)


def revealed(points, turn, *angles, drawn=RADII):
    """The answer key: OC and the two isosceles triangles it makes."""
    return draw(points, drawn, "ABCO", turn, angles=angles, extra=(OC,),
                fills=TWO_TRIANGLES, equal="OA OB OC")


def base_angles(a, b, start=""):
    """Two isosceles triangles. start is "Draw OC. " when it is hidden."""
    return [start + "OA = OC, so ACO = OAC = %s." % deg(a),
            "OB = OC, so OCB = OBC = %s." % deg(b)]


def add_parts(a, b):
    return ("OC is inside angle ACB, so ACB = %s + %s = %s."
            % (deg(a), deg(b), deg(a + b)))


def s04_two_triangles(rng, link):
    a, b, turn = link["hidden"]
    if rng is None:
        a4, b4, turn4 = 32, 24, FLAT
    else:
        a4, b4 = uneven(rng.randint(20, 40), rng.randint(20, 40))
        need(a4 + b4 <= 74 and {a4, b4} != {a, b})
        turn4 = any_turn(rng)
    points, fresh = hidden(a, b), hidden(a4, b4)
    whole = RADII + " OC"
    return [
        question("connected_draw",
                 "Draw one line that makes two isosceles triangles.",
                 "The radius OC.",
                 ["OA = OC and OB = OC, so triangles AOC and BOC are "
                  "isosceles."],
                 draw(points, RADII, "ABCO", turn),
                 worked=revealed(points, turn)),
        question("connected_radii",
                 "Find angle ACO, marked x, and angle OCB, marked y.",
                 "Angle ACO = %s, angle OCB = %s." % (deg(a), deg(b)),
                 base_angles(a, b),
                 draw(points, whole, "ABCO", turn,
                      angles=(*lower(a, b), wanted("ACO"),
                              wanted("OCB", "y")))),
        question("connected_hidden", "Find the whole of angle ACB.",
                 found("ACB", a + b),
                 base_angles(a, b) + [add_parts(a, b)],
                 draw(points, whole, "ABCO", turn,
                      angles=(*lower(a, b), wanted("ACB", None)))),
        question("connected_hidden", "Find angle ACB, marked x.",
                 found("ACB", a4 + b4),
                 base_angles(a4, b4, "Draw OC. ") + [add_parts(a4, b4)],
                 draw(fresh, RADII, "ABCO", turn4,
                      angles=(*lower(a4, b4), wanted("ACB"))),
                 worked=revealed(fresh, turn4, *lower(a4, b4))),
    ]


def s05_working_backwards(rng, link):
    cases = [link["hidden"]] + link["same_total"]

    def back(case, told, asked):
        a, b, turn = case
        total = a + b
        size = {"OAC": a, "OBC": b, "ACB": total, "AOB": 2 * total}
        other = "OBC" if asked == "OAC" else "OAC"
        part, rest = (("ACO", "OCB") if asked == "OBC" else ("OCB", "ACO"))
        steps = ["Draw OC. %s = OC, so %s = %s = %s."
                 % ("OA" if other == "OAC" else "OB", part, other,
                    deg(size[other])),
                 "%s = %s − %s = %s." % (rest, deg(total), deg(size[other]),
                                         deg(size[asked])),
                 "%s = OC, so %s = %s."
                 % ("OB" if asked == "OBC" else "OA", asked, rest)]
        if told == "AOB":
            steps.insert(0, halved(2 * total, "ACB"))
        return question(
            "connected_hidden", "Find angle %s, marked x." % asked,
            found(asked, size[asked]), steps,
            draw(hidden(a, b), RADII, "ABCO", turn,
                 angles=(given(told, size[told]), given(other, size[other]),
                         wanted(asked))))

    asks = (("ACB", "OBC"), ("ACB", "OAC"), ("AOB", "OAC"), ("AOB", "OBC"))
    return [back(case, *ask) for case, ask in zip(cases, asks)]


# ---- C. Missing construction lines (Stages 6-7) ----------------------

def equal_to_radius(c):
    """AB is as long as the radius, so triangle AOB is equilateral."""
    return circle.place({"A": 240, "B": 300, "C": c})


def s06_what_could_you_draw(rng, link):
    a, b, turn = link["hidden"]
    if rng is None:
        t, c, turns = 40, 110, (FLAT, FLAT, (180, True))
    else:
        t = tangents.tangent_angle(rng, 30, 60)
        c = 90 + rng.choice((-1, 1)) * rng.randint(10, 34)
        turns = [any_turn(rng) for _ in range(3)]
    points, third = hidden(a, b), equal_to_radius(c)
    six = hexagon()
    base = given("OBA", 90 - t), wanted("TAB")
    help_find = ("You want to find angle %s, marked x. Draw a line that "
                 "would help. What does it tell you?")

    def shape(**options):
        return draw(third, "CA CB AB", "ABCO", turns[1], **options)

    return [
        question("connected_draw", help_find % "ACB",
                 "The radius OC. It makes two isosceles triangles.",
                 base_angles(a, b) + ["These are the two parts of angle "
                                      "ACB."],
                 draw(points, RADII, "ABCO", turn,
                      angles=(*lower(a, b), wanted("ACB"))),
                 worked=revealed(points, turn, *lower(a, b))),
        question("connected_draw",
                 "UT is a tangent at A. " + help_find % "TAB",
                 "The radius OA. It makes a right angle with the tangent and "
                 "an isosceles triangle with OB.",
                 ["OAB = OBA = %s, so TAB = 90° − %s = %s."
                  % (deg(90 - t), deg(90 - t), deg(t))],
                 tangents.missing_radius(t, turns[0], *base),
                 worked=tangents.missing_radius(t, turns[0], *base,
                                                worked=True)),
        question("connected_draw",
                 "AB is the same length as the radius. Which two radii could "
                 "you draw to make a useful triangle? What is special about "
                 "it?",
                 "OA and OB. Triangle AOB is equilateral.",
                 ["OA, OB and AB are all the same length."],
                 shape(),
                 worked=shape(extra=(segment("OA", role="highlight"),
                                     segment("OB", role="highlight")),
                              fills=(("AOB", "green"),),
                              equal="OA OB AB")),
        question("connected_draw",
                 "ABCDEF is a regular hexagon. Which diameter could you draw "
                 "to make a right-angled triangle with AC as one side?",
                 "AD. Triangle ACD has a right angle at C.",
                 [SEMICIRCLE, "CF also works. Triangle ACF has a right angle "
                  "at A."],
                 draw(six, SIDES + " AC", "ABCDEFO", turns[2]),
                 worked=draw(six, SIDES + " AC", "ABCDEFO", turns[2],
                             extra=(segment("AD", role="highlight"),),
                             fills=(("ACD", "green"),), right=("ACD",))),
    ]


def take_away(a, b):
    return ("OC is outside angle ACB, so ACB = %s − %s = %s."
            % (deg(a), deg(b), deg(a - b)))


def s07_where_is_the_radius(rng, link):
    a, b, turn = link["hidden"]
    p, q, turn2 = link["outside"]
    if rng is None:
        p4, q4, turn4 = 60, 22, FLAT
    else:
        p4, q4, turn4 = draw_outside(rng)
        need(p4 != p and q4 != q)
    whole, second = RADII + " OC", outside(p, q)
    fresh = outside(p4, q4)
    return [
        question("connected_inside",
                 "Is OC inside or outside angle ACB? Use this to find the "
                 "whole of angle ACB.",
                 "Inside. " + found("ACB", a + b),
                 base_angles(a, b) + [add_parts(a, b)],
                 draw(hidden(a, b), whole, "ABCO", turn,
                      angles=(*lower(a, b), wanted("ACB", None)))),
        question("connected_outside",
                 "Is OC inside or outside angle ACB? Use this to find angle "
                 "ACB, marked x.",
                 "Outside. " + found("ACB", p - q),
                 base_angles(p, q) + [take_away(p, q)],
                 draw(second, whole, "ABCO", turn2,
                      angles=(*lower(p, q), wanted("ACB")))),
        question("connected_why",
                 ["A student adds %s and %s and says that angle ACB is %s."
                  % (deg(p), deg(q), deg(p + q)),
                  "Adding works when OC is inside angle ACB. Why does it not "
                  "work here?"],
                 "Angle OCB is already part of angle ACO, so the two angles "
                 "overlap. Take the smaller one away instead.",
                 base_angles(p, q) + [take_away(p, q)],
                 draw(second, whole, "ABCO", turn2, angles=lower(p, q))),
        question("connected_outside",
                 "OA crosses CB. Find angle ACB, marked x.",
                 found("ACB", p4 - q4),
                 base_angles(p4, q4, "Draw OC. ") + [take_away(p4, q4)],
                 draw(fresh, RADII, "ABCO", turn4,
                      angles=(*lower(p4, q4), wanted("ACB"))),
                 worked=draw(fresh, RADII, "ABCO", turn4,
                             angles=lower(p4, q4), extra=(OC,),
                             equal="OA OB OC")),
    ]


# ---- D. Parallel lines and intersecting chords (Stages 8-9) ----------

BOX = "AB BC CD DA AC BD"
ACROSS = "AB is parallel to DC, so alternate angles are equal: %s = %s = %s."
ON_AD = SAME_SEGMENT + ": ABD and ACD both stand on AD, so %s = %s = %s."
ON_BC = SAME_SEGMENT + ": BAC and BDC both stand on BC, so BAC = %s."


def s08_carry_an_angle(rng, link):
    p, q, turn = link["parallel"]
    if rng is None:
        p4, q4, turn4 = 46, 30, FLAT
    else:
        p4, q4 = parallel_pair(rng)
        need(p4 + q4 != p + q)
        turn4 = any_turn(rng)
    t, t4 = (p + q) // 2, (p4 + q4) // 2

    def carry(p, q, turn, told, asked, steps):
        size = (p + q) // 2
        return question(
            "connected_parallel", "Find angle %s, marked x." % asked,
            found(asked, size), steps,
            draw(parallel_chords(p, q), BOX, "ABCD", turn,
                 angles=(given(told, size), wanted(asked)),
                 parallel="AB DC"))

    return [
        carry(p, q, turn, "BAC", "ACD", [ACROSS % ("ACD", "BAC", deg(t))]),
        carry(p, q, turn, "ACD", "ABD", [ON_AD % ("ABD", "ACD", deg(t))]),
        carry(p, q, turn, "BAC", "ABD",
              [ACROSS % ("ACD", "BAC", deg(t)),
               ON_AD % ("ABD", "ACD", deg(t))]),
        carry(p4, q4, turn4, "ABD", "BAC",
              [ON_AD % ("ACD", "ABD", deg(t4)),
               ACROSS % ("BAC", "ACD", deg(t4))]),
    ]


def straight_at_x(size):
    return ("AXC is a straight line, so BXC = 180° − %s = %s."
            % (deg(size), deg(180 - size)))


def draw_crossed(rng):
    """(start, arc AB, BAC, ACD, turn). AB and DC are not parallel."""
    across = rng.randrange(80, 124, 2)
    u, v = uneven(rng.randint(28, 48), rng.randint(28, 48), 5)
    need(360 - across - 2 * u - 2 * v >= 50)
    return 270 - across // 2, across, u, v, any_turn(rng)


def s09_at_the_crossing(rng, link):
    p, q, turn = link["parallel"]
    if rng is None:
        third, fourth = (210, 100, 40, 35, FLAT), (200, 100, 42, 36, FLAT)
    else:
        third, fourth = draw_crossed(rng), draw_crossed(rng)
        need({*third[2:4]} != {*fourth[2:4]})
    t = (p + q) // 2
    points = parallel_chords(p, q)
    transfer = [ACROSS % ("ACD", "BAC", deg(t)),
                ON_AD % ("ABD", "ACD", deg(t)),
                "In triangle AXB: 180° − %s − %s = %s."
                % (deg(t), deg(t), deg(180 - 2 * t))]
    (*c3, u3, v3, turn3), (*c4, u4, v4, turn4) = third, fourth

    def picture(points, turn, *angles, parallel=False):
        return draw(points, BOX, "ABCDX", turn, angles=angles,
                    parallel="AB DC" if parallel else "")

    return [
        question("connected_crossing",
                 "AB is parallel to DC. Find angle AXB, marked x.",
                 found("AXB", 180 - 2 * t), transfer,
                 picture(points, turn, given("BAC", t), wanted("AXB"),
                         parallel=True)),
        question("connected_crossing",
                 "AB is parallel to DC. Find angle BXC, marked x.",
                 found("BXC", 2 * t),
                 transfer + [straight_at_x(180 - 2 * t)],
                 picture(points, turn, given("BAC", t), wanted("BXC"),
                         parallel=True)),
        question("connected_crossing",
                 "AB and DC are not parallel. Find angle AXB, marked x.",
                 found("AXB", 180 - u3 - v3),
                 [ON_AD % ("ABD", "ACD", deg(v3)),
                  "In triangle AXB: 180° − %s − %s = %s."
                  % (deg(u3), deg(v3), deg(180 - u3 - v3))],
                 picture(crossed_chords(*c3, u3, v3), turn3,
                         given("BAC", u3), given("ACD", v3),
                         wanted("AXB"))),
        question("connected_crossing",
                 "AB and DC are not parallel. Find angle BXC, marked x.",
                 found("BXC", u4 + v4),
                 [ON_BC % deg(u4), ON_AD % ("ABD", "ACD", deg(v4)),
                  "In triangle AXB: 180° − %s − %s = %s."
                  % (deg(u4), deg(v4), deg(180 - u4 - v4)),
                  straight_at_x(180 - u4 - v4)],
                 picture(crossed_chords(*c4, u4, v4), turn4,
                         given("BDC", u4), given("ACD", v4),
                         wanted("BXC"))),
    ]


# ---- E. Hidden shapes and regular polygons (Stages 10-11) ------------

EQUILATERAL = ("Draw OA and OB. OA, OB and AB are all equal, so triangle "
               "AOB is equilateral and AOB = 60°.")


def with_radii(points, edges, names, turn, first, second, *angles):
    """The answer key: two radii and the triangle they make."""
    return draw(points, edges, names + "O", turn, angles=angles,
                extra=(segment("O" + first, role="highlight"),
                       segment("O" + second, role="highlight")),
                fills=((first + "O" + second, "green"),))


def s10_familiar_shape(rng):
    if rng is None:
        c, e2, e4, turns = 110, 90, 270, (FLAT,) * 4
    else:
        c = 90 + rng.choice((-1, 1)) * rng.randint(8, 34)
        e2 = 90 + rng.choice((-1, 1)) * rng.randint(6, 20)
        e4 = 270 + rng.randint(-7, 7)
        turns = [any_turn(rng) for _ in range(4)]
    one = equal_to_radius(c)
    square = circle.place({"A": 225, "B": 315, "C": 45, "D": 135, "E": e2})
    five = circle.place({name: 90 + 72 * i for i, name in
                         enumerate("ABCDE")})
    four = circle.place({"A": 240, "B": 300, "E": e4})
    box, star = "AB BC CD DA AE BE", "AB BC CD DE EA AC AD"
    same = "AB is the same length as the radius. "
    return [
        question("connected_shape", same + "Find angle ACB, marked x.",
                 found("ACB", 30), [EQUILATERAL, halved(60, "ACB")],
                 draw(one, "AB CA CB", "ABCO", turns[0],
                      angles=(wanted("ACB"),)),
                 worked=with_radii(one, "AB CA CB", "ABC", turns[0], "A",
                                   "B", given("AOB", 60))),
        question("connected_shape",
                 "ABCD is a square. E is on the circle. Find angle AEB, "
                 "marked x.",
                 found("AEB", 45),
                 ["Draw OA and OB. The four angles at the centre are equal, "
                  "so AOB = 360° ÷ 4 = 90°.", halved(90, "AEB")],
                 draw(square, box, "ABCDE", turns[1],
                      angles=(wanted("AEB"),)),
                 worked=with_radii(square, box, "ABCDE", turns[1], "A",
                                   "B")),
        question("connected_shape",
                 "ABCDE is a regular pentagon. Find angle CAD, marked x.",
                 found("CAD", 36),
                 ["Draw OC and OD. The five angles at the centre are equal, "
                  "so COD = 360° ÷ 5 = 72°.", halved(72, "CAD")],
                 draw(five, star, "ABCDE", turns[2],
                      angles=(wanted("CAD"),)),
                 worked=with_radii(five, star, "ABCDE", turns[2], "C", "D",
                                   given("COD", 72))),
        question("connected_shape",
                 same + "E is on the shorter arc AB. Find the marked angle "
                 "AEB.",
                 found("AEB", 150),
                 [EQUILATERAL,
                  "AEB stands on the longer arc, so use the reflex angle: "
                  "360° − 60° = 300°.", halved(300, "AEB")],
                 draw(four, "AB AE BE", "ABEO", turns[3],
                      angles=(wanted("AEB", None),)),
                 worked=with_radii(four, "AB AE BE", "ABE", turns[3], "A",
                                   "B")),
    ]


def s11_the_diagonal(rng, link):
    r, turn = link["hexagon"]
    points = hexagon()
    radius = "The radius is %s. " % cm(r)

    def picture(edges="", **options):
        return draw(points, SIDES + " AC" + edges, "ABCDEFO", turn,
                    **options)

    return [
        question("connected_hexagon",
                 "Find angle AOB. Explain how you know. You can draw on the "
                 "diagram.",
                 found("AOB", 60),
                 ["The six angles at the centre are equal: 360° ÷ 6 = 60°."],
                 picture(),
                 worked=with_radii(points, SIDES + " AC", "ABCDEF", turn,
                                   "A", "B", given("AOB", 60))),
        question("connected_hexagon",
                 radius + "Find the length of AB. Explain why your answer "
                 "must be right.",
                 "AB = %s." % cm(r),
                 ["OA = OB and AOB = 60°, so the other two angles are also "
                  "60°.",
                  "Triangle AOB is equilateral, so AB is the same length as "
                  "the radius."], picture()),
        question("connected_hexagon",
                 radius + "AD has been drawn. Explain why triangle ACD is "
                 "right-angled. Then find the lengths of AD and CD.",
                 "AD is a diameter, so angle ACD = 90°. AD = %s and CD = %s."
                 % (cm(2 * r), cm(r)),
                 [SEMICIRCLE, "AD is twice the radius. CD is a side of the "
                  "hexagon, so it equals the radius."], picture(" AD")),
        question("connected_exact",
                 radius + "Find the exact length of AC.",
                 "AC = %d√3 cm." % r,
                 ["ACD = 90°, AD = %s and CD = %s." % (cm(2 * r), cm(r)),
                  "AC² = %d² − %d² = %d." % (2 * r, r, 3 * r * r),
                  "AC = √%d = %d√3." % (3 * r * r, r)], picture(" AD")),
    ]


# ---- F. Tangents and familiar geometry (Stages 12-13) ----------------

def tangent_and_chord(t, turn, *angles, names="UATBC", **options):
    """UT is parallel to CB, so triangle ABC is isosceles."""
    points = tangents.tangent_points(t, C=270 - 2 * t)
    # U is a little further out, so the arrow keeps clear of angle TAB.
    points["U"] = circle.along_tangent(270, -7.2)
    return draw(points, "UT AB AC BC", names, turn, angles=angles,
                parallel="UT CB", **options)


BY_PARALLELS = ("UT is parallel to BC, so alternate angles are equal: "
                "ABC = TAB.")
BY_TANGENT = "Alternate segment theorem: ACB = TAB."


def s12_two_alternates(rng, link):
    t, turn = link["tangent_chord"]
    told = given("TAB", t)

    def picture(*angles):
        return tangent_and_chord(t, turn, told, *angles)

    return [
        question("connected_alternate",
                 "Use the parallel lines to find angle ABC, marked x.",
                 found("ABC", t),
                 [BY_PARALLELS, "AB crosses both parallel lines."],
                 picture(wanted("ABC"))),
        question("connected_alternate",
                 "Use a circle theorem to find angle ACB, marked x.",
                 found("ACB", t),
                 [BY_TANGENT, "This is a different reason from alternate "
                  "angles on parallel lines."], picture(wanted("ACB"))),
        question("connected_alternate", "Find angle BAC, marked x.",
                 found("BAC", 180 - 2 * t),
                 [BY_PARALLELS, BY_TANGENT, triangle(t, t)],
                 picture(wanted("BAC"))),
        question("connected_sides",
                 ["A student says that AB and AC must be the same length.",
                  "Explain why the student is right."],
                 "Angles ABC and ACB are both %s. Equal angles in a triangle "
                 "have equal sides opposite them, so AB = AC." % deg(t),
                 [BY_PARALLELS, BY_TANGENT], picture()),
    ]


def outer_angle(rng, s, c, turn):
    """ACB = s is given. Find APB, outside the circle."""
    points = tangents.two_tangents(180 - 2 * s)
    points.update(circle.place({"C": c}))
    lines = "PA PB CA CB"
    return question(
        "connected_tangents",
        "PA and PB are tangents. Find angle APB, marked x.",
        found("APB", 180 - 2 * s),
        ["Draw OA and OB. " + doubled(s, "AOB"),
         "OAP and OBP are right angles, because a tangent is at right angles "
         "to the radius.",
         "Angles in OAPB add up to 360°: 360° − 90° − 90° − %s = %s."
         % (deg(2 * s), deg(180 - 2 * s)),
         "Or draw AB. Then PAB and PBA are both %s, by the alternate segment "
         "theorem." % deg(s)],
        draw(points, lines, "PABCO", turn,
             angles=(given("ACB", s), wanted("APB"))),
        worked=draw(points, lines, "PABCO", turn,
                    angles=(given("ACB", s),), right=("OAP", "OBP"),
                    extra=(segment("OA", role="highlight"),
                           segment("OB", role="highlight"))))


def off_centre(rng, low=10, high=30):
    """A place for C on the larger arc, away from the line of symmetry."""
    return 90 + rng.choice((-1, 1)) * rng.randint(low, high)


def s13_two_tangents(rng, link):
    q, turn = link["outer"]
    if rng is None:
        s4, c4, turn4 = 34, 105, FLAT
    else:
        s4, c4, turn4 = rng.randint(32, 54), off_centre(rng), any_turn(rng)
        need(s4 not in (45, (180 - q) // 2))
    s = (180 - q) // 2
    points = tangents.two_tangents(q)
    told = given("APB", q)
    base = ("PA = PB, so PAB = (180° − %s) ÷ 2 = %s." % (deg(q), deg(s)))
    right = ("A tangent is at right angles to the radius, so OAB = 90° − %s "
             "= %s." % (deg(s), deg(90 - s)))

    def picture(edges, *angles):
        return draw(points, "PA PB AB" + edges, "PABO", turn,
                    angles=(told,) + angles)

    return [
        question("connected_tangents",
                 "PA and PB are tangents. Find angle PAB, marked x.",
                 found("PAB", s),
                 ["Tangents from the same point are equal. " + base],
                 picture("", wanted("PAB"))),
        question("connected_tangents",
                 "PA and PB are tangents. Find angle OAB, marked x.",
                 found("OAB", 90 - s), [base, right],
                 picture(" OA", wanted("OAB"))),
        question("connected_tangents",
                 "PA and PB are tangents. Find angle AOB, marked x.",
                 found("AOB", 2 * s),
                 [base, right, "OA = OB, so OBA = %s. " % deg(90 - s)
                  + triangle(90 - s, 90 - s),
                  "Or use OAPB: 360° − 90° − 90° − %s = %s."
                  % (deg(q), deg(2 * s))],
                 picture(" OA OB", wanted("AOB"))),
        outer_angle(rng, s4, c4, turn4),
    ]


# ---- G. Finding lengths (Stages 14-15) -------------------------------

# (radius, distance from the centre, half the chord)
CHORDS = ((13, 5, 12), (10, 6, 8), (17, 8, 15), (5, 3, 4), (20, 12, 16),
          (15, 9, 12), (25, 15, 20))
# (two chords from the ends of a diameter, the diameter)
DIAMETERS = ((6, 8, 10), (12, 16, 20), (18, 24, 30), (10, 24, 26),
             (16, 30, 34), (24, 32, 40))
# (radius, tangent length, distance from the centre)
LONG_TANGENTS = ((7, 24, 25), (5, 12, 13), (8, 15, 17), (6, 8, 10),
                 (9, 12, 15), (10, 24, 26), (12, 16, 20), (15, 20, 25))
# (short side, long side, hypotenuse). The height is a short decimal.
AREAS = ((9, 12, 15), (6, 8, 10), (12, 16, 20), (15, 20, 25), (18, 24, 30))


def number(value):
    """A length as printed: 24, 7.2 or an exact fraction such as 60/13."""
    value = ct.Fraction(value)
    text = "%g" % float(value)
    return text if ct.Fraction(text) == value else "%d/%d" % (
        value.numerator, value.denominator)


def length_of(name, size):
    return "%s = %s cm." % (name, number(size))


def side(edge, size, away):
    return tangents.labelled(edge, cm(size), away)


def turn_of(opposite, adjacent):
    return math.degrees(math.atan2(opposite, adjacent))


def chord_points(r, d, half):
    """A chord AB below the centre, with its midpoint M."""
    spread = turn_of(half, d)
    points = circle.place({"A": 270 - spread, "B": 270 + spread})
    points["M"] = tuple((a + b) / 2 for a, b in
                        zip(points["A"], points["B"]))
    return points


def tangent_line(contact, r, reach):
    """O, a contact point below it and P along the tangent."""
    return {**circle.place({contact: 270}),
            "P": circle.along_tangent(270, circle.RADIUS * reach / r)}


def squares(name, big, small, plus=False):
    """One use of Pythagoras, such as AM² = 13² − 5² = 144."""
    total = big * big + small * small if plus else big * big - small * small
    return ("%s² = %d² %s %d² = %d, so %s = %d cm."
            % (name, big, "+" if plus else "−", small, total, name,
               math.isqrt(total)))


BISECTS = "The perpendicular from the centre cuts the chord in half"


def s14_where_is_the_right_angle(rng):
    if rng is None:
        a, b, whole = DIAMETERS[0]
        second, third, (r, s, d) = CHORDS[0], CHORDS[1], LONG_TANGENTS[0]
        turns = (FLAT, FLAT, (180, True), FLAT)
    else:
        a, b, whole = rng.choice(DIAMETERS)
        if rng.random() < 0.5:
            a, b = b, a
        second, third = rng.sample(CHORDS, 2)
        r, s, d = rng.choice(LONG_TANGENTS)
        turns = [any_turn(rng) for _ in range(4)]
    half = circle.place({"A": 180, "B": 0, "C": 2 * turn_of(b, a)})
    r2, d2, h2 = second
    r3, d3, h3 = third
    two, three = chord_points(*second), chord_points(*third)
    four = tangent_line("A", r, s)
    across = side("OP", d, "A")
    return [
        question("connected_pythagoras",
                 "AB is a diameter, but it has not been drawn. AC = %s and "
                 "BC = %s. Find the radius of the circle." % (cm(a), cm(b)),
                 "%s." % cm(whole // 2),
                 ["Draw AB. " + SEMICIRCLE + " So ACB = 90°.",
                  squares("AB", a, b, plus=True),
                  "Radius: %d ÷ 2 = %d." % (whole, whole // 2)],
                 draw(half, "AC BC", "ABCO", turns[0]),
                 worked=draw(half, "AC BC", "ABCO", turns[0], right=("ACB",),
                             extra=(segment("AB", role="highlight"),))),
        question("connected_pythagoras",
                 "OM is perpendicular to AB. Find the length of AB.",
                 length_of("AB", 2 * h2),
                 [squares("AM", r2, d2),
                  BISECTS + ", so AB = 2 × %d = %d." % (h2, 2 * h2)],
                 draw(two, "AB", "ABMO", turns[1], right=("OMA",),
                      extra=(side("OA", r2, "M"), side("OM", d2, "A")))),
        question("connected_pythagoras",
                 "AB = %s. The shortest distance from O to AB is %s. Find "
                 "the diameter of the circle." % (cm(2 * h3), cm(d3)),
                 "%s." % cm(2 * r3),
                 ["Draw OM perpendicular to AB. " + BISECTS + ", so AM = %s."
                  % cm(h3), squares("OA", h3, d3, plus=True),
                  "Diameter: 2 × %d = %d." % (r3, 2 * r3)],
                 draw(three, "AB", "ABO", turns[2]),
                 worked=draw(three, "AB OA", "ABMO", turns[2],
                             right=("OMA",),
                             extra=(segment("OM", role="highlight"),))),
        question("connected_pythagoras",
                 "PA is a tangent at A. The radius is %s. Find the length of "
                 "PA." % cm(r),
                 length_of("PA", s),
                 ["Draw OA. A tangent is at right angles to the radius, so "
                  "OAP = 90°.", squares("PA", d, r)],
                 draw(four, "PA", "OAP", turns[3], extra=(across,)),
                 worked=draw(four, "PA", "OAP", turns[3], right=("OAP",),
                             extra=(across, segment("OA",
                                                    role="highlight")))),
    ]


def plain_triangle(b, c, turn, height=False):
    """Triangle ABC with its right angle at A, and no circle."""
    h2 = b * b + c * c
    points = {"A": (0, 0), "B": (b, 0), "C": (0, c),
              "D": (b * c * c / h2, b * b * c / h2)}
    return figure(shapes.transform(points, *turn),
                  ["BC", side("AB", b, "C"), side("AC", c, "B")]
                  + (["AD"] if height else []),
                  names_visible="ABCD" if height else "ABC",
                  rights=("BAC", "ADB") if height else ("BAC",))


def s15_same_area(rng, link):
    c, b, h, turn = link["area"]
    if rng is None:
        (r, s, d), turn4 = (5, 12, 13), FLAT
    else:
        r, s, d = rng.choice(((5, 12, 13), (8, 15, 17), (3, 4, 5),
                              (10, 24, 26), (6, 8, 10), (9, 12, 15)))
        need(r * b != s * c)       # a different shape from questions 1 to 3
        # Sloping lines leave more room for the lengths beside them.
        turn4 = (rng.choice((30, 45, 60)) + 90 * rng.randrange(4),
                 rng.random() < 0.5)
    area, fresh = b * c // 2, r * s // 2
    points = tangent_line("T", r, s)
    lines = side("OT", r, "P"), side("PT", s, "O")
    return [
        question("connected_area", "Find the area of triangle ABC.",
                 "%d cm²." % area,
                 ["½ × %d × %d = %d." % (b, c, area)],
                 plain_triangle(b, c, turn)),
        question("connected_area", "Find the length of BC.",
                 length_of("BC", h), [squares("BC", b, c, plus=True)],
                 plain_triangle(b, c, turn)),
        question("connected_height",
                 "AD is perpendicular to BC. Use the area of the triangle to "
                 "find the length of AD.",
                 length_of("AD", ct.Fraction(b * c, h)),
                 ["Area: ½ × %d × %d = %d cm². %s"
                  % (b, c, area, squares("BC", b, c, plus=True)),
                  "The area is the same with BC as the base: ½ × %d × AD = "
                  "%d." % (h, area),
                  "AD = %d ÷ %d = %s." % (2 * area, h,
                                          number(ct.Fraction(b * c, h)))],
                 plain_triangle(b, c, turn, height=True)),
        question("connected_height",
                 "PT is a tangent at T. Find the shortest distance from T to "
                 "the line OP. Give an exact answer.",
                 "%s cm." % number(ct.Fraction(r * s, d)),
                 ["OTP = 90°, because a tangent is at right angles to the "
                  "radius. " + squares("OP", r, s, plus=True),
                  "Area of OTP: ½ × %d × %d = %d cm²." % (r, s, fresh),
                  "With OP as the base and height h: ½ × %d × h = %d."
                  % (d, fresh),
                  "h = %d ÷ %d = %s." % (2 * fresh, d,
                                         number(ct.Fraction(r * s, d)))],
                 draw(points, "OP", "OTP", turn4, through="T",
                      extra=lines)),
    ]


# ---- H. Algebraic geometry (Stages 16-17) ----------------------------

def term(k, c):
    """An expression such as 2x + 5, x + 13 or 3x."""
    front = "x" if k == 1 else "%dx" % k
    if c == 0:
        return front
    return "%s %s %d" % (front, "+" if c > 0 else "−", abs(c))


def degrees_of(k, c):
    return "%s°" % term(k, c) if c == 0 else "(%s)°" % term(k, c)


def joined(*parts):
    """Add expressions without brackets: 2x + 5 + x + 13."""
    return " + ".join(term(k, c) if k else str(c) for k, c in parts)


def solve_total(x, k, c, total):
    """kx + c = total, worked in one line."""
    left = term(k, c)
    if c == 0:
        return "%s = %d, so x = %d." % (left, total, x)
    if k == 1:
        return "%s = %d, so x = %d." % (left, total, x)
    return ("%s = %d, so %dx = %d and x = %d."
            % (left, total, k, total - c, x))


def split(rng, x, size, k, limit=20):
    """(k, c) with kx + c = size."""
    c = size - k * x
    need(1 <= abs(c) <= limit and abs(c) != x)
    return k, c


def in_words(**expressions):
    """Angle sizes given in the question, such as Angle OAC = (2x + 2)°."""
    parts = ["angle %s = %s" % (name, degrees_of(*e))
             for name, e in expressions.items()]
    text = " and ".join(parts) if len(parts) < 3 else (
        ", ".join(parts[:-1]) + " and " + parts[-1])
    return text[0].upper() + text[1:] + ". "


TWO_PARTS = ("Draw OC. The two isosceles triangles show that ACB = OAC + "
             "OBC.")


def s16_writing_an_equation(rng, link):
    (a1, b1, turn1), cases = link["hidden"], link["same_total"]
    (a2, b2, turn2), (a3, b3, turn3), (a4, b4, turn4) = cases
    total = a2 + b2
    if rng is None:
        x2, two = 18, (2, 2)
        x3, three = 15, ((2, 5), (1, 13))
        x4, four, middle = 12, ((2, 3), (3, 0)), (9, 18)
    else:
        x2 = rng.randint(5, 18)
        two = split(rng, x2, a2, rng.choice((2, 3)))
        x3 = rng.randint(6, 18)
        three = tuple(split(rng, x3, size, k) for size, k in
                      zip((a3, b3), rng.choice(((2, 1), (1, 2), (3, 1),
                                                (1, 3)))))
        x4 = rng.randint(6, 16)
        four = tuple(split(rng, x4, size, k) for size, k in
                     zip((a4, b4), rng.choice(((2, 3), (3, 2), (1, 3),
                                               (2, 1)))))
        k = 2 * (four[0][0] + four[1][0]) + rng.choice((-2, -1, 1, 2))
        middle = split(rng, x4, 2 * total, k, 60)
    k3, c3 = (sum(v) for v in zip(*three))
    k4, c4 = (sum(v) for v in zip(*four))

    def picture(a, b, turn, *angles):
        return dict(fig=draw(hidden(a, b), RADII, "ABCO", turn,
                             angles=angles),
                    worked=revealed(hidden(a, b), turn))

    twice = "2(%s) = %s" % (term(k4, c4), term(*middle))
    return [
        question("connected_equation", "Find x.", "x = %d." % a1,
                 [TWO_PARTS, "x + %d = %d, so x = %d."
                  % (b1, a1 + b1, a1)],
                 **picture(a1, b1, turn1, wanted("OAC"), given("OBC", b1),
                           given("ACB", a1 + b1))),
        question("connected_equation",
                 in_words(OAC=two) + "Find x.", "x = %d." % x2,
                 [TWO_PARTS, joined(two, (0, b2)) + " = %d." % total,
                  solve_total(x2, two[0], two[1] + b2, total)],
                 **picture(a2, b2, turn2, wanted("OAC", None),
                           given("OBC", b2), given("ACB", total))),
        question("connected_equation",
                 in_words(OAC=three[0], OBC=three[1]) + "Find x.",
                 "x = %d." % x3,
                 [halved(2 * total, "ACB"), TWO_PARTS,
                  joined(*three) + " = %d." % total,
                  solve_total(x3, k3, c3, total)],
                 **picture(a3, b3, turn3, wanted("OAC", None),
                           wanted("OBC", None), given("AOB", 2 * total))),
        question("connected_equation",
                 in_words(OAC=four[0], OBC=four[1], AOB=middle)
                 + "Find x, then find angle ACB.",
                 "x = %d. %s" % (x4, found("ACB", total)),
                 [TWO_PARTS, "ACB = %s = %s." % (joined(*four),
                                                term(k4, c4)),
                  "AOB is twice ACB, so " + twice + ".",
                  "%s = %s, so x = %d." % (term(2 * k4, 2 * c4),
                                           term(*middle), x4),
                  tangents.substituted(x4, (k4, c4), total, "°")],
                 **picture(a4, b4, turn4, wanted("OAC", None),
                           wanted("OBC", None), wanted("AOB", None))),
    ]


def s17_which_equation(rng):
    if rng is None:
        big, spots = 104, {"A": 0, "B": 80, "C": 152, "D": 250}
        x1, one = 32, ((3, 8), (2, 12))
        s, x2, two = 50, 22, ((2, 6), (3, 14))
        t, c3, x3, three = 41, 115, 12, ((4, -7), (2, 17))
        s4, c4, x4, four = 58, 102, 16, ((3, 10), (12, 52))
        turns = (FLAT, FLAT, FLAT, (-12, False))
    else:
        big = rng.randint(98, 122)
        near, far = 360 - 2 * big, 2 * big
        first = round(near * rng.uniform(0.38, 0.62))
        third = round(far * rng.uniform(0.38, 0.62))
        spots = {"A": 0, "B": first, "C": near, "D": near + third}
        x1 = rng.randint(14, 36)
        one = tuple(split(rng, x1, size, k, 30) for size, k in
                    zip((big, 180 - big), rng.choice(((3, 2), (4, 2),
                                                      (2, 3), (3, 4)))))
        s, x2 = rng.randint(43, 57), rng.randint(9, 26)
        two = tuple(split(rng, x2, size, k, 30) for size, k in
                    zip((s, 180 - 2 * s), rng.choice(((2, 3), (3, 2),
                                                      (2, 4), (3, 4)))))
        x3, *three, t = tangents.matching_equation(
            rng, 34, 62, ((4, 2), (5, 3), (2, 4), (3, 5)), 30)
        need(abs(t - 45) >= 2)
        c3 = tangents.third_point(rng, t)
        s4, x4 = rng.randint(46, 66), rng.randint(9, 20)
        c4 = off_centre(rng, 6, 20)
        four = (split(rng, x4, s4, rng.choice((2, 3, 4))),
                split(rng, x4, 360 - 2 * s4, rng.choice((9, 10, 11, 12)),
                      60))
        turns = [any_turn(rng) for _ in range(4)]
    (p, c), (q, d) = two
    (k, e), (m, f) = four
    star = circle.place({"A": 270 - s4, "B": 270 + s4, "C": c4})
    k1, e1 = (sum(v) for v in zip(*one))
    return [
        question("connected_equation",
                 in_words(ABC=one[0], ADC=one[1])
                 + "Find x, then find angle ABC.",
                 "x = %d. %s" % (x1, found("ABC", big)),
                 ["Opposite angles of a cyclic quadrilateral add up to "
                  "180°.", joined(*one) + " = 180.",
                  solve_total(x1, k1, e1, 180),
                  tangents.substituted(x1, one[0], big, "°")],
                 draw(circle.place(spots), "AB BC CD DA", "ABCD", turns[0],
                      angles=(wanted("ABC", None), wanted("ADC", None)))),
        question("connected_equation",
                 "PA and PB are tangents. " + in_words(PAB=two[0],
                                                       APB=two[1])
                 + "Find x.",
                 "x = %d." % x2,
                 [tangents.EQUAL + " So PBA = PAB.",
                  "2(%s) + %s = 180." % (term(p, c), term(q, d)),
                  solve_total(x2, 2 * p + q, 2 * c + d, 180)],
                 draw(tangents.two_tangents(180 - 2 * s), "PA PB AB", "PAB",
                      turns[1], angles=(wanted("PAB", None),
                                        wanted("APB", None)))),
        question("connected_equation",
                 "UT is a tangent at A. " + in_words(TAB=three[0],
                                                     ACB=three[1])
                 + "Find x, then find angle ACB.",
                 "x = %d. %s" % (x3, found("ACB", t)),
                 [BY_TANGENT] + tangents.solve_equal(x3, *three)
                 + [tangents.substituted(x3, three[1], t, "°")],
                 draw(tangents.tangent_points(t, C=c3), "UT AB BC AC",
                      "UATBC", turns[2], angles=(wanted("TAB", None),
                                                 wanted("ACB", None)))),
        question("connected_equation",
                 "Angle ACB = %s and the reflex angle AOB = %s. Find x, then "
                 "find the smaller angle AOB."
                 % (degrees_of(*four[0]), degrees_of(*four[1])),
                 "x = %d. %s" % (x4, found("AOB", 2 * s4)),
                 ["The smaller angle AOB is twice ACB. Together with the "
                  "reflex angle it makes 360°.",
                  "2(%s) + %s = 360." % (term(k, e), term(m, f)),
                  solve_total(x4, 2 * k + m, 2 * e + f, 360),
                  "ACB = %s, so AOB = 2 × %s = %s."
                  % (deg(s4), deg(s4), deg(2 * s4))],
                 draw(star, RADII, "ABCO", turns[3],
                      angles=(wanted("ACB", None),
                              wanted("AOB", None, reflex=True)))),
    ]


# ---- I. Independent challenges (Stages 18-20) ------------------------

def s18_find_the_missing_angle(rng, link):
    cases = [link["hidden"]] + link["same_total"]

    def solve(case, centre):
        a, b, turn = case
        asked = "AOB" if centre else "ACB"
        steps = base_angles(a, b, "Draw OC. ") + [add_parts(a, b)]
        if centre:
            steps.append(doubled(a + b, "AOB"))
        return question(
            "connected_hidden", "Find angle %s, marked x." % asked,
            found(asked, (a + b) * (2 if centre else 1)), steps,
            draw(hidden(a, b), RADII, "ABCO", turn,
                 angles=(*lower(a, b), wanted(asked))),
            worked=revealed(hidden(a, b), turn, *lower(a, b)))

    return [solve(case, index >= 2) for index, case in enumerate(cases)]


def s19_putting_ideas_together(rng, link):
    r, turn3 = link["hexagon"]
    a, b, turn4 = link["outside"]
    if rng is None:
        (start, across, u, v, turn1) = (206, 110, 32, 38, FLAT)
        s, c, turn2 = 42, 105, FLAT
    else:
        start, across, u, v, turn1 = draw_crossed(rng)
        s, c, turn2 = rng.randint(32, 54), off_centre(rng), any_turn(rng)
        need(s != 45)
    six = hexagon()
    return [
        question("connected_crossing",
                 "AC and BD cross at X. Find angle AXB, marked x.",
                 found("AXB", 180 - u - v),
                 [ON_AD % ("ABD", "ACD", deg(v)),
                  "In triangle AXB: 180° − %s − %s = %s."
                  % (deg(u), deg(v), deg(180 - u - v))],
                 draw(crossed_chords(start, across, u, v), BOX, "ABCDX",
                      turn1, angles=(given("BAC", u), given("ACD", v),
                                     wanted("AXB")))),
        outer_angle(rng, s, c, turn2),
        question("connected_exact",
                 "ABCDEF is a regular hexagon. The radius of the circle is "
                 "%s. Find the exact length of AC." % cm(r),
                 "AC = %d√3 cm." % r,
                 ["Draw the diameter AD. AD = %s, and ACD = 90° because it "
                  "is an angle in a semicircle." % cm(2 * r),
                  "Each side of the hexagon equals the radius, so CD = %s."
                  % cm(r),
                  "AC² = %d² − %d² = %d, so AC = %d√3."
                  % (2 * r, r, 3 * r * r, r)],
                 draw(six, SIDES + " AC", "ABCDEFO", turn3),
                 worked=draw(six, SIDES + " AC", "ABCDEFO", turn3,
                             extra=(segment("AD", role="highlight"),),
                             fills=(("ACD", "green"),), right=("ACD",))),
        question("connected_outside", "Find the marked angle AOB.",
                 found("AOB", 2 * (a - b)),
                 base_angles(a, b, "Draw OC. ")
                 + [take_away(a, b), doubled(a - b, "AOB")],
                 draw(outside(a, b), RADII, "ABCO", turn4,
                      angles=(*lower(a, b), wanted("AOB", None))),
                 worked=draw(outside(a, b), RADII, "ABCO", turn4,
                             angles=lower(a, b), extra=(OC,),
                             equal="OA OB OC")),
    ]


def s20_four_final_problems(rng, link):
    if rng is None:
        p, q, t, chord = 44, 24, 37, (10, 6, 8)
        r, s, d = 6, 8, 10
        turns = (FLAT,) * 4
    else:
        p, q = parallel_pair(rng)
        need((p + q) // 2 <= 40 and {p, q} != {*link["parallel"][:2]})
        t = rng.randint(30, 56)
        need(abs(t - 45) >= 8 and t != link["tangent_chord"][0])
        chord = rng.choice(CHORDS)
        k = rng.randint(2, 6)
        r, s, d = rng.choice(((3 * k, 4 * k, 5 * k), (4 * k, 3 * k, 5 * k)))
        turns = [any_turn(rng) for _ in range(4)]
    size = (p + q) // 2
    r3, d3, h3 = chord
    three = chord_points(*chord)
    four = tangents.two_tangents(radius=r, tangent=s)
    half = ct.Fraction(r * s, d)
    area = r * s // 2
    return [
        question("connected_crossing",
                 "AB is parallel to DC. AC and BD cross at X. Find angle "
                 "CXB, marked x.",
                 found("CXB", 2 * size),
                 [ACROSS % ("ACD", "BAC", deg(size)),
                  ON_AD % ("ABD", "ACD", deg(size)),
                  "In triangle AXB: 180° − %s − %s = %s."
                  % (deg(size), deg(size), deg(180 - 2 * size)),
                  "AXC is a straight line, so CXB = 180° − %s = %s."
                  % (deg(180 - 2 * size), deg(2 * size))],
                 draw(parallel_chords(p, q), BOX, "ABCDX", turns[0],
                      angles=(given("BAC", size), wanted("CXB")),
                      parallel="AB DC")),
        question("connected_challenge",
                 ["UT is a tangent at A, and it is parallel to BC. Find "
                  "angle TAB, marked x.",
                  "Can you give two different reasons why angles ABC and ACB "
                  "are equal?"],
                 found("TAB", t),
                 ["ABC = x (alternate angles) and ACB = x (alternate segment "
                  "theorem).",
                  "2x + %d = 180, so 2x = %d and x = %d."
                  % (180 - 2 * t, 2 * t, t),
                  "Another reason: OA is perpendicular to UT, so it is also "
                  "perpendicular to BC. It cuts BC in half, so AB = AC."],
                 tangent_and_chord(t, turns[1], given("BAC", 180 - 2 * t),
                                   wanted("TAB"), names="UATBCO")),
        question("connected_challenge",
                 "OA = %s and AB = %s. Find the area of triangle AOB."
                 % (cm(r3), cm(2 * h3)),
                 "%d cm²." % (h3 * d3),
                 ["Draw OM perpendicular to AB. " + BISECTS + ", so AM = %s."
                  % cm(h3), squares("OM", r3, h3),
                  "Area: ½ × %d × %d = %d." % (2 * h3, d3, h3 * d3)],
                 draw(three, "OA OB AB", "ABO", turns[2]),
                 worked=draw(three, "OA OB AB", "ABMO", turns[2],
                             right=("OMA",),
                             extra=(segment("OM", role="highlight"),))),
        question("connected_challenge",
                 "PA and PB are tangents. The radius is %s and OP = %s. Find "
                 "the perimeter of triangle APB." % (cm(r), cm(d)),
                 "%s cm." % number(2 * s + 2 * half),
                 ["Draw OA and OP. OAP = 90°, so " + squares("PA", d, r)
                  + " PB = PA.",
                  "OP cuts AB in half at right angles, at M.",
                  "Area of OAP: ½ × %d × %d = %d cm². With OP as the base: ½ "
                  "× %d × AM = %d." % (r, s, area, d, area),
                  "AM = %s cm, so AB = %s cm."
                  % (number(half), number(2 * half)),
                  "Perimeter: %d + %d + %s = %s."
                  % (s, s, number(2 * half), number(2 * s + 2 * half))],
                 draw(four, "PA PB AB", "PABO", turns[3]),
                 worked=draw(four, "PA PB AB", "PABO", turns[3],
                             right=("OAP", "OBP"),
                             fills=(("OAP", "green"), ("OBP", "peach")),
                             extra=(segment("OA", role="highlight"),
                                    segment("OB", role="highlight"),
                                    segment("OP", role="highlight")))),
    ]


# ---- Assembly --------------------------------------------------------

def builders(seed):
    link = linked(seed)
    return (
        partial(s01_explore, link=link),
        s02_first_step,
        s03_equal_radii,
        partial(s04_two_triangles, link=link),
        partial(s05_working_backwards, link=link),
        partial(s06_what_could_you_draw, link=link),
        partial(s07_where_is_the_radius, link=link),
        partial(s08_carry_an_angle, link=link),
        partial(s09_at_the_crossing, link=link),
        s10_familiar_shape,
        partial(s11_the_diagonal, link=link),
        partial(s12_two_alternates, link=link),
        partial(s13_two_tangents, link=link),
        s14_where_is_the_right_angle,
        partial(s15_same_area, link=link),
        partial(s16_writing_an_equation, link=link),
        s17_which_equation,
        partial(s18_find_the_missing_angle, link=link),
        partial(s19_putting_ideas_together, link=link),
        partial(s20_four_final_problems, link=link),
    )


signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "circle.connected", builders(seed), plan.STAGES, seed,
        plan.expected_form, attempts=2000)

"""Circle Theorems v1: reading a circle, then the theorems themselves.

Role: generate · Part of: questionbank/circle_theorems · Pure

Built to docs/CIRCLE_THEOREMS.txt. Every builder takes rng: None returns
the authored Set A; a Random gives a fresh set with the same teaching
purpose. Positions around the circle are private and come from
geometry_circle. The student sees only the drawing.

Cases used by more than one stage are drawn once per seed in linked(),
each from its own random stream, so adding a case never changes another.
"""

from fractions import Fraction
from functools import partial
from random import Random

from . import circle_theorems_plan as plan
from . import geometry_circle as circle
from . import geometry_composite as shapes
from . import geometry_constructions as geo
from . import ladder_kit
from .geometry_figure import angle, arc, figure, segment


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Variation (editable) --------------------------------------------

TURNS = tuple(range(0, 360, 15))

# Stage 1: letters for the diameter's ends, then the other chord's ends.
LETTERS = ("ABCD", "PQRS", "CDAB", "EFGH", "JKLN", "WXYZ")
STUDENTS = ("Mia", "Leah", "Tom", "Amir", "Zara", "Owen")

# Points nearer together than this are hard to label clearly.
CLEAR_GAP = 28


# ---- Writing questions -----------------------------------------------

def need(condition):
    """Reject this draw. The ladder runner then tries another."""
    if not condition:
        raise ValueError("Unsuitable draw")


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


def deg(size):
    """An exact angle as printed: 50° or 37.5°."""
    size = Fraction(size)
    if size.denominator == 1:
        return "%d°" % size
    need(size.denominator == 2)
    return "%d.5°" % (size.numerator // 2)


def found(name, size):
    return "Angle %s = %s." % (name, deg(size))


def given(name, size, tone=None, reflex=False):
    """An angle the student is told. Letters such as x print as they are."""
    label = size if isinstance(size, str) else deg(size)
    return angle(name, label, tone=tone, reflex=reflex)


def wanted(name, label="x", tone=None, reflex=False):
    """The angle to find, in the accent colour. None marks it unlabelled."""
    return angle(name, label, tone=tone, reflex=reflex, accent=True)


def drawing(positions, edges="", names="", centre=False, marked=(),
            route=None, extra=(), angles=(), fills=(), equal="",
            right=(), shared=False):
    """One circle diagram.

    edges    the chords and radii to draw, such as "CA CB"
    names    the letters to print
    centre   True shows O with a dot
    marked   angles to shade, such as ("ACB",)
    angles   angles with sizes or letters, from given() and wanted()
    fills    triangles to shade, such as (("AOC", "green"),)
    equal    lines to mark as equal, such as "OA OC"
    right    right angles to mark, such as ("ACB",)
    route    an arc to highlight, such as "ADB" for A to B through D
    extra    further edges with their own style
    """
    drawn = edges.split()
    touched = set("".join(drawn))
    loose = [n for n in names if n not in touched]
    return figure(
        circle.place(positions), drawn + list(extra),
        names_visible=names + (circle.CENTRE if centre else ""),
        circles=(circle.CENTRE + next(iter(positions)),),
        dots="".join(loose) + (circle.CENTRE if centre else ""),
        angles=[angle(name, accent=True, tone="green") for name in marked]
        + list(angles),
        fills=[{"vertices": v, "tone": tone} for v, tone in fills],
        ticks=[{"edges": equal.split()}] if equal else (),
        rights=right,
        arcs=[arc(route)] if route else (),
        shared=shared)


def random_turn(positions, rng):
    return circle.turned(positions, rng.choice(TURNS), rng.random() < 0.5)


def well_spaced(positions, gap=CLEAR_GAP):
    values = list(positions.values())
    return all(circle.separation(a, b) >= gap
               for i, a in enumerate(values) for b in values[i + 1:])


# ---- Cases shared between stages -------------------------------------

def draw_two_arcs(rng):
    """Stages 2 and 4: D on the minor arc AB and C on the major arc."""
    minor = rng.randrange(80, 152, 2)
    p = {"A": 0, "B": minor,
         "D": round(minor * rng.uniform(0.35, 0.65)),
         "C": minor + round((360 - minor) * rng.uniform(0.32, 0.68))}
    need(well_spaced(p))
    return random_turn(p, rng)


def halves(a, b):
    """COD is a diameter, angle ACO is a and angle OCB is b."""
    return {"A": 270 - 2 * a, "B": 270 + 2 * b, "C": 90, "D": 270}


def draw_halves(rng):
    """Stages 5-7, stage 8 Q1 and stage 9 Q1: (a, b, positions)."""
    a, b = rng.randint(25, 38), rng.randint(20, 28)
    need(a > b and a + b <= 68 and a + b != 60)
    return a, b, random_turn(halves(a, b), rng)


def star_trek(t, k=0):
    """Angle ACB is t. k moves the chord round so the picture is uneven."""
    return {"A": 270 - t - k, "B": 270 + t - k, "C": 90}


def draw_reflex(rng):
    """Stage 11 Q1 and stage 12 Q1: (t, positions)."""
    t, k = rng.randint(100, 138), rng.randint(-10, 10)
    need(t != 120)
    return t, random_turn(star_trek(t, k), rng)


def draw_semicircle(rng):
    """Stage 13: one diameter AB and three places for C."""
    first, second = rng.randint(40, 140), rng.randint(40, 140)
    below = rng.randint(220, 320)
    need(abs(first - second) >= 25)
    need(all(abs(p % 180 - 90) >= 6 for p in (first, second, below)))
    turn, flip = rng.choice(TURNS), rng.random() < 0.5
    return [circle.turned({"A": 180, "B": 0, "C": c}, turn, flip)
            for c in (first, second, below)]


def moved_end(central, c):
    """AB as a diameter, then with B moved so angle AOB is central."""
    return ({"A": 180, "B": 0, "C": c},
            {"A": 180, "B": 180 + central, "C": c})


def draw_moved_end(rng):
    """Stage 15: (central angle, diameter version, moved version)."""
    central, c = rng.randrange(138, 158, 2), rng.randint(50, 100)
    # AB stays the longest side, so its length cannot settle the question.
    need(180 - c < central - 6 and c + 180 - central < central - 6)
    need(abs(c - 90) >= 6)
    turn, flip = rng.choice(TURNS), rng.random() < 0.5
    return (central, *(circle.turned(p, turn, flip)
                       for p in moved_end(central, c)))


def same_segment(rng, low=30, high=66, around_centre=False):
    """(t, positions): ACB and ADB are both t, and CB crosses DA.

    around_centre keeps O well inside both angles, for drawings that show
    the centre too.
    """
    t = rng.randint(low, high)
    need(t not in (45, 60))
    a, b = 270 - t, 270 + t
    d = b + rng.randint(50, 110)
    c = d + rng.randint(45, 120)
    p = {"A": a, "B": b, "C": c, "D": d}
    need(a + 360 - c >= 50)
    # No diameters, and chords AB and CD are clearly different lengths.
    need(all(abs(circle.separation(p[m], p[n]) - 180) >= 8
             for m, n in ("AD", "BC", "CD")))
    need(abs(circle.separation(c, d) - circle.separation(a, b)) >= 12)
    if around_centre:
        need(c - b <= 160 and a + 360 - d <= 160)
    return t, random_turn(p, rng)


def draw_across(rng):
    """(t, positions, positions with D moved across AB)."""
    t, p = same_segment(rng, 53, 66)
    start, extent = circle.intercepted(p["A"], p["C"], p["B"])
    d = start + round(extent * rng.uniform(0.38, 0.62))
    return t, p, dict(p, D=d % 360)


SET_A_CASES = {
    "two_arcs": {"A": 210, "B": 310, "C": 90, "D": 260},
    "halves": (30, 20, halves(30, 20)),
    "reflex": (110, star_trek(110)),
    "semicircle": [{"A": 180, "B": 0, "C": c} for c in (70, 125, 290)],
    "moved_end": (148, *moved_end(148, 65)),
    # The plan has C125 and D42, but then CB almost runs through O and looks
    # like a diameter. The angles are the same from these places.
    "same_arc": (50, {"A": 210, "B": 310, "C": 108, "D": 55}),
    "two_chords": (50, {"A": 210, "B": 310, "C": 125, "D": 42}),
}
CASES = {
    "two_arcs": draw_two_arcs,
    "halves": draw_halves,
    "reflex": draw_reflex,
    "semicircle": draw_semicircle,
    "moved_end": draw_moved_end,
    "same_arc": partial(same_segment, low=44, around_centre=True),
    "two_chords": same_segment,
}


def linked(seed):
    if seed == 0:
        return dict(SET_A_CASES)
    result = {}
    for name, draw in CASES.items():
        rng = Random("circle.theorems.%s.%d" % (name, seed))
        while name not in result:
            try:
                result[name] = draw(rng)
            except ValueError:
                continue
    return result


# ---- A. Reading the circle (Stages 1-4) ------------------------------

def s01_chords_diameters_radii(rng):
    if rng is None:
        p, letters, student = [180, 0, 65, 205], "ABCD", "Mia"
    else:
        apart = rng.randint(105, 145)
        c = rng.randint(40, 140)
        d = c + rng.choice((-1, 1)) * apart
        p = [180, 0, c, d]
        letters, student = rng.choice(LETTERS), rng.choice(STUDENTS)
    positions = dict(zip(letters, p))
    if rng is not None:
        need(well_spaced(positions, 24))
        positions = random_turn(positions, rng)
    a, b, c, d = letters
    diameter, chord = a + b, c + d
    fig = drawing(positions, "%s O%s %s" % (diameter, c, chord),
                  letters, centre=True, shared=True)
    # Name the pair in alphabetical order so the order gives nothing away.
    first, second = sorted((diameter, chord))
    return [
        question("circle_parts",
                 "Name a radius that is drawn on the diagram.",
                 "O%s, O%s or O%s." % (a, b, c),
                 ["A radius joins the centre to a point on the circle.",
                  "O%s and O%s are the two halves of %s." % (a, b, diameter)],
                 fig),
        question("circle_reason",
                 "Which line is a diameter, %s or %s? Explain how you know."
                 % (first, second),
                 "%s. Both ends are on the circle and it passes through the "
                 "centre." % diameter,
                 ["%s does not pass through O." % chord], fig),
        question("circle_reason",
                 "Is %s a chord? Explain how you know." % chord,
                 "Yes. Both of its ends are on the circle.",
                 ["A chord is a straight line joining two points on the "
                  "circle."], fig),
        question("circle_reason",
                 "%s says, “A diameter cannot be a chord.” Is this correct? "
                 "Explain." % student,
                 "No. A diameter has both ends on the circle, so it is a "
                 "chord.",
                 ["A diameter is the special chord that passes through the "
                  "centre."], fig),
    ]


def s02_two_ways_round(rng, link):
    p = link["two_arcs"]
    plain = drawing(p, "AB", "ABCD")
    short = drawing(p, "AB", "ABCD", route="ADB")
    long = drawing(p, "AB", "ABCD", route="ACB")
    return [
        question("circle_arcs",
                 "The shorter arc from A to B is highlighted. Name it using "
                 "three letters.",
                 "Arc ADB (or arc BDA).",
                 ["The highlighted route from A to B passes through D."],
                 short),
        question("circle_arcs",
                 "The longer arc from A to B is highlighted. Name it using "
                 "three letters.",
                 "Arc ACB (or arc BCA).",
                 ["The highlighted route from A to B passes through C."],
                 long),
        question("circle_draw",
                 "Draw over the minor arc AB on the diagram.",
                 "The arc from A to B through D.",
                 ["The minor arc is the shorter way round."],
                 plain, worked=short),
        question("circle_draw",
                 "Draw over the major arc AB on the diagram.",
                 "The arc from A to B through C.",
                 ["The major arc is the longer way round."],
                 plain, worked=long),
    ]


def s03_which_chord(rng):
    if rng is None:
        p = {"A": 210, "B": 310, "C": 110, "D": 35}
    else:
        # Going round anticlockwise the order is always D, C, A, B.
        dc, ca, ab = (rng.randint(*limits)
                      for limits in ((50, 95), (65, 120), (70, 125)))
        p = {"D": 0, "C": dc, "A": dc + ca, "B": dc + ca + ab}
        need(well_spaced(p, 45))
        need(all(abs(circle.separation(p[a], p[b]) - 180) >= 8
                 for a, b in ("DA", "CB")))
        need(abs(dc - ab) >= 8)
        p = random_turn(p, rng)
    arms = "CA CB DA DB"
    missing = drawing(p, arms, "ABCD", marked=("CAD",))
    found = drawing(p, arms, "ABCD", marked=("CAD",),
                    extra=(segment("CD", role="highlight"),))
    return [
        question("circle_chord",
                 "Which chord does angle ACB stand on?",
                 "AB.",
                 ["The arms of the angle start at C and meet the circle at A "
                  "and B."],
                 drawing(p, "CA CB AB", "ABCD", marked=("ACB",))),
        question("circle_chord",
                 "Which chord does angle ADB stand on?",
                 "AB.",
                 ["The vertex has moved to D, but the arms still end at A "
                  "and B."],
                 drawing(p, "DA DB AB", "ABCD", marked=("ADB",))),
        question("circle_chord",
                 "Which chord does angle CAD stand on? Draw this chord on "
                 "the diagram.",
                 "CD.",
                 ["The arms of the angle start at A and meet the circle at C "
                  "and D.",
                  "The chord was not drawn, but the angle still stands on "
                  "it."],
                 missing, worked=found),
        question("circle_error",
                 ["A student says that angle CBD stands on chord BC.",
                  "Explain the mistake and name the correct chord."],
                 "B is the vertex of the angle. Its arms end at C and D, so "
                 "the correct chord is CD.",
                 ["The middle letter names the vertex. The outer two letters "
                  "name the ends of the chord."],
                 drawing(p, arms + " AB CD", "ABCD", marked=("CBD",))),
    ]


def s04_which_arc(rng, link):
    p = link["two_arcs"]
    both = "CA CB DA DB AB"
    return [
        question("circle_stands",
                 "Name the arc that angle ACB stands on.",
                 "Arc ADB (or arc BDA).",
                 ["The arms end at A and B. The arc between them that misses "
                  "the vertex C passes through D."],
                 drawing(p, "CA CB AB", "ABCD", marked=("ACB",),
                         route="ADB")),
        question("circle_stands",
                 "Name the arc that angle ADB stands on.",
                 "Arc ACB (or arc BCA).",
                 ["The arms end at A and B. The arc between them that misses "
                  "the vertex D passes through C."],
                 drawing(p, "DA DB AB", "ABCD", marked=("ADB",),
                         route="ACB")),
        question("circle_draw",
                 "Draw over the arc that angle ACB stands on.",
                 "Arc ADB, the arc from A to B through D.",
                 ["This is the route from A to B that misses the vertex C."],
                 drawing(p, both, "ABCD", marked=("ACB",)),
                 worked=drawing(p, both, "ABCD", marked=("ACB",),
                                route="ADB")),
        question("circle_error",
                 ["A student says, “Angles ACB and ADB stand on the same arc "
                  "because both use A and B.”",
                  "Explain the mistake."],
                 "They stand on the same chord, AB, but on different arcs. "
                 "Angle ACB stands on arc ADB and angle ADB stands on arc "
                 "ACB.",
                 ["Each angle stands on the arc that misses its own vertex."],
                 drawing(p, both, "ABCD", marked=("ACB", "ADB"))),
    ]


# ---- B. Discovering Star Trek (Stages 5-7) ---------------------------

RADII = "%s = %s because both are radii of the circle."
BASE = "The base angles of an isosceles triangle are equal, so %s = %s."
EXTERIOR = ("The exterior angle of a triangle equals the two opposite "
            "interior angles added together.")


def s05_hidden_triangle(rng, link):
    a, b, p = link["halves"]

    def half(end, tone, angles, worked=False):
        edges = "O%s OC %sC" % (end, end)
        return drawing(
            {n: p[n] for n in (end, "C")}, edges, end + "C", centre=True,
            angles=angles,
            fills=((end + "OC", tone),) if worked else (),
            equal="O%s OC" % end if worked else "")

    return [
        question("circle_equal_radii",
                 "Which two sides of triangle AOC must be equal? Give a "
                 "reason.",
                 "OA = OC. Both are radii of the same circle.",
                 ["Every radius of a circle has the same length."],
                 half("A", "green", ()),
                 worked=half("A", "green", (), True)),
        question("circle_isosceles", "Find angle OAC, marked x.",
                 found("OAC", a),
                 [RADII % ("OA", "OC"), BASE % ("OAC", "ACO")],
                 half("A", "green", (given("ACO", a), wanted("OAC")))),
        question("circle_isosceles", "Find angle AOC, marked x.",
                 found("AOC", 180 - 2 * a),
                 [RADII % ("OA", "OC"),
                  BASE % ("OAC", "ACO") + " Both are %s." % deg(a),
                  "Angles in a triangle: 180° − %s − %s = %s."
                  % (deg(a), deg(a), deg(180 - 2 * a))],
                 half("A", "green", (given("ACO", a), wanted("AOC"))),
                 worked=half("A", "green", (
                     given("ACO", a), given("OAC", a),
                     given("AOC", 180 - 2 * a)), True)),
        question("circle_isosceles", "Find angle BOC, marked x.",
                 found("BOC", 180 - 2 * b),
                 [RADII % ("OB", "OC"),
                  BASE % ("OBC", "OCB") + " Both are %s." % deg(b),
                  "Angles in a triangle: 180° − %s − %s = %s."
                  % (deg(b), deg(b), deg(180 - 2 * b))],
                 half("B", "peach", (given("OCB", b), wanted("BOC"))),
                 worked=half("B", "peach", (
                     given("OCB", b), given("OBC", b),
                     angle("BOC")), True)),
    ]


def s06_extend_a_radius(rng, link):
    a, b, p = link["halves"]

    def half(end, tone, angles, worked=False):
        return drawing(
            {n: p[n] for n in (end, "C", "D")},
            "O%s %sC CD" % (end, end), end + "CD", centre=True,
            angles=angles,
            fills=((end + "OC", tone),) if worked else (),
            equal="O%s OC" % end if worked else "")

    return [
        question("circle_exterior", "Find angle AOD, marked x.",
                 found("AOD", 2 * a),
                 ["Angles on a straight line: 180° − %s = %s."
                  % (deg(180 - 2 * a), deg(2 * a))],
                 half("A", "green", (given("AOC", 180 - 2 * a),
                                     wanted("AOD")))),
        question("circle_exterior", "Find angle AOD, marked x.",
                 found("AOD", 2 * a),
                 [RADII % ("OA", "OC"),
                  BASE % ("OAC", "ACO") + " Both are %s." % deg(a),
                  EXTERIOR,
                  "%s + %s = %s." % (deg(a), deg(a), deg(2 * a))],
                 half("A", "green", (given("ACO", a), wanted("AOD"))),
                 worked=half("A", "green", (
                     given("ACO", a), given("OAC", a),
                     given("AOD", 2 * a)), True)),
        question("circle_exterior", "Find angle DOB, marked x.",
                 found("DOB", 2 * b),
                 [RADII % ("OB", "OC"),
                  BASE % ("OBC", "OCB") + " Both are %s." % deg(b),
                  EXTERIOR,
                  "%s + %s = %s." % (deg(b), deg(b), deg(2 * b))],
                 half("B", "peach", (given("OCB", b), wanted("DOB")))),
        question("circle_proof",
                 "Angle ACO is x. Write the marked angle AOD in terms of x "
                 "and explain why.",
                 "Angle AOD = 2x.",
                 [RADII % ("OA", "OC"),
                  BASE % ("OAC", "ACO") + " Both are x.",
                  EXTERIOR, "x + x = 2x."],
                 half("A", "green", (given("ACO", "x"),
                                     wanted("AOD", None))),
                 worked=half("A", "green", (
                     given("ACO", "x"), given("OAC", "x"),
                     given("AOD", "2x")), True)),
    ]


def s07_both_halves(rng, link):
    a, b, p = link["halves"]

    def whole(*angles):
        return drawing(
            p, "CA CB OA OB CD", "ABCD", centre=True, angles=angles,
            fills=(("AOC", "green"), ("BOC", "peach")), equal="OA OB OC")

    told = given("ACO", a), given("OCB", b)
    doubled = given("AOD", 2 * a), given("DOB", 2 * b)
    centre_reasons = [
        "OA = OC and OB = OC because all are radii, so OAC = %s and "
        "OBC = %s." % (deg(a), deg(b)),
        "Each exterior angle equals the two opposite interior angles added "
        "together.",
        "%s + %s = %s and %s + %s = %s."
        % (deg(a), deg(a), deg(2 * a), deg(b), deg(b), deg(2 * b))]
    return [
        question("circle_discover", "Find the whole angle ACB.",
                 found("ACB", a + b),
                 ["%s + %s = %s." % (deg(a), deg(b), deg(a + b))],
                 whole(*told)),
        question("circle_discover",
                 "Find the marked angles AOD and DOB.",
                 "Angle AOD = %s, angle DOB = %s."
                 % (deg(2 * a), deg(2 * b)),
                 centre_reasons,
                 whole(*told, wanted("AOD", None), wanted("DOB", None))),
        question("circle_discover",
                 ["Find the whole angle AOB.",
                  "How does it compare with angle ACB?"],
                 found("AOB", 2 * a + 2 * b)
                 + " It is twice angle ACB, which is %s." % deg(a + b),
                 ["AOD = %s and DOB = %s, so AOB = %s."
                  % (deg(2 * a), deg(2 * b), deg(2 * a + 2 * b)),
                  "ACB = %s + %s = %s." % (deg(a), deg(b), deg(a + b))],
                 whole(*told), worked=whole(*told, *doubled)),
        question("circle_proof",
                 "Angle ACO is x and angle OCB is y. Explain why angle AOB "
                 "is twice angle ACB.",
                 "AOB = 2x + 2y = 2(x + y) and ACB = x + y, so angle AOB is "
                 "twice angle ACB.",
                 ["Triangles AOC and BOC are isosceles because OA, OB and OC "
                  "are radii.",
                  "Using exterior angles, AOD = x + x = 2x and "
                  "DOB = y + y = 2y.",
                  "This is the Star Trek theorem: the angle at the centre is "
                  "twice the angle at the circumference standing on the same "
                  "arc."],
                 whole(given("ACO", "x"), given("OCB", "y")),
                 worked=whole(given("ACO", "x"), given("OCB", "y"),
                              given("AOD", "2x"), given("DOB", "2y"))),
    ]


# ---- C. Using Star Trek (Stages 8-10) --------------------------------

STAR_TREK = ("The angle at the centre is twice the angle at the "
             "circumference standing on the same arc.")


def centre_figure(positions, *angles, route=None):
    """CA, CB, OA and OB with whichever angles are supplied."""
    return drawing(positions, "CA CB OA OB", "ABC", centre=True,
                   angles=angles, route=route)


def uneven_chord(rng, t):
    """A clear, lopsided Star Trek picture for this angle."""
    k = rng.choice((-1, 1)) * rng.randint(4, 14)
    need(abs(k) < t and t + abs(k) < 84)
    return star_trek(t, k)


def to_centre(positions, t, tones=(None, None)):
    return question(
        "circle_centre", "Find angle AOB, marked x.", found("AOB", 2 * t),
        [STAR_TREK, "2 × %s = %s." % (deg(t), deg(2 * t))],
        centre_figure(positions, given("ACB", t, tones[0]),
                      wanted("AOB", tone=tones[1])))


def to_circumference(positions, t, tones=(None, None)):
    return question(
        "circle_centre", "Find angle ACB, marked x.", found("ACB", t),
        [STAR_TREK, "%s ÷ 2 = %s." % (deg(2 * t), deg(t))],
        centre_figure(positions, given("AOB", 2 * t, tones[1]),
                      wanted("ACB", tone=tones[0])))


COLOURS = (("green", "peach"), ("green", "peach"), ("faint", "faint"),
           (None, None))


def without_d(positions):
    return {name: positions[name] for name in "ABC"}


def s08_to_the_centre(rng, link):
    a, b, p = link["halves"]
    rows = [(a + b, without_d(p))]
    if rng is None:
        rows += [(t, star_trek(t, k)) for t, k in
                 ((35, 5), (42, -12), (68, 8))]
    else:
        sizes = (rng.randint(28, 44), rng.randint(28, 70),
                 rng.randint(48, 74))
        need(len({a + b, *sizes}) == 4 and 45 not in sizes)
        rows += [(t, random_turn(uneven_chord(rng, t), rng)) for t in sizes]
    return [to_centre(positions, t, tones)
            for (t, positions), tones in zip(rows, COLOURS)]


def s09_to_the_circumference(rng, link):
    a, b, p = link["halves"]
    rows = [(a + b, without_d(p))]
    if rng is None:
        rows += [(t, star_trek(t, k)) for t, k in
                 ((43, 7), (66, -9), (Fraction(75, 2), Fraction(15, 2)))]
    else:
        sizes = (rng.randint(30, 72), rng.randint(30, 72),
                 Fraction(2 * rng.randint(30, 70) + 1, 2))
        need(len({a + b, *sizes}) == 4 and 45 not in sizes)
        rows += [(t, random_turn(uneven_chord(rng, t), rng)) for t in sizes]
    return [to_circumference(positions, t, tones)
            for (t, positions), tones in zip(rows, COLOURS)]


def s10_spot_the_relationship(rng):
    if rng is None:
        sizes = 32, 59, 54, 73
        p1, p2, p3, p4 = (
            circle.turned(star_trek(32, -8), 90),
            circle.turned(star_trek(59, 11), 180),
            circle.turned(star_trek(54, 6), reflect=True),
            circle.turned(star_trek(73, -5), 235))
    else:
        sizes = (rng.randint(28, 44), rng.randint(46, 72),
                 2 * rng.randint(16, 34), rng.randint(32, 74))
        need(len(set(sizes)) == 4)
        # One picture in each quarter turn, in a varied order.
        turns = [90 * i + rng.choice((0, 15, 30, 45)) for i in range(4)]
        rng.shuffle(turns)
        p1, p2, p3, p4 = (
            circle.turned(uneven_chord(rng, t), turn, rng.random() < 0.5)
            for t, turn in zip(sizes, turns))
    t1, t2, t3, t4 = sizes
    return [
        to_centre(p1, t1),
        to_circumference(p2, t2),
        question("circle_claim",
                 ["A student says that angle AOB is %s." % deg(t3 // 2),
                  "Explain the mistake and find the correct size of angle "
                  "AOB."],
                 "They halved the angle. The angle at the centre is twice as "
                 "big, not half. " + found("AOB", 2 * t3),
                 [STAR_TREK, "2 × %s = %s." % (deg(t3), deg(2 * t3))],
                 centre_figure(p3, given("ACB", t3), wanted("AOB", None))),
        question("circle_claim",
                 ["A student says that angle ACB is %s." % deg(t4),
                  "Is the student correct? Explain."],
                 "Yes. Both angles stand on the same arc, and the angle at "
                 "the circumference is half the angle at the centre.",
                 ["%s ÷ 2 = %s." % (deg(2 * t4), deg(t4))],
                 centre_figure(p4, given("AOB", 2 * t4),
                               wanted("ACB", None))),
    ]


# ---- D. The other angle at the centre (Stages 11-12) -----------------

POINT = "Angles around a point add up to 360°: 360° − %s = %s."


def obtuse_cases(rng, authored, used):
    """(t, positions) pairs for angles above 90° at the circumference."""
    if rng is None:
        return [(t, star_trek(t)) for t in authored]
    rows = []
    for _ in authored:
        t, k = rng.randint(100, 138), rng.randint(-10, 10)
        need(t != 120 and t not in used)
        used = used | {t}
        rows.append((t, random_turn(star_trek(t, k), rng)))
    return rows


def s11_reflex_centre(rng, link):
    t1, p1 = link["reflex"]
    (t2, p2), (t3, p3), (t4, p4) = obtuse_cases(
        rng, (125, 102, 132), {t1})

    def direct(t, p, worked=None):
        return question(
            "circle_reflex", "Find the reflex angle AOB, marked x.",
            "Reflex angle AOB = %s." % deg(2 * t),
            [STAR_TREK, "2 × %s = %s." % (deg(t), deg(2 * t))],
            centre_figure(p, given("ACB", t), wanted("AOB", reflex=True)),
            worked=worked)

    def reverse(t, p):
        return question(
            "circle_reflex", "Find angle ACB, marked x.", found("ACB", t),
            [STAR_TREK, "%s ÷ 2 = %s." % (deg(2 * t), deg(t))],
            centre_figure(p, given("AOB", 2 * t, reflex=True),
                          wanted("ACB")))

    # The key traces the long arc from A to B, away from C.
    start, extent = circle.intercepted(p1["A"], p1["C"], p1["B"])
    traced = dict(p1, D=(start + Fraction(extent, 2)) % 360)
    return [
        direct(t1, p1, worked=centre_figure(
            traced, given("ACB", t1, "green"),
            given("AOB", 2 * t1, "peach", reflex=True), route="ADB")),
        direct(t2, p2), reverse(t3, p3), reverse(t4, p4),
    ]


def s12_which_centre_angle(rng, link):
    t1, p1 = link["reflex"]
    (t2, p2), (t3, p3), (t4, p4) = obtuse_cases(
        rng, (128, 122, 105), {t1})

    def to_smaller(t, p, *also):
        return question(
            "circle_other_centre",
            "Find the smaller angle AOB, marked x.",
            found("AOB", 360 - 2 * t),
            ["Reflex angle AOB = 2 × %s = %s, because it stands on the same "
             "arc as ACB." % (deg(t), deg(2 * t)),
             POINT % (deg(2 * t), deg(360 - 2 * t))],
            centre_figure(p, given("ACB", t), wanted("AOB"), *also))

    small3, small4 = 360 - 2 * t3, 360 - 2 * t4
    both = angle("AOB", reflex=True)
    return [
        to_smaller(t1, p1, both),
        to_smaller(t2, p2),
        question("circle_other_centre", "Find angle ACB, marked x.",
                 found("ACB", t3),
                 [POINT % (deg(small3), deg(2 * t3)),
                  "ACB stands on the same arc as the reflex angle, so "
                  "ACB = %s ÷ 2 = %s." % (deg(2 * t3), deg(t3))],
                 centre_figure(p3, given("AOB", small3), wanted("ACB"))),
        question("circle_claim",
                 ["A student writes x = %s ÷ 2 = %s."
                  % (deg(small4), deg(Fraction(small4, 2))),
                  "Explain the mistake and find the correct value of x."],
                 "They used the angle at the centre on the wrong arc. ACB "
                 "stands on the same arc as the reflex angle. x = %s."
                 % deg(t4),
                 [POINT % (deg(small4), deg(2 * t4)),
                  "%s ÷ 2 = %s." % (deg(2 * t4), deg(t4))],
                 centre_figure(p4, given("AOB", small4), wanted("ACB")),
                 worked=centre_figure(
                     p4, given("AOB", 2 * t4, "peach", reflex=True),
                     given("ACB", t4, "green"))),
    ]


# ---- E. The angle in a semicircle (Stages 13-15) ---------------------

SEMICIRCLE = "The angle in a semicircle is a right angle, so ACB = 90°."


def in_semicircle(positions, *angles, centre=True, worked=False):
    """Triangle ABC in its circle, shaded with its right angle if worked."""
    return drawing(positions, "AB AC BC", "ABC", centre=centre,
                   angles=angles, fills=(("ACB", "green"),) if worked else (),
                   right=("ACB",) if worked else ())


def s13_becomes_a_diameter(rng, link):
    first, second, below = link["semicircle"]
    ends = {n: first[n] for n in "AB"}
    return [
        question("circle_diameter",
                 "What is the size of angle AOB? Explain how you know.",
                 found("AOB", 180) + " A, O and B are on a straight line.",
                 ["AB is a diameter, so it passes through the centre."],
                 drawing(ends, "AB", "AB", centre=True)),
        question("circle_semicircle",
                 "Use the Star Trek theorem to find angle ACB, marked x.",
                 found("ACB", 90),
                 [STAR_TREK, "Angle AOB is 180°, and 180° ÷ 2 = 90°."],
                 in_semicircle(first, wanted("ACB")),
                 worked=in_semicircle(first, worked=True)),
        question("circle_moving",
                 ["C has moved, but AB is still a diameter.",
                  "Find angle ACB, marked x. Explain why moving C has not "
                  "changed it."],
                 found("ACB", 90) + " The angle at the centre is still "
                 "180°.",
                 ["180° ÷ 2 = 90° wherever C is on this side of AB."],
                 in_semicircle(second, wanted("ACB"))),
        question("circle_moving",
                 ["C is now on the other side of the diameter. A student "
                  "says that angle ACB is no longer 90°.",
                  "Is the student correct? Explain."],
                 "No. " + found("ACB", 90) + " The angle at the centre on "
                 "this side of AB is also 180°.",
                 ["180° ÷ 2 = 90°.",
                  "The angle in a semicircle is always a right angle."],
                 in_semicircle(below, wanted("ACB", None))),
    ]


def s14_semicircle_angles(rng):
    # (given angle, True when CAB is given, whole-diagram change)
    if rng is None:
        rows = ((35, True, (0, False)), (32, False, (0, False)),
                (24, True, (75, False)), (23, False, (180, True)))
    else:
        given_sizes = [rng.randint(24, 66) for _ in range(4)]
        need(len({min(v, 90 - v) for v in given_sizes}) == 4)
        need(all(abs(v - 45) >= 3 for v in given_sizes))
        turns = [90 * i + rng.choice((0, 15, 30, 45, 60)) for i in range(4)]
        rng.shuffle(turns)
        first = rng.random() < 0.5
        rows = [(v, first == (i % 2 == 0), (turn, i in (1, 2)))
                for i, (v, turn) in enumerate(zip(given_sizes, turns))]
    result = []
    for index, (size, at_a, (turn, flip)) in enumerate(rows):
        c = 2 * size if at_a else 180 - 2 * size
        p = circle.turned({"A": 180, "B": 0, "C": c}, turn, flip)
        told, asked = ("CAB", "ABC") if at_a else ("ABC", "CAB")
        worked = None
        if index == 0:
            worked = in_semicircle(p, given(told, size),
                                   given(asked, 90 - size), worked=True)
        result.append(question(
            "circle_semicircle", "Find angle %s, marked x." % asked,
            found(asked, 90 - size),
            [SEMICIRCLE,
             "Angles in a triangle: 180° − 90° − %s = %s."
             % (deg(size), deg(90 - size))],
            in_semicircle(p, given(told, size), wanted(asked)),
            worked=worked))
    return result


def s15_must_it_be_right(rng, link):
    central, diameter, moved = link["moved_end"]
    return [
        question("circle_condition",
                 "O is the centre. Must angle ACB be 90°? Explain.",
                 "Yes. AB passes through the centre, so it is a diameter.",
                 ["The angle in a semicircle is a right angle."],
                 in_semicircle(diameter, wanted("ACB", None))),
        question("circle_condition",
                 "B has moved. O is still the centre. Must angle ACB be 90°? "
                 "Explain.",
                 "No. AB does not pass through the centre, so it is not a "
                 "diameter.",
                 ["The theorem only works when AB is a diameter."],
                 in_semicircle(moved, wanted("ACB", None))),
        question("circle_centre",
                 "O is the centre and the marked angle AOB is %s. Find "
                 "angle ACB, marked x." % deg(central),
                 found("ACB", Fraction(central, 2)),
                 [STAR_TREK, "%s ÷ 2 = %s, so it is not a right angle."
                  % (deg(central), deg(Fraction(central, 2)))],
                 drawing(moved, "AB AC BC OA OB", "ABC", centre=True,
                         angles=(angle("AOB"), wanted("ACB")))),
        question("circle_condition",
                 ["A, B and C are points on the circle. A student says that "
                  "angle ACB must be 90° because AB is the longest side.",
                  "Is this enough information? Explain."],
                 "No. We need to know that AB is a diameter. The longest "
                 "side does not have to pass through the centre.",
                 ["In this example AB is the longest side, but it is not a "
                  "diameter."],
                 in_semicircle(diameter, wanted("ACB", None), centre=False),
                 worked=in_semicircle(moved, wanted("ACB", None))),
    ]


# ---- F. Angles in the same segment (Stages 16-18) --------------------

SAME_SEGMENT = "Angles in the same segment are equal."
FOUR_ARMS = "CA CB DA DB"


def s16_same_arc(rng, link):
    t, p = link["same_arc"]
    # M is a hidden point that says which way round the arc goes.
    start, extent = circle.intercepted(p["A"], p["C"], p["B"])
    traced = dict(p, M=(start + Fraction(extent, 2)) % 360)
    centre = given("AOB", 2 * t, "peach")

    def one(vertex):
        return question(
            "circle_centre", "Find angle A%sB, marked x." % vertex,
            found("A%sB" % vertex, t),
            [STAR_TREK, "%s ÷ 2 = %s." % (deg(2 * t), deg(t))],
            drawing({n: traced[n] for n in ("A", "B", vertex, "M")},
                    "OA OB %sA %sB" % (vertex, vertex), "AB" + vertex,
                    centre=True, route="AMB",
                    angles=(centre, wanted("A%sB" % vertex, tone="green"))))

    return [
        one("C"), one("D"),
        question("circle_same_reason",
                 "Explain why angles ACB and ADB must be equal.",
                 "Both stand on the same arc AB, so both are half of angle "
                 "AOB.",
                 [STAR_TREK, "%s ÷ 2 = %s, so both angles are %s."
                  % (deg(2 * t), deg(t), deg(t))],
                 drawing(p, "OA OB " + FOUR_ARMS, "ABCD", centre=True,
                         angles=(centre, wanted("ACB", None, "green"),
                                 wanted("ADB", None, "green")))),
        question("circle_segment",
                 "Find angle ADB, marked x. Explain how you know.",
                 found("ADB", t) + " It stands on the same arc as angle "
                 "ACB.",
                 [SAME_SEGMENT],
                 drawing(p, FOUR_ARMS, "ABCD",
                         angles=(given("ACB", t), wanted("ADB")))),
    ]


def s17_matching_angles(rng):
    if rng is None:
        rows = (
            (50, {"A": 220, "B": 320, "C": 145, "D": 65}),
            (65, {"A": 195, "B": 325, "C": 115, "D": 35}),
            (36, circle.turned({"A": 230, "B": 302, "C": 150, "D": 75},
                               120)),
            (58, circle.turned({"A": 190, "B": 306, "C": 135, "D": 55},
                               reflect=True)))
    else:
        rows = [same_segment(rng) for _ in range(4)]
        need(len({t for t, _ in rows}) == 4)
    result = []
    for index, (t, p) in enumerate(rows):
        told, asked = ("ACB", "ADB") if index % 2 == 0 else ("ADB", "ACB")
        edges = FOUR_ARMS + (" AB" if index == 3 else "")
        result.append(question(
            "circle_segment", "Find angle %s, marked x." % asked,
            found(asked, t),
            [SAME_SEGMENT, "%s and %s both stand on arc AB." % (told, asked)],
            drawing(p, edges, "ABCD",
                    angles=(given(told, t), wanted(asked)))))
    return result


def s18_what_is_equal(rng, link):
    t, p = link["two_chords"]

    def web(*angles):
        return drawing(p, FOUR_ARMS + " AB CD", "ABCD", angles=angles)

    return [
        question("circle_segment_name",
                 "Angle ACB is marked. Name another angle in the same "
                 "segment that stands on chord AB.",
                 "Angle ADB.",
                 ["Its arms also end at A and B."],
                 web(wanted("ACB", None))),
        question("circle_segment_name",
                 "Angle CAD is marked. Name an angle that is equal to it, "
                 "and the chord they both stand on.",
                 "Angle CBD. Both stand on chord CD.",
                 [SAME_SEGMENT],
                 web(wanted("CAD", None))),
        question("circle_segment",
                 "Find angle ADB, marked x. Name the chord that explains "
                 "your answer.",
                 found("ADB", t) + " Angles ACB and ADB both stand on chord "
                 "AB.",
                 [SAME_SEGMENT], web(given("ACB", t), wanted("ADB"))),
        question("circle_claim",
                 ["A student says that angle ACB must equal angle CAD "
                  "because both are angles at the circumference.",
                  "Is this a good enough reason? Explain."],
                 "No. Angle ACB stands on chord AB, but angle CAD stands on "
                 "chord CD.",
                 ["Angles are only equal for this reason when they stand on "
                  "the same arc."],
                 web(wanted("ACB", None), wanted("CAD", None))),
    ]


# ---- G. Cyclic quadrilaterals (Stages 19-22) -------------------------

OPPOSITE = "Opposite angles in a cyclic quadrilateral add up to 180°."
TAKE_180 = "180° − %s = %s."


def s19_other_side(rng, link):
    t, same, crossed = link["across"]
    split = FOUR_ARMS + " AB"
    small = {n: crossed[n] for n in "ABD"}
    return [
        question("circle_segment", "Find angle ADB, marked x.",
                 found("ADB", t),
                 [SAME_SEGMENT, "C and D are on the same side of AB."],
                 drawing(same, FOUR_ARMS, "ABCD",
                         angles=(given("ACB", t, "green"),
                                 wanted("ADB", tone="green")))),
        question("circle_condition",
                 ["D has moved to the other side of AB. A student says that "
                  "angle ADB is still %s because the angles are in the same "
                  "segment." % deg(t),
                  "Is the student correct? Explain."],
                 "No. C and D are now in opposite segments, so the angles "
                 "stand on different arcs.",
                 ["The same segment theorem needs both points on the same "
                  "side of AB."],
                 drawing(crossed, split, "ABCD",
                         angles=(given("ACB", t, "green"),
                                 wanted("ADB", None, "peach")))),
        question("circle_other_centre",
                 "O is the centre. Find the reflex angle AOB, then find "
                 "angle ADB, marked x.",
                 "Reflex angle AOB = %s. Angle ADB = %s."
                 % (deg(360 - 2 * t), deg(180 - t)),
                 [POINT % (deg(2 * t), deg(360 - 2 * t)),
                  "ADB stands on the same arc as the reflex angle: "
                  "%s ÷ 2 = %s." % (deg(360 - 2 * t), deg(180 - t))],
                 drawing(small, "DA DB AB OA OB", "ABD", centre=True,
                         angles=(given("AOB", 2 * t),
                                 wanted("ADB", tone="peach")))),
        question("circle_opposite_why",
                 ["What do angles ACB and ADB add up to?",
                  "Explain why you always get this total when C and D are on "
                  "opposite sides of AB."],
                 "180°. The two angles at the centre make a full turn of "
                 "360°. Each angle at the circumference is half of one of "
                 "them, and half of 360° is 180°.",
                 ["%s + %s = 180°." % (deg(t), deg(180 - t))],
                 drawing(crossed, split, "ABCD",
                         angles=(given("ACB", t, "green"),
                                 given("ADB", 180 - t, "peach")))),
    ]


def quadrilateral(t, u, v, names="ABCD"):
    """Cyclic quadrilateral whose second named angle is t.

    u and v place the fourth and second points along their arcs, so the
    shape need not be symmetrical. names lists the corners in order.
    """
    first, third = 270 - t, 270 + t
    fourth = first + u * 2 * t
    second = third + v * (360 - 2 * t)
    return dict(zip(names, (first, second, third, fourth)))


def ordinary(p):
    """No diameters, equal opposite sides or parallel sides, and clear gaps."""
    a, b, c, d = (p[n] for n in "ABCD")
    arcs = [circle.separation(m, n)
            for m, n in ((a, b), (b, c), (c, d), (d, a))]
    return (min(arcs) >= 44
            and abs(arcs[0] - arcs[2]) >= 8 and abs(arcs[1] - arcs[3]) >= 8
            and all(abs(circle.separation(m, n) - 180) >= 8
                    for m, n in ((a, c), (b, d))))


def draw_quadrilateral(rng, t, names="ABCD"):
    u, v = (Fraction(rng.randint(32, 68), 100) for _ in range(2))
    p = quadrilateral(t, u, v, names)
    need(ordinary(p))
    return random_turn(p, rng)


EXTENSION = 4.4      # length of BE when the circle's radius is 5


def quad_figure(positions, *angles, shade=True, extend=False):
    """ABCD in its circle. extend adds E on AB continued past B."""
    points = circle.place(positions)
    edges = ["AB", "BC", "CD", "DA"]
    if extend:
        a, b = points["A"], points["B"]
        # A fixed length keeps the circle large even when AB is long.
        reach = EXTENSION / geo.distance(a, b)
        points["E"] = tuple(q + reach * (q - p) for p, q in zip(a, b))
        edges.append("BE")
    return figure(
        points, edges, names_visible="ABCDE" if extend else "ABCD",
        circles=("OA",), angles=angles,
        fills=[{"vertices": "ABCD", "tone": "faint"}] if shade else ())


# Corner order that puts the chosen angle at each letter.
CORNERS = {"ABC": "ABCD", "BCD": "BCDA", "ADC": "CDAB", "BAD": "DABC"}
OPPOSITE_OF = {"ABC": "ADC", "ADC": "ABC", "BAD": "BCD", "BCD": "BAD"}


def opposite_question(p, told, size, code="circle_opposite"):
    asked = OPPOSITE_OF[told]
    return question(
        code, "Find angle %s, marked x." % asked, found(asked, 180 - size),
        [OPPOSITE, TAKE_180 % (deg(size), deg(180 - size))],
        quad_figure(p, given(told, size), wanted(asked)))


def s20_opposite_angles(rng):
    order = ("ABC", "ADC", "BAD", "BCD")
    if rng is None:
        parts = ((110, (40, 45)), (64, (57, 40)), (83, (42, 60)),
                 (128, (62, 45)))
        rows = [(told, t, quadrilateral(
                    t, *(Fraction(x, 100) for x in uv), CORNERS[told]))
                for told, (t, uv) in zip(order, parts)]
    else:
        values = [rng.randint(98, 122), rng.randint(60, 82),
                  rng.randint(60, 84), rng.randint(98, 122)]
        need(len({min(t, 180 - t) for t in values}) == 4)
        rows = [(told, t, draw_quadrilateral(rng, t, CORNERS[told]))
                for told, t in zip(order, values)]
    return [opposite_question(p, told, t) for told, t, p in rows]


def draw_which_opposite(rng):
    """Stage 21 Q1-3: (angle BAD, angle ABC, positions)."""
    arcs = [2 * rng.randint(24, 60) for _ in range(3)]
    arcs.append(360 - sum(arcs))
    need(48 <= arcs[3] <= 130)
    ab, bc, cd, da = arcs
    at_a, at_b, at_c = (bc + cd) // 2, (cd + da) // 2, (da + ab) // 2
    # The student's wrong answer must really be wrong.
    need(abs(at_c - (180 - at_b)) >= 6 and at_b != 90 and at_a != at_b)
    need(64 <= at_a <= 116 and 64 <= at_b <= 116)
    p = {"A": 0, "B": ab, "C": ab + bc, "D": ab + bc + cd}
    return at_a, at_b, random_turn(p, rng)


def corner_inside(rng):
    """A, B and C on the circle with D inside it, still a convex shape."""
    if rng is None:
        points = circle.place({"A": 200, "B": 300, "C": 30})
        points["D"] = (-2.0, 2.0)
        return points
    p = {"A": 0, "B": rng.randint(80, 110)}
    p["C"] = p["B"] + rng.randint(80, 110)
    middle = (p["C"] + 360) / 2 + rng.randint(-12, 12)
    turn = rng.choice(TURNS)
    points = circle.place(circle.turned(p, turn))
    points["D"] = geo.polar((0, 0), rng.uniform(2.6, 3.1), middle + turn)
    return points


def s21_which_are_opposite(rng, link):
    at_a, at_b, p = link["which_opposite"]
    return [
        question("circle_opposite_name",
                 "Angle ABC is marked. Name the angle opposite it.",
                 "Angle ADC.",
                 ["Opposite angles do not share a side of the "
                  "quadrilateral."],
                 quad_figure(p, wanted("ABC", None))),
        question("circle_claim",
                 ["A student says that angle BCD is %s because "
                  "180 − %d = %d." % (deg(180 - at_b), at_b, 180 - at_b),
                  "Explain the mistake."],
                 "BCD is next to angle ABC, not opposite it. The opposite "
                 "angle is ADC, so angle ADC = %s." % deg(180 - at_b),
                 [OPPOSITE],
                 quad_figure(p, given("ABC", at_b), wanted("BCD", None))),
        question("circle_opposite",
                 "Find angle ADC, marked x, and angle BCD, marked y.",
                 "Angle ADC = %s, angle BCD = %s."
                 % (deg(180 - at_b), deg(180 - at_a)),
                 [OPPOSITE, TAKE_180 % (deg(at_b), deg(180 - at_b)),
                  TAKE_180 % (deg(at_a), deg(180 - at_a))],
                 quad_figure(p, given("ABC", at_b), given("BAD", at_a),
                             wanted("ADC"), wanted("BCD", "y"))),
        question("circle_condition",
                 ["A, B and C are on the circle, but D is inside it. A "
                  "student says that angles ABC and ADC must add up to "
                  "180°.",
                  "Is the student correct? Explain."],
                 "No. All four corners must be on the circle to use this "
                 "theorem.",
                 ["ABCD is not a cyclic quadrilateral."],
                 figure(corner_inside(rng), ("AB", "BC", "CD", "DA"),
                        names_visible="ABCD", circles=("OA",),
                        angles=(wanted("ABC", None), wanted("ADC", None)),
                        fills=[{"vertices": "ABCD", "tone": "faint"}])),
    ]


def draw_exterior(rng):
    """Stage 22 Q1-3: (angle ABC, positions)."""
    t = rng.choice((rng.randint(78, 86), rng.randint(96, 118)))
    return t, long_side(rng, t)


def long_side(rng, t):
    """AB long enough that its extension leaves room for angle CBE."""
    p = draw_quadrilateral(rng, t)
    need(circle.separation(p["A"], p["B"]) >= 62)
    return p


def s22_exterior_angle(rng, link):
    t, p = link["exterior"]
    if rng is None:
        t4 = 107
        p4 = quadrilateral(107, Fraction(58, 100), Fraction(42, 100))
    else:
        t4 = rng.randint(96, 118) if t < 90 else rng.randint(78, 86)
        need(t4 != 180 - t)
        p4 = long_side(rng, t4)
    line = "Angles on a straight line: 180° − %s = %s."

    def picture(p, *angles):
        return quad_figure(p, *angles, shade=False, extend=True)

    return [
        question("circle_exterior_quad", "Find angle CBE, marked x.",
                 found("CBE", 180 - t),
                 [line % (deg(t), deg(180 - t))],
                 picture(p, given("ABC", t), wanted("CBE", tone="peach"))),
        question("circle_opposite", "Find angle ADC, marked x.",
                 found("ADC", 180 - t),
                 [OPPOSITE, TAKE_180 % (deg(t), deg(180 - t))],
                 picture(p, given("ABC", t), wanted("ADC", tone="peach"))),
        question("circle_exterior_why",
                 "Explain why the two marked angles, CBE and ADC, are "
                 "equal.",
                 "Each of them adds up to 180° with angle ABC.",
                 ["ABC and CBE are angles on a straight line.",
                  "ABC and ADC are opposite angles in a cyclic "
                  "quadrilateral."],
                 picture(p, wanted("CBE", None, "peach"),
                         wanted("ADC", None, "peach"))),
        question("circle_exterior_quad", "Find angle ADC, marked x.",
                 found("ADC", 180 - t4),
                 ["The exterior angle of a cyclic quadrilateral equals the "
                  "opposite interior angle.",
                  "Or: ABC = 180° − %s = %s, then ADC = 180° − %s = %s."
                  % (deg(180 - t4), deg(t4), deg(t4), deg(180 - t4))],
                 picture(p4, given("CBE", 180 - t4, "peach"),
                         wanted("ADC", tone="peach"))),
    ]


# ---- H. Cutting a chord in half (Stages 23-24) -----------------------

# (half chord, distance from O, radius) in centimetres. The chord is never
# close to the edge, so M and its lengths have room.
CHORDS = ((4, 3, 5), (8, 6, 10), (12, 5, 13), (15, 8, 17), (12, 9, 15),
          (16, 12, 20), (24, 10, 26), (20, 15, 25))
# Chords far enough from the edge to carry a length beside M.
ROOMY = ((12, 5, 13), (15, 8, 17), (24, 10, 26))


def chord_figure(half, height, turn=(0, False), lengths=(), halves=False,
                 right=True, ticks=False):
    """OAB with M halfway along AB, drawn to its true lengths.

    lengths  measured lines such as (("OA", 13),)
    """
    points = shapes.transform(
        {"O": (0.0, 0.0), "A": (-half, height), "B": (half, height),
         "M": (0.0, height)}, *turn)
    sizes = dict(lengths)
    away = {"OA": "M", "OM": "A", "MB": "O"}
    edges = [segment(e, label="%d cm" % sizes[e], away=away[e])
             if e in sizes else e for e in ("OA", "OB", "AM", "MB", "OM")]
    return figure(
        points, edges, names_visible="OABM", circles=("OA",), dots="O",
        rights=("OMA",) if right else (),
        ticks=[{"edges": ["AM", "MB"]}] if ticks else (),
        fills=[{"vertices": "OAM", "tone": "green"},
               {"vertices": "OBM", "tone": "peach"}] if halves else ())


def chord_turn(rng):
    return rng.choice(TURNS), rng.random() < 0.5


def draw_chord(rng):
    """Stage 23 Q1-3: ((half, height, radius), turn)."""
    return rng.choice(CHORDS), chord_turn(rng)


HALVES = "The perpendicular from the centre cuts a chord in half."


def s23_half_a_chord(rng, link):
    (half, height, radius), turn = link["chord"]
    if rng is None:
        (half4, height4, _), turn4 = (12, 5, 13), (0, False)
    else:
        (half4, height4, _), turn4 = rng.choice(ROOMY), chord_turn(rng)
        need(half4 != half)
    fig = chord_figure(half, height, turn, halves=True)
    return [
        question("circle_equal_radii",
                 "Which two sides of triangle OAB must be equal? Give a "
                 "reason.",
                 "OA = OB. Both are radii of the same circle.",
                 ["Triangle OAB is isosceles."], fig),
        question("circle_chord_why", "Explain why AM and MB are equal.",
                 "Triangle OAB is isosceles, and the line from O at right "
                 "angles to AB is its line of symmetry. So M is halfway "
                 "along AB.",
                 ["Or: OA = OB, OM is shared and both triangles have a "
                  "right angle at M, so they are congruent (RHS)."],
                 fig,
                 worked=chord_figure(half, height, turn, halves=True,
                                     ticks=True)),
        question("circle_chord_half",
                 "AB = %d cm. Find the length of AM." % (2 * half),
                 "AM = %d cm." % half,
                 [HALVES, "%d ÷ 2 = %d." % (2 * half, half)], fig),
        question("circle_chord_half", "Find the length of AB.",
                 "AB = %d cm." % (2 * half4),
                 [HALVES, "2 × %d = %d." % (half4, 2 * half4)],
                 chord_figure(half4, height4, turn4, (("MB", half4),),
                              halves=True)),
    ]


def s24_chord_lengths(rng):
    if rng is None:
        rows = ((8, 6, 10), (12, 5, 13), (15, 8, 17), (4, 3, 5))
        turns = ((0, False),) * 4
    else:
        rows = rng.sample(CHORDS, 4)
        need(len({row[2] for row in rows[:3]}) == 3)
        # A length printed on OM needs OM to be fairly long.
        need(all(h / r >= 0.45 for _, h, r in rows[1:3]))
        turns = [chord_turn(rng) for _ in rows]
    (a1, h1, r1), (a2, h2, r2), (a3, h3, r3), (a4, h4, _) = rows
    return [
        question("circle_chord_length",
                 "AB = %d cm. Find the length of OM." % (2 * a1),
                 "OM = %d cm." % h1,
                 [HALVES + " AM = %d cm." % a1,
                  "Pythagoras: OM² = %d² − %d² = %d."
                  % (r1, a1, h1 * h1),
                  "OM = %d cm." % h1],
                 chord_figure(a1, h1, turns[0], (("OA", r1),)),
                 worked=chord_figure(a1, h1, turns[0], (("OA", r1),),
                                     halves=True, ticks=True)),
        question("circle_chord_length", "Find the length of AB.",
                 "AB = %d cm." % (2 * a2),
                 ["Pythagoras: AM² = %d² − %d² = %d."
                  % (r2, h2, a2 * a2),
                  "AM = %d cm. AM is only half of the chord." % a2,
                  "AB = 2 × %d = %d cm." % (a2, 2 * a2)],
                 chord_figure(a2, h2, turns[1], (("OA", r2), ("OM", h2)))),
        question("circle_chord_length",
                 "AB = %d cm. Find the radius of the circle." % (2 * a3),
                 "OA = %d cm." % r3,
                 [HALVES + " AM = %d cm." % a3,
                  "Pythagoras: OA² = %d² + %d² = %d."
                  % (a3, h3, r3 * r3),
                  "OA = %d cm." % r3],
                 chord_figure(a3, h3, turns[2], (("OM", h3),))),
        question("circle_chord_why",
                 "M is the midpoint of AB. Explain why OM must be at right "
                 "angles to AB.",
                 "OA = OB (radii), AM = MB and OM is shared, so triangles "
                 "OAM and OBM are congruent (SSS). The two angles at M are "
                 "equal and add up to 180°, so each is 90°.",
                 ["Angles on a straight line add up to 180°."],
                 chord_figure(a4, h4, turns[3], right=False, ticks=True)),
    ]


# ---- I. Recognition and exploration (Stages 25-26) -------------------

def s25_which_relationship(rng):
    if rng is None:
        one = {"A": 180, "B": 0, "C": 65}
        two = {"A": 210, "B": 310, "C": 125, "D": 42}
        three = {"A": 200, "B": 300, "C": 35, "D": 125}
        four = star_trek(50, 10)
    else:
        c = rng.randint(44, 136)
        need(abs(c - 90) >= 8)
        one = random_turn({"A": 180, "B": 0, "C": c}, rng)
        _, two = same_segment(rng)
        three = draw_quadrilateral(rng, rng.choice(
            (rng.randint(64, 82), rng.randint(98, 116))))
        four = random_turn(uneven_chord(rng, rng.randint(34, 64)), rng)
    ask = "Name a circle theorem you can use, and write what it tells you."
    return [
        question("circle_recognise", ["AB is a diameter.", ask],
                 "The angle in a semicircle is a right angle, so angle ACB "
                 "is 90°.", ["AB is the diameter it stands on."],
                 in_semicircle(one)),
        question("circle_recognise", ask,
                 "Angles in the same segment are equal, so angle ACB = angle "
                 "ADB.",
                 ["Angle CAD = angle CBD is also correct."],
                 drawing(two, FOUR_ARMS, "ABCD")),
        question("circle_recognise", ask,
                 "Opposite angles in a cyclic quadrilateral add up to 180°, "
                 "so angle ABC + angle ADC = 180°.",
                 ["Angle BAD + angle BCD = 180° is also correct."],
                 quad_figure(three, shade=False)),
        question("circle_recognise", ["O is the centre.", ask],
                 "The angle at the centre is twice the angle at the "
                 "circumference, so angle AOB = 2 × angle ACB.",
                 ["Both angles stand on the same arc AB."],
                 centre_figure(four)),
    ]


def draw_explore(rng):
    """Stage 26: (angle CAB, positions). AD stays clear of angle CAB."""
    a = rng.randint(26, 54)
    need(a not in (30, 45))
    d = 2 * a + rng.randint(36, 80)
    need(d <= 146)
    return a, random_turn({"A": 180, "B": 0, "C": 2 * a, "D": d}, rng)


def s26_what_can_we_find(rng, link):
    a, p = link["explore"]
    b = 90 - a
    fig = drawing(p, "AB AC BC AD BD OC", "ABCD", centre=True,
                  angles=(given("CAB", a),))
    return [
        question("circle_explore",
                 "Find two different right angles. Explain how you know.",
                 "Angle ACB = 90° and angle ADB = 90°.",
                 ["Both are angles in a semicircle, because AB is a "
                  "diameter."], fig),
        question("circle_explore",
                 "Name an isosceles triangle that has O as one corner. Which "
                 "two sides are equal?",
                 "Triangle AOC, with OA = OC, or triangle BOC, with OB = OC.",
                 ["OA, OB and OC are all radii."], fig),
        question("circle_explore_all",
                 "Find three more angles. Give a reason for each one.",
                 "Any three correct angles. For example, angle ABC = %s, "
                 "angle ACO = %s, angle BCO = %s, angle AOC = %s, angle "
                 "BOC = %s."
                 % tuple(deg(v) for v in (b, a, b, 180 - 2 * a, 2 * a)),
                 ["ABC: angles in triangle ABC, 180° − 90° − %s = %s."
                  % (deg(a), deg(b)),
                  "ACO and BCO: base angles of isosceles triangles.",
                  "AOC: angles in triangle AOC, 180° − %s − %s = %s."
                  % (deg(a), deg(a), deg(180 - 2 * a))], fig),
        question("circle_routes",
                 ["Two students want to find angle BOC. One uses the "
                  "isosceles triangle BOC. The other uses an angle at the "
                  "circumference.",
                  "Explain how each method works."],
                 "Both give angle BOC = %s." % deg(2 * a),
                 ["Isosceles triangle: ACB = 90°, so ABC = %s and OCB = %s. "
                  "Then 180° − %s − %s = %s."
                  % (deg(b), deg(b), deg(b), deg(b), deg(2 * a)),
                  "Angle at the centre: BOC and BAC stand on the same arc, "
                  "so 2 × %s = %s." % (deg(a), deg(2 * a))], fig),
    ]


# ---- J. Independent reasoning (Stages 27-28) -------------------------

def draw_hidden_isosceles(rng):
    """Stage 27 Q1 and stage 28 Q3: (angle ACB, positions)."""
    t = rng.randint(36, 62)
    need(t not in (45, 60))
    return t, random_turn(uneven_chord(rng, t), rng)


def with_chord(p, *angles):
    return drawing(p, "OA OB CA CB AB", "ABC", centre=True, angles=angles)


def s27_missing_angle(rng, link):
    t, p = link["hidden_isosceles"]
    if rng is None:
        a2, p2 = 32, {"A": 180, "B": 0, "C": 64, "D": 125}
        t3, p3 = 50, {"A": 210, "B": 310, "C": 125, "D": 42}
        t4, p4 = 110, star_trek(110)
    else:
        a2, p2 = draw_explore(rng)
        t3, p3 = same_segment(rng, 40, 64)
        need(circle.separation(p3["B"], p3["D"]) % 2 == 0)
        (t4, p4), = obtuse_cases(rng, (0,), {120})
    dab = circle.separation(p3["B"], p3["D"]) // 2
    abd = 180 - t3 - dab
    need(dab != t3)
    small = 360 - 2 * t4
    return [
        question("circle_chain", "Find angle OAB, marked x.",
                 found("OAB", 90 - t),
                 [STAR_TREK + " AOB = %s." % deg(2 * t),
                  "OA = OB because both are radii, so triangle OAB is "
                  "isosceles.",
                  "(180° − %s) ÷ 2 = %s." % (deg(2 * t), deg(90 - t))],
                 with_chord(p, given("ACB", t), wanted("OAB"))),
        question("circle_chain",
                 "AB is a diameter. Find angle CBA, marked x.",
                 found("CBA", 90 - a2),
                 [SEMICIRCLE,
                  "Angles in a triangle: 180° − 90° − %s = %s."
                  % (deg(a2), deg(90 - a2))],
                 drawing(p2, "AB AC BC AD BD", "ABCD", centre=True,
                         angles=(given("CAB", a2), wanted("CBA")))),
        question("circle_chain", "Find angle ABD, marked x.",
                 found("ABD", abd),
                 [SAME_SEGMENT + " ADB = ACB = %s." % deg(t3),
                  "Angles in triangle ABD: 180° − %s − %s = %s."
                  % (deg(t3), deg(dab), deg(abd))],
                 drawing(p3, FOUR_ARMS + " AB CD", "ABCD",
                         angles=(given("ACB", t3), given("DAB", dab),
                                 wanted("ABD")))),
        question("circle_chain", "Find angle ACB, marked x.",
                 found("ACB", t4),
                 [POINT % (deg(small), deg(2 * t4)),
                  "ACB stands on the same arc as the reflex angle: "
                  "%s ÷ 2 = %s." % (deg(2 * t4), deg(t4))],
                 centre_figure(p4, given("AOB", small), wanted("ACB"))),
    ]


def expression(k, c):
    return "(%dx %s %d)°" % (k, "+" if c > 0 else "−", abs(c))


def split_into_x(rng, first, second, pairs):
    """x and two expressions in x with the sizes first and second."""
    p, q = rng.choice(pairs)
    x = rng.randint(8, 34)
    c, d = first - p * x, second - q * x
    need(2 <= abs(c) <= 40 and 2 <= abs(d) <= 40)
    need(c + d != 0 and x not in (abs(c), abs(d)))
    return x, (p, c), (q, d)


def totals(x, one, two, total):
    """The equation for x, worked in three short lines."""
    k, c = one[0] + two[0], one[1] + two[1]
    left = "%s + %s" % (expression(*one)[1:-2], expression(*two)[1:-2])
    return ["%s = %d" % (left, total),
            "%dx %s %d = %d, so %dx = %d."
            % (k, "+" if c > 0 else "−", abs(c), total, k, total - c),
            "x = %d ÷ %d = %d." % (total - c, k, x)]


def s28_explain(rng, link):
    t, p = link["hidden_isosceles"]
    t4, _, p4 = link["last_across"]
    if rng is None:
        t1, x1, one, two = 100, 30, (3, 10), (2, 20)
        p1 = quadrilateral(100, Fraction(40, 100), Fraction(45, 100))
        a2, x2, three, four = 38, 17, (2, 4), (3, 1)
        p2 = {"A": 180, "B": 0, "C": 76}
    else:
        t1 = rng.randint(76, 104)
        need(abs(t1 - 90) >= 4)
        x1, one, two = split_into_x(rng, t1, 180 - t1,
                                    ((3, 2), (2, 3), (4, 2), (2, 4), (3, 4)))
        p1 = draw_quadrilateral(rng, t1)
        a2 = rng.randint(37, 53)
        need(abs(a2 - 45) >= 3)
        x2, three, four = split_into_x(rng, a2, 90 - a2,
                                       ((2, 3), (3, 2), (2, 4), (4, 2)))
        p2 = random_turn({"A": 180, "B": 0, "C": 2 * a2}, rng)
    return [
        question("circle_algebra",
                 "Find x, then find angles ABC and ADC.",
                 "x = %d. Angle ABC = %s, angle ADC = %s."
                 % (x1, deg(t1), deg(180 - t1)),
                 [OPPOSITE] + totals(x1, one, two, 180),
                 quad_figure(p1, given("ABC", expression(*one)),
                             given("ADC", expression(*two)), shade=False)),
        question("circle_algebra", "AB is a diameter. Find x.",
                 "x = %d." % x2,
                 [SEMICIRCLE, "The other two angles add up to 90°."]
                 + totals(x2, three, four, 90)
                 + ["Check: %s + %s = 90°." % (deg(a2), deg(90 - a2))],
                 in_semicircle(p2, given("CAB", expression(*three)),
                               given("ABC", expression(*four)))),
        question("circle_chain", "Find angle ACB, marked x.",
                 found("ACB", t),
                 ["OA = OB because both are radii, so OBA = OAB = %s."
                  % deg(90 - t),
                  "Angles in triangle OAB: 180° − %s − %s = %s."
                  % (deg(90 - t), deg(90 - t), deg(2 * t)),
                  STAR_TREK + " %s ÷ 2 = %s." % (deg(2 * t), deg(t))],
                 with_chord(p, given("OAB", 90 - t), wanted("ACB"))),
        question("circle_two_reasons",
                 ["A student says that angle ADB is %s because both angles "
                  "stand on AB." % deg(t4),
                  "What has the student missed? Find angle ADB and give two "
                  "different reasons for your answer."],
                 "C and D are on opposite sides of AB, so the angles stand "
                 "on different arcs. " + found("ADB", 180 - t4),
                 ["Reason 1: ACBD is a cyclic quadrilateral, so opposite "
                  "angles add up to 180°. 180° − %s = %s."
                  % (deg(t4), deg(180 - t4)),
                  "Reason 2: the angles at the centre are 2 × %s = %s and "
                  "360° − %s = %s. Then %s ÷ 2 = %s."
                  % (deg(t4), deg(2 * t4), deg(2 * t4), deg(360 - 2 * t4),
                     deg(360 - 2 * t4), deg(180 - t4))],
                 drawing(p4, FOUR_ARMS + " AB", "ABCD",
                         angles=(given("ACB", t4), wanted("ADB", None)))),
    ]


# ---- Assembly --------------------------------------------------------

# Cases that need the drawing helpers above.
SET_A_CASES.update({
    "across": (50, {"A": 210, "B": 310, "C": 90, "D": 35},
               {"A": 210, "B": 310, "C": 90, "D": 260}),
    "which_opposite": (90, 95, {"A": 220, "B": 300, "C": 30, "D": 120}),
    "exterior": (112, quadrilateral(112, Fraction(42, 100),
                                    Fraction(56, 100))),
    "chord": ((4, 3, 5), (0, False)),
    "explore": (35, {"A": 180, "B": 0, "C": 70, "D": 130}),
    "hidden_isosceles": (50, star_trek(50, 10)),
    "last_across": (50, None, {"A": 210, "B": 310, "C": 90, "D": 260}),
})
CASES.update({
    "across": draw_across,
    "which_opposite": draw_which_opposite,
    "exterior": draw_exterior,
    "chord": draw_chord,
    "explore": draw_explore,
    "hidden_isosceles": draw_hidden_isosceles,
    "last_across": draw_across,
})

def builders(seed):
    link = linked(seed)
    return (
        s01_chords_diameters_radii,
        partial(s02_two_ways_round, link=link),
        s03_which_chord,
        partial(s04_which_arc, link=link),
        partial(s05_hidden_triangle, link=link),
        partial(s06_extend_a_radius, link=link),
        partial(s07_both_halves, link=link),
        partial(s08_to_the_centre, link=link),
        partial(s09_to_the_circumference, link=link),
        s10_spot_the_relationship,
        partial(s11_reflex_centre, link=link),
        partial(s12_which_centre_angle, link=link),
        partial(s13_becomes_a_diameter, link=link),
        s14_semicircle_angles,
        partial(s15_must_it_be_right, link=link),
        partial(s16_same_arc, link=link),
        s17_matching_angles,
        partial(s18_what_is_equal, link=link),
        partial(s19_other_side, link=link),
        s20_opposite_angles,
        partial(s21_which_are_opposite, link=link),
        partial(s22_exterior_angle, link=link),
        partial(s23_half_a_chord, link=link),
        s24_chord_lengths,
        s25_which_relationship,
        partial(s26_what_can_we_find, link=link),
        partial(s27_missing_angle, link=link),
        partial(s28_explain, link=link),
    )


signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "circle.theorems", builders(seed), plan.STAGES, seed,
        plan.expected_form, attempts=2000)

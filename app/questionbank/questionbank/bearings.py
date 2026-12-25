"""Bearings v1: describing journeys, measuring, drawing and reasoning.

Role: generate · Part of: questionbank/bearings · Pure

Built to docs/BEARINGS_TEACHING_PLAN.txt and the teacher's system: where
am I, where am I going, join them, north where I am, measure clockwise
from north. Every builder takes rng: None returns the authored Set A; a
Random gives a fresh set that keeps each position's teaching purpose.

Figures are public drawing data in km with north as +y ("bearing_map" and
"bearing_compass"); worksheet_studio/studio/bearings_scene.py draws them.
A figure marked shared is printed once under the stage instruction.
explanation_figure is the private answer-key drawing.
tests/smoke_bearings.py re-reads every answer from the figure and prompt.
"""

import math

from . import bearings_plan as plan
from . import bearings_model as model
from . import ladder_kit


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

TRIPLES = ((3, 4), (4, 3), (6, 8), (8, 6))   # east, north: whole direct routes
LETTER_SETS = ("ABC", "PQR", "XYZ", "LMN", "DEF")
QUADRANTS = (                                 # (word, lowest, highest bearing)
    ("north-east", 20, 70),
    ("south-east", 110, 160),
    ("south-west", 200, 250),
    ("north-west", 290, 340),
)
MAIN = (("north", 0), ("east", 90), ("south", 180), ("west", 270))
BETWEEN = (
    ("north-east", 45, "NE",
     "Halfway between north (0°) and east (90°): 45°."),
    ("south-east", 135, "SE",
     "East is 90°. Half a quarter turn more: 90 + 45 = 135°."),
    ("south-west", 225, "SW",
     "South is 180°. Half a quarter turn more: 180 + 45 = 225°."),
    ("north-west", 315, "NW",
     "West is 270°. Half a quarter turn more: 270 + 45 = 315°."),
)
TURN_WORDS = {90: "a quarter turn", 180: "a half turn",
              270: "three quarters of a turn"}


# ---- Small shared pieces ---------------------------------------------

def need(condition):
    """An unlucky draw: ladder_kit retries with another rng."""
    if not condition:
        raise ValueError("redraw")


def km(value):
    return "%d km" % value


def as_bearing(value):
    return model.three_figure(value) + "°"


def question(code, prompt, result, steps=(), figure=None, worked=None):
    lines = list(prompt)
    item = {
        "form": plan.form_id("bearings." + code),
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


# ---- Figure data (public) ----------------------------------------------

def place(name, x, y, quiet=False):
    """A named point in km; quiet points are drawn without dot or name."""
    row = {"name": name, "x": round(float(x), 4), "y": round(float(y), 4)}
    if quiet:
        row["quiet"] = True
    return row


def leg(start, end, style="directed", label=None):
    """style: directed (arrow), plain or guide."""
    row = {"from": start, "to": end, "style": style}
    if label:
        row["label"] = label
    return row


def step(start, end, quiet=False):
    """East then north movements from start to end."""
    return {"from": start, "to": end, "quiet": quiet}


def north_at(name, quiet=False):
    return {"at": name, "quiet": quiet}


def turn(at, to, label=None, directed=True, style="clockwise"):
    """style: clockwise (the bearing) or anticlockwise (a student's slip)."""
    row = {"at": at, "to": to, "directed": directed, "style": style}
    if label:
        row["label"] = label
    return row


def bearing_map(places, grid=False, legs=(), steps=(), norths=(), turns=(),
                circle=None, shared=False, souths=(), arcs=(), measure=False):
    """souths: guide lines due south from a place. arcs: an angle at a place
    from a bearing to another place ({at, from, to, label}). measure: drawn
    large enough for a protractor."""
    fig = {"kind": "bearing_map", "places": list(places), "grid": bool(grid)}
    if legs:
        fig["legs"] = list(legs)
    if steps:
        fig["steps"] = list(steps)
    if norths:
        fig["norths"] = list(norths)
    if turns:
        fig["turns"] = list(turns)
    if circle:
        fig["circle"] = circle
    if souths:
        fig["souths"] = list(souths)
    if arcs:
        fig["arcs"] = list(arcs)
    if measure:
        fig["measure"] = True
    if shared:
        fig["shared"] = True
    return fig


def compass(rays=(), turn_to=None, turn_label=None, shared=False,
            small_from=None, small_label=None):
    """small_from: mark the small angle from that bearing to the first ray."""
    fig = {"kind": "bearing_compass", "rays": list(rays)}
    if turn_to is not None:
        fig["turn"] = turn_to
        if turn_label:
            fig["turn_label"] = turn_label
    if small_from is not None:
        fig["small"] = {"from": small_from}
        if small_label:
            fig["small"]["label"] = small_label
    if shared:
        fig["shared"] = True
    return fig


def ray(bearing, label=None):
    row = {"bearing": bearing}
    if label:
        row["label"] = label
    return row


def separated(points, gap):
    return all(math.hypot(a[0] - b[0], a[1] - b[1]) >= gap
               for i, a in enumerate(points) for b in points[i + 1:])


def two_places(rng, fixed):
    """Start at the origin and a destination 3 to 6 km away, off the axes."""
    if rng is None:
        return fixed
    end = (rng.randint(-5, 5), rng.randint(-4, 4))
    need(end[0] != 0 and end[1] != 0)
    need(3 <= math.hypot(*end) <= 6.5)
    return (0, 0), end


# ---- Block A: describing a journey (stages 1-3) ------------------------

def triple(rng):
    return (3, 4) if rng is None else rng.choice(TRIPLES)


def s01_where_going(rng, route=None):
    east, north = triple(rng) if route is None else route
    a, b = place("A", 0, 0), place("B", east, north)
    shown = bearing_map([a, b], grid=True, shared=True)
    worked = bearing_map([a, b], grid=True, steps=[step("A", "B")])
    return [
        question("displacement", ["How far east is B from A?"],
                 "%s east" % km(east),
                 ["Count the grid squares across from A to B: %d." % east],
                 shown),
        question("displacement", ["How far north is B from A?"],
                 "%s north" % km(north),
                 ["Count the grid squares up from A to B: %d." % north]),
        question("displacement",
                 ["Describe how to travel from A to B using only movements "
                  "east and north."],
                 "Travel %s east and %s north (in either order)." % (
                     km(east), km(north)),
                 ["Going north first and then east ends at B too."],
                 worked=worked),
        question("error",
                 ['A student says: "To get from A to B, travel %s east."'
                  % km(east),
                  "Explain why this instruction is not enough."],
                 "It only gives the east movement. B is also %s north of A, "
                 "so the instruction must say that too." % km(north)),
    ]


def s02_direct_route(rng, route=None):
    east, north = triple(rng) if route is None else route
    direct = int(math.hypot(east, north))
    a, b = place("A", 0, 0), place("B", east, north)
    shown = bearing_map([a, b], grid=True, steps=[step("A", "B")], shared=True)
    drawn = bearing_map([a, b], grid=True, steps=[step("A", "B", quiet=True)],
                        legs=[leg("A", "B")])
    reach = bearing_map([a, b], legs=[leg("A", "B", "plain", km(direct))],
                        circle={"at": "A", "radius": direct})
    return [
        question("direct_route", ["Draw the direct route from A to B."],
                 "A straight line from A to B.",
                 ["The direct route is the shortest way: one straight line."],
                 shown, drawn),
        question("direct_route",
                 ["The east movement, the north movement and the direct "
                  "route make a shape.",
                  "What shape is it?"],
                 "A right-angled triangle.",
                 ["East and north are at right angles, so the corner below B "
                  "is a right angle."]),
        question("direct_distance", ["Find the length of the direct route."],
                 km(direct),
                 ["Pythagoras: %d² + %d² = %d + %d = %d." % (
                     east, north, east * east, north * north, direct * direct),
                  "√%d = %d km." % (direct * direct, direct)]),
        question("information",
                 ['A student says: "B is %s from A. That is enough to find B."'
                  % km(direct),
                  "Explain the problem."],
                 "Many places are %s from A: they lie on a circle around A. "
                 "The direction is needed as well." % km(direct),
                 worked=reach),
    ]


def s03_two_descriptions(rng, route=None):
    east, north = triple(rng) if route is None else route
    direct = int(math.hypot(east, north))
    a, b = place("A", 0, 0), place("B", east, north)
    direction = as_bearing(model.bearing_of((0, 0), (east, north)))
    shown = bearing_map([a, b], grid=True,
                        legs=[leg("A", "B", label=km(direct))],
                        norths=[north_at("A")],
                        turns=[turn("A", "B", direction)], shared=True)
    return [
        question("displacement",
                 ["Complete the description: B is __ km east and __ km north "
                  "of A."],
                 "%s east and %s north." % (km(east), km(north)),
                 ["Count the grid squares across, then up."], shown),
        question("information",
                 ["The direct route from A to B is %s long." % km(direct),
                  "What else do you need to know to follow it?"],
                 "Its direction: which way to face before setting off.",
                 ["Many places are %s from A, in different directions."
                  % km(direct)]),
        question("direction_distance",
                 ["Read the direction of the direct route from the diagram, "
                  "and its length."],
                 "Direction %s, distance %s." % (direction, km(direct)),
                 ["The direction is the angle turned clockwise from north "
                  "at A."]),
        question("information",
                 ["Route 1: %s east, then %s north." % (km(east), km(north)),
                  "Route 2: %s in the direction %s." % (km(direct), direction),
                  "Explain why both routes end at B, even though route 1 is "
                  "longer."],
                 "Both describe the same change of position from A to B. "
                 "Route 1 walks %s along two sides of a triangle; route 2 "
                 "walks %s straight there." % (km(east + north), km(direct))),
    ]


# ---- Block A: the starting point (stages 4-6) --------------------------

def s04_standing(rng):
    if rng is None:
        letters, points = "ABC", ((0, 0), (5, 1), (2, 4))
    else:
        letters = rng.choice(LETTER_SETS)
        points = tuple((rng.randint(0, 6), rng.randint(0, 4)) for _ in range(3))
        need(separated(points, 2.5))
        (x1, y1), (x2, y2), (x3, y3) = points
        need(abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)) >= 6)
    p, q, r = letters
    shown = bearing_map([place(n, x, y) for n, (x, y) in zip(letters, points)],
                        shared=True)
    return [
        question("starting_point", ["A walker travels from %s to %s." % (p, q)],
                 "Start %s, destination %s." % (p, q),
                 ["Travelling from %s means standing at %s first." % (p, p)],
                 shown),
        question("starting_point", ["Find the bearing of %s from %s." % (q, p)],
                 "Start %s, destination %s." % (p, q),
                 ['"From %s" names the start: stand at %s.' % (p, p),
                  "%s is where you are looking." % q]),
        question("starting_point", ["Find the bearing of %s from %s." % (p, q)],
                 "Start %s, destination %s." % (q, p),
                 ["The same two places, reversed: now you stand at %s." % q]),
        question("starting_point",
                 ["Find the bearing of %s as seen from %s." % (r, q)],
                 "Start %s, destination %s." % (q, r),
                 ['"As seen from %s" means you stand at %s.' % (q, q)]),
    ]


def s05_north_belongs(rng):
    (a, b) = two_places(rng, ((0, 0), (4, 3)))
    (q0, p0) = two_places(rng, ((0, 0), (-4, -2)))
    (y0, x0) = two_places(rng, ((0, 0), (-3, 4)))
    if rng is None:
        first, second = "PQ", "XY"
    else:
        sets = [s for s in LETTER_SETS if s[0] != "A"]
        first, second = rng.sample(sets, 2)
    p, q = first[0], first[1]
    x, y = second[0], second[1]
    ab = [place("A", *a), place("B", *b)]
    pq = [place(q, *q0), place(p, *p0)]
    xy = [place(y, *y0), place(x, *x0)]
    return [
        question("north_line", ["The bearing of B from A."],
                 "Join A to B and draw north at A.",
                 ["The bearing of B from A starts at A."],
                 bearing_map(ab),
                 bearing_map(ab, legs=[leg("A", "B")], norths=[north_at("A")])),
        question("north_line", ["The bearing of A from B."],
                 "Join B to A and draw north at B.",
                 ["Now the journey starts at B, so north moves to B."],
                 bearing_map(ab),
                 bearing_map(ab, legs=[leg("B", "A")], norths=[north_at("B")])),
        question("north_line", ["The bearing of %s from %s." % (p, q)],
                 "Join %s to %s and draw north at %s." % (q, p, q),
                 ["The bearing of %s from %s starts at %s." % (p, q, q)],
                 bearing_map(pq),
                 bearing_map(pq, legs=[leg(q, p)], norths=[north_at(q)])),
        question("error",
                 ["A student wants the bearing of %s from %s." % (x, y),
                  "They draw north at %s. Explain the mistake and correct it."
                  % x],
                 "The bearing of %s from %s starts at %s, so north belongs at "
                 "%s, not %s. Draw north at %s." % (x, y, y, y, x, y),
                 ["The place after 'from' is where you stand."],
                 bearing_map(xy, legs=[leg(y, x, "plain")], norths=[north_at(x)]),
                 bearing_map(xy, legs=[leg(y, x)], norths=[north_at(y)])),
    ]


def s06_which_angle(rng):
    if rng is None:
        bearings = (50, 125, 230, 310)
    else:
        bearings = tuple(rng.randrange(low, high + 1, 5)
                         for _, low, high in QUADRANTS)
    rows = []
    sweeps = ("Turn clockwise from north to the route.",
              "Turn clockwise from north, past east, to the route.",
              "Turn clockwise from north, past east and south, to the route: "
              "a reflex angle.")
    for index, ((word, _, _), bearing) in enumerate(zip(QUADRANTS, bearings)):
        end = model.destination((0, 0), bearing, 4)
        places = [place("A", 0, 0), place("B", *end)]
        drawn = dict(legs=[leg("A", "B")], norths=[north_at("A")])
        worked = bearing_map(places, turns=[turn("A", "B")], **drawn)
        if index < 3:
            rows.append(question(
                "clockwise", ["B is %s of A." % word],
                sweeps[index],
                ["Bearings always turn clockwise from north."],
                bearing_map(places, **drawn), worked))
        else:
            rows.append(question(
                "error",
                ["B is %s of A." % word,
                 "A student marks the small angle between north and the "
                 "route, turning anticlockwise.",
                 "Explain the mistake and mark the correct angle."],
                "Bearings always turn clockwise from north. The correct angle "
                "is the large reflex angle, all the way round from north to "
                "the route.",
                ["The student's angle is the gap left over: 360° minus the "
                 "bearing."],
                bearing_map(places, turns=[turn("A", "B", directed=False,
                                                style="anticlockwise")],
                            **drawn),
                worked))
    return rows


# ---- Block A: reading and writing bearings (stages 7-9) ----------------

def s07_main_directions(rng):
    order = list(MAIN)
    if rng is not None:
        rng.shuffle(order)
    rows = []
    for index, (word, bearing) in enumerate(order):
        if bearing == 0:
            steps = ["Facing north needs no turn: 0°.",
                     "Written with three figures: 000°."]
        else:
            steps = ["%s is %s clockwise from north: %d°." % (
                         word.capitalize(), TURN_WORDS[bearing], bearing),
                     "Written with three figures: %03d°." % bearing]
        rows.append(question(
            "three_figure", ["Due %s." % word], as_bearing(bearing), steps,
            compass(shared=True) if index == 0 else None,
            compass([ray(bearing)], bearing or None, as_bearing(bearing))))
    return rows


def s08_between(rng):
    first, second = list(BETWEEN[:2]), list(BETWEEN[2:])
    if rng is not None:
        rng.shuffle(first)
        rng.shuffle(second)
    rows = []
    for index, (word, bearing, short, working) in enumerate(first + second):
        shown = compass([ray(bearing, short)]) if index < 2 else None
        rows.append(question(
            "three_figure", ["%s." % word.capitalize()], as_bearing(bearing),
            [working, "Written with three figures: %03d°." % bearing],
            shown, compass([ray(bearing)], bearing, as_bearing(bearing))))
    return rows


def s09_three_figures(rng):
    if rng is None:
        one, two, three, slip = 7, 52, 105, 70
    else:
        one = rng.randint(1, 9)
        two = rng.choice([n for n in range(11, 100) if n % 10])
        three = rng.randint(100, 359)
        slip = rng.randrange(20, 100, 10)
    rows = []
    for value in (one, two, three):
        rows.append(question(
            "three_figure", ["Write %d° as a three-figure bearing." % value],
            "%03d°" % value,
            ["Fill the figures in front with zeros: %03d°." % value
             if value < 100 else "It already has three figures."]))
    rows.append(question(
        "error",
        ["A student writes %d° as the bearing %d00." % (slip // 10, slip // 10),
         "Explain the mistake and write the correct bearing."],
        "%d00 is a different number of degrees. A bearing gets its three "
        "figures from zeros in front: %03d°." % (slip // 10, slip),
        ["Zeros go in front, never on the end."]))
    return rows


# ---- Block B: reading bearings and reflex bearings (stages 10-13) -------

MEASURE_PAIRS = (("B", "A"), ("D", "C"), ("F", "E"), ("H", "G"))
ROUTE_STARTS = "PQRS"
TOLERANCE = 2        # degrees either way accepted when measuring


def measured(value):
    return "%s (accept within %d° either way)" % (as_bearing(value), TOLERANCE)


def measuring_steps(start, value):
    return ["Put the protractor's centre on %s, with 0° along the north line."
            % start,
            "Read clockwise round to the route: %s." % as_bearing(value)]


def s10_reading(rng):
    if rng is None:
        values = (35, 78, 120, 165)
    else:
        values = (rng.randint(20, 60), rng.randint(61, 89),
                  rng.randint(95, 145), rng.randint(146, 175))
    rows = []
    for index, (value, (to, start)) in enumerate(zip(values, MEASURE_PAIRS)):
        end = model.destination((0, 0), value, 4)
        places = [place(start, 0, 0), place(to, *end)]
        drawn = dict(legs=[leg(start, to)], norths=[north_at(start)])
        support = [turn(start, to)] if index == 0 else []
        rows.append(question(
            "measure", ["Measure the bearing of %s from %s." % (to, start)],
            measured(value), measuring_steps(start, value),
            bearing_map(places, turns=support, measure=True, **drawn),
            bearing_map(places, turns=[turn(start, to, as_bearing(value))],
                        **drawn)))
    return rows


def s11_continuing(rng):
    if rng is None:
        south, west = (20, 50), (15, 40)
    else:
        south = tuple(sorted(rng.sample(range(10, 81, 5), 2)))
        west = tuple(sorted(rng.sample(range(10, 81, 5), 2)))
    rows = []
    for base, word, offsets in ((180, "south", south), (270, "west", west)):
        for offset in offsets:
            value = base + offset
            rows.append(question(
                "reflex",
                ["A route is %d° clockwise beyond %s." % (offset, word)],
                as_bearing(value),
                ["%s is %d°." % (word.capitalize(), base),
                 "%d + %d = %d°." % (base, offset, value)],
                compass([ray(value)], small_from=base,
                        small_label="%d°" % offset),
                compass([ray(value)], value, as_bearing(value))))
    return rows


def s12_missing_turn(rng):
    if rng is None:
        angles, slip = (30, 45, 72), 25
    else:
        angles = tuple(rng.sample(range(12, 81), 3))
        slip = rng.randint(10, 40)
        need(slip not in angles)
    rows = []
    for angle in angles:
        value = 360 - angle
        rows.append(question(
            "reflex", ["A route is %d° west of north." % angle],
            as_bearing(value),
            ["%d° anticlockwise from north is the same as turning clockwise "
             "360 − %d = %d°." % (angle, angle, value)],
            compass([ray(value)], small_from=0, small_label="%d°" % angle),
            compass([ray(value)], value, as_bearing(value))))
    value = 360 - slip
    rows.append(question(
        "error",
        ["A student says a route %d° west of north has bearing %03d°."
         % (slip, slip),
         "Explain the mistake and give the correct bearing."],
        "The student measured anticlockwise. A bearing turns clockwise from "
        "north: 360 − %d = %s." % (slip, as_bearing(value)),
        ["Clockwise all the way round leaves only %d° to go." % slip],
        compass([ray(value)], small_from=0, small_label="%d°" % slip),
        compass([ray(value)], value, as_bearing(value))))
    return rows


def quadrant(value):
    return int(value // 90)


def s13_independent(rng):
    if rng is None:
        values = [42, 148, 214, 327]
    else:
        values = [rng.randint(15, 80), rng.randint(100, 170),
                  rng.randint(190, 260), rng.randint(280, 345)]
        rng.shuffle(values)
        need(not (values[2] > 180 and values[3] > 180))   # reflex not grouped
    rows = []
    for value, start in zip(values, ROUTE_STARTS):
        end = model.destination((0, 0), value, 4)
        hidden = "to_" + start
        places = [place(start, 0, 0), place(hidden, *end, quiet=True)]
        drawn = dict(legs=[leg(start, hidden)], norths=[north_at(start)])
        rows.append(question(
            "measure", ["Measure the bearing of the route from %s." % start],
            measured(value), measuring_steps(start, value),
            bearing_map(places, measure=True, **drawn),
            bearing_map(places, turns=[turn(start, hidden, as_bearing(value))],
                        **drawn)))
    return rows


# ---- Block B: turning around (stages 14-17) ------------------------------

OPPOSITE = {
    "north": "south", "east": "west", "south": "north", "west": "east",
    "north-east": "south-west", "south-east": "north-west",
    "south-west": "north-east", "north-west": "south-east",
}
CARDINALS = (0, 90, 180, 270)


def back_steps(value):
    if value < 180:
        return ["Half a turn more: %d + 180 = %d." % (value, value + 180)]
    return ["Half a turn more would be %d + 180 = %d, past a full turn."
            % (value, value + 180),
            "%d − 360 = %d, the same as %d − 180." % (
                value + 180, value - 180, value)]


def s14_walking_back(rng):
    if rng is None:
        main, between, low, high = "east", "south-east", 30, 250
    else:
        main = rng.choice(("north", "east", "south", "west"))
        between = rng.choice(("north-east", "south-east", "south-west",
                              "north-west"))
        low = rng.choice([v for v in range(10, 171, 5) if v != 90])
        high = rng.choice([v for v in range(190, 351, 5) if v != 270])
    return [
        question("reverse", ["Face %s. Turn around." % main,
                             "Which direction are you facing now?"],
                 "%s." % OPPOSITE[main].capitalize(),
                 ["Turning around is half a turn: 180°."]),
        question("reverse", ["Face %s. Turn around." % between,
                             "Which direction are you facing now?"],
                 "%s." % OPPOSITE[between].capitalize(),
                 ["Both parts of the direction swap: north and south, east "
                  "and west."]),
        question("reverse", ["Face a bearing of %s. Turn through 180°."
                             % as_bearing(low),
                             "What is your bearing now?"],
                 as_bearing(low + 180), back_steps(low)),
        question("reverse", ["Face a bearing of %s. Turn around."
                             % as_bearing(high),
                             "What is your bearing now?"],
                 as_bearing(high - 180), back_steps(high)),
    ]


def reverse_bearing(rng):
    return 65 if rng is None else rng.choice(
        [v for v in range(20, 161, 5) if v != 90])


def s15_moving_start(rng):
    value = reverse_bearing(rng)
    back = value + 180
    end = model.destination((0, 0), value, 5)
    places = [place("A", 0, 0), place("B", *end)]
    return [
        question("north_line",
                 ["B is on a bearing of %s from A." % as_bearing(value),
                  "Draw north at A and mark this bearing."],
                 "North at A; the clockwise angle from north to AB is %s."
                 % as_bearing(value),
                 ["The bearing of B from A starts at A."],
                 bearing_map(places, legs=[leg("A", "B", "plain")], shared=True),
                 bearing_map(places, legs=[leg("A", "B")], norths=[north_at("A")],
                             turns=[turn("A", "B", as_bearing(value))])),
        question("reverse", ["Draw the direction of travel back from B to A."],
                 "An arrow along the same line, pointing from B to A.",
                 ["The places stay put; only the direction of travel changes."],
                 worked=bearing_map(places, legs=[leg("B", "A")])),
        question("north_line", ["Place north where the journey back starts."],
                 "North at B.",
                 ["The bearing of A from B starts at B."],
                 worked=bearing_map(places, legs=[leg("B", "A")],
                                    norths=[north_at("B")])),
        question("reverse", ["Now find the bearing of A from B, starting from "
                             "north at B."],
                 as_bearing(back),
                 ["Turn clockwise from north at B round to BA.",
                  "%d + 180 = %d°." % (value, back)],
                 worked=bearing_map(places, legs=[leg("B", "A")],
                                    norths=[north_at("B")],
                                    turns=[turn("B", "A", as_bearing(back))])),
    ]


def s16_why_180(rng):
    value = reverse_bearing(rng)
    back = value + 180
    end = model.destination((0, 0), value, 5)
    places = [place("A", 0, 0), place("B", *end)]
    line = dict(legs=[leg("A", "B", "plain")])
    first = turn("A", "B", as_bearing(value))
    both = [north_at("A"), north_at("B")]
    return [
        question("reverse_reason",
                 ["Draw north lines at both A and B.",
                  "How are the two north lines related?"],
                 "They are parallel: north is the same direction everywhere "
                 "on the map.", [],
                 bearing_map(places, norths=[north_at("A")], turns=[first],
                             shared=True, **line),
                 bearing_map(places, norths=both, turns=[first], **line)),
        question("reverse_reason",
                 ["Extend the north line at B downwards, to the south.",
                  "Which angle at B equals %d°? Give a reason." % value],
                 "The angle between the south line at B and BA is %d°: "
                 "alternate angles between the parallel north lines." % value,
                 [],
                 worked=bearing_map(
                     places, norths=both, turns=[first], souths=[{"at": "B"}],
                     arcs=[{"at": "B", "from": 180, "to": "A",
                            "label": "%d°" % value}], **line)),
        question("reverse", ["Use that angle to find the bearing of A from B."],
                 as_bearing(back),
                 ["Clockwise from north at B: 180° to the south line, then "
                  "%d° more." % value,
                  "180 + %d = %d°." % (value, back)],
                 worked=bearing_map(places, legs=[leg("B", "A")],
                                    norths=[north_at("B")],
                                    turns=[turn("B", "A", as_bearing(back))])),
        question("error",
                 ["A student adds 180° to %s to go back the other way and "
                  "gets %d°." % (as_bearing(back), back + 180),
                  "Explain why %d° needs adjusting and give the correct "
                  "bearing." % (back + 180)],
                 "%d° is one full turn (360°) and %d° more, so the bearing is "
                 "%s: the bearing of B from A again." % (
                     back + 180, value, as_bearing(value)),
                 ["%d − 360 = %d." % (back + 180, value)]),
    ]


def s17_reverse_practice(rng):
    if rng is None:
        values, slip = [47, 162, 218], 305
    else:
        values = [rng.randint(5, 85), rng.randint(95, 175), rng.randint(185, 355)]
        if rng.random() < 0.4:                    # a main direction sometimes
            values[rng.randrange(3)] = rng.choice(CARDINALS)
        need(len(set(values)) == 3)
        slip = rng.randint(185, 355)
        need(slip != 270 and slip not in values)
    rows = []
    for value in values:
        rows.append(question(
            "reverse", ["The bearing of B from A is %s." % as_bearing(value),
                        "Find the bearing of A from B."],
            as_bearing(model.reverse(value)),
            ["%d + 180 = %d." % (value, value + 180) if value < 180
             else "%d − 180 = %d." % (value, value - 180)]))
    rows.append(question(
        "error",
        ["The bearing of B from A is %s." % as_bearing(slip),
         "A student finds the bearing of A from B as 360 − %d = %03d°."
         % (slip, 360 - slip),
         "Explain the mistake and correct it."],
        "Going back is half a turn, not a subtraction from 360. "
        "%d − 180 = %s." % (slip, as_bearing(slip - 180)),
        ["Add 180° to a bearing under 180°; otherwise subtract 180°."]))
    return rows
# ---- Block C: direction and distance (stages 18-20) ----------------------

NORTH_ROOM = 2.1     # cm kept above a canvas start for its north line and N
EDGE = 0.6           # cm kept clear inside a canvas


def canvas(points=(), width=7.5, height=6.0, note=None, scale_bar=True,
           shared=False):
    """A drawing space of exact size in cm: start points with north lines,
    and a 1 cm bar so the printed scale can be checked."""
    fig = {"kind": "bearing_canvas", "width_cm": width, "height_cm": height,
           "points": list(points), "scale_bar": bool(scale_bar)}
    if note:
        fig["note"] = note
    if shared:
        fig["shared"] = True
    return fig


def canvas_point(name, x, y, north=True):
    """x across and y down from the canvas top-left, in cm."""
    return {"name": name, "x_cm": round(x, 3), "y_cm": round(y, 3),
            "north": north}


def start_for(length, value, width, height):
    """Where a start goes so a route of length cm on a bearing fits."""
    dx = length * math.sin(math.radians(value))
    dy = -length * math.cos(math.radians(value))       # page y runs down
    x0 = min(max(width / 2 - dx / 2, EDGE), width - EDGE)
    y0 = min(max(height / 2 - dy / 2, NORTH_ROOM), height - EDGE)
    end = (x0 + dx, y0 + dy)
    need(EDGE / 2 <= end[0] <= width - EDGE / 2)
    need(EDGE / 2 <= end[1] <= height - EDGE / 2)
    return x0, y0


def centimetres(value):
    return "%g cm" % value


def s18_following(rng):
    if rng is None:
        trips = ((4, 60), (5, 135), (3, 225), (4, 310))
    else:
        trips = tuple((rng.randint(3, 5), rng.randrange(low, high + 1, 5))
                      for _, low, high in QUADRANTS)
    rows = []
    for length, value in trips:
        x0, y0 = start_for(length, value, 7.5, 6.0)
        end = model.destination((0, 0), value, length)
        places = [place("S", 0, 0), place("F", *end)]
        rows.append(question(
            "construct",
            ["Travel %d km on a bearing of %s. Mark where you finish."
             % (length, as_bearing(value))],
            "A %d cm line from the start on a bearing of %s, ending at the "
            "finish." % (length, as_bearing(value)),
            ["Measure %s clockwise from north at the start." % as_bearing(value),
             "Draw %d cm in that direction: 1 cm for each km." % length],
            canvas([canvas_point("S", x0, y0)]),
            bearing_map(places, legs=[leg("S", "F", label=km(length))],
                        norths=[north_at("S")],
                        turns=[turn("S", "F", as_bearing(value))])))
    return rows


def s19_scale(rng):
    if rng is None:
        k, far, measured_cm = 2, 10, 3.5
        k3, real3, value3 = 4, 12, 70
        k4, real4 = 5, 20
    else:
        k = rng.choice((2, 3, 4, 5))
        far = k * rng.randint(3, 6)
        measured_cm = rng.choice((1.5, 2.5, 3.5, 4.5))
        k3 = rng.choice((2, 3, 4))
        real3 = k3 * rng.randint(3, 5)
        value3 = rng.randrange(20, 161, 5)
        k4 = rng.choice((2, 4, 5))
        real4 = k4 * rng.randint(3, 6)
        need(real4 // k4 != k4)
    length3 = real3 // k3
    x0, y0 = start_for(length3, value3, 7.0, 4.8)
    end3 = model.destination((0, 0), value3, real3)
    trip = [place("S", 0, 0), place("F", *end3)]
    return [
        question("scale",
                 ["On a map, 1 cm represents %d km. How long should a %d km "
                  "journey be on the map?" % (k, far)],
                 centimetres(far / k),
                 ["%d ÷ %d = %g." % (far, k, far / k)]),
        question("scale",
                 ["On the same map, a line measures %g cm. How far is that in "
                  "real life?" % measured_cm],
                 "%g km" % (measured_cm * k),
                 ["%g × %d = %g." % (measured_cm, k, measured_cm * k)]),
        question("construct",
                 ["On another map, 1 cm represents %d km. Draw a %d km route "
                  "on a bearing of %s." % (k3, real3, as_bearing(value3))],
                 "A %s line on a bearing of %s." % (
                     centimetres(length3), as_bearing(value3)),
                 ["Length on the map: %d ÷ %d = %d cm." % (real3, k3, length3),
                  "Measure %s clockwise from north." % as_bearing(value3)],
                 canvas([canvas_point("S", x0, y0)], 7.0, 4.8,
                        note="1 cm represents %d km" % k3),
                 bearing_map(trip, legs=[leg("S", "F", label=km(real3))],
                             norths=[north_at("S")],
                             turns=[turn("S", "F", as_bearing(value3))])),
        question("error",
                 ["A student draws a %d km journey on a map where 1 cm "
                  "represents %d km. They draw a line %d cm long."
                  % (real4, k4, k4),
                  "Explain the mistake and give the correct length."],
                 "They used the scale number as the length. Each cm is %d km, "
                 "so %d ÷ %d = %s." % (k4, real4, k4, centimetres(real4 // k4)),
                 ["Divide the real distance by the km each cm stands for."]),
    ]


def s20_locating(rng):
    if rng is None:
        ab_km, per_cm, from_a, from_b = 15, 3, 40, 330
    else:
        per_cm = rng.choice((2, 3))
        ab_km = per_cm * rng.choice((4, 5, 6))
        from_a = rng.randrange(25, 71, 5)
        from_b = rng.randrange(290, 336, 5)
    angle_a, angle_b = 90 - from_a, from_b - 270
    angle_c = 180 - angle_a - angle_b
    need(30 <= angle_c <= 120)
    ac_km = ab_km * math.sin(math.radians(angle_b)) / math.sin(math.radians(angle_c))
    width, height = 7.8, 6.5
    ax, ay = 1.0, height - 1.0
    ab_cm, ac_cm = ab_km / per_cm, ac_km / per_cm
    need(ax + ab_cm <= width - EDGE)
    need(ay - ac_cm * math.cos(math.radians(from_a)) >= 1.0)
    c = model.destination((0, 0), from_a, ac_km)
    places = [place("A", 0, 0), place("B", ab_km, 0), place("C", *c)]
    base = [leg("A", "B", "plain", km(ab_km))]
    rays = base + [leg("A", "C", "plain"), leg("B", "C", "plain")]
    both = [north_at("A"), north_at("B")]
    at_b = {"at": "B", "from": 0, "to": "C", "label": "%d°" % (360 - from_b)}
    slack = 0.2 * per_cm
    return [
        question("construct",
                 ["B is %d km due east of A. Using 1 cm to represent %d km, "
                  "draw AB." % (ab_km, per_cm)],
                 "A %s line due east of A, with B at its end." % centimetres(ab_cm),
                 ["%d ÷ %d = %g cm." % (ab_km, per_cm, ab_cm)],
                 canvas([canvas_point("A", ax, ay)], width, height,
                        note="1 cm represents %d km" % per_cm, shared=True),
                 bearing_map(places[:2], legs=base, norths=[north_at("A")])),
        question("construct",
                 ["C is on a bearing of %s from A. Draw the ray from A on this "
                  "bearing." % as_bearing(from_a)],
                 "A ray from A, %d° clockwise from north." % from_a,
                 ["Protractor centre on A, 0° along the north line."]),
        question("construct",
                 ["C is on a bearing of %s from B. Draw the ray from B and "
                  "mark C where the two rays cross." % as_bearing(from_b)],
                 "A ray from B, %d° anticlockwise from north (%s clockwise), "
                 "crossing the first ray at C." % (360 - from_b, as_bearing(from_b)),
                 ["Draw north at B first."],
                 worked=bearing_map(places, legs=rays, norths=both,
                                    turns=[turn("A", "C", as_bearing(from_a))],
                                    arcs=[at_b])),
        question("scale",
                 ["Measure AC and work out the real distance from A to C."],
                 "AC is about %.1f cm, so about %.1f km (accept %.1f to %.1f km)."
                 % (ac_cm, ac_km, ac_km - slack, ac_km + slack),
                 ["Multiply the length on the drawing by %d." % per_cm]),
    ]


# ---- Block D: journeys and interior angles (stages 21-24) ----------------

def two_legs(first, second, d1=4, d2=5):
    a = (0, 0)
    b = model.destination(a, first, d1)
    c = model.destination(b, second, d2)
    return [place("A", *a), place("B", *b), place("C", *c)]


def interior(first, second):
    """The interior angle at the turn and the working that finds it."""
    back = (first + 180) % 360
    inner = model.smaller_angle(back, second)
    steps = ["Bearing back from B to A: %s." % as_bearing(back)]
    high, low = max(back, second), min(back, second)
    if high - low > 180:
        steps.append("The two directions are either side of north: "
                     "%d + %d = %d°." % (360 - high, low, inner))
    else:
        steps.append("%d − %d = %d°." % (high, low, inner))
    return inner, steps


def interior_figure(first, second):
    inner, _ = interior(first, second)
    return bearing_map(two_legs(first, second, 4, 4),
                       legs=[leg("A", "B"), leg("B", "C")],
                       norths=[north_at("B")],
                       arcs=[{"at": "B", "from": second, "to": "A",
                              "label": "%d°" % inner}])


def turning_pair(rng, crossing=None, taken=()):
    """Two outward bearings with a clear interior angle; crossing asks
    whether the angle must (True) or must not (False) span north."""
    for _ in range(80):
        first, second = rng.randrange(0, 360, 5), rng.randrange(0, 360, 5)
        back = (first + 180) % 360
        inner = model.smaller_angle(back, second)
        crosses = abs(back - second) > 180
        if (30 <= inner <= 150 and (crossing is None or crosses == crossing)
                and (first, second) not in taken):
            return first, second
    need(False)


def s21_second_journey(rng):
    if rng is None:
        first, second = 60, 140
    else:
        first = rng.randrange(30, 81, 5)
        second = first + rng.randrange(50, 121, 5)
    back = first + 180
    inner, steps = interior(first, second)
    places = two_legs(first, second)
    legs = [leg("A", "B"), leg("B", "C")]
    return [
        question("starting_point",
                 ["A ship sails from A to B on a bearing of %s, then from B to "
                  "C on a bearing of %s." % (as_bearing(first), as_bearing(second)),
                  "Where is the second bearing measured from?"],
                 "From B: the second leg starts at B.",
                 ["Each leg's bearing starts where that leg starts."],
                 bearing_map(places, legs=legs, norths=[north_at("A")],
                             turns=[turn("A", "B", as_bearing(first))],
                             shared=True)),
        question("reverse_reason",
                 ["Draw north at B.",
                  "Explain why it is parallel to the north line at A."],
                 "North points the same way everywhere on the map, so the "
                 "north lines are parallel.", [],
                 worked=bearing_map(places, legs=legs,
                                    norths=[north_at("A"), north_at("B")],
                                    turns=[turn("A", "B", as_bearing(first)),
                                           turn("B", "C", as_bearing(second))])),
        question("reverse", ["Work out the bearing from B back to A."],
                 as_bearing(back), ["%d + 180 = %d°." % (first, back)]),
        question("interior", ["Find the interior angle ABC."],
                 "%d°" % inner, steps,
                 worked=bearing_map(places, legs=legs, norths=[north_at("B")],
                                    turns=[turn("B", "C", as_bearing(second))],
                                    arcs=[{"at": "B", "from": second, "to": "A",
                                           "label": "%d°" % inner}])),
    ]


def s22_interior_angles(rng):
    if rng is None:
        pairs = [(90, 150), (35, 110), (320, 50), (210, 345)]
    else:
        pairs = []
        for crossing in (False, False, None, True):
            pairs.append(turning_pair(rng, crossing, pairs))
    rows = []
    for index, (first, second) in enumerate(pairs):
        inner, steps = interior(first, second)
        shown = None
        if index < 2:
            # The whole journey drawn, as in stage 21; withdrawn for Q3-Q4.
            shown = bearing_map(
                two_legs(first, second, 4, 4),
                legs=[leg("A", "B"), leg("B", "C")],
                norths=[north_at("A"), north_at("B")],
                turns=[turn("A", "B", as_bearing(first)),
                       turn("B", "C", as_bearing(second))])
        rows.append(question(
            "interior",
            ["A journey goes from A to B on a bearing of %s, then from B to C "
             "on a bearing of %s." % (as_bearing(first), as_bearing(second)),
             "Find the interior angle at B."],
            "%d°" % inner, steps, shown, interior_figure(first, second)))
    return rows


TRIPLE_JOURNEYS = ((6, 8), (5, 12), (9, 12), (8, 15), (8, 6), (12, 5))


def s23_what_can_we_find(rng):
    if rng is None:
        (east, north), (d1, a1, d2, a2), same = (6, 8), (12, 60, 17, 140), 40
    else:
        east, north = rng.choice(TRIPLE_JOURNEYS)
        a1 = rng.randrange(30, 81, 5)
        a2 = a1 + rng.randrange(50, 121, 5)
        d1, d2 = rng.randint(8, 15), rng.randint(9, 20)
        need(d1 != d2)
        same = rng.randrange(20, 71, 5)
    inner, steps = interior(a1, a2)
    return [
        question("strategy",
                 ["A journey goes %d km east, then %d km north." % (east, north),
                  "Name a method for finding the direct distance. Do not work "
                  "it out."],
                 "Pythagoras: the east and north movements make a right angle.",
                 ["East and north are perpendicular."]),
        question("strategy",
                 ["A journey goes %d km on a bearing of %s, then %d km on a "
                  "bearing of %s." % (d1, as_bearing(a1), d2, as_bearing(a2)),
                  "Find the angle at the turn, then name a method for the "
                  "direct distance."],
                 "%d°. Two sides and the angle between them: the cosine rule."
                 % inner, steps),
        question("strategy",
                 ["Two lookout stations A and B are a known distance apart.",
                  "Each one measures the bearing of a boat C.",
                  "What can you find before using any trigonometry?"],
                 "The bearings back between A and B, and the angles of triangle "
                 "ABC at A and B, so the angle at C too. With a side and its "
                 "opposite angle, the sine rule finds the rest.",
                 ["Reverse bearings and parallel north lines give the angles."]),
        question("strategy",
                 ["Two boats start from different points on an east–west line.",
                  "Both sail on a bearing of %s. Can they meet at one place? "
                  "Explain." % as_bearing(same)],
                 "No. Routes on the same bearing are parallel, so they never "
                 "cross.",
                 ["Same direction, different starting points."]),
    ]


def s24_from_words(rng):
    if rng is None:
        up, across = 5, 3
        d1, a1, d2 = 8, 40, 10
        ab, fa, fb = 12, 50, 320
    else:
        up, across = rng.randint(3, 7), rng.randint(2, 6)
        need(up != across)
        a1 = rng.randrange(20, 81, 5)
        d1, d2 = rng.randint(5, 10), rng.randint(6, 12)
        need(d1 != d2)
        ab = rng.choice((8, 10, 12, 15))
        fa, fb = rng.randrange(20, 71, 5), rng.randrange(290, 341, 5)
    a2 = a1 + 90
    angle_a, angle_b = 90 - fa, fb - 270
    angle_c = 180 - angle_a - angle_b
    need(30 <= angle_c <= 120)
    sketch = canvas(width=7.5, height=4.2, note="Sketch", scale_bar=False)
    walk = [place("S", 0, 0), place("T", 0, up), place("F", across, up)]
    boat = two_legs(a1, a2, d1, d2)
    c = model.destination(
        (0, 0), fa,
        ab * math.sin(math.radians(angle_b)) / math.sin(math.radians(angle_c)))
    corner = [place("A", 0, 0), place("B", ab, 0), place("C", *c)]
    return [
        question("sketch",
                 ["A walker travels %d km north, then %d km east." % (up, across),
                  "Sketch the journey and mark the direct route back to the "
                  "start."],
                 "A right-angled path: %d km up, %d km across, and a straight "
                 "line back to the start." % (up, across),
                 ["North first, so the first line goes up the page."],
                 sketch,
                 bearing_map(walk, legs=[leg("S", "T", label=km(up)),
                                         leg("T", "F", label=km(across)),
                                         leg("F", "S", "guide")])),
        question("sketch",
                 ["A boat travels %d km on a bearing of %s, then %d km on a "
                  "bearing of %s." % (d1, as_bearing(a1), d2, as_bearing(a2)),
                  "Sketch the journey and show that the turn is a right angle."],
                 "Bearing back to the start from the turn: %s. %d − %d = 90°, so "
                 "the turn is a right angle." % (
                     as_bearing(a1 + 180), a1 + 180, a2),
                 ["Find the bearing back from the turning point first."],
                 sketch, interior_figure(a1, a2)),
        question("sketch",
                 ["B is %d km due east of A. C is on a bearing of %s from A and "
                  "%s from B." % (ab, as_bearing(fa), as_bearing(fb)),
                  "Sketch triangle ABC and find its three angles."],
                 "A = %d°, B = %d°, C = %d°." % (angle_a, angle_b, angle_c),
                 ["At A: 90 − %d = %d° (AB points due east)." % (fa, angle_a),
                  "At B: %d − 270 = %d° (BA points due west, 270°)." % (fb, angle_b),
                  "At C: 180 − %d − %d = %d°." % (angle_a, angle_b, angle_c)],
                 sketch,
                 bearing_map(corner, legs=[leg("A", "B", "plain", km(ab)),
                                           leg("A", "C", "plain"),
                                           leg("B", "C", "plain")],
                             norths=[north_at("A"), north_at("B")])),
        question("error",
                 ["A student draws both legs of a two-stage journey starting "
                  "from A.",
                  "When would that be correct, and when not?"],
                 "Correct for two separate trips that both start at A. For one "
                 "continuous journey the second leg must start where the first "
                 "one ends.",
                 ["Ask where the second leg begins."]),
    ]


# ---- Block E: review and connections (stages 25-28) ----------------------

def s25_review(rng):
    if rng is None:
        first, west, (f, s), word = 38, 28, (275, 25), "south-west"
    else:
        first = rng.randint(5, 175)
        west = rng.randint(10, 80)
        f, s = turning_pair(rng)
        word = rng.choice(("north-east", "south-east", "south-west",
                           "north-west"))
    inner, steps = interior(f, s)
    wrong = model.COMPASS[word]
    right = model.reverse(wrong)
    return [
        question("reverse",
                 ["From A, B is on a bearing of %s." % as_bearing(first),
                  "Find the bearing of A from B."],
                 as_bearing(model.reverse(first)), back_steps(first)),
        question("reflex",
                 ["Write the bearing of a route %d° west of north." % west],
                 as_bearing(360 - west),
                 ["Clockwise from north: 360 − %d = %d°." % (west, 360 - west)]),
        question("interior",
                 ["A route on a bearing of %s turns onto a bearing of %s."
                  % (as_bearing(f), as_bearing(s)),
                  "Find the interior angle at the turn."],
                 "%d°" % inner, steps, worked=interior_figure(f, s)),
        question("error",
                 ["B lies %s of A." % word,
                  "A student says the bearing of A from B is %s." % as_bearing(wrong),
                  "Explain the mistake and correct it."],
                 "%s is the bearing of B from A. A is %s of B, so the bearing "
                 "of A from B is %s." % (as_bearing(wrong), OPPOSITE[word],
                                          as_bearing(right)),
                 ["Stand at B and look towards A."]),
    ]


TRIG_TRIPLES = ((3, 4), (4, 3), (5, 12), (12, 5), (6, 8), (8, 6))


def s26_coordinates(rng):
    east, north = (3, 4) if rng is None else rng.choice(TRIG_TRIPLES)
    direct = int(math.hypot(east, north))
    theta = math.degrees(math.atan2(east, north))

    def worked(e, n):
        places = [place("S", 0, 0), place("F", e, n)]
        return bearing_map(places, steps=[step("S", "F")], legs=[leg("S", "F")],
                           norths=[north_at("S")],
                           turns=[turn("S", "F", as_bearing(
                               model.bearing_of((0, 0), (e, n))))])

    first = "tan θ = %d/%d, so θ = %.1f° from the north line." % (east, north, theta)
    return [
        question("direct_distance",
                 ["A walker goes %d km east and %d km north." % (east, north),
                  "Find the direct distance from the start."],
                 km(direct),
                 ["%d² + %d² = %d, √%d = %d km." % (
                     east, north, direct * direct, direct * direct, direct)]),
        question("trig_bearing",
                 ["Find the bearing of the walker's finish from the start."],
                 as_bearing(theta), [first, "Bearing %s." % as_bearing(theta)],
                 worked=worked(east, north)),
        question("trig_bearing",
                 ["A second walker goes %d km west and %d km north." % (east, north),
                  "Find the bearing of the finish from the start."],
                 as_bearing(360 - theta),
                 [first, "West of north, so 360 − %.1f = %.1f°." % (theta, 360 - theta)],
                 worked=worked(-east, north)),
        question("trig_bearing",
                 ["A third walker goes %d km west and %d km south." % (east, north),
                  "Find the bearing of the finish from the start."],
                 as_bearing(180 + theta),
                 [first, "Past south towards west, so 180 + %.1f = %.1f°."
                  % (theta, 180 + theta)],
                 worked=worked(-east, -north)),
    ]


def length_text(k, root):
    """k km, or k√3 km with its decimal."""
    if not root:
        return "%d km" % k
    return "%d√3 km (about %.1f km)" % (k, k * math.sqrt(3))


def s27_displacement(rng):
    if rng is None:
        d, angle = 10, 30
    else:
        d, angle = rng.choice((4, 6, 8, 10, 12, 14, 16, 20)), rng.choice((30, 60))
    half = d // 2
    east, north = (length_text(half, False), length_text(half, True)) \
        if angle == 30 else (length_text(half, True), length_text(half, False))
    other = 180 - angle
    return [
        question("components",
                 ["A boat travels %d km on a bearing of %s." % (d, as_bearing(angle)),
                  "Find how far east it has travelled."],
                 east, ["East = %d × sin %d°." % (d, angle)],
                 worked=bearing_map([place("S", 0, 0), place(
                     "F", *model.destination((0, 0), angle, d))],
                     steps=[step("S", "F")], legs=[leg("S", "F", label=km(d))])),
        question("components",
                 ["For the same journey, find how far north it has travelled."],
                 north, ["North = %d × cos %d°." % (d, angle)]),
        question("components",
                 ["Another boat travels %d km on a bearing of %s." % (
                     d, as_bearing(other)),
                  "Find how far east and how far south it has travelled."],
                 "%s east and %s south." % (east, north),
                 ["The route is %d° from south, towards east." % angle,
                  "East = %d × sin %d°, south = %d × cos %d°." % (d, angle, d, angle)]),
        question("reverse_reason",
                 ["A boat travels %d km on a bearing of %s, then %d km on a "
                  "bearing of %s." % (d, as_bearing(angle), d,
                                      as_bearing(angle + 180)),
                  "Explain why it ends up back where it started."],
                 "The second leg is the same length in the opposite direction, so "
                 "the east and north movements cancel out.",
                 ["%s is the reverse of %s." % (as_bearing(angle + 180),
                                                as_bearing(angle))]),
    ]


def s28_challenge(rng):
    if rng is None:
        d1, a1, d2, a2 = 8, 330, 13, 55
    else:
        a1 = rng.randrange(280, 351, 5)
        a2 = (a1 + rng.randrange(60, 111, 5)) % 360
        d1, d2 = rng.randint(5, 12), rng.randint(6, 15)
        need(d1 != d2)
    inner, steps = interior(a1, a2)
    b = model.destination((0, 0), a1, d1)
    c = model.destination(b, a2, d2)
    direct = model.distance((0, 0), c)
    final = model.bearing_of((0, 0), c)
    # Keep the intended principal sine-rule solution. The cosine sign
    # establishes which inverse-sine branch is geometrically valid.
    need(d1 * d1 + direct * direct > d2 * d2 + 1e-8)
    sine = d2 * math.sin(math.radians(inner)) / direct
    need(0 < sine < 1)
    alpha = math.degrees(math.asin(sine))
    need(abs(model.smaller_angle(final, a1) - alpha) < 0.01)
    places = [place("S", 0, 0), place("T", *b), place("F", *c)]
    triangle = bearing_map(places, legs=[leg("S", "T", label=km(d1)),
                                         leg("T", "F", label=km(d2)),
                                         leg("S", "F", "guide")],
                           arcs=[{"at": "T", "from": a2, "to": "S",
                                  "label": "%d°" % inner}])
    route = ("A walker travels %d km on a bearing of %s, then %d km on a bearing "
             "of %s." % (d1, as_bearing(a1), d2, as_bearing(a2)))
    return [
        question("interior",
                 [route, "Find the interior angle where the walker turns. It is "
                  "between the direction back to the start and the direction on "
                  "to the finish."],
                 "%d°" % inner,
                 [step.replace("from B to A", "from T to S") for step in steps],
                 worked=triangle),
        question("cosine_distance",
                 [route, "Find the direct distance from the start to the finish. "
                  "Give your answer to 1 decimal place."],
                 "%.1f km" % direct,
                 ["d² = %d² + %d² − 2 × %d × %d × cos %d°." % (d1, d2, d1, d2, inner),
                  "d = %.2f km." % direct]),
        question("challenge_bearing",
                 [route, "Find the bearing of the finish from the start. Give a "
                  "three-figure bearing to the nearest degree."],
                 as_bearing(final),
                 ["Let α be the angle at the start and d the unrounded direct "
                  "distance.",
                  "sin α = %d × sin %d° ÷ d." % (d2, inner),
                  "The cosine rule gives cos α = (%d² + d² − %d²) ÷ (2 × %d × d)."
                  % (d1, d2, d1),
                  "This is positive, so α is acute. Using the sine rule gives "
                  "α = %.1f°." % alpha,
                  "Turn clockwise from %s through α. Using the unrounded angle "
                  "and subtracting 360° if needed gives %s."
                  % (as_bearing(a1), as_bearing(final))]),
        question("information",
                 ["Someone knows where another walk started and the direct "
                  "distance to its finish. They do not know a bearing.",
                  "Describe all the places where the walk could finish."],
                 "Any point on a circle. Its centre is the start and its radius "
                 "is the direct distance.",
                 ["The bearing from the start is also needed to fix one point."]),
    ]
# ---- Assembly ------------------------------------------------------------

BUILDERS = (
    s01_where_going, s02_direct_route, s03_two_descriptions,
    s04_standing, s05_north_belongs, s06_which_angle,
    s07_main_directions, s08_between, s09_three_figures,
    s10_reading, s11_continuing, s12_missing_turn, s13_independent,
    s14_walking_back, s15_moving_start, s16_why_180, s17_reverse_practice,
    s18_following, s19_scale, s20_locating,
    s21_second_journey, s22_interior_angles, s23_what_can_we_find,
    s24_from_words,
    s25_review, s26_coordinates, s27_displacement, s28_challenge,
)

signature = ladder_kit.signature


def sections(seed):
    # Draw once using stage one's original random stream. The journey
    # stays fixed while its mathematical description changes.
    route = None

    def opening(builder):
        def build(rng):
            nonlocal route
            if route is None:
                route = triple(rng)
            return builder(rng, route)
        return build

    builders = tuple(opening(b) for b in BUILDERS[:3]) + BUILDERS[3:]
    yield from ladder_kit.vary(
        "bearings", builders, plan.STAGES, seed, plan.expected_form)
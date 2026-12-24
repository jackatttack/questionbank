"""Rotations v1: tracing, quarter turns, any centre, and finding the centre.

Role: generate · Part of: questionbank/transformations · Pure

All 24 stages, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/TRANSFORM_TURN.txt. The points, maps and grids are in
transform_work.py, which the other Transformations ladders share. A builder is
called with rng None for the authored Set A.

Stages 12 to 16 look at one rotation, from study(rng). It is chosen from the
seed alone, so all five stages agree.
"""

from fractions import Fraction as F
from functools import partial
from random import Random

from . import ladder_kit
from . import turn_plan as plan
from .probability_work import chosen, need, pick
from .transform_work import (
    TURNS, add, apart, arc, arrow, asker, at, circle, col, corners, crease,
    crease_equation, dot, fits, frame, grid, length, link, middle, pin, point,
    points, quarter, right_triangle, room, root, rule, segment, shape, spin,
    take, turn, walk)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)

O = point(0, 0)
LEFT, HALF, RIGHT = 1, 2, 3              # anticlockwise quarter turns
T = points((1, 1), (4, 1), (1, 3))
SMALL = points((1, 0), (3, 0), (1, 1))   # the triangle Set A uses to practise


def whole(rng, reach=5):
    return point(rng.randint(-reach, reach), rng.randint(-reach, reach))


def inside_quarter(rng, most=5):
    """A point with no zero in it, and not on a diagonal."""
    p = whole(rng, most)
    need(p[0] and p[1] and abs(p[0]) != abs(p[1]))
    return p


def prime(names):
    return [n + "′" for n in names]


def about(quarters, centre):
    return "%s about %s" % (TURNS[quarters], centre)


# ---- Worked lines and drawings ---------------------------------------

def reasons(o, p, quarters, name="A"):
    """How one point turns, by turning its vector from the centre."""
    v = take(p, o)
    after = quarter(v, quarters)
    if o == O:
        return ["From O to %s is %s." % (name, walk(v)),
                "After the turn it is %s." % walk(after)]
    return ["The vector from O to %s is %s." % (name, col(v)),
            "After the turn it is %s." % col(after),
            "Start at O %s and add it." % at(o)]


def turned_point(limit, o, p, quarters, name="A"):
    q = turn(p, o, quarters)
    return grid(limit, pins=[pin(o)], turns=[arc(o, p, quarters)],
                dots=[dot(p, name), dot(q, name + "′", "image")],
                links=[link(o, p), link(o, q)])


def turned_shape(limit, o, tri, quarters, centre="", names="ABC"):
    """A triangle and its image, with the turn shown at one corner."""
    image = spin(tri, o, quarters)
    p, q = next((a, b) for a, b in zip(tri, image) if a != b)
    return grid(limit, shapes=[shape(tri, names=names),
                               shape(image, "image", prime(names))],
                pins=[pin(o, centre)], turns=[arc(o, p, quarters)],
                links=[link(o, p), link(o, q)])


def named_once(rows):
    """Dots at one place share one label, such as B, C′."""
    found = {}
    for p, name, tone in rows:
        if p in found:
            found[p] = found[p][0] + ", " + name, found[p][1]
        else:
            found[p] = name, tone
    return [dot(p, name, tone) for p, (name, tone) in found.items()]


def both_ends(starts, ends, names):
    return named_once([(p, n, "source") for p, n in zip(starts, names)]
                      + [(p, n + "′", "image") for p, n in zip(ends, names)])


# ---- A. Circles, clocks and tracing ----------------------------------

def pin_and_string(rng):
    def make(r):
        size = r.randint(2, 5)
        a, other = r.sample([(size, 0), (-size, 0), (0, size), (0, -size)], 2)
        if size == 5:
            other = (r.choice((3, -3)), r.choice((4, -4)))
        u, v = r.choice([(u, v) for u in range(2, 6) for v in range(2, 6)
                         if size * size < u * u + v * v < 2.3 * size * size])
        return size, point(*a), point(*other), point(
            u * r.choice((1, -1)), v * r.choice((1, -1)))
    size, a, near, far = chosen(
        rng, (3, point(3, 0), point(0, -3), point(3, 3)), make)
    fig = grid(6, above=True, pins=[pin(O)], dots=[dot(a, "A")],
               segments=[segment(O, a)])
    reach = grid(6, pins=[pin(O)], dots=[dot(a, "A")],
                 segments=[segment(O, a)], circles=[circle(O, a)])
    u, v = (int(abs(k)) for k in far)
    x, y = (int(abs(k)) for k in near)
    return [
        question("string_length", "How long is the string?", str(size),
                 ["Count the squares from O to A."], fig),
        question("string_reach", "Sketch every position that the pencil can "
                 "reach.", "A circle with centre O and radius %d" % size,
                 ["The pencil is always %d from O." % size], fig, reach),
        question("string_test", "Can the pencil reach %s? Give a reason."
                 % at(near), "Yes. %s is %d from O." % (at(near), size),
                 ["%d² + %d² = %d and √%d = %d" % (
                     x, y, size * size, size * size, size)] if x and y else
                 ["It is %s from O." % walk(near)], fig),
        question("string_test", "Can the pencil reach %s? Give a reason."
                 % at(far), "No. %s is %s from O, not %d." % (
                     at(far), root(u * u + v * v), size),
                 ["%d² + %d² = %d" % (u, v, u * u + v * v)], fig)]


def clock_face(rng):
    start = pick(rng, 12, range(1, 13))
    fig = {"kind": "transform", "study": "clock", "hand": start,
           "above": True}

    def ask(text, quarters):
        end = (start - 3 * quarters - 1) % 12 + 1
        worked = {"kind": "transform", "study": "clock", "hand": start,
                  "to": end, "quarters": quarters}
        many = {1: "3 hours", 2: "6 hours", 3: "9 hours"}[abs(quarters)]
        return question("clock_turn",
                        "The hand makes %s. Which number does it point to?"
                        % text, str(end),
                        ["Count %s round from %d." % (many, start)], fig,
                        worked)
    return [ask("a quarter turn clockwise", -1),
            ask("a quarter turn anticlockwise", 1), ask("half a turn", 2),
            ask("three quarters of a turn clockwise", -3)]


def trace(rng):
    def make(r):
        tri = right_triangle(r, (2, 4), 5)
        image = fits(spin(tri, O, LEFT), 5)
        need(apart(tri, image) and O not in tri)
        # Keep the arrow clear of both triangles.
        need(all(not (p[0] in (0, -1, -2) and p[1] == 0)
                 and not (p[0] == 0 and p[1] in (1, 2)) for p in tri + image))
        return tri
    tri = chosen(rng, T, make)
    image = spin(tri, O, LEFT)
    up = arrow(O, (0, 2))
    fig = grid(6, above=True, shapes=[shape(tri, names="ABC")], pins=[pin(O)],
               arrows=[up])
    worked = turned_shape(6, O, tri, LEFT, "O")
    worked["arrows"] = [up, arrow(O, (-2, 0), "image")]
    b = tri[1]
    u, v = (int(abs(k)) for k in b)
    return [
        question("turn_arrow", "Which way does the arrow point after the "
                 "turn?", "Left",
                 ["Anticlockwise is the opposite way to a clock."], fig),
        question("trace_corner", "Mark A′, the image of A. Write its "
                 "coordinates.", at(image[0]), reasons(O, tri[0], LEFT), fig),
        question("trace_shape", "Draw the image of triangle ABC. Write the "
                 "coordinates of A′, B′ and C′.", corners(image),
                 ["Mark each corner through the tracing paper, then join "
                  "them."], fig, worked),
        question("same_radius", "Show that B and B′ are the same distance "
                 "from O.", "OB and OB′ are both %s." % length(O, b),
                 ["%d² + %d² = %d for both points." % (u, v, u * u + v * v)],
                 fig)]


# ---- B. Quarter turns and half turns ---------------------------------

def four_points(rng, authored):
    """One point on an axis and three in different corners of the grid."""
    def make(r):
        far = r.randint(2, 5) * r.choice((1, -1))
        first = point(*r.choice([(far, 0), (0, far)]))
        others = [inside_quarter(r) for _ in range(3)]
        need(len({(p[0] > 0, p[1] > 0) for p in others}) == 3)
        return [first] + others
    return chosen(rng, authored, make)


def turn_each(starts, quarters, names="ABCD"):
    fig = grid(6, above=True, pins=[pin(O)],
               dots=[dot(p, n) for p, n in zip(starts, names)])
    return [question(
        "turn_point", "Rotate %s %s. Write the coordinates of %s′."
        % (n, about(quarters, "O"), n), at(turn(p, O, quarters)),
        reasons(O, p, quarters, n), fig, turned_point(6, O, p, quarters, n))
        for p, n in zip(starts, names)], fig


def quarter_right(rng):
    return turn_each(four_points(rng, points(
        (3, 0), (3, 2), (-2, 4), (-3, -1))), RIGHT)[0]


def quarter_left(rng):
    return turn_each(four_points(rng, points(
        (0, 4), (2, 3), (-3, 2), (1, -5))), LEFT)[0]


def opposite_ends(rng):
    def make(r):
        far = r.randint(2, 5) * r.choice((1, -1))
        one, two = inside_quarter(r), inside_quarter(r)
        need(one[0] * two[0] < 0 or one[1] * two[1] < 0)
        need(two != turn(one, O, HALF))
        return [one, two, point(*r.choice([(far, 0), (0, far)]))]
    starts = chosen(rng, points((2, 1), (-3, 4), (0, -2)), make)
    rows, fig = turn_each(starts, HALF, "ABC")
    return rows + [question(
        "half_direction", "Does it matter whether you turn clockwise or "
        "anticlockwise? Give a reason.",
        "No. Both half turns finish in the same place.",
        ["180° is half of a full turn, whichever way you go."], fig)]


# ---- C. Any centre ---------------------------------------------------

def move_the_pin(rng):
    def make(r):
        o = whole(r, 2)
        need(o != O)
        a = add(o, inside_quarter(r, 4))
        fits([turn(a, o, k) for k in range(4)], 5)
        return o, a
    o, a = chosen(rng, (point(1, -1), point(4, 1)), make)
    v = take(a, o)
    fig = grid(6, above=True, pins=[pin(o)], dots=[dot(a, "A")])

    def land(quarters):
        return question(
            "turn_point", "Rotate A %s. Write the coordinates of A′."
            % about(quarters, "O"), at(turn(a, o, quarters)),
            reasons(o, a, quarters), fig, turned_point(6, o, a, quarters))
    return [
        question("centre_vector", "Write the vector from O to A.", col(v),
                 ["Go %s." % walk(v)], fig),
        question("turn_vector", "The vector from O to A turns 90° "
                 "anticlockwise. Write the new vector.", col(quarter(v, LEFT)),
                 ["%s becomes %s." % (walk(v).capitalize(),
                                      walk(quarter(v, LEFT)))], fig),
        land(LEFT), land(RIGHT)]


def different_centre(rng):
    def make(r):
        o = whole(r, 2)
        need(o != O)
        v = whole(r, 4)
        need(all(v) or r.random() < .3)
        need(max(abs(k) for k in v) >= 2)
        a = add(o, v)
        fits([turn(a, o, k) for k in range(4)], 5)
        return o, a
    o, a = chosen(rng, (point(-1, 2), point(2, 3)), make)
    fig = grid(6, above=True, pins=[pin(o)], dots=[dot(a, "A")])
    rows = [question(
        "turn_point", "Rotate A %s. Write the coordinates of A′."
        % about(k, "O"), at(turn(a, o, k)), reasons(o, a, k), fig,
        turned_point(6, o, a, k)) for k in (RIGHT, LEFT, HALF)]
    return rows + [question(
        "turn_point", "Rotate A 360° about O. Write the coordinates of A′.",
        at(a), ["A full turn brings A back to where it started."], fig)]


def anchored(rng):
    def make(r):
        tri = right_triangle(r, (2, 4), 4)
        r_corner = r.choice((0, 0, 1, 2))
        for k in (LEFT, HALF, RIGHT):
            fits(spin(tri, tri[r_corner], k), 6)
        return tri, r_corner
    tri, still = chosen(rng, (T, 0), make)
    o, name = tri[still], "ABC"[still]
    images = {k: spin(tri, o, k) for k in (LEFT, HALF, RIGHT)}
    limit = room(tri, *images.values())
    fig = grid(limit, shapes=[shape(tri, names="ABC")])
    rows = [question(
        "still_corner", "Triangle ABC is rotated about %s. Which corner does "
        "not move?" % name, name, ["%s is the centre of rotation." % name],
        fig)]
    for k in (RIGHT, LEFT, HALF):
        rows.append(question(
            "turn_shape", "Rotate triangle ABC %s." % about(k, name),
            corners(images[k]),
            ["%s stays still. Turn the two sides that meet there." % name],
            fig, turned_shape(limit, o, tri, k)))
    return rows


def outside(rng):
    def make(r):
        tri = right_triangle(r, (1, 3), 4)
        o = whole(r, 2)
        need(any(all(p[k] > o[k] for p in tri) or all(p[k] < o[k] for p in tri)
                 for k in (0, 1)))
        for k in (LEFT, HALF, RIGHT):
            fits(spin(tri, o, k), 6)
        three = r.choice((LEFT, RIGHT))
        return tri, o, three
    tri, o, three = chosen(rng, (points((0, 1), (2, 1), (0, 2)),
                                 point(-1, 0), LEFT), make)
    images = {k: spin(tri, o, k) for k in (LEFT, HALF, RIGHT)}
    limit = room(tri, *images.values())
    fig = grid(limit, shapes=[shape(tri, names="ABC")], pins=[pin(o)])
    rows = [question(
        "turn_shape", "Rotate triangle ABC %s." % about(k, "O"),
        corners(images[k]), reasons(o, tri[0], k), fig,
        turned_shape(limit, o, tri, k, "O")) for k in (LEFT, HALF, RIGHT)]
    way = {LEFT: "anticlockwise", RIGHT: "clockwise"}
    return rows + [question(
        "same_turn", "A shape turns 270° %s. Which smaller turn gives the "
        "same image?" % way[three], TURNS[4 - three],
        ["270° + 90° = 360°, a full turn."])]


def read_the_turn(rng):
    def make(r):
        o, v = whole(r, 2), inside_quarter(r, 3)
        need(o != O)
        a = add(o, v)
        w = whole(r, 3)
        need(sum(k * k for k in w) != sum(k * k for k in v) and w != O)
        order = r.sample((LEFT, RIGHT, HALF, 0), 4)
        wrong = add(o, w)
        ends = [turn(a, o, k) if k else wrong for k in order]
        fits(ends + [a], 5)
        return o, a, order, ends
    o, a, order, ends = chosen(rng, (point(1, 1), point(3, 2), (
        LEFT, RIGHT, HALF, 0), points((0, 3), (2, -1), (-1, 0), (3, 1))),
        make)
    names = "PQRS"
    fig = grid(6, above=True, pins=[pin(o)], dots=[dot(a, "A")] + [
        dot(p, n, "image") for p, n in zip(ends, names)])
    rows = []
    for k, p, n in zip(order, ends, names):
        if k:
            result = TURNS[k]
            steps = ["The vector from O to A is %s." % col(take(a, o)),
                     "The vector from O to %s is %s." % (n, col(take(p, o)))]
            worked = grid(6, pins=[pin(o)], turns=[arc(o, a, k)],
                          dots=[dot(a, "A"), dot(p, n, "image")],
                          links=[link(o, a), link(o, p)])
        else:
            result = "Impossible. OA is %s but O%s is %s." % (
                length(o, a), n, length(o, p))
            steps = ["A stays the same distance from O when it turns."]
            worked = None
        rows.append(question("shortest_turn", "Which turn about O takes A to %s?"
                             % n,
                             result, steps, fig, worked))
    return rows


# ---- D. Hide the centre ----------------------------------------------

STUDY = {                    # the plan's rotation, about (1, 1)
    "O": (1, 1), "A": (4, 1), "A′": (1, 4), "B": (2, 3), "B′": (-1, 2),
    "C": (2, 1), "C′": (1, 3), "far": (4, 4), "off": (0, 1), "low": (0, 0)}


def study(rng):
    """One rotation for stages 12 to 16.

    A fresh set turns or slides the whole picture, or runs it backwards, so
    every length and every deliberate mistake stays true.
    """
    if rng is None:
        case, back = {k: point(*p) for k, p in STUDY.items()}, False
    else:
        def make(r):
            turns, v = r.randrange(4), whole(r, 2)
            found = {k: add(turn(point(*p), O, turns), v)
                     for k, p in STUDY.items()}
            fits(found.values(), 5)
            return found, r.random() < .5
        case, back = chosen(rng, None, make)
    if back:
        for n in "ABC":
            case[n], case[n + "′"] = case[n + "′"], case[n]
    case["turn"] = RIGHT if back else LEFT
    return case


def pairs_of(case, names):
    return both_ends([case[n] for n in names],
                     [case[n + "′"] for n in names], names)


def equal_radii(case, rng):
    o, a, b = case["O"], case["A"], case["A′"]
    fig = grid(6, above=True, pins=[pin(o)], dots=pairs_of(case, "A"))
    size = length(o, a)
    worked = grid(6, pins=[pin(o)], dots=pairs_of(case, "A"),
                  links=[link(o, a), link(o, b), link(a, b)])
    return [
        question("radius_length", "How long is OA?", size,
                 ["Count the squares."], fig),
        question("radius_length", "How long is OA′?", size,
                 ["A turn does not change the distance from O."], fig),
        question("radii_triangle", "Join A to A′. What kind of triangle is "
                 "OAA′?", "Right-angled and isosceles",
                 ["OA and OA′ are equal, and the angle between them is 90°."],
                 fig, worked),
        question("radii_equal", "Suppose A had turned 60° instead. What would "
                 "still be true about OA and OA′?",
                 "They would still be the same length.",
                 ["Every turn about O keeps A on the same circle."], fig)]


def hide_the_pin(case, rng):
    spots = [case[k] for k in ("O", "far", "off", "low")]
    if rng is not None:
        rng.shuffle(spots)
    a, b = case["A"], case["A′"]
    names = "PQRS"
    fig = grid(6, above=True, dots=pairs_of(case, "A") + [
        dot(p, n, "middle") for p, n in zip(spots, names)])
    rows = []
    for p, n in zip(spots, names):
        one, two = length(p, a), length(p, b)
        rows.append(question(
            "centre_test", "Could %s be the centre? Compare its distances "
            "from A and A′." % n,
            "Yes. %sA and %sA′ are both %s." % (n, n, one) if one == two else
            "No. %sA is %s but %sA′ is %s." % (n, one, n, two),
            ["A centre is the same distance from A and A′."], fig))
    return rows


def every_pin(case, rng):
    a, b = case["A"], case["A′"]
    fig = grid(6, above=True, dots=pairs_of(case, "A"))
    worked = grid(6, dots=pairs_of(case, "A"), rules=[rule(a, b)],
                  links=[link(a, b)])
    return [
        question("crease_midpoint", "Find the midpoint of AA′.",
                 at(middle(a, b)), ["Halfway between %s and %s." % (
                     at(a), at(b))], fig),
        question("crease_line", "Draw the line through the midpoint of AA′ "
                 "that is perpendicular to AA′. Write its equation.",
                 crease_equation(a, b),
                 ["This line is the perpendicular bisector of AA′."], fig,
                 worked),
        question("many_centres", "How many different points could be the "
                 "centre?", "Infinitely many",
                 ["Any point on the perpendicular bisector of AA′ works."],
                 fig),
        question("why_crease", "Why could any point on the perpendicular "
                 "bisector of AA′ be the centre?",
                 "Each point on it is the same distance from A and A′.",
                 ["A centre must be the same distance from both."], fig)]


def second_pair(case, rng):
    a, b = case["B"], case["B′"]
    o, dots = case["O"], pairs_of(case, "AB")
    first, second = rule(case["A"], case["A′"]), rule(a, b)
    k = case["turn"]
    fig = grid(6, above=True, dots=dots)
    return [
        question("crease_line", "Draw the perpendicular bisector of AA′. "
                 "Write its equation.",
                 crease_equation(case["A"], case["A′"]),
                 ["It goes through the midpoint, %s." % at(
                     middle(case["A"], case["A′"]))], fig),
        question("crease_midpoint", "Find the midpoint of BB′.",
                 at(middle(a, b)),
                 ["Halfway between %s and %s." % (at(a), at(b))], fig),
        question("creases_meet", "Draw the perpendicular bisectors of AA′ and "
                 "BB′. Where do they meet?", at(o),
                 ["The centre is on both lines."], fig,
                 grid(6, dots=dots, rules=[first, second], links=[
                     link(case["A"], case["A′"]), link(a, b)])),
        question("name_rotation", "Describe the rotation fully.",
                 "Rotation of " + about(k, at(o)),
                 ["The centre is where the two perpendicular bisectors meet.",
                  "The angle between OA and OA′ is 90°."], fig,
                 grid(6, dots=dots, pins=[pin(o)],
                      turns=[arc(o, case["A"], k)],
                      links=[link(o, case["A"]), link(o, case["A′"])]))]


def third_corner(case, rng):
    o, k = case["O"], case["turn"]
    fig = grid(6, above=True, pins=[pin(o)], dots=pairs_of(case, "ABC"))
    rows = []
    for n in "ABC":
        p, q = case[n], case[n + "′"]
        good = turn(p, o, k) == q
        steps = ["The vector from O to %s is %s." % (n, col(take(p, o))),
                 "After the turn it is %s." % col(quarter(take(p, o), k))]
        rows.append(question(
            "corner_fits", "Does a turn of %s take %s to %s′?" % (
                about(k, "O"), n, n),
            "Yes" if good else "No. O%s is %s but O%s′ is %s." % (
                n, length(o, p), n, length(o, q)), steps, fig))
    c = case["C"]
    dots = pairs_of(case, "AB") + [dot(c, "C"),
                                   dot(turn(c, o, k), "C′", "image")]
    return rows + [question(
        "corner_repair", "The turn is %s. Where should C′ be?"
        % about(k, "O"), at(turn(c, o, k)), reasons(o, c, k, "C"), fig,
        grid(6, pins=[pin(o)], dots=dots, turns=[arc(o, c, k)],
             links=[link(o, c), link(o, turn(c, o, k))]))]


# ---- E. Find the centre ----------------------------------------------

def half_turns(cases, limit=6):
    rows = []
    for a, b in cases:
        o = middle(a, b)
        rows.append(question(
            "half_centre", "A half turn takes A to A′. Write the coordinates "
            "of the centre.", at(o),
            ["The centre is halfway between %s and %s." % (at(a), at(b))],
            grid(limit, dots=both_ends([a], [b], "A")),
            grid(limit, dots=both_ends([a], [b], "A"), pins=[pin(o)],
                 links=[link(a, b)])))
    return rows


def half_shortcut(rng):
    def make(r):
        found = []
        for k in range(3):
            a, b = whole(r), whole(r)
            whole_number = all(v.denominator == 1 for v in middle(a, b))
            need(whole_number == (k < 2))
            need(a[0] != b[0] and a[1] != b[1])
            need(sum(v * v for v in take(a, b)) >= 16)
            found.append((a, b))
        return found
    cases = chosen(rng, [points((0, 0), (6, 4)), points((-3, 2), (1, -4)),
                         points((2, 5), (3, 0))], make)
    return half_turns(cases, room(*cases)) + [question(
        "half_why", "Why is one point and its image enough to find the centre "
        "of a half turn?", "The centre is halfway between them.",
        ["After a half turn, A, O and A′ are in a straight line.",
         "OA and OA′ are the same length."])]


def between_lines(rng):
    half = F(1, 2)

    def make(r):
        found = []
        for _ in range(4):
            a = add(whole(r, 4), (half, half))
            o = add(whole(r, 2), (half, half))
            b = turn(a, o, HALF)
            fits([b], 5)
            need(a[0] != b[0] and a[1] != b[1])
            found.append((a, b))
        need(len({middle(*c) for c in found}) == 4)
        return found
    cases = chosen(rng, [
        points((3.5, 3.5), (-.5, 1.5)), points((1.5, .5), (-4.5, 2.5)),
        points((1.5, 1.5), (3.5, -2.5)), points((.5, -4.5), (-1.5, 1.5))],
        make)
    return half_turns(cases)


def useful_pair(rng):
    def make(r):
        o = whole(r, 2)
        t, s, u = r.randint(2, 3), 1, r.randint(1, 3)
        v = quarter((t, t), r.randrange(4))
        w = quarter((u, u), r.randrange(4))
        need(v[0] * w[0] + v[1] * w[1] == 0)
        k = r.choice((LEFT, RIGHT))
        if r.random() < .5:
            t, s, v = s, t, (v[0] / t, v[1] / t)
        starts = [add(o, v), add(o, (v[0] * s / t, v[1] * s / t)), add(o, w)]
        fits([p for a in starts for p in (a, turn(a, o, k))], 5)
        return o, starts, k
    o, starts, k = chosen(rng, (point(1, 0), points((3, 2), (2, 1), (2, -1)),
                                LEFT), make)
    ends = [turn(p, o, k) for p in starts]
    (a, b, c), (d, e, f) = starts, ends
    dots = both_ends(starts, ends, "ABC")
    fig = grid(6, above=True, dots=dots)
    line = crease_equation(a, d)
    return [
        question("crease_line", "Draw the perpendicular bisector of AA′. "
                 "Write its equation.", line,
                 ["The midpoint of AA′ is %s." % at(middle(a, d))], fig),
        question("same_crease", "Does BB′ give you a different line? Give a "
                 "reason.", "No. Its perpendicular bisector is also %s."
                 % line, ["The midpoint of BB′ is %s." % at(middle(b, e))],
                 fig),
        question("find_centre", "Use AA′ and CC′ to find the centre of the "
                 "rotation.", at(o),
                 ["The perpendicular bisector of CC′ is %s."
                  % crease_equation(c, f), "The two lines meet at the "
                  "centre."], fig,
                 grid(6, dots=dots, rules=[rule(a, d), rule(c, f)],
                      links=[link(a, d), link(c, f)])),
        question("name_rotation", "Describe the rotation fully.",
                 "Rotation of " + about(k, at(o)),
                 ["The centre is where two perpendicular bisectors meet.",
                  "The angle between OA and OA′ is 90°."], fig,
                 grid(6, dots=dots, pins=[pin(o)], turns=[arc(o, a, k)],
                      links=[link(o, a), link(o, d)]))]


def recover_pin(rng):
    def make(r):
        found, ways = [], [LEFT, RIGHT, r.choice((LEFT, RIGHT)), LEFT]
        r.shuffle(ways)
        for k in ways:
            o, a, b = whole(r, 2), whole(r), whole(r)
            ends = [turn(p, o, k) for p in (a, b)]
            u, v = take(a, o), take(b, o)
            need(u[0] * v[1] != u[1] * v[0])        # two different bisectors
            need(sum(x * x for x in take(a, b)) >= 4)
            need(o not in (a, b))
            fits(ends, 5)
            found.append((o, a, b, k))
        need(len({row[0] for row in found}) == 4)
        return found
    cases = chosen(rng, [
        points((1, 2), (3, 3), (2, 5)) + (LEFT,),
        points((-2, 1), (1, 0), (-1, 3)) + (LEFT,),
        points((2, -1), (1, 1), (4, 0)) + (LEFT,),
        points((-1, -2), (0, -5), (2, -1)) + (LEFT,)], make)
    rows = []
    for o, a, b, k in cases:
        c, d = turn(a, o, k), turn(b, o, k)
        parts = {"dots": both_ends((a, b), (c, d), "AB"),
                 "segments": [segment(a, b), segment(c, d, "image")]}
        rows.append(question(
            "find_centre", "A turn of %s takes AB to A′B′. Find the centre."
            % TURNS[k], at(o),
            ["Draw the perpendicular bisectors of AA′ and BB′.",
             "The centre is where they meet."], grid(6, **parts),
            grid(6, pins=[pin(o)], rules=[rule(a, c), rule(b, d)], **parts)))
    return rows


def find_angle(rng):
    def make(r):
        o = whole(r, 2)
        need(o != O)
        ways = [LEFT, RIGHT, HALF, r.choice((LEFT, RIGHT))]
        r.shuffle(ways)
        starts = []
        for k in ways:
            a = add(o, inside_quarter(r, 4))
            fits([a, turn(a, o, k)], 5)
            starts.append(a)
        need(len(set(starts)) == 4)
        return o, starts, ways
    o, starts, ways = chosen(rng, (
        point(-1, 1), points((1, 2), (2, 0), (-2, 3), (0, -2)),
        (LEFT, RIGHT, HALF, LEFT)), make)
    rows = []
    for a, k in zip(starts, ways):
        b = turn(a, o, k)
        rows.append(question(
            "shortest_turn", "Which turn about O takes A to A′? Give the "
            "shortest turn.", TURNS[k],
            ["The vector from O to A is %s." % col(take(a, o)),
             "The vector from O to A′ is %s." % col(take(b, o))],
            grid(6, pins=[pin(o)], dots=both_ends([a], [b], "A")),
            turned_point(6, o, a, k)))
    return rows


# ---- F. Practice -----------------------------------------------------

CENTRES = points((1, 2), (-2, 1), (2, -1), (-1, -2))


def four_turns(rng, tri, ways, reach):
    """A triangle with four centres and turns whose images fit the grid."""
    def make(r):
        start = right_triangle(r, (1, 3), 4)
        need(max(abs(v) for v in take(start[1], start[0])
                 + take(start[2], start[0])) >= 2)
        turns = [LEFT, RIGHT, HALF, r.choice((LEFT, RIGHT))]
        r.shuffle(turns)
        found = []
        for k in turns:
            o = whole(r, 3)
            need(o != O and o not in start)
            image = fits(spin(start, o, k), reach)
            need(apart(start, image))
            found.append((o, k))
        need(len({o for o, _ in found}) == 4)
        return start, found
    return chosen(rng, (tri, list(zip(CENTRES, ways))), make)


def practice_draw(rng):
    tri, found = four_turns(rng, SMALL, (RIGHT, LEFT, HALF, RIGHT), 6)
    images = [spin(tri, o, k) for o, k in found]
    limit = room(tri, *images)
    fig = grid(limit, shapes=[shape(tri, names="ABC")])
    return [question(
        "turn_shape", "Rotate triangle ABC %s." % about(k, at(o)),
        corners(image), ["The vector from the centre to A is %s."
                         % col(take(tri[0], o)), "After the turn it is %s."
                         % col(take(image[0], o))], fig,
        turned_shape(limit, o, tri, k)) for (o, k), image in zip(found,
                                                                images)]


def practice_before(rng):
    def make(r):
        rows, turns = [], [LEFT, RIGHT, HALF, r.choice((LEFT, RIGHT))]
        r.shuffle(turns)
        for k in turns:
            tri, o = right_triangle(r, (2, 3), 5), whole(r, 3)
            need(o != O and o not in tri)
            need(apart(tri, fits(spin(tri, o, k), 6)))
            rows.append((tri, o, k))
        need(len({o for _, o, _ in rows}) == 4)
        return rows
    rows = chosen(rng, list(zip(
        (points((-1, 1), (1, 1), (-1, 4)), points((0, 1), (2, 1), (0, 4)),
         points((1, 1), (3, 1), (1, 4)), points((2, 1), (4, 1), (2, 4))),
        CENTRES, (HALF, RIGHT, LEFT, RIGHT))), make)
    images = [spin(*row) for row in rows]
    limit = frame(*images, *(tri for tri, _, _ in rows))
    return [question(
        "before_turn", "Triangle ABC is rotated %s to give A′B′C′. Draw "
        "triangle ABC." % about(k, at(o)), corners(tri),
        ["Turn the image back: %s." % about(4 - k, at(o))],
        grid(limit, shapes=[shape(image, "image", prime("ABC"))]),
        turned_shape(limit, o, tri, k))
        for (tri, o, k), image in zip(rows, images)]


def practice_describe(rng):
    tri, found = four_turns(rng, SMALL, (LEFT, RIGHT, HALF, LEFT), 6)
    images = [spin(tri, o, k) for o, k in found]
    limit = room(tri, *images)
    rows = []
    for (o, k), image in zip(found, images):
        both = [shape(tri, title="P"), shape(image, "image", title="Q")]
        other = {LEFT: "270° clockwise", RIGHT: "270° anticlockwise"}.get(k)
        p, q = tri[1], image[1]
        rows.append(question(
            "describe_rotation", "Describe fully the single transformation "
            "that maps triangle P onto triangle Q.",
            "Rotation of " + about(k, at(o)),
            ["Q is the same way round as P but it has turned.",
             "%s about the same centre is also correct." % other if other
             else "A half turn needs no direction."],
            grid(limit, shapes=both),
            grid(limit, shapes=both, pins=[pin(o, "")], turns=[arc(o, p, k)],
                 links=[link(o, p), link(o, q)])))
    return rows


# ---- The ladder ------------------------------------------------------

LINKED = (equal_radii, hide_the_pin, every_pin, second_pair, third_corner)


def sections(seed):
    case = study(Random("transformation.turn.study.%d" % seed) if seed
                 else None)
    builders = (
        pin_and_string, clock_face, trace, quarter_right, quarter_left,
        opposite_ends, move_the_pin, different_centre, anchored, outside,
        read_the_turn, *(partial(build, case) for build in LINKED),
        half_shortcut, useful_pair, between_lines, recover_pin, find_angle,
        practice_draw, practice_before, practice_describe)
    yield from ladder_kit.vary(
        "transformation.turn", builders, plan.STAGES, seed,
        plan.expected_form, attempts=400)

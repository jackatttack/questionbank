"""Combined transformations v1: order, pairs of mirrors, and undoing.

Role: generate · Part of: questionbank/transformations · Pure

All 16 stages, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/TRANSFORM_COMBINE.txt. The points, maps and grids are in
transform_work.py, which the other Transformations ladders share. A builder is
called with rng None for the authored Set A.

A step is ("slide", vector), ("flip", line), ("spin", centre, quarters) or
("grow", centre, factor). Steps are always done in the order they are listed.
"""

from fractions import Fraction as F

from . import combine_plan as plan
from . import ladder_kit
from .probability_work import chosen, need
from .transform_work import (
    TURNS, add, apart, arrow, asker, at, col, corners, dot, equation, factor,
    flip, grid, grow, link, minus, mirror, num, pin, point, points,
    right_triangle, rule, shape, slide, spin, walk, window)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)

O = point(0, 0)
LEFT, HALF_TURN, RIGHT = 1, 2, 3         # anticlockwise quarter turns
HALF = F(1, 2)
X_AXIS, Y_AXIS = ("y", F(0)), ("x", F(0))
DIAGONALS = ("y = x", "y = −x")
WIDE = dict(wide=20, tall=14)
SAME = "No change. Every point goes back to where it started."


# ---- Steps -----------------------------------------------------------

def do(figure, step):
    kind, *how = step
    return {"slide": slide, "flip": flip, "spin": spin, "grow": grow}[kind](
        figure, *how)


def follow(p, *steps):
    """Every place a point visits, starting with p."""
    found = [p]
    for step in steps:
        found.append(do((found[-1],), step)[0])
    return found


def line_name(line):
    return {X_AXIS: "the x-axis", Y_AXIS: "the y-axis"}.get(
        line, "the line " + equation(line))


def say(step, what=""):
    """One step as an instruction: reflect triangle ABC in the x-axis."""
    kind, *how = step
    what = " " + what if what else ""
    if kind == "slide":
        return "translate%s by %s" % (what, col(how[0]))
    if kind == "flip":
        return "reflect%s in %s" % (what, line_name(how[0]))
    if kind == "spin":
        return "rotate%s %s about %s" % (what, TURNS[how[1]], at(how[0]))
    return "enlarge%s with centre %s and scale factor %s" % (
        what, at(how[0]), factor(how[1]))


def capital(text):
    return text[0].upper() + text[1:]


def both(first, second, what=""):
    return "%s, then %s." % (capital(say(first, what)), say(second,
                                                            "the image"))


def signed(rng, sizes):
    return rng.choice(list(sizes)) * rng.choice((1, -1))


def whole(rng, reach=5):
    return point(rng.randint(-reach, reach), rng.randint(-reach, reach))


# ---- Worked drawings -------------------------------------------------

def mirrors_of(*steps):
    lines = []
    for step in steps:
        if step[0] == "flip" and step[1] not in lines:
            lines.append(step[1])
    return [mirror(line) for line in lines]


def trail(box, name, path, *steps):
    """A point, where it goes next, and where it finishes."""
    tones = "source", "middle", "image"
    seen = {}
    for p, n, tone in zip(path, (name, name + "′", name + "″"), tones):
        seen[p] = (seen[p][0] + ", " + n if p in seen else n), tone
    return grid(box, mirrors=mirrors_of(*steps),
                dots=[dot(p, n, tone) for p, (n, tone) in seen.items()],
                arrows=[arrow(p, q, tone) for p, q, tone in zip(
                    path, path[1:], tones[1:]) if p != q])


def two_images(box, tri, first, second):
    """A triangle, a dashed first image, and the final image."""
    half = do(tri, first)
    return grid(box, shapes=[
        shape(half, "middle"), shape(tri, names="ABC"),
        shape(do(half, second), "image", ["A″", "B″", "C″"])],
        mirrors=mirrors_of(first, second),
        pins=[pin(step[1], "") for step in (first, second)
              if step[0] in ("spin", "grow")][:1])


def finish(name, p, first, second, fig, box, code="two_steps"):
    """Where one point finishes after two steps."""
    path = follow(p, first, second)
    return question(
        code, both(first, second, name) + " Write the coordinates of where "
        "%s finishes." % name, at(path[2]),
        ["After the first step %s is at %s." % (name, at(path[1]))], fig,
        trail(box, name, path, first, second))


# ---- A. Does the order matter? ---------------------------------------

def crossing_slide(rng, most=4):
    """A slide straight across an axis, and that axis."""
    way = rng.choice((0, 1))
    size = signed(rng, range(1, most + 1))
    return (("slide", point(*((size, 0) if way == 0 else (0, size)))),
            ("flip", Y_AXIS if way == 0 else X_AXIS))


def point_figure(name, p, *places):
    box = window([p], *places, **WIDE)
    return grid(box, above=True, dots=[dot(p, name)]), box


def in_order(rng):
    def make(r):
        move, fold = crossing_slide(r)
        p = whole(r, 4)
        need(p[0] and p[1])
        ends = follow(p, move, fold), follow(p, fold, move)
        need(len(set(ends[0])) == 3 == len(set(ends[1])))
        need(all(O not in e for e in ends))
        return p, move, fold
    p, move, fold = chosen(rng, (point(1, 2), ("slide", point(3, 0)),
                                 ("flip", Y_AXIS)), make)
    one, two = follow(p, move, fold), follow(p, fold, move)
    fig, box = point_figure("P", p, one, two)
    return [
        question("first_step", "%s. Write the coordinates of the image."
                 % capital(say(move, "P")), at(one[1]),
                 ["Go %s from %s." % (walk(move[1]), at(p))], fig),
        finish("P", p, move, fold, fig, box),
        finish("P", p, fold, move, fig, box),
        question("order_matters", "P is translated by %s and reflected in %s. "
                 "Does the order matter? Give a reason." % (
                     col(move[1]), line_name(fold[1])),
                 "Yes. One order finishes at %s and the other at %s." % (
                     at(one[2]), at(two[2])),
                 ["Translate first to finish at %s." % at(one[2]),
                  "Reflect first to finish at %s." % at(two[2])], fig)]


def harmless(rng):
    def make(r):
        across, fold = crossing_slide(r, 3)
        v = signed(r, (2, 3, 4))
        move = "slide", point(0, v) if fold[1] == Y_AXIS else point(v, 0)
        p = whole(r, 4)
        need(p[0] and p[1])
        ends = follow(p, move, fold), follow(p, fold, move)
        need(all(O not in e and len(set(e)) == 3 for e in ends))
        return p, move, fold, across
    p, move, fold, across = chosen(rng, (
        point(1, 2), ("slide", point(0, 3)), ("flip", Y_AXIS),
        ("slide", point(1, 0))), make)
    one, two = follow(p, move, fold), follow(p, fold, move)
    a, b = follow(p, across, fold)[2], follow(p, fold, across)[2]
    fig, box = point_figure("P", p, one, two, [a, b])
    slid, folded = ("y", "x") if fold[1] == Y_AXIS else ("x", "y")
    return [
        finish("P", p, move, fold, fig, box),
        finish("P", p, fold, move, fig, box),
        question("why_same", "Translating by %s and reflecting in %s give the "
                 "same result in either order. Why?" % (
                     col(move[1]), line_name(fold[1])),
                 "The translation only changes the %s-coordinate and the "
                 "reflection only changes the %s-coordinate." % (slid, folded),
                 ["Neither step affects what the other one does."], fig),
        question("slide_changes", "The translation is changed to %s. P is "
                 "still reflected in %s. Does the order matter now? Give a "
                 "reason." % (col(across[1]), line_name(fold[1])),
                 "Yes. The two orders finish at %s and %s." % (at(a), at(b)),
                 ["Translate first to finish at %s." % at(a),
                  "Reflect first to finish at %s." % at(b)], fig)]


def two_slides(rng):
    def make(r):
        def v():
            return point(signed(r, range(1, 6)), signed(r, range(1, 6)))
        pairs = [(v(), v()) for _ in range(2)]
        need(all(add(a, b) != O and 0 not in add(a, b) for a, b in pairs))
        twice, back = v(), v()
        return pairs + [(twice, twice), (back, minus(back))]
    pairs = chosen(rng, [points((3, 1), (2, 4)), points((-2, 3), (5, -4)),
                         points((2, -4), (2, -4)), points((3, -1), (-3, 1))],
                   make)
    rows = []
    for i, (a, b) in enumerate(pairs):
        total = add(a, b)
        box = window([a, total])
        text = ("A shape is translated by %s twice." % col(a) if a == b else
                "A shape is translated by %s, then by %s." % (col(a), col(b)))
        result = col(total)
        if total == O:
            result += ". The shape goes back to where it started."
        arrows = [arrow(O, a), arrow(a, total)]
        if total != O:
            arrows.append(arrow(O, total, "image"))
        else:
            arrows = arrows[:1]
        rows.append(question(
            "add_vectors", text + " Write one vector that has the same effect.",
            result, ["%s + %s = %s and %s + %s = %s" % (
                num(a[0]), plain_plus(b[0]), num(total[0]),
                num(a[1]), plain_plus(b[1]), num(total[1]))], None,
            grid(box, arrows=arrows)))
    return rows


def plain_plus(value):
    return num(value) if value >= 0 else "(%s)" % num(value)


# ---- B. Two reflections ----------------------------------------------

def gap_vector(first, second):
    """Reflecting in two parallel lines moves twice the gap between them."""
    move = 2 * (second[1] - first[1])
    return point(move, 0) if first[0] == "x" else point(0, move)


def one_for_two(first, second):
    """The single transformation for two mirrors, and why."""
    if first == second:
        return SAME, ["The second reflection undoes the first."]
    if isinstance(first, tuple) and isinstance(second, tuple):
        if first[0] == second[0]:
            v = gap_vector(first, second)
            return "Translation by " + col(v), [
                "The second line is %s from the first." % walk((v[0] / 2,
                                                                v[1] / 2)),
                "Every point moves twice that far."]
        o = point(*((first[1], second[1]) if first[0] == "x" else
                    (second[1], first[1])))
        return "Rotation of 180° about " + at(o), [
            "The two lines cross at right angles at %s." % at(o),
            "Every point goes to the opposite side of that point."]
    test = point(2, 1)
    end = flip(flip((test,), first), second)[0]
    k = LEFT if end == spin((test,), O, LEFT)[0] else RIGHT
    return "Rotation of %s about (0, 0)" % TURNS[k], [
        "The two lines cross at (0, 0), at an angle of 45°.",
        "The turn is twice that angle."]


def ask_pair(first, second, fig, worked=None, code="mirror_pair"):
    result, steps = one_for_two(first, second)
    if first == second:
        text = "A shape is reflected in %s twice." % line_name(first)
    else:
        text = "A shape is reflected in %s, then in %s." % (
            line_name(first), line_name(second))
    return question(code, text + " Describe fully the single transformation "
                    "that has the same effect." if first != second else
                    text + " What is the overall effect?", result, steps, fig,
                    worked)


def trace_mirrors(rng, authored, make_lines):
    """Two points through two mirrors, then the single transformation."""
    def make(r):
        first, second = make_lines(r)
        a, b = whole(r, 4), whole(r, 4)
        f, s = ("flip", first), ("flip", second)
        need(len(set(follow(a, f, s))) == 3 and a != b)
        need(O not in (a, b))
        need(len({a, b, follow(a, f, s)[2], follow(b, f, s)[2]}) == 4)
        window(follow(a, f, s), follow(b, f, s), **WIDE)
        return first, second, a, b
    first, second, a, b = chosen(rng, authored, make)
    f, s = ("flip", first), ("flip", second)
    box = window(follow(a, f, s), follow(b, f, s), **WIDE)
    lines = [m for m in mirrors_of(f, s)]
    fig = grid(box, above=True, dots=[dot(a, "A"), dot(b, "B")],
               mirrors=lines)
    rows = []
    for n, p in (("A", a), ("B", b)):
        path = follow(p, f, s)
        rows.append(question(
            "two_mirrors", "Reflect %s in %s, then reflect the image in %s. "
            "Write the coordinates after each reflection." % (
                n, line_name(first), line_name(second)),
            "%s then %s" % (at(path[1]), at(path[2])),
            ["Reflect %s to get %s." % (at(path[0]), at(path[1])),
             "Reflect %s to get %s." % (at(path[1]), at(path[2]))], fig,
            trail(box, n, path, f, s)))
    return rows + [ask_pair(first, second, fig),
                   ask_pair(second, first, fig, code="mirrors_swapped")]


def parallel(rng):
    def lines(r):
        axis, h = r.choice("xy"), r.randint(-3, 3)
        k = h + signed(r, (2, 3, 4))
        need(abs(k) <= 5 and h and k)
        return (axis, F(h)), (axis, F(k))
    return trace_mirrors(rng, (("x", F(1)), ("x", F(4)), point(0, 2),
                               point(3, 1)), lines)


def gaps(rng):
    def make(r):
        found = []
        for axis, way in zip(r.sample("xxyy", 3), (1, -1, r.choice((1, -1)))):
            h = r.randint(-4, 4)
            k = h + way * r.randint(1, 4)
            need(abs(k) <= 4)
            found.append(((axis, F(h)), (axis, F(k))))
        same = r.choice("xy"), F(signed(r, (1, 2, 3)))
        need(len({row[0][0] for row in found}) == 2)
        return found + [(same, same)]
    pairs = chosen(rng, [(("y", F(0)), ("y", F(2))), (("y", F(3)),
                                                     ("y", F(1))),
                         (("x", F(-2)), ("x", F(1))), (("x", F(2)),
                                                       ("x", F(2)))], make)
    rows = []
    for first, second in pairs:
        f, s = ("flip", first), ("flip", second)
        blank = grid(5, mirrors=mirrors_of(f, s))
        # A test point one square before the first line keeps the key small.
        p = point(first[1] - 1, 2) if first[0] == "x" else point(
            2, first[1] - 1)
        path = follow(p, f, s)
        box = window(path, tall=18, wide=18)
        rows.append(ask_pair(first, second, blank, trail(box, "A", path, f,
                                                         s)))
    return rows


def crossing(rng):
    def lines(r):
        found = [("x", F(r.randint(-3, 3))), ("y", F(r.randint(-3, 3)))]
        need(found[0][1] and found[1][1])
        r.shuffle(found)
        return found
    return trace_mirrors(rng, (("x", F(1)), ("y", F(2)), point(4, 3),
                               O), lines)


def diagonal_pair(rng):
    def lines(r):
        found = [r.choice((X_AXIS, Y_AXIS)), r.choice(DIAGONALS)]
        if r.random() < .3:
            found.reverse()
        return found
    return trace_mirrors(rng, (X_AXIS, "y = x", point(2, 1), point(1, 0)),
                         lines)


# ---- C. Turns and enlargements ---------------------------------------

def turns_together(rng):
    def make(r):
        o = whole(r, 4)
        need(o != O)
        way = r.choice((1, -1))
        other = r.choice((1, -1))
        return o, [(way, way), (2, other), (3 * way, -way), r.choice(
            (way, -way))]
    o, turns = chosen(rng, (point(2, -1), [(1, 1), (2, -1), (3, -1), -1]),
                      make)

    def text(quarters):
        size = "%d°" % (90 * abs(quarters))
        return size if abs(quarters) == 2 else "%s %s" % (
            size, "anticlockwise" if quarters > 0 else "clockwise")
    rows = []
    for a, b in turns[:3]:
        net = (a + b) % 4
        words = ("A shape turns %s about %s twice."
                 % (text(a), at(o)) if a == b else
                 "A shape turns %s about %s, then %s about the same point."
                 % (text(a), at(o), text(b)))
        steps = (["Both turns go the same way: 90° + 90° = 180°."] if a == b
                 else ["180° has the same effect either way round.",
                       "180° − 90° = 90°, the opposite way to the second "
                       "turn."] if abs(a) == 2 else
                 ["The turns go opposite ways: 270° − 90° = 180°."])
        rows.append(question(
            "add_turns", words + " Describe fully the single transformation "
            "that has the same effect.", "Rotation of %s about %s" % (
                TURNS[net], at(o)), steps))
    return rows + [question(
        "add_turns", "A shape turns %s about %s four times. What is the "
        "overall effect?" % (text(turns[3]), at(o)), SAME,
        ["4 × 90° = 360°, a full turn."])]


def factors_together(rng):
    def make(r):
        o, a = whole(r, 3), F(r.choice((2, 3, 4, 5)))
        first = a, F(r.choice([n for n in (2, 3, 4) if n != a]))
        big = F(r.choice((3, 5, 6)))
        second = big, r.choice((HALF, F(1, 3)))
        third = F(-r.choice((2, 3, 4))), F(r.choice((2, 3, 5)))
        need(second[0] * second[1] != 1)
        k = F(-r.choice((2, 3, 4)))
        return o, [first, second, third, (k, 1 / k)]
    o, pairs = chosen(rng, (point(1, 1), [
        (F(2), F(3)), (F(3), HALF), (F(-2), F(3)), (F(-2), -HALF)]), make)
    rows = []
    for a, b in pairs:
        total = a * b
        result = factor(total)
        if total == 1:
            result = "1. Every point goes back to where it started."
        rows.append(question(
            "multiply_factors", "A shape is enlarged with centre %s and scale "
            "factor %s. The image is enlarged with the same centre and scale "
            "factor %s. What single scale factor has the same effect?" % (
                at(o), factor(a), factor(b)), result,
            ["%s × %s = %s" % (factor(a), factor(b) if b > 0 else "(%s)"
                               % factor(b), factor(total))]))
    return rows


# ---- D. Undo, compare and find a missing step ------------------------

def undo_order(rng):
    def make(r):
        v = point(signed(r, (1, 2, 3)), signed(r, (1, 2, 3)))
        k, p, q = F(r.choice((2, 2, 3))), whole(r, 3), whole(r, 4)
        need(O not in (p, q, add(p, v), add(q, v)) and p != q)
        window([p, q], follow(p, ("slide", v), ("grow", O, k)),
               follow(q, ("slide", v), ("grow", O, k)), **WIDE)
        need(follow(q, ("slide", v), ("grow", O, k))[2] != p)
        return v, k, p, q
    v, k, p, q = chosen(rng, (point(2, -1), F(2), point(1, 3), point(4, 5)),
                        make)
    move, size = ("slide", v), ("grow", O, k)
    there = follow(p, move, size)
    far = follow(q, move, size)
    box = window(there, far, **WIDE)
    fig = grid(box, above=True, dots=[dot(p, "P"), dot(far[2], "Q″",
                                                       "image")])
    given = "A shape is translated by %s, then enlarged with centre (0, 0) " \
        "and scale factor %s." % (col(v), factor(k))
    back = ("grow", O, 1 / k), ("slide", minus(v))
    return [
        question("two_steps", [given, "Find the final coordinates of P."], at(there[2]),
                 ["After the translation P is at %s." % at(there[1])], fig,
                 trail(box, "P", there, move, size)),
        question("undo_first", [given, "Which transformation would you "
                                "undo first? Describe fully how to undo it."], "The enlargement. Use centre (0, 0) and scale factor "
                 "%s." % factor(1 / k),
                 ["Undo the last step first."], fig),
        question("undo_point", [given, "Q finishes at %s. Where did Q "
                                "start?" % at(far[2])], at(q),
                 ["Undo the enlargement first. Q goes back to %s." % at(
                     far[1]),
                  "Then undo the translation. Go %s to reach %s." % (
                      walk(minus(v)), at(q))], fig,
                 trail(box, "Q", far, move, size)),
        question("undo_both", [given, "Describe fully the two transformations "
                               "that take the image back to the original "
                               "shape. Give them in order."],
                 "%s, then %s." % (capital(say(back[0])), say(back[1])),
                 ["Undo the last step first."], fig)]


def what_is_kept(rng):
    def make(r):
        area, around = r.choice(((6, 12), (30, 30), (24, 24), (60, 40),
                                 (54, 36)))
        return area, around, r.choice((2, 3, 4)), r.choice(
            ("clockwise", "anticlockwise"))
    area, around, k, way = chosen(rng, (6, 12, 2, "clockwise"), make)
    given = "Triangle ABC is reflected in a line. Its image is then " \
        "enlarged with scale factor −%d." % k
    other = {"clockwise": "Anticlockwise", "anticlockwise": "Clockwise"}[way]
    return [
        question("combined_area", [given, "Triangle ABC has an area of %d cm². "
                                   "Find the area of the final image." % area],
                 "%d cm²" % (area * k * k),
                 ["The reflection does not change the area. The enlargement "
                  "multiplies it by %d × %d." % (k, k),
                  "%d × %d × %d = %d" % (area, k, k, area * k * k)]),
        question("combined_perimeter", [given, "Triangle ABC has a perimeter of "
                                        "%d cm. Find the perimeter of the "
                                        "final image."
                                        % around], "%d cm" % (around * k),
                 ["Each side becomes %d times as long, so the perimeter does "
                  "too." % k, "%d × %d = %d" % (around, k, around * k)]),
        question("combined_angles", [given, "Do any of the angles change? "
                                     "Explain."],
                 "No. A reflection and an enlargement both keep every angle.",
                 ["The final image is similar to triangle ABC."]),
        question("combined_order", [given, "A, B and C go %s round the "
                                    "triangle. Which way do the matching "
                                    "corners go round the final image?" % way],
                 other, ["The reflection reverses the order.",
                         "The negative scale factor also gives a half turn. That "
                         "keeps the order."])]


def one_enough(rng):
    def make(r):
        fold = r.choice((X_AXIS, Y_AXIS))
        size, level = signed(r, (2, 3, 4)), signed(r, (1, 2, 3))
        a, b = r.sample(range(-3, 4), 2)
        across = fold == X_AXIS
        v = point(size, 0) if across else point(0, size)
        pair = [point(k, level) if across else point(level, k) for k in (a,
                                                                         b)]
        move = "slide", v
        ends = [follow(p, ("flip", fold), move)[2] for p in pair]
        need(len(set(pair + ends)) == 4)
        window(pair, ends, **WIDE)
        return fold, v, pair[0], pair[1]
    fold, v, a, b = chosen(rng, (X_AXIS, point(3, 0), point(0, 1),
                                 point(2, 1)), make)
    flips, move = ("flip", fold), ("slide", v)
    ends = [follow(p, flips, move) for p in (a, b)]
    box = window(*ends, **WIDE)
    fig = grid(box, above=True, dots=[dot(a, "A"), dot(b, "B")])
    given = "Every point is reflected in %s, then translated by %s. " % (
        line_name(fold), col(v))
    sides = ("above", "down", "below", "up") if fold == X_AXIS else (
        "to the right of", "left", "to the left of", "right")
    return [
        finish("A", a, flips, move, fig, box),
        finish("B", b, flips, move, fig, box),
        question("one_reflection", given + "A finishes at A″ and B finishes "
                 "at B″. Could one reflection take A to A″ and B to B″? Give "
                 "a reason.", "No. The perpendicular bisectors of AA″ and BB″ "
                 "are different lines.",
                 ["A finishes at %s and B at %s." % (at(ends[0][2]),
                                                    at(ends[1][2])),
                  "The two bisectors are parallel, so no mirror line fits "
                  "both."], fig,
                 grid(box, dots=[dot(a, "A"), dot(b, "B"),
                                 dot(ends[0][2], "A″", "image"),
                                 dot(ends[1][2], "B″", "image")],
                      links=[link(p[0], p[2]) for p in ends],
                      rules=[rule(p[0], p[2]) for p in ends])),
        question("one_translation", given + "Could one translation do the "
                 "same to every point? Give a reason.",
                 "No. Points %s %s move %s but points %s it move %s." % (
                     sides[0], line_name(fold), sides[1], sides[2], sides[3]),
                 ["A translation moves every point the same way."], fig)]


def hidden_slide(rng):
    def make(r):
        tri = right_triangle(r, (1, 3), 4)
        k = r.choice((LEFT, RIGHT))
        v = point(signed(r, (2, 3, 4)), signed(r, (1, 2, 3, 4)))
        half = spin(tri, O, k)
        end = slide(half, v)
        need(O not in tri and not set(tri) & set(end))
        need(not set(half) & set(end) and not set(half) & set(tri))
        need(apart(tri, end))
        window(tri, half, end, **WIDE)
        return tri, k, v
    tri, k, v = chosen(rng, (points((1, 1), (3, 1), (1, 2)), LEFT,
                             point(3, 2)), make)
    half = spin(tri, O, k)
    end = slide(half, v)
    box = window(tri, half, end, **WIDE)
    shapes = [shape(tri, names="ABC"), shape(end, "image", "PQR")]
    fig = grid(box, above=True, shapes=shapes)
    given = "The rotation is %s about (0, 0). " % TURNS[k]
    return [
        question("rotated_image", given + "Draw the image of triangle ABC "
                 "after the rotation only. Write its coordinates.",
                 corners(half), ["From (0, 0) to A is %s. After the turn it is "
                                 "%s." % (walk(tri[0]), walk(half[0]))], fig,
                 grid(box, shapes=[shape(half, "middle",
                                         ["A′", "B′", "C′"])] + shapes,
                      pins=[pin(O, "")])),
        question("missing_vector", given + "Which vector completes the "
                 "journey to triangle PQR?", col(v),
                 ["After the rotation A is at %s." % at(half[0]),
                  "From there to P is %s." % walk(v)], fig),
        question("check_corner", given + "Use corner C to check your vector.",
                 "%s + %s = %s, which is R." % (at(half[2]), col(v),
                                                at(end[2])),
                 ["After the rotation C is at %s." % at(half[2])], fig),
        question("still_congruent", "Is triangle PQR congruent to triangle "
                 "ABC? Give a reason.", "Yes. A rotation and a translation "
                 "both keep every length.",
                 ["Congruent shapes are the same size and shape."], fig)]


def lost_mirror(rng):
    def make(r):
        found = []
        for axis in r.sample("xxyy", 3):
            h, gap = r.randint(-3, 3), signed(r, (1, 2, 3, 4))
            need(abs(h + gap) <= 4)
            found.append(((axis, F(h)), F(gap)))
        need(len({row[0][0] for row in found}) == 2)
        need(len({row[0] for row in found}) == 3)
        return found, (r.choice("xy"), F(signed(r, (1, 2, 3)))), signed(
            r, (4, 6, 8))
    found, bad, size = chosen(rng, (
        [(("x", F(0)), F(4)), (("y", F(2)), F(-3)), (("x", F(-1)), F(-2))],
        ("x", F(1)), 4), make)

    def ask(first, v, result, steps, worked=None):
        return question(
            "missing_mirror", ["First mirror line: %s. Translation: %s." % (
                                   equation(first), col(v)),
                               plan.SECOND_MIRROR], result, steps,
            grid(5, mirrors=[mirror(first)]), worked)
    rows = []
    for first, gap in found:
        second = first[0], first[1] + gap
        v = gap_vector(first, second)
        rows.append(ask(first, v, equation(second),
                        ["The translation is twice the gap between the lines.",
                         "The second line is %s from the first." % walk(
                             (v[0] / 2, v[1] / 2))],
                        grid(5, mirrors=[mirror(first), mirror(second)])))
    v = point(0, size) if bad[0] == "x" else point(size, 0)
    ways = ("left or right" if bad[0] == "x" else "up or down")
    return rows + [ask(bad, v, "Impossible. Reflecting in lines parallel to %s"
                       " only moves points %s." % (equation(bad), ways),
                       ["The translation must cross the lines at right "
                        "angles."])]


# ---- E. Practice -----------------------------------------------------

def practice_draw(rng):
    def make(r):
        tri = right_triangle(r, (2, 3), 3)
        k = r.choice((LEFT, RIGHT))
        v = point(signed(r, (1, 2, 3)), signed(r, (1, 2, 3)))
        line = r.choice("xy"), F(signed(r, (1, 2)))
        turn, move = ("spin", O, k), ("slide", v)
        rows = [(turn, move), (move, turn),
                (("flip", r.choice(DIAGONALS)), ("grow", O, F(-2))),
                (("grow", O, F(2)), ("flip", line))]
        ends = [do(do(tri, a), b) for a, b in rows]
        need(O not in tri and set(ends[0]) != set(ends[1]))
        window(tri, *ends)
        for a, b in rows:
            window(tri, do(tri, a), do(do(tri, a), b), wide=16, tall=16)
        return tri, rows
    turn, move = ("spin", O, LEFT), ("slide", point(1, 2))
    tri, rows = chosen(rng, (points((1, 0), (3, 0), (1, 2)), [
        (turn, move), (move, turn),
        (("flip", "y = x"), ("grow", O, F(-2))),
        (("grow", O, F(2)), ("flip", ("x", F(1))))]), make, tries=2000)
    ends = [do(do(tri, a), b) for a, b in rows]
    box = window(tri, *ends)
    fig = grid(box, shapes=[shape(tri, names="ABC")])
    return [question(
        "draw_two", both(a, b, "triangle ABC"), corners(end),
        ["After the first step: %s." % corners(do(tri, a))], fig,
        two_images(window(tri, do(tri, a), end, wide=16, tall=16), tri, a, b))
        for (a, b), end in zip(rows, ends)]


TEST = points((1, 1), (3, 1), (1, 2))    # the shape the answer key tries


def practice_single(rng):
    def make(r):
        axis, h = r.choice("xy"), r.randint(-3, 3)
        gap = signed(r, (1, 2, 3))
        need(abs(h + gap) <= 4)
        lines = [("x", F(signed(r, (1, 2)))), ("y", F(signed(r, (1, 2))))]
        r.shuffle(lines)
        o = point(r.randint(-1, 2), r.randint(-1, 2))
        k = F(signed(r, (2, 3)))
        need(o != O)
        rows = [("mirrors", (axis, F(h)), (axis, F(h + gap))),
                ("mirrors", *lines), ("sizes", o, k),
                ("mixed", r.choice((LEFT, RIGHT)), r.choice(DIAGONALS))]
        r.shuffle(rows)
        return rows
    rows = chosen(rng, [
        ("mirrors", ("x", F(-1)), ("x", F(3))),
        ("mirrors", ("y", F(2)), ("x", F(-1))),
        ("sizes", point(1, 0), F(-3)), ("mixed", LEFT, "y = x")], make)
    found = []
    for kind, a, b in rows:
        if kind == "mirrors":
            first, second = ("flip", a), ("flip", b)
            result, steps = one_for_two(a, b)
        elif kind == "sizes":
            first, second = ("grow", a, b), ("grow", a, -1 / b)
            result = "Rotation of 180° about " + at(a)
            steps = ["%s × %s = −1" % (factor(b), factor(-1 / b) if b < 0
                                       else "(%s)" % factor(-1 / b)),
                     "An enlargement with centre %s and scale factor −1 is "
                     "also correct." % at(a)]
        else:
            first, second = ("spin", O, a), ("flip", b)
            line = X_AXIS if do(do((point(1, 0),), first), second)[0] == (
                1, 0) else Y_AXIS
            result = "Reflection in " + line_name(line)
            steps = ["Every point on %s finishes where it started."
                     % line_name(line)]
        path = TEST, do(TEST, first), do(do(TEST, first), second)
        found.append(question(
            "single_transformation", both(first, second, "a shape")
            + " Describe fully the single transformation that has the same "
            "effect.", result, steps, grid(5),
            two_images(window(*path, wide=18, tall=18), TEST, first, second)))
    return found


# ---- The ladder ------------------------------------------------------

BUILDERS = (
    in_order, harmless, two_slides, parallel, gaps, crossing, diagonal_pair,
    turns_together, factors_together, undo_order, what_is_kept, one_enough,
    hidden_slide, lost_mirror, practice_draw, practice_single,
)


def sections(seed):
    yield from ladder_kit.vary(
        "transformation.combine", BUILDERS, plan.STAGES, seed,
        plan.expected_form, attempts=400)

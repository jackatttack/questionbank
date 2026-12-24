"""Translations and reflections v1: journeys, slides, folds and mirrors.

Role: generate · Part of: questionbank/transformations · Pure

All 24 stages, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/TRANSFORM_MOVES.txt. The points, maps and grids are in
transform_work.py, which the other Transformations ladders share. A builder is
called with rng None for the authored Set A.
"""

from fractions import Fraction as F

from . import ladder_kit
from . import moves_plan as plan
from .probability_work import chosen, need
from .transform_work import (
    add, apart, arrow, asker, at, col, corners, dot, equation, fits, flip,
    grid, link, middle, minus, mirror, on_line, point, points, reflect,
    right_triangle, room, root, shape, slide, take, walk)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)

T = points((1, 1), (4, 1), (1, 3))       # the triangle most of Set A uses
DASH = ("A′", "B′", "C′")
DIAGONALS = ("y = x", "y = −x")


def whole(rng, reach=5):
    return point(rng.randint(-reach, reach), rng.randint(-reach, reach))


def step(rng, most=5):
    """A vector with no zero in it."""
    ways = [n for n in range(-most, most + 1) if n]
    return point(rng.choice(ways), rng.choice(ways))


def level(rng, reach=3):
    """A mirror line across or up the page."""
    return rng.choice("xy"), F(rng.randint(-reach, reach))


# ---- Worked drawings -------------------------------------------------

def slid(limit, start, end, names=None, **more):
    """A shape, its image, and one arrow for each corner."""
    return grid(limit, shapes=[
        shape(start, names=names),
        shape(end, "image", [n + "′" for n in names] if names else None)],
        arrows=[arrow(p, q, "image") for p, q in zip(start, end)], **more)


def folded(limit, start, line, names="ABC", **more):
    """A shape, its mirror image, and the lines that join matching corners."""
    end = flip(start, line)
    return grid(limit, shapes=[
        shape(start, names=names),
        shape(end, "image", [n + "′" for n in names])],
        mirrors=[mirror(line)],
        links=[link(p, q) for p, q in zip(start, end) if p != q], **more)


def matched(limit, starts, line, names):
    """Points, their images in a mirror, and the lines that join them."""
    ends = [reflect(p, line) for p in starts]
    dots = [dot(p, n if p != q else n + ", " + n + "′")
            for p, q, n in zip(starts, ends, names)]
    dots += [dot(q, n + "′", "image")
             for p, q, n in zip(starts, ends, names) if p != q]
    return grid(limit, dots=dots, mirrors=[mirror(line)],
                links=[link(p, q) for p, q in zip(starts, ends) if p != q])


# ---- A. Journeys on a grid -------------------------------------------

def read_the_grid(rng):
    def make(r):
        a, b = whole(r), whole(r)
        c = point(b[0], r.randint(-5, 5))
        b = point(b[0], a[1])
        need(abs(a[0] - b[0]) >= 2 and abs(b[1] - c[1]) >= 2)
        return a, b, c
    a, b, c = chosen(rng, points((-3, 2), (2, 2), (2, -1)), make)
    fig = grid(6, above=True, dots=[dot(p, n) for p, n in zip((a, b, c),
                                                              "ABC")])
    left = a[0] < b[0]
    drop = c[1] - b[1]
    return [
        question("read_point",
                 "Which point is furthest to the %s?" % (
                     "left" if left else "right"), "A",
                 ["A is at x = %s." % at(a)[1:].split(",")[0]], fig),
        question("read_height", "Which two points are at the same height?",
                 "A and B",
                 ["Both have y = %s." % at(a).split(", ")[1][:-1]], fig),
        question("read_gap",
                 "How many squares %s is it from B to C?" % (
                     "up" if drop > 0 else "down"), str(abs(drop)),
                 ["Count the squares between the points, not the lines."],
                 fig),
        question("walk",
                 "Describe the journey from A to C. Say how far left or right "
                 "it is, then how far up or down.", walk(take(c, a)),
                 ["Go across first, then up or down."], fig,
                 worked=grid(6, dots=[dot(p, n) for p, n in zip(
                     (a, b, c), "ABC")], arrows=[
                         arrow(a, (c[0], a[1]), "image"),
                         arrow((c[0], a[1]), c, "image")]))]


def journeys(rng):
    def make(r):
        p = step(r, 3)
        one, two = point(r.choice((-4, -3, 3, 4)), 0), point(
            0, r.choice((-4, -3, -2, 2, 3, 4)))
        both = step(r, 4)
        ends = [add(p, v) for v in (one, two, both)]
        fits(ends, 5)
        need(point(0, 0) not in ends and minus(p) != both)
        return p, (one, two, both)
    p, moves = chosen(rng, (point(-2, 1), points((4, 0), (0, -3), (-1, 3))),
                      make)
    fig = grid(6, above=True, dots=[dot(p, "P")])
    return [question("move_point",
                     "Go %s from P. Write the coordinates of where you land."
                     % walk(v), at(add(p, v)),
                     ["Start at %s." % at(p)], fig) for v in moves] + [
        question("find_move", "Which journey takes P to the origin, (0, 0)?",
                 walk(minus(p)), ["P is %s from the origin." % walk(p)], fig,
                 worked=grid(6, dots=[dot(p, "P")] + [
                     dot(add(p, v), "", "image") for v in moves], arrows=[
                         arrow(p, (0, p[1]), "image"),
                         arrow((0, p[1]), (0, 0), "image")]))]


def two_numbers(rng):
    def make(r):
        p, v = step(r, 3), step(r, 4)
        fits([add(p, v), add(p, minus(v))], 5)
        return p, v
    p, v = chosen(rng, points((1, 2), (3, -2)), make)
    end, other = add(p, v), add(p, minus(v))
    fig = grid(6, above=True, dots=[dot(p, "P")])
    return [
        question("vector_words", "Describe the move %s in words." % col(v),
                 walk(v), ["The top number is across and the bottom number is "
                           "up."], fig),
        question("vector_draw",
                 "Draw an arrow for %s, starting at P. Write the coordinates "
                 "of its tip." % col(v), at(end),
                 ["From P go %s." % walk(v)], fig,
                 worked=grid(6, dots=[dot(p, "P")],
                             arrows=[arrow(p, end, "image")])),
        question("vector_apply", "Where does %s take P?" % col(minus(v)),
                 at(other), ["From P go %s." % walk(minus(v))], fig),
        question("vector_back",
                 "Which vector takes you from %s back to P?" % at(end),
                 col(minus(v)),
                 ["Go the opposite way: %s." % walk(minus(v))], fig)]


def zero_matters(rng):
    up, across, p, drop = chosen(rng, (5, -4, point(3, -1), -5), lambda r: (
        r.choice((2, 3, 4, 5, 6, 7)), r.choice((-7, -6, -5, -4, -3, -2)),
        whole(r), r.choice((-6, -5, -4, 4, 5, 6))))
    q = add(p, (0, drop))
    return [
        question("write_vector", "%d up" % up, col((0, up)),
                 ["There is no move across, so the top number is 0."]),
        question("write_vector", "%d left" % -across, col((across, 0)),
                 ["There is no move up or down, so the bottom number is 0."]),
        question("write_vector", "No movement", col((0, 0)),
                 ["Both numbers are 0."]),
        question("vector_between", "From %s to %s" % (at(p), at(q)),
                 col((0, drop)),
                 ["The x-coordinate stays the same.",
                  "Go %s." % walk((0, drop))])]


def crossing(rng):
    def make(r):
        a = point(-r.randint(1, 5), r.randint(1, 5))
        b = point(r.randint(1, 5), a[1])
        c = point(r.randint(1, 5), r.randint(1, 5))
        d = point(-r.randint(1, 5), -r.randint(1, 5))
        e = point(-r.randint(1, 5), -r.randint(1, 5))
        f = point(r.randint(1, 5), r.randint(1, 5))
        need(take(c, d) != take(f, e))
        return (a, b), (c, d), (e, f)
    pairs = chosen(rng, (points((-1, 2), (2, 2)), points((3, 1), (-1, -2)),
                         points((-2, -4), (1, 3))), make)

    def drawn(a, b, arrows=()):
        return grid(6, dots=[dot(a, "A"), dot(b, "B")], arrows=arrows)

    def steps(a, b):
        v = take(b, a)
        lines = []
        if v[0]:
            lines.append("Across, from x = %s to x = %s: %s" % (
                at(a)[1:].split(",")[0], at(b)[1:].split(",")[0],
                walk((v[0], 0))))
        if v[1]:
            lines.append("Up or down, from y = %s to y = %s: %s" % (
                at(a).split(", ")[1][:-1], at(b).split(", ")[1][:-1],
                walk((0, v[1]))))
        return lines
    rows = [question("vector_between",
                     "Write the vector from A to B.", col(take(b, a)),
                     steps(a, b), drawn(a, b),
                     worked=drawn(a, b, [arrow(a, b, "image")]))
            for a, b in pairs]
    a, b = pairs[2]
    rows.append(question(
        "vector_back",
        "This is the last journey again. Write the vector from B back to A.",
        col(take(a, b)), ["Both numbers change sign."], drawn(a, b)))
    return rows


# ---- B. Translate a shape --------------------------------------------

def one_arrow_each(rng):
    def make(r):
        tri = right_triangle(r, (2, 4), 4)
        v = take(tri[2], tri[1])
        fits(slide(tri, v), 5)
        return tri
    tri = chosen(rng, T, make)
    v = take(tri[2], tri[1])
    image = slide(tri, v)
    limit = room(tri, image)
    fig = grid(limit, above=True, shapes=[shape(tri, names="ABC")])
    return [question("translate_corner",
                     "Translate %s by %s. Mark %s′ and write its coordinates."
                     % (n, col(v), n), at(q),
                     ["From %s go %s." % (at(p), walk(v))], fig)
            for n, p, q in zip("ABC", tri, image)] + [
        question("translate_why",
                 "Triangle ABC is translated by %s. Explain why B′ lands on C."
                 % col(v), "The vector from B to C is %s." % col(v),
                 ["From B go %s to reach C." % walk(v)], fig,
                 worked=slid(limit, tri, image, "ABC"))]


def slide_whole(rng):
    def make(r):
        tri = right_triangle(r, (2, 4), 4)
        v = [step(r, 4), point(r.choice((-5, -4, -3, 3, 4, 5)), 0),
             point(0, r.choice((-5, -4, -3, 3, 4, 5))), step(r, 4)]
        for w in v:
            fits(slide(tri, w), 6)
        need(v[0] != v[3])
        return tri, v
    tri, vectors = chosen(rng, (T, points((2, 1), (-5, 0), (0, -3),
                                          (-2, -2))), make)
    images = [slide(tri, v) for v in vectors]
    limit = room(tri, *images)
    fig = grid(limit, shapes=[shape(tri, names="ABC")])
    return [question("translate_shape", "Translate triangle ABC by %s."
                     % col(v), corners(image),
                     ["Move every corner %s." % walk(v)], fig,
                     worked=slid(limit, tri, image, "ABC"))
            for v, image in zip(vectors, images)]


def every_corner(rng):
    def make(r):
        tri = tuple(whole(r, 4) for _ in range(3))
        (ax, ay), (bx, by), (cx, cy) = tri
        double = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)
        need(4 <= abs(double) <= 14)
        v = step(r, 5)
        slip = r.choice((point(0, 1), point(0, -1), point(1, 0), point(-1, 0)))
        fits(slide(tri, v), 5)
        # Close together, the two triangles are hard to tell apart.
        need(abs(v[0]) + abs(v[1]) >= 5)
        need(add(tri[2], add(v, slip)) not in slide(tri, v))
        return tri, v, slip
    tri, v, slip = chosen(rng, (points((0, 0), (3, 0), (1, 2)), point(2, 3),
                                point(0, -1)), make)
    true = slide(tri, v)
    shown = true[:2] + (add(true[2], slip),)
    limit = room(tri, true, shown)
    fig = grid(limit, above=True, shapes=[
        shape(tri, names="ABC"), shape(shown, "image", DASH)])
    wrong = take(shown[2], tri[2])
    return [
        question("corner_vector", "Write the vector from A to A′.", col(v),
                 ["Go %s." % walk(v)], fig),
        question("corner_vector", "Write the vector from B to B′.", col(v),
                 ["Go %s." % walk(v)], fig),
        question("translation_test",
                 "Is triangle A′B′C′ a translation of triangle ABC? Explain.",
                 "No. The vector from C to C′ is %s." % col(wrong),
                 ["Every corner must make the same move.",
                  "A and B move by %s." % col(v)], fig),
        question("translation_repair",
                 "A′ and B′ are correct. Where should C′ be?", at(true[2]),
                 ["%s, then go %s" % (at(tri[2]), walk(v))], fig,
                 worked=slid(limit, tri, true, "ABC"))]


def name_the_slide(rng):
    pairs = (points((1, 1), (-3, 4)), points((-1, 2), (5, -4)),
             points((3, 3), (0, -4)), points((-5, -2), (4, -4)))
    tri = points((0, 0), (2, 0), (0, 1))

    def make(r):
        rows = []
        for n in range(4):
            start = right_triangle(r, (1, 3), 5)
            v = step(r, 6) if n != 2 else r.choice((
                point(0, r.choice((-6, -5, 5, 4))),
                point(r.choice((-6, -5, 5, 4)), 0)))
            need(abs(v[0]) > 3 or abs(v[1]) > 3)
            fits(slide(start, v), 6)
            rows.append((start, v))
        need(len({v for _, v in rows}) == 4)
        return rows
    rows = chosen(rng, [(slide(tri, a), v) for a, v in pairs], make)
    limit = room(*[s for s, _ in rows], *[slide(s, v) for s, v in rows])
    found = []
    for start, v in rows:
        fig = grid(limit, shapes=[shape(start, title="P"),
                                  shape(slide(start, v), "image", title="Q")])
        found.append(question(
            "name_translation",
            "Describe fully the translation that maps triangle P onto "
            "triangle Q.", "Translation by " + col(v),
            ["Choose one corner of P and find the matching corner of Q.",
             "Go %s." % walk(v)], fig,
            worked=grid(limit, shapes=fig["shapes"],
                        arrows=[arrow(start[0], add(start[0], v), "image")])))
    return found


def recover(rng):
    def make(r):
        image = right_triangle(r, (2, 4), 5)
        v = step(r, 5)
        fits(slide(image, minus(v)), 5)
        need(abs(v[0]) + abs(v[1]) >= 5)
        return image, v
    image, v = chosen(rng, (points((1, -1), (3, -1), (2, 2)), point(4, -2)),
                      make)
    start = slide(image, minus(v))
    limit = room(image, start)
    fig = grid(limit, above=True, shapes=[shape(image, "image", DASH)])
    was = "The translation was %s. " % col(v)
    return [
        question("undo_vector", was + "Which vector undoes it?",
                 col(minus(v)), ["Go the opposite way both times."], fig),
        question("original_corner", was + "Find the coordinates of A.",
                 at(start[0]), ["From A′ %s go %s." % (
                     at(image[0]), walk(minus(v)))], fig),
        question("original_shape",
                 was + "Draw triangle ABC and write its coordinates.",
                 corners(start), ["Move every corner of the image %s."
                                  % walk(minus(v))], fig,
                 worked=slid(limit, start, image, "ABC")),
        question("original_check",
                 was + "Check your answer for C by translating it. Where does "
                 "it land?", "%s, which is C′" % at(image[2]),
                 ["From %s go %s." % (at(start[2]), walk(v))], fig)]


# ---- C. Fold and reflect ---------------------------------------------

def spread(found, least=2):
    """Points far enough apart for their names to be read."""
    for i, p in enumerate(found):
        for q in found[i + 1:]:
            need(p == q or abs(p[0] - q[0]) + abs(p[1] - q[1]) >= least)
    return found


def fold(rng):
    def make(r):
        line = r.choice((("x", F(0)), ("y", F(0))))
        p, q = step(r, 4), step(r, 4)
        c = r.choice((-5, -4, -3, 3, 4, 5))
        c = point(0, c) if line[0] == "x" else point(c, 0)
        spread([p, q, c, reflect(p, line), reflect(q, line)])
        return line, (p, q, c)
    line, three = chosen(rng, (("x", F(0)), points((2, 1), (-3, 2), (0, 4))),
                         make)
    fig = grid(6, above=True, mirrors=[mirror(line)],
               dots=[dot(p, n) for p, n in zip(three, "ABC")])

    def ask(n, p):
        return question("reflect_point",
                        "Reflect %s in the fold line, %s. Write the "
                        "coordinates of %s′." % (n, equation(line), n),
                        at(reflect(p, line)), distance(p, line, n), fig)
    return [ask(n, p) for n, p in zip("ABC", three)] + [
        question("on_mirror", "Explain why C does not move.",
                 "C is on the fold line.",
                 ["Its distance from the line is 0."], fig,
                 worked=matched(6, three, line, "ABC"))]


def distance(p, line, name):
    """How far a point is from a level mirror, and where that leads."""
    axis, h = line
    gap = p[0] - h if axis == "x" else p[1] - h
    if not gap:
        return ["%s is on the mirror line, so it stays where it is." % name]
    way = {("x", True): "left", ("x", False): "right", ("y", True): "down",
           ("y", False): "up"}[axis, gap > 0]
    many = walk((abs(gap), 0)).split()[0]
    return ["%s is %s from the line." % (name, "1 square" if abs(gap) == 1
                                         else many + " squares"),
            "Go %s %s to the line and %s more past it." % (many, way, many)]


def same_distance(rng):
    def make(r):
        axis, h = r.choice("xy"), F(r.choice((-2, -1, 1, 2)))
        line = axis, h
        three = [whole(r, 4) for _ in range(3)]
        ends = [reflect(p, line) for p in three]
        need(not any(on_line(p, line) for p in three))
        fits(ends, 6)
        spread(three + ends)
        w = step(r, 5)
        need(abs(w[0 if axis == "x" else 1]) > 1 and w not in three)
        return line, three, w
    line, three, w = chosen(
        rng, (("y", F(1)), points((2, 3), (-1, 0), (-3, -2)), point(4, 2)),
        make)
    limit = room(three, [reflect(p, line) for p in three])
    fig = grid(limit, above=True, mirrors=[mirror(line)],
               dots=[dot(p, n) for p, n in zip(three, "ABC")])
    zero = line[0], F(0)
    return [question("reflect_point",
                     "Reflect %s in the line %s. Write the coordinates of %s′."
                     % (n, equation(line), n), at(reflect(p, line)),
                     distance(p, line, n), fig,
                     worked=matched(limit, three, line, "ABC")
                     if n == "C" else None)
            for n, p in zip("ABC", three)] + [
        question("wrong_mirror",
                 "A student was asked to reflect %s in the line %s. The "
                 "student wrote %s. Which mirror line did the student use?"
                 % (at(w), equation(line), at(reflect(w, zero))),
                 "%s, the %s-axis" % (equation(zero),
                                      "y" if line[0] == "x" else "x"),
                 ["The halfway point is %s." % at(middle(w, reflect(w, zero))),
                  "The correct answer is %s." % at(reflect(w, line))], fig)]


AXES = {"x": ("y", F(0)), "y": ("x", F(0))}      # axis name -> its equation


def which_axis(rng):
    def make(r):
        p, q = step(r, 5), step(r, 5)
        s = r.choice((point(0, r.choice((-5, -4, 4, 5))),
                      point(r.choice((-5, -4, 4, 5)), 0)))
        need(abs(p[0]) != abs(p[1]))
        spread([p, q, s], 3)
        return p, q, s
    p, q, s = chosen(rng, points((3, -2), (-1, -4), (0, -5)), make)
    fig = grid(6, above=True, dots=[dot(p, "P"), dot(q, "Q"), dot(s, "R")])
    last = "x" if s[0] == 0 else "y"

    def ask(name, where, axis):
        line = AXES[axis]
        return question("reflect_point",
                        "Reflect %s in the %s-axis. Write the coordinates of "
                        "the image." % (name, axis), at(reflect(where, line)),
                        ["The %s-axis goes %s the page." % (
                            axis, "across" if axis == "x" else "up"),
                         "The %s-coordinate changes sign." % (
                             "y" if axis == "x" else "x")], fig)
    return [ask("P", p, "x"), ask("P", p, "y"), ask("Q", q, "y"),
            ask("R", s, last)]


def away_from_zero(rng):
    def make(r):
        p = step(r, 4)
        one = ("x", F(r.randint(-3, 3))), ("x", F(r.randint(-4, 4)))
        two = ("y", F(r.randint(-3, 3)))
        lines = one + (two, ("y", p[1]))
        ends = [reflect(p, m) for m in lines[:3]]
        fits(ends, 6)
        need(p not in ends and len(set(ends)) == 3)
        need((one[0][1] > p[0]) != (one[1][1] > p[0]))
        need(all(m[1] for m in lines[:3]))
        return p, lines
    p, lines = chosen(rng, (point(-2, 3), (("x", F(1)), ("x", F(-3)),
                                           ("y", F(-1)), ("y", F(3)))), make)
    ends = [reflect(p, m) for m in lines]
    limit = room([p], ends)
    fig = grid(limit, above=True, dots=[dot(p, "P")])
    return [question("reflect_point",
                     "Reflect P in the line %s. Write the coordinates of the "
                     "image." % equation(line), at(end),
                     distance(p, line, "P"), fig,
                     worked=matched(limit, [p], line, "P") if n in (0, 2)
                     else None)
            for n, (line, end) in enumerate(zip(lines, ends))]


def shape_across(rng):
    def make(r):
        tri = right_triangle(r, (2, 4), 5)
        lines = [("x", F(0)), ("y", F(r.randint(-3, 3))),
                 ("x", F(r.randint(-3, 3)))]
        need(lines[2][1] and lines[1][1])
        low, high = sorted((tri[0][1], tri[2][1]))
        need(low < lines[1][1] < high or high - low > 2)
        for line in lines:
            image = fits(flip(tri, line), 6)
            need(set(image) != set(tri))
        return tri, lines
    tri, lines = chosen(rng, (T, [("x", F(0)), ("y", F(2)), ("x", F(2))]),
                        make)
    images = [flip(tri, line) for line in lines]
    limit = room(tri, *images)
    # B is the only corner on the line through it that goes up the page.
    last = "x", tri[1][0]

    def drawn(line):
        return grid(limit, shapes=[shape(tri, names="ABC")],
                    mirrors=[mirror(line)])
    return [question("reflect_shape", "Reflect triangle ABC in the line %s."
                     % equation(line), corners(image),
                     ["Each corner and its image are the same distance from "
                      "the mirror line."], drawn(line),
                     worked=folded(limit, tri, line))
            for line, image in zip(lines, images)] + [
        question("fixed_corner",
                 "Triangle ABC is reflected in the line %s. Which corner does "
                 "not move?" % equation(last), "B",
                 ["B is on the mirror line."], drawn(last))]


# ---- D. Diagonal mirrors ---------------------------------------------

def swap_steps(p, line):
    if line == "y = x":
        return ["In y = x, the two coordinates swap places."]
    return ["In y = −x, the two coordinates swap places and both change sign."]


def diagonal(rng):
    def make(r):
        p, q = step(r, 5), step(r, 5)
        n = r.choice((-5, -4, -3, 3, 4, 5))
        c = point(n, n)
        ends = [reflect(v, "y = x") for v in (p, q)]
        need(p[0] != p[1] and q[0] != q[1] and p[0] * p[1] > 0 > q[0] * q[1])
        spread([p, q, c] + ends, 3)
        return p, q, c
    three = chosen(rng, points((3, 1), (-2, 3), (-3, -3)), make)
    fig = grid(6, above=True, mirrors=[mirror("y = x")],
               dots=[dot(p, n) for p, n in zip(three, "ABC")])
    a = three[0]
    return [question("reflect_point",
                     "Reflect %s in the line y = x. Write the coordinates of "
                     "%s′." % (n, n), at(reflect(p, "y = x")),
                     ["%s is on the mirror line." % n] if n == "C" else
                     ["Cross the line at right angles, along the diagonals of "
                      "the squares."], fig,
                     worked=matched(6, three, "y = x", "ABC") if n == "C"
                     else None)
            for n, p in zip("ABC", three)] + [
        question("swap_coordinates",
                 "A point is reflected in the line y = x. What happens to its "
                 "coordinates?", "They swap places.",
                 ["For example, %s goes to %s." % (at(a), at(reflect(
                     a, "y = x")))], fig)]


def other_diagonal(rng):
    line = "y = −x"

    def make(r):
        a = r.choice((point(r.choice((-5, -4, -2, 2, 3, 4, 5)), 0),
                      point(0, r.choice((-5, -4, -2, 2, 3, 4, 5)))))
        b, d = step(r, 5), step(r, 5)
        n = r.choice((-4, -3, -2, 2, 3, 4))
        c = point(n, -n)
        need(b[0] * b[1] > 0 and d[0] * d[1] > 0 and b[0] != b[1]
             and d[0] != d[1] and b[0] * d[0] < 0)
        four = [a, b, c, d]
        spread(four + [reflect(p, line) for p in (a, b, d)])
        need(reflect(b, line) != d)
        return four
    four = chosen(rng, points((2, 0), (3, 1), (-2, 2), (-4, -1)), make)
    fig = grid(6, above=True, mirrors=[mirror(line)],
               dots=[dot(p, n) for p, n in zip(four, "ABCD")])
    return [question("reflect_point",
                     "Reflect %s in the line y = −x. Write the coordinates of "
                     "%s′." % (n, n), at(reflect(p, line)),
                     ["%s is on the mirror line." % n] if on_line(p, line)
                     else swap_steps(p, line), fig,
                     worked=matched(6, four, line, "ABCD") if n == "D"
                     else None)
            for n, p in zip("ABCD", four)]


def diagonal_images(rng):
    def make(r):
        tri = right_triangle(r, (2, 4), 5)
        line = r.choice("xy"), F(r.choice((-2, -1, 1, 2)))
        for m in DIAGONALS + (line,):
            need(set(fits(flip(tri, m), 6)) != set(tri))
        return tri, line
    tri, line = chosen(rng, (points((0, 1), (2, 1), (2, 4)), ("x", F(1))),
                       make)
    lines = DIAGONALS + (line,)
    images = [flip(tri, m) for m in lines]
    limit = room(tri, *images)
    fig = grid(limit, shapes=[shape(tri, names="ABC")])
    return [question("reflect_shape", "Reflect triangle ABC in the line %s."
                     % equation(m), corners(image),
                     swap_steps(None, m) if isinstance(m, str) else
                     ["Each corner and its image are the same distance from "
                      "the mirror line."], fig,
                     worked=folded(limit, tri, m))
            for m, image in zip(lines, images)] + [
        question("order_reversed",
                 "Triangle ABC is reflected in %s, then drawn again and "
                 "reflected in %s. Go round each triangle in the order A, B, "
                 "C. Which images go round the opposite way to triangle ABC?"
                 % lines[:2], "Both of them",
                 ["Every reflection reverses the order round a shape."])]


# ---- E. Find the mirror ----------------------------------------------

def find_mirror(rng):
    def make(r):
        found = []
        for line in (("x", F(r.randint(-6, 6), 2)),
                     ("y", F(r.randint(-6, 6), 2)), "y = x", "y = −x"):
            p = whole(r, 5)
            q = reflect(p, line)
            fits([q], 5)
            need(abs(p[0] - q[0]) + abs(p[1] - q[1]) >= 3)
            found.append((p, line))
        return found
    rows = chosen(rng, [
        (point(1, 2), ("x", F(3))), (point(-2, -5), ("y", F(-2))),
        (point(-1, 3), "y = x"), (point(1, 2), "y = −x")], make)
    result = []
    for p, line in rows:
        q = reflect(p, line)
        limit = 6
        result.append(question(
            "find_mirror",
            "P %s was reflected to P′ %s. Draw the mirror line and write its "
            "equation." % (at(p), at(q)), equation(line),
            ["The halfway point is %s." % at(middle(p, q)),
             "The mirror line goes through it at right angles to PP′."],
            grid(limit, dots=[dot(p, "P"), dot(q, "P′", "image")]),
            worked=grid(limit, dots=[dot(p, "P"), dot(q, "P′", "image")],
                        mirrors=[mirror(line)], links=[link(p, q)])))
    return result


def halfway(rng):
    def make(r):
        line = r.choice("xy"), F(r.randint(-2, 2))
        a, b = whole(r, 5), whole(r, 5)
        ends = [reflect(a, line), reflect(b, line)]
        fits(ends, 5)
        along = 1 if line[0] == "x" else 0
        need(abs(a[along] - b[along]) >= 2 and not on_line(a, line)
             and not on_line(b, line))
        gaps = [abs(p[1 - along] - line[1]) for p in (a, b)]
        need(gaps[0] != gaps[1])
        far = r.randint(-5, 5)
        fixed = point(line[1], far) if along else point(far, line[1])
        spread([a, b, *ends, fixed])
        return line, a, b, fixed
    line, a, b, fixed = chosen(
        rng, (("x", F(2)), point(0, 1), point(1, 4), point(2, -1)), make)
    dots = []
    for n, p in (("A", a), ("B", b)):
        dots += [dot(p, n), dot(reflect(p, line), n + "′", "image")]
    fig = grid(6, above=True, dots=dots)

    def half(n, p):
        q = reflect(p, line)
        return question("mirror_midpoint",
                        "Find the midpoint of %s%s′." % (n, n),
                        at(middle(p, q)), ["Halfway between %s and %s" % (
                            at(p), at(q))], fig)
    return [half("A", a), half("B", b),
            question("find_mirror",
                     "Draw the mirror line and write its equation.",
                     equation(line),
                     ["It goes through both midpoints.",
                      "It crosses AA′ and BB′ at right angles."], fig,
                     worked=grid(6, dots=dots, mirrors=[mirror(line)], links=[
                         link(p, reflect(p, line)) for p in (a, b)])),
            question("on_mirror",
                     "Where does the point %s go in the same reflection?"
                     % at(fixed), at(fixed),
                     ["It is on the mirror line, so it does not move."], fig)]


def one_mirror(rng):
    def make(r):
        line = r.choice("xy"), F(r.randint(-1, 1))
        side = 0 if line[0] == "x" else 1
        a, b, c = (whole(r, 5) for _ in range(3))
        need(len({p[side] > line[1] for p in (a, b, c)}) == 1
             and not any(on_line(p, line) for p in (a, b, c)))
        double = ((b[0] - a[0]) * (c[1] - a[1])
                  - (c[0] - a[0]) * (b[1] - a[1]))
        need(4 <= abs(double) <= 16)
        true = flip((a, b, c), line)
        slip = [0, 0]
        slip[side] = r.choice((1, -1))
        shown = add(true[2], slip)
        fits([*true, shown], 5)
        need(not on_line(shown, line) and (shown[side] > line[1])
             == (true[2][side] > line[1]))
        need(shown not in true[:2])
        ac, moved = (sum(v * v for v in take(p, q)) for p, q in (
            (c, a), (shown, true[0])))
        need(ac != moved)
        return line, (a, b, c), shown
    line, tri, shown = chosen(
        rng, (("x", F(0)), points((1, 0), (1, 3), (3, 1)), point(-2, 1)), make)
    true = flip(tri, line)
    image = true[:2] + (shown,)
    limit = room(tri, true, image)
    fig = grid(limit, above=True, shapes=[
        shape(tri, names="ABC"), shape(image, "image", DASH)])
    first, second = (root(int(sum(v * v for v in take(p, q))))
                     for p, q in ((tri[2], tri[0]), (shown, true[0])))
    return [
        question("find_mirror",
                 "Use A and A′, then B and B′. Which mirror line fits both "
                 "pairs?", equation(line),
                 ["It is halfway between each pair."], fig),
        question("mirror_test",
                 "A and B are reflected in %s. Is C′ also the reflection of C "
                 "in this line? If not, where should C′ be?" % equation(line),
                 "No. C′ should be at %s." % at(true[2]),
                 distance(tri[2], line, "C"), fig,
                 worked=folded(limit, tri, line)),
        question("mirror_only",
                 "Could a different mirror line fit all three pairs? Explain.",
                 "No. Only %s takes A to A′." % equation(line),
                 ["A point and its image have only one mirror line between "
                  "them."], fig),
        question("length_test",
                 "Compare the lengths of AC and A′C′. What do they tell you?",
                 "AC is %s and A′C′ is %s, so this is not a reflection."
                 % (first, second),
                 ["A reflection never changes a length."], fig)]


# ---- F. What stays the same, and practice ----------------------------

def what_stays(rng):
    a, b, c = chosen(rng, (3, 4, 5), lambda r: r.choice((
        (3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15),
        (12, 16, 20), (7, 24, 25), (10, 24, 26))))
    given = ("A right-angled triangle has sides of %d cm, %d cm and %d cm. "
             % (a, b, c))
    return [
        question("same_perimeter",
                 given + "It is translated. What is the perimeter of the "
                 "image?", "%d cm" % (a + b + c),
                 ["%d + %d + %d = %d" % (a, b, c, a + b + c),
                  "A translation does not change any length."]),
        question("same_area",
                 given + "It is reflected. What is the area of the image?",
                 "%d cm²" % (a * b // 2),
                 ["%d × %d ÷ 2 = %d" % (a, b, a * b // 2),
                  "A reflection does not change any length or angle."]),
        question("which_reverses",
                 "The corners A, B and C go clockwise round a triangle. After "
                 "one transformation, A′, B′ and C′ go anticlockwise. Was it a "
                 "translation or a reflection?", "A reflection",
                 ["A translation never turns a shape over."]),
        question("one_translation",
                 "A triangle has three different side lengths. Can one "
                 "translation take it to its mirror image? Explain.",
                 "No. The mirror image is turned over.",
                 ["Its corners go round the opposite way."])]


def practice_draw(rng):
    def make(r):
        tri = right_triangle(r, (2, 4), 4)
        v, w = step(r, 4), step(r, 4)
        line = r.choice("xy"), F(r.choice((-2, -1, 1, 2)))
        slant = r.choice(DIAGONALS)
        for image in (slide(tri, v), flip(tri, line), flip(tri, slant),
                      slide(tri, minus(w))):
            need(set(fits(image, 6)) != set(tri))
        need(v != minus(w))
        return tri, v, line, slant, w
    tri, v, line, slant, w = chosen(
        rng, (points((-2, 0), (1, 0), (-2, 2)), point(3, -2), ("y", F(-1)),
              "y = x", point(-1, 2)), make)
    images = (slide(tri, v), flip(tri, line), flip(tri, slant),
              slide(tri, minus(w)))
    limit = room(tri, *images)
    fig = grid(limit, shapes=[shape(tri, names="ABC")])
    return [
        question("translate_shape", "Translate triangle ABC by %s." % col(v),
                 corners(images[0]), ["Move every corner %s." % walk(v)], fig,
                 worked=slid(limit, tri, images[0], "ABC")),
        question("reflect_shape", "Reflect triangle ABC in the line %s."
                 % equation(line), corners(images[1]),
                 ["Each corner and its image are the same distance from the "
                  "mirror line."], fig,
                 worked=folded(limit, tri, line)),
        question("reflect_shape", "Reflect triangle ABC in the line %s."
                 % slant, corners(images[2]), swap_steps(None, slant), fig,
                 worked=folded(limit, tri, slant)),
        question("original_shape",
                 "Triangle ABC is the image of T after a translation by %s. "
                 "Draw T." % col(w), corners(images[3]),
                 ["Undo the translation: move every corner %s."
                  % walk(minus(w))], fig,
                 worked=grid(limit, shapes=[
                     shape(tri, names="ABC"),
                     shape(images[3], "image", title="T")]))]


def practice_describe(rng):
    def make(r):
        tri = right_triangle(r, (2, 4), 4)
        rows = [("slide", step(r, 5)), ("flip", ("x", F(r.randint(-2, 2)))),
                ("flip", r.choice(DIAGONALS)),
                ("flip", ("y", F(r.randint(-2, 2))))]
        for kind, how in rows:
            image = slide(tri, how) if kind == "slide" else flip(tri, how)
            fits(image, 6)
            need(apart(tri, image))
        r.shuffle(rows)
        return tri, rows
    tri, rows = chosen(rng, (points((0, 1), (3, 1), (0, 3)), [
        ("slide", point(-2, 3)), ("flip", ("x", F(1))), ("flip", "y = x"),
        ("flip", ("y", F(-1)))]), make)
    images = [slide(tri, how) if kind == "slide" else flip(tri, how)
              for kind, how in rows]
    limit = room(tri, *images)
    found = []
    for (kind, how), image in zip(rows, images):
        both = [shape(tri, title="P"), shape(image, "image", title="Q")]
        if kind == "slide":
            result, steps = "Translation by " + col(how), [
                "P and Q are the same way round and the same way up.",
                "Go %s." % walk(how)]
            worked = grid(limit, shapes=both, arrows=[
                arrow(tri[0], image[0], "image")])
        else:
            result = "Reflection in the line " + equation(how)
            steps = ["Q is turned over, so this is a reflection.",
                     "Join matching corners and find the halfway points."]
            worked = grid(limit, shapes=both, mirrors=[mirror(how)], links=[
                link(p, q) for p, q in zip(tri, image) if p != q])
        found.append(question(
            "describe",
            "Describe fully the single transformation that maps triangle P "
            "onto triangle Q.", result, steps,
            grid(limit, shapes=both), worked))
    return found


# ---- The ladder ------------------------------------------------------

BUILDERS = (
    read_the_grid, journeys, two_numbers, zero_matters, crossing,
    one_arrow_each, slide_whole, every_corner, name_the_slide, recover,
    fold, same_distance, which_axis, away_from_zero, shape_across,
    diagonal, other_diagonal, diagonal_images, find_mirror, halfway,
    one_mirror, what_stays, practice_draw, practice_describe,
)


def sections(seed):
    yield from ladder_kit.vary(
        "transformation.moves", BUILDERS, plan.STAGES, seed,
        plan.expected_form, attempts=400)

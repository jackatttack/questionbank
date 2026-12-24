"""Enlargements v1: one method for whole, fractional and negative factors.

Role: generate · Part of: questionbank/transformations · Pure

All 28 stages, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/TRANSFORM_SCALE.txt. The points, maps and grids are in
transform_work.py, which the other Transformations ladders share. A builder is
called with rng None for the authored Set A.
"""

from fractions import Fraction as F

from . import ladder_kit
from . import scale_plan as plan
from .probability_work import chosen, need
from .transform_work import (
    add, arrow, asker, at, col, corners, dot, factor, grid, grow,
    length, link, middle, num, pin, point, points, right_triangle, segment,
    shape, side, spin, stretch, take, through, times, walk, window)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)

O = point(0, 0)
HALF = F(1, 2)
MORE = F(3, 2)
WIDE = dict(wide=20, tall=14)            # one grid across the page


# ---- Drawing values --------------------------------------------------

def whole(rng, reach=5):
    return point(rng.randint(-reach, reach), rng.randint(-reach, reach))


def a_centre(rng, reach=2):
    """A centre that is not the origin."""
    o = whole(rng, reach)
    need(o != O)
    return o


def signed(rng, sizes):
    return rng.choice(list(sizes)) * rng.choice((1, -1))


def slope(rng, sizes=(1, 2, 3, 4)):
    """A vector with two different parts, neither of them zero."""
    v = point(signed(rng, sizes), signed(rng, sizes))
    need(abs(v[0]) != abs(v[1]))
    return v


def is_whole(p):
    return all(v.denominator == 1 for v in p)


def prime(names):
    return [n + "′" for n in names]


# ---- Worked lines and drawings ---------------------------------------

def reasons(o, p, k, name="A"):
    v = take(p, o)
    return ["The vector from O to %s is %s." % (name, col(v)),
            "Multiply by %s to get %s." % (factor(k), col(times(v, k))),
            "Start at O %s and add it." % at(o)]


def ray(box, o, p, k, name="A"):
    """The vector to a point and the vector to its image, on one line."""
    q = stretch(p, o, k)
    arrows = [arrow(o, q, "image"), arrow(o, p)]
    if abs(k) < 1:
        arrows.reverse()
    dots = [dot(p, name), dot(q, name + "′", "image")] if q != p else [
        dot(p, "%s, %s′" % (name, name))]
    return grid(box, pins=[pin(o)], arrows=arrows if q != p else arrows[:1],
                dots=dots)


def rays(tri, o, k):
    """Dashed lines from the centre through every corner that moves."""
    found = []
    for p, q in zip(tri, grow(tri, o, k)):
        if p != q:
            near = p if k < 0 else o
            found.append(link(near, q if k < 0 or abs(k) > 1 else p))
    return found


def grown(box, o, tri, k, centre="", names="ABC"):
    return grid(box, shapes=[shape(tri, names=names),
                             shape(grow(tri, o, k), "image", prime(names))],
                pins=[pin(o, centre)], links=rays(tri, o, k))


def enlarge(o, a, k, fig, box, code="enlarge_point", name="A"):
    """The standard question about one point, with everything it needs."""
    return question(
        code, "Enlarge %s with centre O and scale factor %s. Write the "
        "coordinates of %s′." % (name, factor(k), name),
        at(stretch(a, o, k)), reasons(o, a, k, name), fig,
        ray(box, o, a, k, name))


def write_vector(o, a, fig, name="A", code="vector_from_centre"):
    v = take(a, o)
    return question(code, "Write the vector from O to %s as a column vector."
                    % name, col(v), ["Go %s." % walk(v)], fig)


def multiply(o, a, k, fig, name="A", code="vector_times"):
    v = take(a, o)
    return question(code, "Multiply the vector from O to %s by %s." % (
        name, factor(k)), col(times(v, k)),
        ["The vector from O to %s is %s." % (name, col(v))], fig)


# ---- A. Multiply a vector from the centre ----------------------------

def centre_start(rng):
    def make(r):
        o, v, k = a_centre(r), slope(r), F(r.choice((2, 2, 3)))
        window([add(o, v), add(o, times(v, k))], **WIDE)
        return o, add(o, v), k
    o, a, k = chosen(rng, (point(1, -1), point(4, 1), F(2)), make)
    box = window([o, a, stretch(a, o, k)], **WIDE)
    fig = grid(box, above=True, pins=[pin(o)], dots=[dot(a, "A")])
    v = take(a, o)
    return [question("walk_from_centre", "Describe the journey from O to A.",
                     walk(v), ["Go across first, then up or down."], fig),
            write_vector(o, a, fig), multiply(o, a, k, fig),
            enlarge(o, a, k, fig, box)]


def multipliers(rng):
    def make(r):
        o, v = a_centre(r), slope(r)
        ks = [F(1), F(2), F(3)]
        need(max(abs(p) for p in v) >= 2)
        window(grow([add(o, v)], o, 3), [add(o, v), o], **WIDE)
        return o, add(o, v), ks
    o, a, ks = chosen(rng, (point(1, -1), point(4, 1),
                            [F(1), F(2), F(3)]), make)
    box = window([o, a], [stretch(a, o, k) for k in ks], **WIDE)
    fig = grid(box, above=True, pins=[pin(o)], dots=[dot(a, "A")])
    wrong = times(a, 2)
    return [enlarge(o, a, k, fig, box) for k in ks] + [question(
        "wrong_centre", "A student enlarges A with centre O and scale factor "
        "2. The student writes A′ = %s. What mistake did the student make?"
        % at(wrong), "The student multiplied the coordinates of A, not the "
        "vector from O to A.",
        ["That is an enlargement with centre (0, 0).",
         "The correct image is %s." % at(stretch(a, o, 2))], fig)]


def count_copies(rng):
    def make(r):
        o, v = a_centre(r), slope(r, (1, 2, 3))
        window([o, add(o, times(v, 3))], **WIDE)
        return o, add(o, v)
    o, a = chosen(rng, (point(-1, 1), point(1, 2)), make)
    marks = [stretch(a, o, k) for k in (1, 2, 3)]
    box = window([o], marks, **WIDE)
    fig = grid(box, above=True, pins=[pin(o)], arrows=[arrow(o, a)],
               dots=[dot(a, "A")])
    v = take(a, o)
    rows = [question(
        "land_times", "Start at O. Use the vector from O to A %s. Write the "
        "coordinates of where you land." % many, at(p),
        ["The vector is %s." % col(v)] if k == 1 else
        ["%d × %s = %s" % (k, col(v), col(times(v, k)))], fig)
        for k, many, p in zip((1, 2, 3), (
            "once", "twice, one after the other",
            "three times, one after the other"), marks)]
    u, w = (int(abs(x)) for x in v)
    return rows + [question(
        "step_length", "How far is it from each mark to the next?",
        length(o, a), ["%d² + %d² = %d" % (u, w, u * u + w * w)], fig,
        grid(box, pins=[pin(o)], arrows=[
            arrow(p, q, "image" if i else "source") for i, (p, q) in enumerate(
                zip([o] + marks, marks))],
             dots=[dot(a, "A")] + [dot(p, "", "image") for p in marks[1:]]))]


# ---- B. Enlarge a shape ----------------------------------------------

T = points((1, 1), (4, 1), (1, 3))


def three_arrows(rng):
    def make(r):
        tri, o = right_triangle(r, (2, 4), 4), whole(r, 1)
        k = F(r.choice((2, 2, 3)))
        need(o not in tri)
        window(tri, grow(tri, o, k), [o], **WIDE)
        return o, tri, k
    o, tri, k = chosen(rng, (O, T, F(2)), make)
    image = grow(tri, o, k)
    box = window([o], tri, image, **WIDE)
    fig = grid(box, above=True, shapes=[shape(tri, names="ABC")],
               pins=[pin(o)])
    first, last = length(tri[0], tri[1]), length(image[0], image[1])
    return [enlarge(o, p, k, fig, box, name=n) for p, n in zip(tri, "ABC")] + [
        question("side_after", "Triangle ABC is enlarged with centre O and "
                 "scale factor %s. How long is AB, and how long is A′B′?"
                 % factor(k), "AB is %s and A′B′ is %s." % (first, last),
                 ["%s × %s = %s" % (first, factor(k), last)], fig,
                 grown(box, o, tri, k, "O"))]


def corner_centre(rng):
    def make(r):
        tri, k = right_triangle(r, (2, 4), 4), F(r.choice((2, 2, 3)))
        window(tri, grow(tri, tri[0], k), **WIDE)
        names = r.choice(("ABC", "ACB"))
        return tri, k, names
    tri, k, names = chosen(rng, (T, F(2), "ABC"), make)
    a = tri[0]
    image = grow(tri, a, k)
    box = window(tri, image, **WIDE)
    fig = grid(box, above=True, shapes=[shape(tri, names=names)])
    by_name = dict(zip(names, image))
    given = "Triangle ABC is enlarged with centre A and scale factor %s. " % (
        factor(k))
    return [
        question("centre_corner", "The centre is A. Write the vector from A "
                 "to A.", "[0, 0]", ["There is no move from A to itself."],
                 fig),
        question("centre_stays", given + "Write the coordinates of A′.",
                 at(a), ["%s × 0 = 0, so A does not move." % factor(k)], fig),
        question("other_corners", given + "Draw the image. Write the "
                 "coordinates of B′ and C′.", "%s and %s" % (
                     at(by_name["B"]), at(by_name["C"])),
                 ["Make the vectors from A to B and from A to C %s times as "
                  "long." % factor(k)], fig, grown(box, a, tri, k, "", names)),
        question("angle_after", given + "What size is the angle at A′?",
                 "90°", ["An enlargement does not change any angle."], fig)]


def wrong_start(rng):
    def make(r):
        o, v, k = a_centre(r), slope(r, (1, 2, 3)), F(r.choice((2, 3)))
        a = add(o, v)
        window([o, a, stretch(a, o, k), add(a, times(v, k))], **WIDE)
        return o, a, k
    o, a, k = chosen(rng, (point(2, 1), point(4, 2), F(3)), make)
    v = take(a, o)
    wrong = add(a, times(v, k))
    box = window([o, a, stretch(a, o, k), wrong], **WIDE)
    fig = grid(box, above=True, pins=[pin(o)], dots=[dot(a, "A")])
    return [
        write_vector(o, a, fig), multiply(o, a, k, fig),
        enlarge(o, a, k, fig, box),
        question("wrong_start", "A student enlarges A with centre O and scale "
                 "factor %s. The student writes A′ = %s. What mistake did the "
                 "student make?" % (factor(k), at(wrong)),
                 "The student started the new vector at A, not at O.",
                 ["%s + %s = %s" % (at(a), col(times(v, k)), at(wrong)),
                  "Start at O to get %s." % at(stretch(a, o, k))], fig)]


# ---- C. Fractional scale factors -------------------------------------

def half_way(rng):
    def make(r):
        o, v = a_centre(r), slope(r, (2, 4, 6))
        window([o, add(o, v)], **WIDE)
        return o, add(o, v)
    o, p = chosen(rng, (point(-1, 2), point(5, 6)), make)
    box = window([o, p], **WIDE)
    fig = grid(box, above=True, pins=[pin(o)], dots=[dot(p, "P")])
    m = middle(o, p)
    return [
        write_vector(o, p, fig, "P"), multiply(o, p, HALF, fig, "P"),
        enlarge(o, p, HALF, fig, box, name="P"),
        question("segment_midpoint", "Write the coordinates of the midpoint "
                 "of OP.", at(m), ["Halfway from O to P is the image of P for "
                                   "scale factor 1/2."], fig)]


def fractions(rng):
    ks = (F(1, 4), HALF, F(3, 4), MORE)

    def make(r):
        o, v = a_centre(r), slope(r, (4, 8))
        window([o, add(o, times(v, MORE))], **WIDE)
        return o, add(o, v)
    o, a = chosen(rng, (point(1, -1), point(9, 3)), make)
    box = window([o, a], [stretch(a, o, k) for k in ks], **WIDE)
    fig = grid(box, above=True, pins=[pin(o)], dots=[dot(a, "A")])
    return [enlarge(o, a, k, fig, box) for k in ks]


def between(rng):
    def make(r):
        found = [whole(r, 5) for _ in range(3)]
        need(all(any(v % 2 for v in p) for p in found))
        need(found[2][0] * found[2][1] == 0 and found[0][0] * found[0][1])
        need(all(v % 2 for v in found[0]))
        need(len({(p[0] > 0, p[1] > 0) for p in found[:2]}) == 2)
        return found
    starts = chosen(rng, points((3, 5), (-1, 4), (0, -3)), make)
    box = window(starts, least=12, **WIDE)
    fig = grid(box, above=True, pins=[pin(O)],
               dots=[dot(p, n) for p, n in zip(starts, "ABC")])
    odd = next(abs(v) for v in starts[0] if v % 2)
    return [enlarge(O, p, HALF, fig, box, name=n)
            for p, n in zip(starts, "ABC")] + [question(
                "between_lines", "The corners of a shape have whole-number "
                "coordinates. Must its image have whole-number coordinates "
                "too?", "No. Half of %s is %s." % (num(odd), num(odd / 2)),
                ["An image can be between the grid lines."], fig)]


# ---- D. Find the scale factor and the centre -------------------------

def read_factors(rng):
    def make(r):
        o, v = a_centre(r), slope(r, (2, 4))
        ks = r.sample([F(2), HALF, MORE, F(3)], 3) + [None]
        r.shuffle(ks)
        part = r.choice((HALF, MORE, F(2)))
        bad = (v[0], v[1] * part) if r.random() < .5 else (v[0] * part, v[1])
        window([o, add(o, bad)], [add(o, times(v, k)) for k in ks if k],
               **WIDE)
        return o, add(o, v), ks, add(o, bad)
    o, p, ks, bad = chosen(rng, (point(1, 1), point(5, 3), [
        F(2), HALF, MORE, None], point(5, 4)), make)
    ends = [stretch(p, o, k) if k else bad for k in ks]
    box = window([o, p], ends, **WIDE)
    names = "PQRS"
    fig = grid(box, above=True, pins=[pin(o)], dots=[dot(p, "A")] + [
        dot(q, n, "image") for q, n in zip(ends, names)])
    v = take(p, o)
    rows = []
    for k, q, n in zip(ks, ends, names):
        w = take(q, o)
        steps = ["The vector from O to A is %s." % col(v),
                 "The vector from O to %s is %s." % (n, col(w))]
        rows.append(question(
            "read_factor", "The centre is O. Which scale factor takes A to "
            "%s?" % n, factor(k) if k else "Impossible. %s is not in line "
            "with O and A." % n, steps if k else steps + [
                "The two numbers are not multiplied by the same amount."],
            fig, ray(box, o, p, k) if k and k != 1 else None))
    for row, n in zip(rows, names):           # the key names the point asked
        for d in row.get("explanation_figure", {}).get("dots", ()):
            if d["name"] == "A′":
                d["name"] = n
    return rows


def two_pairs(rng, authored, factors):
    """Points level with a centre and upright from it, and their images."""
    def make(r):
        o, k = whole(r, 2), r.choice(factors)
        a = add(o, (signed(r, range(1, 7)), 0))
        b = add(o, (0, signed(r, range(1, 7))))
        ends = grow((a, b), o, k)
        need(all(map(is_whole, ends)))
        need(abs(a[0] - o[0]) != abs(b[1] - o[1]) or r.random() < .3)
        need(all(sum(abs(x) for x in take(p, q)) >= 2
                 for p, q in zip((a, b), ends)))
        window([o, a, b], ends, **WIDE)
        return o, a, b, k
    return chosen(rng, authored, make)


def pair_figure(o, a, b, k, **more):
    ends = grow((a, b), o, k)
    box = window([o, a, b], ends, **WIDE)
    dots = [dot(a, "A"), dot(ends[0], "A′", "image"), dot(b, "B"),
            dot(ends[1], "B′", "image")]
    return grid(box, dots=dots, **more), ends


def meet(o, a, b, k, fig, code="rays_meet"):
    worked, ends = pair_figure(o, a, b, k, pins=[pin(o)], rules=[
        through(a, stretch(a, o, k)), through(b, stretch(b, o, k))])
    return question(code, "Draw the line through A and A′ and the line "
                    "through B and B′. Write the coordinates of the centre.",
                    at(o), ["The centre is where the two lines meet."], fig,
                    worked)


def find_factor(o, a, k, fig):
    q = stretch(a, o, k)
    return question(
        "pair_factor", "Find the scale factor of the enlargement.", factor(k),
        ["From the centre %s to A is %s. To A′ it is %s." % (
            at(o), walk(take(a, o)), walk(take(q, o)))], fig)


def rays_back(rng):
    o, a, b, k = two_pairs(rng, (point(1, 1), point(3, 1), point(1, 3),
                                 F(2)), (F(2), F(2), F(3), MORE))
    fig, ends = pair_figure(o, a, b, k, above=True)
    return [
        question("ray_line", "Draw the line through A and A′. Write its "
                 "equation.", "y = " + num(a[1]),
                 ["Every point on it has y-coordinate %s." % num(a[1])], fig),
        question("ray_line", "Draw the line through B and B′. Write its "
                 "equation.", "x = " + num(b[0]),
                 ["Every point on it has x-coordinate %s." % num(b[0])], fig),
        meet(o, a, b, k, fig), find_factor(o, a, k, fig)]


def smaller(rng):
    o, a, b, k = two_pairs(rng, (point(1, 1), point(5, 1), point(1, 5),
                                 HALF), (HALF, HALF, F(1, 3), F(2, 3)))
    fig, ends = pair_figure(o, a, b, k, above=True)
    return [
        question("centre_beyond", "Is the centre of enlargement between A and "
                 "A′?", "No. A and A′ are on the same side of the centre.",
                 ["The image is smaller, so the centre is beyond A′."], fig),
        meet(o, a, b, k, fig), find_factor(o, a, k, fig),
        question("undo_factor", "Which scale factor takes A′ back to A, with "
                 "the same centre?", factor(1 / k),
                 ["%s × %s = 1" % (factor(k), factor(1 / k))], fig)]


# ---- E. Lengths, areas and working backwards -------------------------

def matching_lengths(rng):
    def make(r):
        k = r.choice((MORE, F(2), F(5, 2), F(3), F(7, 2)))
        small, other, last = r.sample([n for n in range(4, 17)
                                       if (n * k).denominator == 1], 3)
        return k, small, other, last
    k, small, other, last = chosen(rng, (F(5, 2), 6, 8, 14), make)
    given = "A %d cm side of the small flag becomes %s cm on the large flag." \
        % (small, num(small * k))
    say = num(k)
    return [
        question("length_factor", [given, "Find the scale factor."], say,
                 ["%s ÷ %d = %s" % (num(small * k), small, say)]),
        question("length_after", [given, "Another side of the small flag is "
                 "%d cm. How long is it on the large flag?" % other],
                 "%s cm" % num(other * k),
                 ["%d × %s = %s" % (other, say, num(other * k))]),
        question("length_before", [given, "Another side of the large flag is "
                 "%s cm. How long is it on the small flag?" % num(last * k)],
                 "%d cm" % last,
                 ["%s ÷ %s = %d" % (num(last * k), say, last)]),
        question("lengths_only", [given, "Do these lengths tell you where the "
                 "centre of enlargement is?"],
                 "No. They only give the scale factor.",
                 ["You also need to know where both flags are."])]


def inside_shape(rng):
    def make(r):
        k, o = F(r.choice((2, 2, 3))), whole(r, 1)
        left, right, down, up = (r.randint(1, 3) for _ in range(4))
        tip = r.randint(-1, 1)
        way = r.choice((1, -1))
        tri = tuple(add(o, p) for p in points(
            (-left, -down * way), (right, -down * way), (tip, up * way)))
        turns = [side(tri[i], tri[(i + 1) % 3], o) > 0 for i in range(3)]
        need(len(set(turns)) == 1 and 0 not in [
            side(tri[i], tri[(i + 1) % 3], o) for i in range(3)])
        window(tri, grow(tri, o, k), **WIDE)
        return o, tri, k
    o, tri, k = chosen(rng, (O, points((-2, -1), (2, -1), (0, 2)), F(2)),
                       make)
    image = grow(tri, o, k)
    box = window(tri, image, **WIDE)
    fig = grid(box, above=True, shapes=[shape(tri, names="ABC")],
               pins=[pin(o)])
    given = "Triangle ABC is enlarged with centre O and scale factor %s. " % (
        factor(k))
    return [
        question("enlarge_shape", given + "Draw the image. Write the "
                 "coordinates of its corners.", corners(image),
                 reasons(o, tri[0], k), fig, grown(box, o, tri, k, "O")),
        question("base_after", given + "How long is A′B′?",
                 length(image[0], image[1]), ["%s × %s = %s" % (
                     length(tri[0], tri[1]), factor(k),
                     length(image[0], image[1]))], fig),
        question("centre_inside", given + "Is O inside or outside triangle "
                 "A′B′C′?", "Inside",
                 ["Each corner moves straight away from O."], fig),
        question("parallel_sides", given + "Which sides of triangle A′B′C′ "
                 "are parallel to a side of triangle ABC?", "All three",
                 ["Matching sides are always parallel in an enlargement."],
                 fig)]


def before_point(rng, authored, ks, code):
    """One image, and the point it came from for four scale factors."""
    def make(r):
        o = whole(r, 2)
        v = point(r.choice((-6, -3, 0, 3, 6)), r.choice((-6, -3, 0, 3, 6)))
        starts = [add(o, times(v, 1 / k)) for k in ks]
        need(v[0] and v[1] and all(map(is_whole, starts)))
        window([o, add(o, v)], starts, **WIDE)
        return o, add(o, v)
    o, image = chosen(rng, authored, make)
    v = take(image, o)
    starts = [add(o, times(v, 1 / k)) for k in ks]
    box = window([o, image], starts, **WIDE)
    fig = grid(box, above=True, pins=[pin(o)], dots=[dot(image, "A′",
                                                         "image")])
    return [question(
        code, "A′ is the image of A with centre O and scale factor %s. Write "
        "the coordinates of A." % factor(k), at(a),
        ["The vector from O to A′ is %s." % col(v),
         "Multiply by %s to undo it: %s." % (factor(1 / k),
                                             col(times(v, 1 / k)))],
        fig, ray(box, o, a, k)) for k, a in zip(ks, starts)]


def undo(rng):
    return before_point(rng, (point(2, -1), point(8, 5)),
                        (F(2), F(3), HALF, MORE), "point_before")


def what_changes(rng):
    def make(r):
        a, b = r.sample(range(2, 9), 2)
        return min(a, b), max(a, b), r.choice((2, 3, 4, 5))
    a, b, k = chosen(rng, (3, 4, 3), make)
    given = ("A rectangle measures %d cm by %d cm. It is enlarged by scale "
             "factor %d." % (a, b, k))
    p, q = a * k, b * k
    return [
        question("sides_after", [given, "Find the lengths of the new sides."],
                 "%d cm and %d cm" % (p, q),
                 ["%d × %d = %d and %d × %d = %d" % (a, k, p, b, k, q)]),
        question("perimeter_after", [given, "Find the new perimeter."],
                 "%d cm" % (2 * (p + q)),
                 ["%d + %d + %d + %d = %d" % (p, q, p, q, 2 * (p + q))]),
        question("area_after", [given, "Find the new area."],
                 "%d cm²" % (p * q), ["%d × %d = %d" % (p, q, p * q)]),
        question("why_area", [given, "Why is the new area %d times the old "
                 "area?" % (k * k)], "The length and the width are both %d "
                 "times as long." % k, ["%d × %d = %d" % (k, k, k * k)])]


# ---- Practice, shared by both tiers ----------------------------------

def four_images(rng, authored, factors, size=(2, 4), tall=15):
    """One triangle enlarged four ways, each from its own centre."""
    def make(r):
        a = whole(r, 3)
        u, v = r.sample((2, 2, 4), 2) if size == (2, 4) else size
        tri = a, add(a, (signed(r, (u,)), 0)), add(a, (0, signed(r, (v,))))
        ks = list(factors)
        r.shuffle(ks)
        found = []
        for k in ks:
            o = whole(r, 3)
            need(all(map(is_whole, grow(tri, o, k))))
            found.append((o, k))
        need(len({o for o, _ in found}) == 4)
        window(tri, *(grow(tri, *row) for row in found), tall=tall)
        return tri, found
    return chosen(rng, authored, make, tries=3000)


def draw_four(rng, authored, factors, code):
    tri, found = four_images(rng, authored, factors)
    images = [grow(tri, *row) for row in found]
    box = window(tri, *images, tall=15)
    fig = grid(box, shapes=[shape(tri, names="ABC")])
    worked = window(tri, *images, [o for o, _ in found], wide=18, tall=18)
    rows = []
    for (o, k), image in zip(found, images):
        name, p, q = next(row for row in zip("ABC", tri, image)
                          if row[1] != o)
        rows.append(question(
            code, "Enlarge triangle ABC with centre %s and scale factor %s."
            % (at(o), factor(k)), corners(image),
            ["The vector from the centre to %s is %s." % (
                name, col(take(p, o))),
             "Multiply by %s to get %s." % (factor(k), col(take(q, o)))],
            fig, grown(worked, o, tri, k)))
    return rows


def describe_four(rng, authored, factors, code):
    def make(r):
        a = whole(r, 3)
        u, v = r.sample((2, 4), 2)
        tri = a, add(a, (signed(r, (u,)), 0)), add(a, (0, signed(r, (v,))))
        ks = list(factors)
        r.shuffle(ks)
        found = [(whole(r, 4), k) for k in ks]
        for o, k in found:
            image = grow(tri, o, k)
            need(all(map(is_whole, image)))
            window(tri, image, [o])
        need(len({o for o, _ in found}) == 4)
        return tri, found
    tri, found = chosen(rng, authored, make, tries=3000)
    rows = []
    for o, k in found:
        image = grow(tri, o, k)
        box = window(tri, image, [o])
        both = [shape(tri, title="P"), shape(image, "image", title="Q")]
        first, last = length(tri[0], tri[1]), length(image[0], image[1])
        steps = ["A side of length %s becomes %s." % (first, last),
                 "Lines through matching corners meet at %s." % at(o)]
        if k < 0:
            steps.append("The centre is between P and Q, so the scale factor "
                         "is negative.")
        rows.append(question(
            code, "Describe fully the single transformation that maps "
            "triangle P onto triangle Q.", "Enlargement with scale factor %s "
            "and centre %s" % (factor(k), at(o)), steps,
            grid(box, shapes=both),
            grid(box, shapes=both, pins=[pin(o, "")],
                 links=rays(tri, o, k))))
    return rows


# ---- F. Foundation practice ------------------------------------------

def practice_draw(rng):
    ks = (F(3), HALF, F(2), HALF)
    return draw_four(rng, (points((1, 0), (3, 0), (1, 2)), list(zip(
        points((0, 0), (1, 0), (-1, 0), (3, 2)), ks))), ks, "enlarge_shape")


def practice_describe(rng):
    ks = (F(2), HALF, F(2), MORE)
    return describe_four(rng, (points((1, 1), (3, 1), (1, 5)), list(zip(
        points((0, 0), (1, 1), (3, 1), (1, 5)), ks))), ks,
        "describe_enlargement")


# ---- G. Negative scale factors ---------------------------------------

def reverse(rng):
    def make(r):
        o, v = a_centre(r), slope(r)
        window([o, add(o, v), stretch(add(o, v), o, -1)], **WIDE)
        return o, add(o, v)
    o, a = chosen(rng, (point(1, -1), point(4, 1)), make)
    k = F(-1)
    box = window([o, a, stretch(a, o, k)], **WIDE)
    fig = grid(box, above=True, pins=[pin(o)], dots=[dot(a, "A")])
    return [
        write_vector(o, a, fig), multiply(o, a, k, fig, code="reverse_vector"),
        enlarge(o, a, k, fig, box, "negative_point"),
        question("centre_midpoint", "A is enlarged with centre O and scale "
                 "factor −1. Where is O on the line AA′?", "At the midpoint",
                 ["OA and OA′ are the same length, in opposite directions."],
                 fig, ray(box, o, a, k))]


def both_signs(rng):
    def make(r):
        o, v, k = a_centre(r), slope(r), F(r.choice((2, 2, 3)))
        a = add(o, v)
        window([o, stretch(a, o, k), stretch(a, o, -k)], **WIDE)
        return o, a, k
    o, a, k = chosen(rng, (point(1, -1), point(4, 1), F(2)), make)
    box = window([o, a, stretch(a, o, k), stretch(a, o, -k)], **WIDE)
    fig = grid(box, above=True, pins=[pin(o)], dots=[dot(a, "A")])
    return [multiply(o, a, k, fig), enlarge(o, a, k, fig, box),
            multiply(o, a, -k, fig, code="reverse_vector"),
            enlarge(o, a, -k, fig, box, "negative_point")]


def through_centre(rng):
    ks = (F(2), F(-2), HALF, -HALF)

    def make(r):
        o, v = a_centre(r), slope(r, (2, 4))
        window([o], [stretch(add(o, v), o, k) for k in ks], **WIDE)
        return o, add(o, v)
    o, a = chosen(rng, (point(2, 1), point(-2, 3)), make)
    box = window([o, a], [stretch(a, o, k) for k in ks], **WIDE)
    fig = grid(box, above=True, pins=[pin(o)], dots=[dot(a, "A")])
    return [enlarge(o, a, k, fig, box, "enlarge_point" if k > 0 else
                    "negative_point") for k in ks]


def surprising_match(rng):
    def make(r):
        tri, o = right_triangle(r, (2, 4), 4), whole(r, 2)
        need(o not in tri)
        window(tri, grow(tri, o, -1), [o])
        return o, tri
    o, tri = chosen(rng, (point(1, -1), T), make)
    image = grow(tri, o, -1)
    assert image == spin(tri, o, 2)
    box = window([o], tri, image)
    fig = grid(box, shapes=[shape(tri, names="ABC")], pins=[pin(o)])
    return [
        question("negative_shape", "Enlarge triangle ABC with centre O and "
                 "scale factor −1.", corners(image), reasons(o, tri[0], F(-1)),
                 fig, grown(box, o, tri, F(-1), "O")),
        question("half_turn", "Rotate triangle ABC 180° about O.",
                 corners(image), ["Each corner goes the same distance past "
                                  "O."], fig),
        question("why_half_turn", "An enlargement with scale factor −1 and a "
                 "rotation of 180° about the same centre give the same image. "
                 "Why?", "Both send each corner the same distance to the other "
                 "side of the centre.",
                 ["Every vector from the centre is reversed."]),
        question("no_reflection", "Could one reflection give the same image "
                 "as an enlargement with scale factor −1? Give a reason.",
                 "No. A reflection reverses the order of the corners, but this "
                 "enlargement does not.",
                 ["Go round ABC and round A′B′C′. The direction is the same."
                  ])]


def negative_lengths(rng):
    def make(r):
        return r.randint(3, 12), r.choice((2, 3, 4, 5))
    size, k = chosen(rng, (5, 3), make)
    given = "A triangle is enlarged by scale factor −%d." % k
    return [
        question("negative_length", [given, "One side is %d cm long. How long "
                 "is its image?" % size], "%d cm" % (size * k),
                 ["%d × %d = %d. A length is never negative." % (
                     size, k, size * k)]),
        question("perimeter_times", [given, "What is its perimeter multiplied "
                 "by?"], str(k), ["Every side is %d times as long." % k]),
        question("area_times", [given, "What is its area multiplied by?"],
                 str(k * k), ["%d × %d = %d" % (k, k, k * k)]),
        question("minus_means", [given, "What does the minus sign change?"],
                 "The direction of each vector from the centre.",
                 ["The image is on the other side of the centre."])]


def negative_fraction(rng):
    def make(r):
        o, a = whole(r, 2), None
        a = add(o, point(*r.choice([(signed(r, (2, 4)), 0),
                                    (0, signed(r, (2, 4)))])))
        tri = a, add(a, (signed(r, (2, 4)), 0)), add(a, (0, signed(r,
                                                                  (2, 4))))
        k = r.choice((-HALF, -HALF, -MORE))
        image = grow(tri, o, k)
        need(o not in tri and all(map(is_whole, image)))
        window([o], tri, image, **WIDE)
        return o, tri, k
    o, tri, k = chosen(rng, (point(1, 1), points((3, 1), (7, 1), (3, 5)),
                             -HALF), make)
    image = grow(tri, o, k)
    box = window([o], tri, image, **WIDE)
    fig = grid(box, above=True, shapes=[shape(tri, names="ABC")],
               pins=[pin(o)])
    return [
        write_vector(o, tri[0], fig),
        multiply(o, tri[0], k, fig, code="reverse_vector"),
        question("negative_shape", "Enlarge triangle ABC with centre O and "
                 "scale factor %s. Write the coordinates of the image."
                 % factor(k), corners(image), reasons(o, tri[0], k), fig,
                 grown(box, o, tri, k, "O")),
        question("undo_negative", "Triangle ABC is enlarged with centre O and "
                 "scale factor %s. Which scale factor takes the image back to "
                 "triangle ABC?" % factor(k), factor(1 / k),
                 ["%s × (%s) = 1" % (factor(k), factor(1 / k))], fig)]


# ---- H. Find the sign, and practice ----------------------------------

def find_sign(rng):
    def make(r):
        o, v, w = whole(r, 2), whole(r, 4), whole(r, 4)
        need(v[0] * w[1] != v[1] * w[0])
        need(all(sum(abs(x) for x in u) >= 2 for u in (v, w)))
        a, b = add(o, v), add(o, w)
        need(len({a, b, *grow((a, b), o, -1)}) == 4)
        window([a, b], grow((a, b), o, -1), **WIDE)
        return o, a, b
    o, a, b = chosen(rng, points((1, 1), (4, 1), (1, 3)), make)
    k = F(-1)
    fig, ends = pair_figure(o, a, b, k, above=True)
    worked, _ = pair_figure(o, a, b, k, pins=[pin(o)], links=[
        link(a, ends[0]), link(b, ends[1])])
    return [
        meet(o, a, b, k, fig),
        question("centre_between", "The centre is between each point and its "
                 "image. What does this tell you about the scale factor?",
                 "The scale factor is negative.",
                 ["The vectors from the centre to A and to A′ point in "
                  "opposite directions."], fig),
        question("describe_half_turn", "Describe the enlargement fully.",
                 "Enlargement with scale factor −1 and centre %s" % at(o),
                 ["A and A′ are the same distance from the centre, on "
                  "opposite sides."], fig, worked),
        question("other_name", "Describe a different single transformation "
                 "that also takes A to A′ and B to B′.",
                 "Rotation of 180° about %s" % at(o),
                 ["Scale factor −1 is the same as a half turn."], fig)]


def undo_signed(rng):
    return before_point(rng, (point(2, 3), point(-4, 6)),
                        (F(-1), F(-3), -HALF, -MORE), "negative_before")


SOURCE = points((2, 0), (4, 0), (2, 4))


def signed_draw(rng):
    ks = (-HALF, F(-2), F(-1), -MORE)
    return draw_four(rng, (SOURCE, list(zip(
        points((0, 0), (2, 0), (0, 2), (2, 2)), ks))), ks, "negative_shape")


def signed_describe(rng):
    ks = (F(-2), -HALF, MORE, HALF)
    return describe_four(rng, (SOURCE, list(zip(
        points((0, 0), (2, 2), (2, 0), (-4, 0)), ks))), ks,
        "describe_signed")


# ---- The ladder ------------------------------------------------------

BUILDERS = (
    centre_start, multipliers, count_copies, three_arrows, corner_centre,
    wrong_start, half_way, fractions, between, read_factors, rays_back,
    smaller, matching_lengths, inside_shape, undo, what_changes,
    practice_draw, practice_describe, reverse, both_signs, through_centre,
    surprising_match, negative_lengths, negative_fraction, find_sign,
    undo_signed, signed_draw, signed_describe,
)


def sections(seed):
    yield from ladder_kit.vary(
        "transformation.scale", BUILDERS, plan.STAGES, seed,
        plan.expected_form, attempts=400)

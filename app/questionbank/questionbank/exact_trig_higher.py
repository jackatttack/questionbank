"""Exact trigonometric values v1, stages 19 to 25: arithmetic, lengths, proof.

Role: generate · Part of: questionbank/trigonometry · Pure

All Higher, because each stage needs surds. exact_trig.py is the ladder's
public face. Answers in stages 19 to 24 have no root in a denominator. A
builder is called with rng None for the authored Set A.
"""

from fractions import Fraction as F

from . import exact_trig_plan as plan
from .exact_trig_work import (
    SIN, VALUES, add, equilateral, exact, from_triangle, func, multiply,
    scale, sloping, square)
from .probability_work import chosen, need
from .transform_work import asker


question = asker(plan)

STUDENTS = ("Sam", "Jo", "Kai", "Priya", "Leah", "Tom")
SURDS = (("sin", 60), ("cos", 30), ("tan", 30), ("tan", 60), ("sin", 45),
         ("cos", 45))
RATIONAL = (("sin", 30), ("cos", 60), ("tan", 45), ("sin", 90), ("cos", 0))


def person(rng, authored="Sam"):
    return authored if rng is None else rng.choice(STUDENTS)


def value(p):
    return VALUES[p[0]][p[1]]


def facing(rng, authored=(0, False)):
    turn, flip = authored if rng is None else (
        rng.randrange(4), rng.random() < .5)
    return dict(turn=turn, flip=flip)


# ---- Two ways to write it --------------------------------------------

def rationalise(k, n):
    top = "√%d" % n if k == 1 else "%d√%d" % (k, n)
    answer = exact((F(k, n), n))
    line = "%d/√%d × √%d/√%d = %s/%d" % (k, n, n, n, top, n)
    if answer != "%s/%d" % (top, n):
        line += " = " + answer
    return question("rationalise_value", "Rationalise the denominator of "
                    "%d/√%d." % (k, n), answer, [line])


def two_forms(rng):
    first, second = chosen(rng, (1, 1), lambda r: (
        r.randint(1, 9), r.randint(1, 9)))
    one, two = chosen(rng, ("Jo", "Kai"), lambda r: r.sample(STUDENTS, 2))
    f, a = chosen(rng, ("sin", 45), lambda r: r.choice((
        ("sin", 45), ("cos", 45), ("tan", 30))))
    g, b, wrong = chosen(rng, ("tan", 30, "√3/2"), lambda r: r.choice((
        ("tan", 30, "√3/2"), ("tan", 60, "√3/2"), ("tan", 30, "√3"),
        ("sin", 60, "√3"), ("cos", 30, "2/√3"), ("sin", 45, "√2"))))
    sides = {("tan", 30): ("1", "√3"), ("tan", 60): ("√3", "1"),
             ("sin", 60): ("√3", "2"), ("cos", 30): ("√3", "2"),
             ("sin", 45): ("1", "√2")}[g, b]
    roles = {"tan": ("opposite", "adjacent"), "sin": ("opposite",
             "hypotenuse"), "cos": ("adjacent", "hypotenuse")}[g]
    true, plain = exact(value((g, b))), from_triangle(g, b)
    raw, neat = from_triangle(f, a), exact(value((f, a)))
    n = value((f, a))[1]
    return [
        rationalise(first, 2), rationalise(second, 3),
        question("same_value", [
            "%s writes %s = %s." % (one, func(f, a), raw),
            "%s writes %s = %s." % (two, func(f, a), neat),
            "Who is right? Give a reason."],
                 "Both. %s and %s are the same exact value." % (raw, neat),
                 ["1/√%d × √%d/√%d = %s" % (n, n, n, neat)]),
        question("repair_value", [
            "%s writes %s = %s." % (person(rng), func(g, b), wrong),
            "Sketch a triangle to find the correct value."],
                 "%s = %s" % (func(g, b), plain if plain == true else
                              "%s = %s" % (plain, true)),
                 ["The %s side is %s and the %s is %s." % (
                     roles[0], sides[0], roles[1] + (
                         " side" if roles[1] == "adjacent" else ""),
                     sides[1])])]


# ---- Combine ---------------------------------------------------------

def combined(p, q, sign, k=1):
    """k·p sign q, with one line that replaces each part."""
    u, v = value(p), value(q)
    if sign == "×":
        total = multiply(scale(u, k), v)
    else:
        total = add(scale(u, k), v if sign == "+" else scale(v, -1))
    need(total[0] > 0)
    front = "" if k == 1 else "%d × " % k
    return question(
        "combine_values", "%s %s %s" % (func(*p, times=k), sign, func(*q)),
        exact(total), ["%s%s %s %s = %s" % (
            front, exact(u), sign, exact(v), exact(total))])


def combine(rng):
    def make(r):
        first = r.sample(RATIONAL, 2)
        root = r.choice((2, 3))
        same = [p for p in SURDS if value(p)[1] == root]
        second = r.choice(same), r.choice(same)
        k = r.randint(2, 5)
        fourth = r.choice(same), r.choice(same)
        need(fourth[0] != fourth[1])
        return [(*first, "+"), (*second, r.choice("+−"), k),
                (r.choice(RATIONAL[:3]), r.choice(SURDS), "×",
                 r.randint(2, 8)),
                (*fourth, "×")]

    rows = chosen(rng, [
        (("sin", 30), ("cos", 60), "+"),
        (("sin", 60), ("cos", 30), "−", 2),
        (("tan", 45), ("cos", 30), "×"),
        (("tan", 60), ("sin", 60), "×")], make)
    found = [combined(*row) for row in rows]
    for q in found:
        q["prompt"] = ["Work out %s." % q["prompt"][0]]
        q["expression"] = q["prompt"][0]
    return found


# ---- Squares ---------------------------------------------------------

def squared(f, a):
    v = value((f, a))
    return multiply(v, v)


def power(f, a):
    return "%s²(%d°)" % (f, a)


def squares(rng):
    pair = chosen(rng, (("sin", 30), ("cos", 30)), lambda r: tuple(
        r.sample([(f, a) for f in VALUES for a in (30, 45, 60)
                  if (f, a) != ("tan", 45)], 2)))
    angle = chosen(rng, 30, lambda r: r.choice((30, 45, 60)))
    base = chosen(rng, 30, lambda r: r.choice((30, 45)))
    who = person(rng)

    def line(f, a):
        return "%s = (%s)² = %s" % (power(f, a), exact(value((f, a))),
                                    exact(squared(f, a)))

    s, c = exact(squared("sin", angle)), exact(squared("cos", angle))
    return [question("square_value", "Work out %s." % power(f, a),
                     exact(squared(f, a)), [line(f, a)]) for f, a in pair] + [
        question("square_identity", "Work out %s + %s." % (
            power("sin", angle), power("cos", angle)), "1",
                 ["%s + %s = 1" % (s, c)]),
        question("square_mistake", [
            "%s says %s = %s." % (who, power("sin", base),
                                  func("sin", 2 * base)),
            "Explain the mistake."],
                 "The value is squared. The angle is not doubled.",
                 ["%s = %s but %s = %s" % (
                     power("sin", base), exact(squared("sin", base)),
                     func("sin", 2 * base), exact(SIN[2 * base]))])]


# ---- Lengths ---------------------------------------------------------

PARTS = {"sin": "opposite", "cos": "adjacent"}


def side_question(f, a, size, look):
    """The hypotenuse is given."""
    answer = scale(value((f, a)), size)
    fig = sloping(a, hypotenuse="%d cm" % size, **{PARTS[f]: "x cm"}, **look)
    return question("exact_length", "Find x exactly.",
                    "x = %s" % exact(answer),
                    ["x = %s" % func(f, a, size), "x = %d × %s = %s" % (
                        size, exact(value((f, a))), exact(answer))], fig)


def slope_question(f, a, size, look):
    """The hypotenuse is x, so the length is divided by the value."""
    k, n = value((f, a))
    answer = F(size) / (k * n), n
    fig = sloping(a, hypotenuse="x cm", **{PARTS[f]: "%d cm" % size}, **look)
    return question("exact_hypotenuse", "Find x exactly.",
                    "x = %s" % exact(answer),
                    ["%s = %d/x" % (func(f, a), size),
                     "x = %d ÷ %s = %s" % (size, exact((k, n)),
                                            exact(answer))], fig)


def lengths(rng):
    def make(r):
        rows = [(r.choice((("sin", 30), ("cos", 60))), 2 * r.randint(2, 12)),
                (r.choice((("sin", 60), ("cos", 30))), 2 * r.randint(2, 12)),
                (r.choice((("sin", 45), ("cos", 45))), 2 * r.randint(2, 12)),
                (r.choice((("sin", 30), ("cos", 60), ("sin", 45),
                           ("cos", 45))), r.randint(3, 12))]
        need(len({size for _, size in rows}) == 4)
        return [(*p, size) for p, size in rows]

    rows = chosen(rng, [("sin", 30, 10), ("sin", 60, 12), ("cos", 45, 8),
                        ("sin", 30, 7)], make)
    looks = [facing(rng, way) for way in ((0, False), (0, True), (2, False),
                                          (0, False))]
    return [side_question(*row, look) for row, look in zip(rows[:3], looks)
            ] + [slope_question(*rows[3], looks[3])]


def areas(rng):
    side = chosen(rng, 8, lambda r: 2 * r.randint(2, 12))
    across = chosen(rng, 10, lambda r: 2 * r.randint(2, 12))
    half = side // 2
    height, area = "%d√3" % half, "%d√3" % (half * half)
    edge = exact((F(across, 2), 2))
    cm = "%d cm" % side
    n = "ABCD"
    return [
        question("exact_height", [
            "An equilateral triangle has sides of %s." % cm,
            "Find its height exactly."], "%s cm" % height,
                 ["%d × sin(60°) = %d × √3/2 = %s" % (side, side, height)],
                 equilateral(n, cut=True, right=True, dashed=True,
                             sides={"AB": cm})),
        question("exact_area", [
            "An equilateral triangle has sides of %s." % cm,
            "Find its area exactly."], "%s cm²" % area,
                 ["The height is %s cm." % height,
                  "1/2 × %d × %s = %s" % (side, height, area)]),
        question("side_from_diagonal", [
            "The diagonal of a square is %d cm." % across,
            "Find the length of a side exactly."], "%s cm" % edge,
                 ["%d × sin(45°) = %d × √2/2 = %s" % (across, across, edge)],
                 square(n, cut=True, sides={"AC": "%d cm" % across})),
        question("square_measures", [
            "The diagonal of a square is %d cm." % across,
            "Find its perimeter and its area exactly."],
                 "The perimeter is %s cm. The area is %d cm²." % (
                     exact((F(2 * across), 2)), across * across // 2),
                 ["Each side is %s cm." % edge,
                  "4 × %s = %s and (%s)² = %d" % (
                      edge, exact((F(2 * across), 2)), edge,
                      across * across // 2)])]


# ---- Practice --------------------------------------------------------

THINGS = (
    ("A ladder is %d m long. It leans on a wall at %d° to level ground.",
     "How high up the wall does it reach? Give an exact answer."),
    ("A kite is on a straight string %d m long. The string is at %d° to "
     "level ground.", "How high is the kite? Give an exact answer."),
    ("A straight ramp is %d m long. It slopes at %d° to level ground.",
     "How high does the ramp rise? Give an exact answer."),
)


def practice(rng):
    def make(r):
        f, a = r.choice((("sin", 60), ("cos", 30), ("sin", 45), ("cos", 45),
                         ("tan", 30), ("tan", 60)))
        u, v = r.choice([(p, q) for p in SURDS for q in SURDS if p != q
                         and value(p)[1] == value(q)[1]])
        thing = r.choice(THINGS)
        slope = r.choice((30,) if thing is THINGS[2] else (45, 60))
        return (f, a), (u, v, r.randint(2, 6)), thing, (
            2 * r.randint(2, 6) if thing is THINGS[0] else
            2 * r.randint(4, 20)), slope

    (f, a), (u, v, k), thing, size, slope = chosen(
        rng, (("cos", 30), (("sin", 60), ("cos", 30), 2), THINGS[0], 6, 60),
        make)
    product = combined(u, v, "×", k)
    text = "%s × %s" % (func(*u, times=k), func(*v))
    product["prompt"] = ["Work out %s." % text]
    product["expression"] = product["prompt"][0]
    g, b, close = chosen(rng, ("sin", 45, "0.707"), lambda r: r.choice((
        ("sin", 45, "0.707"), ("cos", 45, "0.71"), ("sin", 60, "0.866"),
        ("cos", 30, "0.87"), ("tan", 60, "1.732"), ("tan", 30, "0.577"))))
    who = person(rng)
    answer = scale(SIN[slope], size)
    return [
        question("find_theta", [
            "%s = %s, and θ is from 0° to 90°." % (func(f, "θ"),
                                                   exact(value((f, a)))),
            "Find θ."], "θ = %d°" % a,
                 ["Use half %s." % ("a square" if a == 45 else
                                    "an equilateral triangle")]),
        product,
        question("exact_context", [thing[0] % (size, slope), thing[1]],
                 "%s m" % exact(answer),
                 ["%d × sin(%d°) = %d × %s = %s" % (
                     size, slope, size, exact(SIN[slope]), exact(answer))],
                 None, sloping(slope, opposite="height",
                               hypotenuse="%d m" % size)),
        question("rounded_value", [
            "%s needs an exact length, and uses %s for %s." % (
                who, close, func(g, b)),
            "Explain why this is wrong. Write %s exactly." % func(g, b)],
                 "%s is rounded, so the length would not be exact. %s = %s"
                 % (close, func(g, b), exact(value((g, b)))),
                 ["Keep the root until the end."])]


# ---- Explain why it always works -------------------------------------

def always(rng):
    x = chosen(rng, "x", lambda r: r.choice("xykn"))
    legs = chosen(rng, ("x", "y", "r"), lambda r: r.choice((
        ("x", "y", "r"), ("y", "x", "r"), ("n", "k", "r"), ("k", "n", "r"),
        ("h", "k", "r"), ("k", "h", "r"))))
    u, w, z = legs                       # opposite, adjacent, hypotenuse
    tilt = chosen(rng, 35, lambda r: r.choice((32, 35, 38, 52, 55)))
    look, second = facing(rng), facing(rng, (0, True))
    return [
        question("any_square", [
            "A square has sides of length %s." % x,
            "Use its diagonal to show that sin(45°) = 1/√2."],
                 "The diagonal is %s√2, so sin(45°) = %s/(%s√2) = 1/√2." % (
                     x, x, x),
                 ["%s² + %s² = 2%s²" % (x, x, x)], None,
                 square("ABCD", cut=True, right=True, sides={
                     "AB": x, "BC": x, "AC": x + "√2"})),
        question("any_triangle", [
            "An equilateral triangle has sides of length 2%s." % x,
            "Find its height. Use it to show that cos(30°) = √3/2."],
                 "The height is %s√3, so cos(30°) = %s√3/(2%s) = √3/2." % (
                     x, x, x),
                 ["(2%s)² − %s² = 3%s²" % (x, x, x)], None,
                 equilateral("ABCD", cut=True, right=True, sides={
                     "AB": "2" + x, "BD": x, "AD": x + "√3"})),
        question("explain_swap", ["sin(θ) = cos(90° − θ)",
                                  "Use the triangle to explain why."],
                 "The side opposite θ is adjacent to 90° − θ. Both fractions "
                 "are this side divided by the hypotenuse.",
                 ["The two shorter sides swap roles when the angle changes."],
                 sloping(tilt, label="θ", other="90° − θ", **look)),
        question("prove_identity", ["sin²(θ) + cos²(θ) = 1",
                                    "Use Pythagoras to prove this."],
                 "%s²/%s² + %s²/%s² = (%s² + %s²)/%s² = %s²/%s² = 1" % (
                     u, z, w, z, u, w, z, z, z),
                 ["sin(θ) = %s/%s and cos(θ) = %s/%s" % (u, z, w, z),
                  "%s² + %s² = %s²" % (u, w, z)],
                 sloping(tilt, opposite=u, adjacent=w, hypotenuse=z,
                         label="θ", **second))]


BUILDERS = (two_forms, combine, squares, lengths, areas, practice, always)

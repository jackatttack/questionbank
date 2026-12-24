"""Exact trigonometric values v1, stages 1 to 18: where the values come from.

Role: generate · Part of: questionbank/trigonometry · Pure

This is also the ladder's public face: KEY, TOPIC and sections(seed). Built to
docs/TRIG_EXACT_VALUES.txt. Exact arithmetic, lengths and proof, stages 19 to
25, are in exact_trig_higher.py. A builder is called with rng None for Set A.

The two first shapes always have sides of 2 and 1, because those lengths are
what a student remembers. Fresh sets change letters, directions, which values
are asked for, and every wrong claim.
"""

from . import exact_trig_higher
from . import exact_trig_plan as plan
from . import ladder_kit
from .exact_trig_work import (
    ANGLES, VALUES, equilateral, exact, from_triangle, func,
    half_square, half_triangle, listed, radius, square, value_table)
from .probability_work import chosen, need
from .transform_work import asker


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)

FOURS = ("ABCD", "PQRS", "EFGH", "JKLM", "RSTU", "KLMN")
STUDENTS = ("Sam", "Jo", "Kai", "Priya", "Leah", "Tom")


def letters(rng, authored="ABCD"):
    return authored if rng is None else rng.choice(FOURS)


def person(rng, authored="Sam"):
    return authored if rng is None else rng.choice(STUDENTS)


def facing(rng, authored=(0, False)):
    """How a triangle is turned."""
    turn, flip = authored if rng is None else (
        rng.randrange(4), rng.random() < .5)
    return dict(turn=turn, flip=flip)


def mirror(rng):
    return dict(flip=rng is not None and rng.random() < .5)


# ---- A. Half an equilateral triangle ---------------------------------

def equal_sides(rng):
    n = a, b, c, d = letters(rng)
    whole, half = a + b + c, "%s is the midpoint of %s" % (d, b + c)
    given = "%s is an equilateral triangle." % whole
    return [
        question("equal_sides", [given + " %s = 2." % (a + b),
                                 "Write the lengths of %s and %s." % (
                                     a + c, b + c)],
                 "%s = 2 and %s = 2" % (a + c, b + c),
                 ["All three sides are equal."],
                 equilateral(n, sides={a + b: "2"})),
        question("equal_angles", [given, "Find the size of each angle. Give "
                                  "a reason."],
                 "60° each. The three angles are equal.",
                 ["180° ÷ 3 = 60°"], equilateral(n)),
        question("midpoint_halves", ["%s, and %s = 2." % (half, b + c),
                                     "Write the lengths of %s and %s." % (
                                         b + d, d + c)],
                 "%s = 1 and %s = 1" % (b + d, d + c),
                 ["The midpoint cuts %s into two equal parts." % (b + c)],
                 equilateral(n, dot=True)),
        question("congruent_halves", [
            given + " %s." % half, "Explain why triangles %s and %s are "
            "congruent." % (a + b + d, a + c + d)],
                 "%s = %s, %s = %s, and %s is in both triangles. All three "
                 "sides match (SSS)." % (a + b, a + c, b + d, c + d, a + d),
                 ["So the two angles at %s are equal." % d,
                  "They add to 180°, so each one is 90°."],
                 equilateral(n, cut=True, base_marks=True),
                 equilateral(n, cut=True, base_marks=True, right=True))]


def cut_in_half(rng):
    n = a, b, c, d = letters(rng)
    fig = equilateral(n, cut=True, right=True, base_marks=True,
                      sides={a + b: "2"}, above=True)
    who = person(rng)
    whole, half = a + b + c, a + b + d
    return [
        question("half_angle", "Find angle %s." % (b + a + d), "30°",
                 ["%s cuts the 60° angle at %s in half." % (a + d, a)], fig),
        question("half_angle", "Find angle %s." % (d + a + c), "30°",
                 ["The two halves are congruent."], fig),
        question("half_angles_all", "Write the three angles of triangle %s."
                 % half, "30°, 60° and 90°",
                 ["30° + 60° + 90° = 180°"], fig),
        question("half_sides_wrong", [
            "%s says triangle %s has three equal sides, because triangle %s "
            "does." % (who, half, whole), "Explain why %s is wrong." % who],
                 "%s = 2, but %s is half of %s, so %s = 1." % (
                     a + b, b + d, b + c, b + d),
                 ["%s is the hypotenuse, so it is the longest side." % (
                     a + b)], fig)]


def find_height(rng):
    n = a, b, c, d = letters(rng)
    sides = {a + b: "2", b + d: "1"}
    fig = equilateral(n, cut=True, right=True, sides={**sides, a + d: "h"},
                      above=True)
    close, square_, places = chosen(
        rng, ("1.73", "2.9929", 2), lambda r: r.choice((
            ("1.73", "2.9929", 2), ("1.7", "2.89", 1),
            ("1.732", "2.999824", 3))))
    who = person(rng)
    return [
        question("name_hypotenuse", "Which side of triangle %s is the "
                 "hypotenuse? Write its length." % (a + b + d),
                 "%s = 2" % (a + b), ["It is opposite the right angle."],
                 fig),
        question("height_equation", "Use Pythagoras in triangle %s to write "
                 "an equation for h. Do not solve it." % (a + b + d),
                 "h² + 1² = 2²", ["The hypotenuse is 2."], fig),
        question("height_exact", "Find h². Then write h exactly.",
                 "h² = 3, so h = √3", ["h² = 4 − 1 = 3"], fig,
                 equilateral(n, cut=True, right=True,
                             sides={**sides, a + d: "√3"})),
        question("height_rounded", [
            "%s writes h = %s." % (who, close),
            "Is this exact? Give a reason."],
                 "No. %s² = %s, not 3." % (close, square_),
                 ["%s is √3 rounded to %d decimal place%s." % (
                     close, places, "" if places == 1 else "s")], fig)]


def one_look(rng, angle, authored):
    """The same triangle, seen from its 30° or its 60° angle."""
    n = letters(rng)
    a, b, d = n[0], n[1], n[3]
    marked = (b + a + d) if angle == 30 else (a + b + d)
    fig = half_triangle((a, b, d), {a + b: "2", b + d: "1", a + d: "√3"},
                        [(marked, "%d°" % angle)], above=True,
                        **facing(rng, authored))
    short, long_ = "%s = 1" % (b + d), "%s = √3" % (a + d)
    return n, fig, (short, long_) if angle == 30 else (long_, short)


def role(name, angle, answer, why, fig):
    ask = ("Name the hypotenuse. Write its length." if name == "hypotenuse"
           else "Name the %s side for the %d° angle. Write its length." % (
               name, angle))
    return question("role_and_length", ask, answer, [why], fig)


def three_values(angle, fig, *more):
    lines = ["%s = %s" % (func(f, angle), from_triangle(f, angle))
             for f in VALUES]
    return question("write_three", "Use the triangle to write %s." % listed(func(f, angle) for f in VALUES),
                    listed(lines),
                    ["sin is opposite ÷ hypotenuse, cos is adjacent ÷ "
                     "hypotenuse, tan is opposite ÷ adjacent.", *more], fig)


def look_from_30(rng):
    n, fig, (opposite, adjacent) = one_look(rng, 30, (0, False))
    return [
        role("opposite", 30, opposite, "It does not touch the 30° angle.",
             fig),
        role("adjacent", 30, adjacent, "It touches the 30° angle, and it is "
             "not the hypotenuse.", fig),
        role("hypotenuse", 30, "%s = 2" % (n[0] + n[1]),
             "It is opposite the right angle.", fig),
        three_values(30, fig)]


def look_from_60(rng):
    n, fig, (opposite, adjacent) = one_look(rng, 60, (0, False))
    top = n[0] + n[1]
    return [
        role("opposite", 60, opposite, "It does not touch the 60° angle.",
             fig),
        role("adjacent", 60, adjacent, "It touches the 60° angle, and it is "
             "not the hypotenuse.", fig),
        question("same_hypotenuse", [
            "The marked angle changes from 60° to 30°.",
            "Which side is still the hypotenuse? Give a reason."],
                 "%s. It is still opposite the right angle." % top,
                 ["The two shorter sides swap: opposite becomes adjacent."],
                 fig),
        three_values(60, fig, "tan(60°) = √3/1 = √3")]


def swap_angle(rng):
    n = letters(rng)
    a, b, d = n[0], n[1], n[3]
    fig = half_triangle(
        (a, b, d), {a + b: "2", b + d: "1", a + d: "√3"},
        [(b + a + d, "30°"), (a + b + d, "60°")], above=True, **facing(rng))
    who = person(rng)
    f, first = chosen(rng, ("sin", 30), lambda r: (
        r.choice(("sin", "cos")), r.choice((30, 60))))
    other = 90 - first
    side = {("sin", 30): "opposite", ("sin", 60): "opposite",
            ("cos", 30): "adjacent", ("cos", 60): "adjacent"}[f, first]
    length = {("sin", 30): ("1", "√3"), ("sin", 60): ("√3", "1"),
              ("cos", 30): ("√3", "1"), ("cos", 60): ("1", "√3")}[f, first]
    return [
        question("equal_values", "Explain why sin(30°) = cos(60°).",
                 "Both are %s/%s = 1/2." % (b + d, a + b),
                 ["%s is opposite 30° and adjacent to 60°." % (b + d)], fig),
        question("equal_values", "Explain why cos(30°) = sin(60°).",
                 "Both are %s/%s = √3/2." % (a + d, a + b),
                 ["%s is adjacent to 30° and opposite 60°." % (a + d)], fig),
        question("tan_product", "Work out tan(30°) × tan(60°).", "1",
                 ["1/√3 × √3 = 1"], fig),
        question("swap_mistake", [
            "%s says %s = %s, because the triangle is the same." % (
                who, func(f, first), func(f, other)),
            "Use the triangle to explain why %s is wrong." % who],
                 "The %s side changes from %s to %s, so the values are "
                 "different." % (side, *length),
                 ["%s = %s but %s = %s" % (
                     func(f, first), from_triangle(f, first),
                     func(f, other), from_triangle(f, other))], fig)]


# ---- B. Half a square ------------------------------------------------

def split_square(rng):
    n = a, b, c, d = letters(rng)
    look = mirror(rng)
    fig = square(n, cut=True, sides={a + b: "1"}, above=True, **look)
    half = a + b + c
    return [
        question("square_facts", "Write the length of %s and the size of "
                 "angle %s." % (b + c, half),
                 "%s = 1 and angle %s = 90°" % (b + c, half),
                 ["A square has four equal sides and four right angles."],
                 fig),
        question("square_isosceles", "Explain why triangle %s is isosceles."
                 % half, "%s = %s, so two of its sides are equal." % (
                     a + b, b + c),
                 ["They are both sides of the square."], fig),
        question("square_angles", "Find angles %s and %s." % (
            b + a + c, a + c + b), "45° each",
                 ["(180° − 90°) ÷ 2 = 45°"], fig),
        question("square_diagonal", "Find the length of %s exactly." % (
            a + c), "%s = √2" % (a + c), ["%s² = 1² + 1² = 2" % (a + c)], fig,
                 square(n, cut=True, right=True, sides={
                     a + b: "1", b + c: "1", a + c: "√2"}, **look))]


def look_from_45(rng):
    n = letters(rng)
    a, b, c = n[:3]
    fig = half_square((a, b, c), {a + b: "1", b + c: "1", a + c: "√2"},
                      [(b + a + c, "45°")], above=True, **facing(rng))
    ask = "Use the triangle to write %s."
    return [
        question("write_value", ask % "sin(45°)", "1/√2",
                 ["opposite ÷ hypotenuse"], fig),
        question("write_value", ask % "cos(45°)", "1/√2",
                 ["adjacent ÷ hypotenuse"], fig),
        question("write_value", ask % "tan(45°)", "1", ["1/1 = 1"], fig),
        question("equal_legs", "Explain why sin(45°) = cos(45°).",
                 "The opposite and adjacent sides are both 1.",
                 ["Both are divided by the same hypotenuse."], fig)]


def bigger_square(rng):
    n = a, b, c, d = letters(rng)
    k = chosen(rng, 3, lambda r: r.randint(2, 9))
    change, word = chosen(rng, ("Doubling", "doubles"), lambda r: r.choice((
        ("Doubling", "doubles"), ("Halving", "halves"))))
    who, look = person(rng), mirror(rng)
    fig = square(n, cut=True, sides={a + b: str(k)}, above=True, **look)
    given = "Use triangle %s to find %s."
    return [
        question("bigger_diagonal", [
            "A square of side 1 has a diagonal of √2. This square has sides "
            "%d times as long." % k,
            "Write the length of %s exactly." % (a + c)],
                 "%s = %d√2" % (a + c, k),
                 ["Every length is %d times as long." % k,
                  "%d² + %d² = %d and (%d√2)² = %d" % (
                      k, k, 2 * k * k, k, 2 * k * k)], fig,
                 square(n, cut=True, right=True, sides={
                     a + b: str(k), b + c: str(k), a + c: "%d√2" % k},
                     **look)),
        question("write_value", given % (a + b + c, "sin(45°)"), "1/√2",
                 ["%d/(%d√2) = 1/√2" % (k, k)], fig),
        question("write_value", given % (a + b + c, "tan(45°)"), "1",
                 ["%d/%d = 1" % (k, k)], fig),
        question("size_mistake", [
            "%s says: \"%s every side of a triangle %s sin(45°).\"" % (
                who, change, word), "Explain why %s is wrong." % who],
                 "The opposite side and the hypotenuse change by the same "
                 "scale factor, so the fraction stays the same.",
                 ["sin(45°) = 1/√2 for a square of any size."], fig)]


# ---- C. Zero and ninety degrees --------------------------------------

def hypotenuse_of_one(rng):
    first, second = chosen(rng, (30, 60), lambda r: tuple(
        r.sample((30, 45, 60), 2)))

    def spot(angle):
        return question(
            "unit_point", ["The angle at O is %d°." % angle,
                           "Write the coordinates of P exactly."],
            "(%s, %s)" % (from_triangle("cos", angle),
                          from_triangle("sin", angle)),
            ["The x-coordinate is cos(%d°)." % angle,
             "The y-coordinate is sin(%d°)." % angle],
            radius(angle, drop=True, long=True))

    return [
        question("part_as_trig", "Write the length OD using cos.",
                 "OD = cos(%d°)" % first,
                 ["cos(%d°) = OD/OP = OD/1" % first],
                 radius(first, drop=True, across=True, long=True)),
        question("part_as_trig", "Write the length PD using sin.",
                 "PD = sin(%d°)" % first,
                 ["sin(%d°) = PD/OP = PD/1" % first],
                 radius(first, drop=True, up=True, long=True)),
        spot(first), spot(second)]


def endpoints(rng):
    order = chosen(rng, (0, 90), lambda r: tuple(r.sample((0, 90), 2)))
    swap = rng is not None and rng.random() < .5
    axis = {0: "x-axis", 90: "y-axis"}
    at = {0: "(1, 0)", 90: "(0, 1)"}
    rows = []
    for angle in order:
        names = ("sin", "cos") if swap else ("cos", "sin")
        rows += [
            question("draw_radius", [
                "The angle is %d°, so P is on the positive %s." % (
                    angle, axis[angle]),
                "Draw OP. Write the coordinates of P."], at[angle],
                     ["OP is 1 long and lies along the %s." % axis[angle]],
                     radius(), radius(angle, long=True)),
            question("read_endpoint", [
                "At %d°, P is on the positive %s." % (angle, axis[angle]),
                "Write %s and %s." % tuple(func(f, angle) for f in names)],
                     "%s = %s and %s = %s" % tuple(
                         part for f in names for part in (
                             func(f, angle), exact(VALUES[f][angle]))),
                     ["P is %s." % at[angle]])]
    return rows


def tan_at_the_ends(rng):
    who = person(rng)
    reason = chosen(rng, 0, lambda r: r.randrange(3))
    claim = ("tan(90°) = 0, because cos(90°) = 0",
             "tan(90°) = 1, because sin(90°) = 1",
             "tan(90°) = 0, because 1 ÷ 0 = 0")[reason]
    return [
        question("tan_from_parts", [
            "At 45°, sin(45°) = cos(45°).", "Find tan(45°)."], "1",
                 ["A number divided by itself is 1."], radius(45, drop=True)),
        question("tan_from_parts", [
            "sin(0°) = 0 and cos(0°) = 1.", "Find tan(0°)."], "0",
                 ["0/1 = 0"], radius(0)),
        question("tan_undefined", [
            "sin(90°) = 1 and cos(90°) = 0.",
            "Write tan(90°) as a division. Explain what goes wrong."],
                 "1 ÷ 0. You cannot divide by 0, so tan(90°) is undefined.",
                 ["No number times 0 makes 1."], radius(90)),
        question("tan_mistake", ["%s says %s." % (who, claim),
                                 "Explain the mistake."],
                 "cos(90°) = 0 goes under the fraction line. You cannot "
                 "divide by 0, so tan(90°) is undefined.",
                 ["tan(90°) has no value, not even 0."])]


# ---- D. Remember and use ---------------------------------------------

def complete_drawing(rng):
    first, second, third, fourth = chosen(
        rng, ("PQRS", "EFGH", "KLMN", "RSTU"),
        lambda r: tuple(r.sample(FOURS, 4)))
    a, b, c, d = first
    e, f, g, h = second
    k, l, m, _ = third
    t, u, w = fourth[0], fourth[1], fourth[3]
    who = person(rng)
    turns = [facing(rng, way) for way in ((0, True), (2, False), (1, False),
                                          (3, False))]
    size = {k + l: "1", l + m: "1"}
    long_sides = {t + u: "2", u + w: "1", t + w: "√3"}
    return [
        question("missing_height", [
            "%s is an equilateral triangle with sides of 2." % (a + b + c),
            "Find the length of %s exactly." % (a + d)],
                 "%s = √3" % (a + d), ["%s² = 2² − 1² = 3" % (a + d)],
                 equilateral(first, cut=True, right=True,
                             sides={a + b: "2", b + d: "1"}, **turns[0])),
        question("missing_halves", [
            "%s is an equilateral triangle. %s cuts it in half." % (
                e + f + g, e + h),
            "Find angles %s and %s." % (f + e + h, g + e + h)], "30° each",
                 ["60° ÷ 2 = 30°"],
                 equilateral(second, cut=True, right=True, **turns[1])),
        question("missing_square", [
            "The square has sides of 1.",
            "Find the length of %s exactly. Then find angles %s and %s." % (
                k + m, l + k + m, k + m + l)],
                 "%s = √2, and both angles are 45°" % (k + m),
                 ["1² + 1² = 2"],
                 square(third, cut=True, right=True, **turns[2])),
        question("repair_angle", [
            "%s has marked the 30° angle in the wrong place." % who,
            "Where should it be? Give a reason."],
                 "At %s, opposite the side of 1. The smallest angle is "
                 "opposite the shortest side." % t,
                 ["The angle at %s is 60°." % u],
                 half_triangle((t, u, w), long_sides, [(t + u + w, "30°")],
                               **turns[3]),
                 half_triangle((t, u, w), long_sides, [(u + t + w, "30°"),
                                                       (t + u + w, "60°")],
                               **turns[3]))]


def from_memory(rng):
    n = letters(rng)
    a, b, c, d = n
    pairs = chosen(rng, (("sin", 60), ("cos", 30)), lambda r: tuple(
        r.sample([(f, x) for f in VALUES for x in (30, 60)], 2)))
    last = chosen(rng, ("sin", "tan"), lambda r: tuple(
        r.sample(list(VALUES), 2)))

    def read(asked, shape):
        return question(
            "from_drawing", ["Sketch half of %s." % shape,
                             "Use it to write %s and %s exactly." % tuple(
                                 func(*p) for p in asked)],
            " and ".join("%s = %s" % (func(*p), from_triangle(*p))
                         for p in asked),
            ["Label all three sides first."])

    return [
        question("draw_half", [
            "Draw an equilateral triangle with sides of 2. Cut it into two "
            "right-angled triangles.",
            "Label the sides and angles of one of them."],
                 "The sides are 1, √3 and 2. The angles are 30°, 60° and 90°.",
                 ["The height is √3, because 2² − 1² = 3."], None,
                 equilateral(n, cut=True, right=True, sides={
                     a + b: "2", b + d: "1", a + d: "√3"}, angles=[
                         (a + b + d, "60°")])),
        read(pairs, "an equilateral triangle"),
        question("draw_square", [
            "Draw a square with sides of 1. Cut it into two right-angled "
            "triangles.", "Label the sides and angles of one of them."],
                 "The sides are 1, 1 and √2. The angles are 45°, 45° and 90°.",
                 ["The diagonal is √2, because 1² + 1² = 2."], None,
                 square(n, cut=True, right=True, sides={
                     a + b: "1", b + c: "1", a + c: "√2"})),
        read([(f, 45) for f in last], "a square")]


def complete_table(rng):
    given = [] if rng is None else [
        (f, rng.choice(ANGLES[:4] if f == "tan" else ANGLES))
        for f in VALUES]
    fig = value_table(given)

    def row(name, why):
        return question("complete_row", "Complete the %s row." % name,
                        ", ".join(from_triangle(name, a) for a in ANGLES),
                        [why], fig)

    return [
        row("sin", "The values go up from 0 to 1."),
        row("cos", "The values go down from 1 to 0."),
        row("tan", "Divide sin by cos. You cannot divide by 0."),
        question("compare_rows", "Compare the sin row with the cos row. What "
                 "do you notice? Explain why it happens.",
                 "They have the same values in reverse order. The side "
                 "opposite one angle is adjacent to the other.",
                 ["sin(30°) = cos(60°), and 30° + 60° = 90°."], fig)]


def recall(rng):
    def make(r):
        inner = [(f, a) for f in VALUES for a in (30, 45, 60)]
        ends = [("sin", 0), ("cos", 90), ("cos", 0), ("sin", 90),
                ("tan", 0)]
        r.shuffle(inner)
        r.shuffle(ends)
        groups = [inner[:3], inner[3:6], inner[6:]]
        need(all(len({from_triangle(*p) for p in g}) > 1 for g in groups))
        return groups + [ends[:4]]

    groups = chosen(rng, [
        [("sin", 30), ("cos", 60), ("tan", 45)],
        [("cos", 30), ("sin", 60), ("tan", 60)],
        [("sin", 45), ("cos", 45), ("tan", 30)],
        [("sin", 0), ("cos", 90), ("cos", 0), ("sin", 90)]], make)
    hints = {30: "half an equilateral triangle", 45: "half a square",
             60: "half an equilateral triangle"}
    return [question("recall_values", "Write %s." % listed(
        func(*p) for p in g), listed(
            "%s = %s" % (func(*p), from_triangle(*p)) for p in g),
        ["For 0° and 90°, use a hypotenuse of 1." if i == 3 else
         "Picture %s." % " or ".join(sorted({hints[a] for _, a in g}))])
            for i, g in enumerate(groups)]


BACKWARDS = [(f, a) for f in VALUES for a in ANGLES
             if (f, a) not in (("tan", 90), ("tan", 45))]


def reason_for(f, a):
    """How to see the angle that has this value."""
    if a in (0, 90):
        return "Use a hypotenuse of 1 on the %s-axis." % (
            "x" if a == 0 else "y")
    return "Use half %s." % ("a square" if a == 45
                             else "an equilateral triangle")


def backwards(rng):
    picks = chosen(rng, (("sin", 30), ("cos", 60), ("tan", 60)),
                   lambda r: distinct_angles(r))
    rows = [question("find_theta", ["%s = %s" % (
        func(f, "θ"), from_triangle(f, a)), "Find θ."], "θ = %d°" % a,
        [reason_for(f, a)]) for f, a in picks]
    pair = chosen(rng, ("cos", "sin"), lambda r: tuple(
        r.sample(("cos", "sin"), 2)))
    rows.append(question("equal_theta", [
        "%s = %s" % tuple(func(f, "θ") for f in pair),
        "Find θ. Explain your answer."],
        "θ = 45°. The opposite and adjacent sides are equal.",
        ["The triangle is half a square."]))
    return rows


def distinct_angles(rng):
    picks = tuple(rng.sample(BACKWARDS, 3))
    need(len({a for _, a in picks}) >= 2)
    return picks


def check_values(rng):
    def make(r):
        rows, right = [], [r.random() < .5 for _ in range(4)]
        need(0 < sum(right) < 4)
        used = r.sample([(f, a) for f in VALUES for a in (30, 45, 60)]
                        + [("sin", 0), ("cos", 90), ("tan", 0)], 3)
        for (f, a), true in zip(used, right):
            wrong = sorted({from_triangle(g, b) for g in VALUES
                            for b in (30, 45, 60)} - {from_triangle(f, a)})
            rows.append((f, a, from_triangle(f, a) if true
                         else r.choice(wrong)))
        pair = r.choice(SUMS)
        total = str(sum(VALUES[f][a][0] for f, a in pair))
        others = [t for t in ("0", "1", "2", "1/2", "3/2") if t != total]
        rows.append((pair, total if right[3] else r.choice(others)))
        return rows, r.sample(STUDENTS, 4)

    rows, who = chosen(rng, (
        [("sin", 60, "1/2"), ("cos", 45, "1/√2"), ("tan", 30, "√3"),
         ((("sin", 30), ("cos", 60)), "1")],
        ["Jo", "Sam", "Kai", "Priya"]), make)
    found = []
    for name, (f, a, claim) in zip(who, rows[:3]):
        true = from_triangle(f, a)
        verdict = "Yes" if claim == true else "No"
        found.append(question(
            "check_value", ["%s says %s = %s." % (name, func(f, a), claim),
                            "Is %s right? If not, correct it." % name],
            "%s. %s = %s" % (verdict, func(f, a), true), [reason_for(f, a)]))
    pair, claim = rows[3]
    parts = [from_triangle(*p) for p in pair]
    total = str(sum(VALUES[f][a][0] for f, a in pair))
    text = "%s + %s" % tuple(func(*p) for p in pair)
    found.append(question(
        "check_value", ["%s says %s = %s." % (who[3], text, claim),
                        "Is %s right? If not, correct it." % who[3]],
        "%s. %s = %s" % ("Yes" if claim == total else "No", text, total),
        ["%s + %s = %s" % (*parts, total)]))
    return found


SUMS = [(p, q) for i, p in enumerate(
    (("sin", 30), ("cos", 60), ("tan", 45), ("sin", 90), ("cos", 0),
     ("cos", 90), ("sin", 0)))
    for q in (("cos", 60), ("tan", 45), ("sin", 90), ("cos", 0), ("cos", 90),
              ("sin", 0))[i:] if p != q
        and VALUES[p[0]][p[1]][0] + VALUES[q[0]][q[1]][0] > 0]


# ---- The ladder ------------------------------------------------------

BUILDERS = (
    equal_sides, cut_in_half, find_height, look_from_30, look_from_60,
    swap_angle, split_square, look_from_45, bigger_square,
    hypotenuse_of_one, endpoints, tan_at_the_ends, complete_drawing,
    from_memory, complete_table, recall, backwards, check_values,
) + exact_trig_higher.BUILDERS


def sections(seed):
    yield from ladder_kit.vary(KEY, BUILDERS, plan.STAGES, seed,
                               plan.expected_form)

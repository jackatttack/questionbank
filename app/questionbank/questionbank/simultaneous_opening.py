"""Linear simultaneous equations, stages 1-16 (blocks A, B and C).

Role: generate · Part of: questionbank/simultaneous · Pure

Meaning, objects, the elimination method one decision at a time, then
fluency with negative answers and zero. Nothing here needs an equation to be
multiplied. link holds the cases that later questions come back to.
"""

from . import simultaneous_model as model
from .simultaneous_model import Equation, bracketed, number
from .simultaneous_work import (
    chosen, listed, matched, maths, need, note, question, rows, signed_term,
    solve_pair, texts, values, words, working)


def equations(*lines, **extra):
    return dict({"kind": "equations", "rows": list(lines)}, **extra)


def collections(look, *lines, **extra):
    """lines: ("xxy", "£12"). x is the square, y the circle."""
    return dict({"kind": "collections", "look": look,
                 "rows": [[items, total] for items, total in lines]}, **extra)


# ---- Block A: what is a solution? ------------------------------------

def s01_true(rng, link):
    u, v = link["case"]
    total = u + v
    line = "x + y = %d" % total
    first = chosen(rng, 3, lambda r: r.randint(1, total - 1))
    second = chosen(rng, (4, 5), lambda r: _near_miss(r, total))
    third = chosen(rng, 6, lambda r: r.randint(1, total - 1))
    claimed = chosen(rng, 5, lambda r: r.randint(1, total - 1))
    need(len({first, third, claimed}) == 3)
    another = 1 if claimed != 1 else 2
    figure = equations(line, above=True)
    return [
        question("test_pair", ["Does x = %d and y = %d make the equation true? Show "
                               "the calculation." % (first, total - first)],
                 "Yes. %d + %d = %d." % (first, total - first, total), (), figure),
        question("test_pair", ["Is (%d, %d) a solution? Explain your answer." % second],
                 "No. %d + %d = %d, not %d." % (*second, sum(second), total), (), figure),
        question("missing_value", ["Find the missing value in the solution (%d, □)." % third],
                 "(%d, %d)" % (third, total - third),
                 [maths("%d + %d = %d" % (third, total - third, total))], figure),
        question("another_pair", ["A student says the only solution is (%d, %d). Give a "
                                  "different solution to show why this is wrong."
                                  % (claimed, total - claimed)],
                 "For example (%d, %d)." % (another, total - another),
                 [words("Any other pair with a total of %d is correct." % total)], figure),
    ]


def _near_miss(r, total):
    x = r.randint(1, total - 2)
    y = total - x + r.choice((-1, 1))
    need(y > 0)
    return x, y


def s02_how_many(rng, link):
    total = sum(link["case"])
    line = "x + y = %d" % total
    start = chosen(rng, 0, lambda r: r.randint(0, 2))
    halves = chosen(rng, (2, 6), lambda r: tuple(sorted(r.sample(range(0, total), 2))))
    xs = list(range(start, start + 4))
    later = [total - 1, total, total + 1, total + 2]

    def table(inputs, filled):
        return {"kind": "graph_task", "table": {
            "x": [str(x) for x in inputs],
            "y": [number(total - x) if filled else None for x in inputs]}}

    def outputs(inputs):
        return ", ".join(number(total - x) for x in inputs)

    lines = [n + 0.5 for n in halves]
    return [
        question("pair_table", ["Complete the table for %s." % line], outputs(xs), (),
                 table(xs, False), table(xs, True)),
        question("pair_table", ["Continue the pattern for %s." % line], outputs(later),
                 [words("The solutions can include zero and negative numbers.")],
                 table(later, False), table(later, True)),
        question("pair_halves", ["%s. Find y when x = %.1f, and when x = %.1f."
                                 % (line, *lines)],
                 "%.1f and %.1f" % tuple(total - x for x in lines),
                 [maths("%.1f + %.1f = %d" % (x, total - x, total)) for x in lines]),
        question("pair_count", ["A student lists the pairs from (0, %d) to (%d, 0). They "
                                "say %s has exactly %d solutions."
                                % (total, total, line, total + 1),
                                "Is the student right if x and y can be any numbers? "
                                "Explain."],
                 "No. There are infinitely many solutions.",
                 [words("Every value of x has its own value of y."),
                  maths("y = %d - x" % total),
                  words("The %d pairs are only the solutions made from whole numbers that "
                        "are not negative." % (total + 1))]),
    ]


def s03_both(rng, link):
    u, v = link["case"]
    first, second = link["first"], link["second"]
    wrong = chosen(rng, 3, lambda r: r.choice([x for x in range(1, u + v) if x != u]))
    other = chosen(rng, (4, 4), lambda r: _second_only(r, second, (u, v)))
    start = chosen(rng, 0, lambda r: r.randint(max(0, u - 4), min(u, u + v - 4)))
    shared = equations(first.text(), second.text(), above=True)
    xs = list(range(start, start + 5))
    heads = ["x", "y", "x + y", "2x + y"]
    pairs = [(x, u + v - x) for x in xs]
    both = "%s and %s" % (first.text(), second.text())

    def table(filled):
        return {"kind": "grid_table", "heads": heads, "rows": [
            [x, y, x + y if filled else None, 2 * x + y if filled else None]
            for x, y in pairs], "focus": xs.index(u) if filled else None}

    one = wrong, u + v - wrong
    return [
        question("test_both", ["Test (%d, %d) in both equations. Which equation does it "
                               "satisfy?" % one], "The first equation only.",
                 [maths(first.tested(*one)), maths(second.tested(*one))], shared),
        question("test_both", ["Test (%d, %d) in both equations. Which equation does it "
                               "satisfy?" % other], "The second equation only.",
                 [maths(first.tested(*other)), maths(second.tested(*other))], shared),
        question("pair_search", ["Complete the table. Which pair makes %s true?" % both],
                 "(%d, %d)" % (u, v),
                 [words("It is the only row with totals %d and %d." % (first.c, second.c))],
                 table(False), table(True)),
        question("pair_adjust", ["Sam tries x = %d and y = %d. The first total is correct. "
                                 "The second total is 1 too small." % (u - 1, v + 1),
                                 "How can Sam make the second total 1 larger and keep the "
                                 "first total the same?"],
                 "Increase x by 1 and decrease y by 1. This gives x = %d and y = %d."
                 % (u, v),
                 [words("The first total changes by 1 - 1 = 0."),
                  words("The second total changes by 2 - 1 = 1.")], shared),
    ]


def _second_only(r, second, answer):
    x = r.randint(1, 8)
    y = second.c - 2 * x
    need(y > 0 and (x, y) != answer)
    return x, y


def s04_changed(rng, link):
    u, v = link["case"]
    square, circle = chosen(rng, (8, 3), lambda r: _different(r, (2, 9), (2, 6)))
    x, y = chosen(rng, (4, 5), lambda r: _different(r, (2, 7), (2, 9)))
    shop = ("xy", "£%d" % (u + v)), ("xyx", "£%d" % (2 * u + v))
    story = ("A notebook and a pencil cost £%d altogether. Two of the same notebooks and "
             "one pencil cost £%d altogether." % (u + v, 2 * u + v))
    low, high = square + circle, square + 3 * circle
    small, large = 2 * x + y, 4 * x + y
    return [
        question("objects_first", [story, "What does one notebook cost? How do you know?"],
                 "£%d. The only extra item is one notebook, and the total goes up by £%d."
                 % (u, u), [maths("%d - %d = %d" % (2 * u + v, u + v, u))],
                 collections("shop", *shop, extra=[1, 2])),
        question("objects_second", [story, "What does one pencil cost?"], "£%d" % v,
                 [maths("%d - %d = %d" % (u + v, u, v))], collections("shop", *shop)),
        question("objects_extra", ["A square and a circle have a total value of %d. A "
                                   "square and three circles have a total value of %d."
                                   % (low, high), "Find the value of one circle."],
                 "%d" % circle,
                 [words("The two extra circles are worth %d." % (2 * circle)),
                  maths("%d ÷ 2 = %d" % (2 * circle, circle))],
                 collections("shape", ("xy", str(low)), ("xyyy", str(high)))),
        question("objects_both", ["Two x counters and one y counter have a total of %d. "
                                  "Four x counters and one y counter have a total of %d."
                                  % (small, large), "Find the value of each counter."],
                 values(x, y),
                 [words("The two extra x counters are worth %d." % (2 * x)),
                  maths("2x = %d" % (2 * x)), maths("x = %d" % x),
                  maths("2(%d) + y = %d" % (x, small)), maths("y = %d" % y)],
                 collections("letter", ("xxy", str(small)), ("xxyxx", str(large)))),
    ]


def _different(r, first, second):
    p, q = r.randint(*first), r.randint(*second)
    need(p != q)
    return p, q


def s05_letters(rng, link):
    u, v = link["case"]
    first, second = link["first"], link["second"]
    meaning = "One notebook costs x pounds. One pencil costs y pounds."
    easy = chosen(rng, (Equation(3, 1, 17), Equation(1, 2, 14)), _small_columns)
    plain = chosen(rng, (Equation(3, 2, 19), Equation(5, 1, 20)), _small_columns)

    def swapped(e):
        return model.expression((e.b, "y"), (e.a, "x"))

    ask = ("Write these equations with the x terms, y terms and numbers in matching "
           "columns.")
    return [
        question("write_equation", [meaning, "Write an equation for a notebook and a "
                                    "pencil that cost £%d altogether." % (u + v)],
                 first.text(), [words("x is the price of a notebook, not the notebook.")],
                 collections("shop", ("xy", "£%d" % (u + v)))),
        question("write_equation", [meaning, "Write an equation for two notebooks and one "
                                    "pencil that cost £%d altogether." % (2 * u + v)],
                 second.text(), [words("Two notebooks cost 2 × x pounds.")],
                 {"kind": "columns", "rows": [[1, 1, first.c], [2, 1, second.c]],
                  "algebra": [first.stored(), None]},
                 {"kind": "columns", "rows": [[1, 1, first.c], [2, 1, second.c]],
                  "algebra": [first.stored(), second.stored()]}),
        question("organise_easy", [ask], "%s and %s" % (easy[0].text(), easy[1].text()), (),
                 equations(*["%s = %d" % (swapped(e), e.c) for e in easy], colour=True),
                 working([dict(row=e.stored(), colour=True) for e in easy])),
        question("organise_easy", [ask, "%d = %s" % (plain[0].c, swapped(plain[0])),
                                   "%s = %d" % (swapped(plain[1]), plain[1].c)],
                 "%s and %s" % (plain[0].text(), plain[1].text()), (), None, rows(*plain)),
    ]


def _small_columns(r):
    x, y = r.randint(1, 6), r.randint(1, 6)
    a, b, c, d = (r.randint(1, 5) for _ in range(4))
    need(a * d != b * c and (a, b) != (1, 1) and (c, d) != (1, 1) and a != c)
    return Equation.through(a, b, x, y), Equation.through(c, d, x, y)


# ---- Block B: making a variable disappear ----------------------------

def s06_match(rng):
    first = chosen(rng, (Equation(3, 2, 13), Equation(5, 2, 19)), matched())
    second = chosen(rng, (Equation(4, 3, 26), Equation(4, 5, 38)), matched("x"))
    third = chosen(rng, (Equation(2, 1, 11), Equation(3, -1, 9)),
                   matched(signs=(1, -1), sizes=(1, 1), kept=(2, 7)))
    last = chosen(rng, (Equation(2, 3, 16), Equation(3, 4, 23)), _tempting)
    size = last[0].b
    return [
        question("match", [e.text() for e in first], listed(*first, "y"), (), None,
                 rows(*first, under="y")),
        question("match", [e.text() for e in second], listed(*second, "x"), (), None,
                 rows(*second, under="x")),
        question("match", [e.text() for e in third], listed(*third, "y"),
                 [words("The coefficients are %+d and %+d." % (third[0].b, third[1].b))],
                 None, rows(*third, under="y")),
        question("match", [e.text() for e in last], "There is no matching pair.",
                 [words("%dy and %dx have the same number, but they contain different "
                        "letters." % (size, size))]),
    ]


def _tempting(r):
    """The same number in front of y above and x below."""
    size, a, b = r.randint(2, 6), r.randint(2, 7), r.randint(2, 7)
    x, y = r.randint(1, 6), r.randint(1, 6)
    need(a != size and b != size and a != b)
    first, second = Equation.through(a, size, x, y), Equation.through(size, b, x, y)
    need(model.determinant(first, second) and max(first.c, second.c) <= 60)
    return first, second


def s07_operation(rng):
    pairs = [
        chosen(rng, (Equation(5, 3, 31), Equation(2, 3, 16)), matched()),
        chosen(rng, (Equation(3, 4, 26), Equation(5, -4, 6)), matched(signs=(1, -1))),
        chosen(rng, (Equation(6, -2, 16), Equation(6, 3, 36)),
               matched("x", kept_signs=(-1, 1), xs=(2, 7))),
        chosen(rng, (Equation(4, -3, 11), Equation(7, -3, 26)),
               matched(signs=(-1, -1), kept=(2, 8), xs=(2, 7))),
    ]
    found = []
    for first, second in pairs:
        (unknown, signs), = model.matching(first, second).items()
        found.append(question(
            "operation", [first.text(), second.text()],
            "%s. The matching terms are %s." % (
                "Subtract" if signs == "same" else "Add", listed(first, second, unknown)),
            [words("They have %s signs." % ("the same" if signs == "same" else "opposite"))]))
    return found


def s08_disappear(rng, link):
    top, bottom = link["two"]
    plus, minus = link["three"]
    gone = chosen(rng, (Equation(7, 3, 34), Equation(2, 3, 14)),
                  matched(gap=lambda n: n > 1, test=lambda a, b, x, y: b.c != 0))
    right = model.combine(top, bottom, "-")
    both = model.combine(top, bottom, "+")
    added = model.combine(plus, minus, "+")
    taken = model.combine(plus, minus, "-")
    last = model.combine(*gone, "-")
    pair, pair3 = [top.text(), bottom.text()], [plus.text(), minus.text()]

    def crossed(first, second):
        return working(model.eliminate(first, second, "y", marks="strike", stop=True)
                       .lines[:4])

    return [
        question("check_step", pair + ["A student subtracts and gets", right.text(),
                                       "Are they correct?"], "Yes.",
                 [words("The y terms cancel."),
                  maths("%dx - %dx = %dx" % (top.a, bottom.a, right.a)),
                  maths("%d - %d = %d" % (top.c, bottom.c, right.c))],
                 None, crossed(top, bottom)),
        question("check_step", pair + ["Another student adds and gets", both.text(),
                                       "Have they eliminated a variable?"],
                 "No. The addition is correct, but both variables are still there.",
                 [words("Subtracting works:"), maths(right.text())]),
        question("check_step", pair3 + ["A student subtracts and writes",
                                        model.one_unknown(taken.a, "x", taken.c),
                                        "Explain the first mistake."],
                 "The y terms have opposite signs, so subtracting does not remove them.",
                 [words("Subtracting gives:"), maths(taken.text()),
                  words("Adding eliminates y:"), maths(added.text())],
                 None, crossed(plus, minus)),
        question("check_step", [gone[0].text(), gone[1].text(),
                                "A student subtracts and gets",
                                "%dx = %d" % (last.a, gone[0].c + gone[1].c),
                                "Have the y terms cancelled? Is the equation correct?"],
                 "The y terms have cancelled, but the numbers on the right were added. It "
                 "should be %s." % last.text(),
                 [maths("%d - %d = %d" % (gone[0].c, gone[1].c, last.c))],
                 None, crossed(*gone)),
    ]


def s09_first(rng, link):
    pairs = (
        (chosen(rng, (Equation(4, 1, 17), Equation(3, 1, 14)),
                matched(sizes=(1, 1), kept=(2, 8), gap=lambda n: n == 1)), "y"),
        (chosen(rng, (Equation(7, 2, 31), Equation(3, 2, 19)),
                matched(gap=lambda n: n > 1)), "y"),
        (link["three"], "y"),
        (chosen(rng, (Equation(2, 3, 19), Equation(2, 5, 29)),
                matched("x", gap=lambda n: n < -1)), "x"),
    )
    found = []
    for (first, second), unknown in pairs:
        way = model.eliminate(first, second, unknown, marks="strike", stop=True)
        kept = model.other(unknown)
        item = question("first_value", [first.text(), second.text()],
                        "%s = %s" % (kept, number(way.first_value)), way.steps, None,
                        working(way.lines))
        found.append(item)
    reverse = model.combine(pairs[3][0][1], pairs[3][0][0], "-")
    found[3]["teaching_steps"].append(words(
        "Subtracting the other way round gives %s, and the same answer."
        % reverse.text()))
    return found


def s10_other(rng, link):
    u, v = link["case"]
    top, bottom = link["two"]
    _, minus = link["three"]
    x, y = link["two_answer"]
    first = link["first"]

    def put(equation, known, value, letter):
        lines, answer = model.substitution(equation, known, value)
        return question("put_back", ["%s = %d" % (known, value), equation.text(),
                                     "Find %s." % letter],
                        "%s = %s" % (letter, number(answer)),
                        [maths(line) for line in lines], None, texts(*lines))

    joined = 10 * bottom.a + x
    need(joined != bottom.a * x)
    lines, _ = model.substitution(bottom, "x", x)
    return [
        put(first, "x", u, "y"),
        put(bottom, "x", x, "y"),
        put(minus, "y", y, "x"),
        question("put_back_error",
                 ["A student is solving", top.text(), bottom.text(),
                  "They find x = %d. They put it into the second equation and write" % x,
                  "%d + %s = %d" % (joined, model.term(bottom.b, "y"), bottom.c),
                  "Correct the mistake and find y. Check both values in the first "
                  "equation."],
                 "%dx means %d × x, so it is %d, not %d. y = %d"
                 % (bottom.a, bottom.a, bottom.a * x, joined, y),
                 [maths(line) for line in lines]
                 + [words("Check in the first equation:"), maths(top.tested(x, y, True))],
                 None, working([{"line": line} for line in lines]
                               + [{"check": top.tested(x, y, True)}])),
    ]


def s11_solve(rng, link):
    a = chosen(rng, (Equation(3, 1, 17), Equation(2, 1, 13)),
               matched(sizes=(1, 1), kept=(2, 7), gap=lambda n: n == 1))
    b = chosen(rng, (Equation(2, 3, 18), Equation(5, -3, 3)), matched(signs=(1, -1)))
    c = chosen(rng, (Equation(4, 5, 27), Equation(4, 2, 18)), _equal_values)
    return [
        solve_pair("solve", *a, "y", into=1, checks=True),
        solve_pair("solve", *b, "y", checks=True),
        solve_pair("solve", *c, "x", into=1, checks=True),
        solve_pair("solve", *link["signs"], "y", checks=True),
    ]


def _equal_values(r):
    size, p, q, t = (r.randint(2, 6), r.randint(2, 7), r.randint(1, 6), r.randint(2, 6))
    need(p - q > 1 and size not in (p, q))
    return Equation(size, p, (size + p) * t), Equation(size, q, (size + q) * t)


# ---- Block C: fluency, negatives and zero ----------------------------

def s12_choose(rng):
    many = lambda n: n > 1
    a = chosen(rng, (Equation(6, 2, 28), Equation(3, 2, 16)), matched(gap=many))
    b = chosen(rng, (Equation(3, 2, 23), Equation(2, -2, 2)), matched(signs=(1, -1)))
    c = chosen(rng, (Equation(3, 4, 26), Equation(3, 1, 11)), _hidden_one)
    d = chosen(rng, (Equation(2, 3, 18), Equation(5, 3, 27)),
               matched(gap=lambda n: n < -1))
    return [solve_pair("solve", *a, "y", into=1), solve_pair("solve", *b, "y"),
            solve_pair("solve", *c, "x", into=1), solve_pair("solve", *d, "y")]


def _hidden_one(r):
    size, p = r.randint(2, 6), r.randint(3, 7)
    x, y = r.randint(1, 6), r.randint(2, 6)
    return Equation.through(size, p, x, y), Equation.through(size, 1, x, y)


def s13_negative_first(rng, link):
    first, second = link["signs"]
    turned = link["turned"]
    c = chosen(rng, (Equation(5, 4, 5), Equation(2, 4, 14)),
               matched(gap=lambda n: n > 1, xs=(-5, -1), ys=(2, 7)))
    d = chosen(rng, (Equation(4, 3, 10), Equation(4, 1, 14)), _negative_y)
    way = model.eliminate(first, second, "y")
    sign = "Negative" if way.left.a < 0 else "Positive"
    return [
        solve_pair("first_sign", first, second, "y",
                   prompt=[first.text(), second.text(),
                           "Subtract the second equation from the first. Before solving, "
                           "predict the sign of the x coefficient. Now solve the pair."],
                   result="%s: %s. %s" % (
                       sign, way.left.text(), values(*way.solution))),
        solve_pair("solve_negative", *turned, "y"),
        solve_pair("solve_negative", *c, "y", into=1),
        solve_pair("solve_negative", *d, "x", into=1),
    ]


def _negative_y(r):
    size, p = r.randint(2, 6), r.randint(3, 6)
    x, y = r.randint(2, 6), r.randint(-4, -1)
    first, second = Equation.through(size, p, x, y), Equation.through(size, 1, x, y)
    need(first.c > 0 and second.c > 0)
    return first, second


def s14_negative_second(rng):
    many = lambda n: n > 1
    a = chosen(rng, (Equation(4, 1, 13), Equation(2, 1, 5)),
               matched(sizes=(1, 1), kept=(2, 8), gap=many, ys=(-6, -1)))
    b = chosen(rng, (Equation(5, 2, 19), Equation(3, 2, 9)),
               matched(gap=many, xs=(2, 7), ys=(-5, -1)))
    c = chosen(rng, (Equation(3, -2, 20), Equation(5, 2, 12)),
               matched(signs=(-1, 1), xs=(2, 7), ys=(-5, -1)))
    d = chosen(rng, (Equation(2, 5, 21), Equation(2, 3, 11)),
               matched("x", gap=many, xs=(-5, -1), ys=(2, 7)))
    return [solve_pair("solve_negative", *a, "y", into=1),
            solve_pair("solve_negative", *b, "y", into=1),
            solve_pair("solve_negative", *c, "y"),
            solve_pair("solve_negative", *d, "x", into=1)]


def s15_zero(rng):
    a = chosen(rng, (Equation(5, 2, 12), Equation(3, 2, 12)),
               matched(gap=lambda n: n > 1, xs=(0, 0), ys=(2, 9)))
    b = chosen(rng, (Equation(3, 4, 15), Equation(2, -4, 10)),
               matched(signs=(1, -1), xs=(2, 7), ys=(0, 0)))
    c = chosen(rng, (Equation(3, 1, -5), Equation(5, 1, -11)),
               matched(sizes=(1, 1), kept=(2, 7), gap=lambda n: n < -1,
                       xs=(-6, -2), ys=(1, 6), totals=(-1, -1)))
    d = chosen(rng, (Equation(4, 3, -17), Equation(2, 3, -13)),
               matched(gap=lambda n: n > 1, xs=(-5, -1), ys=(-5, -1), totals=(-1, -1)))
    return [
        solve_pair("solve_zero", *a, "y", into=1, checks=True),
        solve_pair("solve_zero", *b, "y", checks=True),
        solve_pair("solve_negative", *c, "y", checks=True),
        solve_pair("solve_negative", *d, "y", into=1, checks=True),
    ]


def s16_ways(rng):
    x, y = chosen(rng, (8, 4), lambda r: _larger_first(r))
    one, two = Equation(1, 1, x + y), Equation(1, -1, x - y)
    alex, priya = chosen(rng, (Equation(3, 2, 19), Equation(3, -2, 11)), _both_match)
    c = chosen(rng, (Equation(5, -2, 22), Equation(3, -2, 14)),
               matched(signs=(-1, -1), kept=(2, 8), gap=lambda n: n > 1,
                       xs=(2, 6), ys=(-4, -1)))
    d = chosen(rng, (Equation(4, 3, 1), Equation(-4, 5, 23)),
               matched("x", signs=(1, -1), sizes=(2, 6), xs=(-4, -1), ys=(2, 6)))
    p, q = model.solve(alex, priya)
    add, take = model.combine(alex, priya, "+"), model.combine(alex, priya, "-")
    return [
        question("two_ways", [one.text(), two.text(),
                              "Find a way to eliminate x. Find a different way to "
                              "eliminate y. Then solve the pair."],
                 "Subtract to eliminate x. Add to eliminate y. %s" % values(x, y),
                 [words("Subtracting:"), maths("2y = %d" % (2 * y)), maths("y = %d" % y),
                  words("Adding:"), maths("2x = %d" % (2 * x)), maths("x = %d" % x)]),
        question("two_methods", [alex.text(), priya.text(),
                                 "Alex adds the equations. Priya subtracts the second "
                                 "equation from the first.",
                                 "Who has chosen a method that works? Find the solution."],
                 "Both. %s" % values(p, q),
                 [words("Alex gets:"), maths(add.text()), maths("x = %s" % number(p)),
                  words("Priya gets:"), maths(take.text()), maths("y = %s" % number(q))]),
        solve_pair("sign_error", *c, "y", into=1,
                   prompt=[c[0].text(), c[1].text(),
                           "A student says, \u201cBoth equations contain a minus sign, so I "
                           "should add.\u201d",
                           "Explain the mistake and solve the pair."],
                   result="The matching terms are both %s, so their signs are the same. "
                          "Subtract. %s" % (signed_term(c[0].b, "y"),
                                            values(*model.solve(*c)))),
        solve_pair("solve_negative", *d, "x"),
    ]


def _larger_first(r):
    x, y = r.randint(4, 12), r.randint(2, 9)
    need(x - y > 1)
    return x, y


def _both_match(r):
    a, b = r.randint(2, 6), r.randint(2, 6)
    x, y = r.randint(2, 7), r.randint(1, 6)
    need(a != b and a * x > b * y)
    return Equation.through(a, b, x, y), Equation.through(a, -b, x, y)


BUILDERS = (
    s01_true, s02_how_many, s03_both, s04_changed, s05_letters, s06_match,
    s07_operation, s08_disappear, s09_first, s10_other, s11_solve, s12_choose,
    s13_negative_first, s14_negative_second, s15_zero, s16_ways)
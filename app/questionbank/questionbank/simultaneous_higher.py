"""Linear simultaneous equations, stages 32-40 (blocks H to K, Higher).

Role: generate · Part of: questionbank/simultaneous · Pure

Brackets, fractions and decimals, exact answers, graphs, how many solutions
there are, substitution, and problems where the second equation is hidden.
Arithmetic is kept in fractions, so no answer is ever rounded.
"""

from fractions import Fraction
from math import gcd

from . import simultaneous_model as model
from .simultaneous_model import Equation, at, expression, number, term
from .simultaneous_work import (
    LARGEST_TOTAL, chosen, matched, maths, need, note, question, scaled_both,
    solve_pair, texts, values, words, working)


# ---- Block H: more demanding algebra ---------------------------------

def prepared(code, shown, ready, unknown, how, **options):
    """Solve a pair after rewriting it. how says what was done first."""
    first, second = ready
    before = [words(how + ":"), maths(first.text()), maths(second.text())]
    return solve_pair(code, first, second, unknown, prompt=list(shown), before=before,
                      notes=[note(how)], **options)


def s32_brackets(rng):
    k, a, x, y = chosen(rng, (2, 3, 4, 5), lambda r: _bracket(r, 1))
    p, b, u, v = chosen(rng, (3, 2, 5, 3), lambda r: _bracket(r, -1))
    m, n, extra, s, t = chosen(rng, (4, 2, 1, 4, 3), _negative_bracket)
    j, i, w, z = chosen(rng, (2, 2, 3, 2), _two_brackets)
    one = Equation.through(k, k, x, y), Equation.through(a, k, x, y)
    two = Equation.through(p, -p, u, v), Equation.through(b, p, u, v)
    three = Equation.through(m, -n, s, t), Equation.through(1, n, s, t)
    four = Equation.through(j + 1, j * i, w, z), Equation.through(j + 1, -1, w, z)
    return [
        prepared("brackets", ("%d(x + y) = %d" % (k, one[0].c), one[1].text()), one, "y",
                 "Expand the bracket"),
        prepared("brackets", ("%d(x - y) = %d" % (p, two[0].c), two[1].text()), two, "y",
                 "Expand the bracket", into=1),
        prepared("brackets", ("%s - %d(y + %d) = %d" % (term(m, "x"), n, extra,
                                                        three[0].c - n * extra),
                              three[1].text()), three, "y",
                 "Expand the bracket and collect the numbers", into=1),
        prepared("brackets", ("%d(x + %dy) + x = %d" % (j, i, four[0].c),
                              "%d(x - y) + %s = %d" % (j + 1, term(j, "y"), four[1].c)),
                 four, "x", "Expand and collect", into=1),
    ]


def _bracket(r, sign):
    k, a = r.randint(2, 5), r.randint(2, 7)
    x, y = r.randint(2, 7), r.randint(1, 6)
    need(k != a and x != y and x + sign * y > 0)
    return k, a, x, y


def _negative_bracket(r):
    m, n, extra = r.randint(2, 6), r.randint(2, 5), r.randint(1, 4)
    x, y = r.randint(2, 7), r.randint(1, 5)
    need(m != n and m * x - n * (y + extra) > 0)
    return m, n, extra, x, y


def _two_brackets(r):
    j, i = r.randint(2, 4), r.randint(2, 3)
    x, y = r.randint(2, 6), r.randint(1, 5)
    need((j + 1) * x - y > 0 and j * i != j + 1)
    return j, i, x, y


def s33_fractions(rng):
    k, x, y = chosen(rng, (2, 6, 4), _one_fraction)
    p, q, u, v = chosen(rng, (2, 3, 6, 3), _two_fractions)
    tenths, s, t = chosen(rng, ((5, 3), 4, 4), _tenths)
    a, d, e, z = chosen(rng, (2, 3, 2, 5), _numerators)
    one = Equation(1, k, x + k * y), Equation(1, 1, x + y)
    two = Equation.through(q, p, u, v), Equation(1, -1, u - v)
    three = tuple(Equation.through(n, 10, s, t) for n in tenths)
    four = Equation(a, 1, (a + 1) * z), Equation(1, -1, 0)

    def decimal(n):
        return "%g" % (n / 10)

    return [
        prepared("fractions", ("x/%d + y = %s" % (k, number(Fraction(one[0].c, k))),
                               one[1].text()), one, "x",
                 "Multiply the first equation by %d" % k, into=1),
        prepared("fractions", ("x/%d + y/%d = %s" % (p, q, number(Fraction(two[0].c, p * q))),
                               two[1].text()), two, "y",
                 "Multiply the first equation by %d" % (p * q), scale=(1, p), into=1),
        prepared("decimals", tuple("%sx + y = %s" % (decimal(e.a), decimal(e.c))
                                   for e in three), three, "y",
                 "Multiply both equations by 10"),
        prepared("fractions", ("(%dx + y)/%d = %d" % (a, d, four[0].c // d),
                               "(x - y)/%d = 0" % e), four, "y",
                 "Multiply the first equation by %d and the second by %d" % (d, e), into=1),
    ]


def _one_fraction(r):
    k, times, y = r.randint(2, 5), r.randint(1, 5), r.randint(1, 7)
    need(k * times != y)
    return k, k * times, y


def _two_fractions(r):
    p, q = r.sample((2, 3, 4, 5), 2)
    x, y = p * r.randint(1, 5), q * r.randint(1, 4)
    need((p, q) not in ((2, 4), (4, 2)) and x > y and q * x + p * y <= 90)
    return p, q, x, y


def _tenths(r):
    a, b = r.sample((2, 3, 4, 5, 6, 7, 8), 2)
    need(a > b)
    return (a, b), r.randint(2, 9), r.randint(1, 8)


def _numerators(r):
    a, d, e = r.randint(2, 5), r.randint(2, 5), r.randint(2, 5)
    z = r.randint(2, 9)
    need(d != e and (a + 1) * z % d == 0)
    return a, d, e, z


def whole(value):
    return Fraction(value).denominator == 1


def s34_exact(rng):
    a = chosen(rng, (Equation(3, 1, 9), Equation(1, 1, 4)), _two_halves)
    b = chosen(rng, (Equation(4, 3, 14), Equation(4, 1, 8)), _fraction_second)
    c = chosen(rng, (Equation(2, 3, 4), Equation(5, 3, 2)), _negative_fraction)
    d = chosen(rng, (Equation(3, 2, 4), Equation(5, -3, 7), (3, 2)), _awkward)
    return [
        solve_pair("exact", *a, "y", into=1),
        solve_pair("exact", *b, "x", into=1),
        solve_pair("exact", *c, "y"),
        solve_pair("exact", *d[:2], "y", scale=d[2], checks=True),
    ]


def _two_halves(r):
    a, odd, more = r.randint(1, 5), 2 * r.randint(0, 4) + 1, 2 * r.randint(0, 4) + 1
    x, y = Fraction(odd, 2), Fraction(more, 2)
    first, second = Equation.through(a + 2, 1, x, y), Equation.through(a, 1, x, y)
    need(whole(first.c) and whole(second.c) and x != y)
    return Equation(a + 2, 1, int(first.c)), Equation(a, 1, int(second.c))


def _fraction_second(r):
    a, b, y, c = r.randint(3, 7), r.randint(3, 6), r.randint(1, 6), r.randint(1, 20)
    x = Fraction(c, a)
    need(not whole(x) and x.denominator == a and a != b)
    return Equation(a, b, c + b * y), Equation(a, 1, c + y)


def _negative_fraction(r):
    a, gap, b = r.randint(1, 4), r.choice((3, 4, 5)), r.randint(2, 5)
    first, second = Equation(a, b, r.randint(2, 9)), Equation(a + gap, b, r.randint(1, 8))
    x, y = model.solve(first, second)
    need(x < 0 and not whole(x) and not whole(y) and y.denominator <= 12)
    need(b not in (a, a + gap))
    return first, second


def _awkward(r):
    first = Equation(r.randint(2, 5), r.randint(2, 5), r.randint(1, 9))
    second = Equation(r.randint(2, 5), -r.randint(2, 5), r.randint(1, 9))
    need(not model.matching(first, second) and not model.single_multipliers(first, second))
    x, y = model.solve(first, second)
    need(x > 0 > y and x.denominator == y.denominator and 7 <= x.denominator <= 23)
    p, q = first.b, -second.b
    return first, second, (q, p)


# ---- Block I: seeing the solution ------------------------------------

def line_rule(m, c):
    """10 - x, 2x + 1, x + 2"""
    return (expression((c, ""), (m, "x")) if m < 0 and c > 0
            else expression((m, "x"), (c, "")))


def drawn(m, c, text=None, style="first"):
    return {"rule": [m, c], "text": text or "y = " + line_rule(m, c), "style": style}


def graph(view, *lines, **extra):
    return dict({"kind": "line_graph", "view": list(view), "lines": list(lines)}, **extra)


def _crossing(r, m, k):
    x, c = r.randint(1, 4), r.randint(0, 3)
    y = m * x + c
    d = y - k * x
    need(y <= 9 and 0 < d <= 11 and d != c)
    need(sum(0 <= k * t + d <= 11 for t in range(0, 9)) >= 3)
    return x, c, d


def s35_meet(rng, link):
    u, v = link["case"]
    total, second = u + v, 2 * u + v
    view = [-1, total + 1, -1, second + 1]
    pair = drawn(-1, total), drawn(-2, second, style="second")
    m, k, (x, c, d) = chosen(rng, (2, -1, (2, 1, 7)), lambda r: _supplied(r))
    n, j, (s, e, f) = chosen(rng, (1, -2, (2, 2, 8)), lambda r: _both_drawn(r))
    grid = [-1, 9, -2, 12]
    given, wanted = drawn(m, c), drawn(k, d, style="second")
    left, right = drawn(n, e), drawn(j, f, style="second")
    y, t = m * x + c, n * s + e
    plotted = [(i, k * i + d) for i in range(0, 9) if 0 <= k * i + d <= 11]
    marks = [plotted[0], plotted[len(plotted) // 2], plotted[-1]]
    return [
        question("read_graph", ["The graph shows the lines %s and %s. Write down the "
                                "coordinates of the point where they meet."
                                % (pair[0]["text"], pair[1]["text"])], at(u, v), (),
                 graph(view, *pair), graph(view, *pair, points=[[u, v]])),
        question("explain_graph", ["Here are the equations of two lines.",
                                   "x + y = %d" % total, "2x + y = %d" % second,
                                   "Explain why the point where the lines meet gives the "
                                   "solution of both equations."],
                 "Every point on a line makes its equation true. The point where they meet "
                 "is on both lines, so it makes both equations true.",
                 [maths("%d + %d = %d" % (u, v, total)),
                  maths("2(%d) + %d = %d" % (u, v, second))]),
        question("draw_line", ["The line %s is drawn on the grid. Draw the line %s."
                               % (given["text"], wanted["text"]),
                               "Use your graph to solve this pair of equations."],
                 values(x, y),
                 [words("The new line goes through %s, %s and %s."
                        % tuple(at(*p) for p in marks))],
                 graph(grid, given), graph(grid, given, wanted, points=[[x, y]])),
        question("draw_both", ["Draw the lines %s and %s on the grid."
                               % (left["text"], right["text"]),
                               "Use your graph to solve this pair of equations. Then check "
                               "your answer using algebra."],
                 values(s, t),
                 [maths("%s = %s" % (line_rule(n, e), line_rule(j, f))),
                  maths("%s = %d" % (term(n - j, "x"), f - e)), maths("x = %d" % s),
                  maths("y = %d" % t)],
                 graph(grid), graph(grid, left, right, points=[[s, t]])),
    ]


def _supplied(r):
    m, k = r.choice((1, 2, 3)), r.choice((-1, -2))
    return m, k, _crossing(r, m, k)


def _both_drawn(r):
    m, k = r.choice((1, 2)), r.choice((-1, -2, -3))
    return m, k, _crossing(r, m, k)


def s36_how_many(rng, link):
    u, v = link["case"]
    first, second = link["first"], link["second"]
    total = first.c
    k = chosen(rng, 2, lambda r: r.randint(2, 5))
    apart = chosen(rng, 2, lambda r: k * r.randint(1, 3))
    need(apart % k == 0)
    same, never = first.scaled(k), Equation(k, k, k * total + apart)
    top = max(second.c, total + apart // k) + 1
    view = [-1, total + 3, -1, top]
    base = drawn(-1, total, first.text())
    ask = "How many solutions are there? Explain, using the graph and the equations."

    def picture(line):
        return graph(view, base, line)

    return [
        question("count_solutions", [first.text(), second.text(), ask],
                 "One solution, %s. The lines meet once." % at(u, v),
                 [words("Subtracting leaves one value of x:"),
                  maths("-x = %d" % (total - second.c)), maths("x = %d" % u)],
                 picture(drawn(-2, second.c, second.text(), "second"))),
        question("count_solutions", [first.text(), same.text(), ask],
                 "Infinitely many. Both equations describe the same line.",
                 [words("The second equation is %d times the first. Subtracting %d times the "
                        "first gives:" % (k, k)), maths("0 = 0"),
                  words("This is always true. It does not mean that x and y are 0.")],
                 picture(drawn(-1, total, same.text(), "second"))),
        question("count_solutions", [first.text(), never.text(), ask],
                 "None. The lines are parallel, so they never meet.",
                 [words("%d times the first equation is %s. Subtracting it from the second "
                        "gives:" % (k, same.text())), maths("0 = %d" % apart),
                  words("This is never true.")],
                 picture(drawn(-1, total + apart // k, never.text(), "second"))),
        question("find_constant", [first.text(), "%dx + %dy = k" % (k, k),
                                   "Find the value of k that gives infinitely many "
                                   "solutions. Can any value of k give exactly one "
                                   "solution?"],
                 "k = %d. No other value gives any solutions, so there can never be exactly "
                 "one." % same.c,
                 [words("%d times the first equation is %s." % (k, same.text())),
                  words("The left-hand sides are always in the same ratio, so the lines are "
                        "either the same or parallel.")]),
    ]


# ---- Block J: substitution -------------------------------------------

def swapped_in(equation, letter, p, q):
    """Replace letter by p times the other letter plus q, then solve.

    Returns the lines of working, and the values of x and y.
    """
    kept = model.other(letter)
    a, b = equation.coefficient(kept), equation.coefficient(letter)
    inside = expression((p, kept), (q, "")) if p else number(q)
    sign = " - " if b < 0 else " + "
    alone = p == 0 or q == 0 and p == 1
    size = abs(b)
    if alone:
        put = inside if size == 1 else "%s(%s)" % (number(size), inside)
    elif size == 1:
        put = inside if q == 0 else "(%s)" % inside
    else:
        put = "%s(%s)" % (number(size), inside)
    if letter == "y":
        start = term(a, kept) + sign + put
    else:
        start = ("-" if b < 0 else "") + put + (" - " if a < 0 else " + ") + term(abs(a), kept)
    lines = ["%s = %s" % (start, number(equation.c))]
    total, constant = a + b * p, b * q
    if constant and b != 1 or constant and p > 1:
        parts = [(a, kept), (b * p, kept)] if letter == "y" else [(b * p, kept), (a, kept)]
        parts.insert(2 if letter == "y" else 1, (constant, ""))
        lines.append("%s = %s" % (expression(*parts), number(equation.c)))
    collected = "%s = %s" % (expression((total, kept), (constant, "")), number(equation.c))
    lines.append(collected)
    rest = equation.c - constant
    if constant:
        lines.append(model.one_unknown(total, kept, rest))
    value = Fraction(rest) / total
    lines.append("%s = %s" % (kept, number(value)))
    other = p * value + q
    found = {kept: value, letter: other}
    return [line for i, line in enumerate(lines) if line not in lines[:i]], found


def by_substitution(code, relation, letter, p, q, equation, prompt=None, result=None,
                    before=(), order=None):
    lines, found = swapped_in(equation, letter, p, q)
    kept = model.other(letter)
    if p:
        inner = number(found[kept]) if p == 1 else "%s(%s)" % (number(p), number(found[kept]))
        last = "%s = %s%s" % (letter, inner,
                              (" + %s" if q > 0 else " - %s") % number(abs(q)) if q else "")
        if p != 1 or q:
            last += " = " + number(found[letter])
    else:
        last = "%s = %s" % (letter, number(q))
    steps = ([words("Replace %s with %s:" % (letter, relation.split(" = ")[1]))]
             + [maths(line) for line in lines]
             + [words("Then find %s:" % letter), maths(last)])
    figure = working([{"line": line} for line in lines] + [{"divide": True}]
                     + [{"line": last}])
    return question(code, prompt or [relation, equation.text()],
                    result or values(found["x"], found["y"]), list(before) + steps, None,
                    figure)


def s37_replace(rng, link):
    x, a, shift = link["swap"]
    k = chosen(rng, 2, lambda r: r.choice((2, 3, 4)))
    known = chosen(rng, 5, lambda r: r.choice([n for n in range(2, 10) if n != x]))
    return [
        by_substitution("replace", "y = %d" % known, "y", 0, known,
                        Equation(a, 1, a * x + known)),
        by_substitution("replace", "y = x", "y", 1, 0, Equation(a, 1, a * x + x)),
        by_substitution("replace", "y = %dx" % k, "y", k, 0, Equation(a, 1, a * x + k * x)),
        by_substitution("replace", "y = x + %d" % shift, "y", 1, shift,
                        Equation(a, 1, a * x + x + shift)),
    ]


def s38_whole(rng, link):
    x, a, shift = link["swap"]
    b = chosen(rng, 2, lambda r: r.randint(2, 4))
    need(b != a)
    m, n, c, d, s = chosen(rng, (2, 3, 4, 3, 4), _taken_away)
    g, h, e, f, t = chosen(rng, (3, 2, 2, 1, 3), _for_x)
    p, q, i, j, w, z = chosen(rng, (3, 1, 2, 3, 3, 5), _rearranged_first)
    first, second = Equation.through(p, q, w, z), Equation.through(i, j, w, z)
    inside = "%d - %dx" % (first.c, p)
    wrong = "%s + %d - %dx = %d" % (term(i, "x"), j * first.c, p, second.c)
    repaired = by_substitution(
        "substitute_error", "y = " + inside, "y", -p, first.c, second,
        prompt=[first.text(), second.text(), "A student begins by writing", "y = " + inside,
                "They then write", wrong, "Find the mistake and finish the solution."],
        result="All of %s must be multiplied by %d. %s" % (inside, j, values(w, z)))
    lines = _repaired_lines(i, j, p, first.c, second.c, w)
    repaired["teaching_steps"] = ([words("Keep %s in a bracket:" % inside)]
                                  + [maths(line) for line in lines]
                                  + [words("Then find y:"),
                                     maths("y = %d - %d(%d) = %d" % (first.c, p, w, z))])
    repaired["explanation_figure"] = working(
        [{"line": line} for line in lines] + [{"divide": True}]
        + [{"line": "y = %d - %d(%d) = %d" % (first.c, p, w, z)}])
    return [
        by_substitution("substitute", "y = x + %d" % shift, "y", 1, shift,
                        Equation.through(a, b, x, x + shift)),
        by_substitution("substitute", "y = %dx - %d" % (m, n), "y", m, -n,
                        Equation.through(c, -d, s, m * s - n)),
        by_substitution("substitute", "x = %dy - %d" % (g, h), "x", g, -h,
                        Equation.through(e, f, g * t - h, t)),
        repaired,
    ]


def _repaired_lines(i, j, p, total, right, x):
    rest = right - j * total
    lines = ["%s + %d(%d - %dx) = %d" % (term(i, "x"), j, total, p, right),
             "%s + %d - %dx = %d" % (term(i, "x"), j * total, j * p, right),
             "%s = %d" % (term(i - j * p, "x"), rest)]
    return lines + ["x = %d" % x]


def _taken_away(r):
    m, n, c, d = r.randint(2, 4), r.randint(1, 7), r.randint(2, 9), r.randint(2, 4)
    x = r.randint(2, 7)
    y = m * x - n
    need(y > 0 and c != d * m and abs(c * x - d * y) <= 40 and c * x != d * y)
    return m, n, c, d, x


def _for_x(r):
    g, h, e, f, y = (r.randint(2, 4), r.randint(1, 5), r.randint(2, 5), r.randint(1, 4),
                     r.randint(2, 6))
    need(g * y - h > 0 and e != f)
    return g, h, e, f, y


def _rearranged_first(r):
    p, i, j = r.randint(2, 5), r.randint(2, 6), r.randint(2, 5)
    x, y = r.randint(1, 5), r.randint(1, 7)
    need(i != j * p and p * (j - 1) * x != 0 and i != p)
    return p, 1, i, j, x, y


# ---- Block K: connected mathematics ----------------------------------

RECTANGLE = {"kind": "rectangle_area", "labels": {}}


def _perimeter(r):
    width, gap = r.randint(3, 12), 2 * r.randint(1, 5)
    return width + gap, width


def _ratio(r):
    p, q = sorted(r.sample(range(2, 10), 2))
    need(q - p > 1 and gcd(p, q) == 1)
    return p, q, r.randint(3, 9)


def _mean(r):
    known = tuple(sorted(r.sample(range(8, 30), 3)))
    small, gap = r.randint(8, 28), r.randint(3, 11)
    need((sum(known) + 2 * small + gap) % 5 == 0)
    need(len(set(known + (small, small + gap))) == 5)
    return known, small, gap


def s39_hidden(rng):
    length, width = chosen(rng, (12, 8), _perimeter)
    p, q, size = chosen(rng, (3, 5, 7), _ratio)
    known, small, gap = chosen(rng, ((12, 17, 22), 15, 9), _mean)
    half, apart = length + width, length - width
    examples = (length, width), (length + 3, width - 3) if width > 3 else (length + 1,
                                                                          width - 1)
    mean = (sum(known) + 2 * small + gap) // 5
    left = 5 * mean - sum(known)
    story = "A rectangle has a perimeter of %d cm." % (2 * half)
    return [
        question("not_enough", [story, "Can you work out its length and width? Give two "
                                "examples to support your answer."],
                 "No. For example, it could be %d cm by %d cm or %d cm by %d cm."
                 % (*examples[0], *examples[1]),
                 [words("The perimeter only gives one equation:"),
                  maths("l + w = %d" % half)]),
        solve_pair("hidden_equation", Equation(1, 1, half), Equation(1, -1, apart), "y",
                   names=("l", "w"),
                   before=[words("Two equations:"), maths("l + w = %d" % half),
                           maths("l - w = %d" % apart)],
                   prompt=[story + " Its length is %d cm more than its width." % apart,
                           "Find its length and width."],
                   result="Length %d cm, width %d cm" % (length, width),
                   figure=dict(RECTANGLE)),
        question("hidden_equation", ["The ratio of two positive numbers is %d : %d. The "
                                     "larger number is %d more than the smaller."
                                     % (p, q, (q - p) * size), "Find both numbers."],
                 "%d and %d" % (p * size, q * size),
                 [words("Let x be the smaller number and y the larger:"),
                  maths("%dx = %dy" % (q, p)), maths("y - x = %d" % ((q - p) * size)),
                  words("Or write the numbers as %dk and %dk:" % (p, q)),
                  maths("%s = %d" % (term(q - p, "k"), (q - p) * size)),
                  maths("k = %d" % size)]),
        solve_pair("hidden_equation", Equation(1, 1, left), Equation(1, -1, gap), "y",
                   before=[words("The five numbers have a total of 5 × %d = %d. The three "
                                 "known numbers have a total of %d."
                                 % (mean, 5 * mean, sum(known))),
                           maths("x + y = %d" % left), maths("x - y = %d" % gap)],
                   notes=[note("5 × %d = %d, and %d - %d = %d"
                               % (mean, 5 * mean, 5 * mean, sum(known), left))],
                   prompt=["The mean of five numbers is %d. Three of the numbers are %d, %d "
                           "and %d." % (mean, *known),
                           "One of the two missing numbers is %d more than the other. Find "
                           "the missing numbers." % gap],
                   result="%d and %d" % (small, small + gap)),
    ]


def _half_answer(r):
    k, a, b = 2, r.randint(2, 7), 2
    x, odd = r.randint(2, 7), 2 * r.randint(1, 5) + 1
    y = Fraction(odd, 2)
    first, second = Equation(k, k, int(k * x + odd)), Equation(a, -b, a * x - odd)
    need(second.c > 0 and a != k)
    return first, second


def _unknown_coefficients(r):
    x, y = r.randint(2, 6), -r.randint(1, 5)
    a, b, c, d = (r.randint(2, 7) for _ in range(4))
    need(a * d != b * c and a * x + c * y > 0 and d * x + b * y > 0)
    need(len({a, b}) == 2)
    return x, y, a, b, c, d


def _dependent(r):
    a, b, k = r.randint(2, 6), r.randint(2, 6), r.randint(2, 4)
    x, y = r.randint(1, 5), r.randint(1, 5)
    need(a != b)
    return Equation.through(a, b, x, y), k, x, y


def _through_points(r):
    m, c, n = r.randint(2, 5), r.choice((-1, 1)) * r.randint(1, 7), r.randint(1, 6)
    p, q = sorted(r.sample(range(1, 7), 2))
    x = r.randint(3, 9)
    d = m * x + c - n * x
    need(n != m and x not in (p, q) and q - p > 1 and 0 < d <= 30)
    need(m * p + c > 0)
    return m, c, p, q, n, d


def s40_reasoning(rng):
    pair = chosen(rng, (Equation(2, 2, 15), Equation(3, -2, 5)), _half_answer)
    x, y, a, b, c, d = chosen(rng, (3, -2, 5, 3, 2, 4), _unknown_coefficients)
    first, k, s, t = chosen(rng, (Equation(3, 2, 12), 2, 2, 3), _dependent)
    m, start, p, q, n, other = chosen(rng, (4, 3, 2, 5, 2, 17), _through_points)
    one, two = a * x + c * y, d * x + b * y
    low, high = m * p + start, m * q + start
    meet = Fraction(other - start, m - n)
    height = m * meet + start
    points = at(p, low), at(q, high)
    given = "y = " + line_rule(m, start)
    ask = "y = " + line_rule(n, other)
    return [
        prepared("review_exact", ("2(x + y) = %d" % pair[0].c, pair[1].text()), pair, "y",
                 "Expand the bracket"),
        question("find_coefficients", ["%s is the solution of these equations." % at(x, y),
                                       "ax + %dy = %d" % (c, one),
                                       "%dx + by = %d" % (d, two), "Find a and b."],
                 "a = %d, b = %d" % (a, b),
                 [words("Put x = %d and y = %d into both equations:" % (x, y)),
                  maths("%da - %d = %d" % (x, -c * y, one)), maths("a = %d" % a),
                  maths("%d - %s = %d" % (d * x, term(-y, "b"), two)), maths("b = %d" % b)]),
        question("review_claims", ["Two students are solving", first.text(),
                                   first.scaled(k).text(),
                                   "One says the answer is x = %d and y = %d. The other says "
                                   "there are infinitely many solutions." % (s, t),
                                   "What is correct about each statement?"],
                 "%s is one solution, because it fits both equations. There are infinitely "
                 "many, because the second equation is %s the first."
                 % (at(s, t), "twice" if k == 2 else "%d times" % k),
                 [maths(first.tested(s, t)), maths(first.scaled(k).tested(s, t))]),
        question("line_through", ["A straight line passes through %s and %s. Its equation is "
                                  "y = mx + c." % points,
                                  "Use the two points to find m and c. Then find where this "
                                  "line meets %s." % ask],
                 "m = %d, c = %d. The lines meet at %s." % (m, start, at(meet, height)),
                 [words("The points give two equations:"),
                  maths("%s + c = %d" % (term(p, "m"), low)),
                  maths("%s + c = %d" % (term(q, "m"), high)),
                  words("Subtract the first from the second:"),
                  maths("%s = %d" % (term(q - p, "m"), high - low)), maths("m = %d" % m),
                  maths("c = %d" % start), words("Where the lines meet:"),
                  maths("%s = %s" % (line_rule(m, start), line_rule(n, other))),
                  maths("x = %s" % number(meet)), maths("y = %s" % number(height))]),
    ]


BUILDERS = (
    s32_brackets, s33_fractions, s34_exact, s35_meet, s36_how_many, s37_replace,
    s38_whole, s39_hidden, s40_reasoning)
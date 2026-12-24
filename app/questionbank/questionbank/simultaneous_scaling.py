"""Linear simultaneous equations, stages 17-26 (blocks D and E).

Role: generate · Part of: questionbank/simultaneous · Pure

Making a matching pair: a second copy of a collection, multiplying one
whole equation, then both. Opposite coefficients and the lowest common
multiple are both taught, and either is a correct answer.
"""

from math import gcd

from . import simultaneous_model as model
from .simultaneous_model import Equation, ORDINAL
from .simultaneous_opening import collections
from .simultaneous_work import (
    chosen, least_scale, listed, matched, maths, need, note, question, rows,
    scaled_both, scaled_once, solve_pair, texts, values, words, working)


TERMS = "The %s terms %s"


def framed(equation, k):
    """The whole equation in a frame, with its multiplier beside it."""
    return {"row": equation.stored(), "frame": "×%d" % k}


def new_rows(first, second, scale, unknown):
    """The original pair, then the two rows a student should write."""
    lines = []
    for equation, k in zip((first, second), scale):
        lines.append(framed(equation, k) if k > 1 else {"row": equation.stored()})
    made = [e.scaled(k) for e, k in zip((first, second), scale)]
    return made, working(lines + [{"gap": 8}] + [
        {"row": e.stored(), "match": unknown} for e in made])


def agreement(made, unknown):
    signs = model.matching(*made)[unknown]
    return TERMS % (unknown, "now match." if signs == "same" else
                    "now have equal size and opposite signs.")


# ---- Block D: multiplying one equation -------------------------------

def s17_copy(rng, link):
    u, v = link["case"]
    first, third = link["first"], Equation(3, 2, 3 * u + 2 * v)
    twice = first.scaled(2)
    return [
        question("copy_total", ["One x counter and one y counter have a total value of %d."
                                % first.c,
                                "What is the total value of two of these collections? "
                                "Write the equation."],
                 "%d. The equation is %s." % (twice.c, twice.text()),
                 [maths("2 × %d = %d" % (first.c, twice.c))],
                 collections("letter", ("xy", str(first.c)), ("xxyy", None)),
                 collections("letter", ("xy", str(first.c)), ("xxyy", str(twice.c)))),
        question("copy_compare", ["Compare these two equations.", twice.text(), third.text(),
                                  "Which extra counter is there? What is it worth?"],
                 "One extra x counter. It is worth %d." % u,
                 [maths("%d - %d = %d" % (third.c, twice.c, u))],
                 collections("letter", ("xxyy", str(twice.c)), ("xxyyx", str(third.c)))),
        question("copy_explain", ["Explain why multiplying the first equation by 2 helps "
                                  "you to solve this pair."],
                 "It becomes %s. The y terms now match, so subtracting eliminates y."
                 % twice.text(), (),
                 working([framed(first, 2), {"row": third.stored()}])),
        solve_pair("solve_one", first, third, "y", scale=(2, 1),
                   prompt=["Solve this pair. Show the new equation that you make.",
                           first.text(), third.text()]),
    ]


def s18_whole(rng):
    a = chosen(rng, (Equation(1, 1, 7), 2),
               lambda r: (Equation(1, 1, r.randint(3, 15)), r.randint(2, 5)))
    b = chosen(rng, (Equation(2, 3, 11), 3), _to_scale(1))
    c = chosen(rng, (Equation(3, -2, 7), 4), _to_scale(-1))
    x, y, d, k = chosen(rng, (4, 1, Equation(2, 5, 13), 3), _with_witness)
    wrong = Equation(d.a * k, d.b * k, d.c)

    def scaled(equation, k, figure=None):
        prompt = ["Multiply the whole equation by %d." % k]
        if figure is None:
            prompt.append(equation.text())
        return question("scale", prompt, equation.scaled(k).text(), (), figure)

    return [
        scaled(*a, figure=working([framed(*a)])), scaled(*b), scaled(*c),
        question("scale_error", ["A student multiplies this equation by %d." % k, d.text(),
                                 "They get", wrong.text(),
                                 "Explain and correct the mistake."],
                 "They did not multiply the right-hand side. It should be %s."
                 % d.scaled(k).text(),
                 [words("Check with a solution of the first equation, %s:" % model.at(x, y)),
                  maths(d.scaled(k).tested(x, y))]),
    ]


def _to_scale(sign):
    def make(r):
        a, b, k = r.randint(2, 6), r.randint(2, 6), r.randint(2, 5)
        need(gcd(a, b) == 1)
        return Equation(a, sign * b, r.randint(3, 15)), k
    return make


def _with_witness(r):
    a, b, k = r.randint(2, 6), r.randint(2, 6), r.randint(2, 5)
    x, y = r.randint(1, 5), r.randint(1, 4)
    need(a != b)
    return x, y, Equation.through(a, b, x, y), k


def s19_which(rng):
    cases = (
        ("x", chosen(rng, (Equation(1, 2, 11), Equation(3, 5, 29), (3, 1)),
                     scaled_once("x", 0, test=lambda a, b, x, y: a.a == 1))),
        ("y", chosen(rng, (Equation(3, 4, 21), Equation(5, 2, 21), (1, 2)),
                     scaled_once("y", 1))),
        ("y", chosen(rng, (Equation(2, -3, 1), Equation(5, 9, 30), (3, 1)),
                     scaled_once("y", 0, signs=(-1, 1), xs=(2, 7)))),
        ("x", chosen(rng, (Equation(6, 5, 32), Equation(2, 3, 16), (1, 3)),
                     scaled_once("x", 1, test=lambda a, b, x, y: b.a > 1))),
    )
    found = []
    for unknown, (first, second, scale) in cases:
        row = 0 if scale[0] > 1 else 1
        made, worked = new_rows(first, second, scale, unknown)
        opposite = model.matching(*made)[unknown] == "opposite"
        found.append(question(
            "make_match", [first.text(), second.text()],
            "Multiply the %s equation by %d: %s" % (ORDINAL[row], scale[row],
                                                    made[row].text()),
            [words(agreement(made, unknown)
                   + (" Adding will eliminate %s." % unknown if opposite else ""))],
            None, worked))
    return found


def start_with(scale):
    row = 0 if scale[0] > 1 else 1
    return "Start by multiplying the %s equation by %d." % (ORDINAL[row], scale[row])


def s20_eliminate(rng):
    one = lambda n: abs(n) == 1
    a = chosen(rng, (Equation(2, 1, 11), Equation(3, 2, 18), (2, 1)),
               scaled_once("y", 0, left=lambda n: n == 1))
    same = model.solve(*a[:2])
    b = chosen(rng, (Equation(3, 4, 24), Equation(2, 2, 14), (1, 2)),
               scaled_once("y", 1, left=one, xs=(int(same[0]),) * 2,
                           ys=(int(same[1]),) * 2))
    c = chosen(rng, (Equation(2, 3, 19), Equation(4, 5, 33), (2, 1)),
               scaled_once("x", 0))
    d = chosen(rng, (Equation(3, 2, 21), Equation(5, 6, 43), (3, 1)),
               scaled_once("y", 0, times=(3, 4), left=lambda n: n > 1))
    return [
        solve_pair("solve_one", *a[:2], "y", scale=a[2],
                   prompt=[a[0].text(), a[1].text(), start_with(a[2])]),
        solve_pair("solve_one", *b[:2], "y", scale=b[2], into=1,
                   prompt=[b[0].text(), b[1].text(), start_with(b[2])]),
        solve_pair("solve_one", *c[:2], "x", scale=c[2]),
        solve_pair("solve_one", *d[:2], "y", scale=d[2]),
    ]


def s21_signs(rng):
    a = chosen(rng, (Equation(2, 1, 11), Equation(3, -2, 6), (2, 1)),
               scaled_once("y", 0, signs=(1, -1)))
    b = chosen(rng, (Equation(5, -4, 7), Equation(3, -2, 5), (1, 2)),
               scaled_once("y", 1, signs=(-1, -1), xs=(2, 7), left=lambda n: n < 0))
    c = chosen(rng, (Equation(3, 2, 4), Equation(5, 6, 20), (3, 1)),
               scaled_once("y", 0, xs=(-5, -1), ys=(2, 7), left=lambda n: n > 1))
    d = chosen(rng, (Equation(6, 5, 8), Equation(-2, 3, -12), (1, 3)),
               scaled_once("x", 1, signs=(1, -1), xs=(1, 6), ys=(-4, -1),
                           totals=(1, -1)))
    return [
        solve_pair("solve_one", *a[:2], "y", scale=a[2], checks=True),
        solve_pair("solve_one", *b[:2], "y", scale=b[2], into=1, checks=True),
        solve_pair("solve_one_negative", *c[:2], "y", scale=c[2], checks=True),
        solve_pair("solve_one_negative", *d[:2], "x", scale=d[2], into=1, checks=True),
    ]


# ---- Block E: multiplying both equations -----------------------------

def _coprime(r):
    p, q = r.sample(range(2, 10), 2)
    need(gcd(p, q) == 1)
    return p, q


def _sharing(r):
    p, q = r.sample(range(4, 13), 2)
    need(gcd(p, q) > 1 and p % q and q % p and p * q // gcd(p, q) <= 60)
    return p, q


def s22_common(rng):
    a = chosen(rng, (2, 3), _coprime)
    b = chosen(rng, (3, 5), _coprime)
    c = chosen(rng, (4, 6), _sharing)
    d = chosen(rng, (6, 9), _sharing)

    def simple(p, q, letter):
        return question("common_multiple", ["%d%s and %d%s" % (p, letter, q, letter)],
                        "Multiply by %d and by %d. Both become %d%s."
                        % (q, p, p * q, letter),
                        [words("Other common multiples of %d and %d also work." % (p, q))])

    s, t = least_scale(*c)
    m, n = least_scale(*d)
    return [
        simple(*a, "x"), simple(*b, "y"),
        question("common_choice", ["%dx and %dx" % c,
                                   "Find two different ways to make the coefficients "
                                   "match."],
                 "Multiply by %d and by %d to make %dx. Or multiply by %d and by %d to "
                 "make %dx." % (s, t, c[0] * s, c[1], c[0], c[0] * c[1]),
                 [words("%d is the lowest common multiple of %d and %d."
                        % (c[0] * s, *c))]),
        question("common_signs", ["%dy and -%dy" % d,
                                  "Use the smallest multipliers that you can. Would you then "
                                  "add or subtract to eliminate y?"],
                 "Multiply by %d and by %d to make %dy and -%dy. Then add."
                 % (m, n, d[0] * m, d[1] * n),
                 [words("The signs are opposite.")]),
    ]


def s23_build(rng, link):
    u, v = link["case"]
    first, second = Equation(2, 3, 2 * u + 3 * v), Equation(3, 2, 3 * u + 2 * v)
    shared, signed = link["shared"], link["signed"]

    def build(pair, scale, unknown, ask, extra=""):
        made, worked = new_rows(*pair, scale, unknown)
        return question("scale_both", [pair[0].text(), pair[1].text(), ask],
                        "%s and %s%s" % (made[0].text(), made[1].text(), extra),
                        [words("Multiply the first equation by %d and the second by %d."
                               % scale)], None, worked)

    size = shared[0].a * shared[2][0]
    return [
        build((first, second), (3, 2), "x",
              "Multiply the first equation by 3 and the second by 2, so that the x terms "
              "match."),
        build((first, second), (2, 3), "y", "Make the y terms match."),
        build(shared[:2], shared[2], "x", "Make both x coefficients equal to %d." % size),
        build(signed[:2], signed[2], "y",
              "Make the y terms match in size, using the smallest multipliers that you can. "
              "Would you then add or subtract?", ". Then add."),
    ]


def s24_both(rng, link):
    a = link["fruit"]
    b = chosen(rng, (Equation(3, 2, 18), Equation(5, 3, 29), (3, 2)),
               scaled_both("y", left=lambda n: n == -1))
    c = chosen(rng, (Equation(2, 5, 23), Equation(3, 2, 18), (3, 2)),
               scaled_both("x", left=lambda n: n > 1))
    d = chosen(rng, (Equation(3, 2, 19), Equation(5, 3, 30), (3, 2)),
               scaled_both("y", left=lambda n: n < 0))
    return [
        solve_pair("solve_two", *a[:2], "x", scale=a[2],
                   prompt=[a[0].text(), a[1].text(),
                           "Start by multiplying the first equation by %d and the second "
                           "by %d." % a[2]]),
        solve_pair("solve_two", *b[:2], "y", scale=b[2],
                   prompt=[b[0].text(), b[1].text(),
                           "Start by making both y coefficients equal to %d."
                           % (b[0].b * b[2][0])]),
        solve_pair("solve_two", *c[:2], "x", scale=c[2]),
        solve_pair("solve_two", *d[:2], "y", scale=d[2]),
    ]


def s25_smaller(rng, link):
    shared, signed, turned = link["shared"], link["signed"], link["shared_turned"]
    d = chosen(rng, (Equation(3, -4, 18), Equation(5, 6, -8), (3, 2)),
               scaled_both("y", signs=(-1, 1), shared=True, xs=(1, 5), ys=(-5, -1),
                           totals=(1, -1)))
    big = shared[1].a, shared[0].a
    first = solve_pair("solve_two", *shared[:2], "x", scale=shared[2])
    first["teaching_steps"].append(words(
        "Multiplying by %d and %d also works. It makes both x coefficients %d."
        % (*big, big[0] * big[1])))
    return [
        first,
        solve_pair("solve_two", *signed[:2], "y", scale=signed[2]),
        solve_pair("solve_two", *turned, "x", scale=shared[2]),
        solve_pair("solve_two", *d[:2], "y", scale=d[2]),
    ]


def s26_first_move(rng):
    a = chosen(rng, (Equation(5, 3, 26), Equation(2, 3, 14)),
               matched(gap=lambda n: n > 1))
    b = chosen(rng, (Equation(2, 3, 15), Equation(5, -6, -3), (2, 1)),
               scaled_once("y", 0, signs=(1, -1), xs=(1, 5), ys=(2, 7),
                           totals=(1, -1)))
    c = chosen(rng, (Equation(3, 5, 22), Equation(4, 3, 22), (4, 3)),
               scaled_both("x", left=lambda n: n > 1,
                           test=lambda p, q, x, y: p.c == q.c))
    d = chosen(rng, (Equation(4, 3, 17), Equation(6, -5, -3), (3, 2)),
               scaled_both("x", shared=True, kept_signs=(1, -1), ys=(2, 6),
                           totals=None, test=lambda p, q, x, y: p.c > 0 and q.c))
    first, second, scale = d
    made = [e.scaled(k) for e, k in zip((first, second), scale)]
    wrong = Equation(made[1].a, made[1].b, second.c)
    faulty = model.combine(made[0], wrong, "-")
    return [
        solve_pair("solve", *a, "y", into=1),
        solve_pair("solve_one", *b[:2], "y", scale=b[2]),
        solve_pair("solve_two", *c[:2], "x", scale=c[2]),
        solve_pair("scale_repair", first, second, "x", scale=scale,
                   prompt=["A student is solving", first.text(), second.text(),
                           "They write", made[0].text(), wrong.text(),
                           "Then they subtract and get", faulty.text(),
                           "Find the first line that is wrong. Correct it and solve the "
                           "pair."],
                   result="The second new equation is wrong. It should be %s. %s"
                          % (made[1].text(), values(*model.solve(first, second)))),
    ]


BUILDERS = (
    s17_copy, s18_whole, s19_which, s20_eliminate, s21_signs, s22_common,
    s23_build, s24_both, s25_smaller, s26_first_move)
"""Surds and exact values v1: from square numbers to rationalising.

Role: generate · Part of: questionbank/surds · Pure

Built on expanding_surds' exact arithmetic: a term [a, d] is a√d, and
simplify, multiply and collect keep everything exact. Each stage
builder takes rng (None gives the authored Set A) and returns four
questions; tests/smoke_surds.py re-reads every displayed question and
answer with SymPy, so prompt and answer must agree.

Notation is the plain text the Substitution paper prints: √12, 3√2,
√(4 × 9), (3 - √2)², 6/(√3), 3π. Answers are in simplest form: no square
factor under a root, like surds collected, no root in a denominator,
whole numbers before surds.
"""

from fractions import Fraction as F
from math import gcd, isqrt

from . import surds_plan as plan
from . import ladder_kit
from .expanding_questions import maths, words
from .expanding_surds import simplify as tidy, multiply as times_terms
from .expanding_surds import collect as gather


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

ROOTS = (2, 3, 5, 6, 7, 10, 11)                 # square-free radicands
PRIMES = (2, 3, 5, 7)
SQUARES = (4, 9, 16, 25, 36, 49)
BIG_SQUARES = (16, 36, 49, 64, 100)
PYTHAGOREAN = ((9, 16), (36, 64), (25, 144), (16, 9), (64, 36), (81, 144),
               (144, 25))                       # a + b is a square too
LEGS = ((3, 6), (2, 7), (5, 11), (6, 10), (10, 15), (2, 14), (3, 13),
        (11, 14), (3, 22), (6, 19))                # √a, √b, whole hypotenuse
NAMES = ("Sam", "Alex", "Bea", "Kai", "Priya", "Ali")


# ---- Small helpers ------------------------------------------------------

def need(condition):
    if not condition:
        raise ValueError("Variant rejected")


def teaching(*lines):
    """Alternate words and maths: an instruction, then the line it gives."""
    return [words(line) if index % 2 == 0 else maths(line)
            for index, line in enumerate(lines)]


def rt(a, d):
    """a√d as text: 3√2, √5, -√3; d = 1 is a whole number."""
    if d == 1:
        return str(a)
    return ("" if a == 1 else "-" if a == -1 else str(a)) + "√%d" % d


def stext(terms):
    """Terms in the order given: 3√2 + 5√2, 2 + 3√3, 7√3 - 2√3."""
    terms = [t for t in terms if t[0]]
    if not terms:
        return "0"
    a, d = terms[0]
    out = rt(a, d)
    for a, d in terms[1:]:
        out += (" - " if a < 0 else " + ") + rt(abs(a), d)
    return out


def bracket(terms):
    return "(" + stext(terms) + ")"


def product(xs, ys):
    """Every term of xs times every term of ys, collected (whole numbers first)."""
    return gather([times_terms(list(x), list(y)) for x in xs for y in ys])


def wrap(text):
    return text if text.isdigit() else "(" + text + ")"


def over(top, bottom):
    return top if bottom == "1" else wrap(top) + "/" + wrap(bottom)


def quotient(top, n):
    """top ÷ n in lowest terms, any sign on top."""
    g = abs(n)
    for a, _ in top:
        g = gcd(g, a)
    top = [[a // g, d] for a, d in top]
    n //= g
    if n < 0:
        top = [[-a, d] for a, d in top]
        n = -n
    return over(stext(top), str(n))


def pi_text(k):
    return "π" if k == 1 else "%sπ" % k


def size(term):
    """a√d compared through a²d (a > 0)."""
    a, d = term
    return a * a * d


# ---- Question shape -------------------------------------------------------

def item(code, prompt, answer, model, steps, solution=None):
    q = {
        "form": plan.form_id(code),
        "version": VERSION,
        "expression": model.get("given", prompt[-1]),
        "prompt": list(prompt),
        "result": answer,
        "surd_model": dict(model, answer=answer),
        "teaching_steps": steps,
    }
    if solution is not None:
        q["solution"] = [answer, solution]
    return q


def value(code, given, answer, ask=None, after=None, steps=None, solution=None):
    """Work out or simplify a displayed expression."""
    need(answer != given)
    lines = ([ask] if ask else []) + [given] + ([after] if after else [])
    return item(code, lines, answer, {"task": "value", "given": given},
                steps or teaching("Simplify fully.", answer), solution)


# ---- Families ------------------------------------------------------------

def simplify_q(code, n, ask=None):
    a, d = tidy([1, n])
    need(d > 1 and a > 1)
    answer = rt(a, d)
    return value(code, rt(1, n), answer, ask=ask,
                 steps=teaching("Find the largest square factor of %d." % n,
                                "√%d = √(%d × %d)" % (n, a * a, d),
                                "Take its square root outside the root.", answer))


def collect_q(code, raw):
    answer = stext(gather([list(t) for t in raw]))
    need(answer != "0")
    return value(code, stext(raw), answer,
                 steps=teaching("Simplify each surd, then collect like surds.",
                                answer))


def multiply_q(code, x, y):
    answer = stext([times_terms(list(x), list(y))])
    return value(code, "%s × %s" % (rt(*x), rt(*y)), answer,
                 steps=teaching("Multiply the numbers and multiply the roots.",
                                answer))


def square_q(code, x):
    answer = stext([times_terms(list(x), list(x))])
    return value(code, "(%s)²" % rt(*x), answer,
                 steps=teaching("Square the number and square the root.", answer))


def split_div(x, y):
    (a, d), (b, e) = x, y
    need(a % b == 0 and d % e == 0)
    return tidy([a // b, d // e])


def divide_q(code, x, y):
    answer = stext([split_div(x, y)])
    return value(code, "%s ÷ %s" % (rt(*x), rt(*y)), answer,
                 steps=teaching("Divide the numbers and divide the roots.", answer))


def divide_sum_q(code, top, y):
    answer = stext(gather([split_div(t, y) for t in top]))
    return value(code, over(stext(top), rt(*y)), answer,
                 steps=teaching("Divide each term on the top by the bottom.",
                                answer))


def single_q(code, f, terms):
    answer = stext(product([f], terms))
    return value(code, rt(*f) + bracket(terms), answer,
                 steps=teaching("Multiply each term in the bracket.", answer))


def double_q(code, xs, ys):
    answer = stext(product(xs, ys))
    return value(code, bracket(xs) + bracket(ys), answer,
                 steps=teaching("Multiply every term by every term, then collect.",
                                answer))


def bsquare_q(code, xs):
    answer = stext(product(xs, xs))
    return value(code, bracket(xs) + "²", answer,
                 steps=teaching("Write it as two brackets and expand.", answer))


def rat_single_q(code, num, den):
    b, d = den
    answer = quotient(product(num, [[1, d]]), b * d)
    return value(code, over(stext(num), rt(b, d)), answer,
                 steps=teaching("Multiply the top and the bottom by √%d." % d,
                                answer))


def rat_conjugate_q(code, num, den, target=None):
    conj = [list(den[0]), [-den[1][0], den[1][1]]]
    bottom = product(den, conj)
    need(len(bottom) == 1 and bottom[0][1] == 1 and bottom[0][0] != 0)
    answer = quotient(product(num, conj), bottom[0][0])
    given = over(stext(num), stext(den))
    steps = teaching("Multiply the top and the bottom by %s." % bracket(conj),
                     "The bottom becomes %d." % bottom[0][0],
                     "Simplify fully.", answer)
    if target is None:
        return value(code, given, answer, steps=steps)
    need("/" not in answer)
    terms = gather(product(num, conj))
    whole = [a for a, d in terms if d == 1]
    root = [a for a, d in terms if d == target]
    n = bottom[0][0]
    a = (whole[0] if whole else 0) // n
    b = (root[0] if root else 0) // n
    return value(code, given, answer,
                 ask="Write in the form a + b√%d, where a and b are integers."
                 % target,
                 steps=steps, solution="a = %d and b = %d." % (a, b))


def inside_q(code, a, d):
    given, answer = rt(a, d), rt(1, a * a * d)
    return item(code, ["Write as the square root of a single number.", given],
                answer, {"task": "inside", "given": given},
                teaching("Square the number outside and multiply it in.", answer))


def compare_q(code, x, y):
    need(size(x) != size(y))
    bigger = max((x, y), key=size)
    given = "%s, %s" % (rt(*x), rt(*y))
    reason = "%s = √%d and %s = √%d, so %s is larger." % (
        rt(*x), size(x), rt(*y), size(y), rt(*bigger))
    return item(code, ["Which is larger? Explain without using a calculator.",
                       given],
                rt(*bigger),
                {"task": "compare", "given": given,
                 "items": [rt(*x), rt(*y)]},
                [words(reason)], solution=reason)


def order_q(code, terms):
    need(len({size(t) for t in terms}) == len(terms))
    ordered = sorted(terms, key=size)
    given = ", ".join(rt(*t) for t in terms)
    answer = ", ".join(rt(*t) for t in ordered)
    reason = ", ".join("%s = √%d" % (rt(*t), size(t)) for t in ordered) + "."
    return item(code, ["Write these in order of size, smallest first.", given],
                answer,
                {"task": "order", "given": given,
                 "items": [rt(*t) for t in terms]},
                [words(reason)], solution=reason)


def number_identity(code, a, b):
    p, q = isqrt(a), isqrt(b)
    given = "√(%d × %d) = √%d × √%d" % (a, b, a, b)
    answer = "√%d = %d and %d × %d = %d" % (a * b, p * q, p, q, p * q)
    return item(code, ["Work out the value of each side.", given], answer,
                {"task": "identity", "given": given},
                teaching("Multiply inside the root first.",
                         "√%d = %d" % (a * b, p * q),
                         "Then take each root on its own.",
                         "%d × %d = %d" % (p, q, p * q)))


def number_split(code, a, b):
    p, q = isqrt(a), isqrt(b)
    return value(code, "√(%d × %d)" % (a, b), str(p * q),
                 ask="Work out without a calculator.",
                 after="Use √(a × b) = √a × √b.",
                 steps=teaching("Take each root on its own.",
                                "√%d × √%d = %d × %d" % (a, b, p, q),
                                "Multiply.", str(p * q)))


def number_bridge(code, s, r):
    return value(code, rt(1, s * r), rt(isqrt(s), r),
                 ask="Write it as √(%d × %d), then simplify." % (s, r),
                 steps=teaching("Split the root.", "√%d × √%d" % (s, r),
                                "√%d = %d." % (s, isqrt(s)), rt(isqrt(s), r)))


def false_rule(code, name, a, b):
    claim = "√%d + √%d = √%d" % (a, b, a + b)
    p, q, t = isqrt(a), isqrt(b), isqrt(a + b)
    answer = "√%d + √%d = %d + %d = %d, but √%d = %d." % (a, b, p, q, p + q,
                                                         a + b, t)
    return item(code, ["%s says" % name, claim, "Show that %s is wrong." % name],
                answer, {"task": "false", "given": claim},
                [words(answer)])


def pi_sum(code, coefficients):
    given = pi_text(coefficients[0])
    for c in coefficients[1:]:
        given += (" - " if c < 0 else " + ") + pi_text(abs(c))
    total = sum(coefficients)
    need(total > 0)
    return value(code, given, pi_text(total),
                 steps=teaching("Collect the multiples of π.", pi_text(total)))


def pi_times(code, a, m):
    return value(code, "%s × %d" % (pi_text(a), m), pi_text(a * m),
                 steps=teaching("Multiply the numbers. π stays.", pi_text(a * m)))


def circle_q(code, r):
    answer = pi_text(r * r)
    return item(code, ["A circle has radius %d cm." % r,
                       "Find its exact area in cm². Give your answer in terms "
                       "of π."],
                answer, {"task": "circle", "radius": r},
                teaching("Area = πr².", "π × %d² = %s" % (r, answer)))


def pi_compare(code, name, r, approximation):
    estimate = F(approximation) * r * r
    small = F(approximation) < F("3.14159")
    shown = str(estimate.numerator) if estimate.denominator == 1 \
        else str(float(estimate))
    answer = "Too small." if small else "Too big."
    reason = ("%s is %s than π, so %s × %d = %s is %s than the exact area %s."
              % (approximation, "less" if small else "more", approximation,
                 r * r, shown, "less" if small else "more", pi_text(r * r)))
    return item(code, ["%s uses %s as an approximation to π to work out the "
                       "area of a circle with radius %d cm." % (
                           name, approximation, r),
                       "Is the answer too big or too small? Explain."],
                answer, {"task": "pi_compare", "radius": r,
                         "approximation": approximation},
                [words(reason)], solution=reason)


def area_q(code, side):
    answer = stext(product(side, side))
    return item(code, ["A square has sides of length %s cm." % bracket(side),
                       "Find its exact area in cm²."],
                answer, {"task": "area", "sides": [bracket(side), bracket(side)]},
                teaching("Area = side × side.", answer))


def rectangle_q(code, k, d):
    area, width = k * d, rt(1, d)
    length, perimeter = rt(k, d), rt(2 * (k + 1), d)
    answer = "Length %s cm, perimeter %s cm" % (length, perimeter)
    return item(code, ["A rectangle has area %d cm² and width %s cm." % (area, width),
                       "Find its exact length and its exact perimeter."],
                answer, {"task": "rectangle", "area": str(area), "width": width,
                         "length": length, "perimeter": perimeter},
                teaching("Length = area ÷ width.",
                         "%d ÷ %s = %s" % (area, width, length),
                         "Perimeter = 2 × (length + width).", perimeter))


def triangle_q(code, a, b):
    hyp = isqrt(a + b)
    perimeter = stext(gather([[hyp, 1], [1, a], [1, b]]))
    reason = "The longest side is √(%d + %d) = √%d = %d cm." % (a, b, a + b, hyp)
    return item(code, ["A right-angled triangle has shorter sides √%d cm and "
                       "√%d cm." % (a, b),
                       "Find its exact perimeter."],
                perimeter, {"task": "triangle", "legs": [rt(1, a), rt(1, b)],
                            "hypotenuse": str(hyp), "perimeter": perimeter},
                [words(reason)], solution=reason)


def equation_q(code, k, d):
    equation = "x√%d = %d" % (d, k * d)
    answer = "x = %s" % rt(k, d)
    return item(code, ["Solve. Give x in its simplest form.", equation],
                answer, {"task": "equation", "given": equation,
                         "value": rt(k, d)},
                teaching("Divide both sides by √%d and rationalise." % d, answer))


# ---- Public teaching stages ---------------------------------------------------

def numbers_first(rng):
    code = "surds.number_first"
    if rng is None:
        first, second, third, fourth = (4, 25), (16, 9), (4, 3), ("Sam", (9, 16))
    else:
        first = tuple(rng.sample(SQUARES, 2))
        second = tuple(rng.sample(SQUARES, 2))
        third = (rng.choice((4, 9, 25)), rng.choice(ROOTS))
        fourth = (rng.choice(NAMES), rng.choice(PYTHAGOREAN))
        need(first != second)
    return [number_identity(code, *first),
            number_split(code, *second),
            number_bridge(code, *third),
            false_rule("surds.false_rule", fourth[0], *fourth[1])]


def simplifying(rng):
    if rng is None:
        numbers = [12, 18, 50, 75]
    else:
        pool = sorted({s * r for s in (4, 9, 25) for r in ROOTS})
        numbers = rng.sample(pool, 4)
    return [simplify_q("surds.simplify", n) for n in numbers]


def bigger_squares(rng):
    if rng is None:
        plain, prime = [72, 200], [48, 98]
    else:
        pool = sorted({s * r for s in BIG_SQUARES for r in ROOTS})
        plain = rng.sample(pool, 2)
        pool = sorted({s * r for s in BIG_SQUARES for r in PRIMES} - set(plain))
        prime = rng.sample(pool, 2)
    ask = "Write in the form a√b, where b is prime."
    return ([simplify_q("surds.simplify", n) for n in plain]
            + [simplify_q("surds.prime", n, ask=ask) for n in prime])


def inside_root(rng):
    if rng is None:
        in1, in2, c1, c2, order = (3, 2), (4, 3), (2, 5), (3, 2), [(4, 3), (5, 2), (7, 1)]
    else:
        r = rng.randint
        in1, in2 = (r(2, 6), rng.choice(ROOTS)), (r(2, 6), rng.choice(ROOTS))
        need(in1 != in2)
        d, e = rng.sample(ROOTS, 2)
        c1, c2 = (r(2, 6), d), (r(2, 6), e)
        d, e = rng.sample(ROOTS, 2)
        order = [(r(2, 6), d), (r(2, 6), e), (r(4, 9), 1)]
    return [inside_q("surds.inside", *in1), inside_q("surds.inside", *in2),
            compare_q("surds.compare", c1, c2), order_q("surds.compare", order)]


def collecting(rng):
    if rng is None:
        cases = [[(3, 2), (5, 2)], [(7, 3), (-2, 3)],
                 [(1, 5), (4, 5), (-2, 5)], [(2, 2), (3, 3), (4, 2)]]
    else:
        r = rng.randint
        d, e = rng.sample(ROOTS, 2)
        a, b = sorted(rng.sample(range(1, 10), 2), reverse=True)
        f = rng.choice(ROOTS)
        cases = [[(r(1, 9), d), (r(1, 9), d)], [(a, e), (-b, e)],
                 [(r(1, 5), f), (r(2, 6), f), (-r(1, 4), f)],
                 [(r(1, 5), d), (r(1, 5), e), (r(1, 5), d)]]
    return [collect_q("surds.collect", case) for case in cases]


def simplify_then_collect(rng):
    if rng is None:
        cases = [[(1, 12), (1, 27)], [(1, 50), (-1, 8)],
                 [(1, 20), (1, 45), (-1, 5)], [(3, 8), (-1, 18)]]
    else:
        cases = []
        for kind in range(4):
            d = rng.choice((2, 3, 5))
            s, t, u = rng.sample((1, 4, 9, 16, 25), 3)
            need(max(s, t) > 1)
            if kind == 0:
                cases.append([(1, s * d), (1, t * d)])
            elif kind == 1:
                s, t = max(s, t), min(s, t)
                cases.append([(1, s * d), (-1, t * d)])
            elif kind == 2:
                cases.append([(1, s * d), (1, t * d), (-1, u * d)])
            else:
                cases.append([(rng.randint(2, 3), s * d), (-1, t * d)])
    return [collect_q("surds.simplify_collect", case) for case in cases]


def multiplying(rng):
    code = "surds.multiply"
    if rng is None:
        q1, q2, q3, q4 = ((1, 2), (1, 8)), ((1, 3), (1, 15)), ((2, 5), (3, 2)), (2, 3)
    else:
        d = rng.choice(ROOTS)
        q1 = ((1, d), (1, d * rng.randint(2, 4) ** 2))
        d, e = rng.sample(PRIMES, 2)
        q2 = ((1, d), (1, d * e))
        d, e = rng.sample(PRIMES, 2)
        q3 = ((rng.randint(2, 5), d), (rng.randint(2, 5), e))
        q4 = (rng.randint(2, 5), rng.choice(ROOTS))
    return [multiply_q(code, *q1), multiply_q(code, *q2), multiply_q(code, *q3),
            square_q(code, q4)]


def dividing(rng):
    code = "surds.divide"
    if rng is None:
        q1, q2, q3 = ((1, 20), (1, 5)), ((1, 72), (1, 2)), ((6, 10), (2, 5))
        q4 = ([(1, 50), (1, 18)], (1, 2))
    else:
        e, m = rng.choice(ROOTS), rng.randint(2, 9)
        q1 = ((1, e * m * m), (1, e))
        e, k = rng.sample(PRIMES, 2)
        q2 = ((1, e * k), (1, e))
        e, k = rng.sample(PRIMES, 2)
        b, m = rng.randint(2, 4), rng.randint(2, 5)
        q3 = ((b * m, e * k), (b, e))
        e = rng.choice((2, 3, 5))
        s, t = rng.sample((4, 9, 16, 25), 2)
        q4 = ([(1, e * s), (1, e * t)], (1, e))
    return [divide_q(code, *q1), divide_q(code, *q2), divide_q(code, *q3),
            divide_sum_q("surds.mixed", *q4)]


def one_bracket(rng):
    code = "expand.single"
    if rng is None:
        cases = [((1, 2), [(3, 1), (1, 2)]), ((1, 3), [(1, 3), (-4, 1)]),
                 ((2, 5), [(1, 5), (1, 1)]), ((1, 2), [(1, 6), (1, 8)])]
    else:
        r = rng.randint
        d1, d2, d3 = (rng.choice(ROOTS) for _ in range(3))
        d, e = rng.sample((2, 3, 5), 2)
        cases = [((1, d1), [(r(1, 6), 1), (1, d1)]),
                 ((1, d2), [(1, d2), (-r(1, 6), 1)]),
                 ((r(2, 4), d3), [(1, d3), (r(1, 5), 1)]),
                 ((1, d), [(1, d * e), (1, d * r(2, 4) ** 2)])]
    return [single_q(code, *case) for case in cases]


def two_brackets(rng):
    if rng is None:
        d1 = ([(2, 1), (1, 3)], [(1, 1), (1, 3)])
        d2 = ([(1, 1), (1, 2)], [(3, 1), (-1, 2)])
        s1, s2 = [(3, 1), (-1, 2)], [(1, 5), (1, 1)]
    else:
        r = rng.randint
        d, e = rng.choice(ROOTS), rng.choice(ROOTS)
        p, q = rng.sample(range(1, 6), 2)
        d1 = ([(p, 1), (1, d)], [(q, 1), (1, d)])
        d2 = ([(r(1, 5), 1), (1, e)], [(r(1, 5), 1), (-1, e)])
        need(d2[0][0][0] != d2[1][0][0])
        s1 = [(r(2, 6), 1), (-1, rng.choice(ROOTS))]
        s2 = [(1, rng.choice(ROOTS)), (r(1, 4), 1)]
    return [double_q("expand.double", *d1), double_q("expand.double", *d2),
            bsquare_q("expand.square", s1), bsquare_q("expand.square", s2)]


def conjugates(rng):
    code = "expand.conjugate"
    if rng is None:
        c1 = ([(3, 1), (1, 2)], [(3, 1), (-1, 2)])
        c2 = ([(1, 7), (-2, 1)], [(1, 7), (2, 1)])
        c3 = ([(2, 3), (1, 1)], [(2, 3), (-1, 1)])
        col = ([(1, 2), (1, 3)], [(1, 2), (1, 6)])
    else:
        r = rng.randint
        d, p = rng.choice(ROOTS), r(1, 6)
        need(p * p != d)
        c1 = ([(p, 1), (1, d)], [(p, 1), (-1, d)])
        d, p = rng.choice(ROOTS), r(1, 4)
        need(p * p != d)
        c2 = ([(1, d), (-p, 1)], [(1, d), (p, 1)])
        d, k = rng.choice(ROOTS), r(2, 3)
        c3 = ([(k, d), (1, 1)], [(k, d), (-1, 1)])
        d, e = rng.sample(PRIMES, 2)
        col = ([(1, d), (1, e)], [(1, d), (1, d * e)])
    return [double_q(code, *c1), double_q(code, *c2), double_q(code, *c3),
            double_q("expand.collect", *col)]


def rationalising(rng):
    if rng is None:
        q1, q2, q3 = ([(6, 1)], (1, 3)), ([(10, 1)], (1, 5)), ([(3, 1)], (2, 6))
        q4 = ([(4, 1), (1, 2)], (1, 2))
    else:
        r = rng.randint
        d1, d2, d3, d4 = rng.sample(ROOTS, 4)
        q1 = ([(r(2, 6) * d1, 1)], (1, d1))
        q2 = ([(r(2, 12), 1)], (1, d2))
        q3 = ([(r(1, 5), 1)], (r(2, 3), d3))
        q4 = ([(r(2, 9), 1), (r(1, 4), d4)], (1, d4))
    return [rat_single_q("rat.single", *q1), rat_single_q("rat.single", *q2),
            rat_single_q("rat.single", *q3), rat_single_q("rat.numerator", *q4)]


def conjugate_denominators(rng):
    if rng is None:
        q1 = ([(1, 1)], [(1, 3), (-1, 1)])
        q2 = ([(4, 1)], [(3, 1), (1, 5)])
        q3 = ([(1, 1), (1, 2)], [(1, 1), (-1, 2)])
        q4, target = ([(6, 1)], [(2, 1), (-1, 2)]), 2
    else:
        r = rng.randint
        d, p = rng.choice((2, 3, 5, 6, 7)), r(1, 3)
        need(p * p != d)
        q1 = ([(1, 1)], [(1, d), (-p, 1)])
        d, p, k = rng.choice(ROOTS), r(2, 4), r(1, 3)
        need(p * p > d)
        q2 = ([(k * (p * p - d), 1)], [(p, 1), (1, d)])
        d, a = rng.choice(ROOTS), r(1, 3)
        need(a * a != d)
        q3 = ([(a, 1), (1, d)], [(a, 1), (-1, d)])
        target, p, k = rng.choice(PRIMES), r(2, 4), r(1, 3)
        need(p * p > target)
        q4 = ([(k * (p * p - target), 1)], [(p, 1), (-1, target)])
    return [rat_conjugate_q("rat.conjugate", *q1),
            rat_conjugate_q("rat.conjugate", *q2),
            rat_conjugate_q("rat.conjugate", *q3),
            rat_conjugate_q("rat.target", *q4, target=target)]


def exact_values(rng):
    if rng is None:
        coefficients, product_case, radius = (3, 5, -2), (5, 3), 6
        name, compare_radius, approximation = "Sam", 10, "3"
    else:
        r = rng.randint
        coefficients = (r(2, 9), r(1, 9), -r(1, 9))
        product_case, radius = (r(2, 9), r(2, 9)), r(2, 12)
        name, compare_radius = rng.choice(NAMES), r(2, 10)
        approximation = rng.choice(("3", "3.2"))
    return [pi_sum("exact.pi_sum", coefficients),
            pi_times("exact.pi_product", *product_case),
            circle_q("exact.circle", radius),
            pi_compare("exact.compare", name, compare_radius, approximation)]


def using_surds(rng):
    if rng is None:
        side, rect, legs, eq = [(1, 1), (1, 5)], (4, 3), (3, 6), (3, 2)
    else:
        r = rng.randint
        side = [(r(1, 4), 1), (1, rng.choice(ROOTS))]
        rect = (r(2, 6), rng.choice(ROOTS))
        legs = rng.choice(LEGS)
        eq = (r(2, 6), rng.choice(PRIMES))
    return [area_q("apply.area", side), rectangle_q("apply.rectangle", *rect),
            triangle_q("apply.triangle", *legs), equation_q("apply.equation", *eq)]


def mixed_review(rng):
    if rng is None:
        sc, mul, rat, dbl = [(1, 45), (-1, 20)], ((1, 6), (1, 10)), ([(12, 1)], (1, 6)), \
            ([(1, 3), (2, 1)], [(1, 3), (-5, 1)])
    else:
        r = rng.randint
        d = rng.choice((2, 3, 5))
        s, t = sorted(rng.sample((4, 9, 16, 25), 2), reverse=True)
        sc = [(1, s * d), (-1, t * d)]
        d, e = rng.sample(PRIMES, 2)
        mul = ((1, d * e), (1, d * rng.choice(PRIMES)))
        d = rng.choice(ROOTS)
        rat = ([(r(2, 6) * d, 1)], (1, d))
        d = rng.choice(ROOTS)
        dbl = ([(1, d), (r(1, 5), 1)], [(1, d), (-r(1, 5), 1)])
    return [collect_q("surds.simplify_collect", sc),
            multiply_q("surds.multiply", *mul),
            rat_single_q("rat.single", *rat),
            double_q("expand.double", *dbl)]


BUILDERS = (
    numbers_first,
    simplifying,
    bigger_squares,
    inside_root,
    collecting,
    simplify_then_collect,
    multiplying,
    dividing,
    one_bracket,
    two_brackets,
    conjugates,
    rationalising,
    conjugate_denominators,
    exact_values,
    using_surds,
    mixed_review,
)


signature = ladder_kit.signature


def sections(seed):
    if len(BUILDERS) != len(plan.STAGES):
        raise ValueError("Surds builders and plan disagree")
    yield from ladder_kit.vary(
        "surds", BUILDERS, plan.STAGES, seed, plan.expected_form)
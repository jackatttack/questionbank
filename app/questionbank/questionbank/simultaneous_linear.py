"""Linear simultaneous equations v1: the whole ladder, 40 stages.

Role: generate, run · Part of: questionbank/simultaneous · Pure

Built to docs/SIMULTANEOUS_LINEAR.txt. The stages are written in four files:

    simultaneous_opening    1-16   meaning, elimination, negatives, zero
    simultaneous_scaling    17-26  multiplying one equation, then both
    simultaneous_forming    27-31  organising, contexts, Foundation review
    simultaneous_higher     32-40  Higher

linked(seed) draws each case that several stages come back to. Every case
has its own random stream, so a new one never changes the others.

    case      x and y in the first pair, x + y and 2x + y (stages 1-5, 10,
              17, 23, 35 and 36)
    two, three  one answer, solved by subtracting and by adding (8, 9, 10)
    signs, turned  the same coefficients, with x positive then negative (11, 13)
    fruit     symbols in stage 24, a shop in stage 30
    shared, shared_turned, signed  built in stage 23, solved in stage 25
    swap      the substitution chain (37, 38)
"""

from functools import partial
import inspect
from random import Random

from . import ladder_kit
from . import simultaneous_forming, simultaneous_higher
from . import simultaneous_opening, simultaneous_plan as plan
from . import simultaneous_scaling
from .simultaneous_model import Equation
from .simultaneous_work import chosen, need, scaled_both


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION
STAGES = plan.STAGES
instruction = plan.instruction

BUILDERS = (simultaneous_opening.BUILDERS + simultaneous_scaling.BUILDERS
            + simultaneous_forming.BUILDERS + simultaneous_higher.BUILDERS)


# ---- Linked cases ----------------------------------------------------

def _case(r):
    u, v = r.randint(1, 5), r.randint(3, 10)
    need(u < v)
    return u, v


def _two_ways(r):
    """5x + 2y and 3x + 2y, then 3x + 2y and 5x - 2y, with one answer."""
    a, b, c = r.randint(3, 7), r.randint(2, 5), r.randint(2, 6)
    x, y = r.randint(2, 6), r.randint(1, 6)
    need(a > c + 1 and b not in (a, c) and a * x > b * y and x != y)
    return a, c, b, x, y


def _opposites(r):
    """All four totals stay positive when x changes sign."""
    a, more, b = r.randint(2, 4), r.randint(2, 4), r.randint(2, 6)
    x, y = r.randint(1, 3), r.randint(3, 7)
    need(b not in (a, a + more) and (a + more) * x < b * y)
    return a, a + more, b, x, y


def _shared(r):
    """The second of two pairs can have a negative x and positive totals."""
    first, second, scale = scaled_both("x", shared=True)(r)
    need(any(first.a * s < first.b * t and second.a * s < second.b * t
             for s in range(1, 6) for t in range(2, 9)))
    return first, second, scale


def linked(seed):
    def draw(name, authored, make):
        rng = None if seed == 0 else Random("simultaneous.%s.%d" % (name, seed))
        return chosen(rng, authored, make, tries=5000)

    u, v = draw("case", (2, 8), _case)
    a, c, b, x, y = draw("two", (5, 3, 2, 4, 3), _two_ways)
    p, q, s, m, n = draw("signs", (2, 5, 3, 2, 4), _opposites)
    fruit = draw("fruit", (Equation(2, 3, 13), Equation(3, 2, 12), (3, 2)),
                 scaled_both("x", xs=(2, 6), ys=(2, 6), left=lambda k: k > 1, most=5,
                             test=lambda e, f, x, y: x != y))
    shared = draw("shared", (Equation(4, 3, 18), Equation(6, 5, 28), (3, 2)), _shared)
    signed = draw("signed", (Equation(3, 4, 17), Equation(5, -6, 3), (3, 2)),
                  scaled_both("y", signs=(1, -1), shared=True, xs=(2, 6), ys=(1, 5)))
    back = draw("turned", (-2, 5), partial(_turned, shared))
    swap = draw("swap", (4, 3, 1), lambda r: (r.randint(2, 7), r.randint(2, 6),
                                              r.randint(1, 6)))
    return {
        "case": (u, v),
        "first": Equation(1, 1, u + v), "second": Equation(2, 1, 2 * u + v),
        "two": (Equation.through(a, b, x, y), Equation.through(c, b, x, y)),
        "three": (Equation.through(c, b, x, y), Equation.through(a, -b, x, y)),
        "two_answer": (x, y),
        "signs": (Equation.through(p, s, m, n), Equation.through(q, s, m, n)),
        "turned": (Equation.through(p, s, -m, n), Equation.through(q, s, -m, n)),
        "fruit": fruit, "shared": shared, "signed": signed,
        "shared_turned": tuple(Equation.through(e.a, e.b, *back) for e in shared[:2]),
        "swap": swap,
    }


def _turned(shared, r):
    x, y = -r.randint(1, 5), r.randint(2, 8)
    need(all(Equation.through(e.a, e.b, x, y).c > 0 for e in shared[:2]))
    return x, y


# ---- The ladder ------------------------------------------------------

def reserved(link):
    """{the two equations: the stage that prints them with no other words}.

    An earlier stage must not draw one of these by chance, or the stage that
    comes back to it could never appear.
    """
    owners = (("three", 9), ("signs", 11), ("turned", 13), ("shared", 25),
              ("signed", 25), ("shared_turned", 25))
    return {tuple(e.text() for e in link[name][:2]): stage for name, stage in owners}


def without_clashes(build, stage, kept, rng):
    rows = build(rng)
    need(all(kept.get(tuple(row["prompt"]), stage) == stage for row in rows))
    return rows


def sections(seed):
    link = linked(seed)
    kept = reserved(link)
    builders = []
    for stage, build in enumerate(BUILDERS, 1):
        if "link" in inspect.signature(build).parameters:
            build = partial(build, link=link)
        builders.append(partial(without_clashes, build, stage, kept))
    yield from ladder_kit.vary(
        "simultaneous.linear", builders, plan.STAGES, seed, plan.expected_form)
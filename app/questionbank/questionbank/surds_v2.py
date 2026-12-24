"""Surds and exact values v2.

Role: generate · Part of: questionbank/surds · Pure

Preserve the exact arithmetic and approved mathematical conventions
of the original edition. Introduce each important manipulation in
isolation before combining it with other techniques.
"""

from math import isqrt

from . import surds as old
from . import surds_plan as original
from . import ladder_kit


TOPIC = original.TOPIC
KEY = original.KEY
VERSION = 2
ROOTS = old.ROOTS
PRIMES = old.PRIMES
signature = ladder_kit.signature


def choose(rng, default, pool):
    return default if rng is None else rng.choice(pool)


def whole(rng, default, low, high):
    return default if rng is None else rng.randint(low, high)


def different(rng, defaults, pool):
    return defaults if rng is None else tuple(rng.sample(pool, len(defaults)))


def judgement(question, wrong, explanation, rng, reference=False,
              name="Sam"):
    from .claim_check import judgement as assess
    return assess(question, wrong, explanation, rng, reference, name)
def guided_roots(rng):
    """Withdraw the supplied square factor over four examples."""
    d, e, f, g = different(rng, (2, 5, 7, 3), ROOTS)
    a = choose(rng, 2, (2, 3, 4))
    b = choose(rng, 3, (3, 4, 5))
    c = choose(rng, 2, (2, 3, 5))
    k = choose(rng, 4, (3, 4, 5))

    def guided(p, r, ask):
        n = p * p * r
        return old.value(
            "surds.simplify", "√%d" % n, old.rt(p, r),
            ask=ask,
            steps=old.teaching(
                "Find a square factor.",
                "√%d = √(%d × %d)" % (n, p*p, r),
                "Take the roots separately.",
                "√%d × √%d" % (p*p, r),
                "Evaluate the square root of %d." % (p*p),
                old.rt(p, r),
            ),
        )

    return [
        guided(a, d, "Use %d = %d × %d to simplify." %
               (a*a*d, a*a, d)),
        guided(b, e, "Use the square factor %d to simplify." % (b*b)),
        guided(c, f, "Find a square factor and simplify."),
        guided(k, g, "Simplify fully."),
    ]


def reversing(rng):
    """Matched examples in both directions."""
    d, e = different(rng, (5, 7), ROOTS)
    a, b = different(rng, (3, 4), range(2, 8))

    def pair(k, r):
        n = k*k*r
        outward = old.simplify_q(
            "surds.simplify", n,
            ask="Simplify by taking a square factor outside the root.")
        inward = old.inside_q("surds.inside", k, r)
        inward["teaching_steps"] = old.teaching(
            "Write the outside number as a square root.",
            "√%d × √%d" % (k*k, r),
            "Multiply the numbers inside the roots.",
            "√%d" % n,
        )
        return [outward, inward]

    rows = pair(a, d) + pair(b, e)
    rows[3] = judgement(
        rows[3], "√%d" % (b*e),
        "Moving %d inside the root multiplies %d by %d squared." %
        (b, e, b),
        rng, name="Jo")
    return rows


def collect_worked(raw):
    """Keep the intermediate line where like roots become visible."""
    simplified = [old.tidy(list(t)) for t in raw]
    answer = old.stext(old.gather(simplified))
    old.need(answer != "0")
    return old.value(
        "surds.simplify_collect", old.stext(raw), answer,
        steps=old.teaching(
            "Simplify the roots before collecting.",
            old.stext(simplified),
            "Collect terms with the same square root.",
            answer,
        ),
    )


def one_hidden(rng):
    """Only one unsimplified surd in each expression."""
    d, e, f, g = different(rng, (2, 3, 5, 7), ROOTS)
    a = whole(rng, 2, 2, 5)
    b = whole(rng, 3, 2, 5)
    c = whole(rng, 4, 2, 5)
    k = whole(rng, 3, 2, 5)
    m = whole(rng, 2, 2, 4)
    return [
        collect_worked([(1, d), (1, a*a*d)]),
        collect_worked([(1, b*b*e), (2, e)]),
        collect_worked([(1, c*c*f), (-1, f)]),
        collect_worked([(m, k*k*g), (-1, g)]),
    ]


def both_hidden(rng):
    """Make both simplification steps visible in the working."""
    d, e, f, g = different(rng, (3, 2, 5, 7), ROOTS)
    a, b = sorted(different(rng, (2, 3), range(2, 6)))
    p, q = sorted(different(rng, (2, 5), range(2, 7)))
    k = whole(rng, 3, 2, 4)
    return [
        collect_worked([(1, a*a*d), (1, b*b*d)]),
        collect_worked([(1, q*q*e), (-1, p*p*e)]),
        collect_worked([(1, a*a*f), (1, b*b*f), (-1, f)]),
        collect_worked([(k, b*b*g), (-1, a*a*g)]),
    ]


def operations(rng):
    """Same operands, different operation, different structure."""
    d, e = different(rng, (3, 5), ROOTS)
    a, b = different(rng, (2, 3), range(2, 7))

    def pair(p, q, r):
        x, y = (p, r), (q, r)
        add = old.collect_q("surds.collect", [x, y])
        add["teaching_steps"] = old.teaching(
            "Add the coefficients of the matching roots.",
            "(%d + %d)√%d" % (p, q, r),
            "Keep the same square root.",
            add["result"],
        )
        mul = old.multiply_q("surds.multiply", x, y)
        mul["teaching_steps"] = old.teaching(
            "Multiply the coefficients and the roots separately.",
            "%d × %d × √%d × √%d" % (p, q, r, r),
            "A square root multiplied by itself gives the number inside.",
            "%d × %d" % (p*q, r),
            "Multiply.",
            mul["result"],
        )
        return [add, mul]

    rows = pair(1, 1, d) + pair(a, b, e)
    rows[3] = judgement(
        rows[3], old.rt(a+b, e),
        "The coefficients multiply to %d. The matching roots multiply to %d." %
        (a*b, e),
        rng, reference=True, name="Sam")
    return rows


def brackets(rng):
    """One changed sign reveals where the middle terms go."""
    d, e = different(rng, (3, 5), ROOTS)
    a, b = different(rng, (4, 2), range(2, 7))

    def example(k, r, sign):
        left = [(k, 1), (1, r)]
        right = [(k, 1), (sign, r)]
        code = "expand.double" if sign == 1 else "expand.conjugate"
        q = old.double_q(code, left, right)
        products = [old.times_terms(list(x), list(y))
                    for x in left for y in right]
        q["teaching_steps"] = old.teaching(
            "Multiply each term in the first bracket by both terms in the second.",
            old.stext(products),
            ("Collect the two matching surds." if sign == 1 else
             "The two surd terms have opposite signs and cancel."),
            q["result"],
        )
        return q

    rows = [example(a, d, 1), example(a, d, -1),
            example(b, e, 1), example(b, e, -1)]
    rows[3] = judgement(
        rows[3], str(b*b+e),
        "The middle terms cancel, leaving %d minus %d." % (b*b, e),
        rng, name="Mia")
    return rows


def single_denominators(rng):
    """Start with a unit numerator, then introduce cancellation."""
    d, e, f, g = different(rng, (2, 3, 5, 7), ROOTS)
    k = whole(rng, 3, 2, 6)
    m = whole(rng, 2, 2, 5)

    def example(n, r):
        q = old.rat_single_q("rat.single", [(n, 1)], (1, r))
        top = old.rt(n, r)
        middle = old.over(top, str(r))
        steps = old.teaching(
            "Multiply the numerator and denominator by the same root.",
            old.over("%d × √%d" % (n, r), "√%d × √%d" % (r, r)),
            "The denominator is now a whole number.",
            middle,
        )
        if middle != q["result"]:
            steps += old.teaching("Cancel the common numerical factor.",
                                  q["result"])
        q["teaching_steps"] = steps
        return q

    return [example(1, d), example(1, e),
            example(k*f, f), example(m*g, g)]


def conjugate_bridge(rng):
    """First evaluate the product needed in the next question."""
    d, e = different(rng, (3, 2), (2, 3, 5, 6, 7))
    a = whole(rng, 2, 2, 4)
    b = whole(rng, 3, 2, 5)
    old.need(a*a > d and b*b > e)

    def pair(k, r, sign):
        den = [(k, 1), (sign, r)]
        conj = [(k, 1), (-sign, r)]
        n = k*k-r
        product = old.double_q("expand.conjugate", den, conj)
        product["prompt"].insert(0, "Expand and simplify.")
        product["teaching_steps"] = old.teaching(
            "The middle terms cancel.",
            "%d - %d" % (k*k, r),
            "Subtract.",
            str(n),
        )
        q = old.rat_conjugate_q("rat.conjugate", [(1, 1)], den)
        q["prompt"].insert(0, "Rationalise the denominator.")
        q["teaching_steps"] = old.teaching(
            "Multiply the top and bottom by %s." % old.bracket(conj),
            old.over(old.stext(conj), old.bracket(den) + old.bracket(conj)),
            "The denominator is %d - %d." % (k*k, r),
            q["result"],
        )
        return [product, q]

    rows = pair(a, d, 1) + pair(b, e, -1)
    wrong = "(%d - √%d)/%d" % (b, e, b*b-e)
    rows[3] = judgement(
        rows[3], wrong,
        "The conjugate has a plus sign. Multiply the numerator and denominator by it.",
        rng, name="Ali")
    return rows


def independent(rng):
    """Recall earlier methods without a heading that gives them away."""
    d, e, f, g = different(rng, (7, 5, 3, 2), ROOTS)
    a = whole(rng, 6, 3, 8)
    b = whole(rng, 3, 2, 5)
    c = whole(rng, 4, 2, 6)
    k = whole(rng, 5, 2, 7)
    return [
        old.simplify_q("surds.simplify", a*a*d),
        collect_worked([(1, b*b*e), (c, e)]),
        old.bsquare_q("expand.square", [(k, 1), (1, f)]),
        old.rat_conjugate_q("rat.conjugate", [(c, 1)],
                            [(a, 1), (-1, g)]),
    ]


def inherited(index):
    title, codes, instruction = original.STAGES[index-1]
    return title, instruction, old.BUILDERS[index-1], tuple(codes.split())


def stage(title, instruction, builder, codes):
    codes = tuple(codes.split())
    if len(codes) == 1:
        codes *= 4
    if len(codes) != 4:
        raise ValueError("Four question positions required")
    return title, instruction, builder, codes


STAGES = (
    inherited(1),
    stage("Finding a square factor",
          "Use a square factor to simplify each root.",
          guided_roots, "surds.simplify"),
    inherited(2),
    inherited(3),
    stage("Inside and outside the root",
          "Follow each instruction. Notice how the two operations undo one another.",
          reversing,
          "surds.simplify surds.inside surds.simplify surds.inside"),
    inherited(4),
    inherited(5),
    stage("One root needs simplifying",
          "Simplify the root with a square factor, then collect.",
          one_hidden, "surds.simplify_collect"),
    stage("Simplifying both roots",
          "Simplify each root before collecting like terms.",
          both_hidden, "surds.simplify_collect"),
    stage("Adding or multiplying?",
          "Look carefully at the operation between the surds. Simplify fully.",
          operations,
          "surds.collect surds.multiply surds.collect surds.multiply"),
    inherited(7),
    inherited(8),
    inherited(9),
    stage("Changing one sign",
          "Expand each pair of brackets. What happens to the middle terms?",
          brackets,
          "expand.double expand.conjugate expand.double expand.conjugate"),
    inherited(10),
    inherited(11),
    stage("A whole number underneath",
          "Rationalise each denominator and simplify your answer.",
          single_denominators, "rat.single"),
    inherited(12),
    stage("Choosing the conjugate",
          "Use the product in each pair to help rationalise the fraction.",
          conjugate_bridge,
          "expand.conjugate rat.conjugate expand.conjugate rat.conjugate"),
    inherited(13),
    inherited(14),
    inherited(15),
    stage("Independent practice",
          "Give each answer in its simplest exact form.",
          independent,
          "surds.simplify surds.simplify_collect expand.square rat.conjugate"),
    inherited(16),
)


BUILDERS = tuple(row[2] for row in STAGES)


def instruction(stage):
    return STAGES[stage-1][1]


def expected_form(stage, position):
    return original.form_id(STAGES[stage-1][3][position-1])


def sections(seed):
    for title, rows in ladder_kit.vary(
            "surds.v2", BUILDERS, STAGES, seed, expected_form,
            attempts=250, retry=(ValueError, ZeroDivisionError)):
        for question in rows:
            question["version"] = VERSION
        yield title, rows
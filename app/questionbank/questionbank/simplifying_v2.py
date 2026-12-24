"""Simplifying expressions v2: from repeated addition to connected algebra.

Role: plan, generate · Part of: questionbank/simplifying · Pure

The opening isolates one new difficulty at a time. Products and division
restart with simple arithmetic. The final block brings the operations
together. Existing v1 mathematical families remain available unchanged.
"""

from fractions import Fraction as F

from . import simplifying as old
from . import expanding_model as model
from . import ladder_kit
from .claim_check import judgement
from .expanding_questions import maths, words


TOPIC = old.TOPIC
KEY = old.KEY
VERSION = 2


# ---- Teaching plan ---------------------------------------------------

STAGES = (
    ("Repeated addition",
     "Write each sum as a multiple of the letter."),
    ("Adding multiples",
     "Add the coefficients. Keep the letter unchanged."),
    ("The hidden one",
     "A letter on its own means one of that letter."),
    ("Subtracting terms",
     "Subtract the coefficients of like terms."),
    ("Adding and subtracting",
     "Work from left to right, keeping each sign with its term."),
    ("Which terms belong together?",
     "Simplify where possible. Some expressions are already simplified."),
    ("Letters and numbers",
     "Collect the letter terms. Leave the constant separate."),
    ("Collecting in two groups",
     "Collect the letters together and the numbers together."),
    ("Two different letters",
     "Collect each family of like terms separately."),
    ("Two letters and a constant",
     "Collect like terms, including the number terms."),
    ("When subtraction gives a negative",
     "Simplify each expression. Pay attention to the order."),
    ("Starting with a negative",
     "Keep the minus sign with the first term."),
    ("When terms cancel",
     "Equal and opposite terms add to zero."),
    ("Mixed signs",
     "Simplify fully. Keep every sign with its term."),
    ("Different powers",
     "Look carefully at the power of each letter. Simplify where possible."),
    ("Products in a different order",
     "Remember that changing the order of factors does not change a product."),
    ("Fractions of a letter",
     "Collect like terms using exact fractions."),
    ("Mistakes and missing terms",
     "Explain each mistake. Then find each missing term."),
    ("Perimeters",
     "Write a simplified expression for each perimeter."),
    ("Collecting review",
     "Simplify each expression as far as possible."),
    ("Writing products",
     "Write each product without multiplication signs. Put numbers first."),
    ("Multiplying coefficients",
     "Multiply the numerical factors together."),
    ("Repeated letters",
     "Use powers to write repeated multiplication."),
    ("Different letters",
     "Write each product as a single term."),
    ("Numbers and repeated letters",
     "Multiply the coefficients and combine repeated letters."),
    ("Several factors",
     "Group the numbers and the repeated letters."),
    ("Signed products",
     "Work out the sign of each product before multiplying."),
    ("Dividing by a number",
     "Divide the coefficient. Keep the letters unchanged."),
    ("Cancelling common letters",
     "Cancel factors common to both terms. Assume divisors are non-zero."),
    ("Dividing powers",
     "Simplify fully. Assume divisors are non-zero."),
    ("Powers of a product",
     "Raise every factor inside the bracket to the power shown."),
    ("Combining operations",
     "Evaluate powers first. Then multiply and divide from left to right."),
    ("Areas",
     "Write a simplified expression for the area of each rectangle."),
    ("Adding or multiplying?",
     "Simplify both expressions in each question. Compare the results."),
    ("Coefficients and powers",
     "Simplify each expression. Check which factors the power applies to."),
    ("Perimeter and area",
     "Compare the perimeter and area of each pair of identical rectangles."),
    ("Checking algebra",
     "Explain each mistake, then find the missing terms."),
    ("Working backwards",
     "Find the missing term that makes each statement true."),
    ("Independent review",
     "Choose the operation needed and simplify fully."),
    ("Connected reasoning",
     "Use the information given. Show how you reach each answer."),
)


def instruction(stage):
    return STAGES[stage - 1][1]


# ---- Exact question families -----------------------------------------

t = old.t
C = old.C


def collect(code, *terms):
    """Include unchanged expressions and complete cancellation deliberately."""
    source = old.text(terms)
    result = model.collect(terms)
    answer = old.text(result)
    if not result:
        return old.item(
            "collect.cancel", source, "0", {"task": "collect"},
            [words("Each term has an equal and opposite term."),
             maths(source + " = 0")])
    if source == answer:
        return old.item(
            "collect.unlike", source, answer, {"task": "unchanged"},
            [words("There are no like terms to combine."), maths(answer)])
    return old.collect("collect." + code, list(terms))


def one(code, name, *coefficients):
    return collect(code, *(t(c, name) for c in coefficients))


def product(code, *factors):
    return old.product("products." + code, factors)


def divide(result, divisor):
    return old.quotient("products.quotient", result, divisor)


def power(base, exponent):
    return old.power("products.powers", base, exponent)


def contrast(first, second):
    return old.contrast("products.squared", first, second)


def missing(left, hidden, after=(), subtract=False):
    return old.missing("collect.missing", left, hidden, after, subtract)


def perimeter(width, height):
    return old.perimeter("collect.perimeter", [width], [height])


def area(width, height):
    return old.area("products.area", width, height)


def values(rng, authored=(3, 5, 2, 4)):
    if rng is None:
        return authored
    return tuple(rng.sample(range(2, 10), 4))


def letters(rng):
    if rng is None:
        return "x", "y", "a", "b"
    return tuple(rng.sample(old.LETTERS, 4))


# ---- Collecting like terms -------------------------------------------

def repeated(rng):
    x, y, a, b = letters(rng)
    return [
        one("implicit_one", x, 1, 1),
        one("implicit_one", y, 1, 1, 1),
        one("implicit_one", a, 1, 1, 1, 1),
        one("implicit_one", b, 1, 1, 1, 1, 1),
    ]


def adding(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        one("positive", x, p, q),
        one("positive", y, q, r),
        one("positive", a, r, s, p),
        one("positive", b, s, p, q),
    ]


def hidden(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        one("implicit_one", x, p, 1),
        one("implicit_one", y, 1, q),
        one("implicit_one", a, r, 1, 1),
        one("implicit_one", b, 1, s, 1),
    ]


def subtraction(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        one("subtract", x, p + q, -q),
        one("subtract", y, q + r, -r),
        one("implicit_one", a, r, -1),
        one("subtract", b, p + q + s, -q, -s),
    ]


def combining(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        one("subtract", x, p, q, -p),
        one("subtract", y, q + r, -r, p),
        one("subtract", a, p + q, -1, -q),
        one("subtract", b, p + s, -p, q, -1),
    ]


def unlike(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    x, y = old.ordered(x + y)
    return [
        one("positive", a, p, p),
        judgement(
            collect("unlike", t(p, x), C(q)),
            "%d%s" % (p+q, x),
            "One term contains %s and the other is a number. They cannot be collected." % x,
            rng, name="Sam"),
        collect("unlike", t(p, x), t(q, y)),
        collect("two_variables", t(s, x), t(r, y), t(1, x)),
    ]


def constants(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        collect("constants", t(p, x), t(q, x), C(r)),
        collect("constants", t(q, y), C(s), t(r, y)),
        collect("constants", C(p), t(s, a), t(1, a)),
        collect("constants", t(p + q, b), C(r), t(-q, b)),
    ]


def two_groups(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        collect("constants", t(p, x), C(q), t(r, x), C(s)),
        collect("constants", C(r), t(q, y), C(s), t(1, y)),
        collect("constants", t(p + q, a), C(r), t(-q, a), C(s)),
        collect("constants", t(p, b), C(q + s), t(r, b), C(-s)),
    ]


def variables(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    code = "two_variables"
    return [
        collect(code, t(p, x), t(q, x), t(r, y), t(s, y)),
        collect(code, t(q, a), t(p, b), t(r, a), t(1, b)),
        collect(code, t(p + r, x), t(q, y), t(-p, x), t(s, y)),
        collect(code, t(p, b), t(q + r, a), t(1, b), t(-q, a)),
    ]


def three_groups(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    code = "two_variables"
    return [
        collect(code, t(p, x), t(q, y), C(s), t(r, x)),
        collect(code, t(q, a), C(p), t(r, b), C(s), t(1, a)),
        collect(code, t(p, x), t(r, y), C(q), t(s, x), t(1, y)),
        collect(code, t(p + q, a), C(s), t(r, b),
                t(-p, a), t(1, b), C(q)),
    ]


def negative_results(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        one("negative", x, p, -(p + q)),
        one("negative", y, 1, -r),
        one("negative", a, p, q, -(p + q + r)),
        one("negative", b, r, -(r + p + s), s),
    ]


def negative_start(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        one("negative", x, -p, p + q),
        one("negative", y, -(q + r), q),
        judgement(
            one("negative", a, -r, -s),
            "%d%s" % (r+s, a),
            "Both terms are negative. Together they give negative %d lots of %s." %
            (r+s, a),
            rng, reference=True, name="Mia"),
        one("negative", b, -1, -s, p + s + 1),
    ]


def cancelling(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        one("cancel", x, p, -p),
        one("cancel", y, -q, q),
        collect("cancel", t(r, a), C(s), t(-r, a)),
        collect("cancel", t(p, x), t(q, y), t(-p, x), t(-q, y)),
    ]


def signed(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        collect("negative", t(-p, x), C(r), t(q, x)),
        collect("negative", t(-q, a), t(r, b), t(-s, a)),
        collect("negative", t(p, x), t(-q, y), t(-p-r, x), t(1, y)),
        collect("negative", C(-p), t(-r, b), C(q), t(s, b)),
    ]


def different_powers(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        one_power(x, p, q),
        collect("powers", t(p, y, 2), t(q, y)),
        collect("powers", t(p, a, 2), t(r, a), t(q, a, 2)),
        collect("powers", t(p, b, 2), t(-r, b),
                t(1, b, 2), t(-s, b)),
    ]


def one_power(name, p, q):
    return collect("powers", t(p, name, 2), t(q, name, 2))


def reordered(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    note = "Changing the order of the letters leaves the product unchanged."
    def make(parts):
        return old.reordered("collect.products", parts, note)
    return [
        make([(1, x+y), (1, y+x)]),
        make([(p, a+b), (q, b+a)]),
        make([(p+q, x+y), (-q, y+x)]),
        make([(r, a+b), (s, a), (-1, b+a)]),
    ]


def fraction_terms(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng, (2, 3, 4, 5))
    return [
        one("fractions", x, F(1, p), F(1, p)),
        one("fractions", y, F(1, q), F(1, 2*q)),
        one("fractions", a, F(r-1, r), -F(1, 2*r)),
        one("fractions", b, F(2, s), -F(1, 3*s)),
    ]


def collecting_review(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        collect("negative", t(-p, x), C(q), t(r, x), C(-s)),
        collect("cancel", t(q, a), t(p, b), t(-q, a)),
        collect("powers", t(r, y, 2), t(s, y), t(-p, y, 2)),
        collect("unlike", t(q, x, 2), C(r)),
    ]


# ---- Products and division -------------------------------------------

def writing_products(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        product("coefficient", C(p), t(1, x)),
        product("coefficient", t(1, y), C(q)),
        product("multiple", t(1, a), t(1, b)),
        product("multiple", t(1, b), t(1, a)),
    ]


def coefficients(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        product("coefficient", C(p), t(q, x)),
        product("coefficient", t(q, y), C(r)),
        product("coefficient", C(r), C(s), t(1, a)),
        product("coefficient", C(p), t(q, b), C(s)),
    ]


def repeated_letters(rng):
    x, y, a, b = letters(rng)
    return [
        product("squared", t(1, x), t(1, x)),
        product("squared", t(1, y), t(1, y), t(1, y)),
        product("squared", t(1, a, 2), t(1, a)),
        product("squared", t(1, b, 2), t(1, b, 2)),
    ]


def different_letters(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        product("multiple", t(p, x), t(1, y)),
        product("multiple", t(1, b), t(q, a)),
        product("multiple", t(r, x), t(s, y)),
        product("multiple", t(p, b), t(q, a)),
    ]


def same_letters(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        product("squared", t(p, x), t(1, x)),
        judgement(
            product("squared", t(q, y), t(r, y)),
            "%d%s" % (q*r, y),
            "The numbers multiply to %d. The letter occurs twice as a factor, so it is squared." %
            (q*r),
            rng, name="Ali"),
        product("squared", t(r, a, 2), t(s, a)),
        product("squared", t(p, b, 2), t(q, b, 2)),
    ]


def several(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        product("multiple", t(1, x), t(1, y), t(1, x)),
        product("multiple", t(p, a), t(1, b), t(q, a)),
        product("multiple", t(r, x+y), t(s, x)),
        product("multiple", t(p, a+b), t(q, a+b)),
    ]


def signed_products(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        product("signed", C(-p), t(q, x)),
        product("signed", t(r, y), C(-s)),
        product("signed", t(-p, a), t(q, b)),
        product("signed", t(-r, x), t(-s, x)),
    ]


def divide_numbers(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        divide(t(p, x), C(q)),
        divide(t(1, y), C(r)),
        divide(t(q, a+b), C(s)),
        divide(t(-r, b), C(p)),
    ]


def cancel_letters(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        divide(C(p), t(1, x)),
        divide(C(q), t(r, y)),
        divide(t(r, b), t(1, a)),
        divide(t(s, x), t(p, y)),
    ]


def divide_powers(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        divide(t(1, x), t(1, x)),
        divide(t(p, y), t(q, y)),
        divide(t(r, a, 2), t(1, a)),
        divide(t(s, b), t(p, b, 2)),
    ]


def powers(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        power(t(p, x), 2),
        judgement(
            power(t(-q, y), 2),
            "-%d%s²" % (q*q, y),
            "The brackets include the minus sign. Two negative factors give a positive product.",
            rng, name="Jo"),
        power(t(r, a+b), 2),
        power(t(2 + s % 2, b), 3),
    ]


def combined(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        old.combined_divide("products.combined", t(p, x), t(q, y), C(p)),
        old.combined_divide("products.combined", t(q, a, 2), t(r, a), t(q, a)),
        old.combined_power("products.combined", t(2, b), 2, t(s, b)),
        old.combined_power("products.combined", t(-p, x), 2, t(q, y)),
    ]


def areas(rng):
    p, q, r, s = values(rng)
    return [
        area(t(1, "x"), C(p)),
        area(t(q, "x"), C(r)),
        area(t(p, "x"), t(q, "y")),
        area(t(r, "x"), t(s, "x")),
    ]


# ---- Connections and independent work --------------------------------

def contrasts(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        contrast(t(1, x), t(1, x)),
        contrast(t(p, y), t(q, y)),
        contrast(t(r, a), t(-s, a)),
        contrast(t(p, b, 2), t(q, b, 2)),
    ]


def power_contrasts(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        product("squared", C(p), t(1, x, 2)),
        power(t(p, x), 2),
        product("signed", C(-q), t(1, y, 2)),
        power(t(-q, y), 2),
    ]


def geometry_pairs(rng):
    p, q, r, s = values(rng, (3, 2, 5, 4))
    width = t(p, "x")
    first = t(q, "x")
    second = t(q, "y")
    return [
        perimeter(width, first),
        area(width, first),
        perimeter(width, second),
        area(width, second),
    ]


def backwards(rng):
    x, y, a, b = letters(rng)
    p, q, r, s = values(rng)
    return [
        missing([t(p, x)], t(q, x)),
        missing([t(p + r, y)], t(r, y), subtract=True),
        missing([t(p, a), t(q, b)], t(r, a), [C(s)]),
        missing([t(p, x, 2), t(q, x)], t(r, x, 2), subtract=True),
    ]


def connected(rng):
    p, q, r, s = values(rng, (4, 3, 5, 2))
    return [
        old.perimeter("collect.perimeter", [t(p, "x"), C(q)],
                      [t(1, "x"), C(-s)]),
        area(t(r, "x", 2), t(s, "x")),
        missing([t(p, "x"), C(q)], t(r, "x"), [C(-s)]),
        contrast(t(p, "xy"), t(-q, "xy")),
    ]


BUILDERS = (
    repeated, adding, hidden, subtraction, combining,
    unlike, constants, two_groups, variables, three_groups,
    negative_results, negative_start, cancelling, signed,
    different_powers, reordered, fraction_terms, old.mistakes,
    old.perimeters, collecting_review,
    writing_products, coefficients, repeated_letters, different_letters,
    same_letters, several, signed_products, divide_numbers,
    cancel_letters, divide_powers, powers, combined, areas,
    contrasts, power_contrasts, geometry_pairs, old.mistakes,
    backwards, old.mixed, connected,
)


def checking(rng):
    """Use independent numeric choices for a second diagnostic stage."""
    if rng is None:
        from random import Random
        rng = Random("simplifying.v2.checking")
    return old.mistakes(rng)


BUILDERS = BUILDERS[:36] + (checking,) + BUILDERS[37:]


def sections(seed):
    """Keep the v2 seed namespace independent of the saved v1 edition."""
    from random import Random

    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")
    if len(BUILDERS) != len(STAGES):
        raise ValueError("Simplifying v2 plan and builders disagree")

    seen = set()
    for index, builder in enumerate(BUILDERS):
        for attempt in range(200):
            rng = (None if seed == 0 and attempt == 0 else
                   Random("simplifying.v2.%d.%d.%d" %
                          (index, seed, attempt)))
            try:
                rows = builder(rng)
            except ValueError:
                if rng is None:
                    raise
                continue

            marks = [ladder_kit.signature(q) for q in rows]
            if len(rows) != 4:
                raise ValueError("Expected four questions in " + STAGES[index][0])
            if len(set(marks)) == 4 and not seen.intersection(marks):
                break
        else:
            raise ValueError("Could not vary " + STAGES[index][0])

        seen.update(marks)
        for q in rows:
            q["version"] = VERSION
        yield STAGES[index][0], rows
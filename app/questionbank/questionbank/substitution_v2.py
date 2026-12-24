"""Substitution v2: build confidence before combining techniques.

Role: plan, generate · Part of: questionbank/substitution · Pure

Reuses the exact evaluation, table, comparison and formula families.
Linked examples share their inputs on every seed. Squares, cubes and
reciprocals appear independently before comparisons can require them.
"""

from fractions import Fraction as F

from . import ladder_kit
from . import substitution as old
from .expanding_questions import maths, words


TOPIC = old.TOPIC
KEY = old.KEY
VERSION = 2


# ---- Teaching plan ---------------------------------------------------

STAGES = (
    ("Replacing a letter",
     "Replace the letter with its value, then calculate."),
    ("Multiplication without a sign",
     "A number beside a letter means multiplication."),
    ("Two operations",
     "Substitute first. Multiply before adding or subtracting."),
    ("The order matters",
     "Check which quantity is being subtracted."),
    ("Substituting zero",
     "A term multiplied by zero becomes zero."),
    ("Two letters",
     "Replace each letter with its own value."),
    ("Products of two letters",
     "Write the multiplication signs as you substitute."),
    ("Using a letter more than once",
     "Replace every occurrence of each letter."),
    ("A negative input",
     "Put each negative value in brackets when substituting."),
    ("Multiplying negative values",
     "Check the sign of the product before calculating."),
    ("Subtracting negative values",
     "Write the subtraction in full before simplifying."),
    ("Two negative inputs",
     "Use brackets around both negative values."),
    ("Signed expressions",
     "Choose the correct order of operations."),
    ("Decimal values",
     "Substitute the decimals carefully. Work without a calculator."),
    ("Fractional values",
     "Multiply by the fraction before adding or subtracting."),
    ("Squares",
     "Square the letter before doing the other operations."),
    ("Squaring a negative value",
     "Put the negative input in brackets before squaring."),
    ("What is being squared?",
     "Compare the four expressions carefully. Use the same value throughout."),
    ("Cubes",
     "A cube is a product of three identical factors."),
    ("One bracket",
     "Substitute, then work out the bracket first."),
    ("Powers and two brackets",
     "Calculate each bracket before applying the outside operation."),
    ("Fractions with a numerator",
     "Calculate the entire numerator before dividing."),
    ("Fractions with a denominator",
     "Calculate the entire denominator before dividing."),
    ("Reciprocals",
     "Find the reciprocal by dividing one by the supplied value."),
    ("Square roots",
     "Find the value under the root sign first."),
    ("Three letters",
     "Keep track of all three values and check the order of operations."),
    ("Tables of values",
     "Work through the inputs in order. Complete every entry."),
    ("Finding mistakes",
     "Explain the mistake and give the correct value."),
    ("Using formulae",
     "Substitute all the given values. You may use a calculator."),
    ("Comparing expressions",
     "Evaluate both expressions before deciding which is larger."),
    ("Independent mixed review",
     "Work out each answer. Show the important steps."),
    ("Connected review",
     "Choose your method and explain comparisons where appropriate."),
)


# ---- Shared construction ---------------------------------------------

def instruction(stage):
    return STAGES[stage - 1][1]


def parameters(rng):
    if rng is None:
        return 3, 5, 2, 4
    return tuple(rng.sample(range(2, 13), 4))


def names(rng):
    return ("x", "a", "n", "y") if rng is None else tuple(
        rng.sample(old.LETTERS, 4))


def one(code, expression, letter, value, rule):
    return old.evaluate(
        code, expression, ((letter, value),),
        lambda given: rule(given[letter]))


def pair(code, expression, a, b, rule):
    return old.evaluate(
        code, expression, (("a", a), ("b", b)),
        lambda given: rule(given["a"], given["b"]))


def triple(expression, a, b, c, rule):
    return old.evaluate(
        "evaluate.three_variables", expression,
        (("a", a), ("b", b), ("c", c)),
        lambda v: rule(v["a"], v["b"], v["c"]))


def guided(question, explanation, lines):
    question["teaching_steps"] = (
        [words(explanation)] + [maths(line) for line in lines]
        + [maths(question["result"])])
    return question


# ---- Positive values and zero ----------------------------------------

def replacing(rng):
    p, q, r, s = parameters(rng)
    x, a, n, y = names(rng)
    code = "substitute.linear"
    k = 2 if rng is None else rng.randint(1, 9)
    h = 4 if rng is None else rng.randint(2, 9)
    d = 1 if rng is None else rng.randint(1, r - 1)
    total = 10 if rng is None else s + rng.randint(2, 12)
    return [
        one(code, "%s + %d" % (x, k), x, p, lambda v: v+k),
        one(code, "%d + %s" % (h, a), a, q, lambda v: h+v),
        one(code, "%s - %d" % (n, d), n, r, lambda v: v-d),
        one(code, "%d - %s" % (total, y), y, s, lambda v: total-v),
    ]


def multiplication(rng):
    p, q, r, s = parameters(rng)
    x, a, n, y = names(rng)
    return [
        one("substitute.single", str(c) + letter, letter, value,
            lambda v, c=c: c * v)
        for c, letter, value in (
            (2, x, p), (3, a, q), (p, n, r), (q, y, s))
    ]


def order(rng):
    p, q, r, s = parameters(rng)
    total = p * q + s
    code = "substitute.linear"
    return [
        one(code, "%dx - %d" % (p, r), "x", q,
            lambda x: p*x-r),
        one(code, "%d - %dx" % (total, p), "x", q,
            lambda x: total-p*x),
        one(code, "%d + %da" % (q, r), "a", s,
            lambda a: q+r*a),
        one(code, "%da + %d" % (r, q), "a", s,
            lambda a: r*a+q),
    ]


def judgement(question, wrong, explanation, rng, reference=False,
              name="Sam"):
    from .claim_check import judgement as assess
    return assess(question, wrong, explanation, rng, reference, name)
def zero(rng):
    p, q, r, s = parameters(rng)
    code = "substitute.zero"
    return [
        one(code, "%dx" % p, "x", 0, lambda x: p*x),
        one(code, "%dx + %d" % (q, r), "x", 0, lambda x: q*x+r),
        judgement(
            one(code, "%d - %da" % (s, p), "a", 0, lambda a: s-p*a),
            0, "%d times zero is zero, so %d remains." % (p, s),
            rng, name="Mia"),
        one(code, "%dn - %d" % (r, q), "n", 0, lambda n: r*n-q),
    ]


def two_letters(rng):
    p, q, r, s = parameters(rng)
    code = "substitute.two_variables"
    return [
        pair(code, "a + b", p, q, lambda a,b: a+b),
        pair(code, "a - b", max(r,s), min(r,s), lambda a,b: a-b),
        pair(code, "2a + b", p, s, lambda a,b: 2*a+b),
        pair(code, "2a + 3b", q, r, lambda a,b: 2*a+3*b),
    ]


def products(rng):
    p, q, r, s = parameters(rng)
    code = "substitute.two_variables"
    return [
        pair(code, "ab", p, q, lambda a,b: a*b),
        pair(code, "3ab", p, q, lambda a,b: 3*a*b),
        pair(code, "ab + 2", r, s, lambda a,b: a*b+2),
        pair(code, "2ab - 3", r, s, lambda a,b: 2*a*b-3),
    ]


def repeated(rng):
    p, q, r, s = parameters(rng)
    code = "substitute.two_variables"
    return [
        pair(code, "a + b + a", p, q, lambda a,b: a+b+a),
        pair(code, "ab + a", r, s, lambda a,b: a*b+a),
        pair(code, "2a + ab", p, s, lambda a,b: 2*a+a*b),
        judgement(
            pair("substitute.zero", "ab + 3b", 0, q,
                 lambda a,b: a*b+3*b),
            0, "The product ab is zero, but 3b is 3 times %d." % q,
            rng, reference=True, name="Jo"),
    ]


# ---- Signed arithmetic ------------------------------------------------

def negative_input(rng):
    p, q, r, s = parameters(rng)
    x, a, n, y = names(rng)
    code = "substitute.negative"
    k = 10 if rng is None else p + rng.randint(1, 9)
    d = 2 if rng is None else rng.randint(1, 8)
    c = 3 if rng is None else rng.randint(2, 6)
    return [
        one(code, "%s + %d" % (x, k), x, -p, lambda v: v+k),
        one(code, "%s - %d" % (x, d), x, -p, lambda v: v-d),
        one(code, "%d%s" % (c, a), a, -q, lambda v: c*v),
        one(code, "2%s + %d" % (n, r), n, -s, lambda v: 2*v+r),
    ]


def negative_products(rng):
    p, q, r, s = parameters(rng)
    code = "substitute.negative"
    return [
        one(code, "-x", "x", -p, lambda x: -x),
        one(code, "-%dx" % q, "x", -p, lambda x: -q*x),
        pair(code, "ab", -r, s, lambda a,b: a*b),
        pair(code, "-ab", -r, s, lambda a,b: -a*b),
    ]


def subtract_negative(rng):
    p, q, r, s = parameters(rng)
    code = "substitute.subtract_negative"
    first = one(code, "%d - x" % p, "x", -q, lambda x: p-x)
    guided(first, "Subtracting a negative adds its opposite.",
           ["%d - (-%d)" % (p,q), "%d + %d" % (p,q)])
    return [
        first,
        one(code, "%d - 2x" % p, "x", -q, lambda x: p-2*x),
        pair(code, "a - b", r, -s, lambda a,b: a-b),
        pair(code, "2a - 3b", r, -s, lambda a,b: 2*a-3*b),
    ]


def two_negatives(rng):
    p, q, r, s = parameters(rng)
    return [
        pair("substitute.negative", "a + b", -p, -q, lambda a,b: a+b),
        pair("substitute.subtract_negative", "a - b", -p, -q, lambda a,b: a-b),
        pair("substitute.negative", "ab", -p, -q, lambda a,b: a*b),
        pair("substitute.negative", "ab + a", -p, -q, lambda a,b: a*b+a),
    ]


def signed_review(rng):
    p, q, r, s = parameters(rng)
    code = "substitute.negative"
    return [
        one(code, "4x - 3", "x", -p, lambda x: 4*x-3),
        one(code, "-3x + 2", "x", -q, lambda x: -3*x+2),
        pair(code, "3a + 2b", -r, s, lambda a,b: 3*a+2*b),
        judgement(
            pair("substitute.subtract_negative", "ab - b", -p, -r,
                 lambda a,b: a*b-b),
            p*r-r,
            "The product is %d. Subtracting negative %d adds %d." %
            (p*r, r, r),
            rng, name="Ali"),
    ]


# ---- Fractional and decimal inputs ------------------------------------

def decimals(rng):
    p, q, r, s = parameters(rng)
    code = "substitute.decimal"
    d = "%d.5" % p
    e = "%d.5" % q
    return [
        one(code, "2x", "x", d, lambda x: 2*x),
        one(code, "3x + 1", "x", d, lambda x: 3*x+1),
        pair(code, "a + b", d, e, lambda a,b: a+b),
        pair(code, "2a - b", d, e, lambda a,b: 2*a-b),
    ]


def fractions(rng):
    p, q, r, s = parameters(rng)
    code = "substitute.fraction"
    return [
        one(code, "%dx" % (2*p), "x", "1/2", lambda x: 2*p*x),
        one(code, "%dx" % (3*q), "x", "2/3", lambda x: 3*q*x),
        one(code, "%da + 1" % (4*r), "a", "3/4", lambda a: 4*r*a+1),
        one(code, "%dn - 2" % s, "n", "1/3", lambda n: s*n-2),
    ]


# ---- Powers and their scope ------------------------------------------

def positive_squares(rng):
    p, q, r, s = parameters(rng)
    x, a, n, y = names(rng)
    code = "evaluate.positive_square"
    c = 2 if rng is None else rng.randint(2, 4)
    return [
        one(code, x + "²", x, p, lambda v: v*v),
        one(code, "%s² + %d" % (x, p), x, q, lambda v: v*v+p),
        one(code, "%d%s²" % (c, a), a, r, lambda v: c*v*v),
        one(code, "3%s² - %d" % (n, c-1), n, s, lambda v: 3*v*v-c+1),
    ]


def negative_squares(rng):
    p, q, r, s = parameters(rng)
    code = "evaluate.negative_square"
    last = one(code, "3x² - x", "x", -r, lambda x: 3*x*x-x)
    guided(last, "Square the negative input before multiplying.",
           ["3 × (-%d)² - (-%d)" % (r,r),
            "3 × %d + %d" % (r*r,r),
            "%d + %d" % (3*r*r,r)])
    return [
        one(code, "a²", "a", -p, lambda a: a*a),
        one(code, "a² + 2", "a", -p, lambda a: a*a+2),
        one(code, "2n²", "n", -q, lambda n: 2*n*n),
        last,
    ]


def power_scope(rng):
    p = 3 if rng is None else rng.randint(2, 8)
    c = 2 if rng is None else rng.randint(2, 5)
    letter = "x" if rng is None else rng.choice(old.LETTERS)
    code = "evaluate.power_scope"
    first = one(code, letter + "²", letter, -p, lambda x: x*x)
    second = one(code, "-" + letter + "²", letter, -p,
                 lambda x: -(x*x))
    third = one(code, "%d%s²" % (c, letter), letter, -p,
                lambda x: c*x*x)
    fourth = one(code, "(%d%s)²" % (c, letter), letter, -p,
                 lambda x: (c*x)**2)
    guided(first, "The negative value is squared.",
           ["(-%d)²" % p, "(-%d) × (-%d)" % (p,p)])
    guided(second, "Square the value before applying the minus sign.",
           ["-(-%d)²" % p, "-(%d)" % (p*p)])
    guided(third, "Only the letter is squared.",
           ["%d × (-%d)²" % (c,p), "%d × %d" % (c,p*p)])
    guided(fourth, "The whole product is squared.",
           ["(%d × (-%d))²" % (c,p), "(-%d)²" % (c*p)])
    third = judgement(
        third, (c*p)**2,
        "Only the letter is squared. Square the input to get %d, then multiply by %d." %
        (p*p, c),
        rng, name="Sam")
    return [first, second, third, fourth]


def cubes(rng):
    p = 2 if rng is None else rng.randint(2, 6)
    q = 3 if rng is None else rng.randint(2, 5)
    c = 2 if rng is None else rng.randint(2, 4)
    k = 5 if rng is None else rng.randint(1, 12)
    x, a, n, y = names(rng)
    code = "evaluate.cube"
    positive = one(code, x + "³", x, p, lambda v: v**3)
    negative = one(code, x + "³", x, -p, lambda v: v**3)
    guided(positive, "Multiply three copies of the input.",
           ["%d × %d × %d" % (p,p,p)])
    guided(negative, "Three negative factors give a negative product.",
           ["(-%d) × (-%d) × (-%d)" % (p,p,p),
            "%d × (-%d)" % (p*p,p)])
    return [
        positive,
        negative,
        one(code, "%d%s³" % (c,a), a, q, lambda v: c*v**3),
        one(code, "%s³ + %d" % (a,k), a, -q, lambda v: v**3+k),
    ]


# ---- Compound expressions --------------------------------------------

def brackets(rng):
    p, q, r, s = parameters(rng)
    code = "evaluate.brackets"
    return [
        one(code, "2(x + 3)", "x", p, lambda x: 2*(x+3)),
        one(code, "3(x - 1)", "x", q, lambda x: 3*(x-1)),
        one(code, "4(2a + 1)", "a", r, lambda a: 4*(2*a+1)),
        one(code, "2(3n - 1)", "n", -s, lambda n: 2*(3*n-1)),
    ]


def more_brackets(rng):
    p, q, r, s = parameters(rng)
    code = "evaluate.brackets"
    return [
        one(code, "(x + 2)²", "x", p, lambda x: (x+2)**2),
        one(code, "(x - 2)²", "x", -q, lambda x: (x-2)**2),
        pair(code, "(a + b)²", r, s, lambda a,b: (a+b)**2),
        one(code, "(x + 1)(x - 2)", "x", p, lambda x: (x+1)*(x-2)),
    ]


def numerators(rng):
    p, q, r, s = parameters(rng)
    code = "evaluate.quotient"
    return [
        one(code, "(x + 2)/2", "x", 2*p, lambda x: (x+2)/2),
        one(code, "(3x - 3)/3", "x", q, lambda x: (3*x-3)/3),
        one(code, "(a² + 4)/2", "a", 2*r, lambda a: (a*a+4)/2),
        pair(code, "(a + b)/2", p, q, lambda a,b: (a+b)/2),
    ]


def denominators(rng):
    p, q, r, s = parameters(rng)
    code = "evaluate.denominator"
    return [
        one(code, "%d/(x + 1)" % (p*(q+1)), "x", q,
            lambda x: F(p*(q+1))/(x+1)),
        one(code, "%d/(x - 2)" % (q*r), "x", r+2,
            lambda x: F(q*r)/(x-2)),
        judgement(
            pair(code, "%d/(a + b)" % ((r+s)*p), r, s,
                 lambda a,b: F((r+s)*p)/(a+b)),
            F((r+s)*p, r) + s,
            "The denominator is %d + %d = %d. Divide %d by %d." %
            (r, s, r+s, (r+s)*p, r+s),
            rng, reference=True, name="Priya"),
        pair(code, "(a + 1)/(b - 1)", p, q, lambda a,b: (a+1)/(b-1)),
    ]


def reciprocals(rng):
    p, q, r, s = parameters(rng)
    x, a, n, y = names(rng)
    code = "evaluate.reciprocal"
    return [
        one(code, "1/" + x, x, p, lambda v: 1/v),
        one(code, "1/" + x, x, -q, lambda v: 1/v),
        one(code, "1/" + a, a, "1/%d" % r, lambda v: 1/v),
        one(code, "1/" + n, n, "2/%d" % (2*s+1), lambda v: 1/v),
    ]


def roots(rng):
    p, q, r, s = parameters(rng)
    x, a, n, y = names(rng)
    code = "evaluate.root"
    k = 3 if rng is None else rng.randint(1, min(9, q*q-1))
    c = 2 if rng is None else rng.randint(2, 5)

    def root(value):
        result = round(value.numerator ** 0.5)
        old.need(value.denominator == 1 and result**2 == value)
        return F(result)

    return [
        one(code, "√" + x, x, p*p, root),
        one(code, "√(%s + %d)" % (x,k), x, q*q-k,
            lambda v: root(v+k)),
        one(code, "%d√%s" % (c,a), a, r*r, lambda v: c*root(v)),
        one(code, "√(%s + 1) + %d" % (n,c), n, s*s-1,
            lambda v: root(v+1)+c),
    ]


def three_letters(rng):
    p, q, r, s = parameters(rng)
    return [
        triple("a + b + c", p, q, r, lambda a,b,c: a+b+c),
        triple("ab + c", p, q, r, lambda a,b,c: a*b+c),
        triple("ab - c", p, q, -r, lambda a,b,c: a*b-c),
        triple("a² - bc", s, r, q, lambda a,b,c: a*a-b*c),
    ]


# ---- Tables, reasoning and review ------------------------------------

def tables(rng):
    p, q, r, s = parameters(rng)
    inputs = (-2, -1, 0, 1, 2)
    code = "substitute.table"
    return [
        old.table(code, "x + %d" % p, inputs, lambda v: v["x"]+p),
        old.table(code, "%dx - %d" % (r,s), inputs,
                  lambda v: r*v["x"]-s),
        old.table(code, "x² + %d" % q, inputs, lambda v: v["x"]**2+q),
        old.table(code, "x³ - %dx" % r, inputs,
                  lambda v: v["x"]**3-r*v["x"]),
    ]


def mistakes(rng):
    p, q, r, s = parameters(rng)
    code = "substitute.error"
    return [
        old.mistake(code, "3x", (("x", p),), lambda v: 3*v["x"],
                    30+p, "The 3 multiplies the value of x."),
        old.mistake(code, "x²", (("x", -q),), lambda v: v["x"]**2,
                    -q*q, "Square the whole negative value."),
        old.mistake(code, "2x²", (("x", r),), lambda v: 2*v["x"]**2,
                    (2*r)**2, "Only the value of x is squared."),
        old.mistake(code, "5 - x", (("x", -s),), lambda v: 5-v["x"],
                    5-s, "Subtracting a negative value adds its opposite."),
    ]


def formulas(rng):
    p, q, r, s = parameters(rng)
    first, second = old.formulas_comparisons(rng)[:2]
    return [
        old.formula("evaluate.formula_decimal", "A = lw",
                    (("l", "%d.5" % p), ("w", "%d.2" % q)),
                    lambda v: v["l"]*v["w"]),
        second,
        first,
        old.formula("evaluate.formula_decimal", "s = ut + 2t²",
                    (("u", "%d.5" % r), ("t", "%d.2" % s)),
                    lambda v: v["u"]*v["t"]+2*v["t"]**2),
    ]


def comparisons(rng):
    p, q, r, s = parameters(rng)
    x, a, n, y = names(rng)
    code = "evaluate.compare"
    c = 2 if rng is None else rng.randint(2, 6)
    magnitude = 3 if rng is None else rng.randint(2, 5)
    cases = [
        ((x + "²", "%d%s" % (c,x)), ((x, c+p),),
         (lambda v: v[x]**2, lambda v: c*v[x])),
        ((a + "³", a + "²"), ((a, -magnitude),),
         (lambda v: v[a]**3, lambda v: v[a]**2)),
        ((n, n + "²"), ((n, "1/%d" % r),),
         (lambda v: v[n], lambda v: v[n]**2)),
        ((y, "1/" + y), ((y, "1/%d" % s),),
         (lambda v: v[y], lambda v: 1/v[y])),
    ]
    rows = []
    for expressions, values, rules in cases:
        if rng is not None and rng.choice((True, False)):
            expressions = expressions[::-1]
            rules = rules[::-1]
        rows.append(old.compare(code, expressions, values, rules))
    return rows


def final_review(rng):
    p, q, r, s = parameters(rng)
    return [
        pair("substitute.negative", "2ab - a", -p, -q,
             lambda a,b: 2*a*b-a),
        one("evaluate.brackets", "(x - 1)²", "x", -r,
            lambda x: (x-1)**2),
        triple("a² + bc", -p, q, -s, lambda a,b,c: a*a+b*c),
        old.compare("evaluate.compare", ("x²", "3x + 1"),
                    (("x", -s),),
                    (lambda v: v["x"]**2, lambda v: 3*v["x"]+1)),
    ]


BUILDERS = (
    replacing, multiplication, old.linear, order, zero,
    two_letters, products, repeated, negative_input, negative_products,
    subtract_negative, two_negatives, signed_review, decimals, fractions,
    positive_squares, negative_squares, power_scope, cubes,
    brackets, more_brackets, numerators, denominators, reciprocals,
    roots, three_letters, tables, mistakes, formulas, comparisons,
    old.mixed, final_review,
)


def expected_form(stage, position):
    return FORMS[stage - 1][position - 1]


FORMS = tuple(
    tuple(q["form"] for q in builder(None))
    for builder in BUILDERS
)


def sections(seed):
    if len(STAGES) != len(BUILDERS):
        raise ValueError("Substitution v2 plan and builders disagree")
    for title, rows in ladder_kit.vary(
            "substitution.v2", BUILDERS, STAGES, seed, expected_form,
            attempts=200, retry=(ValueError, ZeroDivisionError)):
        for question in rows:
            question["version"] = VERSION
        yield title, rows
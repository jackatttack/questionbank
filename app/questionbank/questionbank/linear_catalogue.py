"""GCSE linear equation skills and their individual teaching forms.

Role: settings · Part of: questionbank/linear · Pure

A17 covers solving linear equations. A21 covers forming equations
from situations. Grade and mark ranges are provisional teaching judgements.
Classification is independent of implementation and teacher approval.
"""

from .catalogue import REASONING, APPLIED, CONNECTED, MIXED, HIGHER

TOPIC = "Linear equations"


def build(bank):
    def skill(key, title, requires):
        return bank.skill(
            "algebra.linear_" + key,
            title,
            "Algebra",
            TOPIC,
            requires,
        )

    def add(primary, key, title, grade, marks, **options):
        specification = options.pop("spec", "A17")
        options.setdefault("model", "equation")
        return bank.form(
            primary, key, title, specification, grade, marks, **options
        )

    notation = "algebra.notation"
    inverse = "number.inverse"
    signed = "number.signed"
    multiply = "number.multiply"
    divide = "number.divide"
    fractions = "number.fraction_meaning"
    fraction_add = "number.fraction_add"
    expand = "algebra.expand"
    collect = "algebra.collect"
    translate = "algebra.translate"
    substitute = "algebra.substitute"

    # ---- One operation ------------------------------------------------

    one = skill(
        "one_step", "Undo a single operation", (notation, inverse)
    )

    add(one, "addition", "Undo addition", (1, 2), 1)
    add(one, "subtraction", "Undo subtraction", (1, 2), 1)
    add(one, "reversed_sum", "Solve with the constant written first",
        (1, 2), 1)
    add(one, "reversed_equality", "Solve with the unknown on the right",
        (1, 2), 1)
    add(one, "multiply", "Undo multiplication", (1, 2), 1,
        requires=divide)
    add(one, "divide", "Undo division", (1, 2), 1,
        requires=multiply)
    add(one, "negative_result", "Find a negative solution",
        (2, 3), 1, requires=signed)
    add(one, "negative_coefficient", "Undo a negative multiplier",
        (2, 3), 1, requires=(signed, divide))
    add(one, "zero", "Recognise zero as the solution",
        (1, 3), 1)
    add(one, "check", "Check whether a proposed number is a solution",
        (1, 3), 1, ao=REASONING, requires=substitute,
        spec=("A2", "A17"))

    # ---- Successive inverse operations --------------------------------

    two = skill(
        "two_step", "Undo successive operations", (one, divide)
    )

    add(two, "add", "Solve ax + b = c", (2, 3), 2)
    add(two, "subtract", "Solve ax - b = c", (2, 3), 2)
    add(two, "constant_first", "Solve b + ax = c", (2, 3), 2)
    add(two, "reversed_difference", "Solve b - ax = c",
        (3, 4), 2, requires=signed)
    add(two, "negative", "Solve with a negative leading coefficient",
        (3, 4), 2, requires=signed)
    add(two, "signed_constants", "Solve with signed constants",
        (3, 4), 2, requires=signed)
    add(two, "divide_first", "Solve x over a plus b equals c",
        (2, 4), 2, requires=fractions)
    add(two, "grouped_division", "Undo division of an entire sum",
        (3, 4), 2, requires=fractions)
    add(two, "fraction_answer", "Give a non-integer solution exactly",
        (3, 5), 2, requires=fractions)
    add(two, "decimal", "Solve with decimal coefficients or constants",
        (3, 5), 2)

    # ---- Collecting and balancing -------------------------------------

    balance = skill(
        "balance", "Collect terms and balance both sides", (two, collect)
    )

    add(balance, "collect_unknown", "Collect unknown terms before solving",
        (2, 4), 2)
    add(balance, "collect_constants", "Collect constants before solving",
        (2, 4), 2)
    add(balance, "collect_both", "Collect terms on both sides",
        (3, 5), (2, 3))
    add(balance, "one_constant",
        "Solve with unknowns on both sides and one constant",
        (3, 4), 2)
    add(balance, "both_sides", "Solve with a positive unknown on each side",
        (3, 5), (2, 3))
    add(balance, "larger_right", "Solve with a larger coefficient on the right",
        (3, 5), (2, 3))
    add(balance, "signed", "Balance signed unknown terms",
        (4, 5), (2, 3), requires=signed)
    add(balance, "negative_answer", "Find a negative solution with unknowns on both sides",
        (4, 5), (2, 3), requires=signed)
    add(balance, "fraction_answer", "Find an exact fractional solution on balancing",
        (4, 6), 3, requires=fractions)

    # ---- Brackets -----------------------------------------------------

    brackets = skill(
        "brackets", "Solve equations involving brackets", (two, expand)
    )

    add(brackets, "single", "Solve a single bracket equal to a constant",
        (2, 4), 2)
    add(brackets, "inside_coefficient", "Solve with a coefficient inside the bracket",
        (3, 5), (2, 3))
    add(brackets, "outside_constant", "Solve with a term outside the bracket",
        (3, 5), (2, 3))
    add(brackets, "outside_unknown", "Collect an unknown outside a bracket",
        (3, 5), 3, requires=collect)
    add(brackets, "both_sides", "Solve with a bracket and unknowns on both sides",
        (4, 5), 3, requires=balance)
    add(brackets, "two_sides", "Expand brackets on both sides",
        (4, 6), 3, requires=balance)
    add(brackets, "two_left", "Collect two brackets on one side",
        (4, 6), 3, requires=collect)
    add(brackets, "subtract", "Subtract a bracket correctly",
        (4, 6), 3, requires=signed)
    add(brackets, "negative", "Expand a negative multiple of a bracket",
        (4, 6), 3, requires=signed)
    add(brackets, "nested", "Solve nested linear brackets",
        (5, 7), (3, 4), requires=collect)

    # ---- Fractional equations -----------------------------------------

    fractional = skill(
        "fractions", "Clear numerical denominators", (two, fractions)
    )

    add(fractional, "single", "Solve a linear numerator over an integer",
        (3, 5), 2)
    add(fractional, "outside", "Solve a fraction with an outside term",
        (4, 5), 3)
    add(fractional, "coefficient", "Undo a fractional coefficient",
        (4, 5), 2, requires="number.fraction_divide")
    add(fractional, "both_sides", "Solve a fraction equal to a fraction",
        (4, 6), 3, requires=balance)
    add(fractional, "same_denominator", "Combine fractions with a common denominator",
        (4, 6), 3, requires=fraction_add)
    add(fractional, "different_denominators", "Clear two different denominators",
        (5, 7), (3, 4), requires=fraction_add)
    add(fractional, "subtract", "Subtract a fraction with a linear numerator",
        (5, 7), (3, 4), requires=(fraction_add, signed))
    add(fractional, "three_terms", "Clear denominators across three terms",
        (5, 7), (3, 4), requires=(fraction_add, balance))
    add(fractional, "improper", "Solve with improper fractional coefficients",
        (4, 6), 3, requires="number.fraction_multiply")
    add(fractional, "mixed", "Solve with mixed-number coefficients",
        (5, 7), (3, 4), requires=(fraction_add, balance))

    # ---- Algebraic denominators ---------------------------------------

    rational = skill(
        "rational",
        "Solve equations with algebraic denominators",
        (fractional, "algebra.algebraic_fraction"),
    )

    def denominator(key, title, grade, marks, **options):
        add(
            rational, key, title, grade, marks,
            tier=HIGHER,
            spec=("A4", "A17"),
            model=("rational_expression", "equation"),
            **options
        )

    denominator("reciprocal", "Solve with x as the denominator",
                (5, 6), 2)
    denominator("shift", "Solve with an additive denominator",
                (5, 6), 2)
    denominator("coefficient", "Solve with a linear denominator",
                (5, 7), 3, requires=expand)
    denominator("numerator", "Solve with x in both parts of a fraction",
                (6, 7), 3, requires=(expand, balance))
    denominator("numeric_fraction", "Equate algebraic and numerical fractions",
                (6, 7), 3, requires=(expand, balance))
    denominator("two_denominators", "Clear two algebraic denominators",
                (6, 8), (3, 4), requires=(expand, balance))
    denominator("outside", "Undo a term outside an algebraic fraction",
                (6, 8), (3, 4), requires=(expand, balance))
    denominator("excluded_error", "Reject a solution giving division by zero",
                (6, 8), 3, requires=substitute, ao=REASONING)
    # ---- Forming equations --------------------------------------------

    modelling = skill(
        "model", "Form an equation from a situation", (two, translate)
    )

    def context(key, title, grade, marks, **options):
        options.setdefault("ao", APPLIED)
        options.setdefault("spec", ("A17", "A21"))
        add(modelling, key, title, grade, marks, **options)

    context("number", "Recover a number from successive operations",
            (2, 4), 2)
    context("sum", "Link two quantities through their sum",
            (3, 5), 3)
    context("consecutive", "Represent consecutive integers",
            (3, 5), 3)
    context("ages", "Relate ages now and at another time",
            (4, 6), (3, 4), requires=balance)
    context("money", "Form an equation involving prices",
            (3, 5), 3, model=("money", "equation"))
    context("tariffs", "Compare two linear pricing rules",
            (4, 6), (3, 4), requires=balance,
            model=("money", "equation"))
    context("ratio", "Represent related quantities using a common multiplier",
            (3, 5), 3)
    context("perimeter", "Use a given perimeter to find a length",
            (3, 5), 3, render="rectangle",
            model=("rectangle", "equation"),
            spec=("A17", "A21", "G17"))
    context("equal_perimeters", "Equate the perimeters of two shapes",
            (4, 6), 4, requires=balance, render="labelled_polygon",
            model=("polygon", "equation"),
            spec=("A17", "A21", "G17"))
    context("straight_line", "Form an equation using angles on a straight line",
            (3, 5), 3, render="angle_line",
            model=("angles", "equation"),
            spec=("A17", "A21", "G3"))
    context("triangle", "Use the angle sum of a triangle",
            (3, 5), 3, render="triangle",
            model=("angles", "equation"),
            spec=("A17", "A21", "G3"))
    context("quadrilateral", "Form an equation from four interior angles",
            (4, 6), 4, render="labelled_polygon",
            model=("angles", "equation"),
            spec=("A17", "A21", "G3"))

    # ---- Reasoning and reversibility ----------------------------------

    reasoning = skill(
        "reason", "Reason about equivalent equations and solution sets",
        (balance, substitute)
    )

    def reason(key, title, grade, marks, **options):
        options.setdefault("ao", REASONING)
        add(reasoning, key, title, grade, marks, **options)

    reason("inverse_error", "Diagnose an incorrect inverse operation",
           (2, 4), 2)
    reason("balance_error", "Explain why a transformation breaks equality",
           (3, 5), 2)
    reason("bracket_error", "Correct a distribution error while solving",
           (3, 5), (2, 3), requires=expand)
    reason("fraction_error", "Identify a term missed when clearing denominators",
           (4, 6), (2, 3), requires=fractional)
    reason("equivalent", "Decide whether two equations have the same solutions",
           (4, 6), 2)
    reason("identity", "Recognise an equation true for every real number",
           (4, 6), 2, spec=("A6", "A17"), model=("identity", "equation"))
    reason("contradiction", "Explain why an equation has no solution",
           (4, 6), 2)
    reason("classification", "Distinguish one, no and infinitely many solutions",
           (5, 7), 3)
    reason("missing_constant", "Find a missing constant from a known solution",
           (3, 5), 2)
    reason("missing_coefficient", "Find a missing coefficient from a known solution",
           (4, 6), 3)
    reason("construct", "Construct an equation with a specified solution",
           (4, 6), 3, ao=CONNECTED)
    reason("parameter", "Choose a parameter to control the solution set",
           (6, 8), (3, 4), tier=HIGHER, ao=MIXED,
           spec=("A6", "A17"))

    return bank
"""Diagnostic perimeter questions with explicit incorrect reasoning.

Role: clean · Part of: questionbank/perimeter · Pure
"""

from .lazy_sympy import sp
from . import perimeter_model as geometry
from . import perimeter_questions as questions
from . import perimeter_curves as curves
from . import curved_perimeter as curved
from .linear_questions import linear, display


def diagnostic(item, code, opening, incorrect, correction,
               explanation, instruction):
    """Keep the misconception visible and its correction private."""
    item["form"] = curves.PREFIX + "boundary_error"
    item["diagnostic"] = {
        "code": code,
        "incorrect": incorrect,
        "correction": correction,
        "explanation": explanation,
    }

    item["prompt"] = [
        item["prompt"][0],
        opening,
        incorrect,
        instruction,
    ]

    item["solution"] = [
        item["result"],
        explanation + " " + correction,
    ]

    demand = item["demand"]
    demand["reasoning"] = "justification"
    demand["capabilities"].append("diagnose_error")
    demand["capabilities"].append(code)
    demand["intention"] = explanation
    demand["strategies"] = [
        "Identify the incorrect step",
        "Explain the mathematical reason",
        "Correct the step and solve",
    ]

    return item


def subtraction_error(random):
    x = random.randint(5, 10)
    a = random.randint(2, 6)
    b = random.randint(2, 5)
    height = random.randint(9, 16)
    cut_height = random.randint(2, 5)

    model = geometry.corner(
        linear(4, a),
        height,
        linear(2, -b),
        cut_height,
    )

    item = questions.perimeter_problem(
        model, x, tuple(model["dimensions"]),
        4, 5,
        "Explain the sign change when subtracting a bracket.",
    )

    first = display(linear(4, a))
    second = display(linear(2, -b))
    wrong = display(linear(2, a - b))
    correct = display(linear(2, a + b))

    item = diagnostic(
        item,
        "subtract_bracket_sign",
        "A student calculates the upper horizontal side as follows.",
        "(%s) - (%s) = %s" % (first, second, wrong),
        "The missing length is %s cm." % correct,
        "Subtracting the bracket changes the signs of both terms.",
        "Explain the mistake. Find the correct expression for this side "
        "and calculate x.",
    )

    item["diagnostic"].update({
        "wrong_length": linear(2, a - b),
        "correct_length": linear(2, a + b),
    })
    return item


def notch_error(random):
    x = random.randint(10, 18)
    height = random.randint(8, 15)
    depth = random.randint(2, 5)
    offset = random.randint(2, 4)
    cut_width = random.randint(2, 4)

    model = geometry.notch(
        "x", height, offset, cut_width, depth
    )

    item = questions.perimeter_problem(
        model, x, tuple(model["dimensions"]),
        4, 2,
        "Recognise the two vertical sides of an indentation.",
    )

    target = int(geometry.perimeter_at(model, x))
    incorrect = "2x + %d = %d" % (2 * height, target)
    correct = "2x + %d = %d" % (
        2 * height + 2 * depth, target
    )

    item = diagnostic(
        item,
        "omitted_notch_edges",
        "A student forms this equation for the perimeter.",
        incorrect,
        "The correct equation is %s." % correct,
        "Both vertical sides of the indentation belong to the boundary. "
        "They contribute a further %d cm." % (2 * depth),
        "Explain what the student has missed. "
        "Write a correct equation and solve for x.",
    )

    item["diagnostic"].update({
        "wrong_left": "2*x + %d" % (2 * height),
        "correct_left": "2*x + %d" % (
            2 * height + 2 * depth
        ),
    })
    return item


def diameter_error(random):
    x = 2 * random.randint(5, 14)
    target = x * sp.pi

    item = curves.make(
        "diameter",
        curved.circle_diameter("x"),
        target,
        2, 2,
        "Distinguish a diameter from a radius.",
        expected=x,
    )

    item = diagnostic(
        item,
        "diameter_as_radius",
        "A student uses the following equation.",
        "2πx = %dπ" % x,
        "The correct equation is πx = %dπ." % x,
        "The labelled length is already the diameter. "
        "Multiplying it by two counts it twice.",
        "Explain the mistake and calculate the correct value of x.",
    )

    item["diagnostic"].update({
        "wrong_left": "2*pi*x",
        "correct_left": "pi*x",
    })
    return item


def sector_error(random):
    angle = random.choice((60, 90, 120, 150))
    radius = 6 * random.randint(2, 5)
    fraction = sp.Rational(angle, 180)
    arc = fraction * sp.pi * radius
    target = arc + 2 * radius

    item = curves.make(
        "sector",
        curved.sector("x", angle),
        target,
        4, 5,
        "Distinguish the arc length from the complete perimeter.",
        expected=radius,
    )

    incorrect = "(%d/360) × 2πx = %s" % (
        angle, curves.visible_target(target)
    )

    item = diagnostic(
        item,
        "arc_only_for_sector",
        "A student forms this equation for the perimeter.",
        incorrect,
        "Add x for each of the two straight sides.",
        "The expression on the left gives only the curved length.",
        "Explain why the equation is incomplete. "
        "Correct it and calculate x.",
    )

    item["diagnostic"].update({
        "wrong_left": str(fraction * sp.pi * curved.unknown()),
        "correct_left": str(
            fraction * sp.pi * curved.unknown() + 2 * curved.unknown()
        ),
    })
    return item


def sections(random):
    yield "Find the mistake", [
        subtraction_error(random),
        notch_error(random),
        diameter_error(random),
        sector_error(random),
    ]
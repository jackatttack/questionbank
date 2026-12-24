"""Exact multi-operation fraction expressions.

Role: clean · Part of: questionbank/fractions · Pure

Expression trees retain brackets and operation order. A recursive
evaluation supplies exact intermediate transformations without eval.
"""

from fractions import Fraction

from .fraction_model import reduced
from .fraction_arithmetic import written


def number(a, b=1, mixed=False):
    if type(a) is not int or type(b) is not int or b <= 0:
        raise ValueError("Invalid expression operand")

    return {
        "type": "number",
        "numerator": a,
        "denominator": b,
        "mixed": mixed,
    }


def operation(symbol, left, right):
    if symbol not in ("+", "-", "×", "÷"):
        raise ValueError("Unknown fraction operation")

    return {
        "type": "operation",
        "operator": symbol,
        "left": left,
        "right": right,
    }


def evaluate(tree):
    if tree["type"] == "number":
        return Fraction(tree["numerator"], tree["denominator"])

    left = evaluate(tree["left"])
    right = evaluate(tree["right"])
    symbol = tree["operator"]

    if symbol == "+":
        return left + right
    if symbol == "-":
        return left - right
    if symbol == "×":
        return left * right
    if symbol == "÷":
        return left / right

    raise ValueError("Invalid operation")


def display(tree, nested=False):
    if tree["type"] == "number":
        text = written(tree, tree["mixed"])
        return "(" + text + ")" if nested and tree["numerator"] < 0 else text

    text = "%s %s %s" % (
        display(tree["left"], True),
        tree["operator"],
        display(tree["right"], True),
    )

    return "(" + text + ")" if nested else text


def transformations(tree):
    if tree["type"] == "number":
        if tree["mixed"]:
            return [display(tree) + " = " + str(evaluate(tree))]
        return []

    left = tree["left"]
    right = tree["right"]
    symbol = tree["operator"]
    a = evaluate(left)
    b = evaluate(right)
    result = evaluate(tree)

    steps = transformations(left) + transformations(right)

    if symbol in ("+", "-"):
        from .fraction_arithmetic import additive, additive_working
        record = additive([reduced(a), reduced(b)], [symbol])
        steps.append("%s %s %s" % (a, symbol, b))
        steps.extend(additive_working(record))
    else:
        from .fraction_products import product, calculation_steps
        record = product(reduced(a), reduced(b), symbol)
        steps.append("%s %s %s" % (a, symbol, b))
        steps.extend(calculation_steps(record))

    if not steps or steps[-1] != str(result):
        steps.append(str(result))

    return steps
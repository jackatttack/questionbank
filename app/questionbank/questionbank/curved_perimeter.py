"""Exact curved boundaries and linear equations involving pi.

Role: clean, contracts · Part of: questionbank/perimeter · Pure

Each shape is a collection of straight or circular boundary segments.
Dimensions use the established rational linear expression engine.
SymPy combines these expressions with exact symbolic pi.

A supplied decimal approximation for pi is treated as an explicit
question condition. Decimal answers are calculated only at the end.
"""

from decimal import Decimal, ROUND_HALF_UP, localcontext
from fractions import Fraction
from functools import lru_cache

from .lazy_sympy import sp
from .linear_model import reduce_expression


@lru_cache(maxsize=None)
def unknown():
    """x. It is made when it is first asked for, because that loads SymPy."""
    return sp.Symbol("x", real=True)


# ---- Exact symbolic dimensions ----------------------------------------


def rational(value):
    if isinstance(value, (float, bool)):
        raise TypeError("Use an integer or exact decimal string")
    number = Fraction(value)
    return sp.Rational(number.numerator, number.denominator)


def expression(source):
    """Translate a validated rational linear expression into SymPy."""
    if isinstance(source, (float, bool)):
        raise TypeError("Use an exact dimension")
    return expression_of(str(source))


@lru_cache(maxsize=4096)
def expression_of(source):
    reduced = reduce_expression(source)
    return rational(reduced.coefficient) * unknown() + rational(reduced.constant)


def pi_value(supplied=None):
    if supplied is None:
        return sp.pi
    result = rational(supplied)
    if result <= 3 or result >= 4:
        raise ValueError("Invalid supplied approximation for pi")
    return result


def decimal_answer(value, places):
    """Round at the final step using ordinary school rounding."""
    if type(places) is not int or not 0 <= places <= 10:
        raise ValueError("Choose between zero and ten decimal places")
    with localcontext() as context:
        context.prec = 60
        number = Decimal(str(sp.N(value, 55)))
        quantum = Decimal(1).scaleb(-places)
        answer = number.quantize(quantum, rounding=ROUND_HALF_UP)
        if not answer:
            answer = abs(answer)
        return format(answer, ".%df" % places)


# ---- Boundary segments ------------------------------------------------


def straight(length):
    expression(length)
    return {"kind": "straight", "length": str(length)}


def arc(radius, angle):
    expression(radius)
    if type(angle) is not int or not 0 < angle <= 360:
        raise ValueError("Arc angle must be between 1 and 360 degrees")
    return {
        "kind": "arc",
        "radius": str(radius),
        "angle": angle,
    }


def segment_length(segment, supplied_pi=None):
    if segment["kind"] == "straight":
        return expression(segment["length"])
    if segment["kind"] == "arc":
        return (
            sp.Rational(segment["angle"], 360)
            * 2 * pi_value(supplied_pi)
            * expression(segment["radius"])
        )
    raise ValueError("Unknown boundary segment")


def shape(kind, dimensions, segments):
    return {
        "kind": kind,
        "dimensions": {
            key: str(value) for key, value in dimensions.items()
        },
        "segments": segments,
        "unit": "cm",
    }


# ---- Shape families ---------------------------------------------------


def circle(radius):
    return shape(
        "circle",
        {"radius": radius},
        [arc(radius, 360)],
    )


def circle_diameter(diameter):
    expression(diameter)
    radius = "(%s)/2" % diameter
    return shape(
        "circle_diameter",
        {"diameter": diameter},
        [arc(radius, 360)],
    )


def semicircle(radius):
    diameter = "2*(%s)" % radius
    return shape(
        "semicircle",
        {"radius": radius},
        [arc(radius, 180), straight(diameter)],
    )


def sector(radius, angle):
    if type(angle) is not int or not 0 < angle < 360:
        raise ValueError("A sector needs an angle strictly between 0 and 360")
    model = shape(
        "sector",
        {"radius": radius},
        [straight(radius), arc(radius, angle), straight(radius)],
    )
    model["angle"] = angle
    return model


def arc_only(radius, angle):
    """An arc-length task excludes the two radial sides."""
    model = shape(
        "arc_only",
        {"radius": radius},
        [arc(radius, angle)],
    )
    model["angle"] = angle
    return model


def stadium(length, radius):
    """Two parallel straight edges joined by equal semicircular ends."""
    return shape(
        "stadium",
        {"straight_length": length, "radius": radius},
        [
            straight(length),
            arc(radius, 180),
            straight(length),
            arc(radius, 180),
        ],
    )


def single_cap(length, radius):
    """A rectangle with one semicircular end replacing one short side."""
    diameter = "2*(%s)" % radius
    return shape(
        "single_cap",
        {"straight_length": length, "radius": radius},
        [
            straight(length),
            arc(radius, 180),
            straight(length),
            straight(diameter),
        ],
    )


# ---- Mathematical truth -----------------------------------------------


def perimeter(model, supplied_pi=None):
    """Sum the individual boundary segments exactly."""
    return sp.expand(sum(
        (segment_length(segment, supplied_pi)
         for segment in model["segments"]),
        sp.Integer(0),
    ))


def is_positive(value):
    """SymPy's simplify is slow, and an exact length seldom needs it."""
    known = value.is_positive
    return known if known is not None else sp.simplify(value).is_positive


def is_zero(value):
    return sp.cancel(value) == 0 or sp.simplify(value) == 0


def validate(model, solution):
    """Reject non-positive dimensions and invalid physical boundaries."""
    for name, source in model["dimensions"].items():
        if is_positive(expression(source).subs(unknown(), solution)) is not True:
            raise ValueError("Non-positive dimension: " + name)

    for segment in model["segments"]:
        if is_positive(segment_length(segment).subs(unknown(), solution)) is not True:
            raise ValueError("Non-positive boundary segment")
    return True


def solve_linear(left, right):
    """Solve a linear symbolic equation and retain all solution-set cases."""
    difference = sp.expand(left - right)
    coefficient = sp.simplify(difference.coeff(unknown()))
    constant = sp.simplify(difference.subs(unknown(), 0))

    if not is_zero(difference - coefficient * unknown() - constant):
        raise ValueError("Equation is not linear in x")

    if coefficient == 0:
        return ("all" if constant == 0 else "none"), None

    solution = sp.cancel(-constant / coefficient)
    if not is_zero(difference.subs(unknown(), solution)):
        raise ValueError("Exact solution failed substitution")
    return "unique", solution


def solve_perimeter(model, target, places=None, supplied_pi=None):
    """Solve for x from a supplied exact perimeter or arc length."""
    if isinstance(target, (float, bool)):
        raise TypeError("Supply an exact target")
    if isinstance(target, (int, str, Fraction)):
        target = rational(target)
    if not isinstance(target, sp.Basic):
        raise TypeError("Unsupported target type")
    if target.free_symbols or target.has(sp.Float):
        raise ValueError("Use a constant exact target")
    if target.is_positive is not True:
        raise ValueError("The target length must be positive")

    left = perimeter(model, supplied_pi)
    kind, solution = solve_linear(left, target)
    if kind != "unique":
        raise ValueError("Expected a unique perimeter solution")
    validate(model, solution)

    return {
        "shape": model,
        "left": str(left),
        "right": str(target),
        "segments": [
            str(segment_length(segment, supplied_pi))
            for segment in model["segments"]
        ],
        "solution": {
            "kind": "unique",
            "value": str(solution),
            "decimal": (
                decimal_answer(solution, places)
                if places is not None else None
            ),
            "places": places,
        },
        "supplied_pi": (
            None if supplied_pi is None else str(supplied_pi)
        ),
    }


def equal_perimeters(first, second, places=None):
    """Compare two boundaries using exact symbolic coefficients."""
    left = perimeter(first)
    right = perimeter(second)
    kind, solution = solve_linear(left, right)
    if kind != "unique":
        raise ValueError("Expected one solution to the comparison")

    validate(first, solution)
    validate(second, solution)
    common = sp.simplify(left.subs(unknown(), solution))

    return {
        "shapes": [first, second],
        "left": str(left),
        "right": str(right),
        "solution": {
            "kind": "unique",
            "value": str(solution),
            "decimal": (
                decimal_answer(solution, places)
                if places is not None else None
            ),
            "places": places,
        },
        "common_perimeter": str(common),
    }
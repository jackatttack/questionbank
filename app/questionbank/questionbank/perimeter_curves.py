"""Authored curved perimeter teaching applications.

Role: clean · Part of: questionbank/perimeter · Pure

Preserve exact symbolic values until a question explicitly asks
for a rounded answer or supplies an approximation for pi.
"""

from .lazy_sympy import sp
from . import connections
from . import curved_perimeter as curved
from .linear_questions import display, linear


VERSION = 1
PREFIX = "geometry.perimeter_algebra."


def visible_target(value):
    return str(value).replace("*pi", "π").replace("pi", "π")


def public_figure(model):
    result = {
        "kind": "curved_boundary",
        "shape": model["kind"],
        "labels": {
            key: display(value)
            for key, value in model["dimensions"].items()
        },
        "unit": "cm",
    }
    if "angle" in model:
        result["angle"] = model["angle"]
    return result


def make(key, model, target, geometry_level, algebra_level,
         intention, places=None, supplied_pi=None,
         expected=None, exact_pi=False, instruction=None):
    record = curved.solve_perimeter(
        model, target,
        places=places,
        supplied_pi=supplied_pi,
    )

    solution = record["solution"]
    exact = solution["value"]
    answer = solution["decimal"] if places is not None else exact

    if expected is not None:
        if sp.simplify(sp.sympify(exact) - expected) != 0:
            raise ValueError("Unexpected curved perimeter solution")

    kind = model["kind"]
    if kind in ("circle", "circle_diameter"):
        quantity = "circumference of the circle"
    elif kind == "arc_only":
        quantity = "length of the marked arc"
    else:
        quantity = "perimeter of the shape"

    prompt = [
        "The %s is %s cm." % (
            quantity, visible_target(target)
        )
    ]

    if supplied_pi is not None:
        prompt.append("Use π = %s." % supplied_pi)

    if instruction:
        prompt.append(instruction)
    elif places is not None:
        prompt.append(
            "Find x. Give your answer to %d decimal places."
            % places
        )
    elif exact_pi:
        prompt.append("Find x. Give your answer exactly in terms of π.")
    else:
        prompt.append("Find the value of x.")

    capabilities = [
        "identify_boundary",
        "form_linear_equation",
        "solve_linear_equation",
    ]

    strategies = []

    if kind == "circle":
        capabilities.append("circumference_from_radius")
        strategies.append("Multiply the radius by 2π")
    elif kind == "circle_diameter":
        capabilities.append("circumference_from_diameter")
        strategies.append("Multiply the diameter by π")
    elif kind == "arc_only":
        capabilities.append("arc_length")
        strategies.append("Take the indicated fraction of the circumference")
    elif kind == "sector":
        capabilities.extend(["arc_length", "add_radial_sides"])
        strategies.extend([
            "Calculate the curved boundary",
            "Add both radial sides",
        ])
    elif kind == "semicircle":
        capabilities.extend(["semicircular_arc", "include_diameter"])
        strategies.extend([
            "Find half the circumference",
            "Add the straight diameter",
        ])
    else:
        capabilities.extend([
            "semicircular_arc",
            "identify_external_edges",
            "exclude_internal_diameters",
        ])
        strategies.extend([
            "Trace the outside boundary",
            "Add the straight edges and curved lengths",
        ])

    if supplied_pi is not None:
        capabilities.append("supplied_pi")
    elif places is not None:
        capabilities.append("round_final_answer")
    elif exact_pi:
        capabilities.append("retain_symbolic_pi")
    elif sp.sympify(record["right"]).has(sp.pi):
        capabilities.append("cancel_common_pi")

    strategies.append("Solve the resulting equation")

    if places is not None:
        strategies.append("Round only the final answer")

    coefficient = curved.perimeter(
        model, supplied_pi
    ).coeff(curved.unknown())

    constant = curved.perimeter(
        model, supplied_pi
    ).subs(curved.unknown(), 0)

    right = sp.sympify(record["right"])
    remaining = sp.expand(right - constant)

    steps = [
        {
            "action": "Identify the required boundary segments.",
            "segments": record["segments"],
        },
        {
            "action": "Form the equation.",
            "left": record["left"],
            "right": record["right"],
        },
    ]

    if constant != 0:
        steps.append({
            "action": "Remove the constant term from both sides.",
            "left": str(coefficient * curved.unknown()),
            "right": str(remaining),
        })

    steps.append({
        "action": "Divide by the coefficient of x.",
        "left": "x",
        "right": exact,
    })

    if places is not None:
        steps.append({
            "action": "Round the final answer.",
            "left": "x",
            "right": answer,
            "approximate": True,
        })

    return {
        "form": PREFIX + key,
        "version": VERSION,
        "expression": record["left"] + " = " + record["right"],
        "prompt": prompt,
        "figure": public_figure(model),
        "geometry": model,
        "curved_equation": record,
        "boundary": record["segments"],
        "working": steps,
        "requested": "x",
        "final_value": answer,
        "result": ("x ≈ " if places is not None else "x = ") + answer,
        "demand": connections.demand(
            "linear.perimeter",
            levels={
                "geometry": geometry_level,
                "algebra": algebra_level,
            },
            capabilities=capabilities,
            intention=intention,
            strategies=strategies,
        ),
    }


def circles(random):
    pi = sp.pi
    x = random.randint(4, 12)
    a = random.randint(2, 4)
    b = random.randint(2, 7)
    radius = a * (x + 1) + b
    diameter = a * (x + 2) - b

    yield "Radius or diameter?", [
        make(
            "radius",
            curved.circle("x"),
            2 * x * pi,
            2, 1,
            "Recognise that a radius must be doubled.",
            expected=x,
        ),
        make(
            "diameter",
            curved.circle_diameter("x"),
            2 * x * pi,
            2, 1,
            "Use the same circumference with a diameter label.",
            expected=2 * x,
        ),
        make(
            "algebraic_radius",
            curved.circle(linear(a, b)),
            2 * radius * pi,
            2, 3,
            "Cancel pi before solving an additive radius expression.",
            expected=x + 1,
        ),
        make(
            "algebraic_diameter",
            curved.circle_diameter(linear(a, -b)),
            diameter * pi,
            2, 3,
            "Distinguish a diameter expression from a radius expression.",
            expected=x + 2,
        ),
    ]


def pi_answers(random):
    target = 2 * random.randint(17, 39)
    a = random.randint(2, 4)
    b = random.randint(2, 6)

    yield "Exact answers and decimal answers", [
        make(
            "exact_pi",
            curved.circle("x"),
            target,
            2, 4,
            "Keep pi in the denominator of an exact answer.",
            exact_pi=True,
            expected=sp.Rational(target, 2) / sp.pi,
        ),
        make(
            "decimal_pi",
            curved.circle("x"),
            target,
            2, 4,
            "Evaluate the same exact answer using calculator pi.",
            places=3,
        ),
        make(
            "supplied_pi",
            curved.circle("x"),
            target,
            2, 4,
            "Observe the effect of a supplied approximation for pi.",
            supplied_pi="3.14",
            places=3,
        ),
        make(
            "decimal_pi",
            curved.circle_diameter(linear(a, b)),
            target + 20,
            2, 5,
            "Retain calculator precision through an additional operation.",
            places=2,
        ),
    ]


def sectors(random):
    pi = sp.pi
    angle = random.choice((60, 90, 120, 150))
    radius = 6 * random.randint(2, 5)
    arc_length = sp.Rational(angle, 180) * radius * pi
    target = random.randint(28, 60)
    major = random.choice((210, 240, 270, 300))

    yield "Arcs and complete perimeters", [
        make(
            "semicircle",
            curved.semicircle("x"),
            target,
            3, 5,
            "Include the straight diameter as well as the curved edge.",
            places=2,
        ),
        make(
            "arc",
            curved.arc_only("x", angle),
            arc_length,
            4, 3,
            "Use only the marked arc.",
            expected=radius,
        ),
        make(
            "sector",
            curved.sector("x", angle),
            arc_length + 2 * radius,
            4, 5,
            "Compare an arc with the complete boundary of its sector.",
            expected=radius,
        ),
        make(
            "major_sector",
            curved.sector("x", major),
            target + 24,
            5, 5,
            "Use the reflex angle and include both radial edges.",
            places=2,
        ),
    ]


def compounds(random):
    pi = sp.pi
    x = random.randint(4, 10)
    a = random.randint(2, 4)
    b = random.randint(3, 8)
    length = random.randint(10, 19)
    target = random.randint(70, 110)

    yield "Straight and curved boundaries", [
        make(
            "single_cap",
            curved.single_cap(length, "x"),
            2 * length + 2 * x + pi * x,
            5, 4,
            "Include the straight end and omit the internal diameter.",
            expected=x,
        ),
        make(
            "stadium",
            curved.stadium(length, "x"),
            2 * length + 2 * pi * (x + 2),
            5, 4,
            "Recognise that two semicircular ends form one circumference.",
            expected=x + 2,
        ),
        make(
            "single_cap",
            curved.single_cap(linear(a, b), "x"),
            target,
            5, 6,
            "Collect straight and curved terms involving x.",
            places=2,
        ),
        make(
            "stadium",
            curved.stadium(linear(a, b), linear(1, 2)),
            target + 20,
            6, 6,
            "Use algebraic straight lengths and an algebraic radius.",
            places=2,
        ),
    ]


def sections(random):
    yield from circles(random)
    yield from pi_answers(random)
    yield from sectors(random)
    yield from compounds(random)
"""Connected perimeter questions with symbolic geometry and exact answers.

Role: clean · Part of: questionbank/perimeter · Pure

Private geometry stores every dimension. The student figure describes
only the silhouette and authorised labels.

A requested length may differ from the solution of the equation.
"""

from fractions import Fraction

from . import connections
from . import perimeter_model as geometry
from .linear_questions import problem, display, linear
from .linear_model import reduce_expression


def figure(model, labels):
    """Expose the shape type and visible labels without revealing answers."""
    dimensions = model["dimensions"]
    unknown = set(labels) - set(dimensions)
    if unknown:
        raise ValueError("Unknown dimension labels: %s" % sorted(unknown))
    return {
        "kind": "perimeter",
        "shape": model["kind"],
        "labels": {
            key: display(dimensions[key])
            for key in labels
        },
        "unit": "cm",
    }


def reconstruction(model, x):
    """Retain each missing edge as an independently teachable step."""
    results = []
    for edge in geometry.missing_lengths(model):
        source = edge["expression"]
        reduced = reduce_expression(source)
        simplified = linear(reduced.coefficient, reduced.constant)
        length = geometry.positive(source, x)

        results.append({
            "name": edge["name"],
            "expression": source,
            "simplified": simplified,
            "display": display(source) + " = " + display(simplified),
            "value": str(length),
        })
    return results
def perimeter_problem(model, x, labels, geometry_level, algebra_level,
                      intention, requested="x", scaffolding="independent",
                      reasoning="direct", strategies=(), instruction=None):
    """Construct a known-perimeter problem from a valid geometric instance."""
    geometry.validate(model, x)
    perimeter = geometry.perimeter_at(model, x)
    if perimeter.denominator != 1:
        raise ValueError("This ladder expects a whole-number perimeter")

    dimensions = model["dimensions"]
    if requested == "x":
        answer = Fraction(x)
        final = "x = " + str(answer)
        ask = "Find the value of x."
    else:
        if requested not in dimensions:
            raise ValueError("Unknown requested quantity: " + requested)
        answer = geometry.positive(dimensions[requested], x)
        final = str(answer) + " cm"
        name = {
            "width": "overall width",
            "height": "overall height",
            "cut_width": "width of the removed rectangle",
            "cut_height": "height of the removed rectangle",
            "depth": "depth of the notch",
        }[requested]
        ask = "Find the %s." % name

    if instruction:
        ask = instruction

    capabilities = [
        "identify_boundary",
        "add_boundary_lengths",
        "form_linear_equation",
        "solve_linear_equation",
    ]
    if model["kind"] != "rectangle":
        capabilities.append("reconstruct_missing_lengths")
    if requested != "x":
        capabilities.append("substitute_into_length")

    item = problem(
        "model",
        "perimeter",
        geometry.boundary_sum(model),
        str(perimeter),
        expected=x,
        geometry=model,
        boundary=geometry.boundary_expressions(model),
        missing_lengths=reconstruction(model, x),
        figure=figure(model, labels),
        requested=requested,
        final_value=str(answer),
        demand=connections.demand(
            "linear.perimeter",
            levels={
                "geometry": geometry_level,
                "algebra": algebra_level,
            },
            capabilities=capabilities,
            intention=intention,
            scaffolding=scaffolding,
            reasoning=reasoning,
            requested=requested,
            strategies=strategies,
        ),
    )

    item["prompt"] = [
        "The perimeter of this shape is %d cm." % perimeter,
        ask,
    ]

    explanation = {
        "rectangle": (
            "Use the equal opposite sides and add all four lengths."
        ),
        "corner": (
            "Subtract to find the two missing lengths. "
            "Add all six sides and collect like terms."
        ),
        "notch": (
            "Find the missing horizontal length by subtraction. "
            "Include both vertical sides of the notch when adding all eight sides."
        ),
    }[model["kind"]]

    recovered = [
        edge["name"].capitalize() + " = "
        + display(edge["simplified"]) + " cm."
        for edge in item["missing_lengths"]
    ]

    item["result"] = final
    item["solution"] = [
        "x = " + str(x),
        " ".join(recovered + [explanation]) + (
            " The required length is %s." % final
            if requested != "x" else ""
        ),
    ]
    return item


def equal_perimeters(first, second, x, first_labels, second_labels,
                     geometry_level, algebra_level, intention):
    """Create an equation by equating two independently measured boundaries."""
    geometry.validate(first, x)
    geometry.validate(second, x)
    first_total = geometry.perimeter_at(first, x)
    second_total = geometry.perimeter_at(second, x)

    if first_total != second_total:
        raise ValueError("The proposed shapes have different perimeters")

    item = problem(
        "model",
        "equal_perimeters",
        geometry.boundary_sum(first),
        geometry.boundary_sum(second),
        expected=x,
        geometry=[first, second],
        boundary=[
            geometry.boundary_expressions(first),
            geometry.boundary_expressions(second),
        ],
        missing_lengths=[
            reconstruction(first, x),
            reconstruction(second, x),
        ],
        figure={
            "kind": "perimeter_pair",
            "shapes": [
                figure(first, first_labels),
                figure(second, second_labels),
            ],
            "unit": "cm",
        },
        final_value=str(first_total),
        requested="perimeter",
        demand=connections.demand(
            "linear.perimeter",
            levels={"geometry": geometry_level, "algebra": algebra_level},
            capabilities=[
                "compare_perimeters",
                "form_linear_equation",
                "unknowns_on_both_sides",
                "substitute_into_length",
            ],
            intention=intention,
            reasoning="comparison",
            requested="perimeter",
            strategies=[
                "Recover any missing side lengths",
                "Add the boundary lengths of each shape",
                "Equate the two perimeter expressions",
            ],
        ),
    )

    item["prompt"] = [
        "These two shapes have equal perimeters.",
        "Find x and then calculate their common perimeter.",
    ]
    item["result"] = "x = %s, perimeter = %s cm" % (x, first_total)
    item["solution"] = [
        "x = " + str(x),
        "Equate the two perimeter expressions. Substitution gives a "
        "common perimeter of %s cm." % first_total,
    ]
    return item
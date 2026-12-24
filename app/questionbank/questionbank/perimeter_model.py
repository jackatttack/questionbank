"""Exact rectilinear geometry for connected mathematics.

Role: clean, contracts · Part of: questionbank/perimeter · Pure

Coordinates and lengths are linear expressions in x.
Vertices follow the outside boundary in order.

The visible diagram can omit labels without losing the underlying
geometry. Physical validity is checked at the supplied solution.

Coordinates use a mathematical origin at the lower left.
"""

from fractions import Fraction

from .linear_model import reduce_expression


# ---- Expression construction ------------------------------------------


def subtract(first, second):
    return "(%s) - (%s)" % (first, second)


def value(expression, x):
    return reduce_expression(str(expression)).at(x)


def positive(expression, x):
    length = value(expression, x)
    if length <= 0:
        raise ValueError(
            "Expected a positive length: %s at x = %s"
            % (expression, x)
        )
    return length


# ---- Boundary construction --------------------------------------------


def shape(kind, vertices, dimensions, perimeter, invariant):
    """Store exact vertices and the intended perimeter relationship."""
    return {
        "kind": kind,
        "vertices": [
            [str(horizontal), str(vertical)]
            for horizontal, vertical in vertices
        ],
        "dimensions": {
            key: str(expression)
            for key, expression in dimensions.items()
        },
        "perimeter": str(perimeter),
        "invariant": invariant,
        "unit": "cm",
    }


def rectangle(width, height):
    width, height = str(width), str(height)
    return shape(
        "rectangle",
        [
            (0, 0),
            (width, 0),
            (width, height),
            (0, height),
        ],
        {"width": width, "height": height},
        "2*((%s) + (%s))" % (width, height),
        "opposite_sides",
    )


def corner(width, height, cut_width, cut_height):
    """Remove a rectangle from the upper-right corner."""
    width, height = str(width), str(height)
    cut_width, cut_height = str(cut_width), str(cut_height)
    inner_x = subtract(width, cut_width)
    inner_y = subtract(height, cut_height)

    return shape(
        "corner",
        [
            (0, 0),
            (width, 0),
            (width, inner_y),
            (inner_x, inner_y),
            (inner_x, height),
            (0, height),
        ],
        {
            "width": width,
            "height": height,
            "cut_width": cut_width,
            "cut_height": cut_height,
        },
        "2*((%s) + (%s))" % (width, height),
        "corner_preserves_perimeter",
    )


def notch(width, height, offset, cut_width, depth):
    """Remove a rectangle from the interior of the upper edge."""
    width, height = str(width), str(height)
    offset, cut_width, depth = str(offset), str(cut_width), str(depth)
    right = "(%s) + (%s)" % (offset, cut_width)
    bottom = subtract(height, depth)

    return shape(
        "notch",
        [
            (0, 0),
            (width, 0),
            (width, height),
            (right, height),
            (right, bottom),
            (offset, bottom),
            (offset, height),
            (0, height),
        ],
        {
            "width": width,
            "height": height,
            "offset": offset,
            "cut_width": cut_width,
            "depth": depth,
        },
        "2*((%s) + (%s) + (%s))" % (width, height, depth),
        "notch_adds_twice_depth",
    )


# ---- Teaching method: add the sides -----------------------------------


def boundary_expressions(model):
    """Return individual side expressions in the same order as the vertices."""
    dimensions = model["dimensions"]
    width = dimensions["width"]
    height = dimensions["height"]
    kind = model["kind"]

    if kind == "rectangle":
        return [width, height, width, height]

    if kind == "corner":
        cut_width = dimensions["cut_width"]
        cut_height = dimensions["cut_height"]
        return [
            width,
            subtract(height, cut_height),
            cut_width,
            cut_height,
            subtract(width, cut_width),
            height,
        ]

    if kind == "notch":
        offset = dimensions["offset"]
        cut_width = dimensions["cut_width"]
        depth = dimensions["depth"]
        remaining = subtract(subtract(width, offset), cut_width)
        return [
            width,
            height,
            remaining,
            depth,
            cut_width,
            depth,
            offset,
            height,
        ]

    raise ValueError("Unknown boundary shape: " + kind)


def boundary_sum(model):
    """Build the unsimplified sum that a student can form from the diagram."""
    return " + ".join(
        "(" + expression + ")"
        for expression in boundary_expressions(model)
    )


def missing_lengths(model):
    """Describe the side lengths obtained by subtraction."""
    dimensions = model["dimensions"]
    width = dimensions["width"]
    height = dimensions["height"]
    kind = model["kind"]

    if kind == "rectangle":
        return []

    if kind == "corner":
        return [
            {
                "name": "right vertical side",
                "expression": subtract(height, dimensions["cut_height"]),
            },
            {
                "name": "upper horizontal side",
                "expression": subtract(width, dimensions["cut_width"]),
            },
        ]

    if kind == "notch":
        return [
            {
                "name": "upper right horizontal side",
                "expression": subtract(
                    subtract(width, dimensions["offset"]),
                    dimensions["cut_width"],
                ),
            },
        ]

    raise ValueError("Unknown boundary shape: " + kind)
# ---- Physical geometry ------------------------------------------------


def vertices_at(model, x):
    return [
        (value(horizontal, x), value(vertical, x))
        for horizontal, vertical in model["vertices"]
    ]


def boundary_at(model, x):
    """Measure each boundary segment from its endpoint coordinates."""
    vertices = vertices_at(model, x)
    lengths = []
    for first, second in zip(vertices, vertices[1:] + vertices[:1]):
        dx = abs(first[0] - second[0])
        dy = abs(first[1] - second[1])
        if (dx == 0) == (dy == 0):
            raise ValueError("Expected a nonzero rectilinear boundary edge")
        lengths.append(dx + dy)
    return lengths


def perimeter_at(model, x):
    return sum(boundary_at(model, x), Fraction(0))


def area_at(model, x):
    """Use the shoelace formula independently of the cut-out model."""
    vertices = vertices_at(model, x)
    twice_area = sum(
        first[0] * second[1] - second[0] * first[1]
        for first, second in zip(vertices, vertices[1:] + vertices[:1])
    )
    return abs(twice_area) / 2


def validate(model, x):
    """Check dimensions, cut-out topology, perimeter and enclosed area."""
    dimensions = {
        key: positive(expression, x)
        for key, expression in model["dimensions"].items()
    }
    width = dimensions["width"]
    height = dimensions["height"]
    expected_area = width * height
    kind = model["kind"]

    if kind == "corner":
        if dimensions["cut_width"] >= width:
            raise ValueError("Corner removal spans the entire width")
        if dimensions["cut_height"] >= height:
            raise ValueError("Corner removal spans the entire height")
        expected_area -= dimensions["cut_width"] * dimensions["cut_height"]

    elif kind == "notch":
        if dimensions["offset"] + dimensions["cut_width"] >= width:
            raise ValueError("Notch must leave a positive edge on both sides")
        if dimensions["depth"] >= height:
            raise ValueError("Notch reaches the opposite boundary")
        expected_area -= dimensions["cut_width"] * dimensions["depth"]

    elif kind != "rectangle":
        raise ValueError("Unknown rectilinear shape: " + kind)

    authored = [
        value(expression, x)
        for expression in boundary_expressions(model)
    ]
    measured_edges = boundary_at(model, x)
    if authored != measured_edges:
        raise ValueError(
            "Boundary expressions disagree with geometry: %s versus %s"
            % (authored, measured_edges)
        )
    if reduce_expression(boundary_sum(model)) != reduce_expression(model["perimeter"]):
        raise ValueError("Boundary sum is not algebraically equivalent")
    measured = perimeter_at(model, x)
    predicted = value(model["perimeter"], x)
    if measured != predicted:
        raise ValueError(
            "Boundary perimeter %s differs from formula %s"
            % (measured, predicted)
        )

    actual_area = area_at(model, x)
    if actual_area != expected_area or actual_area <= 0:
        raise ValueError("Incorrect or non-positive enclosed area")

    return True
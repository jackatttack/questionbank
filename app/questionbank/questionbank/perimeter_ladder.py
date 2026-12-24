"""Teaching progression connecting linear equations and perimeter.

Role: clean · Part of: questionbank/perimeter · Pure

The initial rectangle stages deliberately vary algebraic demand
while retaining the same geometric relationship.
"""

from random import Random

from . import perimeter_model as geometry
from . import perimeter_questions as questions
from .linear_questions import linear


TOPIC = "Linear equations"
VERSION = 1


def rectangle(width, height, x, algebra, intention,
              requested="x", scaffolding="independent",
              instruction=None):
    return questions.perimeter_problem(
        geometry.rectangle(width, height),
        x,
        ("width", "height"),
        geometry_level=1,
        algebra_level=algebra,
        intention=intention,
        requested=requested,
        scaffolding=scaffolding,
        strategies=[
            "Identify the equal opposite sides",
            "Add the four side lengths",
            "Form and solve the equation",
        ],
        instruction=instruction,
    )


def rectangles(random):
    """Hold the geometry constant while developing the algebra."""
    a = random.randint(2, 5)
    b = random.randint(3, 8)
    c = random.randint(2, 6)
    x = random.randint(5, 10)

    yield "One unknown dimension", [
        rectangle(
            "x", b, x, 1,
            "Recognise that the unknown side occurs twice.",
            scaffolding="guided",
            instruction=(
                "Write down an expression for the perimeter. "
                "Use it to find x."
            ),
        ),
        rectangle(
            linear(a), b, x + 1, 2,
            "Count both copies of an algebraic side.",
        ),
        rectangle(
            linear(a, c), b, x - 1, 3,
            "Include the constant in both copies of the side.",
        ),
        rectangle(
            linear(a, -c), b, x + 2, 3,
            "Collect negative constants correctly.",
        ),
    ]

    a = random.randint(2, 5)
    b = random.randint(2, 7)
    c = random.randint(2, 6)
    x = random.randint(4, 9)
    d = random.randint(2, 5)

    yield "Two algebraic dimensions", [
        rectangle(
            linear(a), "x", x, 2,
            "Collect unknown terms from both dimensions.",
        ),
        rectangle(
            linear(a), linear(1, b), x + 2, 3,
            "Combine a multiple of x with an additive length.",
        ),
        rectangle(
            linear(a, b), linear(d, -c), x + 1, 4,
            "Collect signed constants from two algebraic lengths.",
        ),
        rectangle(
            linear(a, b), linear(-1, x + c + 5), x - 1, 4,
            "Interpret a decreasing length and collect signed terms.",
        ),
    ]

    a = random.randint(2, 5)
    b = random.randint(3, 8)
    c = random.randint(2, 5)
    x = random.randint(4, 9)

    yield "Find the required length", [
        rectangle(
            linear(a), b, x, 2,
            "Distinguish the value of x from the labelled width.",
            requested="width",
        ),
        rectangle(
            linear(a, b), c, x + 1, 3,
            "Substitute into an additive expression after solving.",
            requested="width",
        ),
        rectangle(
            linear(a, b), linear(1, c), x + 3, 3,
            "Choose the correct dimension for substitution.",
            requested="height",
        ),
        rectangle(
            linear(a, -b), linear(-1, x + c + 9), x + 2, 4,
            "Evaluate a decreasing expression after solving.",
            requested="height",
        ),
    ]


def compound(model, x, geometry_level, algebra_level, intention,
             requested="x", guided=False):
    """Supply enough labelled dimensions to recover every boundary edge."""
    kind = model["kind"]
    if kind == "corner":
        count = 6
        instruction = (
            "Find the two missing side lengths in terms of x where needed. "
            "Then calculate x."
        )
    elif kind == "notch":
        count = 8
        instruction = (
            "Find the missing horizontal length. "
            "Then form an equation and solve for x."
        )
    else:
        raise ValueError("Expected a compound shape")

    return questions.perimeter_problem(
        model,
        x,
        tuple(model["dimensions"]),
        geometry_level,
        algebra_level,
        intention,
        requested=requested,
        reasoning="deduction",
        scaffolding="guided" if guided else "independent",
        instruction=instruction if guided else None,
        strategies=[
            "Find the missing lengths by subtraction",
            "Trace the complete outside boundary",
            "Add all %d boundary lengths" % count,
            "Collect like terms and solve",
        ],
    )


def corners(random):
    """Introduce missing lengths before escalating the algebra."""
    x = random.randint(8, 14)
    h = random.randint(9, 15)
    a = random.randint(2, 5)
    b = random.randint(2, 5)
    c = random.randint(2, 5)

    yield "Recover the missing sides", [
        compound(
            geometry.corner("x", h, a, b),
            x, 2, 1,
            "Subtract a known horizontal length from x.",
            guided=True,
        ),
        compound(
            geometry.corner(linear(2), h, a, b),
            x + 2, 2, 2,
            "Recover a missing length from a multiple of x.",
            guided=True,
        ),
        compound(
            geometry.corner(linear(2, c), h, a, b),
            x - 1, 2, 3,
            "Simplify the missing horizontal expression.",
        ),
        compound(
            geometry.corner(linear(2, c), linear(1, b + 2), a, b),
            x + 1, 3, 3,
            "Find both missing sides as algebraic expressions.",
        ),
    ]

    x = random.randint(5, 9)
    a = random.randint(2, 5)
    b = random.randint(2, 5)
    c = random.randint(2, 5)
    d = random.randint(2, 4)

    yield "Subtract algebraic lengths", [
        compound(
            geometry.corner(
                linear(3, a), 14, "x", b
            ),
            x, 3, 3,
            "Subtract x from a longer algebraic side.",
            guided=True,
        ),
        compound(
            geometry.corner(
                linear(4, a), linear(2, b),
                linear(1, c), d
            ),
            x + 2, 4, 4,
            "Subtract an entire additive expression.",
        ),
        compound(
            geometry.corner(
                linear(5, a), linear(2, b),
                linear(2, -c), linear(1, -d)
            ),
            x + 1, 4, 5,
            "Handle subtraction of a negative constant in both directions.",
        ),
        compound(
            geometry.corner(
                linear(4, -a),
                linear(-1, x + 15),
                linear(1, b),
                linear(-1, x + 5)
            ),
            x - 1, 5, 5,
            "Use two decreasing expressions and recognise cancellation.",
            requested="cut_width",
        ),
    ]


def notches(random):
    """Introduce an indentation with two extra vertical boundaries."""
    x = random.randint(9, 15)
    a = random.randint(2, 4)
    b = random.randint(2, 4)
    c = random.randint(2, 4)
    height = random.randint(10, 16)

    yield "Trace an indented boundary", [
        compound(
            geometry.notch("x", height, a, b, c),
            x + 2, 4, 1,
            "Identify both vertical sides of the indentation.",
            guided=True,
        ),
        compound(
            geometry.notch(linear(2, a), height, b, c, a),
            x - 1, 4, 3,
            "Recover an upper edge by two subtractions.",
        ),
        compound(
            geometry.notch(
                linear(3, a), linear(1, height),
                "x", linear(1, b), c
            ),
            x, 5, 4,
            "Recover the remaining width after two algebraic lengths.",
        ),
        compound(
            geometry.notch(
                linear(4, a), linear(2, height),
                linear(1, -b), linear(1, c), linear(1, a)
            ),
            x + 1, 5, 5,
            "Include an algebraic depth twice and substitute after solving.",
            requested="depth",
        ),
    ]


def comparison(first, second, x, geometry_level, algebra_level, intention):
    item = questions.equal_perimeters(
        first, second, x,
        tuple(first["dimensions"]),
        tuple(second["dimensions"]),
        geometry_level, algebra_level, intention,
    )

    if any(item["missing_lengths"]):
        item["demand"]["capabilities"].append(
            "reconstruct_missing_lengths"
        )
    return item


def comparisons(random):
    """Move from a known perimeter to equality between two expressions."""
    x = random.randint(5, 10)
    a = random.randint(3, 7)
    b = random.randint(5, 9)
    c = random.randint(2, 4)
    d = random.randint(2, 4)

    first = comparison(
        geometry.rectangle("2*x", b),
        geometry.rectangle("x", b + x),
        x, 2, 4,
        "Equate two simple rectangular perimeters.",
    )

    root = x + 2
    second = comparison(
        geometry.rectangle(linear(3, a), b),
        geometry.rectangle(linear(1, a), b + 2 * root),
        root, 2, 5,
        "Collect unknowns on both sides of a perimeter equation.",
    )

    root = x + 1
    third = comparison(
        geometry.corner(
            linear(3, a), linear(1, b), c, d
        ),
        geometry.rectangle(
            linear(2, a), b + 2 * root
        ),
        root, 5, 5,
        "Reconstruct an L-shaped boundary before comparing perimeters.",
    )

    root = x + 3
    fourth = comparison(
        geometry.notch(
            linear(3, a), linear(1, b + 4),
            c, d, linear(1, 1)
        ),
        geometry.corner(
            linear(2, a), linear(1, b + 5 + 2 * root),
            d, c
        ),
        root, 6, 6,
        "Reconstruct both boundaries and calculate the common perimeter.",
    )

    yield "Equal perimeters", [first, second, third, fourth]
def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Choose a non-negative integer seed")

    for attempt in range(100):
        random = Random(seed + attempt * 1000003)
        groups = list(rectangles(random))
        base = seed + attempt * 1000003
        groups.extend(corners(Random(base + 101003)))
        groups.extend(notches(Random(base + 203009)))
        groups.extend(comparisons(Random(base + 307009)))
        signatures = [
            str((item["prompt"], item["figure"]))
            for _, rows in groups
            for item in rows
        ]
        coincidental = any(
            item["requested"] in ("width", "height", "depth", "cut_width", "cut_height")
            and item["final_value"] == item["equation"]["solution"]["value"]
            for _, rows in groups
            for item in rows
        )
        if not coincidental and len(signatures) == len(set(signatures)):
            yield from groups
            return

    raise ValueError("Unable to construct a distinct perimeter set")
"""Review twelve straight-line coordinate illustrations in the Studio viewer.

Role: present · Part of: worksheet_studio/straight_lines · Pure

Mirrors ratio_gallery and fraction_gallery: twelve authored examples let the
teacher inspect the 4-quadrant coordinate grid, points, lines, gradient
triangles and explanation overlays before building the full Straight Lines
generators.
"""

import html

from . import coordinate_scene, geometry_svg


# ---- Authored review examples ---------------------------------------

EXAMPLES = (
    (
        "four_quadrants", "Four quadrants", True,
        "Write the coordinates of the points A, B, C and D.",
        "Read the x-value across first, then the y-value up or down.",
        "A(3, 2), B(-2, 4), C(-4, -3), D(2, -3)",
    ),
    (
        "axis_points", "Points on the axes", True,
        "Write the coordinates of P, Q, R and S.",
        "Points on the x-axis have y = 0. Points on the y-axis have x = 0.",
        "P(3, 0), Q(0, 3), R(-4, 0), S(0, -4)",
    ),
    (
        "horiz_vert", "Horizontal and vertical", True,
        "Write the equations of the two straight lines shown.",
        "On the horizontal line y is always 3. On the vertical line x is always -2.",
        "y = 3  and  x = -2",
    ),
    (
        "plot_blank", "Blank plotting grid", True,
        "Complete a table of values and plot the line y = 2x - 1.",
        "Put each x-value in to get y out, plot the (x, y) pairs and join them with a straight line.",
        "(-2, -5), (-1, -3), (0, -1), (1, 1), (2, 3), (3, 5)",
    ),
    (
        "y_intercept", "Reading the y-intercept", True,
        "Write the coordinate where the line crosses the y-axis and state c.",
        "The y-intercept is the output when x = 0. The line crosses at (0, -2).",
        "(0, -2)   c = -2",
    ),
    (
        "pos_gradient", "Positive gradient (rise / run)", True,
        "Use the triangle to find the gradient of the line.",
        "When x increases by 1, y rises by 2. Gradient = rise / run = 2 / 1.",
        "m = 2",
    ),
    (
        "neg_gradient", "Negative gradient", True,
        "Find the gradient of the falling line.",
        "Moving 1 right, the line drops by 2, so the rise is -2.",
        "m = -2",
    ),
    (
        "frac_gradient", "Fractional gradient", True,
        "Find the gradient of the line.",
        "Pick two grid points: 2 right and 1 up gives rise / run = 1 / 2.",
        "m = 1/2",
    ),
    (
        "read_equation", "Reading y = mx + c", True,
        "Find the equation of the straight line in the form y = mx + c.",
        "The line crosses the y-axis at (0, 1) so c = 1. It rises 2 for every 1 right so m = 2.",
        "y = 2x + 1",
    ),
    (
        "parallel_lines", "Parallel lines", True,
        "Compare the two lines shown. What is the same and what is different?",
        "Both lines rise 2 for every 1 right (same gradient m = 2), but they cross the y-axis at 1 and -3.",
        "y = 2x + 1  and  y = 2x - 3",
    ),
    (
        "perpendicular_lines", "Perpendicular lines", True,
        "The lines y = 2x + 1 and y = -1/2 x + 1 meet at (0, 1). Check their gradients.",
        "Their gradients are negative reciprocals: 2 x (-1/2) = -1, so they meet at a right angle.",
        "m1 x m2 = 2 x (-1/2) = -1",
    ),
    (
        "intersection", "Intersection of two lines", True,
        "Read the coordinates where y = 2x + 1 and y = 5 - 2x intersect.",
        "At x = 1, both rules give the same output y = 3.",
        "(1, 3)",
    ),
)


# ---- Presentation ---------------------------------------------------

def gallery(act):
    parts = [
        '<div class="geo-root">',
        '<div class="geo-head">',
        '<div class="geo-kicker">QUESTIONBANK &nbsp; / &nbsp; STRAIGHT LINES</div>',
        '<h2>Straight lines</h2>',
        '<small>Twelve 4-quadrant coordinate grid models. Tap an illustration '
        'to compare the question and its explanation overlay.</small>',
        '</div>',
        '<div class="bar">',
        act("Geometry", "geo:open"),
        act("Fractions", "frac:open"),
        act("Ratio", "ratio:open"),
        act("Lines", "lines:open", "act first"),
        '</div>',
        '<div class="geo-grid">',
    ]

    for index, example in enumerate(EXAMPLES):
        kind, title = example[:2]
        scene = coordinate_scene.layout(kind)
        parts.extend([
            '<div class="geo-card" role="button" data-qb="lines:%d:support">'
            % index,
            '<div class="geo-number">%02d</div>' % (index + 1),
            geometry_svg.render(scene),
            '<div class="geo-name">%s</div>' % html.escape(title),
            '</div>',
        ])

    parts.extend(['</div>', '</div>'])
    return parts


def inspect(index, mode, act):
    if not 0 <= index < len(EXAMPLES):
        raise ValueError("Unknown straight-line example")
    if mode not in ("question", "support", "explain"):
        raise ValueError("Unknown straight-line presentation")

    kind, title, essential, prompt, explanation, answer = EXAMPLES[index]
    count = len(EXAMPLES)
    parts = [
        '<div class="geo-inspect">',
        '<div class="bar">',
        act("‹ Lines", "lines:open"),
        act("Previous", "lines:%d:%s" % ((index - 1) % count, mode)),
        act("Next", "lines:%d:%s" % ((index + 1) % count, mode)),
        '</div>',
        '<div class="geo-head">',
        '<div class="geo-kicker">STRAIGHT LINES &nbsp; / &nbsp; %02d OF %02d</div>'
        % (index + 1, count),
        '<h2>%s</h2>' % html.escape(title),
        '<small>%s</small>' % (
            "Essential diagram" if essential else "Optional visual support"
        ),
        '</div>',
        '<div class="sets">',
    ]

    for key, label in (
        ("question", "Question"),
        ("support", "Support"),
        ("explain", "Explanation"),
    ):
        parts.append(act(
            label,
            "lines:%d:%s" % (index, key),
            "act chosen" if mode == key else "act",
        ))

    parts.extend([
        '</div>',
        '<div class="geo-question"><p>%s</p></div>' % html.escape(prompt),
    ])

    if essential or mode != "question":
        scene = coordinate_scene.layout(kind, explain=mode == "explain")
        parts.extend([
            '<div class="geo-large">',
            geometry_svg.render(scene),
            '</div>',
        ])

    if mode == "explain":
        parts.extend([
            '<div class="geo-question">',
            '<div class="geo-kicker">REASONING</div>',
            '<p>%s</p>' % html.escape(explanation),
            '<div class="geo-maths">%s</div>' % html.escape(answer),
            '</div>',
        ])

    parts.append('</div>')
    return parts
"""Connected quadratics: teaching plan (v2, all 17 stages).

Role: plan · Part of: questionbank/quadratics · Pure

Built to docs/QUADRATICS_CONNECTED.txt (18 Dec 2026). Decide which tool
to use, connect the different forms of a quadratic, then use them in
geometry, with graphs and in reasoning. The main teaching ends after
stage 15. Stage 16 derives the quadratic formula and is optional; no
other stage depends on it. Stage 17 takes the circle and line of stage 12
further. Version 2 added it and left stages 1 to 16 exactly as they were.
Higher throughout.
"""


JUDGE = ("If it is true, explain why. If it is false, give an example that "
         "shows it.")

TOPIC = "Connected quadratics"
KEY = "quadratics.connected"
VERSION = 2
SAME_STAGES = (1,)       # editions whose stages are all here, unchanged

BLOCKS = (
    ("A", "Representations and choices", 1, 4),
    ("B", "Quadratics in geometry", 5, 8),
    ("C", "Equations and graphical connections", 9, 12),
    ("D", "Independent reasoning", 13, 15),
    ("E", "Optional enrichment", 16, 16),
    ("F", "Taking the circle and line further", 17, 17),
)

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("One quadratic written three ways", "compare_forms read_form read_form read_form",
     "Use the three forms above for every question."),
    ("What can we find?", "explore explore explore explore",
     "There is no fixed order. Write down anything that you can work out."),
    ("Choosing a method", "choose choose choose choose",
     "Say which method you will use, and why, before you start. Give exact answers."),
    ("When should we change strategy?", "exhaust exact quicker quicker",
     "A method can be correct and still not be the best one to use."),
    ("Rectangles and area", "form_area solve_area interpret_area area",
     "A length can never be negative."),
    ("A border around a rectangle",
     "border_sides form_border solve_border interpret_border",
     "Use the same photograph for the whole stage."),
    ("Missing sides", "form_triangle solve_triangle interpret_triangle triangle",
     "Decide what connects the three sides of the triangle."),
    ("Making the greatest area", "side_expression area_expression area_square greatest",
     "Use the same rectangle for the whole stage."),
    ("Two rules giving the same output",
     "read_meeting explain_meeting solve_meeting coordinates",
     "Use the same two graphs for the whole stage."),
    ("Where do they meet?", "intersect intersect intersect intersect",
     "Find the coordinates of every point where the two graphs meet."),
    ("How many times do they meet?", "count_meeting count_meeting count_meeting find_k",
     "Every question uses the curve y = x². Do not draw the graphs."),
    ("Circle and line", "on_circle circle_level circle_line explain_circle",
     "Every point on the circle fits its equation."),
    ("Reconstructing a quadratic", "rebuild not_unique rebuild_roots rebuild_turn",
     "Choose the form that makes best use of what you know."),
    ("Inspecting claims", "claim claim claim claim",
     "Decide whether each claim is true. " + JUDGE),
    ("Independent mixed review", "maximum area intersect find_range",
     "Decide how to start each one."),
    ("Where does the quadratic formula come from?",
     "derive_divide derive_square derive_finish derive",
     "Use letters all the way through. You can use the formula without knowing this."),
    ("When both letters are squared",
     "circle_line circle_line both_squared circle_gradient",
     "Put the line into the other equation. Find both values for every solution."),
)


def form_id(code):
    return "algebra.quadratic_connections." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Connected quadratics stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Connected quadratics position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]


def block(stage):
    for letter, _, first, last in BLOCKS:
        if first <= stage <= last:
            return letter
    raise ValueError("Invalid Connected quadratics stage")

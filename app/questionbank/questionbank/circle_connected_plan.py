"""Connected Circle Theorems: teaching plan (v1).

Role: plan · Part of: questionbank/circle_theorems · Pure

Built to docs/CIRCLE_CONNECTED.txt (20 stages, 80 questions). No new
theorems: the difficulty comes from spotting familiar geometry, choosing a
useful line to draw and joining several facts together.
"""

TOPIC = "Circle theorems"
KEY = "circle.connected"
VERSION = 1
PLANNED_STAGES = 20

O = "O is the centre of the circle."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. What can we find?
    ("Explore the diagram",
     "connected_explore connected_explore connected_explore "
     "connected_routes",
     "AB is a diameter and O is the centre. Give a reason for everything "
     "you find."),
    ("Which fact helps first?",
     "connected_first connected_first connected_first connected_compare",
     "You only need to give a useful first step, not the whole solution. "
     "Where O is shown, it is the centre."),
    # B. Hidden isosceles triangles
    ("Equal radii inside a larger diagram",
     "connected_radii connected_radii connected_radii connected_radii",
     O + " Give a reason for each step."),
    ("Two triangles, one circle",
     "connected_draw connected_radii connected_hidden connected_hidden",
     O + " Give a reason for each step."),
    ("Working backwards",
     "connected_hidden connected_hidden connected_hidden connected_hidden",
     O + " Give a reason for each step."),
    # C. Missing construction lines
    ("What could you draw?",
     "connected_draw connected_draw connected_draw connected_draw",
     O + " You do not need to finish each problem."),
    ("Where does the radius lie?",
     "connected_inside connected_outside connected_why connected_outside",
     O + " Look carefully at where OC is, or where it would be."),
    # D. Parallel lines and intersecting chords
    ("Carrying an angle across the circle",
     "connected_parallel connected_parallel connected_parallel "
     "connected_parallel",
     "A, B, C and D are on the circle. AB is parallel to DC. Give a reason "
     "for each step."),
    ("Angles at the crossing",
     "connected_crossing connected_crossing connected_crossing "
     "connected_crossing",
     "A, B, C and D are on the circle. AC and BD cross at X. Give a reason "
     "for each step."),
    # E. Hidden shapes and regular polygons
    ("A familiar shape inside the circle",
     "connected_shape connected_shape connected_shape connected_shape",
     "Where O is shown, it is the centre. No angles are given, so look for a "
     "shape you know."),
    ("How long is the diagonal?",
     "connected_hexagon connected_hexagon connected_hexagon "
     "connected_exact",
     "ABCDEF is a regular hexagon with its corners on a circle. O is the "
     "centre."),
    # F. Tangents and familiar geometry
    ("Two kinds of alternate angles",
     "connected_alternate connected_alternate connected_alternate "
     "connected_sides",
     "UT is a tangent to the circle at A, and UT is parallel to BC."),
    ("What follows from two tangents?",
     "connected_tangents connected_tangents connected_tangents "
     "connected_tangents",
     O + " Give a reason for each step."),
    # G. Finding lengths
    ("Where is the right angle?",
     "connected_pythagoras connected_pythagoras connected_pythagoras "
     "connected_pythagoras",
     "Where there is a circle, O is its centre. Say how you know there is a "
     "right angle."),
    ("The same area in two ways",
     "connected_area connected_area connected_height connected_height",
     "Where there is a circle, O is its centre. Show your working."),
    # H. Algebraic geometry
    ("Writing an equation",
     "connected_equation connected_equation connected_equation "
     "connected_equation",
     O + " Say which fact gives you each equation."),
    ("Which equation fits?",
     "connected_equation connected_equation connected_equation "
     "connected_equation",
     "Where O is shown, it is the centre. Say which fact gives you each "
     "equation."),
    # I. Independent challenges
    ("Find the missing angle",
     "connected_hidden connected_hidden connected_hidden connected_hidden",
     O + " Explain each step."),
    ("Putting ideas together",
     "connected_crossing connected_tangents connected_exact "
     "connected_outside",
     "Where O is shown, it is the centre. Give reasons for your answers."),
    ("Four final problems",
     "connected_crossing connected_challenge connected_challenge "
     "connected_challenge",
     "Where O is shown, it is the centre. Show your working and give "
     "reasons."),
)


def form_id(code):
    return "geometry.circles." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Connected Circle Theorems stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Connected Circle Theorems position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]

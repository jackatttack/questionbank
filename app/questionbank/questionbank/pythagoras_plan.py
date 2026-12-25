"""Pythagoras: teaching plan (v2).

Role: plan · Part of: questionbank/pythagoras · Pure

Built to docs/PYTHAGORAS_TEACHING_PLAN.txt (28 stages authored 18 Dec;
visual picks 19 Dec in worksheet_studio/pythagoras_gallery_lab.py). Stages
are added block by block: Blocks A (1-14), B (15-22) and C (23-28) are here. Later
blocks append rows; never reorder them.
"""

TOPIC = "Pythagoras"
KEY = "pythagoras.full"
VERSION = 2

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Three numbers that belong together",
     "pythagoras.squares pythagoras.squares pythagoras.squares "
     "pythagoras.error",
     "Use the right-angled triangle in the diagram."),
    ("Is it just those three numbers?",
     "pythagoras.triple pythagoras.triple pythagoras.triple pythagoras.triple",
     "Three whole numbers whose two smaller squares add to the largest square "
     "are called a Pythagorean triple."),
    ("Seeing the squares",
     "pythagoras.square_areas pythagoras.square_areas "
     "pythagoras.square_areas pythagoras.square_areas",
     "A square is drawn on each side of the right-angled triangle."),
    ("Can we use Pythagoras?",
     "pythagoras.can_use pythagoras.can_use pythagoras.can_use "
     "pythagoras.can_use",
     "Decide whether Pythagoras can find x directly. Explain your answer. "
     "Do not calculate."),
    ("Which side is different?",
     "pythagoras.hypotenuse pythagoras.hypotenuse pythagoras.hypotenuse "
     "pythagoras.error",
     "The hypotenuse is the side opposite the right angle. It is always the "
     "longest side. Do not calculate."),
    ("Writing the equation",
     "pythagoras.equation pythagoras.equation pythagoras.equation "
     "pythagoras.error",
     "Write an equation for x. Do not solve it."),
    ("Finding the hypotenuse",
     "pythagoras.hypotenuse_find pythagoras.hypotenuse_find "
     "pythagoras.hypotenuse_find pythagoras.hypotenuse_find",
     "These are the triangles from the last stage. Now find x."),
    ("The missing shorter side",
     "pythagoras.leg_find pythagoras.leg_find pythagoras.leg_find "
     "pythagoras.leg_find",
     "The unknown can be one of the shorter sides. The equation stays the "
     "same."),
    ("Finding shorter sides independently",
     "pythagoras.leg_find pythagoras.leg_find pythagoras.leg_find "
     "pythagoras.error",
     "Each missing side is one of the shorter sides."),
    ("Add or subtract?",
     "pythagoras.add_subtract pythagoras.add_subtract "
     "pythagoras.add_subtract pythagoras.add_subtract",
     "Decide whether x² needs the squares added or subtracted. Write the "
     "calculation for x², but do not work it out."),
    ("When the answer is not an integer",
     "pythagoras.non_integer pythagoras.non_integer pythagoras.non_integer "
     "pythagoras.non_integer",
     "Write x as a square root first, then give x to 1 decimal place."),
    ("Checking a solution",
     "pythagoras.check pythagoras.check pythagoras.check pythagoras.check",
     "Each student has tried to find x. Decide whether they are right, and "
     "explain."),
    ("Is the triangle right-angled?",
     "pythagoras.converse pythagoras.converse pythagoras.converse "
     "pythagoras.error",
     "A triangle is right-angled only when the squares of its two shorter "
     "sides add to the square of its longest side."),
    ("Exact lengths and surds",
     "pythagoras.exact pythagoras.exact pythagoras.exact pythagoras.exact",
     "Give each length as an exact value. Simplify any square root."),
    ("Finding the hidden triangle",
     "pythagoras.hidden pythagoras.hidden pythagoras.hidden pythagoras.hidden",
     "Find a right-angled triangle in each shape and say which length it could "
     "help you find. Do not calculate."),
    ("Putting the length to work",
     "pythagoras.hidden_use pythagoras.hidden_use pythagoras.hidden_use "
     "pythagoras.hidden_use",
     "These are the shapes from the last stage. Find each length, then use it."),
    ("Distance on a coordinate grid",
     "pythagoras.grid_distance pythagoras.grid_distance "
     "pythagoras.grid_distance pythagoras.grid_distance",
     "Each square on the grid is 1 unit."),
    ("Distance without a grid",
     "pythagoras.distance pythagoras.distance pythagoras.distance "
     "pythagoras.exact",
     "Find the horizontal change and the vertical change first. A quick sketch "
     "can help."),
    ("Two connected right triangles",
     "pythagoras.connected_plan pythagoras.connected pythagoras.connected "
     "pythagoras.connected",
     "AD is perpendicular to BC. Use the diagram for every question."),
    ("Creating a right angle in a circle",
     "pythagoras.semicircle pythagoras.semicircle pythagoras.semicircle "
     "pythagoras.error",
     "The angle in a semicircle is a right angle: join the ends of a diameter "
     "to any point on the circle, and the angle there is 90°."),
    ("A radius and a tangent",
     "pythagoras.tangent pythagoras.tangent pythagoras.tangent "
     "pythagoras.tangent",
     "A tangent touches a circle at one point. It is perpendicular to the "
     "radius at that point."),
    ("Chords and hidden symmetry",
     "pythagoras.chord pythagoras.chord pythagoras.chord pythagoras.error",
     "The perpendicular from the centre of a circle to a chord cuts the chord "
     "in half."),
    ("Which triangle can we use?",
     "pythagoras.solid_name pythagoras.solid_name pythagoras.solid_triangle "
     "pythagoras.solid_triangle",
     "ABCD is the bottom of the cuboid and EFGH is directly above it, with E "
     "above A. Do not calculate."),
    ("Across a cuboid",
     "pythagoras.solid_length pythagoras.solid_length pythagoras.solid_formula "
     "pythagoras.solid_length",
     "This is the cuboid from the last stage. Triangle ACG is drawn beside it "
     "in its true shape."),
    ("Further three-dimensional problems",
     "pythagoras.solid_exact pythagoras.solid_exact pythagoras.solid_exact "
     "pythagoras.solid_exact",
     "Give each answer as an exact value. Do not round part of the way "
     "through."),
    ("Algebraic lengths",
     "pythagoras.algebraic pythagoras.algebraic pythagoras.algebraic "
     "pythagoras.algebraic",
     "Write a Pythagoras equation for each triangle, then solve it."),
    ("What can we find?",
     "pythagoras.mixed pythagoras.mixed pythagoras.mixed pythagoras.mixed",
     "Before you start each question, write down the first useful fact you "
     "can find."),
    ("Challenge: unfamiliar relationships",
     "pythagoras.challenge pythagoras.challenge pythagoras.challenge "
     "pythagoras.challenge",
     "Challenge. Some of these questions need expanding brackets and solving "
     "quadratic equations."),
    ("Working backwards",
     "pythagoras.backwards pythagoras.backwards pythagoras.backwards "
     "pythagoras.backwards",
     "Use the perimeter or the area to find a length first. All lengths are "
     "in centimetres."),
)


def form_id(code):
    return "geometry." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Pythagoras stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Pythagoras position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
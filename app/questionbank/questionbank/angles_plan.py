"""Angle Foundations: teaching plan (v1).

Role: plan · Part of: questionbank/angles · Pure

Built to docs/ANGLES_FOUNDATIONS.txt (18 stages authored 18 Dec; visual
reference in worksheet_studio/angles_gallery_lab.py). An angle measures a
turn; students reconstruct angle facts from 90°, 180° and 360° before
formal names and algebra.
"""

TOPIC = "Angles"
KEY = "angles.foundations"
VERSION = 1

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Measuring a turn",
     "angles.turn angles.turn angles.turn angles.turn",
     "An angle measures a turn. Describe each turn as a fraction of a full "
     "turn."),
    ("Giving turns a size",
     "angles.turn_degrees angles.turn_degrees angles.turn_degrees "
     "angles.turn_degrees",
     "A full turn is 360°. Give the size of each turn in degrees."),
    ("Clockwise and anticlockwise",
     "angles.direction angles.direction angles.direction angles.direction_reason",
     "The same two directions can be joined by turning clockwise or "
     "anticlockwise."),
    ("Naming angles",
     "angles.classify angles.classify angles.classify angles.classify",
     "Classify each pair of angles as acute, right, obtuse, straight or "
     "reflex."),
    ("Estimation",
     "angles.estimate angles.estimate angles.estimate angles.estimate",
     "Estimate each angle without a protractor. Choose the closest value "
     "from the three given."),
    ("Measuring accurately",
     "angles.measure angles.measure angles.measure angles.measure",
     "Measure each marked angle with a protractor. Give your answer to the "
     "nearest degree."),
    ("Angle size and arm length",
     "angles.arm_length angles.arm_length angles.arm_length "
     "angles.arm_length_reason",
     "Compare the turns shown in the diagrams."),
    ("A quarter turn",
     "angles.right_split angles.right_split angles.right_split angles.error",
     "A marked right angle measures 90°. Find the missing angle x."),
    ("A straight line",
     "angles.line_pair angles.line_pair angles.line_pair angles.line_pair",
     "Angles on a straight line total 180°. Find each missing angle."),
    ("Several angles on a line",
     "angles.line_multi angles.line_multi angles.line_multi angles.line_multi",
     "All the angles meet on a straight line. Find each missing angle."),
    ("Around a point",
     "angles.point_sum angles.point_sum angles.point_sum angles.point_sum",
     "Angles around a point make a full turn of 360°. Find each missing "
     "angle."),
    ("Which total?",
     "angles.choose_total angles.choose_total angles.choose_total angles.error",
     "Write down the total to use (90°, 180° or 360°) before calculating."),
    ("What can we find?",
     "angles.crossing_build angles.crossing_build angles.crossing_build "
     "angles.crossing_pattern",
     "Two straight lines cross at a point. Use the diagram for every "
     "question."),
    ("Explaining the pattern",
     "angles.crossing_build angles.crossing_build angles.opposite_proof "
     "angles.opposite_proof",
     "Use angles on a straight line to explain why opposite angles match."),
    ("Independent crossings",
     "angles.crossing_find angles.crossing_find angles.crossing_find "
     "angles.error",
     "Each diagram shows two intersecting straight lines."),
    ("Writing equations",
     "angles.equation angles.equation angles.equation angles.equation",
     "Write an equation for x from each diagram. Do not solve it."),
    ("Solving and interpreting",
     "angles.solve angles.solve angles.solve angles.solve",
     "Write an equation, solve for x, and substitute back to find every "
     "angle in the diagram."),
    ("Independent exploration",
     "angles.explore angles.explore angles.explore angles.explore",
     "Use what you know about turns, lines and crossings to find as much as "
     "you can."),
)


def form_id(code):
    return "geometry." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Angle Foundations stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Angle Foundations position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
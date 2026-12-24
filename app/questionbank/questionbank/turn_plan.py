"""Rotations: teaching plan (v1, all 24 stages).

Role: plan · Part of: questionbank/transformations · Pure

Built to docs/TRANSFORM_TURN.txt, the second of the five ladders in
docs/TRANSFORM_FAMILY.txt. Tracing comes before coordinates, and the vector
from the centre carries every later turn. Stages 12 to 16 are one linked study
that hides the centre and then finds it again. Stages 22 to 24 are independent
practice.
"""

TOPIC = "Rotations"
KEY = "transformation.turn"
VERSION = 1

BLOCKS = (
    ("A", "Circles, clocks and tracing", 1, 3),
    ("B", "Quarter turns and half turns", 4, 6),
    ("C", "Any centre", 7, 11),
    ("D", "Hide the centre", 12, 16),
    ("E", "Find the centre", 17, 21),
    ("F", "Practice", 22, 24),
)

TURNING = "geometry.turning"
ROTATE = "geometry.rotation"
CENTRE = "geometry.rotation_centre"
DESCRIBE = "geometry.rotation_describe"

# Which skill owns each form code used below.
SKILLS = {
    TURNING: "string_length string_reach string_test clock_turn turn_arrow "
             "trace_corner trace_shape same_radius",
    ROTATE: "turn_point half_direction centre_vector turn_vector still_corner "
            "turn_shape same_turn shortest_turn before_turn",
    CENTRE: "radius_length radii_triangle radii_equal centre_test "
            "crease_midpoint crease_line many_centres why_crease creases_meet "
            "corner_fits corner_repair half_centre half_why same_crease "
            "find_centre",
    DESCRIBE: "name_rotation describe_rotation",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Circles, clocks and tracing
    ("A pin and a string",
     "string_length string_reach string_test string_test",
     "A pencil at A is tied to a pin at O. The string stays tight."),
    ("Round the clock", "clock_turn clock_turn clock_turn clock_turn",
     "Start from where the hand points now every time."),
    ("Trace and turn", "turn_arrow trace_corner trace_shape same_radius",
     "Trace the triangle and the arrow. Hold the tracing paper still at O and "
     "turn it 90° anticlockwise."),

    # B. Quarter turns and half turns
    ("Quarter turns clockwise", "turn_point turn_point turn_point turn_point",
     "Rotate each point 90° clockwise about O."),
    ("Quarter turns anticlockwise",
     "turn_point turn_point turn_point turn_point",
     "Rotate each point 90° anticlockwise about O."),
    ("Opposite ends", "turn_point turn_point turn_point half_direction",
     "Rotate each point 180° about O."),

    # C. Any centre
    ("Move the pin", "centre_vector turn_vector turn_point turn_point",
     "Find the vector from O to A. Turn the vector. Then start from O again."),
    ("A different centre", "turn_point turn_point turn_point turn_point",
     "Start from O every time, not from (0, 0)."),
    ("A corner that stays still",
     "still_corner turn_shape turn_shape turn_shape",
     "The centre of rotation is a corner of the triangle."),
    ("Outside the shape", "turn_shape turn_shape turn_shape same_turn",
     "The centre of rotation is outside the triangle."),
    ("Read the turn",
     "shortest_turn shortest_turn shortest_turn shortest_turn",
     "A turns about O. Give the shortest turn. If no turn works, say why."),

    # D. Hide the centre
    ("Two equal radii",
     "radius_length radius_length radii_triangle radii_equal",
     "A was turned 90° about O to A′. Draw the lines OA and OA′."),
    ("Hide the pin", "centre_test centre_test centre_test centre_test",
     "A was rotated to A′. The angle is not known."),
    ("Every possible pin", "crease_midpoint crease_line many_centres why_crease",
     "A was rotated to A′. The angle is not known."),
    ("A second pair of points",
     "crease_line crease_midpoint creases_meet name_rotation",
     "One rotation takes A to A′ and B to B′."),
    ("Check another corner",
     "corner_fits corner_fits corner_fits corner_repair",
     "One rotation should take A to A′, B to B′ and C to C′."),

    # E. Find the centre
    ("Half-turn shortcut", "half_centre half_centre half_centre half_why",
     "Each half turn takes A to A′."),
    ("Choose a useful pair",
     "crease_line same_crease find_centre name_rotation",
     "One rotation takes A to A′, B to B′ and C to C′."),
    ("Between the grid lines",
     "half_centre half_centre half_centre half_centre",
     "Some points are halfway between grid lines. Read them carefully."),
    ("Find the centre", "find_centre find_centre find_centre find_centre",
     "Use tracing paper, or draw two perpendicular bisectors."),
    ("Find the angle",
     "shortest_turn shortest_turn shortest_turn shortest_turn",
     "Each rotation is about O."),

    # F. Practice
    ("Rotations: practice 1", "turn_shape turn_shape turn_shape turn_shape",
     "Write down the coordinates of each triangle you draw."),
    ("Rotations: practice 2",
     "before_turn before_turn before_turn before_turn",
     "Write down the coordinates of each triangle you draw."),
    ("Rotations: practice 3",
     "describe_rotation describe_rotation describe_rotation "
     "describe_rotation",
     "Describe fully the single transformation that maps triangle P onto "
     "triangle Q."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]

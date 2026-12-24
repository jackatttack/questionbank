"""Exact trigonometric values: teaching plan (v1, all 25 stages).

Role: plan · Part of: questionbank/trigonometry · Pure

Built to docs/TRIG_EXACT_VALUES.txt. Half an equilateral triangle and half a
square give every value from 30° to 60°, a hypotenuse of 1 gives 0° and 90°,
and only then is there a table to complete and recall. Stage 18 completes
Foundation. Higher adds rationalising, arithmetic, lengths and proof.
"""

TOPIC = "Exact trigonometric values"
KEY = "trigonometry.exact"
VERSION = 1

BLOCKS = (
    ("A", "Half an equilateral triangle", 1, 6),
    ("B", "Half a square", 7, 9),
    ("C", "Zero and ninety degrees", 10, 12),
    ("D", "Remember and use", 13, 18),
    ("E", "Exact arithmetic and lengths", 19, 25),
)

TRIANGLE = "geometry.exact_triangles"
VALUE = "geometry.exact_values"
UNIT = "geometry.exact_unit_radius"
RECALL = "geometry.exact_recall"
WORK = "geometry.exact_calculation"
LENGTH = "geometry.exact_lengths"

# Which skill owns each form code used below.
SKILLS = {
    TRIANGLE: "equal_sides equal_angles midpoint_halves congruent_halves "
              "half_angle half_angles_all half_sides_wrong name_hypotenuse "
              "height_equation height_exact height_rounded square_facts "
              "square_isosceles square_angles square_diagonal "
              "bigger_diagonal missing_height missing_halves missing_square "
              "repair_angle draw_half draw_square",
    VALUE: "role_and_length write_three same_hypotenuse equal_values "
           "tan_product swap_mistake write_value equal_legs size_mistake "
           "from_drawing",
    UNIT: "part_as_trig unit_point draw_radius read_endpoint tan_from_parts "
          "tan_undefined tan_mistake",
    RECALL: "complete_row compare_rows recall_values find_theta equal_theta "
            "check_value",
    WORK: "rationalise_value same_value repair_value combine_values "
          "square_value square_identity square_mistake rounded_value "
          "explain_swap prove_identity any_square any_triangle",
    LENGTH: "exact_length exact_hypotenuse exact_height exact_area "
            "side_from_diagonal square_measures exact_context",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

FIRST = "This triangle is half of an equilateral triangle."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Half an equilateral triangle
    ("Start with equal sides",
     "equal_sides equal_angles midpoint_halves congruent_halves",
     "Sides with the same marks are equal."),
    ("Cut it in half",
     "half_angle half_angle half_angles_all half_sides_wrong",
     "The equilateral triangle is cut from its top corner to the midpoint of "
     "the base."),
    ("Find the height",
     "name_hypotenuse height_equation height_exact height_rounded",
     "The height of the equilateral triangle is h."),
    ("Look from 30°",
     "role_and_length role_and_length role_and_length write_three",
     FIRST),
    ("Look from 60°",
     "role_and_length role_and_length same_hypotenuse write_three",
     FIRST),
    ("Swap the angle",
     "equal_values equal_values tan_product swap_mistake",
     FIRST),

    # B. Half a square
    ("Split a square",
     "square_facts square_isosceles square_angles square_diagonal",
     "The square is cut along a diagonal."),
    ("Look from 45°", "write_value write_value write_value equal_legs",
     "This triangle is half of a square."),
    ("Does size matter?",
     "bigger_diagonal write_value write_value size_mistake",
     "This square is larger. Its angles are the same."),

    # C. Zero and ninety degrees
    ("A hypotenuse of 1", "part_as_trig part_as_trig unit_point unit_point",
     "OP = 1. PD is vertical and OD is horizontal."),
    ("Zero and ninety degrees",
     "draw_radius read_endpoint draw_radius read_endpoint",
     "OP = 1. The x-coordinate of P is cos(θ), and the y-coordinate is "
     "sin(θ)."),
    ("What happens to tan?",
     "tan_from_parts tan_from_parts tan_undefined tan_mistake",
     "tan(θ) = sin(θ)/cos(θ)"),

    # D. Remember and use
    ("Complete the drawing",
     "missing_height missing_halves missing_square repair_angle",
     "Use what you know about half an equilateral triangle and half a "
     "square."),
    ("Draw it from memory",
     "draw_half from_drawing draw_square from_drawing",
     "Sketch each shape yourself."),
    ("Complete the table",
     "complete_row complete_row complete_row compare_rows",
     "Sketch the triangles if they help. Do not use a calculator."),
    ("Without the table",
     "recall_values recall_values recall_values recall_values",
     "Write every value exactly."),
    ("Find the angle", "find_theta find_theta find_theta equal_theta",
     "θ is from 0° to 90°, including 0° and 90°."),
    ("Check the value", "check_value check_value check_value check_value",
     "Do not use a calculator."),

    # E. Exact arithmetic and lengths
    ("Two ways to write it",
     "rationalise_value rationalise_value same_value repair_value",
     "To rationalise a denominator, write the fraction with no root "
     "underneath."),
    ("Combine exact values",
     "combine_values combine_values combine_values combine_values",
     "Work out each answer exactly. Replace each part with its value first."),
    ("Squares of exact values",
     "square_value square_value square_identity square_mistake",
     "sin²(θ) means (sin(θ))²."),
    ("Exact lengths",
     "exact_length exact_length exact_length exact_hypotenuse",
     "Find x exactly. Do not use a calculator."),
    ("Exact area and perimeter",
     "exact_height exact_area side_from_diagonal square_measures",
     "Give each answer exactly."),
    ("Exact values: practice",
     "find_theta combine_values exact_context rounded_value",
     "Give each answer exactly."),
    ("Explain why it always works",
     "any_square any_triangle explain_swap prove_identity",
     "Use algebra. Every letter is positive."),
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

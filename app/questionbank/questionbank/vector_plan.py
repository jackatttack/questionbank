"""Vectors: teaching plan (v1, all 32 stages).

Role: plan · Part of: questionbank/transformations · Pure

Built to docs/TRANSFORM_VECTOR.txt, the last of the five ladders in
docs/TRANSFORM_FAMILY.txt. Columns on a grid come first, and stage 8 completes
Foundation. Then letters take the place of numbers: routes, midpoints, ratios,
and proofs that lines are parallel, meet, or are one line. Stages 31 and 32 are
independent practice.
"""

TOPIC = "Vectors"
KEY = "vector.full"
VERSION = 1

BLOCKS = (
    ("A", "Arrows and columns", 1, 8),
    ("B", "Combine, and test for parallel", 9, 12),
    ("C", "Routes with letters", 13, 18),
    ("D", "Ratios along a line", 19, 21),
    ("E", "Compare and prove", 22, 27),
    ("F", "Lines that cross", 28, 30),
    ("G", "Practice", 31, 32),
)

COLUMN = "geometry.vector_columns"
COMBINE = "geometry.vector_combine"
ROUTE = "geometry.vector_routes"
RATIO = "geometry.vector_division"
PROOF = "geometry.vector_proof"

# Which skill owns each form code used below.
SKILLS = {
    COLUMN: "between_points equal_vectors opposite_vector reverse_vector "
            "find_start vector_length draw_journey add_columns close_journey "
            "multiply_column negative_column subtract_columns zero_column "
            "missing_move solve_simple",
    COMBINE: "combine_columns solve_column parallel_multiple collinear_test "
             "off_the_line both_vectors parallel_test same_line_test "
             "slide_to_line",
    ROUTE: "write_route closed_route through_other",
    RATIO: "count_parts one_part shared_vector locate_point divided_route "
           "past_the_end why_negative",
    PROOF: "one_unknown two_unknowns why_not_parallel prove_parallel "
           "compare_lengths parallel_reason restore_parallel prove_collinear "
           "find_division prove_beyond same_midpoint unknown_route "
           "compare_routes what_follows same_line_why point_on_line "
           "exam_divided exam_proof exam_midpoint exam_crossing",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

LETTERS = "The letters on the arrows stand for vectors."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Arrows and columns
    ("Arrows that agree",
     "between_points between_points equal_vectors opposite_vector",
     "Write each vector as a column vector."),
    ("Reverse a journey",
     "reverse_vector find_start vector_length vector_length",
     "Going back changes both signs."),
    ("Build an arrow", "draw_journey draw_journey draw_journey draw_journey",
     "Start at S. Put the start of each arrow at the tip of the one before."),
    ("Add vectors", "add_columns add_columns add_columns close_journey",
     "Add the top numbers. Then add the bottom numbers."),
    ("Multiply a vector",
     "multiply_column multiply_column negative_column negative_column",
     "Multiply both numbers. A negative number turns the arrow round."),
    ("Subtract by reversing",
     "negative_column subtract_columns subtract_columns zero_column",
     "To subtract a vector, add its reverse."),
    ("Find the missing move",
     "between_points between_points between_points missing_move",
     "Use the points on the grid."),
    ("Column vectors: practice",
     "add_columns subtract_columns subtract_columns solve_simple",
     "Work out each answer as a column vector."),

    # B. Combine, and test for parallel
    ("Multiply, then combine",
     "combine_columns combine_columns combine_columns solve_column",
     "Do the multiplying first."),
    ("Parallel vectors",
     "parallel_multiple parallel_multiple parallel_multiple "
     "parallel_multiple",
     "Two vectors are parallel when one is a multiple of the other."),
    ("On the same line?",
     "between_points between_points collinear_test off_the_line",
     "Points on one straight line are called collinear."),
    ("Parallel is not enough",
     "both_vectors parallel_test same_line_test slide_to_line",
     "Parallel lines do not have to be the same line."),

    # C. Routes with letters
    ("Letters replace numbers",
     "write_route write_route write_route write_route",
     LETTERS + " Travel only along the arrows, and use a minus sign to go "
     "backwards."),
    ("Choose a route", "write_route write_route write_route closed_route",
     LETTERS),
    ("Parallelogram", "write_route write_route write_route write_route",
     "OABC is a parallelogram. Opposite sides are the same vector."),
    ("Two routes agree", "write_route write_route write_route through_other",
     "OABC is a parallelogram. M is the midpoint of AB."),
    ("Half a side", "write_route write_route write_route write_route",
     "M is the midpoint of OA."),
    ("Halfway between two points",
     "write_route write_route write_route through_other",
     "M is the midpoint of AB."),

    # D. Ratios along a line
    ("Share a vector in a ratio",
     "count_parts one_part shared_vector locate_point",
     "P is on the line AB. The diagram is not drawn accurately."),
    ("Ratios with letters",
     "divided_route divided_route divided_route divided_route",
     "P is on the line AB. The diagram is not drawn accurately."),
    ("Past the end", "past_the_end past_the_end past_the_end why_negative",
     "AB is extended past B to C. The diagram is not drawn accurately."),

    # E. Compare and prove
    ("Compare coefficients",
     "one_unknown one_unknown two_unknowns why_not_parallel",
     "𝐚 and 𝐛 are not parallel, and neither is zero."),
    ("Prove that lines are parallel",
     "write_route write_route prove_parallel compare_lengths",
     "M is the midpoint of OA. N is the midpoint of OB."),
    ("Change the division",
     "write_route compare_lengths parallel_reason restore_parallel",
     "M is on OA and N is on OB. The diagrams are not drawn accurately."),
    ("Prove that points are on one line",
     "write_route write_route prove_collinear find_division",
     "OAB is a triangle."),
    ("A point outside", "write_route write_route prove_beyond find_division",
     "OAB is a triangle."),
    ("Diagonals", "write_route write_route through_other same_midpoint",
     "OABC is a parallelogram."),

    # F. Lines that cross
    ("Two lines cross",
     "unknown_route unknown_route compare_routes find_division",
     "M is the midpoint of AB. N is the midpoint of OB. OM and AN cross at X."),
    ("A different crossing",
     "unknown_route unknown_route compare_routes find_division",
     "M is the midpoint of AB. N is on OB. OM and AN cross at X."),
    ("What is missing?",
     "what_follows same_line_why prove_collinear write_route",
     "Parallel vectors do not always lie on the same line."),

    # G. Practice
    ("Vectors: practice 1",
     "exam_divided exam_proof exam_proof point_on_line",
     "OAB is a triangle. Each question is separate."),
    ("Vectors: practice 2",
     "exam_proof exam_proof exam_midpoint exam_crossing",
     "Each question is separate. The diagrams are not drawn accurately."),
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

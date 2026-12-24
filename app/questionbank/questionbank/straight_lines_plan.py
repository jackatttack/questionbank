"""Straight lines: teaching plan (v1).

Role: plan · Part of: questionbank/straight_lines · Pure

Foundation: Stages 1-18 (Q1-Q72)
Higher:     Stages 19-25 (Q73-Q100)
Challenge:  Stage 26 (Q101-Q104)

Anchored in two mental models:
1. Input -> Output (x goes in, y comes out).
2. Find m (rise/run or parallel/perpendicular) and sub a point for c.
"""

TOPIC = "Straight lines"
KEY = "straight_lines.full"
VERSION = 1

PREFIX = "algebra.straight_lines."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # Block 1: Input, output and points on a line
    ("Input goes in, output comes out",
     "input_output input_output input_output reverse_input",
     "Put each x-value into the rule to find the output y, and write the "
     "coordinate pair (x, y). In the last question, work backwards to find x."),
    ("Reading and plotting coordinates",
     "read_quadrants read_axes plot_collinear check_coords",
     "Read or plot each coordinate pair (x, y): across first for x, then "
     "up or down for y."),
    ("Does this point lie on the line?",
     "point_on_line point_on_line point_on_line check_membership",
     "Put the x-value of the point into the equation and check whether "
     "the output matches y."),

    # Block 2: Tables of values and plotting lines
    ("Horizontal and vertical lines",
     "horiz_table vert_points read_hv check_hv",
     "Think about which coordinate stays fixed for every point on the line."),
    ("Completing a table of values",
     "table_pos table_neg table_decreasing table_frac",
     "Substitute each x-value into the equation to complete the table."),
    ("Plotting y = mx + c from a table",
     "plot_origin plot_unit plot_general plot_negative",
     "Complete the table of values, plot the points and join them with a "
     "straight line."),
    ("Checking a plotted line",
     "fix_table odd_point compare_parallel judge_plot",
     "Use the input-output rule to check each table or graph carefully."),

    # Block 3: Reading a graph — c and m separately, then together
    ("Reading the y-intercept (c)",
     "read_c_pos read_c_neg read_c_zero read_c_contrast",
     "The y-intercept c is the output when x = 0: where the line crosses "
     "the y-axis."),
    ("Positive integer gradients (rise over run)",
     "grad_tri_unit grad_tri_scaled grad_no_tri grad_compare",
     "Gradient is rise divided by run: how much y rises when x increases "
     "by 1."),
    ("Negative and fractional gradients",
     "grad_neg grad_frac_pos grad_frac_neg check_grad",
     "Read from left to right. A falling line has a negative gradient."),
    ("Reading y = mx + c from a graph",
     "graph_eq_pos graph_eq_neg_c graph_eq_neg_m graph_eq_frac",
     "Read the y-intercept c and the gradient m, then write y = mx + c."),
    ("Reading m and c from an equation",
     "eq_read_std eq_read_reordered eq_match_signs check_reordered",
     "The gradient m is the coefficient of x. The constant term is c."),

    # Block 4: The core engine — find m, sub a point for c
    ("Finding c by substituting a point",
     "sub_c_pos sub_c_neg sub_c_neg_m sub_c_frac",
     "Write y = mx + c with the given gradient, substitute the point "
     "(x, y) and solve for c."),
    ("Route 1 for m: rise over run from two points",
     "two_pt_m_pos two_pt_m_neg_x two_pt_m_neg two_pt_m_frac",
     "Use m = (y2 - y1) / (x2 - x1). Keep the points in the same order."),
    ("Equation from two points (Route 1 + sub for c)",
     "two_pt_eq two_pt_eq_c two_pt_eq_neg check_sub_order",
     "Find m using rise over run, then substitute one point to find c."),
    ("Rearranging ax + by = c into y = mx + c",
     "rearrange_add rearrange_div rearrange_both rearrange_neg_y",
     "Make y the subject to read off the gradient m and y-intercept c."),
    ("Route 2a for m: parallel lines",
     "parallel_identify parallel_intercept parallel_point parallel_rearrange",
     "Parallel lines have the same gradient m. Find m, then substitute a "
     "point to find c."),
    ("Foundation mixed review",
     "review_graph review_member review_two_pts review_parallel",
     "Decide which method fits each question before you start."),

    # Block 5: Perpendicular lines and choosing your route (Higher)
    ("Route 2b for m: perpendicular gradients",
     "perp_m_int perp_m_frac perp_classify check_perp_m",
     "Perpendicular gradients multiply to -1: flip the fraction and "
     "change the sign."),
    ("Equation of a perpendicular line",
     "perp_eq_int perp_eq_unit_frac perp_eq_frac perp_eq_rearrange",
     "Find the perpendicular gradient, then substitute the given point "
     "to find c."),
    ("Choosing your route for m",
     "route_two_pts route_parallel route_perp_seg judge_perp_full",
     "To find an equation you need m and c. Identify which route gives m "
     "and which point gives c."),

    # Block 6: Connections, geometry and challenge (Higher)
    ("Midpoints and axis intercepts",
     "midpoint_std midpoint_reverse axis_intercepts axis_area",
     "The midpoint averages the x-coordinates and averages the "
     "y-coordinates. Set x = 0 or y = 0 for axis intercepts."),
    ("Perpendicular bisectors",
     "bisector_scaffold bisector_std bisector_neg check_bisector",
     "Find the midpoint M and the gradient of AB, take the perpendicular "
     "gradient, then substitute M to find c."),
    ("Intersections and geometric reasoning",
     "intersection_eq collinear_show foot_perp unknown_coord",
     "Use gradients and equations to connect lines and prove geometric "
     "properties."),
    ("Higher mixed review",
     "higher_perp higher_bisector higher_area higher_unknown",
     "Choose your route for m and substitute a point for c."),
    ("Challenge: circles, areas and parameters",
     "challenge_tangent challenge_two_lines challenge_rect challenge_param",
     "Optional Grade 9 extensions using the same find-m and sub-for-c "
     "strategy."),
)


def expected_form(stage, position):
    codes = STAGES[stage - 1][1].split()
    return PREFIX + codes[position - 1]


def instruction(stage):
    return STAGES[stage - 1][2]
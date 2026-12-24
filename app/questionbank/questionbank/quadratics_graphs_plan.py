"""Quadratic graphs: teaching plan (v1, all 28 stages).

Role: plan · Part of: questionbank/quadratics · Pure

Built to docs/QUADRATICS_GRAPHS.txt (18 Dec 2026). Meet y = x² through
inputs and outputs, make tables and plot them, read a graph, solve
equations from it, then find its features with algebra and sketch it.
No transformations, completing the square or quadratic formula.
"""


TOPIC = "Quadratic graphs"
KEY = "quadratics.graphs"
VERSION = 1

BLOCKS = (
    ("A", "Discovering the parabola", 1, 5),
    ("B", "Tables and plotting", 6, 10),
    ("C", "Reading information", 11, 15),
    ("D", "Graphical solutions", 16, 18),
    ("E", "Sketching through algebra", 19, 24),
    ("F", "Connections and independent work", 25, 28),
)

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("What happens when we square the input?", "output output output explain",
     "An x-value goes in and a y-value comes out."),
    ("Building a table", "table table table explain",
     "Every question uses y = x². Look for a pattern."),
    ("How are the outputs changing?", "changes changes explain explain",
     "Find how much the output changes each time x goes up by 1."),
    ("Drawing the first quadratic", "plot_first plot_first plot_first plot_first",
     "Use the same grid for all four questions. Build up one drawing of y = x²."),
    ("Is this the correct shape?", "judge judge judge judge",
     "Compare each drawing with the outputs that you know."),
    ("Changing the calculation", "table table table table",
     "Square the input before you do anything else."),
    ("Plotting from a supplied table",
     "plot_table plot_table plot_table plot_table",
     "Plot every point, then join them with a smooth curve."),
    ("Adding a linear term", "output output table explain",
     "Every question uses the same rule. Put negative inputs in brackets."),
    ("Completing and plotting",
     "complete_plot complete_plot complete_plot complete_plot",
     "Complete the table first. Then plot the points and draw a smooth curve."),
    ("Checking a quadratic graph",
     "check_graph check_graph check_graph check_graph",
     "Use the rule to check. Do not rely on how the graph looks."),
    ("Where does it meet the axes?", "intercepts intercepts intercepts intercepts",
     "On the y-axis, x = 0. On the x-axis, y = 0."),
    ("Turning points", "turning turning turning turning",
     "The turning point has an input and an output. Read the question carefully."),
    ("Symmetry", "symmetry symmetry symmetry symmetry",
     "Matching points are the same distance from the axis of symmetry."),
    ("Finding the middle", "midpoint midpoint midpoint midpoint",
     "The axis of symmetry is halfway between the roots."),
    ("How many roots?", "root_count root_count root_count root_count",
     "A root is an input that gives an output of 0."),
    ("Finding an input from an output",
     "read_graph read_graph estimate explain",
     "Use the graph of y = x² for all four questions."),
    ("Solving from a quadratic graph",
     "solve_graph solve_graph solve_graph estimate",
     "Use the same graph for all four questions. Think of the right-hand side as "
     "an output."),
    ("Mixed review", "complete_plot turning midpoint root_count",
     "Decide what each question needs."),
    ("Which way does it open?", "opening opening opening opening",
     "You do not need to work anything out."),
    ("Finding the y-intercept without plotting",
     "y_intercept y_intercept y_intercept y_intercept",
     "When x = 0, what comes out?"),
    ("Finding the roots without plotting",
     "x_intercepts x_intercepts x_intercepts x_intercepts",
     "On the x-axis the output is zero."),
    ("Sketching from factorised form", "sketch sketch sketch sketch",
     "Mark where each graph meets the axes. A sketch does not need a scale."),
    ("Finding the turning point algebraically",
     "turn_algebra turn_algebra turn_algebra turn_algebra",
     "Use the roots and symmetry to find the input. Then find the output."),
    ("Sketching from expanded form", "sketch sketch sketch sketch",
     "Label the intercepts and the turning point."),
    ("One graph, several questions",
     "solve_graph solve_graph inequality turning",
     "Use the same graph for all four questions."),
    ("Two graphs, the same output",
     "intersections intersections intersections intersections",
     "Where two graphs meet, both rules give the same output for the same input."),
    ("What can we find?", "find_all find_all find_all find_all",
     "Write down everything you can work out. Give a reason each time."),
    ("Independent review and the unresolved equation",
     "sketch turn_algebra no_solution unresolved",
     "Decide how to start each one."),
)


def form_id(code):
    return "algebra.quadratic_graph." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Quadratic graphs stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Quadratic graphs position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]


def block(stage):
    for letter, _, first, last in BLOCKS:
        if first <= stage <= last:
            return letter
    raise ValueError("Invalid Quadratic graphs stage")

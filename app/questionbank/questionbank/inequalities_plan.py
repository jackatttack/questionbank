"""Inequalities: teaching plan (v2, all 33 stages).

Role: plan · Part of: questionbank/inequalities · Pure

Built to docs/INEQUALITIES.txt. A solution is a set, so the ladder tests one
value, then looks for all of them. Symbols and number lines come first, then
solving, then the one operation that reverses the sign. Both ends, regions and
quadratics follow after Foundation. x is any real number unless a question
asks for integers. Stages 22, 23 and 32 are independent practice. Version 2 added
stage 33 and left stages 1 to 32 exactly as they were.
"""

TOPIC = "Inequalities"
KEY = "inequalities.full"
VERSION = 2
SAME_STAGES = (1,)       # editions whose stages are all here, unchanged

BLOCKS = (
    ("A", "What the symbols say", 1, 5),
    ("B", "Number lines", 6, 10),
    ("C", "Solving", 11, 13),
    ("D", "Negative multipliers", 14, 17),
    ("E", "Longer inequalities and decisions", 18, 21),
    ("F", "Independent practice", 22, 23),
    ("G", "Two conditions", 24, 25),
    ("H", "Regions", 26, 28),
    ("I", "Quadratic inequalities", 29, 32),
    ("J", "Harder quadratic inequalities", 33, 33),
)

MEANING = "inequality.meaning"
LINE = "inequality.line"
SOLVE = "inequality.solve"
WHOLE = "inequality.whole"
DOUBLE = "inequality.double"
REGION = "inequality.region"
QUADRATIC = "inequality.quadratic"

# Which skill owns each form code used below.
SKILLS = {
    MEANING: "compare test_value from_words turn_round one_solution "
             "no_largest keep_order reverse_order",
    LINE: "read_ray draw_ray test_between draw_interval list_integers",
    SOLVE: "one_step two_step negative_step negative_two_step first_step "
           "both_sides brackets",
    WHOLE: "integer_limit integer_claim decision",
    DOUBLE: "double combine",
    REGION: "test_point shade_side shade_region count_pairs",
    QUADRATIC: "read_graph quadratic repeated_root quadratic_context "
               "leading",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

SOLVE_EACH = "Solve each inequality."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. What the symbols say
    ("Which is larger?", "compare compare compare compare",
     "Write <, > or = in each box."),
    ("Does it fit?", "test_value test_value test_value test_value",
     "Answer yes or no, and explain."),
    ("Words and symbols", "from_words from_words from_words from_words",
     "x is the number of people. Write an inequality for x."),
    ("Reading backwards", "turn_round turn_round turn_round turn_round",
     "Rewrite each inequality with x first."),
    ("One value or all?",
     "one_solution one_solution one_solution no_largest",
     "x can be any number, not only an integer."),

    # B. Number lines
    ("Reading rays", "read_ray read_ray read_ray read_ray",
     "Each number line shows the solutions of one inequality."),
    ("Drawing rays", "draw_ray draw_ray draw_ray draw_ray",
     "Show all the solutions on the number line."),
    ("Between two numbers",
     "test_between test_between test_between test_between",
     "A solution must satisfy both parts. Answer yes or no."),
    ("Drawing intervals",
     "draw_interval draw_interval draw_interval draw_interval",
     "Show all the solutions on the number line."),
    ("Integer solutions",
     "list_integers list_integers list_integers list_integers",
     "List all the integer values of x."),

    # C. Solving
    ("Keeping order", "keep_order keep_order keep_order keep_order",
     "Do the same thing to both sides, and write the true comparison."),
    ("One step", "one_step one_step one_step one_step", SOLVE_EACH),
    ("Two steps", "two_step two_step two_step two_step", SOLVE_EACH),

    # D. Negative multipliers
    ("Reflecting the line",
     "reverse_order reverse_order reverse_order reverse_order",
     "Write < or > in each box."),
    ("Dividing by a negative",
     "negative_step negative_step negative_step negative_step", SOLVE_EACH),
    ("Two steps again",
     "negative_two_step negative_two_step negative_two_step "
     "negative_two_step", SOLVE_EACH),
    ("Where did it change?",
     "first_step first_step first_step first_step",
     "Each question shows a pupil’s first step. Is the step correct? Then "
     "solve the inequality."),

    # E. Longer inequalities and decisions
    ("Both sides", "both_sides both_sides both_sides both_sides",
     SOLVE_EACH),
    ("Brackets", "brackets brackets brackets brackets", SOLVE_EACH),
    ("A whole number answer",
     "integer_limit integer_limit integer_limit integer_limit",
     "Solve the inequality first. Then choose the integer."),
    ("Making a decision", "decision decision decision decision",
     "Write an inequality for n, and use it to answer the question."),

    # F. Independent practice
    ("Inequalities: practice 1",
     "draw_ray two_step list_integers negative_two_step",
     "Show your working."),
    ("Inequalities: practice 2",
     "turn_round brackets integer_claim decision", "Show your working."),

    # G. Two conditions
    ("Double inequalities", "double double double double",
     "Solve each inequality. Then show the solutions on the number line."),
    ("Both or either?", "combine combine combine combine",
     "Describe all the values of x, and show them on the number line."),

    # H. Regions
    ("Testing coordinates", "test_point test_point test_point test_point",
     "Answer yes or no, and show the calculation."),
    ("A boundary and a side",
     "shade_side shade_side shade_side shade_side",
     "Draw the boundary, and shade the points that satisfy the inequality. "
     "Use a dashed line if the boundary is not included."),
    ("A region",
     "shade_region shade_region shade_region shade_region",
     "Shade the region that satisfies all three inequalities. Use a dashed "
     "line for a boundary that is not included."),

    # I. Quadratic inequalities
    ("Where is the graph positive?",
     "read_graph read_graph read_graph read_graph",
     "Use the graph to solve each inequality."),
    ("Solving quadratic inequalities",
     "quadratic quadratic quadratic quadratic", SOLVE_EACH),
    ("Touching the axis",
     "repeated_root repeated_root repeated_root repeated_root",
     "Find all the real values of x that satisfy each inequality."),
    ("Inequalities: practice 3",
     "double quadratic count_pairs quadratic_context", "Give reasons."),

    # J. Harder quadratic inequalities
    ("A number in front of x²", "leading leading leading leading",
     SOLVE_EACH + " Find where each bracket is zero first."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Inequalities stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Inequalities position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]

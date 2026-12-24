"""Linear simultaneous equations: teaching plan (v1, all 40 stages).

Role: plan · Part of: questionbank/simultaneous · Pure

Built to docs/SIMULTANEOUS_LINEAR.txt (22 December 2026). What a solution
means, the teacher's elimination method, negative answers, multiplying one
equation and then both, then organising, modelling, graphs and substitution.
Foundation ends after stage 31 (Q124). Graphs come after that point.
"""


TOPIC = "Simultaneous equations"
KEY = "simultaneous.linear"
VERSION = 1

BLOCKS = (
    ("A", "What is a solution?", 1, 5),
    ("B", "Making a variable disappear", 6, 11),
    ("C", "Fluency, negatives and zero", 12, 16),
    ("D", "Making a match", 17, 21),
    ("E", "Multiplying both equations", 22, 26),
    ("F", "Organising the equations", 27, 28),
    ("G", "Where is the other equation?", 29, 31),
    ("H", "More demanding algebra", 32, 34),
    ("I", "Seeing the solution", 35, 36),
    ("J", "Substitution", 37, 38),
    ("K", "Connected mathematics", 39, 40),
)

SOLVE = "Solve each pair of simultaneous equations."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("What makes an equation true?",
     "test_pair test_pair missing_value another_pair",
     "A solution makes an equation true. In each pair, the first number is x "
     "and the second is y."),
    ("How many solutions?", "pair_table pair_table pair_halves pair_count",
     "Every question uses the same equation."),
    ("True at the same time", "test_both test_both pair_search pair_adjust",
     "Use these two equations for every question."),
    ("What changed?", "objects_first objects_second objects_extra objects_both",
     "In each question, objects that look the same have the same value."),
    ("Putting the letters in order",
     "write_equation write_equation organise_easy organise_easy",
     "Write equations. You do not need to solve them."),

    ("Is there a matching pair?", "match match match match",
     "Find any matching terms. They must contain the same letter and have "
     "coefficients of equal size. Do not solve the equations."),
    ("Add or subtract?", "operation operation operation operation",
     "Find the matching pair. Decide whether to add or subtract to eliminate "
     "it. Do not solve."),
    ("Did anything disappear?",
     "check_step check_step check_step check_step",
     "Decide whether each student has eliminated a variable. Check the "
     "arithmetic as well."),
    ("Find the first unknown", "first_value first_value first_value first_value",
     "Eliminate one variable and solve the equation that is left. Stop when "
     "you know one value."),
    ("Find the other unknown",
     "put_back put_back put_back put_back_error",
     "One value has already been found. Substitute it into the equation to "
     "find the other."),
    ("Solve the pair", "solve solve solve solve",
     SOLVE + " Give both values and check your answers."),

    ("Choose the operation", "solve solve solve solve", SOLVE),
    ("A negative first answer",
     "first_sign solve_negative solve_negative solve_negative",
     "Solve each pair. Check the sign of your first answer carefully."),
    ("A negative second answer",
     "solve_negative solve_negative solve_negative solve_negative", SOLVE),
    ("Zero and negative totals",
     "solve_zero solve_zero solve_negative solve_negative",
     "Solve each pair. Check both values in the original equations."),
    ("More than one way", "two_ways two_methods sign_error solve_negative",
     "There can be more than one good method."),

    ("Make another copy", "copy_total copy_compare copy_explain solve_one",
     "What happens if you have two of everything?"),
    ("Multiply the whole equation", "scale scale scale scale_error",
     "Multiply each equation as instructed. Write the complete new equation."),
    ("Which equation should change?",
     "make_match make_match make_match make_match",
     "Create a matching pair by multiplying one equation. Write the new "
     "equation. Do not solve the pair."),
    ("Multiply and eliminate", "solve_one solve_one solve_one solve_one", SOLVE),
    ("Same method, different signs",
     "solve_one solve_one solve_one_negative solve_one_negative",
     "Solve each pair. Check both answers."),

    ("Make the coefficients match",
     "common_multiple common_multiple common_choice common_signs",
     "Find a positive whole number to multiply each term by, so that the "
     "coefficients have equal size. Give the multipliers and the new terms."),
    ("Build two new equations",
     "scale_both scale_both scale_both scale_both",
     "Multiply both equations to create the matching pair. Write both new "
     "equations. Stop before eliminating."),
    ("Multiply both and solve", "solve_two solve_two solve_two solve_two", SOLVE),
    ("Smaller common multiples and signs",
     "solve_two solve_two solve_two solve_two", SOLVE + " Use any valid method."),
    ("What would you do first?", "solve solve_one solve_two scale_repair",
     "Solve each pair. Explain any mistake that you find."),

    ("Put the equations into columns",
     "organise organise organise organise",
     "Write each equation with the x term first, then the y term, and the "
     "number on the right."),
    ("Organise and solve",
     "organise_solve organise_solve organise_solve organise_solve", SOLVE),
    ("Find the two equations", "model model model model",
     "Write two equations. Say what each letter stands for if the question "
     "does not. You do not need to solve them."),
    ("Form and solve", "model_solve model_solve model_target model_target",
     "Form two simultaneous equations and solve them. Give your answers in "
     "context."),
    ("Foundation review", "solve organise_solve solve_two model_solve",
     "Decide how to start each one."),

    ("Expand and collect first", "brackets brackets brackets brackets", SOLVE),
    ("Fractions and decimals in the equations",
     "fractions fractions decimals fractions",
     "Solve each pair. Show how you simplify the equations first."),
    ("The answers are not whole numbers",
     "exact exact exact exact", SOLVE + " Give exact answers."),

    ("Where do the lines meet?", "read_graph explain_graph draw_line draw_both",
     "Every point on a line makes its equation true."),
    ("How many solutions?",
     "count_solutions count_solutions count_solutions find_constant",
     "The first equation is the same every time. Explain each answer."),

    ("What can replace y?", "replace replace replace replace",
     "Substitute the given expression for y. Find x, then find y."),
    ("Substitute the whole expression",
     "substitute substitute substitute substitute_error",
     "Solve by substitution. Keep the whole expression together."),

    ("Where is the other equation?",
     "not_enough hidden_equation hidden_equation hidden_equation",
     "Decide what information you can use and solve the problem. Explain if "
     "there is not enough information."),
    ("Independent reasoning",
     "review_exact find_coefficients review_claims line_through",
     "Show your reasoning clearly."),
)


def form_id(code):
    return "algebra.simultaneous." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Simultaneous equations stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Simultaneous equations position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]


def block(stage):
    for letter, _, first, last in BLOCKS:
        if first <= stage <= last:
            return letter
    raise ValueError("Invalid Simultaneous equations stage")
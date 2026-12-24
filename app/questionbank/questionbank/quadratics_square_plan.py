"""Completing the square: teaching plan (v1, all 29 stages).

Role: plan · Part of: questionbank/quadratics · Pure

Built to docs/QUADRATICS_SQUARE.txt (18 Dec 2026). Build the squared
bracket that gives the x terms, see what constant it makes, then adjust
to reach the goal number. Next, choose an input that makes the square
zero, read graphs, and solve equations. The formula is never needed.
Higher throughout: GCSE lists completing the square as Higher content.
"""


TOPIC = "Completing the square"
KEY = "quadratics.square"
VERSION = 1

BLOCKS = (
    ("A", "Understanding squared brackets", 1, 4),
    ("B", "Making adjustments", 5, 9),
    ("C", "Non-monic quadratics", 10, 14),
    ("D", "Clever input choice", 15, 19),
    ("E", "Graphical interpretation", 20, 22),
    ("F", "Solving equations", 23, 27),
    ("G", "Independent consolidation", 28, 29),
)

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("A bracket multiplied by itself", "expand expand expand expand_error",
     "Squaring a bracket means multiplying it by itself."),
    ("Where does the middle term come from?", "middle middle middle middle",
     "Find only the number in front of x. Do not expand the whole bracket."),
    ("Working backwards", "half half half half",
     "Reverse what you did in the last stage."),
    ("What constant have we made?", "constant constant constant constant_error",
     "Find only the number term. Do not expand the whole bracket."),
    ("Hitting the goal number", "goal goal goal goal",
     "What do you add to reach the goal number? It can be negative."),
    ("Adjusting an existing square", "adjust adjust adjust adjust",
     "The square already makes the x² and x terms. Only the number needs to change."),
    ("Choosing the square and adjusting it", "bracket constant monic monic",
     "Choose the bracket, see what constant it makes, then adjust."),
    ("Negative middle terms", "monic monic monic monic_error",
     "Complete the square. Take care with the signs."),
    ("Independent monic practice", "monic monic monic monic",
     "Complete the square."),
    ("Taking out the multiplier", "multiplier multiplier multiplier multiplier",
     "Take the number in front of x² out of the x² and x terms only. Then stop."),
    ("Remember the multiplier", "scaled scaled scaled scaled",
     "Find only the constant that each expression makes. Show the multiplication."),
    ("One example, step by step", "multiplier candidate adjustment verify",
     "Use the same expression for the whole stage."),
    ("Positive multipliers", "general general general general_error",
     "Complete the square. Remember that the number outside multiplies the square."),
    ("Negative multipliers and fractional brackets",
     "general general fraction fraction",
     "Complete the square. Leave any fractions exact."),
    ("How small can a square be?", "smallest smallest smallest smallest_error",
     "Think about which input makes the bracket zero."),
    ("Controlling the output", "output output input explain_minimum",
     "Use the same rule for the whole stage."),
    ("Minimum values independently", "extreme extreme extreme extreme_error",
     "Find the minimum value of y, and the value of x that gives it."),
    ("Turning a minimum into a maximum", "extreme compare extreme extreme",
     "The number in front of the square is negative here. What does that change?"),
    ("Why bother completing the square?",
     "optimise optimise optimise optimise",
     "Complete the square first. Then find the minimum or maximum value of y."),
    ("Finding the turning point", "turning turning turning turning",
     "Write the turning point, whether it is a minimum or a maximum, and the axis "
     "of symmetry."),
    ("Connecting representations", "roots axis monic sketch",
     "Use the same quadratic for the whole stage."),
    ("How many solutions could there be?",
     "root_count root_count root_count root_count",
     "Do not solve. Use the smallest or largest output to decide."),
    ("Undoing the operations", "undo undo undo undo",
     "Treat the squared bracket as one thing. Give exact answers."),
    ("Making the square ourselves", "monic rewrite isolate finish",
     "Use the same quadratic for the whole stage."),
    ("Solving independently", "solve solve solve solve",
     "Solve by completing the square. Give exact answers."),
    ("Non-monic equations",
     "solve_general solve_general solve_general solve_general",
     "Solve by completing the square. Give exact answers."),
    ("When the square tells us everything",
     "solve no_solution unfinished solve_fraction",
     "Complete the square, then decide what it tells you."),
    ("What can we establish?", "find_all find_all create create",
     "There may be more than one correct answer."),
    ("Independent mixed review", "monic optimise solve_fraction prove",
     "Decide how to start each one."),
)


def form_id(code):
    return "algebra.complete_square." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Completing the square stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Completing the square position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]


def block(stage):
    for letter, _, first, last in BLOCKS:
        if first <= stage <= last:
            return letter
    raise ValueError("Invalid Completing the square stage")

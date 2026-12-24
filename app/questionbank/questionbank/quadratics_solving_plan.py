"""Solving quadratic equations: teaching plan (v1, all 24 stages).

Role: plan · Part of: questionbank/quadratics · Pure

Built to docs/QUADRATICS_SOLVING.txt (18 Dec 2026). Reverse a square,
understand why a product of zero is useful, solve from brackets that are
already there, then construct the brackets, rearrange, and finally meet
an equation that integer brackets cannot solve.
"""


TOPIC = "Quadratic equations"
KEY = "quadratics.solving"
VERSION = 1

BLOCKS = (
    ("A", "Squaring and reversing", 1, 4),
    ("B", "Why zero is useful", 5, 8),
    ("C", "Solving from existing brackets", 9, 12),
    ("D", "Constructing the brackets", 13, 16),
    ("E", "More demanding equations", 17, 21),
    ("F", "Independent reasoning and transition", 22, 24),
)

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Two inputs can produce the same output",
     "squares squares squares explain_square",
     "Square the input to get the output."),
    ("Solving a square",
     "square square square explain_square",
     "There may be more than one solution. Find them all."),
    ("Isolating the square",
     "isolate isolate isolate isolate",
     "Treat x² as one thing. Get it on its own first."),
    ("A whole bracket squared",
     "bracket_square bracket_square bracket_square bracket_square",
     "Treat the whole bracket as one thing. Do not expand."),
    ("What makes a product zero?",
     "zero_number zero_number zero_number explain_zero",
     "Think about what multiplying by zero does."),
    ("What can we conclude?",
     "zero_letters zero_letters zero_letters explain_zero",
     "A and B each stand for a number."),
    ("When can we use this idea?",
     "zero_letters zero_letters zero_letters zero_letters",
     "Look carefully at the operation and at the number on the right."),
    ("How can we make a bracket zero?",
     "zero_linear zero_linear zero_linear zero_linear",
     "Check each answer by substituting it back in."),
    ("Breaking a quadratic into linear equations",
     "split split split split",
     "At least one bracket must be zero. Write what each bracket would need."),
    ("Solving from brackets",
     "brackets brackets brackets error",
     "Write the two linear equations before you solve them."),
    ("Zero and repeated solutions",
     "brackets brackets brackets brackets",
     "A single letter can be a factor too."),
    ("Checking solutions",
     "check check check error",
     "Substitute the value into each bracket."),
    ("Factorise, then solve",
     "factorise monic monic monic",
     "Factorising rewrites an expression. Solving finds the values of x."),
    ("Make one side zero",
     "rearrange rearranged rearranged rearranged",
     "A product equal to zero tells you something useful, so make one side zero."),
    ("The solution that disappears",
     "common common error common",
     "Make sure that you keep every solution."),
    ("Independent review",
     "isolate monic rearranged error",
     "Decide how to start each one."),
    ("Two familiar linear equations",
     "rational_brackets rational_brackets rational_brackets rational_brackets",
     "Leave any solution that is not a whole number as a fraction."),
    ("Non-monic quadratics",
     "non_monic non_monic non_monic non_monic",
     "Finding the brackets is the search. Then two linear equations remain."),
    ("Existing brackets can be misleading",
     "nonzero_product nonzero_product nonzero_product nonzero_product",
     "Check what the product is equal to before you begin."),
    ("More than one possible route",
     "two_methods bracket_root bracket_root bracket_root",
     "Look for a quick route. Other correct methods are fine too."),
    ("Rearranging more complicated equations",
     "hard_rearranged hard_rearranged hard_rearranged hard_rearranged",
     "Make one side zero, then simplify before you factorise."),
    ("What do the solutions mean?",
     "form context context context",
     "Solve the equation first. Then decide which solutions fit the situation."),
    ("Independent mixed review",
     "common non_monic bracket_root nonzero_error",
     "Decide how to start each one."),
    ("What if our method stops working?",
     "monic monic monic exhaust",
     "Keep a record of every pair you check."),
)


def form_id(code):
    return "algebra.quadratic_equation." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Quadratic solving stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Quadratic solving position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]


def block(stage):
    for letter, _, first, last in BLOCKS:
        if first <= stage <= last:
            return letter
    raise ValueError("Invalid Quadratic solving stage")

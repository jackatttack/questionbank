"""Laws of indices: teaching plan (v2, all 31 stages).

Role: plan · Part of: questionbank/indices · Pure

Built to docs/INDICES_TEACHING_PLAN.txt (teacher reviewed 18 Dec, 9/10).
Stages 1-16 are Foundation: meaning, multiplying, dividing, the zero
index, powers of powers, choosing and combining rules, negative indices
and a review. Higher stages 17-27 cover fractional indices and
combinations. Stages 28-31 are optional common-base equations. Version 2
added stage 31 and left stages 1-30 exactly as they were.
The approved notation is recorded in INDICES_TEACHING_PLAN.txt.
"""

TOPIC = "Laws of indices"
KEY = "indices.full"
VERSION = 2
SAME_STAGES = (1,)       # editions whose stages are all here, unchanged

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("What a power means",
     "indices.notation indices.notation indices.notation indices.error",
     "A power is repeated multiplication. The small raised number is the "
     "index."),
    ("Numbers written as powers",
     "indices.as_power indices.as_power indices.as_power indices.as_power",
     "Write each number as a power of the base given."),
    ("Powers with letters",
     "indices.letters indices.letters indices.letters indices.error",
     "Letters can be written as powers too."),
    ("Multiplying: numbers first",
     "indices.multiply indices.multiply indices.multiply indices.multiply",
     "Multiply powers of the same number. Watch what happens to the "
     "indices."),
    ("Multiplying with letters",
     "indices.multiply indices.multiply indices.multiply indices.error",
     "Simplify. Keep the base and add the indices."),
    ("Multiplying with coefficients",
     "indices.coefficients indices.coefficients indices.coefficients "
     "indices.error",
     "Multiply the numbers, then add the indices of each letter."),
    ("Dividing: numbers first",
     "indices.divide indices.divide indices.divide indices.divide",
     "Divide powers of the same number. Watch what happens to the "
     "indices."),
    ("Dividing with letters and coefficients",
     "indices.divide indices.coefficients indices.coefficients "
     "indices.error",
     "Divide the numbers, then subtract the indices."),
    ("The zero index",
     "indices.zero indices.zero indices.zero indices.error",
     "Use division to find what a power of 0 means."),
    ("A power of a power",
     "indices.power indices.power indices.power indices.power",
     "Raise a power to a power. Watch what happens to the indices."),
    ("A bracket raised to a power",
     "indices.coefficients indices.coefficients indices.coefficients "
     "indices.error",
     "The power outside a bracket applies to everything inside it."),
    ("Which rule?",
     "indices.which_law indices.which_law indices.which_law "
     "indices.which_law",
     "Decide which rule each expression needs before you simplify."),
    ("Combining two rules",
     "indices.combined indices.combined indices.combined indices.error",
     "Use more than one rule. Work one step at a time."),
    ("Negative indices: where they come from",
     "indices.negative indices.negative indices.negative indices.negative",
     "Find out what a negative index means."),
    ("Negative indices with the laws",
     "indices.negative indices.negative indices.negative indices.error",
     "Use negative indices with the rules you already know."),
    ("Foundation review",
     "indices.multiply indices.divide indices.coefficients "
     "index_equations.missing",
     "Use whichever rule each question needs."),
    ("Negative powers of fractions",
     "indices.negative_fraction_base indices.negative_fraction_base "
     "indices.negative_fraction_base indices.error",
     "Find what a negative index does to a fraction."),
    ("Halves and thirds",
     "fractional_indices.unit fractional_indices.unit "
     "fractional_indices.unit fractional_indices.unit",
     "Find what a power of a half or a third means."),
    ("Roots as powers",
     "fractional_indices.unit fractional_indices.unit "
     "fractional_indices.unit indices.error",
     "Roots can be written as powers."),
    ("Reading a fractional index",
     "fractional_indices.operations fractional_indices.operations "
     "fractional_indices.operations fractional_indices.operations",
     "Do not work these out. Say which operations each power asks for."),
    ("Writing it in brackets",
     "fractional_indices.brackets fractional_indices.brackets "
     "fractional_indices.brackets fractional_indices.brackets",
     "Do not work these out. Write each power using brackets."),
    ("Root, then power",
     "fractional_indices.positive fractional_indices.positive "
     "fractional_indices.positive fractional_indices.positive",
     "Work out each value. Take the root first, then the power."),
    ("Root, power, flip",
     "fractional_indices.negative fractional_indices.negative "
     "fractional_indices.negative fractional_indices.negative",
     "Work out each value: root, then power, then flip."),
    ("Fractions and checking work",
     "fractional_indices.rational_base fractional_indices.rational_base "
     "indices.error fractional_indices.negative",
     "Work out each value. Check each student's working."),
    ("Fractional indices with letters",
     "fractional_indices.algebraic fractional_indices.algebraic "
     "fractional_indices.algebraic fractional_indices.algebraic",
     "Simplify. Every letter stands for a positive number."),
    ("Combining rules (Higher)",
     "indices.combined indices.combined indices.combined indices.error",
     "Use more than one rule. Work one step at a time."),
    ("Higher review",
     "fractional_indices.positive fractional_indices.negative "
     "fractional_indices.rational_base indices.combined",
     "Use whichever rule each question needs."),
    ("Writing with a common base",
     "index_equations.rewrite index_equations.rewrite "
     "index_equations.rewrite index_equations.rewrite",
     "Write each as a power of the number given."),
    ("Equations: matching indices",
     "index_equations.missing index_equations.rewrite "
     "index_equations.linear_exponents index_equations.fractional_solution",
     "Solve each equation. Write both sides as powers of the same number."),
    ("Equations needing a common base",
     "index_equations.fractional_solution index_equations.linear_exponents "
     "index_equations.linear_exponents indices.error",
     "Solve each equation. Write both sides as powers of the same number."),
    ("When the powers need more algebra",
     "index_equations.both_powers index_equations.express "
     "index_equations.quadratic index_equations.collapse",
     "Write everything as powers of prime numbers first."),
)


def form_id(code):
    return "number." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Laws of indices stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Laws of indices position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
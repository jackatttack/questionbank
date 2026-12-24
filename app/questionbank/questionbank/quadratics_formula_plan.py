"""The quadratic formula: teaching plan (v1, all 16 stages).

Role: plan · Part of: questionbank/quadratics · Pure

Built to docs/QUADRATICS_FORMULA.txt (18 Dec 2026). The whole formula is
used from the start, as a calculator method. Safe brackets come first,
then complete solutions, rearranging, choosing a method, exact answers
and what the number under the root shows. The formula is never derived.
Higher throughout: GCSE A18 lists the formula as Higher content.
"""


TOPIC = "The quadratic formula"
KEY = "quadratics.formula"
VERSION = 1

BLOCKS = (
    ("A", "Substitution and calculator entry", 1, 5),
    ("B", "Using the complete formula", 6, 9),
    ("C", "Rearranging and choosing", 10, 12),
    ("D", "Exact answers and interpretation", 13, 15),
    ("E", "Independent review", 16, 16),
)

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Finding a, b and c",
     "coefficients coefficients coefficients coefficients",
     "Match each equation to ax² + bx + c = 0. Keep the sign with its number."),
    ("Missing and reordered terms",
     "coefficients coefficients coefficients coefficient_error",
     "Look at the power of x, not at the order of the terms."),
    ("What does the calculator actually calculate?",
     "calculator calculator calculator calculator_error",
     "Use a calculator. Type each one exactly as it is written."),
    ("Substituting into the complete formula",
     "substitute substitute substitute substitute",
     "Put brackets around every number that you substitute."),
    ("One calculation, two answers",
     "entry branch branch explain_branch",
     "Use the same equation for the whole stage."),
    ("Checking against familiar solutions",
     "agree agree agree agree_both",
     "Use the quadratic formula. Then check your answers by factorising."),
    ("Solutions that are not integers",
     "decimals decimals decimals decimals",
     "Use the quadratic formula. Only round at the very end."),
    ("Non-monic equations",
     "decimals_general decimals_general decimals_general decimals_general",
     "Use the quadratic formula. Remember to divide by the whole of 2a."),
    ("Inspecting calculator entries",
     "entry_error entry_error entry_error incomplete",
     "Compare each entry with the formula, one part at a time."),
    ("Make one side zero",
     "standard rearranged rearranged rearranged",
     "Rearrange first. Then find a, b and c."),
    ("Negative leading coefficients",
     "standard standard negative equivalent",
     "Multiplying every term by -1 keeps the solutions the same."),
    ("Which tool would you use?",
     "choose choose choose choose",
     "Look for the quickest route. Other correct methods are fine too."),
    ("Keeping the exact answer",
     "exact exact exact exact_error",
     "Leave the square root in your answer and simplify it."),
    ("What happens inside the square root?",
     "discriminant discriminant discriminant explain_discriminant",
     "Look at the part of the formula under the square root, b² - 4ac."),
    ("What is the calculator telling us?",
     "interpret interpret discriminant interpret",
     "Use the discriminant, b² - 4ac, to explain what is happening."),
    ("Mixed review",
     "choose rearranged exact interpret",
     "Decide how to start each one."),
)


def form_id(code):
    return "algebra.quadratic_formula." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Quadratic formula stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Quadratic formula position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]


def block(stage):
    for letter, _, first, last in BLOCKS:
        if first <= stage <= last:
            return letter
    raise ValueError("Invalid Quadratic formula stage")

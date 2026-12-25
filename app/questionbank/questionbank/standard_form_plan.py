"""Standard form: teaching plan (v2, 72 stages).

Role: plan · Part of: questionbank/standard_form · Pure

Built to docs/STANDARD_FORM.txt. Shifting digits comes first, then the
notation, converting, comparing and arithmetic in full. Index laws and common
powers follow. Stages 23, 54 and 65 to 67 are independent practice.

AUTHORED holds the 76 stages of v1, which the question makers still build in
order, so every set asks what it asked before. STAGES leaves out REPEATS.
"""

TOPIC = "Standard form"
KEY = "standard_form.full"
VERSION = 2

# Stages of v1 that asked questions met elsewhere in the ladder: 38 returned as
# 41, 42, 46 and 47, and 39, 67 and 68 practised what 37, 23 and 56 practise.
REPEATS = (38, 39, 67, 68)

BLOCKS = (
    ("A", "Why standard form exists", 1, 1),
    ("B", "Place value and shifting", 2, 6),
    ("C", "Describing shifts using powers", 7, 10),
    ("D", "Large numbers", 11, 15),
    ("E", "Small numbers", 16, 20),
    ("F", "Mixed conversion", 21, 23),
    ("G", "Equivalent representations", 24, 29),
    ("H", "Comparing and ordering", 30, 34),
    ("I", "Arithmetic through ordinary numbers", 35, 37),
    ("J", "Multiplying and dividing using indices", 38, 48),
    ("K", "Adding and subtracting using common powers", 49, 54),
    ("L", "Calculators and rounding", 55, 58),
    ("M", "Standard form in context", 59, 64),
    ("N", "Independent practice", 65, 67),
    ("O", "Higher connections", 68, 72),
)

PLACE = "number.ten_shift"
FORM = "number.standard_form"
CALCULATE = "number.standard_calculation"
APPLY = "number.standard_application"

# Which skill owns each form code used below.
SKILLS = {
    PLACE: "write_big copy_big compare_tiny count_zeros shift_up shift_down "
           "shift_missing digit_value digit_times shift_rule power_value "
           "power_pattern power_shift power_missing power_error",
    FORM: "large small ordinary_large ordinary_small internal_zeros negative "
          "normalise missing_power missing_coefficient order mistake "
          "is_standard same_product value_and_form compare compare_claim "
          "times_as_large display round round_finished",
    CALCULATE: "multiply divide renormalise add subtract square mixed "
               "calculator group collect match_powers check_working "
               "early_rounding missing_index",
    APPLY: "population distance units equation estimate light travel_time "
           "count_fit scale_model density_compare density_total area volume "
           "bound interval bound_perimeter bound_area bound_claim "
           "bound_ratio percentage rate claim root_length",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

IN_FORM = "Give each answer in standard form."
WRITE = "Write each number in standard form."
ORDINARY = "Write each answer as an ordinary number."
COMPARE = "Write <, > or = in each box to make a correct statement."

# (title, form codes, instruction printed under the stage title)
AUTHORED = (
    # A. Why standard form exists
    ("Very large and very small numbers",
     "write_big copy_big compare_tiny count_zeros",
     "Science is full of numbers like these. Read each one carefully."),

    # B. Place value and shifting
    ("Shifting up", "shift_up shift_up shift_up shift_up",
     "Work out each multiplication. Every digit moves the same number of "
     "places to the left."),
    ("Shifting down", "shift_down shift_down shift_down shift_down",
     "Work out each division. Each row is one tenth of the row above."),
    ("Starting with a decimal", "shift_up shift_up shift_down shift_down",
     "Work out each answer."),
    ("How far have we shifted?",
     "shift_missing shift_missing shift_missing shift_missing",
     "Complete each calculation."),
    ("Understanding place value",
     "digit_value digit_times shift_rule shift_rule",
     "Think about what each digit is worth."),

    # C. Describing shifts using powers
    ("Powers of ten", "power_value power_value power_value power_value",
     "Write each power as an ordinary number."),
    ("Continuing the pattern",
     "power_pattern power_pattern power_pattern power_pattern",
     "Each row is one tenth of the row above. Complete the missing values."),
    ("Applying a shift", "power_shift power_shift power_shift power_shift",
     ORDINARY),
    ("Finding and checking the shift",
     "power_missing power_missing power_error power_error",
     "Complete each statement, then check each student’s work."),

    # D. Large numbers
    ("What counts as standard form?",
     "is_standard is_standard is_standard is_standard",
     "Standard form is a × 10ⁿ. The coefficient a is at least 1 but less than "
     "10, and the exponent n is an integer. Is each number written in "
     "standard form? Give a reason."),
    ("Counting the digits", "large large large large",
     WRITE + " Count the digits, then subtract one."),
    ("More than one significant digit", "large large large large", WRITE),
    ("Zeros inside a number",
     "internal_zeros internal_zeros internal_zeros internal_zeros", WRITE),
    ("The decimal point is already there", "large large large large",
     WRITE + " Count the digits before the decimal point."),

    # E. Small numbers
    ("Shifting below one",
     "ordinary_small ordinary_small ordinary_small ordinary_small", ORDINARY),
    ("Counting leading zeros", "small small small small",
     WRITE + " Count the zeros before the first non-zero digit, including "
     "the one before the decimal point."),
    ("Keeping the significant digits", "small small small small", WRITE),
    ("Leading zeros and internal zeros",
     "internal_zeros internal_zeros internal_zeros internal_zeros", WRITE),
    ("Writing small numbers in full",
     "ordinary_small ordinary_small ordinary_small ordinary_small", ORDINARY),

    # F. Mixed conversion
    ("Check the working", "mistake mistake mistake mistake",
     "Is each statement correct? Explain, and correct any mistakes."),
    ("Negative quantities", "negative negative negative negative",
     "A negative number and a negative exponent mean different things."),
    ("Standard form: practice 1", "large small ordinary_large ordinary_small",
     "Answer each question."),

    # G. Equivalent representations
    ("Does the value change?",
     "same_product same_product same_product same_product",
     "Work out each product. What do you notice about your answers?"),
    ("Keeping the same value",
     "missing_power missing_power missing_power missing_power",
     "Find each missing exponent."),
    ("Finding the missing coefficient",
     "missing_coefficient missing_coefficient missing_coefficient "
     "missing_coefficient", "Complete each statement."),
    ("Working across zero",
     "missing_power missing_power missing_power missing_coefficient",
     "Complete each statement."),
    ("Writing the answer in standard form",
     "normalise normalise normalise normalise", WRITE),
    ("Correct value, correct form?",
     "value_and_form value_and_form value_and_form value_and_form",
     "Does each answer have the correct value? Is it written in standard "
     "form? Explain your decisions and give the required answer."),

    # H. Comparing and ordering
    ("Which is greater?", "compare compare compare compare", COMPARE),
    ("Comparing small numbers", "compare compare compare compare", COMPARE),
    ("Putting numbers in order", "order order order order",
     "Read each question to see which order it wants."),
    ("How many times as large?",
     "times_as_large times_as_large times_as_large times_as_large",
     "How many times as large is the first number as the second?"),
    ("Checking comparisons",
     "compare_claim compare_claim compare_claim compare_claim",
     "Explain each answer."),

    # I. Arithmetic through ordinary numbers
    ("Adding", "add add add add",
     "Write the numbers in ordinary form first. Work out each answer and give "
     "it in standard form."),
    ("Subtracting", "subtract subtract subtract subtract",
     "Work out each answer and give it in standard form."),
    ("Small quantities", "add add subtract subtract",
     "Work out each answer and give it in standard form."),
    ("Multiplication and division", "multiply renormalise divide renormalise",
     "Work out each answer and give it in standard form."),
    ("Standard form: practice 2", "add renormalise subtract divide",
     "Work out each answer. Give your answers in standard form."),

    # J. Multiplying and dividing using indices
    ("Grouping the pieces", "group group group group",
     "Rewrite each calculation with the coefficients grouped together and the "
     "powers of ten grouped together. Do not work out the answer."),
    ("Multiplying in standard form", "multiply multiply multiply multiply",
     IN_FORM + " Multiply the coefficients, then multiply the powers of ten."),
    ("When the coefficient is too large",
     "renormalise renormalise renormalise renormalise", IN_FORM),
    ("Multiplying with negative powers", "multiply multiply multiply multiply",
     IN_FORM),
    ("Combining the steps",
     "renormalise renormalise renormalise renormalise", IN_FORM),
    ("How far does light travel?", "light light light calculator",
     "Distance = speed × time. Light travels approximately 3 × 10⁸ metres per "
     "second in a vacuum."),
    ("Dividing in standard form", "divide divide divide divide", IN_FORM),
    ("When the coefficient is too small",
     "renormalise renormalise renormalise renormalise", IN_FORM),
    ("Subtracting negative exponents", "divide divide divide divide", IN_FORM),
    ("Division practice", "divide renormalise renormalise renormalise",
     IN_FORM),
    ("Checking calculations",
     "check_working check_working check_working check_working",
     "The answers are required in standard form. Find the first step that is "
     "wrong or unfinished, if there is one. Give a correct final answer."),

    # K. Adding and subtracting using common powers
    ("What can we collect?", "collect collect collect collect",
     "Work out each expression."),
    ("Two ways to match the powers",
     "match_powers match_powers match_powers match_powers",
     "You can add as soon as both numbers use the same power of ten."),
    ("Different positive powers", "add add add add", IN_FORM),
    ("Different negative powers", "add add add add", IN_FORM),
    ("Subtracting with different powers",
     "subtract subtract subtract subtract", IN_FORM),
    ("Standard form: practice 3", "add multiply renormalise subtract",
     "Work out each answer. Give your answers in standard form."),

    # L. Calculators and rounding
    ("Reading displays", "display display display display",
     "On a calculator display, E means × 10 to the power of the integer that "
     "follows."),
    ("Rounding the coefficient", "round round round round",
     "Give each number in standard form to three significant figures."),
    ("Crossing a power of ten", "round round round round_finished",
     "Round each number to two significant figures. Give your answers in "
     "standard form."),
    ("Calculator calculations",
     "calculator calculator calculator early_rounding",
     "You may use a calculator. Give answers in standard form to three "
     "significant figures."),

    # M. Standard form in context
    ("One light signal", "travel_time travel_time distance claim",
     "Light and radio signals travel through space at approximately "
     "3 × 10⁵ km/s."),
    ("Under the microscope", "units units count_fit scale_model",
     "1 micrometre (µm) = 10⁻⁶ m."),
    ("A model solar system",
     "scale_model scale_model scale_model scale_model",
     "Two planets move in circles round the same star. A scale model uses "
     "1 cm for every 5 × 10⁶ km."),
    ("Population density",
     "population population density_compare density_total",
     "Population density is the population divided by the area."),
    ("Area and volume", "area area volume count_fit",
     "Give answers in standard form, with units."),
    ("Estimating scale", "estimate estimate estimate claim",
     "Estimate by first rounding each measurement to one significant figure."),

    # N. Independent practice
    ("Standard form: practice 4", "small ordinary_large order missing_power",
     "Do not use a calculator."),
    ("Standard form: practice 5", "renormalise renormalise add subtract",
     "Do not use a calculator. " + IN_FORM),
    ("Standard form: practice 6", "calculator calculator calculator calculator",
     "You may use a calculator. Give answers in standard form to three "
     "significant figures."),
    ("Standard form: practice 7", "rate count_fit percentage area",
     "Answer each question. Include units where they are needed."),
    ("Standard form: practice 8", "large compare_claim mixed claim",
     "Answer each question. Show your reasoning."),

    # O. Higher connections
    ("Missing powers",
     "missing_index missing_index missing_index missing_index",
     "Find the integer n."),
    ("Connected calculations", "equation mixed root_length root_length",
     "Work out each value. Give your answers in standard form."),
    ("Precision in a measurement", "bound bound bound interval",
     "Each length is in metres and has been rounded to two significant "
     "figures. Give your answers in standard form."),
    ("Bounds in context",
     "bound_perimeter bound_area bound_claim bound_ratio",
     "You may use a calculator. Both sides of the rectangle have been rounded "
     "to two significant figures."),
    ("Standard form: practice 9", "missing_index mixed bound_claim rate",
     "You may use a calculator. Show your working."),
)


# ---- The stages a student meets --------------------------------------

def kept():
    """{stage of v1: stage now}"""
    left = [n for n in range(1, len(AUTHORED) + 1) if n not in REPEATS]
    return {old: new for new, old in enumerate(left, 1)}


def renamed():
    """The kept stages, with practice numbered from 1 again."""
    count = 0
    for old in kept():
        title, codes, words = AUTHORED[old - 1]
        if title.startswith("Standard form: practice"):
            count += 1
            title = "Standard form: practice %d" % count
        yield title, codes, words


STAGES = tuple(renamed())


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position, stages=STAGES):
    if type(stage) is not int or not 1 <= stage <= len(stages):
        raise ValueError("Invalid Standard form stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Standard form position")
    return form_id(stages[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]

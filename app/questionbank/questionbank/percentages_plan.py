"""Percentages: teaching plan (v1, all 36 stages).

Role: plan · Part of: questionbank/percentages · Pure

Built to docs/PERCENTAGES.txt. One question runs through it: what represents
100% here? A visible whole comes first, then shares of an amount, multipliers,
change, working backwards and repeated change. Stages 30 to 33 and 36 are
independent practice.
"""

TOPIC = "Percentages"
KEY = "percentages.full"
VERSION = 1

BLOCKS = (
    ("A", "Out of a hundred", 1, 5),
    ("B", "Percentages of amounts", 6, 12),
    ("C", "Changing an amount", 13, 18),
    ("D", "Finding a percentage", 19, 22),
    ("E", "Finding the whole", 23, 26),
    ("F", "Repeated change", 27, 29),
    ("G", "Independent practice", 30, 33),
    ("H", "Higher connections", 34, 36),
)

LINK = "number.percentage_link"
AMOUNT = "number.percent_amount"       # already in the Number catalogue
COMPARE = "number.percent_compare"     # already in the Number catalogue
CHANGE = "number.percentage_change"
REPEAT = "number.percentage_repeated"

# Which skill owns each form code used below.
SKILLS = {
    LINK: "read_grid read_strip from_fraction from_decimal to_decimal "
          "to_fraction beyond_whole operator",
    AMOUNT: "ten one familiar build decimal fractional above_hundred "
            "below_one reverse_part reverse_remaining",
    COMPARE: "claim discount weighted",
    CHANGE: "change_amount new_amount new_percentage multiplier "
            "read_multiplier apply_change change_claim as_percentage "
            "percent_change compare_gain compare_rate before_change "
            "divide_back up_and_down restore",
    REPEAT: "simple_interest simple_balance simple_time compound_balance "
            "compound_year repeated_change overall_change repeated_back "
            "find_rate first_year area_change",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

FIND = "Find each amount."
BY_HAND = "Do not use a calculator."
CALCULATOR = "You may use a calculator."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Out of a hundred
    ("Out of a hundred", "read_grid read_grid read_grid read_grid",
     "Per cent means out of 100. Each grid has 100 squares."),
    ("Same share, different whole",
     "read_strip read_strip read_strip read_strip",
     "Each strip is one whole, 100%, cut into equal parts."),
    ("Fractions and percentages",
     "from_fraction from_fraction from_fraction from_fraction",
     "Write each fraction as a percentage."),
    ("Decimals and percentages",
     "from_decimal from_decimal to_decimal to_decimal",
     "Change each number to the form it asks for."),
    ("Beyond one whole",
     "from_decimal from_decimal to_fraction beyond_whole",
     "100% is one whole. More than 100% is more than one whole."),

    # B. Percentages of amounts
    ("Find a useful share", "familiar familiar familiar familiar",
     FIND + " " + BY_HAND),
    ("Ten and one", "ten one ten one",
     FIND + " Divide by 10 for 10% and by 100 for 1%."),
    ("Build a percentage", "build build build build", FIND + " " + BY_HAND),
    ("Choose the pieces", "build build build build",
     FIND + " Choose percentages that are easy to find, then add or "
     "subtract them."),
    ("Smaller shares", "one below_one fractional below_one",
     FIND + " " + BY_HAND),
    ("From a share to a calculation", "operator operator operator operator",
     "Write the calculation using a decimal multiplier. Do not work out the "
     "answer."),
    ("Percentages with a calculator",
     "decimal fractional above_hundred below_one", FIND + " " + CALCULATOR),

    # C. Changing an amount
    ("Which amount was asked for?",
     "change_amount new_amount change_amount new_amount",
     "Read what each question asks for: the change, or the new price?"),
    ("What remains?",
     "new_percentage new_percentage new_percentage new_percentage",
     "The original is 100%. What percentage of the original is the new "
     "amount?"),
    ("One multiplier", "multiplier multiplier multiplier multiplier",
     "Write the single multiplier for each change."),
    ("Read the multiplier",
     "read_multiplier read_multiplier read_multiplier read_multiplier",
     "An amount is multiplied by each number. What is the percentage change? "
     "Say whether it is an increase or a decrease."),
    ("Apply a change", "apply_change apply_change apply_change apply_change",
     CALCULATOR),
    ("Check the reasoning",
     "change_claim change_claim change_claim change_claim",
     "Is each statement correct? Explain."),

    # D. Finding a percentage
    ("One quantity as a percentage",
     "as_percentage as_percentage as_percentage as_percentage",
     "Write the first quantity as a percentage of the second."),
    ("Which is the base?",
     "as_percentage as_percentage as_percentage as_percentage",
     "“As a percentage of” tells you which amount is 100%."),
    ("Percentage change",
     "percent_change percent_change percent_change percent_change",
     "Find each percentage change. Say whether it is an increase or a "
     "decrease."),
    ("Comparing changes",
     "compare_gain percent_change percent_change compare_rate",
     "Two clubs both grow. More people is not always faster growth."),

    # E. Finding the whole
    ("Recover the whole", "reverse_part reverse_part reverse_part reverse_part",
     "Find 100% in each question."),
    ("Before the change",
     "before_change before_change before_change before_change",
     "Find the original amount. The original is always 100%."),
    ("Reverse multipliers", "divide_back divide_back divide_back divide_back",
     "Find the original price. " + CALCULATOR),
    ("Can we undo it?", "up_and_down up_and_down restore restore",
     "Ask what represents 100% each time."),

    # F. Repeated change
    ("Simple interest",
     "simple_interest simple_interest simple_balance simple_time",
     "Simple interest is the same every year. It is always a percentage of "
     "the amount invested. Nothing is paid in or taken out."),
    ("Compound interest",
     "compound_balance compound_year compound_balance compound_balance",
     "Compound interest is added every year, so the next year starts from a "
     "larger amount. " + CALCULATOR),
    ("Repeated changes",
     "repeated_change repeated_change repeated_change repeated_change",
     CALCULATOR + " Give money to the nearest penny."),

    # G. Independent practice
    ("Percentages: practice 1",
     "build apply_change as_percentage before_change", BY_HAND),
    ("Percentages: practice 2",
     "below_one percent_change divide_back compound_balance",
     CALCULATOR + " Give money to the nearest penny."),
    ("Percentages: practice 3",
     "claim discount reverse_remaining change_claim", "Show your reasoning."),
    ("Percentages: practice 4",
     "apply_change reverse_remaining percent_change repeated_change",
     CALCULATOR),

    # H. Higher connections
    ("Combined multipliers",
     "overall_change overall_change overall_change overall_change",
     "An amount changes twice. Find the overall percentage change."),
    ("Working backwards", "repeated_back repeated_back find_rate find_rate",
     CALCULATOR),
    ("Percentages: practice 5",
     "repeated_back first_year area_change weighted",
     CALCULATOR + " Show your working."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Percentages stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Percentages position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]

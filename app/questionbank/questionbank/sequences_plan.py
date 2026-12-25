"""Sequences: teaching plan (v1, all 32 stages).

Role: plan · Part of: questionbank/sequences · Pure

Built to docs/SEQUENCES.txt. Growing pictures come first, then term-to-term
rules, then the position of a term and the nth term. Differences, quadratic
rules and constant ratios follow after Foundation. Positions begin at 1.
Stages 22 to 24, 31 and 32 are independent practice.
"""

TOPIC = "Sequences"
KEY = "sequences.full"
VERSION = 1

BLOCKS = (
    ("A", "Growing patterns and simple rules", 1, 6),
    ("B", "Different kinds of rule", 7, 10),
    ("C", "Position and term", 11, 15),
    ("D", "The nth term", 16, 21),
    ("E", "Independent practice", 22, 24),
    ("F", "Quadratic sequences", 25, 29),
    ("G", "Constant ratios and Higher practice", 30, 32),
)

PATTERN = "sequence.pattern"
TERMS = "sequence.terms"
POSITION = "sequence.position"
LINEAR = "sequence.linear"
QUADRATIC = "sequence.quadratic"
GEOMETRIC = "sequence.geometric"

# Which skill owns each form code used below.
SKILLS = {
    PATTERN: "count_pieces draw_next pattern_step later_picture fixed_part "
             "why_growth pattern_part pattern_rule",
    TERMS: "next_terms missing_terms find_rule special add_two add_two_back "
           "add_two_later multiply continue_claim",
    POSITION: "term_at position_of position_or_term first_terms substitute "
              "why_offset",
    LINEAR: "difference multiples offset nth_term nth_falling nth_fraction "
            "is_term step_between first_term rule_from_two rule_claim "
            "row_size row_position row_possible terms_match",
    QUADRATIC: "first_differences second_differences next_difference "
               "next_term square_rule square_coefficient remove_square "
               "quadratic_rule quadratic_half quadratic_member "
               "quadratic_later equal_terms area_possible",
    GEOMETRIC: "jump_count geometric_term geometric_rule",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

ARITHMETIC = "Find the nth term of each arithmetic sequence."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Growing patterns and simple rules
    ("What changes?", "count_pieces count_pieces draw_next pattern_step",
     "The pattern grows by one identical column each time."),
    ("What stays?", "count_pieces pattern_step later_picture fixed_part",
     "The columns are the same as before. Look for the part that is new."),
    ("Another pattern", "count_pieces count_pieces later_picture why_growth",
     "Each side of a square is one matchstick. Squares next to each other "
     "share a side."),
    ("From pictures to numbers",
     "next_terms next_terms next_terms next_terms",
     "Write a possible next two terms, and say what the rule is."),
    ("Through zero", "next_terms next_terms next_terms next_terms",
     "Each sequence is arithmetic: it changes by the same amount every time. "
     "Write the next two terms."),
    ("Gaps", "missing_terms missing_terms missing_terms missing_terms",
     "Each sequence is arithmetic. Find every missing term."),

    # B. Different kinds of rule
    ("What is the rule?", "find_rule find_rule find_rule find_rule",
     "Write a simple rule that fits, and use it to find one more term."),
    ("Special lists", "special special special special",
     "Name each kind of number, and write the next two."),
    ("Two previous terms", "add_two add_two add_two_back add_two_back",
     "After the first two terms, add the previous two terms to get the next. "
     "Find every missing term."),
    ("Repeated multiplication", "multiply multiply multiply multiply",
     "Use the rule to find the next two terms."),

    # C. Position and term
    ("Position or value?", "term_at position_of position_or_term term_at",
     "Start counting at position 1. The sequence keeps adding the same "
     "amount, and never ends."),
    ("Two kinds of instruction",
     "first_terms substitute substitute why_offset",
     "One rule goes from term to term. The other goes from the position "
     "straight to the term."),
    ("Using a rule", "first_terms first_terms first_terms first_terms",
     "Each rule is an nth term. Write the first four terms, starting at "
     "n = 1."),
    ("What does the extra piece do?",
     "pattern_part pattern_part pattern_rule pattern_rule",
     "Picture 1 has one column, picture 2 has two columns, and so on."),
    ("Compare with multiples", "difference multiples offset nth_term",
     "The sequence goes up by the same amount every time."),

    # D. The nth term
    ("Finding the nth term", "nth_term nth_term nth_term nth_term",
     ARITHMETIC),
    ("Falling sequences", "nth_falling nth_falling nth_falling nth_falling",
     ARITHMETIC),
    ("Other step sizes",
     "nth_fraction nth_fraction nth_fraction nth_fraction", ARITHMETIC),
    ("Is it a term?", "is_term is_term is_term is_term",
     "The first term is at n = 1. Find the value of n that each number "
     "would need."),
    ("Recovering a rule",
     "step_between step_between first_term rule_from_two",
     "Each sequence is arithmetic."),
    ("Test a claim", "rule_claim rule_claim continue_claim continue_claim",
     "Explain each answer."),

    # E. Independent practice
    ("Sequences: practice 1", "multiply substitute nth_falling is_term",
     "Answer each question."),
    ("Sequences: practice 2",
     "later_picture row_size row_position row_possible",
     "Show your working."),
    ("Sequences: practice 3", "multiply first_term is_term terms_match",
     "Show your working."),

    # F. Quadratic sequences
    ("First and second differences",
     "first_differences second_differences next_difference next_term",
     "This is a quadratic sequence. Its differences change, but the "
     "differences between them stay the same."),
    ("Recognising squares", "square_rule square_rule square_rule square_rule",
     "Find the nth term of each quadratic sequence. Compare it with the "
     "square numbers."),
    ("Removing the square part",
     "second_differences square_coefficient remove_square quadratic_rule",
     "This is a quadratic sequence."),
    ("Quadratic sequences",
     "quadratic_rule quadratic_rule quadratic_rule quadratic_rule",
     "Find the nth term of each quadratic sequence."),
    ("Fractional coefficients",
     "quadratic_half quadratic_half quadratic_half quadratic_half",
     "Find the nth term of each quadratic sequence."),

    # G. Constant ratios and Higher practice
    ("A constant ratio",
     "jump_count geometric_term geometric_rule geometric_rule",
     "Give exact answers."),
    ("Sequences: practice 4",
     "quadratic_rule quadratic_member geometric_term add_two_later",
     "Show your working."),
    ("Sequences: practice 5",
     "equal_terms quadratic_member quadratic_later area_possible",
     "Show your reasoning."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Sequences stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Sequences position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]

"""Curriculum forms for the Sequences ladder.

Role: settings · Part of: questionbank/sequences · Pure

GCSE A23 (term-to-term and position-to-term rules), A24 (special sequences)
and A25 (nth terms). Quadratic nth terms are Higher in A25. Finding
differences and geometric terms is shared content, taught here after the
Foundation route. Grades are teaching estimates.
"""

from .catalogue import (
    APPLIED, BOTH, HIGHER, PROBLEM, REASONING, TECHNIQUE)
from .sequences_plan import (
    GEOMETRIC, LINEAR, PATTERN, POSITION, QUADRATIC, TERMS, TOPIC)


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (PATTERN, "count_pieces", "Count the pieces in a pattern", "A23", (1, 1),
     1, TECHNIQUE),
    (PATTERN, "draw_next", "Draw the next picture in a pattern", "A23",
     (1, 1), 2, TECHNIQUE),
    (PATTERN, "pattern_step", "Find how a pattern grows", "A23", (1, 1), 1,
     TECHNIQUE),
    (PATTERN, "later_picture", "Count the pieces in a later picture", "A23",
     (2, 4), 2, APPLIED),
    (PATTERN, "fixed_part", "Name the part of a pattern that stays the same",
     "A23", (1, 2), 1, REASONING),
    (PATTERN, "why_growth", "Explain how a pattern grows", "A23", (2, 3), 1,
     REASONING),
    (PATTERN, "pattern_part", "Count part of a distant picture", "A23",
     (2, 4), 1, TECHNIQUE),
    (PATTERN, "pattern_rule", "Write a rule for any picture", "A25", (3, 4),
     2, APPLIED),

    (TERMS, "next_terms", "Continue an arithmetic sequence", "A23", (1, 2), 2,
     TECHNIQUE),
    (TERMS, "missing_terms", "Find missing terms of an arithmetic sequence",
     "A23", (2, 3), 2, TECHNIQUE),
    (TERMS, "find_rule", "Describe and use a term-to-term rule", "A23",
     (2, 3), 2, REASONING),
    (TERMS, "special", "Recognise a special sequence", "A24", (2, 4), 2,
     TECHNIQUE),
    (TERMS, "add_two", "Continue a Fibonacci-type sequence", "A24", (2, 4), 2,
     TECHNIQUE),
    (TERMS, "add_two_back", "Find an earlier Fibonacci-type term", "A24",
     (3, 4), 2, PROBLEM),
    (TERMS, "add_two_later", "Find a later Fibonacci-type term", "A24",
     (3, 4), 2, TECHNIQUE),
    (TERMS, "multiply", "Continue a geometric sequence", "A24", (3, 4), 2,
     TECHNIQUE),
    (TERMS, "continue_claim", "Decide whether a list can continue in one way",
     ("A23", "A24"), (3, 5), 2, REASONING),

    (POSITION, "term_at", "Find the term at a position", "A23", (2, 3), 1,
     TECHNIQUE),
    (POSITION, "position_of", "Find the position of a term", "A23", (2, 3), 1,
     TECHNIQUE),
    (POSITION, "position_or_term", "Tell a position from a term", "A23",
     (2, 4), 1, REASONING),
    (POSITION, "first_terms", "Write the first terms from a rule", "A23",
     (2, 4), 2, TECHNIQUE),
    (POSITION, "substitute", "Use an nth term at one position", "A23", (2, 4),
     1, TECHNIQUE),
    (POSITION, "why_offset", "Explain a mistake in an nth term", "A25",
     (4, 5), 1, REASONING),

    (LINEAR, "difference", "Find a common difference", "A24", (2, 3), 1,
     TECHNIQUE),
    (LINEAR, "multiples", "List the multiples that match a sequence", "A25",
     (2, 3), 1, TECHNIQUE),
    (LINEAR, "offset", "Compare a sequence with multiples", "A25", (3, 4), 1,
     TECHNIQUE),
    (LINEAR, "nth_term", "Find the nth term of a rising sequence", "A25",
     (4, 5), 2, TECHNIQUE),
    (LINEAR, "nth_falling", "Find the nth term of a falling sequence", "A25",
     (4, 5), 2, TECHNIQUE),
    (LINEAR, "nth_fraction", "Find an nth term with a fractional step", "A25",
     (5, 5), 2, TECHNIQUE),
    (LINEAR, "is_term", "Decide whether a number is a term", ("A25", "A17"),
     (4, 5), 2, REASONING),
    (LINEAR, "step_between", "Find the step between two terms", "A24", (3, 4),
     2, TECHNIQUE),
    (LINEAR, "first_term", "Work back to the first term", "A24", (3, 4), 2,
     TECHNIQUE),
    (LINEAR, "rule_from_two", "Find an nth term from two terms", "A25",
     (5, 5), 3, PROBLEM),
    (LINEAR, "rule_claim", "Test a claimed nth term", "A25", (4, 5), 2,
     REASONING),
    (LINEAR, "row_size", "Find a later term in context", "A23", (3, 5), 2,
     APPLIED),
    (LINEAR, "row_position", "Find a position in context", "A25", (4, 5), 2,
     APPLIED),
    (LINEAR, "row_possible", "Test a value in context", "A25", (4, 5), 2,
     REASONING),
    (LINEAR, "terms_match", "Find where two sequences meet", ("A25", "A17"),
     (5, 5), 4, PROBLEM),

    (QUADRATIC, "first_differences", "Find first differences", "A24", (4, 5),
     1, TECHNIQUE),
    (QUADRATIC, "second_differences", "Find second differences", "A24",
     (5, 6), 1, TECHNIQUE),
    (QUADRATIC, "next_difference", "Continue the differences", "A24", (4, 5),
     1, TECHNIQUE),
    (QUADRATIC, "next_term", "Continue a quadratic sequence", "A24", (4, 5),
     1, TECHNIQUE),
    (GEOMETRIC, "jump_count", "Count the multiplications to a term", "A24",
     (4, 5), 1, TECHNIQUE),
    (GEOMETRIC, "geometric_term", "Find a later geometric term", "A24",
     (4, 5), 2, TECHNIQUE),
)

HIGHER_FORMS = (
    (QUADRATIC, "square_rule", "Find an nth term from the square numbers",
     "A25", (5, 7), 2, TECHNIQUE),
    (QUADRATIC, "square_coefficient",
     "Find the coefficient of n² from second differences", "A25", (6, 7), 1,
     TECHNIQUE),
    (QUADRATIC, "remove_square", "Subtract the square part of a sequence",
     "A25", (6, 7), 1, TECHNIQUE),
    (QUADRATIC, "quadratic_rule", "Find a quadratic nth term", "A25", (7, 8),
     3, TECHNIQUE),
    (QUADRATIC, "quadratic_half",
     "Find a quadratic nth term with a fractional coefficient", "A25", (8, 8),
     3, TECHNIQUE),
    (QUADRATIC, "quadratic_member",
     "Decide whether a number is in a quadratic sequence", ("A25", "A18"),
     (6, 7), 2, REASONING),
    (QUADRATIC, "quadratic_later", "Find a distant quadratic term", "A25",
     (7, 8), 4, PROBLEM),
    (QUADRATIC, "equal_terms", "Find where two sequences are equal",
     ("A25", "A18"), (7, 8), 4, PROBLEM),
    (QUADRATIC, "area_possible", "Test an area in a growing pattern",
     ("A25", "A18"), (6, 7), 3, PROBLEM),
    (GEOMETRIC, "geometric_rule", "Write a geometric nth term", "A24",
     (7, 8), 2, TECHNIQUE),
)


def build(bank):
    skill = bank.skill
    skill(PATTERN, "Describe growing patterns", "Algebra", TOPIC)
    skill(TERMS, "Use term-to-term rules", "Algebra", TOPIC, (PATTERN,))
    skill(POSITION, "Tell the position of a term from its value", "Algebra",
          TOPIC, (TERMS,))
    skill(LINEAR, "Find and use linear nth terms", "Algebra", TOPIC,
          (POSITION,))
    skill(QUADRATIC, "Find and use quadratic nth terms", "Algebra", TOPIC,
          (LINEAR,))
    skill(GEOMETRIC, "Use a constant ratio", "Algebra", TOPIC, (POSITION,))
    for forms, tier in ((FORMS, BOTH), (HIGHER_FORMS, HIGHER)):
        for key_skill, key, title, spec, grade, marks, objective in forms:
            bank.form(key_skill, key, title, spec, grade, marks, tier=tier,
                      ao=objective, model="sequence", state="implemented")
    return bank

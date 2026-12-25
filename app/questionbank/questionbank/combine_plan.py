"""Combined transformations: teaching plan (v1, all 16 stages).

Role: plan · Part of: questionbank/transformations · Pure

Built to docs/TRANSFORM_COMBINE.txt, the fourth of the five ladders in
docs/TRANSFORM_FAMILY.txt, and Higher throughout. First the order of two steps,
then what a pair of mirrors, turns or enlargements amounts to, then undoing.
Stages 15 and 16 are independent practice.
"""

TOPIC = "Combined transformations"
KEY = "transformation.combine"
VERSION = 1

BLOCKS = (
    ("A", "Does the order matter?", 1, 3),
    ("B", "Two reflections", 4, 7),
    ("C", "Turns and enlargements", 8, 9),
    ("D", "Undo, compare and find a missing step", 10, 14),
    ("E", "Practice", 15, 16),
)

ORDER = "geometry.combined_order"
MIRRORS = "geometry.combined_mirrors"
REPEAT = "geometry.combined_repeat"
UNDO = "geometry.combined_undo"
SINGLE = "geometry.combined_single"

# Which skill owns each form code used below.
SKILLS = {
    ORDER: "first_step two_steps order_matters why_same slide_changes "
           "add_vectors",
    MIRRORS: "two_mirrors mirror_pair mirrors_swapped missing_mirror",
    REPEAT: "add_turns multiply_factors",
    UNDO: "undo_first undo_point undo_both rotated_image missing_vector "
          "check_corner still_congruent",
    SINGLE: "combined_area combined_perimeter combined_angles combined_order "
            "one_reflection one_translation draw_two single_transformation",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

SECOND_MIRROR = (
    "A shape is reflected in the first mirror line, then in a second line "
    "parallel to it. Can these two reflections give the translation? Find the "
    "equation of the second line, or explain why there is none.")

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Does the order matter?
    ("Follow the order", "first_step two_steps two_steps order_matters",
     "Do the steps in the order they are written. Use the new point for the "
     "second step."),
    ("When the order is harmless",
     "two_steps two_steps why_same slide_changes",
     "Do the steps in the order they are written."),
    ("Two translations", "add_vectors add_vectors add_vectors add_vectors",
     "Write one column vector that does the same as both translations."),

    # B. Two reflections
    ("Parallel mirrors",
     "two_mirrors two_mirrors mirror_pair mirrors_swapped",
     "Reflect in the first line. Then reflect the image in the second line."),
    ("Different gaps", "mirror_pair mirror_pair mirror_pair mirror_pair",
     "Try a point of your own on each grid. Then describe what happens to "
     "every point."),
    ("Mirrors that meet",
     "two_mirrors two_mirrors mirror_pair mirrors_swapped",
     "Reflect in the first line. Then reflect the image in the second line."),
    ("A diagonal mirror",
     "two_mirrors two_mirrors mirror_pair mirrors_swapped",
     "Reflect in the first line. Then reflect the image in the second line."),

    # C. Turns and enlargements
    ("Turns about one centre", "add_turns add_turns add_turns add_turns",
     "Both turns have the same centre, so you can add or subtract the "
     "angles."),
    ("Resizing twice",
     "multiply_factors multiply_factors multiply_factors multiply_factors",
     "Both enlargements have the same centre."),

    # D. Undo, compare and find a missing step
    ("Finding the starting point", "two_steps undo_first undo_point undo_both",
     "P and Q are corners of the shape. The grid shows P at the start and Q″, "
     "where Q finishes."),
    ("What is kept?",
     "combined_area combined_perimeter combined_angles combined_order",
     "Think about each step on its own."),
    ("Will one move be enough?",
     "two_steps two_steps one_reflection one_translation",
     "Every point is reflected and then translated."),
    ("The hidden translation",
     "rotated_image missing_vector check_corner still_congruent",
     "Triangle ABC is rotated about (0, 0) and then translated. A finishes at "
     "P, B at Q and C at R."),
    ("Find a missing mirror",
     "missing_mirror missing_mirror missing_mirror missing_mirror",
     SECOND_MIRROR),

    # E. Practice
    ("Combined transformations: practice 1",
     "draw_two draw_two draw_two draw_two",
     "Write down the coordinates of each final triangle."),
    ("Combined transformations: practice 2",
     "single_transformation single_transformation single_transformation "
     "single_transformation",
     "Use the grid to try a shape of your own."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]

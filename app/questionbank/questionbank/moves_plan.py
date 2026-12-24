"""Translations and reflections: teaching plan (v1, all 24 stages).

Role: plan · Part of: questionbank/transformations · Pure

Built to docs/TRANSFORM_MOVES.txt, the first of the five ladders in
docs/TRANSFORM_FAMILY.txt. A journey comes before the column vector, and a
fold before the mirror line. Inverse questions follow each construction.
Stages 23 and 24 are independent practice.
"""

TOPIC = "Translations and reflections"
KEY = "transformation.moves"
VERSION = 1

BLOCKS = (
    ("A", "Journeys on a grid", 1, 5),
    ("B", "Translate a shape", 6, 10),
    ("C", "Fold and reflect", 11, 15),
    ("D", "Diagonal mirrors", 16, 18),
    ("E", "Find the mirror", 19, 21),
    ("F", "What stays the same, and practice", 22, 24),
)

JOURNEY = "geometry.grid_journey"
TRANSLATE = "geometry.translation"
REFLECT = "geometry.reflection"
DESCRIBE = "geometry.moves_describe"

# Which skill owns each form code used below.
SKILLS = {
    JOURNEY: "read_point read_height read_gap walk move_point find_move "
             "vector_words vector_draw vector_apply vector_back write_vector "
             "vector_between",
    TRANSLATE: "translate_corner translate_why translate_shape corner_vector "
               "translation_test translation_repair name_translation "
               "undo_vector original_corner original_shape original_check",
    REFLECT: "reflect_point on_mirror wrong_mirror reflect_shape fixed_corner "
             "swap_coordinates order_reversed find_mirror mirror_midpoint "
             "mirror_test mirror_only length_test",
    DESCRIBE: "same_perimeter same_area which_reverses one_translation "
              "describe",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

DRAW = "Draw each image on its own grid and write down its coordinates."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Journeys on a grid
    ("Read the grid", "read_point read_height read_gap walk",
     "Use the points A, B and C."),
    ("A journey has a direction", "move_point move_point move_point find_move",
     "Start at P every time. Mark where each journey ends."),
    ("Two numbers for one move",
     "vector_words vector_draw vector_apply vector_back",
     "The top number is the move across. The bottom number is the move up. "
     "A negative number means left or down."),
    ("Zero matters", "write_vector write_vector write_vector vector_between",
     "Write a column vector for each move."),
    ("Crossing an axis",
     "vector_between vector_between vector_between vector_back",
     "Count the squares, not the numbers on the axes."),

    # B. Translate a shape
    ("One arrow for each corner",
     "translate_corner translate_corner translate_corner translate_why",
     "In a translation every corner makes the same move. The image of A is "
     "called A′."),
    ("Slide the whole shape",
     "translate_shape translate_shape translate_shape translate_shape", DRAW),
    ("Does every corner agree?",
     "corner_vector corner_vector translation_test translation_repair",
     "A moves to A′, B moves to B′ and C moves to C′."),
    ("Name the slide",
     "name_translation name_translation name_translation name_translation",
     "A full description needs the word translation and a column vector."),
    ("Recover the original",
     "undo_vector original_corner original_shape original_check",
     "Triangle A′B′C′ is the image of triangle ABC after a translation."),

    # C. Fold and reflect
    ("Fold the paper",
     "reflect_point reflect_point reflect_point on_mirror",
     "The paper is folded along the dashed line. Mark where each point lands."),
    ("The same distance on each side",
     "reflect_point reflect_point reflect_point wrong_mirror",
     "Move straight across the mirror line, at right angles to it."),
    ("Which axis?",
     "reflect_point reflect_point reflect_point reflect_point",
     "The mirror line is one of the axes. Read which one each time."),
    ("A mirror away from zero",
     "reflect_point reflect_point reflect_point reflect_point",
     "Draw each mirror line first."),
    ("A shape across a mirror",
     "reflect_shape reflect_shape reflect_shape fixed_corner",
     "Reflect one corner at a time. Then join the corners."),

    # D. Diagonal mirrors
    ("A diagonal fold",
     "reflect_point reflect_point reflect_point swap_coordinates",
     "The mirror line is y = x."),
    ("The other diagonal",
     "reflect_point reflect_point reflect_point reflect_point",
     "The mirror line is y = −x."),
    ("Diagonal images",
     "reflect_shape reflect_shape reflect_shape order_reversed",
     "Draw the mirror line yourself."),

    # E. Find the mirror
    ("Where was the mirror?",
     "find_mirror find_mirror find_mirror find_mirror",
     "Each point P was reflected to P′. Draw the mirror line and write its "
     "equation."),
    ("Halfway, at right angles",
     "mirror_midpoint mirror_midpoint find_mirror on_mirror",
     "One reflection takes A to A′ and B to B′."),
    ("Can one mirror work?",
     "find_mirror mirror_test mirror_only length_test",
     "Someone says that triangle A′B′C′ is a reflection of triangle ABC."),

    # F. What stays the same, and practice
    ("What stays the same?",
     "same_perimeter same_area which_reverses one_translation",
     "Think about one translation and one reflection."),
    ("Moves: practice 1",
     "translate_shape reflect_shape reflect_shape original_shape",
     "Write down the coordinates of each triangle you draw."),
    ("Moves: practice 2", "describe describe describe describe",
     "Describe fully the single transformation that maps triangle P onto "
     "triangle Q."),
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

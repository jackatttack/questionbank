"""Enlargements: teaching plan (v1, all 28 stages).

Role: plan · Part of: questionbank/transformations · Pure

Built to docs/TRANSFORM_SCALE.txt, the third of the five ladders in
docs/TRANSFORM_FAMILY.txt. One method does everything: find the vector from
the centre, multiply it, and start again from the same centre. Fractions come
before negative scale factors. Stages 1 to 18 are Foundation and end with two
practice stages. Stages 19 to 28 are Higher and end with two more.
"""

TOPIC = "Enlargements"
KEY = "transformation.scale"
VERSION = 1

BLOCKS = (
    ("A", "Multiply a vector from the centre", 1, 3),
    ("B", "Enlarge a shape", 4, 6),
    ("C", "Fractional scale factors", 7, 9),
    ("D", "Find the scale factor and the centre", 10, 12),
    ("E", "Lengths, areas and working backwards", 13, 16),
    ("F", "Foundation practice", 17, 18),
    ("G", "Negative scale factors", 19, 24),
    ("H", "Find the sign, and practice", 25, 28),
)

VECTOR = "geometry.scaled_vector"
ENLARGE = "geometry.enlargement"
READ = "geometry.enlargement_centre"
LENGTH = "geometry.enlargement_lengths"
NEGATIVE = "geometry.negative_enlargement"
DESCRIBE = "geometry.enlargement_describe"

# Which skill owns each form code used below.
SKILLS = {
    VECTOR: "walk_from_centre vector_from_centre vector_times land_times "
            "step_length",
    ENLARGE: "enlarge_point wrong_centre side_after centre_corner "
             "centre_stays other_corners angle_after wrong_start "
             "segment_midpoint between_lines enlarge_shape base_after "
             "centre_inside parallel_sides point_before",
    READ: "read_factor ray_line rays_meet pair_factor centre_beyond "
          "undo_factor",
    LENGTH: "length_factor length_after length_before lengths_only sides_after "
            "perimeter_after area_after why_area",
    NEGATIVE: "reverse_vector negative_point centre_midpoint negative_shape "
              "half_turn why_half_turn no_reflection negative_length "
              "perimeter_times area_times minus_means undo_negative "
              "centre_between other_name negative_before",
    DESCRIBE: "describe_enlargement describe_half_turn describe_signed",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

METHOD = ("Find the vector from O to the point. Multiply it by the scale "
          "factor. Then start again from O.")

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Multiply a vector from the centre
    ("The centre is the start",
     "walk_from_centre vector_from_centre vector_times enlarge_point",
     "O is the centre of enlargement."),
    ("Same vector, different multiplier",
     "enlarge_point enlarge_point enlarge_point wrong_centre", METHOD),
    ("Count the copies", "land_times land_times land_times step_length",
     "Start at O each time. Mark every point where you land."),

    # B. Enlarge a shape
    ("Three arrows", "enlarge_point enlarge_point enlarge_point side_after",
     "Enlarge one corner at a time, always starting from O."),
    ("Centre at a corner",
     "centre_corner centre_stays other_corners angle_after",
     "The centre of enlargement is a corner of the triangle."),
    ("The wrong starting point",
     "vector_from_centre vector_times enlarge_point wrong_start",
     "The new vector always starts at the centre."),

    # C. Fractional scale factors
    ("Half as far",
     "vector_from_centre vector_times enlarge_point segment_midpoint",
     "A scale factor of 1/2 halves the distance from the centre."),
    ("Fractions of the journey",
     "enlarge_point enlarge_point enlarge_point enlarge_point", METHOD),
    ("Between the grid lines",
     "enlarge_point enlarge_point enlarge_point between_lines",
     "Some images are halfway between grid lines."),

    # D. Find the scale factor and the centre
    ("Read a scale factor", "read_factor read_factor read_factor read_factor",
     "O is the centre. If no scale factor works, say why."),
    ("Follow the rays back", "ray_line ray_line rays_meet pair_factor",
     "An enlargement takes A to A′ and B to B′."),
    ("When the image is smaller",
     "centre_beyond rays_meet pair_factor undo_factor",
     "An enlargement takes A to A′ and B to B′."),

    # E. Lengths, areas and working backwards
    ("Matching lengths",
     "length_factor length_after length_before lengths_only",
     "A small flag is enlarged to make a large flag."),
    ("Centre inside the shape",
     "enlarge_shape base_after centre_inside parallel_sides",
     "O is inside the triangle."),
    ("Find the original point",
     "point_before point_before point_before point_before",
     "O is the centre. Undo the enlargement each time."),
    ("What changes?", "sides_after perimeter_after area_after why_area",
     "Work out what happens to the lengths and to the area."),

    # F. Foundation practice
    ("Enlargements: practice 1",
     "enlarge_shape enlarge_shape enlarge_shape enlarge_shape",
     "Write down the coordinates of each triangle you draw."),
    ("Enlargements: practice 2",
     "describe_enlargement describe_enlargement describe_enlargement "
     "describe_enlargement",
     "Describe fully the single transformation that maps triangle P onto "
     "triangle Q."),

    # G. Negative scale factors
    ("A vector can reverse",
     "vector_from_centre reverse_vector negative_point centre_midpoint",
     "O is the centre of enlargement."),
    ("One method for both signs",
     "vector_times enlarge_point reverse_vector negative_point", METHOD),
    ("Through the centre",
     "enlarge_point negative_point enlarge_point negative_point",
     "O is the centre of enlargement."),
    ("A surprising match",
     "negative_shape half_turn why_half_turn no_reflection",
     "Draw both images. Then compare them."),
    ("Can a length be negative?",
     "negative_length perimeter_times area_times minus_means",
     "Think about what the minus sign can and cannot change."),
    ("A negative fraction",
     "vector_from_centre reverse_vector negative_shape undo_negative",
     "O is the centre of enlargement."),

    # H. Find the sign, and practice
    ("Find the sign", "rays_meet centre_between describe_half_turn other_name",
     "One enlargement takes A to A′ and B to B′."),
    ("Work backwards",
     "negative_before negative_before negative_before negative_before",
     "O is the centre. Undo the enlargement each time."),
    ("Enlargements: practice 3",
     "negative_shape negative_shape negative_shape negative_shape",
     "Write down the coordinates of each triangle you draw."),
    ("Enlargements: practice 4",
     "describe_signed describe_signed describe_signed describe_signed",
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

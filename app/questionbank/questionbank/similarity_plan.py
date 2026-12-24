"""Similarity: teaching plan (v1, all 40 stages).

Role: plan · Part of: questionbank/similarity · Pure

Built to docs/SIMILARITY.txt. One question runs through it: what is being
measured, a length, an area or a volume? Lengths and matching come first, then
triangles inside a picture, then counting tiles and cubes, and the unit
conversions that follow from the same counting. Stages 19, 37 and 38 are
independent practice. Stages 33 to 36 are Foundation content taught late.
"""

TOPIC = "Similarity"
KEY = "similarity.full"
VERSION = 1

BLOCKS = (
    ("A", "What survives a change of size?", 1, 3),
    ("B", "Read the direction", 4, 7),
    ("C", "Find missing lengths", 8, 10),
    ("D", "Match before calculating", 11, 13),
    ("E", "Triangles inside a picture", 14, 19),
    ("F", "How many copies cover the face?", 20, 22),
    ("G", "Work back from area", 23, 25),
    ("H", "How many fit inside?", 26, 29),
    ("I", "Mass and capacity", 30, 32),
    ("J", "One object, new units", 33, 36),
    ("K", "Mixed examination practice", 37, 38),
    ("L", "Connected reasoning", 39, 40),
)

SHAPES = "geometry.similar_shapes"
LENGTHS = "geometry.similar_lengths"
TRIANGLES = "geometry.similar_triangles"
AREAS = "geometry.similar_areas"
VOLUMES = "geometry.similar_volumes"
UNITS = "geometry.cubic_units"

# Which skill owns each form code used below.
SKILLS = {
    SHAPES: "pick_copy one_side_only turned_copy make_copy congruent_copy "
            "wrong_side added_length repair_length same_angle test_angles "
            "test_rectangles test_sides test_rhombus",
    LENGTHS: "scale_factor scale_back scale_up scale_down check_back "
             "compare_lengths percent_smaller matching_side perimeter "
             "perimeter_why common_unit map_scale real_length model_length",
    TRIANGLES: "matching_letters matching_angle missing_angles shared_angle "
               "similar_why whole_side small_side leftover_side "
               "triangle_side shadow_why shadow_length shadow_limit "
               "side_equation",
    AREAS: "count_tiles area_check area_predict area_rule compare_areas "
           "area_scale area_extra area_percent length_from_area "
           "area_remaining area_parts part_of_side area_from_total "
           "area_difference compare_faces",
    VOLUMES: "volume_predict count_cubes hidden_cubes volume_rule "
             "compare_volumes volume_scale surface_scale mass_scale hollow "
             "mass_change volume_one_way paint length_from_volume full_loads "
             "volume_left surface_to_volume percent_from_mass cone_removed "
             "cone_left cone_half mass_limit capacity_per_area",
    UNITS: "square_units convert_area cube_predict cube_count cubic_metre "
           "litres_cube litres_metre convert_capacity convert_volume "
           "tank_litres square_side plan_area",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

SCALED = "The two shapes are similar. The boxes are the lengths to find."
PARALLEL = "DE is parallel to BC. The diagram is not drawn accurately."
CROSSING = ("AB is parallel to CD. AD and BC are straight lines that cross at "
            "O. The diagram is not drawn accurately.")
SOLIDS = "The two solids are similar."
MASS = "Both solids are the same material all the way through."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. What survives a change of size?
    ("Which is a copy?", "pick_copy one_side_only turned_copy make_copy",
     "Every card is a rectangle."),
    ("Same shape, different position",
     "congruent_copy pick_copy wrong_side congruent_copy",
     "Triangle A is the original. All lengths are in centimetres."),
    ("Changing both sides",
     "scale_factor added_length repair_length repair_length",
     "The same length is added to both sides of a photo."),

    # B. Read the direction
    ("Every length changes together",
     "scale_factor scale_up scale_up same_angle",
     "A drawing is enlarged. Every length is multiplied by the same number."),
    ("There and back", "scale_factor scale_back scale_down check_back",
     "Two pennants are similar."),
    ("Between whole numbers", "compare_lengths scale_factor scale_up scale_down",
     SCALED),
    ("Making it smaller", "scale_factor scale_up scale_down percent_smaller",
     "A drawing is reduced. Its shape stays the same."),

    # C. Find missing lengths
    ("Use the matching side",
     "matching_side scale_up perimeter perimeter",
     "The two rectangles are similar."),
    ("Perimeters", "scale_factor scale_up scale_down perimeter_why",
     "The two polygons are similar."),
    ("Models", "common_unit map_scale real_length model_length",
     "The model is similar to the real object."),

    # D. Match before calculating
    ("Turn the triangle",
     "matching_letters matching_angle triangle_side triangle_side",
     "Triangle ABC is similar to triangle PQR. The letters are in matching "
     "order. The triangles are not drawn to the same scale."),
    ("Find the pairing",
     "missing_angles matching_letters matching_letters scale_factor",
     "The two triangles are similar. They are not drawn to the same scale."),
    ("Are they similar?",
     "test_angles test_rectangles test_sides test_rhombus",
     "Write Yes or No each time, and give a reason."),

    # E. Triangles inside a picture
    ("Two triangles in one picture",
     "shared_angle matching_angle matching_angle similar_why",
     "The arrows mark parallel lines."),
    ("From the top to the whole",
     "whole_side scale_factor triangle_side triangle_side",
     PARALLEL),
    ("Only part of a side",
     "leftover_side small_side leftover_side small_side", PARALLEL),
    ("Across a crossing",
     "matching_angle matching_letters triangle_side triangle_side", CROSSING),
    ("Shadows", "shadow_why shadow_length shadow_length shadow_limit",
     "The pole and the tree are vertical and the ground is level. Both "
     "shadows are measured at the same time."),
    ("Lengths: mixed practice",
     "perimeter real_length leftover_side triangle_side",
     "Show your working."),

    # F. How many copies cover the face?
    ("Tiles", "count_tiles count_tiles count_tiles area_check",
     "The small rectangle is one tile. The large rectangle is twice as long "
     "and twice as wide."),
    ("Another row, another column",
     "scale_up count_tiles area_predict area_rule",
     "The rectangle is enlarged."),
    ("Areas without sides", "compare_areas area_scale area_extra area_percent",
     "The two badges are similar."),

    # G. Work back from area
    ("From areas to lengths",
     "compare_areas length_from_area length_from_area length_from_area",
     "The two rectangular panels are similar."),
    ("The part that is left",
     "compare_lengths area_scale area_remaining area_parts", PARALLEL),
    ("Start with the parts",
     "area_from_total compare_areas length_from_area part_of_side", PARALLEL),

    # H. How many fit inside?
    ("Predict the chocolate",
     "volume_predict count_cubes count_cubes mass_scale",
     "Two cubes are made of the same solid chocolate."),
    ("A hidden centre", "count_cubes count_cubes hidden_cubes volume_rule",
     "The large cube is built from small cubes, with no gaps."),
    ("Volumes without cubes",
     "scale_factor compare_volumes volume_scale surface_scale", SOLIDS),
    ("Back from a volume",
     "compare_volumes length_from_volume length_from_volume surface_scale",
     SOLIDS),

    # I. Mass and capacity
    ("The giant statue", "scale_factor mass_scale mass_scale hollow",
     "Two solid statues are similar. " + MASS),
    ("What changed?", "mass_change mass_change volume_one_way paint",
     "Each question is separate."),
    ("Fill the tank",
     "length_from_volume length_from_volume full_loads volume_left",
     "Two tanks are similar on the inside."),

    # J. One object, new units
    ("A square metre", "square_units square_units square_units convert_area",
     "1 m = 100 cm. A square metre is covered with squares of side 1 cm."),
    ("Guess before stacking",
     "cube_predict cube_count cube_count cubic_metre",
     "1 m = 100 cm. A cube has inside edges of 1 m. It is filled with cubes "
     "of edge 1 cm."),
    ("Litres in a cube",
     "litres_cube cube_count litres_metre convert_capacity",
     "1 cm³ holds 1 mL, and 1000 mL = 1 litre. The two cubes are not drawn "
     "to the same scale."),
    ("Converting both ways",
     "convert_area convert_volume convert_volume tank_litres",
     "Each question is separate. Write the units in every answer."),

    # K. Mixed examination practice
    ("Similarity: practice 1",
     "area_scale mass_scale volume_scale square_side", "Show your working."),
    ("Similarity: practice 2",
     "surface_to_volume plan_area area_parts percent_from_mass",
     "Show your working."),

    # L. Connected reasoning
    ("The missing top", "cone_removed cone_left compare_faces cone_half",
     "A cone is cut parallel to its base, and the top is removed."),
    ("Similarity: practice 3",
     "side_equation area_difference mass_limit capacity_per_area",
     "Show your working."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Similarity stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Similarity position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]

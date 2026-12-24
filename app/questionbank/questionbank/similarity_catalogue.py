"""Curriculum forms for the Similarity ladder.

Role: settings · Part of: questionbank/similarity · Pure

Lengths in similar shapes are GCSE G19 at both tiers. Area and volume scale
factors are the Higher part of G19. Changing the units of an area or a volume
is G14 and R1, at both tiers. Ratio keeps its own two similarity forms.
Grades are teaching estimates.
"""

from .catalogue import (
    APPLIED, BOTH, HIGHER, PROBLEM, REASONING, TECHNIQUE)
from .similarity_plan import (
    AREAS, LENGTHS, SHAPES, TOPIC, TRIANGLES, UNITS, VOLUMES)


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (SHAPES, "pick_copy", "Recognise an enlargement", "G19", (2, 3), 1,
     TECHNIQUE),
    (SHAPES, "one_side_only", "Explain why a stretched shape is not similar",
     "G19", (3, 4), 1, REASONING),
    (SHAPES, "turned_copy", "Recognise a similar shape after a turn", "G19",
     (2, 3), 1, TECHNIQUE),
    (SHAPES, "make_copy", "Give the size of a similar rectangle", "G19",
     (3, 4), 1, TECHNIQUE),
    (SHAPES, "congruent_copy", "Recognise a congruent shape as similar", "G19",
     (3, 4), 1, REASONING),
    (SHAPES, "wrong_side", "Find the side that stops two triangles being "
     "similar", "G19", (3, 4), 1, REASONING),
    (SHAPES, "added_length", "Explain why adding does not keep a shape "
     "similar", "G19", (3, 4), 2, REASONING),
    (SHAPES, "repair_length", "Correct a side so that two shapes are similar",
     "G19", (4, 5), 2, TECHNIQUE),
    (SHAPES, "same_angle", "Know that an enlargement keeps its angles", "G19",
     (3, 4), 1, TECHNIQUE),
    (SHAPES, "test_angles", "Test two triangles for similarity from angles",
     "G19", (4, 5), 2, REASONING),
    (SHAPES, "test_rectangles", "Test two rectangles for similarity", "G19",
     (4, 5), 2, REASONING),
    (SHAPES, "test_sides", "Test two triangles for similarity from sides",
     "G19", (4, 5), 2, REASONING),
    (SHAPES, "test_rhombus", "Show that matching sides alone are not enough",
     "G19", (4, 5), 2, REASONING),

    (LENGTHS, "scale_factor", "Find a length scale factor", ("G19", "R2"),
     (3, 4), 1, TECHNIQUE),
    (LENGTHS, "scale_back", "Find the scale factor in the other direction",
     ("G19", "R2"), (4, 5), 1, TECHNIQUE),
    (LENGTHS, "scale_up", "Find a length on the second shape", "G19", (3, 5),
     2, TECHNIQUE),
    (LENGTHS, "scale_down", "Find a length on the first shape", "G19", (4, 5),
     2, TECHNIQUE),
    (LENGTHS, "check_back", "Check a length in the other direction", "G19",
     (3, 4), 1, TECHNIQUE),
    (LENGTHS, "compare_lengths", "Compare matching lengths in their simplest form",
     ("G19", "R12"), (3, 4), 1, TECHNIQUE),
    (LENGTHS, "percent_smaller", "Find the percentage decrease in a length",
     ("G19", "R9"), (4, 5), 2, APPLIED),
    (LENGTHS, "matching_side", "Choose the lengths that give a scale factor",
     "G19", (3, 4), 1, REASONING),
    (LENGTHS, "perimeter", "Find a perimeter of a similar shape", "G19",
     (3, 5), 2, APPLIED),
    (LENGTHS, "perimeter_why", "Explain the scale factor for a perimeter",
     "G19", (4, 5), 1, REASONING),
    (LENGTHS, "common_unit", "Write two lengths in the same unit",
     ("G14", "R1"), (2, 3), 1, TECHNIQUE),
    (LENGTHS, "map_scale", "Write a scale as 1 : n", "R2", (3, 4), 2,
     TECHNIQUE),
    (LENGTHS, "real_length", "Find a real length from a scale", "R2", (3, 4),
     2, APPLIED),
    (LENGTHS, "model_length", "Find a length on a model from a scale", "R2",
     (4, 5), 2, APPLIED),

    (TRIANGLES, "matching_letters", "Name matching sides or vertices", "G19",
     (3, 5), 1, TECHNIQUE),
    (TRIANGLES, "matching_angle", "Name matching angles", "G19", (3, 5), 1,
     TECHNIQUE),
    (TRIANGLES, "missing_angles", "Find missing angles in similar triangles",
     "G19", (3, 4), 2, TECHNIQUE),
    (TRIANGLES, "shared_angle", "Name an angle that two triangles share",
     "G19", (4, 5), 1, TECHNIQUE),
    (TRIANGLES, "similar_why", "Explain why two triangles are similar",
     ("G19", "G6"), (5, 5), 2, REASONING),
    (TRIANGLES, "whole_side", "Add the parts of a side", "G19", (3, 4), 1,
     TECHNIQUE),
    (TRIANGLES, "small_side", "Find a side of the smaller triangle", "G19",
     (4, 5), 2, TECHNIQUE),
    (TRIANGLES, "leftover_side", "Find part of a side by subtracting", "G19",
     (4, 5), 2, TECHNIQUE),
    (TRIANGLES, "triangle_side", "Find a side in similar triangles", "G19",
     (4, 5), 2, TECHNIQUE),
    (TRIANGLES, "shadow_why", "Explain why shadow triangles are similar",
     "G19", (4, 5), 2, REASONING),
    (TRIANGLES, "shadow_length", "Use shadows to find a length", "G19",
     (4, 5), 2, APPLIED),
    (TRIANGLES, "shadow_limit", "Say when a shadow comparison works", "G19",
     (4, 5), 1, REASONING),

    (UNITS, "square_units", "Count square centimetres in a square metre",
     "G14", (3, 4), 1, TECHNIQUE),
    (UNITS, "convert_area", "Change the units of an area", ("G14", "R1"),
     (4, 5), 2, TECHNIQUE),
    (UNITS, "cube_predict", "Estimate how many cubic centimetres fill a "
     "cubic metre", "G14", (3, 4), 1, REASONING),
    (UNITS, "cube_count", "Count cubes in a layer and layers in a cube",
     "G14", (3, 4), 1, TECHNIQUE),
    (UNITS, "cubic_metre", "Write a cubic metre in cubic centimetres", "G14",
     (4, 5), 1, TECHNIQUE),
    (UNITS, "litres_cube", "Find the capacity of a cube in litres", "G14",
     (4, 5), 2, TECHNIQUE),
    (UNITS, "litres_metre", "Write a cubic metre in litres", "G14", (4, 5), 1,
     TECHNIQUE),
    (UNITS, "convert_capacity", "Change a volume to millilitres",
     ("G14", "R1"), (4, 5), 2, TECHNIQUE),
    (UNITS, "convert_volume", "Change the units of a volume", ("G14", "R1"),
     (4, 5), 2, TECHNIQUE),
    (UNITS, "tank_litres", "Find a capacity from mixed units",
     ("G14", "G16"), (4, 5), 3, PROBLEM),
)

HIGHER_FORMS = (
    (TRIANGLES, "side_equation", "Form an equation from similar triangles",
     ("G19", "A21"), (6, 7), 4, PROBLEM),

    (AREAS, "count_tiles", "Count copies that cover an enlargement", "G19",
     (5, 6), 1, TECHNIQUE),
    (AREAS, "area_check", "Check an area scale factor by dividing", "G19",
     (5, 6), 1, TECHNIQUE),
    (AREAS, "area_predict", "Correct a mistake about an area scale factor",
     "G19", (5, 6), 1, REASONING),
    (AREAS, "area_rule", "State the area scale factor", "G19", (6, 6), 1,
     REASONING),
    (AREAS, "compare_areas", "Compare the areas of similar shapes", ("G19", "R12"), (6, 6), 1,
     TECHNIQUE),
    (AREAS, "area_scale", "Find an area with a scale factor", "G19", (6, 7),
     2, TECHNIQUE),
    (AREAS, "area_extra", "Find how much larger an area is", "G19", (6, 6), 1,
     APPLIED),
    (AREAS, "area_percent", "Find the percentage of an area that is left",
     ("G19", "R9"), (6, 7), 2, APPLIED),
    (AREAS, "length_from_area", "Find a length from two areas", "G19", (6, 7),
     3, TECHNIQUE),
    (AREAS, "area_remaining", "Subtract areas of similar triangles", "G19",
     (6, 7), 2, TECHNIQUE),
    (AREAS, "area_parts", "Compare a small triangle with what is left",
     ("G19", "R12"), (6, 7), 3, PROBLEM),
    (AREAS, "part_of_side", "Find a fraction of a side", ("G19", "R3"),
     (6, 7), 2, PROBLEM),
    (AREAS, "area_from_total", "Add areas before comparing", "G19", (5, 6), 1,
     TECHNIQUE),
    (AREAS, "area_difference", "Find two areas from their difference",
     ("G19", "R12"), (7, 8), 4, PROBLEM),
    (AREAS, "compare_faces", "Compare the cut face of a cone with its base",
     "G19", (7, 8), 2, PROBLEM),

    (VOLUMES, "volume_predict", "Predict the mass of an enlarged solid",
     "G19", (5, 6), 1, REASONING),
    (VOLUMES, "count_cubes", "Count cubes that fill an enlargement", "G19",
     (5, 6), 1, TECHNIQUE),
    (VOLUMES, "hidden_cubes", "Count the cubes hidden inside", "G19", (6, 7),
     2, PROBLEM),
    (VOLUMES, "volume_rule", "State the volume scale factor", "G19", (6, 6),
     1, REASONING),
    (VOLUMES, "compare_volumes", "Compare the volumes of similar solids",
     ("G19", "R12"), (6, 7), 1, TECHNIQUE),
    (VOLUMES, "volume_scale", "Find a volume with a scale factor", "G19",
     (6, 7), 2, TECHNIQUE),
    (VOLUMES, "surface_scale", "Compare surface areas of similar solids",
     "G19", (6, 7), 2, TECHNIQUE),
    (VOLUMES, "mass_scale", "Find the mass of a similar solid", ("G19", "R11"),
     (6, 7), 3, APPLIED),
    (VOLUMES, "hollow", "Say when a mass scale factor works", "G19", (6, 7),
     1, REASONING),
    (VOLUMES, "mass_change", "Combine a change of size and of density",
     ("G19", "R11"), (6, 8), 2, PROBLEM),
    (VOLUMES, "volume_one_way", "Change one dimension only", ("G19", "G16"),
     (5, 6), 1, REASONING),
    (VOLUMES, "paint", "Choose the area scale factor for paint", "G19",
     (6, 7), 1, REASONING),
    (VOLUMES, "length_from_volume", "Find a length from two volumes", "G19",
     (7, 8), 3, TECHNIQUE),
    (VOLUMES, "full_loads", "Find how many full loads fit", "G19", (5, 6), 2,
     APPLIED),
    (VOLUMES, "volume_left", "Find the space left after full loads", "G19",
     (5, 6), 1, APPLIED),
    (VOLUMES, "surface_to_volume", "Compare volumes when the surface areas are known",
     ("G19", "R12"), (7, 8), 3, PROBLEM),
    (VOLUMES, "percent_from_mass", "Find a percentage change in length",
     ("G19", "R9"), (8, 8), 4, PROBLEM),
    (VOLUMES, "cone_removed", "Find the volume cut from a cone",
     ("G19", "G17"), (7, 8), 2, PROBLEM),
    (VOLUMES, "cone_left", "Find the volume of a cut cone", ("G19", "G17"),
     (7, 8), 1, TECHNIQUE),
    (VOLUMES, "cone_half", "Find where a cut halves a cone", ("G19", "G17"),
     (8, 9), 4, PROBLEM),
    (VOLUMES, "mass_limit", "Find the largest scale factor for a mass",
     ("G19", "R11"), (7, 8), 3, PROBLEM),
    (VOLUMES, "capacity_per_area", "Compare a capacity with a surface area",
     "G19", (8, 9), 3, REASONING),

    (UNITS, "square_side", "Find a side from an area in other units",
     ("G14", "R1"), (5, 6), 2, PROBLEM),
    (UNITS, "plan_area", "Find a real area from a plan",
     ("G19", "R2", "G14"), (6, 7), 3, PROBLEM),
)


def build(bank):
    skill = bank.skill
    skill(SHAPES, "Recognise similar shapes", "Geometry", TOPIC)
    skill(LENGTHS, "Find lengths in similar shapes", "Geometry", TOPIC,
          (SHAPES,))
    skill(TRIANGLES, "Match and use similar triangles", "Geometry", TOPIC,
          (LENGTHS,))
    skill(AREAS, "Use area scale factors", "Geometry", TOPIC, (LENGTHS,))
    skill(VOLUMES, "Use volume scale factors", "Geometry", TOPIC, (AREAS,))
    skill(UNITS, "Change units of area and volume", "Geometry", TOPIC)
    for forms, tier in ((FORMS, BOTH), (HIGHER_FORMS, HIGHER)):
        for owner, key, title, spec, grade, marks, objective in forms:
            bank.form(owner, key, title, spec, grade, marks, tier=tier,
                      ao=objective, model="similarity", state="implemented")
    return bank

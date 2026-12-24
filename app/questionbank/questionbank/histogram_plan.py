"""Histograms: teaching plan (v1, all 16 stages).

Role: plan · Part of: questionbank/statistics · Pure

Built to docs/STATS_HISTOGRAM.txt, the sixth of the eight Statistics ladders
in docs/STATS_FAMILY.txt and the first that is all Higher. Area is frequency.
Pupils share tiles over a width before the height is given its name, and every
later question is one area found, split or rebuilt. Stages 13 to 16 are
independent practice.
"""

TOPIC = "Histograms"
KEY = "statistics.histogram"
VERSION = 1

BLOCKS = (
    ("A", "Establish meaning", 1, 4),
    ("B", "Construct and interpret", 5, 8),
    ("C", "Reason and challenge", 9, 12),
    ("D", "Independent practice", 13, 16),
)

AREA = "histogram.area"
DRAWING = "histogram.drawing"
SCALE = "histogram.scale"
ESTIMATES = "histogram.estimates"

# Which skill owns each form code used below.
SKILLS = {
    AREA: "count_tiles taller_shape equal_area taller_bar bar_frequency "
          "denser_interval bar_width bar_height total_area area_check "
          "count_not_tallest height_is_rate area_fixed",
    DRAWING: "class_widths per_unit density_name densities draw_histogram "
             "one_density join_classes cannot_split missing_bar "
             "missing_edge",
    SCALE: "square_value rescaled_bar step_value other_frequencies "
           "square_areas square_share",
    ESTIMATES: "whole_bars part_bar between_values even_spread fewest most "
               "could_be exact_median cumulative_table median_area "
               "mean_from_bars methods_differ percent_below certain_claim "
               "compare_share longest_unknown",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Establish meaning
    ("One tile for each runner",
     "count_tiles count_tiles taller_shape equal_area",
     "Each square tile stands for one runner."),
    ("When height misleads",
     "taller_bar bar_frequency bar_frequency denser_interval",
     "The area of a bar shows the number of runners."),
    ("Spread a count", "class_widths per_unit density_name area_check",
     "The same number of people arrive in each class, but the classes have "
     "different widths."),
    ("Read a histogram", "bar_width bar_height bar_frequency total_area",
     "Frequency = class width × frequency density."),

    # B. Construct and interpret
    ("Build a histogram",
     "class_widths densities draw_histogram count_not_tallest",
     "Frequency density = frequency ÷ class width."),
    ("Heights that are not whole",
     "one_density densities draw_histogram height_is_rate",
     "A height can be a fraction, but a frequency is a whole number."),
    ("One square changes value",
     "square_value bar_frequency square_value rescaled_bar",
     "Use both scales to find what one small square is worth."),
    ("No numbers up the side",
     "one_density step_value other_frequencies total_area",
     "Use the bar that you know to find the scale."),

    # C. Reason and challenge
    ("Only a total", "square_areas square_share other_frequencies step_value",
     "There is no vertical scale. Share the total between the squares."),
    ("Part of a bar", "whole_bars part_bar between_values even_spread",
     "Use whole bars first, then the part of a bar that you need."),
    ("What can we be sure of?", "fewest most could_be exact_median",
     "Do not assume that the times are spread evenly."),
    ("Change the grouping",
     "join_classes join_classes area_fixed cannot_split",
     "Two classes that are next to each other are joined into one."),

    # D. Independent practice
    ("Histograms: practice 1",
     "cumulative_table median_area mean_from_bars methods_differ",
     "Show your working."),
    ("Histograms: practice 2",
     "missing_bar percent_below certain_claim between_values",
     "Show your working."),
    ("Histograms: practice 3",
     "missing_edge draw_histogram part_bar median_area",
     "Show your working."),
    ("Histograms: practice 4",
     "compare_share part_bar median_area longest_unknown",
     "Both histograms use the same scales."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Histograms stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Histograms position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]

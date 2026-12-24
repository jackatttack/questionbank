"""Averages and range: teaching plan (v1, all 28 stages).

Role: plan · Part of: questionbank/averages · Pure

Built to docs/AVERAGES_TEACHING_PLAN.txt (19 Dec 2026). One collection of
block towers teaches the whole introduction: order, repeated heights,
the middle, the gap between extremes, equal sharing and recovering the
total. Blocks:

    A  1-3    seeing and organising observations
    B  4-7    mode, median and range
    C  8-10   mean and equal sharing
    D  11-13  choosing and interpreting measures
    E  14-16  recovering totals and missing values
    F  17-19  changing and combining groups
    G  20-23  frequency tables and estimates
    H  24-25  comparing distributions
    I  26-28  reconstruction and reasoning (28 is optional challenge)
"""

TOPIC = "Averages and range"
KEY = "averages.full"
VERSION = 1

SKILL = "statistics.averages"

BLOCKS = (
    ("A", "Seeing and organising observations", 1, 3),
    ("B", "Mode, median and range", 4, 7),
    ("C", "Mean and equal sharing", 8, 10),
    ("D", "Choosing and interpreting measures", 11, 13),
    ("E", "Recovering totals and missing values", 14, 16),
    ("F", "Changing and combining groups", 17, 19),
    ("G", "Frequency tables and estimates", 20, 23),
    ("H", "Comparing distributions", 24, 25),
    ("I", "Reconstruction and reasoning", 26, 28),
)

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("What do the towers tell us?",
     "observations observations observations observations",
     "Each tower is one person's score. One block stands for one point."),
    ("Put the observations in order",
     "ordering ordering ordering conserve",
     "Use the same scores. Arrange the towers from shortest to tallest."),
    ("What can we find?",
     "describe ordering conserve conserve",
     "Look at the towers before you calculate anything."),
    ("The most common value",
     "mode mode mode mode",
     "The mode is the value that appears most often. If every value "
     "appears once, write no mode."),
    ("One middle observation",
     "median_odd median_odd median_odd error",
     "The median is the middle value once the observations are in order."),
    ("Two middle observations",
     "median_even median_even median_even median_even",
     "With two middle values, the median is halfway between them."),
    ("Measure the spread",
     "range range range range",
     "The range is the largest value minus the smallest. It measures "
     "spread. It is not an average."),
    ("Move the blocks",
     "redistribute redistribute redistribute redistribute",
     "Move blocks from the tall towers into the spaces in the short "
     "towers. No blocks are added or taken away."),
    ("From sharing to calculation",
     "mean mean mean error",
     "The mean shares the total equally: mean = total ÷ number of "
     "observations."),
    ("Calculating independently",
     "mean mean mean mean",
     "Find the mean. Show the total and what you divide by."),
    ("Four measures from one collection",
     "mode median_odd mean range",
     "All four questions use the same collection."),
    ("Change one observation",
     "outlier outlier outlier outlier",
     "Only one observation changes. Predict before you calculate."),
    ("Which measure would you use?",
     "choose choose choose choose",
     "Choose a measure for the purpose and give a reason."),
    ("Rebuild the total",
     "total total total total",
     "Total = mean × number of observations."),
    ("Three ways around the same relationship",
     "relationship relationship relationship relationship",
     "Total, mean and number of observations: any two give the third."),
    ("Find the missing observation",
     "missing missing missing error",
     "Find the total first, then take away the values you know."),
    ("Add or remove an observation",
     "change_group change_group change_group error",
     "Work with totals. Check how many observations there are now."),
    ("Two means, one missing value",
     "two_means two_means two_means two_means",
     "Find both totals. The difference is the value that joined or left. "
     "The means given are exact."),
    ("Combining groups",
     "combine combine error combine",
     "Find each group's total, then share the combined total."),
    ("A shorter way to record observations",
     "frequency_table frequency_table frequency_table error",
     "A frequency table records how many times each value occurs."),
    ("Mean from a frequency table",
     "table_mean table_mean table_mean error",
     "Multiply each value by its frequency to find the total."),
    ("Find the middle without writing everything out",
     "table_median table_median table_median table_median",
     "Count the observations, then find which value holds the middle "
     "position."),
    ("Estimate a mean from grouped data",
     "grouped grouped grouped grouped",
     "Use the midpoint of each class to stand for every value in it."),
    ("Make a comparison and support it",
     "compare compare compare compare",
     "Make a comparison. Back it up with data."),
    ("Compare independently",
     "compare compare compare error",
     "Compare the average and the spread. Back up each comparison with "
     "data."),
    ("Work backwards",
     "reverse reverse reverse reverse",
     "The numbers are in ascending order. Missing entries may repeat "
     "unless otherwise stated."),
    ("Put the clues together",
     "clues clues clues clues",
     "All entries are positive whole numbers in ascending order. A stated "
     "mode is the only mode."),
    ("Is there enough information?",
     "enough enough enough enough",
     "Optional challenge. Decide, then explain your reasoning."),
)


def form_id(code):
    return SKILL + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Averages stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Averages position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]


def block(stage):
    """The plan block letter for a stage number."""
    for letter, _, first, last in BLOCKS:
        if first <= stage <= last:
            return letter
    raise ValueError("Invalid Averages stage")
"""Race Day: cards and facts pages for histograms, cumulative frequency graphs
and box plots. All three show the same 80 runners.

Role: present · Part of: worksheet_studio/teaching_cards

The times, classes and totals come from statistics_stories.py, and every sum on
a page is worked out from them. The drawing pieces are in chart_kit.py. The
colour of a class stays the same from the histogram to the running totals.
"""
from fractions import Fraction

from questionbank import statistics_stories as story

from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .card_kit import MINT, PEACH, question_page, result
from .chart_kit import (
    EDGES, FILLS, Chart, box_plot, dots, number, outline, pointer)

ENDS = story.RACE_ENDS
RUNNERS = len(story.RACE_A)
TIME = "Finish time (minutes)"
SPANS = ["%d–%d" % row[:2] for row in story.RACE]
COUNTS = [row[2] for row in story.RACE]
TOTALS = [total for _, total in story.RACE_POINTS[1:]]
QUARTERS = [RUNNERS * i // 4 for i in (1, 2, 3)]
GROUPED = [story.read_across(story.RACE_POINTS, count) for count in QUARTERS]
PEN = (GREEN, RED, BLUE)             # lower quartile, median, upper quartile


# ---- Histograms --------------------------------------------------------

def groups(c, foot, colours):
    """The same count as three rectangles of tiles. Gives their middles."""
    middles = []
    for x, (wide, high), colour in zip((55, 176, 340), story.TILES, colours):
        for i in range(wide):
            for j in range(high):
                c.box(x + 25 * i, foot - 25 * (j + 1), 23, 23, colour)
        middles.append(x + wide * 12.5 - 1)
    return middles


def equal_area_front(c):
    for x, name in zip(groups(c, 575, (MINT, GOLD, "bcd9e6")), "ABC"):
        c.text(x, 616, name, 22, PAPER)


def equal_area_back(c):
    middles = groups(c, 500, (GREEN, RED, BLUE))
    for x, (wide, high), colour in zip(middles, story.TILES, (GREEN, RED, BLUE)):
        c.text(x, 545, "%d × %d" % (wide, high), 20, INK)
        c.text(x, 598, str(wide * high), 25, colour, bold=True)
    result(c, "Frequency = width × density",
           "A shorter bar can hold just as many runners.",
           "Each group has %d runners." % (story.TILES[0][0] * story.TILES[0][1]))


def draw_bar_back(c):
    start, end, count = story.RACE_B_BAR
    wide = end - start
    high = count // wide
    left, step, foot, unit = 120, 60, 487, 34
    for i in range(wide):
        for j in range(high):
            c.box(left + step * i, foot - unit * (j + 1), step - 3, unit - 3,
                  PEACH)
        c.text(left + step * (i + .5) - 1, foot - unit * (high + 1) / 2, str(high),
               24, RED, bold=True)
    for i in range(wide + 1):
        c.text(left + step * i, foot + 25, str(start + i), 17)
    c.text(300, 165, "%d − %d = %d minutes" % (end, start, wide), 20, BLUE)
    c.text(300, 583, "%d ÷ %d = %d runners per minute" % (count, wide, high), 24,
           GREEN)
    result(c, "Density = frequency ÷ width",
           "Check   %d × %d = %d runners." % (wide, high, count),
           "The bar is %d units high." % high)


def race_histogram(c, top=214, foot=530, dark=False, scale=True, cut=None):
    high = max(int(story.density(row)) for row in story.RACE)
    chart = Chart(c, (72, top, 546, foot), (ENDS[0], ENDS[-1]), (0, high), dark)
    chart.histogram(story.RACE, cut)
    levels = range(high + 1)
    chart.frame(levels)
    chart.numbers(ENDS, levels if scale else ())
    chart.titles(TIME, "Runners per minute")
    if cut:
        x = chart.x(cut[1])
        c.line(x, chart.y(4) - 14, x, foot + 3, RED, 3)
        c.text(x + 2, chart.y(4) - 31, str(cut[1]), 17, RED, bold=True)
    return chart


def missing_scale_back(c):
    race_histogram(c, 190, 510)
    first, last = story.RACE[0], story.RACE[-1]
    wide = [row[1] - row[0] for row in (first, last)]
    level = story.density(first)
    result(c, "%d × %d = %d runners" % (wide[1], level, wide[1] * level),
           "Same height as the first bar. Three times as wide.",
           "First bar   %d ÷ %d = %d runners per minute" % (
               first[2], wide[0], level))


def part_bar_back(c):
    start, end = story.PART_OF_BAR
    race_histogram(c, 190, 510, cut=(start, end))
    level = next(story.density(row) for row in story.RACE if row[0] == start)
    result(c, "About %d × %d = %d runners" % (
        end - start, level, (end - start) * level),
           "We assume an even spread within the class.",
           "%d − %d = %d minutes" % (end, start, end - start))


# ---- Cumulative frequency ----------------------------------------------

def class_table(c, y, rows, dark=False, high=52):
    """A row for each (name, values), in the colours of the classes."""
    for i, (name, values) in enumerate(rows):
        middle = y + i * (high + 13)
        c.text(100, middle, name, 16, PAPER if dark else INK, 146)
        for j, value in enumerate(values):
            c.box(181 + j * 94, middle - high / 2, 88, high, FILLS[j])
            c.text(225 + j * 94, middle, str(value), 17, EDGES[j], 80, True)


def keep_earlier_front(c):
    class_table(c, 330, (("Minutes", SPANS), ("Runners", COUNTS)), True)
    c.text(300, 565, "Include the start of each interval, exclude the end.", 15,
           PAPER)


def keep_earlier_back(c):
    for i, (end, total) in enumerate(zip(ENDS[1:], TOTALS)):
        y, x = 193 + 116 * i, 132
        c.text(74, y, "< %d" % end, 18)
        for j in range(i + 1):
            wide = COUNTS[j] * 4.6
            c.box(x, y - 32, wide - 2, 64, FILLS[j])
            c.text(x + wide / 2, y, str(COUNTS[j]), 16, EDGES[j], wide, True)
            x += wide
        c.text(x + 36, y, "= %d" % total, 18, GREEN)
    result(c, "%s = %d" % (" + ".join(map(str, COUNTS[:3])), TOTALS[2]),
           "The last running total is all %d runners." % RUNNERS,
           "Under %d minutes" % ENDS[3])


def upper_end_front(c):
    class_table(c, 298, (("Minutes", SPANS), ("Runners", COUNTS),
                         ("Total so far", TOTALS)), True)
    c.text(300, 565, "Include the start of each interval, exclude the end.", 15,
           PAPER)


def race_curve(c, top=196, foot=524, dark=False, down=(), across=(),
               titles=True, side="Runners under this time"):
    """The running totals. down and across are extra numbers for the sides."""
    chart = Chart(c, (80, top, 548, foot), (ENDS[0], ENDS[-1]), (0, RUNNERS),
                  dark)
    chart.grid(range(ENDS[0], ENDS[-1] + 1, 2), range(0, RUNNERS + 1, 10))
    chart.frame()
    chart.numbers([value for value in ENDS
                   if all(abs(value - other) > 1.4 for other in down)],
                  [value for value in range(0, RUNNERS + 1, 20)
                   if all(abs(value - other) > 5 for other in across)])
    chart.polygon(story.RACE_POINTS)
    if titles:
        chart.titles(TIME, side)
    return chart


def upper_end_back(c):
    chart = race_curve(c, 180, 500)
    time, total = story.RACE_POINTS[2]
    c.circle(chart.x(time), chart.y(total), 10, RED, width=2.6)
    c.text(chart.x(time) + 62, chart.y(total) + 22, "(%d, %d)" % (time, total), 18,
           RED, bold=True)
    result(c, "   ".join("(%d, %d)" % point for point in story.RACE_POINTS[1:]),
           "Start at (%d, 0). Join with straight lines." % ENDS[0],
           "Under %d minutes means %d runners." % (time, total))


def curve_front(c):
    race_curve(c, 224, 560, True)


def both_ways_back(c):
    up, across = story.READ_UP, story.READ_ACROSS
    count = story.read_up(story.RACE_POINTS, up)
    time = story.read_across(story.RACE_POINTS, across)
    chart = race_curve(c, 180, 500, down=(up,), across=())
    chart.read(up, count, RED)
    chart.read(time, across, GREEN, up=False)
    chart.numbers((up,), (), colour=RED)
    chart.numbers((time,), (), colour=GREEN)
    result(c, "%d runners → %s minutes" % (across, number(time)),
           "Both readings are estimates.",
           "%d minutes → %d runners" % (up, count))


def quarters_back(c):
    chart = race_curve(c, 180, 500, down=GROUPED)
    for time, count, colour in zip(GROUPED, QUARTERS, PEN):
        chart.read(time, count, colour, up=False)
        chart.numbers((time,), (), colour=colour)
    low, middle, high = map(number, GROUPED)
    result(c, "%s, %s and %s minutes" % (low, middle, high),
           "Estimated IQR = %s − %s = %s minutes." % (
               high, low, number(GROUPED[2] - GROUPED[0])),
           "Read across from %d, %d and %d, then down." % tuple(QUARTERS))


# ---- Box plots ---------------------------------------------------------

def along(value):
    """One scale for every box plot, so that two of them can be compared."""
    return 55 + 20 * (float(value) - ENDS[0])


def spread(five):
    return five[3] - five[1]


NAMES = ("Fastest", "Lower quartile", "Median", "Upper quartile", "Slowest")


def five_values_front(c):
    for i, (name, value) in enumerate(zip(NAMES, story.RACE_FIVE)):
        c.text(225, 236 + i * 82, name, 22, PAPER)
        c.text(425, 236 + i * 82, number(value), 26, GOLD, bold=True)


def five_values_back(c):
    five = story.RACE_FIVE
    box_plot(c, five, 402, along)
    for name, value, y in zip(NAMES, five, (296, 190, 296, 190, 296)):
        x = along(value)
        c.text(x, y, name, 16, BLUE)
        pointer(c, x, y + 22, x, 354 if value in five[1:4] else 370, BLUE)
    c.text(300, 556, TIME, 17)
    result(c, "IQR = %s − %s = %s min" % (*map(number, five[3:0:-2]),
                                          number(spread(five))),
           "Range = %s − %s = %s min." % (*map(number, five[4::-4]),
                                          number(five[4] - five[0])),
           "The box covers the middle half.")


def four_sections_front(c):
    box_plot(c, story.RACE_FIVE, 372, along, GOLD, True)
    c.text(300, 512, TIME, 18, PAPER)


def four_sections_back(c):
    five, each = story.RACE_FIVE, RUNNERS // 4
    box_plot(c, five, 200, along)
    for i, (start, end) in enumerate(zip(five, five[1:])):
        left, wide = along(start), along(end) - along(start)
        c.box(left + 1, 322, wide - 2, 68, FILLS[i])
        c.text(left + wide / 2, 356, str(each), 18, EDGES[i], bold=True)
        dots(c, left + wide / 8, 424, [EDGES[i]] * each, 4, wide / 4, 5, 26)
    c.text(300, 594, TIME, 17)
    result(c, "%d ÷ 4 = %d runners" % (RUNNERS, each),
           "The last %d finished over a wider time interval." % each,
           "Each section holds a quarter here.")


def two_races_front(c):
    for name, five, y, colour in (("Race A", story.RACE_FIVE, 284, GOLD),
                                  ("Race B", story.RACE_B, 480, PAPER)):
        c.text(300, y - 66, name, 20, PAPER)
        box_plot(c, five, y, along, colour, True)
    c.text(300, 605, TIME, 17, PAPER)


def two_races_back(c):
    one, two = story.RACE_FIVE, story.RACE_B
    for name, five, y, colour in (("Race A", one, 230, GREEN),
                                  ("Race B", two, 440, RED)):
        c.text(300, y - 65, name, 19, colour, bold=True)
        box_plot(c, five, y, along, colour)
        c.text(300, y + 97, "Median %s     IQR %s" % (
            number(five[2]), number(spread(five))), 19, colour)
    c.text(300, 599, TIME, 17)
    result(c, "Race B had less spread",
           "Its IQR was %s minutes smaller." % number(spread(one) - spread(two)),
           "Race A had the quicker median by %s minutes."
           % number(two[2] - one[2]))


# ---- Facts pages -------------------------------------------------------

def read_or_build(c):
    race_histogram(c, 190, 510)
    start, end, count = story.RACE[2]
    wide = end - start
    result(c, "Density = frequency ÷ width",
           "%d runners ÷ %d minutes = %d per minute." % (
               count, wide, count // wide), "Frequency = width × density")


def halfway(c):
    race_histogram(c, 180, 480)
    c.text(300, 593, "%d + %d = %d runners before minute %d." % (
        *COUNTS[:2], TOTALS[1], ENDS[2]), 18, GREEN)
    half, more = RUNNERS // 2, RUNNERS // 2 - TOTALS[1]
    level = story.density(story.RACE[2])
    result(c, "%d + %d ÷ %d = %s minutes" % (
        ENDS[2], more, level, number(ENDS[2] + Fraction(more) / level)),
           "An estimate assuming an even spread.",
           "Half of %d is %d. We need %d more runners." % (RUNNERS, half, more))


def classes_to_points(c):
    class_table(c, 190, (("Minutes", SPANS), ("Frequency", COUNTS),
                         ("Total so far", TOTALS), ("Upper end", ENDS[1:])))
    c.text(300, 486, "For %d ≤ t < %d, add %d to the previous %d." % (
        *story.RACE[2], TOTALS[1]), 18)
    c.text(300, 563, "%d + %d = %d" % (TOTALS[1], COUNTS[2], TOTALS[2]), 29, RED)
    result(c, "Plot (%d, %d)" % (ENDS[3], TOTALS[2]),
           "Count everyone finishing in under %d minutes." % ENDS[3],
           "Upper end first, running total second.")


def between_times(c):
    (start, low), (end, high) = story.RACE_POINTS[2:4]
    chart = race_curve(c, 180, 500, across=(low, high))
    for time, count, colour in ((start, low, GREEN), (end, high, RED)):
        chart.read(time, count, colour)
        chart.numbers((), (count,), colour=colour)
    result(c, "%d − %d = %d runners" % (high, low, high - low),
           "Both readings are at class boundaries.",
           "From %d up to %d minutes       %d ≤ t < %d" % (start, end, start, end))


def graph_to_box(c):
    chart = Chart(c, (80, 160, 548, 384), (ENDS[0], ENDS[-1]), (0, RUNNERS))
    chart.grid((), range(0, RUNNERS + 1, 20))
    chart.frame()
    chart.numbers(ENDS, range(0, RUNNERS + 1, 20), 13, 18)
    chart.polygon(story.RACE_POINTS)
    chart.titles("", "Runners")
    low, middle, high = [chart.x(time) for time in GROUPED]
    outline(c, low, 497, high - low, 70, GREEN, 3)
    c.line(middle, 497, middle, 567, RED, 3)
    for time, count, colour in zip(GROUPED, QUARTERS, PEN):
        x, y = chart.x(time), chart.y(count)
        pointer(c, chart.left, y, x, y, colour)
        pointer(c, x, y, x, 488, colour)
        c.text(x, 602, number(time), 18, colour, bold=True)
    c.text(478, 602, "minutes", 16)
    result(c, "     ".join(map(number, GROUPED)),
           "The graph cannot give the exact extremes.",
           "Estimated lower quartile, median and upper quartile")


def grouping_hides(c):
    five = story.RACE_FIVE
    c.text(300, 150, "Grouped graph estimates (minutes)", 18, BLUE)
    for time, exact, colour in zip(GROUPED, five[1:4], PEN):
        c.text(along(time), 206, number(time), 19, colour, bold=True)
        pointer(c, along(time), 230, along(exact), 312, colour)
    box_plot(c, five, 362, along)
    c.text(300, 478, "Actual race times (minutes)", 18, GREEN)
    half = RUNNERS // 2
    c.text(300, 548, "%dth runner   %s      %dst runner   %s" % (
        half, number(story.RACE_A[half - 1]), half + 1,
        number(story.RACE_A[half])), 19)
    result(c, "Exact median = %s min" % number(five[2]),
           "Grouping hides positions inside each bar.",
           "The grouped graph gave %s minutes." % number(GROUPED[1]))


# ---- Which goes where --------------------------------------------------

FRONTS = {
    "equal_area": equal_area_front,
    "draw_bar": ("%d runners" % story.RACE_B_BAR[2],
                 "%d ≤ t < %d minutes" % story.RACE_B_BAR[:2]),
    "missing_scale": lambda c: race_histogram(c, 230, 560, True, False),
    "part_bar": lambda c: race_histogram(c, 230, 560, True),
    "keep_earlier": keep_earlier_front, "upper_end": upper_end_front,
    "both_ways": curve_front, "quarters": curve_front,
    "five_values": five_values_front, "four_sections": four_sections_front,
    "two_races": two_races_front,
}
BACKS = {
    "equal_area": ("Same area. Same count.", equal_area_back),
    "draw_bar": ("Spread %d over %d minutes" % (
        story.RACE_B_BAR[2], story.RACE_B_BAR[1] - story.RACE_B_BAR[0]),
                 draw_bar_back),
    "missing_scale": ("Use the bar you know", missing_scale_back),
    "part_bar": ("Count the shaded part", part_bar_back),
    "keep_earlier": ("Keep the earlier runners", keep_earlier_back),
    "upper_end": ("Plot at the upper end", upper_end_back),
    "both_ways": ("Start with what you know", both_ways_back),
    "quarters": ("Split the %d runners into quarters" % RUNNERS, quarters_back),
    "five_values": ("Five values make the plot", five_values_back),
    "four_sections": ("Same count. Different spread.", four_sections_back),
    "two_races": ("Compare speed and spread", two_races_back),
}
SECOND = {}
PAGES = {
    "read_or_build": read_or_build, "halfway": halfway,
    "classes_to_points": classes_to_points, "between_times": between_times,
    "graph_to_box": graph_to_box, "grouping_hides": grouping_hides,
}


def front(canvas, card):
    question_page(canvas, card, FRONTS[card.key])

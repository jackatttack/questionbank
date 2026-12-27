"""Sports Day: cards and facts pages for charts, pie charts and scatter graphs.

Role: present · Part of: worksheet_studio/teaching_cards

One school's sports day. The entries, crowds, houses and throws come from
statistics_stories.py, and every sum on a page is worked out from them. The
drawing pieces are in chart_kit.py. Two charts that are compared always have
the same size and the same scales, unless the scale is the point.
"""
from fractions import Fraction

from questionbank import statistics_stories as story

from .card_ink import BLUE, GOLD, GREEN, INK, MINT, PAPER, RED
from .card_kit import question_page, result
from .chart_kit import FAINT, Chart, dots, number, pie, symbols

SEEN = (min(hours for hours, _ in story.THROWS),
        max(hours for hours, _ in story.THROWS))
LINE = story.best_line(story.THROWS)
DAYS = ("Fri", "Sat")


# ---- Displays ----------------------------------------------------------

def symbol_key_front(c):
    worth, many = story.ENTRIES
    symbols(c, 105, 340, many, colour=GOLD)
    c.circle(222, 536, 25, PAPER, width=2.6)
    c.text(351, 536, "= %d runners" % worth, 22, PAPER)


def symbol_key_back(c):
    worth, many = story.ENTRIES
    each = [int(worth * part) for part in [1] * int(many) + [many % 1]]
    for (x, _), count in zip(symbols(c, 105, 213, many), each):
        dots(c, x - 25, 316, [GREEN] * count, 3, 25, 9)
        c.text(x, 415, str(count), 25, GREEN, bold=True)
    c.text(300, 527, "%s = %d" % (" + ".join(map(str, each)), sum(each)), 24, BLUE)
    result(c, "%d runners" % sum(each),
           "Three whole symbols give %d. Half adds %d." % (
               sum(each[:-1]), each[-1]), "One symbol stands for six runners.")


def crowd(c, box, start, dark=False):
    """The same two heights, on an axis that starts at zero or higher up."""
    friday, saturday, _ = story.CROWD
    chart = Chart(c, box, (0, 1), (start, saturday), dark)
    step = (saturday - start) // 4
    levels = range(start, saturday + 1, step)
    chart.grid((), levels)
    chart.frame()
    chart.numbers((), levels, 15)
    chart.bars(tuple(zip(DAYS, (friday, saturday))),
               (MINT, GOLD) if dark else (GREEN, RED))


def cut_axis_front(c):
    c.text(300, 196, "Number of spectators", 20, PAPER)
    crowd(c, (190, 278, 410, 568), story.CROWD[2], True)


def both_charts(c):
    friday, saturday, cut = story.CROWD
    for left, start, colour in ((78, cut, RED), (356, 0, GREEN)):
        c.text(left + 90, 175, "Start at %d" % start, 20, colour, bold=True)
        crowd(c, (left, 264, left + 184, 500), start)


def cut_axis_back(c):
    friday, saturday, cut = story.CROWD
    both_charts(c)
    c.text(300, 592, "The left chart hides the first %d people." % cut, 19, RED)
    result(c, "%d − %d = %d more people" % (saturday, friday, saturday - friday),
           "Look at where the bars start.",
           "The visible height doubled. The crowd didn’t.")


# ---- Pie charts --------------------------------------------------------

def share_turn_back(c):
    part, whole = story.ELM
    each = 360 // whole
    pie(c, 300, 322, 166, each * part, slices=whole)
    c.text(300, 558, "360° ÷ %d = %d° per pupil" % (whole, each), 24, GREEN)
    result(c, "%d × %d° = %d°" % (part, each, part * each),
           "Check   %d × %d° = 360°." % (whole, each),
           "Count the seven shaded slices.")


def reverse_sector_front(c):
    pie(c, 300, 412, 184, story.PINE[0], "%d°" % story.PINE[0], True)


def reverse_sector_back(c):
    angle, whole = story.PINE
    share = Fraction(angle, 360)
    pie(c, 300, 293, 156, angle, "%d°" % angle)
    c.fraction(204, 551, angle, 360, 24, RED, 62)
    c.text(300, 551, "=", 24, INK)
    c.fraction(388, 551, share.numerator, share.denominator, 24, GREEN, 50)
    result(c, "%s × %d = %d pupils" % (share, whole, share * whole),
           "Three groups of %d make %d." % (share * whole, whole),
           "Multiply the fraction by the total.")


def houses(c, y, dark=False):
    """The shares side by side, the same size, whatever the houses hold."""
    for x, (name, part, whole) in zip((160, 440), story.SPRINTERS):
        c.text(x, y - 160, "%s     %d pupils" % (name, whole), 20,
               PAPER if dark else BLUE, 270)
        angle = story.degrees(part, whole)
        pie(c, x, y, 113, float(angle), "%d°" % angle, dark, size=18)


def share_or_count_back(c):
    houses(c, 338)
    for x, (_, part, whole) in zip((160, 440), story.SPRINTERS):
        c.fraction(x - 62, 540, int(story.degrees(part, whole)), 360, 19, RED, 48)
        c.text(x + 40, 540, "× %d = %d" % (whole, part), 22, GREEN, bold=True)
    (one, few, _), (two, more, _) = story.SPRINTERS
    result(c, "%s has %d more sprinters" % (two, more - few),
           "Compare %d sprinters with %d." % (more, few),
           "%s has the bigger share." % one)


# ---- Scatter graphs ----------------------------------------------------

def small_graph(c, box, points, dark=False):
    """No numbers. Every one of these has the same scales."""
    chart = Chart(c, box, (0, 11), (0, 12), dark)
    c.line(chart.left, chart.foot, chart.right, chart.foot, chart.ink, 2)
    c.line(chart.left, chart.top, chart.left, chart.foot, chart.ink, 2)
    chart.crosses(points)
    return chart


def two_patterns(c, top, foot, dark=False):
    for left, points, name in ((56, story.STRONG, "A"), (326, story.WEAK, "B")):
        small_graph(c, (left, top, left + 224, foot), points, dark)
        c.text(left + 112, foot + 45, name, 25, PAPER if dark else GREEN,
               bold=True)


def how_close_back(c):
    two_patterns(c, 180, 450)
    c.text(300, 576, "Both patterns go up. B is steeper.", 20, BLUE)
    result(c, "A is stronger", "The crosses in A follow a line more closely.",
           "Steepness tells you about the slope.")


# (gradient, intercept) of the three lines, and what is wrong with each.
CHOICES = (("A", (Fraction(7, 9), Fraction(29, 9)), "Too high"),
           ("B", None, "Through the middle"),
           ("C", (0, 5), "Too flat"))


def three_lines(c, top, foot, dark=False):
    for i, (name, line, verdict) in enumerate(CHOICES):
        left = 38 + 184 * i
        chart = small_graph(c, (left, top, left + 160, foot), story.MIDDLING, dark)
        chart.trend(line or story.best_line(story.MIDDLING), 1, 10,
                    GOLD if dark else GREEN if line is None else RED)
        c.text(left + 80, foot + 45, name, 24, PAPER if dark else GREEN, bold=True)
        if not dark:
            c.text(left + 80, foot + 108, verdict, 17,
                   GREEN if line is None else RED, 176)


def which_line_back(c):
    three_lines(c, 190, 420)
    result(c, "B fits best", "A good fit needn’t pass through the origin.",
           "Look for crosses on both sides along the line.")


def throws(c, top, foot, dark=False):
    """The data, and the line past them. The tint is where there are data."""
    chart = Chart(c, (76, top, 552, foot), (0, 12), (0, 12), dark)
    if not dark:
        c.box(chart.x(SEEN[0]), top, chart.x(SEEN[1]) - chart.x(SEEN[0]),
              foot - top, "e6f3ea")
    chart.grid(range(13), range(13))
    chart.frame()
    chart.numbers(range(0, 13, 2), range(0, 13, 2))
    chart.titles("Practice hours", "Hits out of 10")
    chart.trend(LINE, *SEEN, GOLD if dark else GREEN, 11)
    chart.crosses(story.THROWS, arm=6.5, width=3)
    return chart


def predicted(hours):
    return LINE[0] * Fraction(hours) + LINE[1]


def too_far_back(c):
    chart = throws(c, 176, 528)
    hours, hits = story.TOO_FAR, predicted(story.TOO_FAR)
    x, y = chart.x(hours), chart.y(hits)
    c.line(x, chart.foot, x, y + 9, RED, 3)
    c.circle(x, y, 9, RED, width=3)
    c.text(x - 82, y + 2, "%d hits?" % hits, 19, RED, bold=True)
    result(c, "%d hits is impossible" % hits,
           "The pattern may change outside the data.",
           "We only saw pupils with %d to %d hours." % SEEN)


# ---- Facts pages -------------------------------------------------------

def read_the_key(c):
    worth, many = story.ENTRIES
    symbols(c, 105, 217, many)
    c.text(300, 325, "One symbol = %d runners" % worth, 21, GREEN)
    # A scale, with every third mark longer.
    for i in range(7):
        x = 95 + i * 69
        c.line(x, 414, x, 446 if i % 3 == 0 else 432, BLUE, 2)
        c.text(x, 473, str(3 * i), 17)
    c.line(95, 414, 509, 414, BLUE, 3)
    c.text(300, 569, "Three spaces from 0 to 9", 20, RED)
    result(c, "9 ÷ 3 = 3 per space", "Count the gaps between the marks.",
           "Half a symbol = %d runners" % (worth // 2))


def starting_point(c):
    both_charts(c)
    c.text(300, 592, "Same numbers in both charts.", 20, BLUE)
    result(c, "Start bars at zero", "A cut axis can exaggerate a difference.",
           "Compare the heights on the right.")


def people_and_angles(c):
    part, whole = story.SLICES
    each = 360 // whole
    pie(c, 300, 306, 160, part * each, "%d°" % (part * each))
    c.text(300, 527, "%d pupils   ×   %d° each   =   360°" % (whole, each), 21,
           BLUE)
    c.text(300, 592, "%d sprinters   ×   %d° each   =   %d°" % (
        part, each, part * each), 21, GREEN)
    result(c, "%d/360 × %d = %d" % (part * each, whole, part),
           "Use the total for this particular chart.",
           "To go back, take the same fraction of the group.")


def share_or_number(c):
    for x, (name, part, whole) in zip((165, 435), story.SPRINTERS):
        c.text(x, 163, name, 24, BLUE, bold=True)
        dots(c, x - 65, 211, [RED] * part + [FAINT] * (whole - part), 6, 26, 9, 32)
        c.text(x, 530, "%d out of %d" % (part, whole), 20, RED, bold=True)
        c.text(x, 588, "%s%%" % number(Fraction(100 * part, whole)), 24, GREEN,
               bold=True)
    (one, *_), (two, *_) = story.SPRINTERS
    result(c, "%s has more sprinters" % two, "The rust dots are the sprinters.",
           "%s has the larger percentage." % one)


def way_and_closeness(c):
    falling = [(a, 11 - b) for a, b in story.STRONG]
    for i, (points, words) in enumerate((
            (story.STRONG, "Strong positive"), (story.WEAK, "Weaker positive"),
            (falling, "Strong negative"), (story.NO_TREND, "No clear trend"))):
        left, foot = 64 + 266 * (i % 2), 308 + 242 * (i // 2)
        small_graph(c, (left, foot - 165, left + 206, foot), points)
        c.text(left + 103, foot + 38, words, 18, BLUE)
    result(c, "One cross = one pair",
           "A link alone cannot tell you the cause.",
           "Direction gives the sign. Closeness gives the strength.")


def read_the_line(c):
    chart = throws(c, 176, 528)
    hours, hits = story.IN_RANGE, predicted(story.IN_RANGE)
    chart.read(hours, hits, RED)
    c.text(chart.x(hours) + 33, chart.y(1), "%s h" % number(hours), 17, RED,
           bold=True)
    c.text(chart.x(1), chart.y(hits) - 16, number(hits), 17, RED, bold=True)
    low = int(hits)
    result(c, "%s hours → about %d or %d hits" % (number(hours), low, low + 1),
           "A pupil might still hit more or fewer targets.",
           "Go up to the line, then across.")


# ---- Which goes where --------------------------------------------------

FRONTS = {
    "symbol_key": symbol_key_front, "cut_axis": cut_axis_front,
    "share_turn": ("%d pupils" % story.ELM[1],
                   "%d chose the relay" % story.ELM[0]),
    "reverse_sector": reverse_sector_front,
    "share_or_count": lambda c: houses(c, 422, True),
    "how_close": lambda c: two_patterns(c, 230, 540, True),
    "which_line": lambda c: three_lines(c, 262, 522, True),
    "too_far": lambda c: throws(c, 218, 578, True),
}
BACKS = {
    "symbol_key": ("What is half a symbol worth?", symbol_key_back),
    "cut_axis": ("Same crowd. Different scale.", cut_axis_back),
    "share_turn": ("One slice per pupil", share_turn_back),
    "reverse_sector": ("What fraction of a turn?", reverse_sector_back),
    "share_or_count": ("A bigger slice of what?", share_or_count_back),
    "how_close": ("How close are the crosses?", how_close_back),
    "which_line": ("Follow the trend", which_line_back),
    "too_far": ("Can you score 11 out of 10?", too_far_back),
}
SECOND = {}
PAGES = {
    "read_the_key": read_the_key, "starting_point": starting_point,
    "people_and_angles": people_and_angles, "share_or_number": share_or_number,
    "way_and_closeness": way_and_closeness, "read_the_line": read_the_line,
}


def front(canvas, card):
    question_page(canvas, card, FRONTS[card.key])

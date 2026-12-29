"""The three sets of data behind the Statistics cards and facts pages.

Role: plan · Part of: questionbank/teaching_cards · Pure

    RACE DAY      80 runners. Histograms, cumulative frequency, box plots
    SPORTS DAY    a school's houses. Charts, pie charts, scatter graphs
    BOOK CLUB     12 pupils, a club of 48, a school of 240. Averages, tables,
                  sampling

A story runs through three ladders, so its numbers are here once. Every total,
density and quartile is worked out from them, by the functions below. Change a
number here and the cards, the facts pages and the checks all follow.

All of it is made up.
"""

from collections import Counter
from fractions import Fraction
from statistics import median

# ---- Race Day ----------------------------------------------------------

# Finish times in minutes, in order. No two are the same.
RACE_A = (
    17.0, 17.4, 17.8, 18.2, 18.6, 19.0, 19.4, 19.8, 20.1, 20.31, 20.52, 20.73,
    20.94, 21.15, 21.35, 21.56, 21.77, 21.98, 22.19, 22.4, 22.6, 22.72, 22.84,
    22.95, 23.07, 23.19, 23.31, 23.43, 23.55, 23.66, 23.78, 23.9, 24.1, 24.29,
    24.47, 24.66, 24.84, 25.03, 25.21, 25.4, 25.6, 25.88, 26.16, 26.44, 26.72,
    27.0, 27.28, 27.56, 27.84, 28.12, 28.4, 28.68, 28.96, 29.24, 29.52, 29.8,
    30.2, 30.6, 31.0, 31.4, 31.6, 32.09, 32.59, 33.08, 33.58, 34.07, 34.57,
    35.06, 35.56, 36.05, 36.55, 37.04, 37.54, 38.03, 38.53, 39.02, 39.52, 40.01,
    40.51, 41.0)
RACE_ENDS = (16, 20, 24, 30, 42)     # each class holds its start, not its end
RACE_B = (18, 23, 27, 29, 38)        # another race, already summarised
RACE_B_BAR = (24, 30, 48)            # and one of its classes: start, end, count
TILES = ((2, 12), (4, 6), (8, 3))    # columns and rows. The same 24 runners
PART_OF_BAR = (24, 27)               # minutes
READ_UP = 28                         # minutes, to a number of runners
READ_ACROSS = 70                     # runners, to a time


def classes(values, ends):
    """((start, end, how many), ...). A value on an edge starts a class."""
    return tuple((a, b, sum(a <= value < b for value in values))
                 for a, b in zip(ends, ends[1:]))


def density(row):
    start, end, count = row
    return Fraction(count, end - start)


def running(rows):
    """((time, how many are under it), ...), from the start of the first."""
    points, total = [(rows[0][0], 0)], 0
    for _, end, count in rows:
        total += count
        points.append((end, total))
    return tuple(points)


def read_up(points, value):
    """How many are under this value, on the straight lines between points."""
    for (a, low), (b, high) in zip(points, points[1:]):
        if a <= value <= b:
            return low + Fraction(high - low) * Fraction(value - a) / (b - a)
    raise ValueError("%s is off the graph" % value)


def read_across(points, count):
    """The value that this many are under."""
    return read_up(tuple((low, a) for a, low in points), count)


def five_numbers(values):
    """Smallest, lower quartile, median, upper quartile, largest. A median in
    the list is in neither half, as the Box plots ladder teaches it."""
    values = sorted(values)
    half = len(values) // 2
    return (values[0], median(values[:half]), median(values),
            median(values[-half:]), values[-1])


RACE = classes(RACE_A, RACE_ENDS)
RACE_POINTS = running(RACE)
RACE_FIVE = tuple(float("%g" % value) for value in five_numbers(RACE_A))


# ---- Sports Day --------------------------------------------------------

ENTRIES = (6, Fraction(7, 2))        # runners for one symbol, and symbols
CROWD = (56, 60, 52)                 # Friday, Saturday, where the axis starts
ELM = (7, 18)                        # chose the relay, out of the house
PINE = (120, 42)                     # degrees, out of this many pupils
SPRINTERS = (("Oak", 6, 16), ("Ash", 13, 52))
SLICES = (9, 24)                     # sprinters, out of a house with 15° each
STRONG = ((1, 3.67), (2, 3.65), (3, 4.45), (4, 4.7), (5, 5.43), (6, 5.49),
          (7, 6.29), (8, 6.55), (9, 6.83), (10, 7.7))
MIDDLING = ((1, 1.6), (2, 1.18), (3, 3.56), (4, 2.43), (5, 4.31), (6, 3.89),
            (7, 6.57), (8, 5.64), (9, 7.92), (10, 7.9))
WEAK = tuple(enumerate((2, 5, 1, 7, 4, 8, 3, 10, 7, 11), 1))
NO_TREND = tuple(enumerate((7, 2, 9, 4, 6, 6, 4, 9, 2, 7), 1))
THROWS = ((2, 3), (3, 5), (3, 3), (4, 5), (5, 7), (5, 5), (6, 7), (7, 7),
          (7, 9), (8, 9))            # hours of practice, hits out of ten
TOO_FAR = 10                         # hours
IN_RANGE = Fraction(9, 2)            # hours


def degrees(part, whole):
    return Fraction(360 * part, whole)


def best_line(points):
    """(gradient, intercept) of the least squares line."""
    points = [tuple(map(Fraction, map(str, point))) for point in points]
    count = len(points)
    x, y = (sum(values) / count for values in zip(*points))
    slope = (sum((a - x) * (b - y) for a, b in points)
             / sum((a - x) ** 2 for a, _ in points))
    return slope, y - slope * x


# ---- Book Club ---------------------------------------------------------

BOOKS = (4, 2, 1, 7, 4, 0, 4, 2, 5, 1, 2, 4)     # as the 12 pupils said them
SMALL_GROUP = (8, 1, 3, 6, 2, 4)
READERS = ((4, 1), (8, 4))           # the same 12 in two groups: pupils, mean
MISSING = ((3, 5, 8, 4), 5, 6)       # known answers, pupils, mean
HOLIDAY = ((0, 2), (1, 5), (2, 6), (3, 7))       # books, and how many pupils
YEARS = (("Year 7", 7, 5), ("Year 8", 9, 3))     # chose fiction, chose other
BOOK_ENDS = (0, 2, 4, 6, 8)
CLUB = (("7", 24), ("8", 16), ("9", 8))
PLACES = 12
START = 3                            # the first name in the systematic sample
SCHOOL = 240
KEEN = ((1, 2, 3, 4, 5), (1, 2, 3, 4, 25))       # one reader changes
JOINS = (6, 5, 12)                   # readers, their mean, and one more's books
RANDOM_PICK = (2, 4, 9, 15, 16, 18, 23, 26, 35, 39, 41, 47)
SAID_YES = (15, 24)                  # of a random sample of the school


def table(values):
    """((value, how many), ...), smallest first."""
    return tuple(sorted(Counter(values).items()))


def midpoint_total(rows):
    return sum(Fraction(a + b, 2) * count for a, b, count in rows)


def systematic(size, places, start):
    step = size // places
    return tuple(range(start, size + 1, step))


BOOK_CLASSES = classes(BOOKS, BOOK_ENDS)

"""Box plots v1: what five numbers keep, and what they hide.

Role: generate · Part of: questionbank/statistics · Pure

All 14 stages, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/STATS_BOX.txt. Quartiles of a list are the medians of its two
halves, without a lone middle value: five_numbers() in statistics_work.py.
Whiskers always reach the smallest and largest values. Queue R is the queue in
Histograms and Cumulative frequency.
"""

from functools import partial

from . import box_plan as plan
from . import ladder_kit
from .cumulative import differing, graph
from .probability_work import chosen, need, pick
from .statistics_work import (
    above, asker, box_scale, boxes, cards, five_numbers, given, halves,
    joined, listed, median, num, ordinal, quartiles, scale, simplest, table,
    together)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)
NAMES = ("Smallest", "Lower quartile", "Median", "Upper quartile", "Largest")
TIME = "Time (minutes)"


# ---- Summaries -------------------------------------------------------

def spread(five):
    """The interquartile range."""
    return five[3] - five[1]


def reach(five):
    """The range."""
    return five[4] - five[0]


def one_box(axis, five=None, look="a", **options):
    return boxes(axis, ("", five, look), **options)


def described(five):
    """The five values of a drawing, in words for the key."""
    return "Marks at " + joined(num(v) for v in five)


def summary(rng, low, gaps):
    """Five whole numbers, with each gap drawn from its own (least, most)."""
    values = [rng.randint(*low)]
    for gap in gaps:
        values.append(values[-1] + rng.randint(*gap))
    return tuple(values)


def middle_pair(values, name="values"):
    """How the median of an even list is found."""
    size = len(values) // 2
    a, b = values[size - 1:size + 1]
    return "The middle %s are %s and %s, and (%s + %s) ÷ 2 = %s." % (
        name, num(a), num(b), num(a), num(b), num(median(values)))


# ---- A. Establish meaning --------------------------------------------

def find_middle(rng):
    scores = chosen(rng, (1, 2, 3, 5, 7, 8, 9, 11, 14, 18, 20),
                    lambda r: tuple(sorted(r.sample(
                        range(1, 25), r.choice((7, 11, 11, 15))))))
    size = len(scores)
    lower, upper = halves(scores)
    seen = above(cards(scores))
    return [
        question("middle_place", "There are %d scores. What is the position of "
                 "the middle score?" % size, ordinal(size // 2 + 1),
                 ["There are %d scores on each side of it." % (size // 2)],
                 figure=seen),
        question("list_median", "What is the median score?",
                 num(median(scores)),
                 ["It is the %s score." % ordinal(size // 2 + 1)],
                 figure=seen),
        question("two_halves", "Leave out the median. Write the scores in the "
                 "lower half and in the upper half.",
                 "Lower: %s. Upper: %s." % (listed(lower), listed(upper)),
                 ["There are %d scores in each half." % len(lower)],
                 figure=seen),
        question("half_medians", "What is the median of each half?",
                 "%s and %s" % (num(median(lower)), num(median(upper))),
                 ["These are the lower quartile and the upper quartile."],
                 figure=seen)]


LENGTHS = (("throws", "distances", "metres", "m"),
           ("ribbons", "lengths", "centimetres", "cm"),
           ("parcels", "masses", "kilograms", "kg"))


def even_lists(rng):
    things, measure, unit, short = pick(rng, LENGTHS[0], LENGTHS)
    values = chosen(rng, (2, 4, 5, 7, 9, 11, 12, 14), lambda r: tuple(
        sorted(r.sample(range(1, 21), r.choice((8, 8, 12))))))
    lower, upper = halves(values)
    five = five_numbers(values)
    need(any(v.denominator == 2 for v in five))
    seen = above(together(
        given("The cards show the %s of some %s, in %s." % (measure, things,
                                                            unit)),
        cards(values)))
    return [
        question("list_median", "What is the median?",
                 "%s %s" % (num(five[2]), short), [middle_pair(values)],
                 figure=seen),
        question("lower_quartile", "What is the lower quartile?",
                 "%s %s" % (num(five[1]), short),
                 ["The lower half is %s." % listed(lower),
                  middle_pair(lower)], figure=seen),
        question("upper_quartile", "What is the upper quartile?",
                 "%s %s" % (num(five[3]), short),
                 ["The upper half is %s." % listed(upper),
                  middle_pair(upper)], figure=seen),
        question("five_numbers", "Write the smallest value, the lower "
                 "quartile, the median, the upper quartile and the largest "
                 "value.", listed(five) + " " + short,
                 ["These five values make a box plot."], figure=seen)]


def queue(seed):
    """(times, edges, counts) for 40 people whose five values are well apart,
    both from the list and from the graph."""
    turn = 0
    while True:
        case = times, edges, counts = differing(seed + 1000 * turn if seed
                                                else 0)
        true = five_numbers(times)
        guess = (true[0], *quartiles(edges, counts), true[4])
        if all(b - a >= 1 for five in (true, guess)
               for a, b in zip(five, five[1:])):
            return case
        turn += 1


def longer_list(case, rng):
    times = case[0]
    lower, upper = halves(times)
    five = five_numbers(times)
    pair = lambda part, first: "The %s and %s times are %d and %d." % (
        ordinal(first), ordinal(first + 1), *part[9:11])
    seen = above(cards(times, columns=10))
    return [
        question("list_median", "What is the median time?",
                 "%s minutes" % num(five[2]),
                 ["The 20th and 21st times are %d and %d." % tuple(
                     times[19:21])], figure=seen),
        question("both_quartiles", "What are the lower quartile and the upper "
                 "quartile?", "%s and %s minutes" % (num(five[1]),
                                                     num(five[3])),
                 [pair(lower, 10), pair(upper, 30)], figure=seen),
        question("list_range", "What is the range?",
                 "%s minutes" % num(reach(five)),
                 ["%s − %s = %s" % (num(five[4]), num(five[0]),
                                    num(reach(five)))], figure=seen),
        question("list_iqr", "What is the interquartile range?",
                 "%s minutes" % num(spread(five)),
                 ["%s − %s = %s" % (num(five[3]), num(five[1]),
                                    num(spread(five)))], figure=seen)]


def build_a_box(case, rng):
    five = five_numbers(case[0])
    axis = box_scale(TIME, five)
    a, b, c, d, e = (num(v) for v in five)
    seen = above(together(table([NAMES, [num(v) for v in five]]),
                          one_box(axis)))
    stage = lambda *parts: one_box(axis, five, show=parts)
    return [
        question("mark_ends", "Draw a short line at the smallest value and at "
                 "the largest value.", "Lines at %s and %s" % (a, e),
                 figure=seen, worked=stage("ends")),
        question("draw_box", "Draw a box from the lower quartile to the upper "
                 "quartile.", "A box from %s to %s" % (b, d),
                 figure=seen, worked=stage("ends", "box")),
        question("mark_median", "Draw a line across the box at the median.",
                 "A line at %s" % c, figure=seen,
                 worked=stage("ends", "box", "median")),
        question("draw_whiskers", "Join each side of the box to the nearest "
                 "short line.",
                 "Lines from %s to %s and from %s to %s" % (a, b, d, e),
                 figure=seen, worked=one_box(axis, five))]


# ---- B. Construct and interpret --------------------------------------

# (what the plot shows, axis title, question about the ends, answer pattern)
READINGS = (
    ("the hourly pay of some workers", "Hourly pay (£)",
     "What are the lowest and highest rates of pay?", "£%s"),
    ("the heights of some plants", "Height (cm)",
     "What are the smallest and largest heights?", "%s cm"),
    ("the masses of some dogs", "Mass (kg)",
     "What are the smallest and largest masses?", "%s kg"),
    ("the ages of some players", "Age (years)",
     "What are the youngest and oldest ages?", "%s years"),
)


def read_box(rng):
    words, title, ends, unit = pick(rng, READINGS[0], READINGS)
    five = chosen(rng, (8, 10, 13, 18, 25), lambda r: summary(
        r, (8, 20), ((2, 5), (2, 6), (2, 6), (3, 8))))
    need(five[2] - five[1] != five[3] - five[2])
    seen = above(together(given("The box plot shows %s." % words),
                          one_box(box_scale(title, five), five)))
    a, b, c, d, e = five
    return [
        question("read_ends", ends, "%s and %s" % (unit % a, unit % e),
                 ["Read the two ends of the plot."], figure=seen),
        question("read_median", "What is the median?", unit % c,
                 ["Read the line inside the box."], figure=seen),
        question("read_iqr", "What is the interquartile range?",
                 unit % spread(five),
                 ["%d − %d = %d" % (d, b, d - b)], figure=seen),
        question("read_range", "What is the range?", unit % reach(five),
                 ["%d − %d = %d" % (e, a, e - a)], figure=seen)]


GROWN = (("leaves", "lengths", "Length (cm)", "cm", "shorter"),
         ("plants", "heights", "Height (cm)", "cm", "shorter"),
         ("fish", "masses", "Mass (kg)", "kg", "lighter"))


def width_and_count(rng):
    things, measure, title, unit, less = pick(rng, GROWN[0], GROWN)
    total = pick(rng, 80, (40, 60, 80, 100, 120))
    five = chosen(rng, (1, 3, 4, 10, 12), lambda r: summary(
        r, (1, 5), r.choice((((2, 3), (1, 2), (5, 8), (2, 3)),
                             ((2, 3), (5, 8), (1, 2), (2, 3))))))
    gaps = [b - a for a, b in zip(five, five[1:])]
    wide = gaps.index(max(gaps))
    first, second = five[:2], five[wide:wide + 2]
    cut = second[0] + gaps[wide] // 2
    part = lambda ends: "from %d %s to %d %s" % (ends[0], unit, ends[1],
                                                 unit)
    seen = above(together(
        given("The box plot shows the %s of %d %s. No two are equal." % (
            measure, total, things)),
        one_box(box_scale(title, five), five)))
    count = lambda ends, words: question(
        "quarter_count", "About how many %s have %s %s?" % (
            things, measure, part(ends)),
        total // 4, [words, "%d ÷ 4 = %d" % (total, total // 4)],
        figure=seen)
    return [
        count(first, "This is one of the four parts."),
        count(second, "This is also one of the four parts."),
        question("wider_part", "Where are the %s more spread out: %s, or %s?"
                 % (measure, part(first), part(second)),
                 part(second)[0].upper() + part(second)[1:],
                 ["This part is %d %s wide. The other part is %d %s wide." % (
                     gaps[wide], unit, gaps[0], unit),
                  "Each part has about %d %s." % (total // 4, things)],
                 figure=seen),
        question("exact_count", "Can you tell exactly how many %s are %s than "
                 "%d %s? Explain." % (things, less, cut, unit), "No",
                 ["%d %s is inside one part. The plot does not show how the "
                  "%s are spread inside it." % (cut, unit, measure)],
                 figure=seen)]


def extreme_value(rng):
    scores, new = chosen(rng, ((2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12), 62),
                         lambda r: (tuple(sorted(r.sample(range(2, 20), 11))),
                                    r.randint(45, 75)))
    changed = scores[:-1] + (new,)
    old_five, new_five = five_numbers(scores), five_numbers(changed)
    old, middle = scores[-1], num(old_five[2])
    seen = above(together(
        given("The largest score is changed from %d to %d." % (old, new)),
        cards(scores)))
    size = num(spread(old_five))
    return [
        question("list_range", "What is the range before the change?",
                 num(reach(old_five)),
                 ["%d − %d = %d" % (old, scores[0], old - scores[0])],
                 figure=seen),
        question("list_range", "What is the range after the change?",
                 num(reach(new_five)),
                 ["%d − %d = %d" % (new, scores[0], new - scores[0])],
                 figure=seen),
        question("same_median", "What is the median before the change, and "
                 "after it?", "%s and %s" % (middle, middle),
                 ["The 6th score does not change."], figure=seen),
        question("same_iqr", "What is the interquartile range before the "
                 "change, and after it?", "%s and %s" % (size, size),
                 ["The quartiles are still %s and %s." % (
                     num(old_five[1]), num(old_five[3]))], figure=seen,
                 worked=boxes(box_scale("Score", old_five, new_five),
                              ("Before", old_five, "a"),
                              ("After", new_five, "b")))]


def disagreeing(first, second):
    """The box with the smaller IQR does not have the smaller range."""
    a, b = spread(first) - spread(second), reach(first) - reach(second)
    need(abs(a) >= 2 and a * b < 0 and first[2] != second[2]
         and first[0] != second[0])
    return first, second


def two_races(rng):
    people = pick(rng, "runner", ("runner", "swimmer", "skater"))
    make = lambda r: summary(r, (44, 50), ((1, 5), (1, 5), (1, 5), (1, 6)))
    a, b = chosen(rng, ((48, 50, 52, 54, 60), (47, 49, 51, 56, 58)),
                  lambda r: disagreeing(make(r), make(r)))
    axis = box_scale("Time (seconds)", a, b)
    seen = above(together(
        given("The box plots show the times of the %ss in two races." % people),
        boxes(axis, ("Race A", a, "a"), ("Race B", b, "b"))))
    less = lambda x, y: "Race " + "AB"[y < x]
    gap = abs(a[2] - b[2])
    working = lambda i, j: ["A: %d − %d = %d" % (a[i], a[j], a[i] - a[j]),
                            "B: %d − %d = %d" % (b[i], b[j], b[i] - b[j])]
    return [
        question("faster_median", "Which race has the faster median time? By "
                 "how many seconds?", "%s, by %d second%s" % (
                     less(a[2], b[2]), gap, "s" * (gap > 1)),
                 ["The medians are A %d seconds and B %d seconds." % (
                     a[2], b[2])], figure=seen),
        question("smaller_iqr", "Which race has the smaller interquartile "
                 "range?", less(spread(a), spread(b)), working(3, 1),
                 figure=seen),
        question("smaller_range", "Which race has the smaller range?",
                 less(reach(a), reach(b)), working(4, 0), figure=seen),
        question("fastest", "Which race did the fastest %s take part in?"
                 % people,
                 less(a[0], b[0]),
                 ["The fastest times are A %d seconds and B %d seconds." % (
                     a[0], b[0])], figure=seen)]


# ---- C. Reason and challenge -----------------------------------------

def hidden_information(rng):
    five = chosen(rng, (1, 3, 6, 9, 11), lambda r: summary(
        r, (1, 6), ((2, 4), (3, 5), (3, 5), (2, 4))))
    a, b, c, d, e = five
    # Ranks 1, 3, 6, 9 and 11 are fixed. The others go just after them.
    scores = [a, a + 1, b, b + 1, b + 2, c, c + 1, c + 2, d, d + 1, e]
    rise = b - scores[1]
    need(five_numbers(scores) == five and rise > 0)
    seen = above(together(
        given("The box plot shows 11 scores. They are whole numbers."),
        one_box(box_scale("Score", five), five)))
    return [
        question("fitting_list", "Write 11 scores that fit this box plot.",
                 "For example, " + listed(scores),
                 ["In order, the 1st, 3rd, 6th, 9th and 11th scores must be "
                  + joined(five) + "."], figure=seen),
        question("keep_plot", "Change one score in your list, but keep the "
                 "same box plot. Which score do you change?",
                 "For example, change %d to %d." % (scores[1], b),
                 ["Do not change the 1st, 3rd, 6th, 9th or 11th score."],
                 figure=seen),
        question("mean_moves", "Two lists of scores have the same box plot. Must "
                 "they have the same mean?", "No",
                 ["Changing %d to %d adds %d to the total, so the mean goes up "
                  "by %s." % (scores[1], b, rise, simplest(rise, 11))],
                 figure=seen),
        question("mode_hidden", "Can you read the mode from a box plot? "
                 "Explain.", "No",
                 ["It does not show how many times each score happens."],
                 figure=seen)]


def from_graph(case, rng):
    times, edges, counts = case
    low, high = times[0], times[-1]
    reads = quartiles(edges, counts)
    five = (low, *reads, high)
    axis = box_scale(TIME, five_numbers(times), five)
    minutes = lambda n: "%d minute%s" % (n, "s" * (n != 1))
    lines = (given("The graph shows how long 40 people waited.",
                   "The shortest wait was %s and the longest was %s." % (
                       minutes(low), minutes(high))),
             graph(edges, counts, tall=205))
    seen = above(together(*lines, one_box(axis)))
    alone = above(together(*lines))
    return [
        question("graph_quartiles", "Estimate the lower quartile, the median "
                 "and the upper quartile.",
                 joined(num(v) for v in reads) + " minutes",
                 ["Go across from 10, 20 and 30 to the graph, then down."],
                 figure=seen, worked=graph(edges, counts, guides=list(zip(
                     reads, (10, 20, 30))))),
        question("draw_plot", "Draw a box plot of the waiting times.",
                 described(five), figure=seen, worked=one_box(axis, five)),
        question("class_limits", "Why does the box plot not go from %d to %d?"
                 % (edges[0], edges[-1]),
                 "%d and %d are class limits. They are not waiting times." % (
                     edges[0], edges[-1]),
                 ["The times go from %d to %d minutes." % (low, high)],
                 figure=alone),
        question("certain_quartiles", "Are these quartiles certain to be the "
                 "exact quartiles? Explain.", "No",
                 ["The graph assumes that the times in each class are spread "
                  "evenly."], figure=alone)]


def repeated_values(rng):
    def make(r):
        first = r.randint(1, 2)
        middle = first + r.randint(1, 4)
        below = [r.randint(1, middle - 1) for _ in range(first)]
        rest = r.sample(range(middle + 1, middle + 10), 5 - r.randint(0, 1))
        same = 11 - first - len(rest)
        return tuple(sorted(below + [middle] * same + rest))
    scores = chosen(rng, (1, 2, 2, 2, 2, 2, 3, 4, 5, 6, 7), make)
    five = five_numbers(scores)
    need(five[1] == five[2] and five[3] > five[2] + 1 and five[4] > five[3])
    middle, under = five[2], sum(s < five[2] for s in scores)
    axis = box_scale("Score", five)
    seen = above(together(cards(scores), one_box(axis)))
    alone = above(cards(scores))
    return [
        question("list_median", "What is the median of the 11 scores?",
                 num(middle), ["It is the 6th score."], figure=seen),
        question("below_median", "How many scores are less than the median?",
                 under, ["%s less than %s." % (
                     "Only 1 score is" if under == 1 else
                     "Only %d scores are" % under, num(middle))],
                 figure=alone),
        question("draw_plot", "Draw a box plot of these scores.",
                 described(five),
                 ["The lower quartile and the median are equal, so the median "
                  "is one side of the box."], figure=seen,
                 worked=one_box(axis, five)),
        question("tied_half", "A pupil says, “Half of these scores are less "
                 "than the median.” Explain why this is wrong.",
                 "Several scores are equal to the median.",
                 ["Only %d of the 11 scores %s less than %s." % (
                     under, "is" if under == 1 else "are", num(middle))],
                 figure=alone)]


WORK = (("A garage", "repair jobs", "jobs"),
        ("A restaurant", "orders", "orders"),
        ("A warehouse", "deliveries", "deliveries"))


def two_shifts(rng):
    place, things, short = pick(rng, WORK[0], WORK)

    def make(r):
        day = tuple(sorted(r.randint(4, 18) for _ in range(11)))
        night = summary(r, (3, 8), ((1, 4), (1, 5), (1, 5), (1, 4)))
        five = five_numbers(day)
        need(all(b > a for a, b in zip(five, five[1:])))
        need(five[2] != night[2] and abs(spread(five) - spread(night)) >= 2)
        quick, slow = sorted((five, night), key=lambda f: f[2])
        need(quick[4] > slow[0])
        return day, night
    day, night = chosen(rng, ((6, 7, 8, 8, 9, 10, 11, 12, 12, 14, 17),
                              (5, 7, 9, 14, 16)), make)
    five = five_numbers(day)
    axis = box_scale(TIME, five, night)
    seen = above(together(
        given("%s times some %s." % (place, things),
              "The cards show the day times, in minutes."),
        cards(day), boxes(axis, ("Day", None, "a"), ("Night", night, "b"))))
    names = ("day", "night") if five[2] < night[2] else ("night", "day")
    quick, slow = (five, night) if names[0] == "day" else (night, five)
    steady = "day" if spread(five) < spread(night) else "night"
    return [
        question("draw_plot", "Draw a box plot for the day times.",
                 described(five), figure=seen,
                 worked=boxes(axis, ("Day", five, "a"),
                              ("Night", night, "b"))),
        question("compare_typical", "Compare the typical times. Use the "
                 "medians.", "The %s %s were usually quicker." % (names[0],
                                                                  short),
                 ["The medians are day %s minutes and night %s minutes." % (
                     num(five[2]), num(night[2]))], figure=seen),
        question("compare_spread", "Compare how much the times vary. Use the "
                 "interquartile ranges.",
                 "The %s times vary less." % steady,
                 ["Day: %s − %s = %s" % (num(five[3]), num(five[1]),
                                         num(spread(five))),
                  "Night: %s − %s = %s" % (num(night[3]), num(night[1]),
                                           num(spread(night)))],
                 figure=seen),
        question("every_one", "A worker says, “Each of the %s %s was quicker "
                 "than all of the %s %s.” Is this true? Give evidence." % (
                     names[0], short, names[1], short), "No",
                 ["The slowest %s time is %s minutes. The quickest %s time is "
                  "%s minutes." % (names[0], num(quick[4]), names[1],
                                   num(slow[0]))], figure=seen)]


# ---- D. Independent practice -----------------------------------------

ANIMALS = (("goats", "goat"), ("dogs", "dog"), ("lambs", "lamb"),
           ("sheep", "sheep"))


def practice_one(rng):
    """Marks sit on the lines of a scale that has only two numbers."""
    many, each = pick(rng, ANIMALS[0], ANIMALS)
    size, low, places = chosen(rng, (2, 15, (0, 3, 5, 9, 12)), lambda r: (
        r.choice((2, 3, 4, 5)), r.randint(11, 30), summary(
            r, (0, 0), ((1, 4), (2, 4), (2, 4), (2, 4)))))
    five = tuple(low + size * p for p in places)
    later = tuple(v + size for v in five)
    axis = dict(scale("Mass (kg)", later[4] + size, size, low=low - size),
                only=[float(five[0]), float(five[2])])
    words = given("The box plot shows the masses of some %s." % many,
                  "The lines on the scale are equally spaced.")
    alone = above(together(words, one_box(axis, five)))
    seen = above(together(words, boxes(axis, ("Now", five, "a"),
                                       ("Later", None, "b"))))
    gap, above_middle = places[2], places[4] - places[2]
    return [
        question("hidden_scale", "Find the largest mass.", "%d kg" % five[4],
                 ["%d spaces are %d − %d = %d kg, so one space is %d kg." % (
                     gap, five[2], five[0], five[2] - five[0], size),
                  "%d + %d × %d = %d" % (five[2], above_middle, size,
                                         five[4])], figure=seen),
        question("read_iqr", "Find the interquartile range.",
                 "%d kg" % spread(five),
                 ["%d − %d = %d" % (five[3], five[1], spread(five))],
                 figure=alone),
        question("draw_plot", "Later, each %s is %d kg heavier. Draw the new box "
                 "plot." % (each, size), described(later),
                 ["Every mark moves %d kg to the right." % size], figure=seen,
                 worked=boxes(axis, ("Now", five, "a"),
                              ("Later", later, "b"))),
        question("shifted_range", "Later, each %s is %d kg heavier. What happens "
                 "to the range? Explain." % (each, size), "It stays the same.",
                 ["Both ends move by %d kg." % size,
                  "%d − %d = %d" % (later[4], later[0], reach(later))],
                 figure=alone)]


SOLD = (("batteries", "hours"), ("candles", "hours"), ("tyres", "months"))


def practice_two(rng):
    things, unit = pick(rng, SOLD[0], SOLD)

    def make(r):
        x, y = (summary(r, (8, 16), ((4, 11), (2, 8), (2, 8), (2, 7)))
                for _ in "xy")
        need(abs(x[2] - y[2]) >= 2 and abs(spread(x) - spread(y)) >= 2
             and (x[2] - y[2]) * (spread(x) - spread(y)) > 0
             and reach(x) != reach(y))
        return x, y
    x, y = chosen(rng, ((10, 20, 24, 29, 35), (8, 19, 27, 30, 32)), make)
    seen = above(together(
        given("The box plots show how long %s from two suppliers last." %
              things),
        boxes(box_scale("Time (%s)" % unit, x, y), ("X", x, "a"),
              ("Y", y, "b"))))
    both = lambda value: ["X: %d − %d = %d" % (*value(x), value(x)[0]
                                               - value(x)[1]),
                          "Y: %d − %d = %d" % (*value(y), value(y)[0]
                                               - value(y)[1])]
    return [
        question("longer_life", "Which supplier’s %s usually last longer? Give "
                 "evidence." % things, "Supplier " + "XY"[y[2] > x[2]],
                 ["The medians are X %d %s and Y %d %s." % (x[2], unit, y[2],
                                                            unit)],
                 figure=seen),
        question("more_consistent", "Which supplier’s %s are more consistent? "
                 "Use the interquartile ranges." % things,
                 "Supplier " + "XY"[spread(y) < spread(x)],
                 both(lambda f: (f[3], f[1])), figure=seen),
        question("combined_mean", "Can you work out the mean time for all of the "
                 "%s together? Explain." % things, "No",
                 ["The box plots do not show the total time or the number of "
                  "%s." % things], figure=seen),
        question("same_range", "A customer says, “Both box plots have the same "
                 "range.” Is this correct? Show your working.", "No",
                 both(lambda f: (f[4], f[0])), figure=seen)]


# ---- The ladder ------------------------------------------------------

def sections(seed):
    case = queue(seed)
    builders = (
        find_middle, even_lists, partial(longer_list, case),
        partial(build_a_box, case), read_box, width_and_count, extreme_value,
        two_races, hidden_information, partial(from_graph, case),
        repeated_values, two_shifts, practice_one, practice_two)
    yield from ladder_kit.vary("statistics.box", builders, plan.STAGES, seed,
                               plan.expected_form, attempts=20000)

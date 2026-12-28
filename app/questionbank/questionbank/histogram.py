"""Histograms v1: area is frequency, and height is only a rate.

Role: generate · Part of: questionbank/statistics · Pure

All 16 stages, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/STATS_HISTOGRAM.txt. The queues R and S, which Cumulative
frequency and Box plots also use, are service() and second_service() in
statistics_work.py. Heights stay exact Fractions, and every height that a
student must read is on a grid line.
"""

from fractions import Fraction as F
from functools import partial

from . import ladder_kit
from . import histogram_plan as plan
from .probability_work import chosen, need, pick
from .statistics_work import (
    above, asker, classes, densities, finite, given, histogram,
    joined, listed, middles, num, panels, rounded, scale, second_service,
    service, table, tiles, together)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)
READING = 235                # height of a histogram that is only read
DENSITY = "Frequency density"


def plus(values):
    return " + ".join(num(v) for v in values)


def ordinary(value):
    return F(value).denominator == 1


def up_axis(top, title=DENSITY, minor=F(1, 2)):
    """A vertical scale with a grid line at every height that is used."""
    step = 2 * minor
    return scale(title, step * (F(top) // step + 1), step, minor)


def time_axis(edges, title="Time (minutes)"):
    """Labels close enough to read every class boundary."""
    if all(e % 5 == 0 for e in edges):
        step = 5
    elif all(e % 4 == 0 for e in edges):
        step = 4
    else:
        step = 2
    return scale(title, edges[-1], step, 1, edges[0])


def below(edges, counts, cut):
    """How many are below cut, if every class is evenly spread."""
    found = F(0)
    for a, b, count in zip(edges, edges[1:], counts):
        if cut >= b:
            found += count
        elif cut > a:
            found += count * (F(cut) - a) / (b - a)
    return found


def certain_and_possible(edges, counts, cut):
    """The fewest and the most that could be below cut."""
    fewest = sum(c for b, c in zip(edges[1:], counts) if b <= cut)
    most = sum(c for a, c in zip(edges, counts) if a < cut)
    return fewest, most


def pieces(edges, heights, low, high):
    """[(width, height)] of the parts of bars between two values."""
    found = []
    for a, b, h in zip(edges, edges[1:], heights):
        left, right = max(a, low), min(b, high)
        if left < right:
            found.append((right - left, h))
    return found


def area_steps(parts):
    """2 × 3 + 8 × 2 + 2 × 1 = 24"""
    return "%s = %s" % (" + ".join("%s × %s" % (num(w), num(h))
                                   for w, h in parts),
                        num(sum(w * h for w, h in parts)))


def shaded(edges, heights, low, high):
    return [(max(a, low), min(b, high), h)
            for a, b, h in zip(edges, edges[1:], heights)
            if max(a, low) < min(b, high)]


# ---- A. Establish meaning --------------------------------------------

def one_tile_each(rng):
    first, second = chosen(rng, ((2, 6), (4, 3)), lambda r: (
        lambda n: tuple(r.sample([(w, n // w) for w in range(2, n // 2 + 1)
                                  if n % w == 0 and 2 <= n // w <= 8
                                  and w <= 9], 2)))(
            r.choice((12, 16, 18, 20, 24, 28, 30, 32, 36, 40))))
    total = first[0] * first[1]
    need(first[1] != second[1])
    seen = above(tiles(("A", *first), ("B", *second)))
    taller = "A" if first[1] > second[1] else "B"
    count = lambda name, shape: question(
        "count_tiles", "How many runners does rectangle %s show?" % name,
        total, ["%d × %d = %d" % (*shape, total)], figure=seen)
    return [
        count("A", first), count("B", second),
        question("taller_shape", "Which rectangle is taller?", taller,
                 ["Its height is %d tiles. The other height is %d tiles." % (
                     max(first[1], second[1]), min(first[1], second[1]))],
                 figure=seen),
        question("equal_area", "Which rectangle shows more runners? Explain.",
                 "Neither",
                 ["They have the same area, so they show the same number."],
                 figure=seen)]


def height_misleads(rng):
    a, b, h, k = chosen(rng, (2, 8, 5, 2), lambda r: (
        lambda w: (w, w + r.randint(3, 8), r.randint(3, 6),
                   r.randint(1, 3)))(r.randint(1, 3)))
    one, two = a * h, (b - a) * k
    need(b <= 10 and h > k and two > one)
    names = classes((0, a, b), "t")
    seen = above(histogram((0, a, b), (h, k), scale("Time, t (minutes)", 10,
                                                    1),
                           scale("Runners per minute", 6, 1), tall=READING))
    return [
        question("taller_bar", "Which bar is taller, the first or the "
                 "second?", "The first",
                 ["Its height is %d. The other height is %d." % (h, k)],
                 figure=seen),
        question("bar_frequency", "How many runners does the first bar show?",
                 one, ["%d × %d = %d" % (a, h, one)], figure=seen),
        question("bar_frequency", "How many runners does the second bar show?",
                 two, ["%d × %d = %d" % (b - a, k, two)], figure=seen),
        question("denser_interval", "In which class did more runners finish "
                 "per minute?", names[0],
                 ["%d per minute is more than %d per minute, although the "
                  "first class has fewer runners." % (h, k)], figure=seen)]


def spread_count(rng):
    count, widths = chosen(rng, (12, (2, 3, 6)), lambda r: (
        lambda n: (n, tuple(r.sample([w for w in range(1, 13)
                                      if n % w == 0], 3))))(
            r.choice((12, 18, 20, 24, 30))))
    edges = [0]
    for w in widths:
        edges.append(edges[-1] + w)
    need(edges[-1] <= 30)
    per = [count // w for w in widths]
    names = classes(edges, "t")
    heading = ["Time, t (minutes)", "Arrivals", "Width"]
    rows = lambda last: table([heading] + [[n, count, w] for n, w in zip(
        names, last)])
    seen = above(rows([""] * 3))
    return [
        question("class_widths", "Find the width of each class.",
                 "%s minutes" % joined(widths),
                 ["%d − %d = %d for the last class" % (
                     edges[3], edges[2], widths[2])], figure=seen,
                 worked=rows(widths)),
        question("per_unit", "How many people arrive per minute, on average, "
                 "in each class?", joined(per),
                 ["%d ÷ %d = %d" % (count, w, p) for w, p in zip(widths,
                                                                 per)],
                 figure=seen),
        question("density_name", "The arrivals per minute are the heights of "
                 "the bars in a histogram. What is the name for this height?",
                 "Frequency density",
                 ["Frequency density = frequency ÷ class width"],
                 figure=seen),
        question("area_check", "Show that width × arrivals per minute gives "
                 "the correct number of arrivals in each class.",
                 "Each area is %d." % count,
                 ["%d × %d = %d" % (w, p, count) for w, p in zip(widths,
                                                                 per)],
                 figure=seen)]


def queue(case, tall=READING):
    """The histogram of a queue, with its heights."""
    _, edges, counts = case
    heights = densities(edges, counts)
    return heights, lambda shade=None: histogram(
        edges, heights, time_axis(edges), up_axis(max(heights)), shade or (),
        tall=None if shade else tall)


WAITING = "The histogram shows how long some people waited in a queue."


def read_one(case, rng):
    _, edges, counts = case
    heights, draw = queue(case)
    seen = above(together(given(WAITING), draw()))
    width = edges[3] - edges[2]
    return [
        question("bar_width", "What is the width of the third bar?",
                 "%d minutes" % width,
                 ["%d − %d = %d" % (edges[3], edges[2], width)],
                 figure=seen),
        question("bar_height", "What is the frequency density of the third "
                 "bar?", num(heights[2]),
                 ["Read its height on the vertical axis."], figure=seen),
        question("bar_frequency", "How many people does the third bar show?",
                 counts[2], ["%d × %s = %d" % (width, num(heights[2]),
                                               counts[2])], figure=seen),
        question("total_area", "How many people are there altogether?",
                 sum(counts),
                 ["Find the area of every bar.", "%s = %d" % (
                     plus(counts), sum(counts))], figure=seen)]


# ---- B. Construct and interpret --------------------------------------

def class_table(title, letter, edges, counts, widths, heights=None):
    heading = [title, "Frequency", "Class width"]
    rows = [[n, c, w] for n, c, w in zip(classes(edges, letter), counts,
                                         widths)]
    if heights is not None:
        heading.append(DENSITY)
        rows = [r + [h if h == "" else num(h)] for r, h in zip(rows,
                                                               heights)]
    return table([heading] + rows)


def build_one(case, rng):
    _, edges, counts = case
    heights = densities(edges, counts)
    widths = [b - a for a, b in zip(edges, edges[1:])]
    x, y = time_axis(edges), up_axis(max(heights))
    rows = partial(class_table, "Time, t (minutes)", "t", edges, counts)
    empty = [""] * 4
    blank = histogram(edges, [None] * 4, x, y)
    seen = above(together(rows(empty, empty), blank))
    facts = above(rows(empty, empty))      # when a question stands alone
    big, tall = counts.index(max(counts)), heights.index(max(heights))
    order = ("first", "second", "third", "fourth")
    return [
        question("class_widths", "Complete the class widths.", joined(widths),
                 ["%d − %d = %d for the third class" % (
                     edges[3], edges[2], widths[2])], figure=seen,
                 worked=rows(widths, empty)),
        question("densities", "Work out the frequency densities.",
                 joined(num(h) for h in heights),
                 ["%d ÷ %d = %s" % (c, w, num(h)) for c, w, h in zip(
                     counts, widths, heights)], figure=facts),
        question("draw_histogram", "Draw the histogram.",
                 "Heights %s, with no gaps" % listed(heights),
                 ["Each bar covers its own class on the horizontal axis."],
                 figure=seen, worked=histogram(edges, heights, x, y)),
        question("count_not_tallest", "The %s class has the largest frequency. "
                 "Why is its bar not the tallest?" % order[big],
                 "Its frequency is spread over a wider class.",
                 ["%d ÷ %d = %s, but %d ÷ %d = %s" % (
                     counts[big], widths[big], num(heights[big]),
                     counts[tall], widths[tall], num(heights[tall]))],
                 figure=facts)]


# (title, letter, unit, unit for one, things)
SIZES = (
    ("Mass, m (grams)", "m", "gram", "items"),
    ("Length, l (cm)", "l", "centimetre", "leaves"),
    ("Height, h (metres)", "h", "metre", "trees"),
)


def fractional(rng):
    title, letter, unit, things = pick(rng, SIZES[0], SIZES)
    edges, counts = chosen(rng, ((0, 2, 6, 12, 20), (7, 10, 9, 4)),
                           lambda r: (
        lambda e: (e, tuple(int(F(r.randint(1, 8), 2) * (b - a))
                            for a, b in zip(e, e[1:]))))(r.choice((
            (0, 2, 6, 12, 20), (0, 4, 6, 10, 20), (0, 6, 8, 12, 20),
            (0, 2, 4, 10, 20), (0, 4, 10, 12, 20)))))
    heights = densities(edges, counts)
    need(not ordinary(heights[0]) and heights[0] > 1
         and sum(not ordinary(h) for h in heights) >= 2
         and len(set(heights)) == 4)
    names = classes(edges, letter)
    heading = [title, "Frequency", DENSITY]
    rows = lambda last: table([heading] + [
        [n, c, h if h == "" else num(h)] for n, c, h in zip(names, counts,
                                                            last)])
    x = scale(title, 20, 2, 1)
    y = up_axis(max(heights))
    seen = above(together(rows([""] * 4),
                          histogram(edges, [None] * 4, x, y)))
    facts = above(rows([""] * 4))
    return [
        question("one_density", "Find the frequency density of the first "
                 "class.", num(heights[0]),
                 ["%d ÷ %d = %s" % (counts[0], edges[1] - edges[0],
                                    num(heights[0]))], figure=seen),
        question("densities", "Complete the frequency densities.",
                 joined(num(h) for h in heights),
                 ["%d ÷ %d = %s" % (c, b - a, num(h)) for c, a, b, h in zip(
                     counts, edges, edges[1:], heights)], figure=facts,
                 worked=rows(heights)),
        question("draw_histogram", "Draw the histogram.",
                 "Heights %s, with no gaps" % listed(heights),
                 ["Each bar covers its own class on the horizontal axis."],
                 figure=seen, worked=histogram(edges, heights, x, y)),
        question("height_is_rate", "The first height is %s. Does this mean "
                 "that %s %s were measured? Explain." % (
                     num(heights[0]), num(heights[0]), things), "No",
                 ["It means %s %s for each %s. The class has %d whole %s." % (
                     num(heights[0]), things, unit, counts[0], things)],
                 figure=facts)]


def square_value(rng):
    wide, high, across, up, new = chosen(
        rng, (2, F(1, 2), 3, 5, 2), lambda r: (
            r.choice((2, 5)), r.choice((F(1, 5), F(2, 5), F(1, 2))),
            r.randint(2, 6), r.randint(3, 7), r.choice((1, 2, 3, 4))))
    one, later = wide * high, wide * new
    need(ordinary(one) and one >= 1 and one != later)
    start = pick(rng, 2, (1, 2, 3))
    edges = (wide * start, wide * (start + across))
    squares = across * up
    x = scale("Time (minutes)", 10 * wide, 2 * wide, wide)
    y = scale(DENSITY, 10 * high, 2 * high, high)
    seen = above(together(
        given("Each small square is %d minutes wide and %s high." % (
            wide, num(high))),
        histogram(edges, (up * high,), x, y, tall=READING)))
    return [
        question("square_value", "How many people does one small square stand "
                 "for?", num(one), ["%d × %s = %s" % (wide, num(high),
                                                      num(one))],
                 figure=seen),
        question("bar_frequency", "How many people does the bar show?",
                 num(squares * one),
                 ["%d × %d = %d small squares" % (across, up, squares),
                  "%d × %s = %s" % (squares, num(one), num(squares * one))],
                 figure=seen),
        question("square_value", "The vertical scale is changed, so that each "
                 "small square is %d high. How many people does one small "
                 "square stand for now?" % new, later,
                 ["%d × %d = %d" % (wide, new, later)], figure=seen),
        question("rescaled_bar", "The bar still covers the same squares. When "
                 "each small square is %d high, how many people does the bar "
                 "show?" % new, squares * later,
                 ["%d × %d = %d" % (squares, later, squares * later)],
                 figure=seen)]


def missing_scale(rng):
    edges, heights, step = chosen(
        rng, ((0, 5, 15, 20), (4, 3, 6), 2), lambda r: (
            r.choice(((0, 5, 15, 20), (0, 10, 15, 25), (0, 4, 10, 20),
                      (0, 10, 20, 25), (0, 5, 10, 25), (0, 2, 10, 20))),
            tuple(r.sample(range(2, 8), 3)), r.choice((F(1, 2), 2, 3, 4))))
    widths = [b - a for a, b in zip(edges, edges[1:])]
    counts = [w * h * step for w, h in zip(widths, heights)]
    need(all(ordinary(c) for c in counts) and sum(counts) <= 250)
    first = heights[0] * step
    y = scale(DENSITY, 8, 1, 1, numbers=False)
    seen = above(together(
        given("The first bar shows %s people." % num(counts[0])),
        histogram(edges, heights, scale("Time (minutes)", edges[-1],
                                        5 if edges[-1] % 5 == 0
                                        and edges[1] % 5 == 0 else 2, 1),
                  y, tall=READING)))
    return [
        question("one_density", "What is the frequency density of the first "
                 "bar?", num(first), ["%s ÷ %d = %s" % (
                     num(counts[0]), widths[0], num(first))], figure=seen),
        question("step_value", "What is one step on the vertical axis worth?",
                 num(step), ["The first bar is %d steps high." % heights[0],
                             "%s ÷ %d = %s" % (num(first), heights[0],
                                               num(step))], figure=seen),
        question("other_frequencies", "How many people does each of the other "
                 "two bars show?", "%s and %s" % (num(counts[1]),
                                                  num(counts[2])),
                 ["%d × %s = %s" % (w, num(h * step), num(c))
                  for w, h, c in zip(widths[1:], heights[1:], counts[1:])],
                 figure=seen),
        question("total_area", "How many people are there altogether?",
                 num(sum(counts)), ["%s = %s" % (plus(counts),
                                                 num(sum(counts)))],
                 figure=seen)]


# ---- C. Reason and challenge -----------------------------------------

def only_total(rng):
    widths, heights, each = chosen(rng, ((2, 4, 6), (6, 3, 1), 3), lambda r: (
        tuple(r.sample((1, 2, 3, 4, 5, 6), 3)),
        tuple(r.randint(1, 7) for _ in range(3)), r.randint(2, 6)))
    edges = [0]
    for w in widths:
        edges.append(edges[-1] + w)
    areas = [w * h for w, h in zip(widths, heights)]
    total = sum(areas) * each
    need(len(set(heights)) == 3 and total <= 200 and edges[-1] <= 14)
    counts = [a * each for a in areas]
    seen = above(together(
        given("The histogram shows %d items. Each grid square is 1 unit wide."
              % total),
        histogram(edges, heights, scale("Length (cm)", edges[-1], 1),
                  scale(DENSITY, 8, 1, 1, numbers=False), tall=READING)))
    return [
        question("square_areas", "Find the area of each bar in grid squares.",
                 joined(areas), ["%d × %d = %d" % (w, h, a) for w, h, a in
                                 zip(widths, heights, areas)], figure=seen),
        question("square_share", "How many items does one grid square stand "
                 "for?", each, ["%s = %d squares" % (plus(areas), sum(areas)),
                                "%d ÷ %d = %d" % (total, sum(areas), each)],
                 figure=seen),
        question("other_frequencies", "Find the frequency of each class.",
                 joined(counts), ["%d × %d = %d" % (a, each, c)
                                  for a, c in zip(areas, counts)],
                 figure=seen),
        question("step_value", "What is one step on the vertical axis worth?",
                 each, ["One square is 1 wide and stands for %d items." % each,
                        "%d ÷ 1 = %d" % (each, each)], figure=seen)]


def cuts(edges, heights, low, high):
    """Whole values strictly inside a class that give whole estimates."""
    return [c for c in range(low + 1, high)
            if ordinary(F(c - low) * heights[edges.index(low)])]


def part_of_bar(case, rng):
    _, edges, counts = case
    heights, draw = queue(case)
    mid = edges[2]
    inside = cuts(edges, heights, mid, edges[3])
    first = (cuts(edges, heights, edges[0], edges[1])
             + cuts(edges, heights, edges[1], mid))
    last = cuts(edges, heights, edges[3], edges[4])
    need(inside and first and last)
    cut = pick(rng, 10, inside)
    low, high = pick(rng, 6, first), pick(rng, 18, last)
    under = below(edges, counts, cut)
    between = below(edges, counts, high) - below(edges, counts, low)
    need(ordinary(under) and ordinary(between))
    seen = above(together(given(WAITING), draw()))
    return [
        question("whole_bars", "How many people waited less than %d minutes?"
                 % mid, counts[0] + counts[1],
                 ["%d + %d = %d" % (counts[0], counts[1],
                                    counts[0] + counts[1])], figure=seen),
        question("part_bar", "Estimate how many people waited less than %d "
                 "minutes." % cut, num(under),
                 ["From %d to %d: %s" % (mid, cut, area_steps(
                     [(cut - mid, heights[2])])),
                  "%d + %s = %s" % (counts[0] + counts[1],
                                    num(under - counts[0] - counts[1]),
                                    num(under))], figure=seen,
                 worked=draw(shaded(edges, heights, 0, cut))),
        question("between_values", "Estimate how many people waited from %d "
                 "minute%s up to %d minutes." % (low, "s"[low == 1:], high), num(between),
                 [area_steps(pieces(edges, heights, low, high))],
                 figure=seen, worked=draw(shaded(edges, heights, low, high))),
        question("even_spread", "You used part of a bar to estimate. How did "
                 "you assume the waiting times are spread within each class?",
                 "Roughly evenly within each class",
                 ["This is about the times inside one class. It does not mean "
                  "that every class has the same number of people."],
                 figure=seen)]


def could_be(edges, counts, cut, target):
    """The reason why exactly target people could, or could not, have waited
    less than cut. A possible target comes with times that make it happen."""
    fewest, most = certain_and_possible(edges, counts, cut)
    if target < fewest:
        return ["At least %d people waited less than %d minutes. That is %d "
                "more than %d." % (fewest, cut, fewest - target, target)]
    if target > most:
        return ["At most %d people could have waited less than %d minutes. "
                "That is %d fewer than %d." % (most, cut, target - most,
                                               target)]
    early, late = target - fewest, most - target
    after = min(cut + 2, edges[3] - 1)
    return ["%d people must have waited less than %d minutes, so we need "
            "%d more." % (fewest, cut, early),
            "Of the %d people in the class %s, %d could have waited %d minutes "
            "and the other %d could have waited %d minutes." % (
                counts[2], classes(edges, "t")[2], early, cut - 1, late,
                after)]


def sure_of(case, rng):
    _, edges, counts = case
    heights, draw = queue(case)
    cut = pick(rng, 10, range(edges[2] + 1, edges[3]))
    fewest, most = certain_and_possible(edges, counts, cut)
    target = chosen(rng, 25, lambda r: r.randint(max(1, fewest - 5),
                                                 most + 5))
    need(target not in (fewest, most))
    possible = fewest <= target <= most
    total, names = sum(counts), classes(edges, "t")
    seen = above(together(given(WAITING), draw()))
    return [
        question("fewest", "At least how many people must have waited less "
                 "than %d minutes?" % cut, fewest,
                 ["Everyone in the first two classes did.",
                  "Perhaps no one in the third class did."], figure=seen),
        question("most", "At most how many people could have waited less "
                 "than %d minutes?" % cut, most,
                 ["Perhaps everyone in the third class did.",
                  "%s = %d" % (plus(counts[:3]), most)], figure=seen),
        question("could_be", "Could exactly %d people have waited less than %d "
                 "minutes? Show how, or explain why it is impossible." % (
                     target, cut),
                 "Yes" if possible else "No",
                 could_be(edges, counts, cut, target), figure=seen),
        question("exact_median", "Can you find the exact median from the "
                 "histogram? Explain.", "No",
                 ["The %d people have their middle in the class %s, but the "
                  "exact times are not shown." % (total, names[2])],
                 figure=seen)]


def regroup(case, rng):
    _, edges, counts = case
    heights, draw = queue(case)
    first, last = counts[0] + counts[1], counts[2] + counts[3]
    wide, far = edges[2] - edges[0], edges[4] - edges[2]
    one, two = F(first, wide), F(last, far)
    need(finite(one, 2) and finite(two, 2))
    x, y = time_axis(edges), up_axis(max(heights))
    seen = above(together(given(WAITING), draw()))
    return [
        question("join_classes", "The first two classes are joined. What is "
                 "the height of the new bar?", num(one),
                 ["%d + %d = %d people" % (counts[0], counts[1], first),
                  "%d ÷ %d = %s" % (first, wide, num(one))], figure=seen,
                 worked=histogram((edges[0], *edges[2:]),
                                  (one, *heights[2:]), x, y)),
        question("join_classes", "The last two classes are joined instead. "
                 "What is the height of the new bar?", num(two),
                 ["%d + %d = %d people" % (counts[2], counts[3], last),
                  "%d ÷ %d = %s" % (last, far, num(two))], figure=seen,
                 worked=histogram((*edges[:3], edges[4]),
                                  (*heights[:2], two), x, y)),
        question("area_fixed", "What stays the same when classes are joined?",
                 "The total area",
                 ["There are still %d people." % sum(counts)], figure=seen),
        question("cannot_split", "Someone sees only the joined bar. Can they "
                 "find the two bars that made it? Explain.", "No",
                 ["Many different pairs of bars have the same total area."],
                 figure=seen)]


# ---- D. Independent practice -----------------------------------------

def median_steps(edges, counts, heights):
    """How far into its class the middle person is."""
    half, before = F(sum(counts), 2), 0
    for a, b, c, h in zip(edges, edges[1:], counts, heights):
        if before + c >= half:
            answer = a + (half - before) / h
            return answer, [
                "Half of %d is %s. %d are below %s, so %s more are needed." % (
                    sum(counts), num(half), before, num(a),
                    num(half - before)),
                "%s ÷ %s = %s, and %s + %s = %s" % (
                    num(half - before), num(h), num(answer - a), num(a),
                    num(answer - a), num(answer))]
        before += c


def practice_one(case, rng):
    _, edges, counts = case
    heights, draw = queue(case, tall=200)
    running = [sum(counts[:i + 1]) for i in range(4)]
    rows = lambda last: table([
        ["Time, t (minutes)"] + ["t < %d" % e for e in edges[1:]],
        ["Cumulative frequency", *last]])
    middle, steps = median_steps(edges, counts, heights)
    mids = middles(edges)
    total = sum(m * c for m, c in zip(mids, counts))
    mean = F(total) / sum(counts)
    near = rounded(mean, 1)
    intro = given(WAITING)
    seen = above(together(intro, draw(), rows([""] * 4)))
    alone = above(together(intro, draw()))
    return [
        question("cumulative_table", "Complete the cumulative frequency table.",
                 joined(running), ["%d + %d = %d, and so on" % (
                     counts[0], counts[1], running[1])],
                 figure=seen, worked=rows(running)),
        question("median_area", "Estimate the median time.",
                 "%s minutes" % num(middle), steps, figure=alone),
        question("mean_from_bars", "Estimate the mean time."
                 + ("" if finite(mean, 1) else " Give your answer to 1 decimal "
                    "place."), "%s minutes" % num(near),
                 ["%s = %s" % (" + ".join("%d × %s" % (c, num(m)) for c, m in
                                          zip(counts, mids)), num(total)),
                  "%s ÷ %d %s %s" % (num(total), sum(counts),
                                     "=" if finite(mean, 1) else "≈",
                                     num(near))], figure=alone),
        question("methods_differ", "Why are these two estimates not the same?",
                 "They measure different things.",
                 ["The median cuts the area in half. The mean uses the size of "
                  "every estimated time."], figure=alone)]


PARTS = ("bolts", "nails", "screws", "pins")


def practice_two(rng):
    part = pick(rng, PARTS[0], PARTS)
    edges, counts = chosen(rng, ((10, 12, 16, 22, 30), (12, 20, 18, 12)),
                           lambda r: (
        lambda e: (e, tuple(int(F(r.randint(2, 12), 2) * (b - a))
                            for a, b in zip(e, e[1:]))))(r.choice((
            (10, 12, 16, 22, 30), (10, 14, 16, 22, 30), (20, 22, 26, 34, 40),
            (20, 24, 28, 34, 40), (30, 32, 36, 42, 50)))))
    heights, total = densities(edges, counts), sum(counts)
    need(all((2 * h).denominator == 1 for h in heights) and max(heights) <= 7
         and 40 <= total <= 90 and heights[2] != heights[1])
    inside = cuts(edges, heights, edges[2], edges[3])
    starts = cuts(edges, heights, edges[0], edges[1])
    ends = cuts(edges, heights, edges[3], edges[4])
    need(inside and starts and ends)
    cut, low, high = (pick(rng, a, b) for a, b in (
        (19, inside), (11, starts), (26, ends)))
    under = below(edges, counts, cut)
    between = below(edges, counts, high) - below(edges, counts, low)
    fewest, most = certain_and_possible(edges, counts, cut)
    claim = pick(rng, 40, range(fewest + 1, most))
    need(ordinary(under) and ordinary(between) and claim < under)
    share = rounded(100 * under / total, 1)
    x = scale("Length (mm)", edges[-1], 2, 1, edges[0])
    y = up_axis(max(heights))
    given_heights = [h if i != 2 else None for i, h in enumerate(heights)]
    known = total - counts[2]
    width = edges[3] - edges[2]
    seen = above(together(
        given("A factory measures %d %s. The bar from %d to %d mm is missing."
              % (total, part, edges[2], edges[3])),
        histogram(edges, given_heights, x, y, tall=READING)))
    done = lambda shade=(): histogram(edges, heights, x, y, shade)
    return [
        question("missing_bar", "Complete the histogram.",
                 "The missing height is %s." % num(heights[2]),
                 ["The other bars show %s = %d %s." % (plus(
                     c for i, c in enumerate(counts) if i != 2), known, part),
                  "%d − %d = %d, and %d ÷ %d = %s" % (
                      total, known, counts[2], counts[2], width,
                      num(heights[2]))], figure=seen, worked=done()),
        question("percent_below", "Estimate the percentage of the %s that are "
                 "shorter than %d mm. Give your answer to 1 decimal place." % (
                     part, cut), "%s%%" % num(share),
                 [area_steps(pieces(edges, heights, edges[0], cut)),
                  "%s ÷ %d × 100 %s %s" % (num(under), total, "=" if finite(
                      100 * under / total, 1) else "≈", num(share))],
                 figure=seen),
        question("certain_claim", "An inspector says, “At least %d of the %s "
                 "are shorter than %d mm.” Must this be true? Explain." % (
                     claim, part, cut), "No",
                 ["It is possible, but only %d are certain." % fewest,
                  "The others in the class could all be %d mm or longer."
                  % cut], figure=seen),
        question("between_values", "Estimate how many %s are from %d mm up to "
                 "%d mm long." % (part, low, high), num(between),
                 [area_steps(pieces(edges, heights, low, high))],
                 figure=seen, worked=done(shaded(edges, heights, low,
                                                 high)))]


def practice_three(rng):
    edges, counts = chosen(rng, ((0, 6, 14, 20), (18, 20, 12)), lambda r: (
        lambda a, b: ((0, a, b, 20), tuple(
            int(F(r.randint(2, 8), 2) * w) for w in (a, b - a, 20 - b))))(
                r.choice((2, 4, 5, 6, 8)), r.choice((10, 12, 14, 15, 16))))
    heights, total = densities(edges, counts), sum(counts)
    need(all((2 * h).denominator == 1 for h in heights) and total % 2 == 0
         and len(set(heights)) == 3 and not ordinary(heights[1])
         and 30 <= total <= 70 and counts[0] < total // 2 < sum(counts[:2]))
    inside = cuts(edges, heights, edges[1], edges[2])
    need(inside)
    cut = pick(rng, 10, inside)
    under = below(edges, counts, cut)
    middle, steps = median_steps(edges, counts, heights)
    need(ordinary(under) and finite(middle, 1) and cut != middle)
    x, y = scale("Time (seconds)", 20, 2, 1), up_axis(max(heights))
    facts = table([["Class", "First", "Second", "Third"],
                   ["Frequency", *counts]])
    words = given(
        "The launch times of some rockets are from 0 to 20 seconds.",
        "The first class ends at %d seconds. The second class has a frequency "
        "density of %s." % (edges[1], num(heights[1])))
    seen = above(together(words, facts, histogram(edges, [None] * 3, x, y)))
    alone = above(together(words, facts))
    width = edges[2] - edges[1]
    return [
        question("missing_edge", "Where does the second class end?",
                 "%d seconds" % edges[2],
                 ["Its width is %d ÷ %s = %d." % (counts[1], num(heights[1]),
                                                  width),
                  "%d + %d = %d" % (edges[1], width, edges[2])],
                 figure=seen),
        question("draw_histogram", "Draw the histogram.",
                 "Heights %s, with no gaps" % listed(heights),
                 ["%d ÷ %d = %s and %d ÷ %d = %s" % (
                     counts[0], edges[1], num(heights[0]), counts[2],
                     20 - edges[2], num(heights[2]))], figure=seen,
                 worked=histogram(edges, heights, x, y)),
        question("part_bar", "Estimate how many launch times are less than %d "
                 "seconds." % cut, num(under),
                 [area_steps(pieces(edges, heights, 0, cut))], figure=alone),
        question("median_area", "Estimate the median launch time.",
                 "%s seconds" % num(middle), steps, figure=alone)]


def practice_four(case, other, rng):
    _, edges, first = case
    _, second = other
    total = sum(first)
    tall = [densities(edges, c) for c in (first, second)]
    y = up_axis(max(tall[0] + tall[1]))
    graphs = panels(*[
        dict(histogram(edges, h, time_axis(edges), y), title="Queue " + name)
        for h, name in zip(tall, "RS")], large=True)
    seen = above(graphs)
    mid = edges[2]
    under = [c[0] + c[1] for c in (first, second)]
    inside = cuts(edges, tall[0], mid, edges[3])
    need(inside and under[1] > under[0])
    cut = pick(rng, 14, inside)
    over = total - below(edges, first, cut)
    need(ordinary(over))
    middle, steps = median_steps(edges, second, tall[1])
    return [
        question("compare_share", "Which queue has the larger share of people "
                 "who waited less than %d minutes?" % mid, "Queue S",
                 ["R: %d/%d. S: %d/%d." % (under[0], total, under[1],
                                           total)], figure=seen),
        question("part_bar", "Estimate how many people in queue R waited at "
                 "least %d minutes." % cut, num(over),
                 [area_steps(pieces(edges, tall[0], cut, edges[4]))],
                 figure=seen),
        question("median_area", "Estimate the median time for queue S.",
                 "%s minutes" % num(middle), steps, figure=seen),
        question("longest_unknown", "Can you find the longest time in either "
                 "queue exactly? Explain.", "No",
                 ["The histogram only shows that it is in the class %s."
                  % classes(edges, "t")[3]], figure=seen)]


# ---- The ladder ------------------------------------------------------

def sections(seed):
    case, other = service(seed), second_service(seed)
    builders = (
        one_tile_each, height_misleads, spread_count, partial(read_one, case),
        partial(build_one, case), fractional, square_value, missing_scale,
        only_total, partial(part_of_bar, case), partial(sure_of, case),
        partial(regroup, case), partial(practice_one, case), practice_two,
        practice_three, partial(practice_four, case, other))
    yield from ladder_kit.vary("statistics.histogram", builders, plan.STAGES,
                               seed, plan.expected_form, attempts=20000)

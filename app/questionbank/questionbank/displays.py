"""Representing data v1: from a list, to marks, to a chart worth trusting.

Role: generate · Part of: questionbank/statistics · Pure

All 14 stages, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/STATS_DISPLAYS.txt. Charts, questions and the travel survey that
Pie charts also uses are in statistics_work.py. A blank for the student and
its finished drawing are always built from the same axes.
"""

from collections import Counter
from fractions import Fraction as F
from functools import partial
from math import gcd

from . import displays_plan as plan
from . import ladder_kit
from .probability_work import chosen, need, pick
from .statistics_work import (
    JOURNEYS, WORDS, above, asker, beside, cards, categories, chart, dots,
    finite, given, joined, listed, num, paired, percent, pictogram, ratio,
    scale, series, simplest, single, stacked, table, together, travel)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)
READING = 205                # height of a chart that is only read, in points


# ---- A. Establish meaning --------------------------------------------

VOTES = (
    ("Bus", "Walk", "Cycle"), ("Apple", "Banana", "Pear"),
    ("Football", "Netball", "Tennis"), ("Red", "Blue", "Green"),
    ("Pizza", "Pasta", "Curry"), ("Cat", "Dog", "Rabbit"),
    ("Drama", "Art", "Music"))


def keep_the_votes(rng):
    names = pick(rng, VOTES[0], VOTES)
    order = [0, 1, 1, 2, 0, 1, 0, 1]
    if rng is not None:
        size = rng.randint(8, 12)
        order = [rng.randrange(3) for _ in range(size)]
    count = [order.count(i) for i in range(3)]
    ranked = sorted(range(3), key=lambda i: -count[i])
    best, second = ranked[:2]
    need(min(count) >= 1 and count[best] > count[second] > count[ranked[2]]
         and order[0] != order[1])
    votes = cards([names[i] for i in order])
    seen = above(votes)
    heading = ["Choice", "Tally", "Frequency"]
    lead = count[best] - count[second]
    return [
        question("count_list", "How many people voted?", len(order),
                 ["Count the cards: there are %d." % len(order)], figure=seen),
        question("tally", "Complete the tally chart.",
                 ", ".join("%s %d" % (n, c) for n, c in zip(names, count)),
                 ["Check: %s = %d" % (" + ".join(map(str, count)),
                                      len(order))],
                 figure=beside(table([heading] + [[n, "", ""] for n in names]),
                               votes),
                 worked=table([heading] + [[n, "tally %d" % c, c]
                                           for n, c in zip(names, count)])),
        question("winner", "Which choice won, and by how many votes?",
                 "%s, by %d" % (names[best], lead),
                 ["%s came second. %d − %d = %d" % (
                     names[second], count[best], count[second], lead)],
                 figure=seen),
        question("lost_order", "Someone else sees only your tally chart. Can "
                 "they tell who voted first? Explain.", "No",
                 ["A tally keeps how many votes there were, but not their "
                  "order."], figure=seen)]


def one_mark_each(rng):
    values = [2, 0, 1, 2, 3, 0, 2, 2]
    if rng is not None:
        values = [rng.randint(0, 4) for _ in range(rng.randint(8, 10))]
    count = Counter(values)
    low, top = 0, max(values)
    need(count[0] >= 1 and top >= 3 and max(count.values()) >= 3
         and max(count.values()) <= 5 and values != sorted(values)
         and all(count[v] for v in range(top + 1)))
    k = pick(rng, 2, (2, 3))
    counts = [count[v] for v in range(low, top + 1)]
    labels = list(range(low, top + 1))
    children = cards(values, "ABCDEFGHIJ"[:len(values)])
    blank = dots(labels, None, "Books read", room=5)
    seen = above(together(children, blank))
    many = sum(c for v, c in zip(labels, counts) if v >= k)
    return [
        question("dot_plot", "Draw one dot for each child, above the number of "
                 "books that child read.",
                 "%s dots above %s" % (listed(counts), listed(labels)),
                 ["%d cards, so %d dots." % (len(values), len(values))],
                 figure=seen, worked=dots(labels, counts, "Books read")),
        question("read_dot", "What does one dot above 0 mean?",
                 "One child has read no books.",
                 ["A dot is a child, and the number below it is books."],
                 figure=seen),
        question("count_from_dots", "How many children have read at least %s "
                 "books?" % WORDS[k], many,
                 ["Count the dots above %s." % joined(
                     v for v in labels if v >= k)], figure=seen),
        question("recover_list", "Use your dots to write all the numbers of "
                 "books in order, smallest first.", listed(sorted(values)),
                 ["The dots keep every value, but not which child read which "
                  "number."], figure=seen)]


# (title, what one symbol counts, three days)
SALES = (
    ("tickets", ("Monday", "Tuesday", "Wednesday", "Thursday")),
    ("ice creams", ("Friday", "Saturday", "Sunday", "Monday")),
    ("books", ("Monday", "Tuesday", "Wednesday", "Thursday")),
    ("cakes", ("Tuesday", "Wednesday", "Thursday", "Friday")),
    ("programmes", ("Thursday", "Friday", "Saturday", "Sunday")),
)


def key_changes(rng):
    thing, days = pick(rng, SALES[0], SALES)
    each, a, b, c, d = chosen(rng, (4, 6, 5, 8, 7), lambda r: (
        r.choice((4, 6, 8, 10, 12, 20)), *[r.randint(2, 12)
                                           for _ in range(4)]))
    # Halves of a symbol: the second and last rows end in a genuine half.
    need(a % 2 == 0 and b % 2 and c % 2 == 0 and d % 2
         and len({a, b, c, d}) == 4)
    half = each // 2
    rows = [(day, F(n, 2)) for day, n in zip(days, (a, b, c))]
    seen = above(pictogram(rows + [(days[3], None)], each, thing))
    sold = [n * half for n in (a, b, c)]
    whole = lambda n: "%d whole symbols" % (n // 2) if n // 2 != 1 else (
        "1 whole symbol")
    return [
        question("part_symbol", "What does half a symbol stand for?",
                 "%d %s" % (half, thing), ["%d ÷ 2 = %d" % (each, half)],
                 figure=seen),
        question("read_symbols", "How many %s were sold on %s?" % (
            thing, days[1]), sold[1],
                 ["%s and a half: %d × %d + %d = %d" % (
                     whole(b), b // 2, each, half, sold[1])], figure=seen),
        question("total_symbols", "How many %s were sold on the first three "
                 "days altogether?" % thing, sum(sold),
                 ["%s = %d" % (" + ".join(map(str, sold)), sum(sold))],
                 figure=seen),
        question("draw_symbols", "On %s, %d %s were sold. Draw this row of the "
                 "pictogram." % (days[3], d * half, thing),
                 "%d and a half symbols" % (d // 2),
                 ["%d ÷ %d = %s" % (d * half, each, num(F(d, 2)))],
                 figure=seen, worked=pictogram(
                     rows + [(days[3], F(d, 2))], each, thing))]


def reading_scales(rng):
    minor, a, b, c, d = chosen(rng, (2, 6, 5, 4, 3), lambda r: (
        r.choice((2, 5, 10, 20)), *[r.randint(2, 7) for _ in range(4)]))
    need(b % 2 and a % 2 == 0 and a > c and len({a, b, c, d}) == 4)
    x = categories(("Bus", "Walk", "Cycle", "Car"), "Journey to school")
    y = scale("Pupils", 8 * minor, 2 * minor, minor)
    bars = [minor * v for v in (a, b, c)]
    seen = above(chart(x, y, single(bars + [None]), tall=READING))
    return [
        question("small_step", "How many pupils does one small step on the "
                 "vertical axis stand for?", minor,
                 ["Two small steps make %d, so one step is %d." % (
                     2 * minor, minor)], figure=seen),
        question("read_bar", "How many pupils walk?", bars[1],
                 ["The bar is one small step above %d." % (bars[1] - minor)],
                 figure=seen),
        question("difference", "How many more pupils come by bus than by "
                 "cycle?", bars[0] - bars[2],
                 ["%d − %d = %d" % (bars[0], bars[2], bars[0] - bars[2])],
                 figure=seen),
        question("draw_bar", "%d pupils come by car. Draw this bar."
                 % (minor * d), "A bar %d small steps high" % d,
                 ["%d ÷ %d = %d" % (minor * d, minor, d)], figure=seen,
                 worked=chart(x, y, single(bars + [minor * d])))]


# ---- B. Construct and interpret --------------------------------------

LOANS = (
    ("Library loans", "loans", ("Fiction", "Science", "Art", "Sport")),
    ("Club members", "members", ("Chess", "Drama", "Coding", "Choir")),
    ("Lunches sold", "lunches", ("Pasta", "Curry", "Salad", "Soup")),
    ("Trees planted", "trees", ("Oak", "Birch", "Holly", "Maple")),
    ("Badges sold", "badges", ("Star", "Moon", "Sun", "Cloud")),
)


def building(rng):
    title, things, names = pick(rng, LOANS[0], LOANS)
    unit, *heights = chosen(rng, (5, 7, 4, 3, 2), lambda r: (
        r.choice((2, 5, 10, 20)), *[r.randint(1, 8) for _ in range(4)]))
    total = sum(heights)
    need(len(set(heights)) == 4 and max(heights) >= 7
         and F(heights[1], total).denominator <= 10)
    values = [unit * h for h in heights]
    facts = table([["Type", *names],
                   ["Number", *values]])
    x = categories(names, title)
    blank = chart(x, scale("Number", 8, 1, numbers=False))
    seen = above(together(facts, blank))
    facts_only = above(facts)          # when a question stands alone
    return [
        question("choose_scale", "What should each space on the vertical axis "
                 "stand for?", "%d %s" % (unit, things),
                 ["Eight spaces must reach %d. 8 × %d = %d" % (
                     max(values), unit, 8 * unit),
                  "Another scale that fits is also correct."], figure=seen),
        question("draw_chart", "Draw the bar chart. Number both axes and give "
                 "them labels.", "Bars %s high" % listed(values),
                 ["At %d for each space, the bars are %s spaces high." % (
                     unit, listed(heights)),
                  "All the bars are the same width, with equal gaps."],
                 figure=seen, worked=chart(
                     x, scale("Number", 8 * unit, unit), single(values))),
        question("share", "What fraction of all the %s are %s? Give it in its "
                 "simplest form." % (things, names[1].lower()),
                 simplest(values[1], sum(values)),
                 ["%d out of %d" % (values[1], sum(values))], figure=facts_only),
        question("why_gaps", "Why are there gaps between the bars?",
                 "The bars are separate categories.",
                 ["There is nothing halfway between %s and %s." % (
                     names[0].lower(), names[1].lower())], figure=facts_only)]


def counts_axis(top, title="Pupils"):
    """A scale that starts at 0 and reaches past top, one line for each unit."""
    step = 2 if top <= 14 else 5
    return scale(title, -(-(top + 1) // step) * step, step, 1)


def two_groups(classes, rng):
    t, u = classes
    x = categories(JOURNEYS, "Journey to school")
    seen = above(chart(x, counts_axis(max(t + u)), paired(t, u),
                       key=(("Class T", "a"), ("Class U", "b")),
                       tall=READING))
    names = [n.lower() for n in JOURNEYS]
    ways = {"bus": "come by bus", "walk": "walk", "cycle": "cycle"}
    i = pick(rng, 0, (0, 1))
    gaps = [abs(a - b) for a, b in zip(t, u)]
    wide = gaps.index(max(gaps))
    size = sum(t), sum(u)
    common = size[0] * size[1] // gcd(*size)
    scaled = [n[2] * common // s for n, s in zip((t, u), size)]
    return [
        question("read_dual", "How many pupils in class U %s?"
                 % ways[names[i]], u[i],
                 ["Use the bars for class U."], figure=seen),
        question("largest_gap", "Which journey has the largest difference "
                 "between the two classes? How large is it?",
                 "%s, %d pupils" % (JOURNEYS[wide], gaps[wide]),
                 ["The differences are %s." % listed(gaps)], figure=seen),
        question("total_dual", "How many pupils cycle altogether?",
                 t[2] + u[2], ["%d + %d = %d" % (t[2], u[2], t[2] + u[2])],
                 figure=seen),
        question("compare_shares", "Which class has the greater share of its "
                 "pupils cycling? Show how you know.", "Class U",
                 ["Class T: %s of the class. Class U: %s." % (
                     ratio(t[2], size[0]), ratio(u[2], size[1])),
                  "%s is less than %s." % (ratio(scaled[0], common),
                                           ratio(scaled[1], common))],
                 figure=seen)]


def parts_of_a_bar(rng):
    a, p, b, q, c, r = chosen(rng, (14, 8, 9, 12, 11, 6), lambda r: [
        r.randint(4, 16) for _ in range(6)])
    # The larger club has fewer seniors.
    need(a + p > b + q and p < q and max(a + p, b + q, c + r) <= 24
         and a + p != c + r and a != b)
    x = categories(("Club A", "Club B", "Club C"), "")
    y = scale("Members", 25, 5, 1)
    key = (("Juniors", "a"), ("Seniors", "b"))
    bars = stacked(0, a, p) + stacked(1, b, q)
    seen = above(chart(x, y, bars, key=key))
    return [
        question("stack_total", "How many members does club A have?", a + p,
                 ["Read the top of the whole bar."], figure=seen),
        question("stack_part", "How many seniors are in club A?", p,
                 ["The seniors go from %d to %d: %d − %d = %d" % (
                     a, a + p, a + p, a, p)], figure=seen),
        question("stack_compare", "Which club has more seniors, A or B? How "
                 "many does it have?", "Club B, with %d" % q,
                 ["Club B: %d − %d = %d" % (b + q, b, q),
                  "Club A has %d, even though its bar is taller." % p],
                 figure=seen),
        question("stack_draw", "Club C has %d juniors and %d seniors. Draw its "
                 "bar." % (c, r), "Juniors up to %d, then seniors up to %d" % (
                     c, c + r), ["%d + %d = %d" % (c, r, c + r)], figure=seen,
                 worked=chart(x, y, bars + stacked(2, c, r), key=key))]


VISITS = (("Visitors", "visitors", "museum"), ("Swimmers", "swimmers", "pool"),
          ("Readers", "readers", "library"), ("Skaters", "skaters", "rink"),
          ("Diners", "diners", "café"))


def time_order(rng):
    title, things, place = pick(rng, VISITS[0], VISITS)
    values = chosen(rng, [20, 28, 24, 36, 32], lambda r: [
        2 * r.randint(4, 19) for _ in range(5)])
    changes = [b - a for a, b in zip(values, values[1:])]
    rises = sorted(changes, reverse=True)
    need(rises[0] > rises[1] > 0 > rises[-1] and values[-1] > values[0]
         and 0 not in changes)
    day = changes.index(rises[0]) + 1
    m = pick(rng, 3, (2, 3, 4))
    facts = table([["Day", *range(1, 6)], [title, *values]])
    x, y = categories(range(1, 6), "Day", lines=True), scale(title, 40, 10, 2)
    seen = above(together(facts, chart(x, y)))
    facts_only = above(facts)          # when a question stands alone
    return [
        question("plot_series", "Plot a point for each day, and join the "
                 "points in order with straight lines.",
                 "Points at %s" % joined("(%d, %d)" % (i, v) for i, v in
                                         enumerate(values, 1)),
                 ["Keep the days in time order. Do not sort the numbers."],
                 figure=seen, worked=chart(x, y, lines=[series(values)])),
        question("largest_rise", "Between which two days was the largest rise? "
                 "How large was it?", "Day %d to day %d, a rise of %d" % (
                     day, day + 1, rises[0]),
                 ["%d − %d = %d" % (values[day], values[day - 1], rises[0])],
                 figure=facts_only),
        question("overall_change", "What was the overall change from day 1 to "
                 "day 5?", "Up %d" % (values[-1] - values[0]),
                 ["%d − %d = %d" % (values[-1], values[0],
                                    values[-1] - values[0])], figure=facts_only),
        question("between_points", "Can your graph tell you how many %s were "
                 "at the %s at midday on day %d? Explain." % (things, place, m),
                 "No", ["Each point is a total for a whole day, so nothing on "
                        "the graph is about one moment."], figure=facts_only)]


# ---- C. Reason and challenge -----------------------------------------

HIRES = (("Boat hires", "weather"), ("Bikes hired", "weather"),
         ("Tent sales", "weather"), ("Coats sold", "weather"),
         ("Hotel guests", "prices"))


def trend_and_season(rng):
    title, driver = pick(rng, HIRES[0], HIRES)
    base, *extra, more = chosen(rng, (10, 0, 10, 30, 4, 4), lambda r: (
        2 * r.randint(2, 8), *[2 * r.randint(0, 14) for _ in range(4)],
        r.choice((2, 4, 6))))
    first = [base + e for e in extra]
    need(len(set(first)) == 4 and max(first) + more <= 48
         and max(first) - sorted(first)[2] >= 8)
    second = [v + more for v in first]
    peak = first.index(max(first))
    same, ask = chosen(rng, (3, 1), lambda r: r.sample(
        [i for i in range(4) if i != peak], 2))
    x = categories(["Q1", "Q2", "Q3", "Q4"] * 2, "",
                   (("Year 1", 4), ("Year 2", 4)), lines=True)
    seen = above(chart(x, scale(title, 50, 10, 2),
                       lines=[series(first + second)], tall=READING))
    follow = second[ask] + more
    return [
        question("peaks", "Which quarter has the highest number in each year?",
                 "Q%d" % (peak + 1), ["Look for the highest point in each "
                                      "group of four."], figure=seen),
        question("same_season", "Compare the numbers for Q%d in the two years."
                 % (same + 1), "Up %d, from %d to %d" % (
                     more, first[same], second[same]),
                 ["%d − %d = %d" % (second[same], first[same], more)],
                 figure=seen),
        question("next_season", "Suppose the pattern continues. What number "
                 "would you expect for Q%d of year 3?" % (ask + 1), follow,
                 ["Q%d went from %d to %d." % (ask + 1, first[ask],
                                               second[ask]),
                  "%d + %d = %d" % (second[ask], more, follow)], figure=seen),
        question("caution", "Give one reason to be careful with this "
                 "prediction.", "There are only two years of data.",
                 ["Something else could change, such as the %s." % driver],
                 figure=seen)]


PRODUCTS = ("Sales", "Exam entries", "Visitors", "Members", "Downloads")


def misleading(rng):
    title = pick(rng, PRODUCTS[0], PRODUCTS)
    start, gap = chosen(rng, (92, 4), lambda r: (r.randint(20, 95),
                                                 r.choice((2, 3, 4, 5))))
    old, new = start + gap, start + 2 * gap
    need(rng is None or new <= 100)
    x = categories(("Last year", "This year"), "")
    headline = given("Headline: “%s have doubled!”" % title)
    seen = above(together(headline, chart(
        x, scale(title, start + 10, 2, 1, low=start), single((old, new)),
        tall=READING)))
    fair = scale(title, 100, 20, 5)
    return [
        question("visible_length", "Count from the bottom of the axis. How "
                 "many units tall does each bar look?", "%d and %d" % (
                     gap, 2 * gap),
                 ["The axis starts at %d: %d − %d = %d and %d − %d = %d" % (
                     start, old, start, gap, new, start, 2 * gap)],
                 figure=seen),
        question("true_change", "What was the actual increase?", gap,
                 ["%d − %d = %d" % (new, old, gap)], figure=seen),
        question("misleading", "Explain why the chart is misleading.",
                 "The vertical axis does not start at 0.",
                 ["Leaving out the first %d makes one bar look twice as tall "
                  "as the other." % start], figure=seen),
        question("redraw", "Draw the same two bars fairly on these axes.",
                 "Bars at %d and %d, starting from 0" % (old, new),
                 ["The bars are now almost the same height."],
                 figure=beside(chart(x, fair), table([
                     ["", "Last year", "This year"], [title, old, new]])),
                 worked=chart(x, fair, single((old, new))))]


IN_ORDER = (
    "a runner’s distance in each of the last 12 weeks",
    "the temperature every hour for one day",
    "a baby’s mass each month for a year",
    "the number of visitors to a website each day in March",
    "the price of a train ticket each year since 2015",
    "the depth of a river every morning for a fortnight")
SIDE_BY_SIDE = (
    "the sales of three brands of shoe",
    "the number of goals scored by five teams",
    "how many pupils chose each of four trips",
    "the number of books borrowed from six libraries",
    "how many cars of each colour are in a car park")
OF_A_WHOLE = (
    "the favourite event of each member of a team, as shares of the team",
    "how a school spends its budget, as parts of the whole",
    "how pupils travel, as shares of the class",
    "how one day is split between activities",
    "the kinds of flower in a garden, as parts of all the flowers")
GROUPED = (
    ("the race times of 40 runners", "the time of each runner"),
    ("the heights of 60 plants", "the height of each plant"),
    ("the ages of 80 visitors", "the age of each visitor"),
    ("the masses of 50 parcels", "the mass of each parcel"),
    ("the marks of 90 pupils", "the mark of each pupil"))


def choosing(rng):
    order, compare, whole = (pick(rng, pool[0], pool) for pool in (
        IN_ORDER, SIDE_BY_SIDE, OF_A_WHOLE))
    what, each = pick(rng, GROUPED[0], GROUPED)
    ask = "Which display would you use to show %s?"
    return [
        question("choose_display", ask % order, "A line graph",
                 ["It keeps the times in order and shows how the numbers "
                  "change."]),
        question("choose_display", ask % compare, "A bar chart",
                 ["The bars all start from the same line, so they are easy to "
                  "compare."]),
        question("choose_display", ask % whole, "A pie chart",
                 ["It shows how each part compares with the whole. One "
                  "divided bar also works."]),
        question("lost_detail", "A table groups %s into intervals. Can you "
                 "use it to find %s?" % (what, each), "No",
                 ["The table keeps how many are in each interval, but not the "
                  "separate values."])]


EVENTS = (("Open", "Relay", "Jumps"), ("Sprint", "Hurdles", "Throws"),
          ("Swim", "Row", "Climb"), ("Chess", "Quiz", "Darts"))


def sports_day(rng):
    names = pick(rng, EVENTS[0], EVENTS)
    adults, juniors = chosen(rng, ((18, 10, 8), (12, 14, 8)), lambda r: (
        tuple(r.randint(4, 18) for _ in range(3)),
        tuple(r.randint(4, 18) for _ in range(3))))
    totals = [a + j for a, j in zip(adults, juniors)]
    shares = [F(j, n) for j, n in zip(juniors, totals)]
    best = shares.index(max(shares))
    everyone = sum(totals)
    need(shares.count(max(shares)) == 1 and totals[best] < max(totals)
         and 2 * sum(juniors) < everyone)
    facts = table([["", *names], ["Adults", *adults], ["Juniors", *juniors]])
    x = categories(names, "Event")
    y = scale("Entrants", 20, 5, 1)
    key = (("Adults", "a"), ("Juniors", "b"))
    seen = above(together(facts, chart(x, y, key=key)))
    facts_only = above(facts)          # when a question stands alone
    return [
        question("draw_dual", "Draw a bar chart to compare the adults and "
                 "juniors in each event.",
                 "Pairs of bars: %s" % joined(
                     "%s %d and %d" % (n, a, j) for n, a, j in zip(
                         names, adults, juniors)),
                 ["Draw the adults first in every pair, and use the key."],
                 figure=seen, worked=chart(x, y, paired(adults, juniors),
                                           key=key)),
        question("total_dual", "How many people entered altogether?", everyone,
                 ["%d adults + %d juniors = %d" % (
                     sum(adults), sum(juniors), everyone)], figure=facts_only),
        question("compare_shares", "Which event had the greatest proportion of "
                 "juniors? Show how you know.", names[best],
                 ["%s: %s" % (n, ratio(j, t)) + (
                     " = %s" % percent(j, t) if finite(100 * F(j, t), 1) else
                     ", about %.0f%%" % (100 * j / t))
                  for n, j, t in zip(names, juniors, totals)], figure=facts_only),
        question("claim", "A pupil says that most of the entrants were "
                 "juniors. Is the pupil correct? Explain.", "No",
                 ["%s is less than half, because half of %d is %s." % (
                     ratio(sum(juniors), everyone), everyone,
                     num(F(everyone, 2)))], figure=facts_only)]


# ---- D. Independent practice -----------------------------------------

CHOICES = ("sport", "hobby", "snack", "subject", "type of music")


def practice_one(rng):
    n, quarters, each = chosen(rng, (5, 1, 12), lambda r: (
        r.randint(3, 6), r.choice((1, 3)), r.choice((8, 12, 16, 20, 24, 40))))
    part = "a quarter" if quarters == 1 else "three quarters"
    shown = n * each + quarters * each // 4
    weeks = chosen(rng, [32, 40, 38, 50], lambda r: [
        2 * r.randint(8, 29) for _ in range(4)])
    rise = F(100 * (weeks[3] - weeks[0]), weeks[0])
    need(weeks[3] > weeks[0] and finite(rise) and len(set(weeks)) == 4
         and rise <= 100)
    paid, free = chosen(rng, (25, 15), lambda r: (5 * r.randint(3, 8),
                                                  5 * r.randint(1, 6)))
    need(paid > free and paid + free <= 55)
    hobby = pick(rng, CHOICES[0], CHOICES)
    x, y = categories(("Tickets",), ""), scale("Number", 60, 10, 5)
    key = (("Paid", "a"), ("Free", "b"))
    return [
        question("find_key", "These symbols show %d visitors. What does one "
                 "whole symbol stand for?" % shown, "%d visitors" % each,
                 ["There are %d whole symbols and %s, which is %s." % (
                     n, part, num(n + F(quarters, 4))),
                  "%d ÷ %s = %d" % (shown, num(n + F(quarters, 4)), each)],
                 figure=pictogram([("Visitors", n + F(quarters, 4))])),
        question("percent_change", "The graph shows the sales in four weeks. "
                 "Find the percentage increase from week 1 to week 4.",
                 num(rise) + "%",
                 ["The increase is %d − %d = %d." % (
                     weeks[3], weeks[0], weeks[3] - weeks[0]),
                  "%d ÷ %d × 100 = %s" % (weeks[3] - weeks[0], weeks[0],
                                          num(rise))],
                 figure=chart(categories(range(1, 5), "Week", lines=True),
                              scale("Sales", 60, 10, 2),
                              lines=[series(weeks)], tall=230)),
        question("stack_draw", "%d paid tickets and %d free tickets were used. "
                 "Draw one bar that shows both parts." % (paid, free),
                 "Paid up to %d, then free up to %d" % (paid, paid + free),
                 ["%d + %d = %d" % (paid, free, paid + free),
                  "The parts can go in either order."],
                 figure=chart(x, y, key=key), worked=chart(
                     x, y, stacked(0, paid, free), key=key)),
        question("choose_display", "In a survey, each pupil could choose more "
                 "than one %s. Would a pie chart show the shares of the "
                 "pupils? Explain." % hobby, "No",
                 ["A pupil could be counted twice, so the parts would not make "
                  "one whole class."])]


def practice_two(rng):
    children, adults = chosen(rng, ((40, 60), (60, 100)), lambda r: (
        tuple(sorted(10 * r.randint(2, 9) for _ in range(2))),
        tuple(sorted(10 * r.randint(3, 11) for _ in range(2)))))
    was, now = children[0] + adults[0], children[1] + adults[1]
    rise = F(100 * (children[1] - children[0]), children[0])
    need(children[0] < children[1] and adults[0] < adults[1]
         and F(children[1], now) < F(children[0], was) and finite(rise, 1)
         and rise <= 150 and finite(F(100 * children[0], was), 1)
         and finite(F(100 * children[1], now), 1))
    seen = above(chart(categories(("Last year", "This year"), ""),
                       scale("Visits to a pool", 120, 20, 10),
                       paired(children, adults),
                       key=(("Children", "a"), ("Adults", "b")),
                       tall=READING))
    return [
        question("true_change", "Find the total increase in visits.",
                 now - was, ["Last year %d, this year %d: %d − %d = %d" % (
                     was, now, now, was, now - was)], figure=seen),
        question("percent_change", "By what percentage did the visits by "
                 "children increase?", num(rise) + "%",
                 ["%d − %d = %d" % (children[1], children[0],
                                    children[1] - children[0]),
                  "%d ÷ %d × 100 = %s" % (children[1] - children[0],
                                          children[0], num(rise))],
                 figure=seen),
        question("claim", "A headline says that children now make a bigger "
                 "share of the visits. Is it correct? Explain.", "No",
                 ["Last year: %s = %s" % (ratio(children[0], was),
                                          percent(children[0], was)),
                  "This year: %s = %s" % (ratio(children[1], now),
                                          percent(children[1], now))],
                 figure=seen),
        question("lost_detail", "Can you tell how many different children "
                 "visited this year? Explain.", "No",
                 ["The chart counts visits, and one child could visit many "
                  "times."], figure=seen)]


# ---- The ladder ------------------------------------------------------

def sections(seed):
    builders = (
        keep_the_votes, one_mark_each, key_changes, reading_scales, building,
        partial(two_groups, travel(seed)), parts_of_a_bar, time_order,
        trend_and_season, misleading, choosing, sports_day, practice_one,
        practice_two)
    yield from ladder_kit.vary("statistics.displays", builders, plan.STAGES,
                               seed, plan.expected_form, attempts=2000)

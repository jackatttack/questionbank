"""Cumulative frequency v1: how many are below this limit?

Role: generate · Part of: questionbank/statistics · Pure

All 14 stages, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/STATS_CUMULATIVE.txt. Queues R and S come from service() and
second_service() in statistics_work.py, as in Histograms. Points are
joined with straight lines, so every reading is an exact Fraction, and the
key shows the lines used to read the graph.
"""

from fractions import Fraction as F
from functools import partial
from random import Random

from . import cumulative_plan as plan
from . import ladder_kit
from .histogram import below, certain_and_possible, ordinary, time_axis
from .probability_work import chosen, need, pick
from .statistics_work import (
    above, asker, cards, chart, class_counts, classes, finite, given,
    joined, listed, median, num, points, quantile, quartiles, rounded,
    scale, second_service, service, simplest, table, together)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)
READING = 250                # height of a graph that is only read, in points
TOTAL = "Cumulative frequency"
WAITING = "The graph shows how long some people waited in a queue."
CLOSE = "A reading from your own graph can be a little different."


# ---- Totals and graphs -----------------------------------------------

def running(counts):
    """0, then the total after each class."""
    totals = [0]
    for count in counts:
        totals.append(totals[-1] + count)
    return totals


def total_axis(total):
    step, minor = (10, 2) if total <= 60 else (20, 4)
    return scale(TOTAL, step * -(-total // step), step, minor)


def curve(edges, counts, look="a"):
    """Crosses at the upper limits, joined with straight lines."""
    return dict(points(zip(edges, running(counts)), look), mark="cross")


def graph(edges, counts, x=None, guides=(), tall=None, blank=False):
    return chart(x or time_axis(edges), total_axis(sum(counts)),
                 lines=() if blank else [curve(edges, counts)],
                 guides=guides, tall=tall)


def group_table(title, letter, edges, counts, across=False):
    """A grouped table. across saves height where a stage has a graph too."""
    rows = [[title, "Frequency"]] + [
        [n, c] for n, c in zip(classes(edges, letter), counts)]
    return table(list(zip(*rows)) if across else rows)


def limits_table(edges, last, unit="minutes"):
    return table([["Upper limit (%s)" % unit, *edges], [TOTAL, *last]])


def reading(edges, counts, wanted):
    """The value with this many below it, and how to work it out."""
    total, before = sum(counts), 0
    for low, high, count in zip(edges, edges[1:], counts):
        if before + count >= wanted and count:
            answer = low + F(wanted - before, count) * (high - low)
            if answer == high:
                return answer, "Go across from %s, then down." % num(wanted)
            return answer, "%d + %d/%d × %d = %s" % (
                low, wanted - before, count, high - low, num(answer)
                if finite(answer) else "%s, to 1 decimal place" % num(
                    rounded(answer, 1)))
        before += count
    raise ValueError("no such total: %s of %s" % (wanted, total))


def whole_cuts(edges, counts, low, high):
    """Whole values inside classes, from low to high, with whole totals."""
    return [c for c in range(low, high) if c not in edges
            and ordinary(below(edges, counts, c))]


# ---- A. Establish meaning --------------------------------------------

def count_to_limit(rng):
    times, cuts = chosen(rng, ((1, 2, 2, 4, 5, 7, 8, 9), (2, 4, 8)),
                         lambda r: (tuple(sorted(
                             r.randint(1, 12) for _ in range(
                                 r.randint(8, 10)))),
                             tuple(sorted(r.sample(range(2, 12), 3)))))
    counts = [sum(t < c for t in times) for c in cuts]
    need(0 < counts[0] < counts[1] < counts[2] < len(times)
         and times.count(cuts[2]) == 1 and times.count(cuts[0]) >= 1
         and max(times.count(t) for t in times) == 2)
    seen = above(cards(times))
    return [
        question("count_below", "How many times are less than %d minutes?" % c,
                 n, ["These are %s." % listed([t for t in times if t < c])
                     if n > 1 else "Only the time %d is less." % times[0]],
                 figure=seen)
        for c, n in zip(cuts, counts)] + [
        question("strict_limit", "One time is exactly %d minutes. Why is it not "
                 "counted in the times less than %d minutes?" % (
                     cuts[2], cuts[2]),
                 "Less than %d does not include %d." % (cuts[2], cuts[2]),
                 ["It would be counted in the times less than %d minutes." % (
                     cuts[2] + 1)], figure=seen)]


PLACES = (("a museum", "visitors"), ("a café", "customers"),
          ("a pool", "swimmers"), ("a fair", "visitors"))


def running_totals(rng):
    place, people = pick(rng, PLACES[0], PLACES)
    counts = chosen(rng, (3, 7, 4, 6), lambda r: tuple(
        r.randint(2, 15) for _ in range(4)))
    need(len(set(counts)) >= 3)
    totals = running(counts)[1:]
    rows = lambda last: table([
        ["Hour", 1, 2, 3, 4], ["Arrivals in the hour", *counts],
        ["Total so far", *last]])
    seen = above(together(given("The table shows arrivals at %s." % place),
                          rows([""] * 4)))
    return [
        question("total_after", "How many %s arrived by the end of hour "
                 "1?" % people, totals[0],
                 ["Only the first hour counts."], figure=seen),
        question("total_after", "How many %s arrived by the end of hour "
                 "2?" % people, totals[1],
                 ["%d + %d = %d" % (counts[0], counts[1], totals[1])],
                 figure=seen),
        question("running_totals", "Complete the row of totals.",
                 joined(totals),
                 ["%d + %d = %d and %d + %d = %d" % (
                     totals[1], counts[2], totals[2], totals[2], counts[3],
                     totals[3])], figure=seen, worked=rows(totals)),
        question("never_falls", "Why can the total so far never go down?",
                 "Each hour adds people and takes none away.",
                 ["The total stays the same if no one arrives."],
                 figure=seen)]


def grouped_times(case, rng):
    _, edges, counts = case
    totals = running(counts)
    groups = partial(group_table, "Time, t (minutes)", "t", edges, counts)
    words = given("The table shows how long some people waited in a queue.")
    seen = above(together(words, groups(across=True),
                          limits_table(edges, [""] * 5)))
    alone = above(together(words, groups()))
    ask = lambda i: question(
        "add_classes", "How many people waited less than %d minutes?"
        % edges[i], totals[i],
        ["%s = %d" % (" + ".join(map(str, counts[:i])), totals[i])
         if i > 1 else "This is the first class."],
        figure=seen if i == 1 else alone)
    return [
        ask(1), ask(2), ask(3),
        question("cumulative_row", "Complete the cumulative frequency table.",
                 joined(totals), ["No one waited less than 0 minutes.",
                                  "The last total is everyone."],
                 figure=seen, worked=limits_table(edges, totals))]


GOODS = (("parcels", "kg", "m", "masses"), ("fish", "cm", "l", "lengths"),
         ("branches", "cm", "l", "lengths"), ("bags", "kg", "m", "masses"))


def undo_totals(rng):
    things, unit, letter, measure = pick(rng, GOODS[0], GOODS)
    width = pick(rng, 5, (2, 4, 5, 10))
    counts = chosen(rng, (6, 9, 0, 13, 2), lambda r: tuple(
        r.randint(1, 15) for _ in range(5)))
    if rng is not None:
        spot = rng.choice((2, 3))
        counts = counts[:spot] + (0,) + counts[spot + 1:]
    edges = [width * i for i in range(6)]
    totals, names = running(counts), classes(edges, letter)
    gap = counts.index(0)
    seen = above(together(
        given("The table shows the %s of some %s." % (measure, things)),
        limits_table(edges[1:], totals[1:], unit)))
    return [
        question("first_class", "What is the frequency of the class %s?"
                 % names[0], counts[0],
                 ["It is the first total."], figure=seen),
        question("undo_class", "What is the frequency of the class %s?"
                 % names[1], counts[1],
                 ["%d − %d = %d" % (totals[2], totals[1], counts[1])],
                 figure=seen),
        question("empty_class", "Which class is empty?", names[gap],
                 ["The total stays at %d, so nothing was added." % (
                     totals[gap])], figure=seen),
        question("undo_all", "Write the frequencies of all five classes, in "
                 "order.", joined(counts),
                 ["%s = %d" % (" + ".join(map(str, counts)), totals[-1])],
                 figure=seen)]


# ---- B. Construct and interpret --------------------------------------

def draw_graph(case, rng):
    _, edges, counts = case
    totals = running(counts)
    seen = above(together(limits_table(edges, totals),
                          graph(edges, counts, blank=True)))
    alone = above(limits_table(edges, totals))
    middle = F(edges[2] + edges[3], 2)
    return [
        question("start_point", "Where does the graph start? Give the "
                 "coordinates.", "(0, 0)",
                 ["No one waited less than 0 minutes."], figure=seen),
        question("upper_limit", "Where do you plot the cumulative frequency of "
                 "%d? Give the coordinates." % totals[2],
                 "(%d, %d)" % (edges[2], totals[2]),
                 ["%d people waited less than %d minutes." % (
                     totals[2], edges[2])], figure=alone),
        question("draw_graph", "Draw the cumulative frequency graph. Join the "
                 "points with straight lines.",
                 "Points " + ", ".join("(%d, %d)" % p
                                       for p in zip(edges, totals)),
                 ["Minutes go across and the totals go up."], figure=seen,
                 worked=graph(edges, counts)),
        question("midpoint_slip", "A pupil plots the total of %d at %s minutes. "
                 "What mistake has the pupil made?" % (totals[3],
                                                       num(middle)),
                 "The pupil used the midpoint, not the upper limit.",
                 ["%d people waited less than %d minutes." % (
                     totals[3], edges[3])], figure=alone)]


def read_up(case, rng):
    _, edges, counts = case
    totals = running(counts)
    seen = above(together(given(WAITING), graph(edges, counts,
                                                tall=READING)))
    first = whole_cuts(edges, counts, edges[2], edges[3])
    second = whole_cuts(edges, counts, edges[3], edges[4])
    need(first and second)
    cuts = pick(rng, 12, first), pick(rng, 20, second)
    guess = lambda c: question(
        "read_between", "Estimate how many people waited less than %d minutes."
        % c, num(below(edges, counts, c)),
        ["Go up from %d to the graph, then across." % c], figure=seen,
        worked=graph(edges, counts, guides=[(c, below(edges, counts, c))]))
    return [
        question("read_total", "How many people waited less than %d minutes?"
                 % edges[2], totals[2],
                 ["There is a cross at (%d, %d)." % (edges[2], totals[2])],
                 figure=seen),
        guess(cuts[0]), guess(cuts[1]),
        question("graph_estimate", "Why is the answer for %d minutes only an "
                 "estimate?" % cuts[0],
                 "The times in that class may not be evenly spread.",
                 ["A straight line between two crosses assumes an even "
                  "spread."], figure=seen)]


def read_down(case, rng):
    _, edges, counts = case
    totals, everyone = running(counts), sum(counts)
    seen = above(together(given(WAITING), graph(edges, counts,
                                                tall=READING)))
    targets = totals[2], everyone // 2, 3 * everyone // 4
    need(len(set(targets)) == 3)
    found = [reading(edges, counts, t) for t in targets]
    need(all(finite(v, 1) for v, _ in found))
    ask = lambda t, value, step: question(
        "read_time", "%d people waited less than T minutes. Use the graph to "
        "find T." % t, num(value),
        ["Go across from %d to the graph, then down." % t]
        + ([step] if "/" in step else []), figure=seen,
        worked=graph(edges, counts, guides=[(value, t)]))
    last = found[2][0]
    return [
        *(ask(t, v, s) for t, (v, s) in zip(targets, found)),
        question("fraction_below", "Estimate the fraction of the people who "
                 "waited less than %s minutes. Give it in its simplest form."
                 % num(last), simplest(targets[2], everyone),
                 ["%d/%d = %s" % (targets[2], everyone,
                                  simplest(targets[2], everyone))],
                 figure=seen)]


def above_and_between(case, rng):
    _, edges, counts = case
    totals, everyone = running(counts), sum(counts)
    middle = whole_cuts(edges, counts, edges[2], edges[3])
    early = whole_cuts(edges, counts, edges[0] + 1, edges[2])
    late = whole_cuts(edges, counts, edges[3], edges[4])
    need(middle and early and late)
    cut, low, high = (pick(rng, a, b) for a, b in (
        (12, middle), (6, early), (20, late)))
    under, a, b = (below(edges, counts, v) for v in (cut, low, high))
    share = F(100) * (b - a) / everyone
    exact, near = finite(share, 1), rounded(share, 1)
    seen = above(together(given(WAITING), graph(edges, counts,
                                                tall=READING)))
    return [
        question("at_least", "How many people waited at least %d minutes?"
                 % edges[2], everyone - totals[2],
                 ["%d − %d = %d" % (everyone, totals[2],
                                    everyone - totals[2])], figure=seen),
        question("at_least", "Estimate how many people waited at least %d "
                 "minutes." % cut, num(everyone - under),
                 ["%s waited less than %d minutes." % (num(under), cut),
                  "%d − %s = %s" % (everyone, num(under),
                                    num(everyone - under))], figure=seen,
                 worked=graph(edges, counts, guides=[(cut, under)])),
        question("from_to", "Estimate how many people waited from %d minutes up "
                 "to %d minutes." % (low, high), num(b - a),
                 ["%s − %s = %s" % (num(b), num(a), num(b - a))],
                 figure=seen, worked=graph(edges, counts, guides=[
                     (low, a), (high, b)])),
        question("percent_from_to", "Estimate the percentage of the people who "
                 "waited from %d minutes up to %d minutes." % (low, high)
                 + ("" if exact else " Give your answer to 1 decimal place."),
                 num(near) + "%",
                 ["%s/%d × 100 %s %s" % (num(b - a), everyone,
                                         "=" if exact else "≈", num(near))],
                 figure=seen)]


# ---- C. Reason and challenge -----------------------------------------

def three_reads(edges, counts):
    """The quartile totals and their values."""
    quarter = F(sum(counts), 4)
    return [quarter * k for k in (1, 2, 3)], quartiles(edges, counts)


def quartile_stage(case, rng):
    _, edges, counts = case
    everyone = sum(counts)
    wanted, found = three_reads(edges, counts)
    spread = found[2] - found[0]
    seen = above(together(given(WAITING), graph(edges, counts,
                                                tall=READING)))
    return [
        question("quartile_counts", "There are %d people. Which three totals do "
                 "you use to find the lower quartile, the median and the upper "
                 "quartile?" % everyone, joined(num(w) for w in wanted),
                 ["%d ÷ 4 = %s, then 2 and 3 times this" % (everyone,
                                                            num(wanted[0]))],
                 figure=seen),
        question("three_quartiles", "Estimate the lower quartile, the median "
                 "and the upper quartile.",
                 "%s minutes" % joined(num(f) for f in found),
                 ["Go across from each total to the graph, then down."],
                 figure=seen, worked=graph(edges, counts, guides=list(zip(
                     found, wanted)))),
        question("graph_iqr", "Estimate the interquartile range.",
                 "%s minutes" % num(spread),
                 ["%s − %s = %s" % (num(found[2]), num(found[0]),
                                    num(spread))], figure=seen),
        question("iqr_meaning", "What does the interquartile range tell you "
                 "about the times?",
                 "How spread out the middle half of the times is",
                 ["About half of the people waited from %s to %s minutes." % (
                     num(found[0]), num(found[2]))], figure=seen)]


def differing(seed):
    """40 people whose exact and estimated medians are different."""
    turn = 0
    while True:
        case = times, edges, counts = service(seed + 1000 * turn if seed
                                              else 0)
        if (len(times) == 40
                and median(times) != quantile(edges, counts, F(1, 2))):
            return case
        turn += 1


def grouping_cost(case, rng):
    times, edges, counts = case
    exact = median(times)
    guess, step = reading(edges, counts, 20)
    seen = above(together(
        cards(times, columns=10), graph(edges, counts, tall=205)))
    a, b = times[19:21]
    return [
        question("exact_median", "Use the cards to find the exact median time.",
                 "%s minutes" % num(exact),
                 ["The 20th and 21st times are %d and %d." % (a, b),
                  "(%d + %d) ÷ 2 = %s" % (a, b, num(exact))], figure=seen),
        question("graph_median", "Use the graph to estimate the median time.",
                 "%s minutes" % num(guess),
                 ["Go across from 20, then down.", step], figure=seen,
                 worked=graph(edges, counts, guides=[(guess, 20)])),
        question("better_source", "Which is better for finding the median of "
                 "these times, the cards or the graph? Explain.",
                 "The cards",
                 ["They show every exact time. The graph is made from groups."],
                 figure=seen),
        question("exact_longest", "Someone sees only the graph. Can they find "
                 "the longest time exactly? Explain.", "No",
                 ["They only know that it is less than %d minutes." % (
                     edges[-1])], figure=seen)]


def clear_gap(edges, first, second):
    """Both comparisons differ by a minute or more, so a graph shows them."""
    a, b = quartiles(edges, first), quartiles(edges, second)
    return (a[1] - b[1] >= 1 and (a[2] - a[0]) - (b[2] - b[0]) >= 1
            and first[2:] != second[2:])


def two_queues(seed):
    """Queues R and S. S keeps the shared numbers when the gap is clear."""
    turn = 0
    while True:
        now = seed + 1000 * turn if seed else 0
        _, edges, first = service(now)
        _, second = second_service(now)
        if clear_gap(edges, first, second):
            return edges, first, second
        clear = [c for c in class_counts(edges, sum(first))
                 if clear_gap(edges, first, c)]
        if clear:
            return edges, first, Random(
                "cumulative.queues.%d" % seed).choice(clear)
        turn += 1


def compare_two(queues, rng):
    edges, first, second = queues
    everyone = sum(first)
    a, b = quartiles(edges, first), quartiles(edges, second)
    spans = [q[2] - q[0] for q in (a, b)]
    quarter = F(everyone, 4)
    top = 3 if first[3] != second[3] else 2
    over = [everyone - running(c)[top] for c in (first, second)]
    drawn = lambda guides=(), tall=None: chart(
        time_axis(edges), total_axis(everyone),
        lines=[curve(edges, first), curve(edges, second, "b")],
        key=(("R", "a"), ("S", "b")), guides=guides, tall=tall)
    seen = above(together(
        given("The graphs show how long people waited in queues R and S."),
        drawn(tall=READING)))
    return [
        question("graph_median", "Estimate the median time for queue S.",
                 "%s minutes" % num(b[1]),
                 ["Go across from %s to the line for S, then down." % num(
                     2 * quarter)], figure=seen,
                 worked=drawn([(b[1], 2 * quarter)])),
        question("graph_iqr", "Estimate the interquartile range for queue S.",
                 "%s minutes" % num(spans[1]),
                 ["%s − %s = %s" % (num(b[2]), num(b[0]), num(spans[1]))],
                 figure=seen, worked=drawn([
                     (b[0], quarter), (b[2], 3 * quarter)])),
        question("compare_queues", "Use the medians and the interquartile "
                 "ranges to compare the two queues.",
                 "Queue S was usually shorter and more consistent.",
                 ["Median: S %s minutes, R %s minutes" % (num(b[1]),
                                                          num(a[1])),
                  "Interquartile range: S %s minutes, R %s minutes" % (
                      num(spans[1]), num(spans[0]))], figure=seen),
        question("more_above", "Which queue has more people who waited at least "
                 "%d minutes?" % edges[top],
                 "Queue " + "RS"[over[1] > over[0]],
                 ["R: %d − %d = %d" % (everyone, everyone - over[0], over[0]),
                  "S: %d − %d = %d" % (everyone, everyone - over[1],
                                       over[1])], figure=seen)]


SHOPS = ("a shop", "a bakery", "a florist", "a warehouse")


def random_groups(rng, edge_sets, totals, high):
    """Fresh classes and counts that add to one of the totals."""
    edges, total = rng.choice(edge_sets), rng.choice(totals)
    counts = [rng.randint(2, high) for _ in range(len(edges) - 2)]
    counts.append(total - sum(counts))
    need(2 <= counts[-1] <= high)
    return edges, tuple(counts)


def delivery_target(rng):
    shop = pick(rng, SHOPS[0], SHOPS)
    edges, counts = chosen(rng, ((0, 2, 6, 10, 16), (8, 24, 20, 8)),
                           lambda r: random_groups(r, (
        (0, 2, 6, 10, 16), (0, 4, 8, 12, 20), (0, 2, 4, 10, 16),
        (0, 3, 6, 10, 18)), (40, 60, 80), 30))
    everyone = sum(counts)
    cuts = whole_cuts(edges, counts, edges[2], edges[3])
    need(cuts)
    cut = pick(rng, 8, cuts)
    under = below(edges, counts, cut)
    share = 100 * under / everyone
    sure, _ = certain_and_possible(edges, counts, cut)
    target = pick(rng, 65, range(50, 95, 5))
    must = F(target * everyone, 100)
    need(ordinary(share) and must.denominator == 1 and sure < must < under
         and share - target <= 10)
    middle, step = reading(edges, counts, F(everyone, 2))
    exact = finite(middle, 1)
    near = rounded(middle, 1)
    x = scale("Time (hours)", edges[-1], 2, 1)
    words = given("The table shows the times of %d deliveries from %s." % (
        everyone, shop))
    inside, short = counts[2], int(must) - sure
    late = cut + 1 if cut + 1 < edges[3] else cut
    groups = partial(group_table, "Time, t (hours)", "t", edges, counts)
    seen = above(together(words, groups(across=True),
                          graph(edges, counts, x, blank=True)))
    alone = above(together(words, groups()))
    return [
        question("draw_graph", "Draw a cumulative frequency graph.",
                 "Points " + ", ".join("(%d, %d)" % p for p in zip(
                     edges, running(counts))),
                 ["Find the running totals first. Start at (0, 0)."],
                 figure=seen, worked=graph(edges, counts, x)),
        question("graph_median", "Estimate the median delivery time."
                 + ("" if exact else " Give your answer to 1 decimal place."),
                 "%s hours" % num(near),
                 ["Go across from %d, then down." % (everyone // 2), step,
                  CLOSE], figure=alone,
                 worked=graph(edges, counts, x, guides=[(middle,
                                                         everyone // 2)])),
        question("percent_below", "Estimate the percentage of these deliveries "
                 "that took less than %d hours." % cut, num(share) + "%",
                 ["%s of the %d deliveries: %s/%d × 100 = %s" % (
                     num(under), everyone, num(under), everyone,
                     num(share))], figure=alone),
        question("certain_target", "The owner says that at least %d%% of these "
                 "%d deliveries took less than %d hours. Does the table prove "
                 "this? Use the frequencies to explain." % (
                     target, everyone, cut), "No. It is possible, but not certain.",
                 ["%d%% of %d is %s deliveries. Only %d must have taken less "
                  "than %d hours." % (target, everyone, num(must), sure, cut),
                  "At least %d of the %d in the class %s would also be needed."
                  % (short, inside, classes(edges, "t")[2]),
                  "The table does not show this. All %d could have taken %d "
                  "hours." % (inside, late)], figure=alone)]


# ---- D. Independent practice -----------------------------------------

TRIPS = ("drivers", "cyclists", "commuters", "couriers")


def practice_one(rng):
    people = pick(rng, TRIPS[0], TRIPS)
    edges, counts = chosen(rng, ((0, 10, 20, 30, 50), (12, 30, 12, 6)),
                           lambda r: random_groups(r, (
        (0, 10, 20, 30, 50), (0, 5, 10, 20, 30), (0, 10, 30, 40, 50),
        (0, 5, 15, 20, 30)), (40, 60, 80), 36))
    everyone = sum(counts)
    wanted, found = three_reads(edges, counts)
    need(all(finite(f, 1) for f in found)
         and sum(f > edges[1] for f in found[:1]) == 1
         and any(found[0] < e < found[2] for e in edges))
    cuts = whole_cuts(edges, counts, edges[2], edges[3])
    need(cuts)
    cut = pick(rng, 25, cuts)
    over = everyone - below(edges, counts, cut)
    need(over < everyone and F(over, everyone).denominator <= 10)
    x = scale("Distance (km)", edges[-1], 5, 1)
    rows = partial(group_table, "Distance, d (km)", "d", edges)
    intro = given("The graph shows how far some %s travelled." % people)
    picture = graph(edges, counts, x, tall=205)
    seen = above(together(intro, picture, rows([""] * 4, across=True)))
    alone = above(together(intro, picture))
    quart = lambda name, i: question(
        "one_quartile", "Estimate the %s quartile." % name,
        "%s km" % num(found[i]),
        ["Go across from %s, then down." % num(wanted[i]),
         reading(edges, counts, wanted[i])[1]], figure=alone,
        worked=graph(edges, counts, x, guides=[(found[i], wanted[i])]))
    return [
        question("undo_all", "Use the graph to complete the frequency table.",
                 joined(counts),
                 ["Subtract each total from the next: %s" % listed(
                     running(counts))], figure=seen, worked=rows(counts)),
        quart("lower", 0), quart("upper", 2),
        question("fraction_above", "Estimate the fraction of the %s who "
                 "travelled at least %d km. Give it in its simplest form." % (
                     people, cut), simplest(int(over), everyone),
                 ["%d − %s = %s" % (everyone, num(everyone - over),
                                    num(over)),
                  "%s/%d = %s" % (num(over), everyone,
                                  simplest(int(over), everyone))]
                 if simplest(int(over), everyone) != "%s/%d" % (
                     num(over), everyone) else
                 ["%d − %s = %s" % (everyone, num(everyone - over),
                                    num(over))], figure=alone)]


def practice_two(rng):
    edges, counts = chosen(rng, ((20, 25, 35, 40, 50), (10, 60, 20, 10)),
                           lambda r: random_groups(r, (
        (20, 25, 35, 40, 50), (20, 30, 35, 45, 50), (30, 35, 45, 50, 60),
        (30, 40, 45, 55, 60)), (100,), 60))
    share = pick(rng, 40, range(20, 85, 5))
    limit, step = reading(edges, counts, share)
    lows = whole_cuts(edges, counts, edges[1], edges[2])
    highs = whole_cuts(edges, counts, edges[2], edges[3])
    need(lows and highs)
    low, high = pick(rng, 28, lows), pick(rng, 38, highs)
    a, b = below(edges, counts, low), below(edges, counts, high)
    cut = pick(rng, 36, highs)
    guess = below(edges, counts, cut)
    sure, most = certain_and_possible(edges, counts, cut)
    claim = pick(rng, 75, (int(guess) + 1, int(guess) + 2, int(guess) + 3))
    need(finite(limit, 1) and limit not in edges and claim < most
         and guess > sure)
    x = scale("Time (minutes)", edges[-1], 5, 1, edges[0])
    words = given("The table shows the finish times in a race.")
    groups = partial(group_table, "Time, t (minutes)", "t", edges, counts)
    seen = above(together(words, groups(across=True),
                          graph(edges, counts, x, blank=True)))
    alone = above(together(words, groups()))
    return [
        question("draw_graph", "Draw a cumulative frequency graph.",
                 "Points " + ", ".join("(%d, %d)" % p for p in zip(
                     edges, running(counts))),
                 ["No one finished in less than %d minutes, so start at (%d, "
                  "0)." % (edges[0], edges[0])], figure=seen,
                 worked=graph(edges, counts, x)),
        question("cut_off", "The fastest %d%% of the runners win a medal. "
                 "Estimate the time that they must beat." % share,
                 "%s minutes" % num(limit),
                 ["%d%% of 100 is %d. Go across from %d, then down." % (
                     share, share, share), step], figure=alone,
                 worked=graph(edges, counts, x, guides=[(limit, share)])),
        question("from_to", "Estimate how many runners took from %d minutes up "
                 "to %d minutes." % (low, high), num(b - a),
                 ["%s − %s = %s" % (num(b), num(a), num(b - a))],
                 figure=alone, worked=graph(edges, counts, x, guides=[
                     (low, a), (high, b)])),
        question("disputed_claim", "An organiser says, “At least %d runners "
                 "took less than %d minutes.” What can you say about this "
                 "claim?" % (claim, cut),
                 "It could be true, but it is not certain.",
                 ["The estimate is %s." % num(guess),
                  "The exact number is from %d to %d." % (sure, most)],
                 figure=alone)]


# ---- The ladder ------------------------------------------------------

def sections(seed):
    case = service(seed)
    builders = (
        count_to_limit, running_totals, partial(grouped_times, case),
        undo_totals, partial(draw_graph, case), partial(read_up, case),
        partial(read_down, case), partial(above_and_between, case),
        partial(quartile_stage, case), partial(grouping_cost,
                                               differing(seed)),
        partial(compare_two, two_queues(seed)), delivery_target, practice_one,
        practice_two)
    yield from ladder_kit.vary("statistics.cumulative", builders, plan.STAGES,
                               seed, plan.expected_form, attempts=20000)

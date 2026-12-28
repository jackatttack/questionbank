"""Frequency tables and polygons v1: what a table keeps, and what it hides.

Role: generate · Part of: questionbank/statistics · Pure

All 14 stages, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/STATS_TABLES.txt. Tables, charts and the waiting times that other
Statistics ladders also use are in statistics_work.py. A blank for the student
and its finished drawing are always built from the same rows or axes.
"""

from collections import Counter
from fractions import Fraction as F
from functools import partial

from . import ladder_kit
from . import tables_plan as plan
from .probability_work import chosen, need, pick
from .statistics_work import (
    WORDS, above, asker, beside, cards, chart, classes, finite,
    given, grouped, joined, listed, median, middles, num, ordinal, points,
    ratio, rounded, scale, simplest, stem, table, together, waiting)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)


def plus(values):
    return " + ".join(num(v) for v in values)


def spread_out(values, counts):
    return [v for v, c in zip(values, counts) for _ in range(c)]


def middle_steps(values, counts):
    """How to count into a frequency table for the median."""
    whole, total = spread_out(values, counts), sum(counts)
    if total % 2:
        place = total // 2 + 1
        return ["The middle of %d values is the %s." % (
            total, ordinal(place)), "Count along the frequencies."]
    a, b = whole[total // 2 - 1:total // 2 + 1]
    return ["The middle of %d values is between the %s and the %s." % (
        total, ordinal(total // 2), ordinal(total // 2 + 1)),
            "Both are %s." % num(a) if a == b else
            "These are %s and %s. (%s + %s) ÷ 2 = %s" % (
                num(a), num(b), num(a), num(b), num(F(a + b, 2)))]


# ---- A. Establish meaning --------------------------------------------

def count_repeats(rng):
    goals = [2, 1, 0, 2, 1, 3, 2, 0, 2, 1]
    if rng is not None:
        goals = [rng.randint(0, 4) for _ in range(rng.randint(9, 12))]
    values = list(range(max(goals) + 1))
    counts = [goals.count(v) for v in values]
    top = max(counts)
    need(max(goals) >= 3 and counts[0] >= 1 and min(counts) >= 1
         and counts.count(top) == 1 and goals != sorted(goals))
    matches = cards(goals)
    seen = above(matches)
    heading = ["Goals", "Frequency"]
    best = values[counts.index(top)]
    return [
        question("order_list", "Write the numbers of goals in order, smallest "
                 "first.", listed(sorted(goals)),
                 ["Keep every repeat, and keep the zeros."], figure=seen),
        question("make_table", "Complete the frequency table.",
                 "Frequencies %s" % listed(counts),
                 ["Count the cards that show each number."],
                 figure=beside(table([heading] + [[v, ""] for v in values]),
                               matches),
                 worked=table([heading] + [[v, c] for v, c in zip(
                     values, counts)])),
        question("common_value", "Which number of goals was most common?",
                 best, ["%d is on %d cards, more than any other number." % (
                     best, top)], figure=seen),
        question("check_total", "How can you use the frequencies to check that "
                 "you have counted every match?",
                 "They should add to %d." % len(goals),
                 ["%s = %d, and there are %d cards." % (
                     plus(counts), len(goals), len(goals))], figure=seen)]


def expand_again(rng):
    values = list(pick(rng, (1, 2, 3, 4), (
        (1, 2, 3, 4), (2, 3, 4, 5), (3, 4, 5, 6), (5, 6, 7, 8),
        (2, 4, 6, 8), (5, 10, 15, 20))))
    counts = list(chosen(rng, (2, 0, 3, 1), lambda r: [
        r.randint(1, 4) for _ in range(4)]))
    if rng is not None:
        counts[rng.choice((1, 2))] = 0
    need(counts.count(0) == 1 and 6 <= sum(counts) <= 9)
    gap = values[counts.index(0)]
    last = pick(rng, values[3], [v for v, c in zip(values, counts) if c])
    whole = spread_out(values, counts)
    seen = above(table([["Number"] + values, ["Frequency"] + counts]))
    return [
        question("count_table", "How many cards are in the pack?",
                 sum(counts), ["%s = %d" % (plus(counts), sum(counts))],
                 figure=seen),
        question("expand_table", "Write out the numbers on all the cards, "
                 "smallest first.", listed(whole),
                 ["Write each number as many times as its frequency."],
                 figure=seen),
        question("zero_row", "The table has a column for %d, but %d is not in "
                 "your list. Why?" % (gap, gap),
                 "No card shows %d." % gap,
                 ["A frequency of 0 means it never happened."], figure=seen),
        question("unknown_order", "The cards are turned over one at a time. "
                 "Could the first card show %d? Explain." % last, "Yes",
                 ["At least one card shows %d, and the table does not keep "
                  "the order." % last], figure=seen)]


# (heading, counted, one person, people, what they did)
HABITS = (
    ("Books read", "books", "child", "children", "read"),
    ("Goals scored", "goals", "player", "players", "scored"),
    ("Pets owned", "pets", "family", "families", "own"),
    ("Cakes bought", "cakes", "customer", "customers", "bought"),
    ("Films seen", "films", "student", "students", "saw"),
)


def count_or_total(rng):
    heading, things, one, people, did = pick(rng, HABITS[0], HABITS)
    counts = chosen(rng, (3, 5, 4, 2), lambda r: [
        r.randint(1, 9) for _ in range(4)])
    values = [0, 1, 2, 3]
    row = pick(rng, 2, (2, 3))
    many, total = sum(counts), sum(v * c for v, c in zip(values, counts))
    need(len(set(counts)) >= 3 and total % many and many > 9
         and many != total and counts[row] > 1)
    mean = F(total, many)
    seen = above(table([[heading] + values,
                        ["Number of " + people] + list(counts)]))
    exact = finite(mean)
    return [
        question("count_table", "How many %s are there?" % people, many,
                 ["%s = %d" % (plus(counts), many)], figure=seen),
        question("row_product", "Look at the %s who %s %s %s each. How many %s "
                 "is that altogether?" % (people, did, WORDS[row], things,
                                          things),
                 row * counts[row], ["%d × %d = %d" % (
                     row, counts[row], row * counts[row])], figure=seen),
        question("total_products", "What is the total number of %s for all "
                 "the %s?" % (things, people), total,
                 ["%s = %d" % (" + ".join("%d × %d" % (v, c) for v, c in zip(
                     values, counts)), total)], figure=seen),
        question("mean_table", "Find the mean number of %s for each %s. Give a "
                 "fraction, or a decimal to 2 decimal places." % (
                     things, one),
                 "%s or %s" % (simplest(total, many),
                               num(rounded(mean, 2))),
                 ["Total %s ÷ number of %s" % (things, people),
                  "%d ÷ %d %s %s" % (total, many, "=" if exact else "≈",
                                     num(rounded(mean, 2)))], figure=seen)]


def in_position(rng):
    counts = chosen(rng, (3, 4, 2, 6, 1), lambda r: [
        r.randint(1, 6) for _ in range(r.randint(4, 7))])
    start = pick(rng, 1, (1, 1, 2, 3, 5))
    values = [start + i for i in range(len(counts))]
    whole, total = spread_out(values, counts), sum(counts)
    row = pick(rng, 1, (1, 2))
    before = sum(counts[:row])
    place = before + counts[row] + 1
    need(total % 2 == 0 and counts[row] >= 2 and total >= 12
         and whole[total // 2 - 1] == whole[total // 2]
         and place != total and place not in (total // 2, total // 2 + 1)
         or rng is None)
    seen = above(table([["Score"] + values, ["Frequency"] + list(counts)]))
    first, last = before + 1, before + counts[row]
    return [
        question("positions", "Which positions have a score of %d?" % (
            values[row]), "%s to %s" % (ordinal(first), ordinal(last)),
                 ["There %s %d score%s below %d, so start at the %s." % (
                     "is" if before == 1 else "are", before,
                     "" if before == 1 else "s", values[row],
                     ordinal(first))], figure=seen),
        question("nth_value", "What is the %s score?" % ordinal(place),
                 whole[place - 1],
                 ["The first %d scores are %d or less, so the %s is in the "
                  "next column." % (last, values[row], ordinal(place))],
                 figure=seen),
        question("median_table", "Find the median score.",
                 num(median(whole)), middle_steps(values, counts),
                 figure=seen),
        question("range_table", "Find the range of the scores.",
                 values[-1] - values[0],
                 ["%d − %d = %d" % (values[-1], values[0],
                                    values[-1] - values[0]),
                  "Use the scores, not the frequencies."], figure=seen)]


# ---- B. Construct and interpret --------------------------------------

def missing_entry(rng):
    counts = list(chosen(rng, (4, 6, 7, 3), lambda r: [
        r.randint(2, 11) for _ in range(4)]))
    total = sum(counts)
    start = pick(rng, 0, (0, 1, 2, 4, 6))
    values = [start + i for i in range(4)]
    whole = spread_out(values, counts)
    lost = pick(rng, 2, (1, 2))
    row = pick(rng, 2, (1, 2, 3))          # the first score that counts
    limit, more = values[row] - 1, sum(counts[row:])
    need(total in (16, 20, 24, 30, 36, 40) and total % 2 == 0
         and whole[total // 2] == whole[total // 2 - 1] + 1
         and counts.count(max(counts)) == 1 and counts[lost] == max(counts)
         and simplest(more, total) != ratio(more, total))
    shown = [c if i != lost else "" for i, c in enumerate(counts)]
    others = [c for i, c in enumerate(counts) if i != lost]
    seen = above(together(
        given("%d pupils took a quiz. The table shows their scores." % total),
        table([["Score"] + values, ["Frequency"] + shown])))
    return [
        question("missing_frequency", "Find the missing frequency.",
                 counts[lost], ["%d − %s = %d" % (
                     total, " − ".join(map(str, others)), counts[lost])],
                 figure=seen),
        question("mode_table", "Find the mode.", values[lost],
                 ["%d has the largest frequency, %d." % (
                     values[lost], counts[lost])], figure=seen),
        question("median_table", "Find the median score.",
                 num(median(whole)), middle_steps(values, counts),
                 figure=seen),
        question("fraction_above", "What fraction of the pupils scored more "
                 "than %d? Give it in its simplest form." % limit,
                 simplest(more, total),
                 ["%s = %d" % (plus(counts[row:]), more)] * (row < 3)
                 + ["%d/%d = %s" % (more, total, simplest(more, total))],
                 figure=seen)]


# (group, one kind and the other, one member of the second kind,
#  sentence, what a member of the first group does if in the second kind)
CLUBS = (
    (("juniors", "seniors"), ("Swim", "Run"), "swim", "run",
     "Everyone either swims or runs.", "runners"),
    (("adults", "children"), ("Bus", "Train"), "came by bus",
     "came by train", "Everyone came by bus or by train.",
     "people who came by train"),
    (("teachers", "students"), ("Tea", "Juice"), "chose tea", "chose juice",
     "Everyone chose either tea or juice.", "people who chose juice"),
    (("boys", "girls"), ("Art", "Music"), "chose art", "chose music",
     "Everyone chose either art or music.", "people who chose music"),
    (("members", "guests"), ("Pool", "Gym"), "used the pool",
     "used the gym", "Everyone used either the pool or the gym.",
     "people who used the gym"),
)


def two_variables(rng):
    groups, kinds, does, other, rule, second = pick(rng, CLUBS[0], CLUBS)
    (a, b), (c, d) = chosen(rng, ((7, 5), (8, 10)), lambda r: tuple(
        (r.randint(3, 16), r.randint(3, 16)) for _ in range(2)))
    top, low, right, whole = a + b, c + d, b + d, a + b + c + d
    need(len({a, b, c, d}) == 4 and right != top and top != low
         and simplest(b, right) != ratio(b, right)
         and simplest(b, right) != simplest(b, top) and whole <= 50)
    facts = given(
        "There are %d %s and %d %s. %s" % (top, groups[0], low, groups[1],
                                           rule),
        "%d %s and %d %s %s." % (a, groups[0], c, groups[1], does))
    seen = above(facts)
    heading = [""] + list(kinds) + ["Total"]
    names = [g.capitalize() for g in groups] + ["Total"]
    done = [[a, b, top], [c, d, low], [a + c, right, whole]]
    reduce = lambda x, y: ["%d/%d = %s" % (x, y, simplest(x, y))] if (
        simplest(x, y) != ratio(x, y)) else []
    return [
        question("two_way", "Complete the two-way table.",
                 "%s %d and %d, %s %d and %d" % (names[0], a, b, groups[1],
                                                 c, d),
                 ["%d − %d = %d" % (top, a, b), "%d − %d = %d" % (low, c, d)],
                 figure=beside(table([heading] + [[n, "", "", ""]
                                                  for n in names]), facts),
                 worked=table([heading] + [[n] + r for n, r in zip(
                     names, done)])),
        question("margin_total", "How many people %s?" % other, right,
                 ["%d + %d = %d" % (b, d, right)], figure=seen),
        question("share_of_column", "What fraction of the %s are %s? Give it "
                 "in its simplest form." % (second, groups[0]),
                 simplest(b, right),
                 ["There are %d %s. This is the whole." % (right, second)]
                 + reduce(b, right), figure=seen),
        question("share_of_row", "What fraction of the %s %s? Give it in its "
                 "simplest form." % (groups[0], other), simplest(b, top),
                 ["There are %d %s. This is the whole." % (top, groups[0])]
                 + reduce(b, top), figure=seen)]


# (what was measured, one of them, largest, unit in words, short unit)
MEASURED = (
    ("journey times", "time", "longest", "minutes", "min"),
    ("masses of some parcels", "mass", "largest", "kilograms", "kg"),
    ("heights of some plants", "height", "largest", "centimetres", "cm"),
    ("ages of some visitors", "age", "greatest", "years", "years"),
    ("lengths of some phone calls", "call", "longest", "minutes", "min"),
)


def leaf_rows(values, stems):
    return [[v % 10 for v in sorted(values) if v // 10 == s] for s in stems]


def read_stems(rng):
    things, one, most, unit, short = pick(rng, MEASURED[0], MEASURED)
    values = chosen(rng, (12, 14, 14, 19, 20, 23, 25, 31), lambda r: (
        lambda base: [10 * base + r.randint(0, 9) + 10 * r.randrange(3)
                      for _ in range(r.choice((8, 10)))])(r.randint(1, 5)))
    values = sorted(values)
    stems = sorted({v // 10 for v in values})
    often = Counter(values).most_common()
    half = len(values) // 2
    need(stems == list(range(stems[0], stems[0] + 3))
         and often[0][1] == 2 and often[1][1] == 1
         and values[half - 1] // 10 != values[half] // 10
         and all(v < 100 for v in values))
    leaves = leaf_rows(values, stems)
    s, leaf = stems[0], leaves[0][0]
    fig = stem(stems, leaves, ["%d | %d means %d %s" % (
        s, leaf, 10 * s + leaf, short)])
    seen = above(together(given("The diagram shows the %s, in %s." % (
        things, unit)), fig))
    a, b = values[half - 1:half + 1]
    return [
        question("stem_largest", "What is the %s %s?" % (most, one),
                 "%d %s" % (values[-1], short),
                 ["Read the last leaf with its stem."], figure=seen),
        question("stem_mode", "Find the mode.", "%d %s" % (
            often[0][0], short),
                 ["The leaf %d is repeated on the stem %d." % (
                     often[0][0] % 10, often[0][0] // 10)], figure=seen),
        question("stem_median", "Find the median.",
                 "%s %s" % (num(F(a + b, 2)), short),
                 ["There are %d values, so use the %s and the %s." % (
                     len(values), ordinal(half), ordinal(half + 1)),
                  "(%d + %d) ÷ 2 = %s" % (a, b, num(F(a + b, 2)))],
                 figure=seen),
        question("stem_keeps", "A table groups these values in tens. What does "
                 "the stem and leaf diagram keep that the table loses?",
                 "Every individual value",
                 ["The table would only show %s." % joined(
                     len(row) for row in leaves)], figure=seen)]


# (what was measured, longer/heavier, unit in words, short unit)
SMALL = (
    ("leaves", "lengths", "longer", "centimetres", "cm"),
    ("kittens", "masses", "heavier", "kilograms", "kg"),
    ("jumps", "lengths", "longer", "metres", "m"),
    ("bags of apples", "masses", "heavier", "kilograms", "kg"),
    ("seedlings", "heights", "taller", "centimetres", "cm"),
)


def make_stems(rng):
    things, measure, more, unit, short = pick(rng, SMALL[0], SMALL)
    tenths = chosen(rng, (24, 19, 31, 21, 24, 12, 30, 20), lambda r: (
        lambda base: [10 * base + r.randint(0, 29) for _ in range(8)])(
            r.randint(1, 6)))
    tenths = list(tenths)
    ranked = sorted(tenths)
    stems = sorted({v // 10 for v in tenths})
    need(len(stems) == 3)
    mark = 10 * stems[1]
    need(mark in tenths and ranked != tenths
         and max(Counter(tenths).values()) == 2
         and len(set(tenths)) == 7 and tenths.count(mark) == 1
         and ranked[3] != ranked[4])
    leaves = leaf_rows(tenths, stems)
    text = lambda v: "%d.%d" % divmod(v, 10)
    lead = stems[1], leaves[1][-1]
    keys = ["%d | %d means %d.%d %s" % (*lead, *lead, short)]
    seen = above(together(
        given("These are the %s of %d %s, in %s." % (measure, len(tenths),
                                                     things, unit)),
        cards([text(v) for v in tenths])))
    middle = F(ranked[3] + ranked[4], 20)
    beyond = sum(v > mark for v in tenths)
    return [
        question("stem_draw", "Complete the ordered stem and leaf diagram. "
                 "Include a key.",
                 "Leaves: " + "; ".join("%d | %s" % (s, " ".join(map(
                     str, row))) for s, row in zip(stems, leaves)),
                 ["%d values, so %d leaves. Any correct key is fine." % (
                     len(tenths), len(tenths))],
                 figure=beside(stem(stems, leaves, keys, blank=True),
                               *seen["parts"]),
                 worked=stem(stems, leaves, keys)),
        question("stem_range", "Find the range.", "%s %s" % (
            num(F(ranked[-1] - ranked[0], 10)), short),
                 ["%s − %s = %s" % (text(ranked[-1]), text(ranked[0]),
                                    num(F(ranked[-1] - ranked[0], 10)))],
                 figure=seen),
        question("stem_count", "How many are %s than %d %s?" % (
            more, stems[1], {"cm": "cm", "kg": "kg", "m": "m"}[short]),
                 beyond, ["Do not count the one that is exactly %d %s." % (
                     stems[1], short)], figure=seen),
        question("stem_median", "Find the median.",
                 "%s %s" % (num(middle), short),
                 ["Use the 4th and the 5th values.", "(%s + %s) ÷ 2 = %s" % (
                     text(ranked[3]), text(ranked[4]), num(middle))],
                 figure=seen)]


# ---- C. Reason and challenge -----------------------------------------

def boundaries(rng):
    times = [0, 3, 4, 4, 7, 8, 11, 12, 15]
    width = 4
    if rng is not None:
        width = rng.choice((4, 6, 10))
        times = [rng.randint(0, 4 * width - 1)
                 for _ in range(rng.randint(8, 11))]
    edges = [width * i for i in range(5)]
    counts = grouped(times, edges)
    need(min(counts) >= 1 and sum(t in edges[1:4] for t in times) >= 2
         and max(times) != 4 * width - 1 or rng is None)
    names = classes(edges, "t")
    mark = next(e for e in edges[1:4] if e in times)
    row = edges.index(mark)
    mids = middles(edges)
    total = sum(m * c for m, c in zip(mids, counts))
    mean = F(total) / len(times)
    heading = ["Time, t (minutes)", "Frequency"]
    if rng is not None:
        rng.shuffle(times)
    blank = table([heading] + [[n, ""] for n in names])
    done = table([heading] + [[n, c] for n, c in zip(names, counts)])
    seen = above(together(cards(["%d" % t for t in times]), blank))
    exact = finite(mean, 1)
    return [
        question("class_of", "Which class does a time of %d minutes go in?"
                 % mark, names[row],
                 ["%d is allowed at the start of this class, but not at the "
                  "end of the class before it." % mark], figure=seen),
        question("group_list", "Complete the grouped frequency table.",
                 "Frequencies %s" % listed(counts),
                 ["%s = %d, and there are %d cards." % (
                     plus(counts), len(times), len(times))], figure=seen,
                 worked=done),
        question("exact_largest", "Someone sees only your completed table. Can "
                 "they find the longest time exactly? Explain.", "No",
                 ["They only know that it is in the class %s." % names[3]],
                 figure=seen),
        question("grouped_mean", "Use the midpoint of each class to estimate "
                 "the mean time. Give your answer to 1 decimal place.",
                 "%s minutes" % num(rounded(mean, 1)),
                 ["%s = %s" % (" + ".join("%d × %s" % (c, num(m)) for c, m in
                                          zip(counts, mids)), num(total)),
                  "%s ÷ %d %s %s" % (num(total), len(times),
                                     "=" if exact else "≈",
                                     num(rounded(mean, 1)))], figure=seen)]


def one_list(case, rng):
    times, edges, counts = case
    order = [times[10 * row + column] for column in range(10)
             for row in range(4)]
    if rng is not None:
        rng.shuffle(order)
    names = classes(edges, "t")
    total, mids = sum(times), middles(edges)
    guess = sum(m * c for m, c in zip(mids, counts))
    exact, estimate = F(total, 40), F(guess) / 40
    gap = abs(estimate - exact)
    cut = edges[1] // 2
    need(all(finite(v, 3) for v in (exact, estimate, gap)))
    heading = ["Time, t (minutes)", "Frequency"]
    seen = above(together(cards(order, columns=10),
                          table([heading] + [[n, ""] for n in names])))
    way = "high" if estimate > exact else "low"
    return [
        question("group_list", "Complete the grouped frequency table.",
                 "Frequencies %s" % listed(counts),
                 ["Check: %s = 40" % plus(counts)], figure=seen,
                 worked=table([heading] + [[n, c] for n, c in zip(
                     names, counts)])),
        question("under_boundary", "Use your table to find how many people "
                 "waited less than %d minutes." % edges[2],
                 counts[0] + counts[1],
                 ["%d is a class boundary, so add the first two rows." % (
                     edges[2]), "%d + %d = %d" % (
                         counts[0], counts[1], counts[0] + counts[1])],
                 figure=seen),
        question("inside_class", "A person who sees only your table is asked "
                 "how many people waited less than %d minutes. What can they "
                 "say?" % cut,
                 "Somewhere from 0 to %d people" % counts[0],
                 ["%d is inside the first class. The table does not show where "
                  "the %d times are." % (cut, counts[0])], figure=seen),
        question("estimate_or_exact", "The 40 times add to %d minutes. Use "
                 "your table to estimate the mean, then compare your estimate "
                 "with the exact mean." % total,
                 "Estimate %s, exact %s, so %s too %s" % (
                     num(estimate), num(exact), num(gap), way),
                 ["%s = %s" % (" + ".join("%d × %s" % (c, num(m)) for c, m in
                                          zip(counts, mids)), num(guess)),
                  "Estimate: %s ÷ 40 = %s" % (num(guess), num(estimate)),
                  "Exact: %d ÷ 40 = %s" % (total, num(exact))],
                 figure=seen)]


# (measure, letter, unit in words, short unit)
SAMPLES = (
    ("Mass", "m", "grams", "g"),
    ("Length", "l", "centimetres", "cm"),
    ("Mass", "m", "kilograms", "kg"),
    ("Height", "h", "centimetres", "cm"),
)


def polygon_axes(measure, unit, letter, edges, high):
    width = edges[1] - edges[0]
    return (scale("%s, %s (%s)" % (measure, letter, unit), edges[-1], width,
                  F(width, 2), edges[0]),
            scale("Frequency", high, 2, 1))


def midpoints(rng):
    measure, letter, unit, _ = pick(rng, SAMPLES[0], SAMPLES)
    counts = chosen(rng, (3, 8, 6, 3), lambda r: [
        r.randint(1, 10) for _ in range(4)])
    width = pick(rng, 10, (10, 20, 4, 6))
    edges = [width * i for i in range(5)]
    top = max(counts)
    need(list(counts).count(top) == 1 and len(set(counts)) >= 3
         and max(counts) - min(counts) >= 4 and top >= 6)
    best = list(counts).index(top)
    names, mids = classes(edges, letter), middles(edges)
    heading = ["%s, %s (%s)" % (measure, letter, unit), "Frequency",
               "Midpoint"]
    rows = lambda last: table([heading] + [[n, c, m] for n, c, m in zip(
        names, counts, last)])
    x, y = polygon_axes(measure, unit, letter, edges, 10)
    dots_at = list(zip(mids, counts))
    seen = above(together(rows([""] * 4), chart(x, y)))
    facts = above(rows([""] * 4))          # when a question stands alone
    return [
        question("midpoints", "Complete the midpoint column.",
                 "Midpoints %s" % listed(mids),
                 ["(%d + %d) ÷ 2 = %s" % (edges[0], edges[1], num(mids[0]))],
                 figure=seen, worked=rows([num(m) for m in mids])),
        question("polygon", "Draw the frequency polygon.",
                 "Join " + ", ".join("(%s, %d)" % (num(a), b)
                                     for a, b in dots_at),
                 ["Join the points in order. Stop at the first and the last "
                  "points."], figure=seen,
                 worked=chart(x, y, lines=[points(dots_at)])),
        question("modal_class", "Which class contains the most items?",
                 names[best], ["Its frequency is %d, the largest." % top],
                 figure=facts),
        question("why_midpoint", "A pupil plots the frequency for %s above %d. "
                 "What is wrong?" % (names[best], edges[best + 1]),
                 "The point should be above %s." % num(mids[best]),
                 ["%d is the end of the class. The midpoint stands for all the "
                  "items in it." % edges[best + 1]], figure=facts)]


def two_samples(rng):
    measure, letter, unit, short = pick(rng, SAMPLES[0], SAMPLES)
    first, second = chosen(rng, ((3, 8, 6, 3), (1, 4, 9, 6)), lambda r: tuple(
        tuple(r.randint(1, 10) for _ in range(4)) for _ in range(2)))
    width = pick(rng, 10, (10, 20, 4, 6))
    total = sum(first)
    need(total == sum(second) and total in (20, 24, 25, 30)
         and first != second)
    edges = [width * i for i in range(5)]
    mids = middles(edges)
    names = classes(edges, letter)
    means = [sum(m * c for m, c in zip(mids, s)) / F(total)
             for s in (first, second)]
    high = [s[2] + s[3] for s in (first, second)]
    need(all(finite(m, 2) for m in means)
         and abs(high[0] - high[1]) >= 4
         and (means[0] > means[1]) == (high[0] > high[1])
         and abs(means[0] - means[1]) >= F(width, 4)
         and (max(first) != max(second)
              or first.index(max(first)) != second.index(max(second))))
    up = 0 if means[0] > means[1] else 1
    big, small = "AB"[up], "AB"[1 - up]
    heading = ["%s, %s (%s)" % (measure, letter, unit), "Sample A",
               "Sample B"]
    x, y = polygon_axes(measure, unit, letter, edges, 10)
    key = (("Sample A", "a"), ("Sample B", "b"))
    both = table([heading] + [[n, a, b] for n, a, b in zip(names, first,
                                                           second)])
    seen = above(together(both, chart(x, y, key=key)))
    facts = above(both)                    # when a question stands alone
    more = {"Mass": "heavier", "Length": "longer", "Height": "taller"}[measure]
    line = lambda s: " + ".join("%d × %s" % (c, num(m))
                                for c, m in zip(s, mids))
    return [
        question("polygon_pair", "Draw a frequency polygon for each sample on "
                 "the same axes.",
                 "Points above %s" % joined(num(m) for m in mids),
                 ["Plot each frequency above the midpoint of its class."],
                 figure=seen, worked=chart(x, y, lines=[
                     points(zip(mids, first), "a"),
                     points(zip(mids, second), "b")], key=key)),
        question("compare_centres", "Which sample tends to have %s items? Give "
                 "evidence from the table." % more, "Sample %s" % big,
                 ["At least %d %s: %s in %s, and only %s in %s." % (
                     edges[2], short, ratio(high[up], total), big,
                     ratio(high[1 - up], total), small)], figure=facts),
        question("mean_difference", "Estimate the difference between the two "
                 "means.", "Sample %s is about %s %s higher" % (
                     big, num(abs(means[0] - means[1])), short),
                 ["A: (%s) ÷ %d = %s" % (line(first), total, num(means[0])),
                  "B: (%s) ÷ %d = %s" % (line(second), total, num(means[1])),
                  "%s − %s = %s" % (num(means[up]), num(means[1 - up]),
                                    num(abs(means[0] - means[1])))],
                 figure=facts),
        question("overlap", "Must every item in sample %s be %s than every "
                 "item in sample %s? Explain." % (big, more, small), "No",
                 ["%s has an item below %d %s, and %s has one of at least %d "
                  "%s." % (big, edges[1], short, small, edges[3], short)],
                 figure=facts)]


# ---- D. Independent practice -----------------------------------------

# (place, the two parts, sentence part, table names)
VENUES = (
    ("A theatre", "sat in the balcony", "in the balcony",
     ("Balcony", "Other")),
    ("A cinema", "chose the late show", "at the late show",
     ("Late", "Early")),
    ("A stadium", "sat in the north stand", "in the north stand",
     ("North", "Other")),
    ("A museum", "came in the morning", "in the morning",
     ("Morning", "Later")),
)


def practice_one(rng):
    venue, did, where, kinds = pick(rng, VENUES[0], VENUES)
    total, chose, young, both = chosen(rng, (90, 36, 30, 14), lambda r: (
        lambda t: (t, r.randint(20, t - 20), r.randint(20, t - 20),
                   r.randint(6, 40)))(r.choice((60, 80, 90, 100, 120))))
    older, rest = chose - both, young - both
    left = total - chose - rest
    adults = total - young
    need(min(older, rest, left) >= 4 and both != rest
         and simplest(older, adults) != ratio(older, adults)
         and simplest(both, chose) != ratio(both, chose)
         and len({both, rest, older, left}) == 4
         and abs(2 * both - young) <= 8)
    facts = given("%s sold %d tickets. %d people %s." % (
        venue, total, chose, did),
                  "%d people were under 18, and %d of them %s." % (
                      young, both, did),
                  "Everyone else was an adult.")
    seen = above(facts)
    rows = [["", *kinds, "Total"], ["Under 18", both, rest, young],
            ["Adult", older, left, adults],
            ["Total", chose, total - chose, total]]
    most = 2 * both > young
    return [
        question("two_way", "Draw a two-way table for this information.",
                 "Under 18: %d and %d. Adult: %d and %d" % (both, rest, older,
                                                           left),
                 ["Fill in the totals first, then subtract."], figure=seen,
                 worked=table(rows)),
        question("share_of_row", "What fraction of the adults %s? Give it in "
                 "its simplest form." % did, simplest(older, adults),
                 ["%d/%d = %s" % (older, adults, simplest(older, adults))],
                 figure=seen),
        question("share_of_column", "What fraction of the people %s were under "
                 "18? Give it in its simplest form." % where,
                 simplest(both, chose),
                 ["%d/%d = %s" % (both, chose, simplest(both, chose))],
                 figure=seen),
        question("majority", "Is it true that more than half of the people "
                 "under 18 %s? Show how you know." % did,
                 "Yes" if most else "No",
                 ["%d out of %d, and half of %d is %s." % (
                     both, young, young, num(F(young, 2)))], figure=seen)]


def practice_two(rng):
    first, second = chosen(rng, (
        (32, 34, 34, 35, 38, 41, 42), (31, 32, 35, 37, 42, 43, 44)),
        lambda r: (lambda base: tuple(tuple(sorted(
            10 * base + r.randint(0, 19) for _ in range(7)))
            for _ in range(2)))(r.randint(2, 7)))
    pair = (first, second)
    mids = [s[3] for s in pair]
    spreads = [s[-1] - s[0] for s in pair]
    fast = 0 if mids[0] < mids[1] else 1
    need(mids[0] != mids[1] and spreads[0] != spreads[1]
         and first[0] != second[0]
         and min(pair[fast]) > min(pair[1 - fast])
         and all(max(Counter(s).values()) <= 2 for s in pair)
         and all(len({v // 10 for v in s}) == 2 for s in pair))
    stems = [first[0] // 10, first[0] // 10 + 1]
    need({v // 10 for v in first + second} == set(stems))
    left, right = leaf_rows(first, stems), leaf_rows(second, stems)
    names = ["Squad A", "Squad B"]
    keys = ["%s: %d | %d means %d s" % (names[0], left[0][0], stems[0],
                                       first[0]),
            "%s: %d | %d means %d s" % (names[1], stems[0], right[0][0],
                                       second[0])]
    seen = above(given(*["%s, times in seconds: %s" % (n, listed(s))
                         for n, s in zip(names, pair)]))
    quick, slow = "AB"[fast], "AB"[1 - fast]
    calm = 0 if spreads[0] < spreads[1] else 1
    return [
        question("stem_back", "Draw a back-to-back stem and leaf diagram. "
                 "Include a key.",
                 "Stems %d and %d, 7 leaves on each side" % tuple(stems),
                 ["Squad A goes on the left. Its smallest leaves are nearest "
                  "the stem."], figure=seen,
                 worked=stem(stems, right, keys, left=left, names=names)),
        question("compare_medians", "Compare the two medians. What do they "
                 "tell you?", "Squad %s was faster on average" % quick,
                 ["The median is the 4th time: A %d s, B %d s." % tuple(mids),
                  "The smaller time is faster."], figure=seen),
        question("compare_ranges", "Compare the two ranges. What do they tell "
                 "you?", "Squad %s was more consistent" % "AB"[calm],
                 ["A: %d − %d = %d s" % (first[-1], first[0], spreads[0]),
                  "B: %d − %d = %d s" % (second[-1], second[0], spreads[1])],
                 figure=seen),
        question("compare_fastest", "Squad %s says it has the fastest runner. "
                 "Is this correct? Explain." % quick, "No",
                 ["The fastest time is %d s, by a runner in squad %s." % (
                     min(pair[1 - fast]), slow)], figure=seen)]


# ---- The ladder ------------------------------------------------------

def sections(seed):
    builders = (
        count_repeats, expand_again, count_or_total, in_position,
        missing_entry, two_variables, read_stems, make_stems, boundaries,
        partial(one_list, waiting(seed)), midpoints, two_samples,
        practice_one, practice_two)
    yield from ladder_kit.vary("statistics.tables", builders, plan.STAGES,
                               seed, plan.expected_form, attempts=3000)

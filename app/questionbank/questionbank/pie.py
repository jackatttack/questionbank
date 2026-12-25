"""Pie charts v1: one whole group, one whole turn.

Role: generate · Part of: questionbank/statistics · Pure

All 14 stages, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/STATS_PIE.txt. Pie charts and the travel survey, which
Representing data also uses, are in statistics_work.py. Angles stay exact
Fractions until a rounded answer is asked for.
"""

from fractions import Fraction as F
from functools import partial
from math import gcd

from . import ladder_kit
from . import pie_plan as plan
from .probability_work import chosen, need, pick
from .statistics_work import (
    JOURNEYS, above, asker, given, joined, num, pie,
    pies, rounded, simplest, table, together, travel)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)


def turn(count, total):
    """The exact angle for count people out of total."""
    return F(360 * count, total)


def degrees(value):
    return num(value) + "°"


def plus(values):
    return " + ".join(num(v) for v in values)


def whole(*values):
    return all(F(v).denominator == 1 for v in values)


def labelled(names, angles):
    """A finished chart: every sector has its name and its angle."""
    return pie([(n, a, degrees(rounded(a, 0))) for n, a in zip(names,
                                                               angles)])


BLANK = pies(pie(), true=True)


# ---- A. Establish meaning --------------------------------------------

# (sentence, half, quarter, other quarter, question words)
GROUPS = (
    ("%d people were asked how they travel to work.",
     (("Walk", "walk"), ("Cycle", "cycle"), ("Bus", "come by bus"))),
    ("%d pupils each chose one sport.",
     (("Tennis", "chose tennis"), ("Rugby", "chose rugby"),
      ("Hockey", "chose hockey"))),
    ("%d visitors each chose one drink.",
     (("Tea", "chose tea"), ("Juice", "chose juice"),
      ("Water", "chose water"))),
    ("%d students each study one language.",
     (("French", "study French"), ("Spanish", "study Spanish"),
      ("German", "study German"))),
)


def share_one_turn(rng):
    sentence, kinds = pick(rng, GROUPS[0], GROUPS)
    total = pick(rng, 24, (12, 16, 20, 28, 32, 36, 40, 44, 48, 60))
    kinds = list(kinds)
    if rng is not None:
        rng.shuffle(kinds)
    (a, does_a), (b, does_b), (c, _) = kinds
    who = sentence.split()[1]
    seen = above(together(
        given(sentence % total,
              "%s is half of the circle and %s is a quarter." % (a, b)),
        pies(pie([(a, 180, ""), (b, 90, ""), (c, 90, "")]))))
    return [
        question("half_count", "How many %s %s?" % (who, does_a), total // 2,
                 ["%d ÷ 2 = %d" % (total, total // 2)], figure=seen),
        question("quarter_count", "How many %s %s?" % (who, does_b),
                 total // 4, ["%d ÷ 4 = %d" % (total, total // 4)],
                 figure=seen),
        question("quarter_angle", "What is the angle of the %s sector?" % c,
                 "90°", ["A quarter is left. 360 ÷ 4 = 90"], figure=seen),
        question("same_shares", "Could the same pie chart show a group of %d "
                 "%s? Explain." % (2 * total, who), "Yes",
                 ["Every number of %s would double, but the shares would stay "
                  "the same." % who], figure=seen)]


CLUBS = (
    ("children are in a club", "child", "play tennis"),
    ("pupils went on a trip", "pupil", "had a packed lunch"),
    ("dogs are at a show", "dog", "are puppies"),
    ("people live in a street", "person", "own a bike"),
)


def equal_slices(rng):
    many, one, does = pick(rng, CLUBS[0], CLUBS)
    total, some = chosen(rng, (12, 5), lambda r: (
        lambda t: (t, r.randint(2, t - 2)))(r.choice(
            (8, 9, 10, 12, 15, 18, 20))))
    unit = F(360, total)
    need(2 * some < total - 1 and some > 1)
    part = some * unit
    seen = above(together(
        given("%d %s. The circle has one equal slice for each %s." % (
            total, many, one), "%d of them %s." % (some, does)),
        pies(pie(slices=total))))
    return [
        question("full_turn", "How many degrees are there in the whole "
                 "circle?", "360°", ["A full turn is 360°."], figure=seen),
        question("one_share", "What angle does one %s get?" % one,
                 degrees(unit), ["360 ÷ %d = %s" % (total, num(unit))],
                 figure=seen),
        question("sector_angle", "%d of them %s. What angle should their "
                 "sector have?" % (some, does), degrees(part),
                 ["%d × %s = %s" % (some, num(unit), num(part))],
                 figure=seen),
        question("rest_angle", "What angle is left for the others?",
                 degrees(360 - part), ["360 − %s = %s" % (
                     num(part), num(360 - part))], figure=seen)]


def ratio_table(case, rng):
    counts, _ = case
    total = sum(counts)
    unit = F(360, total)
    angles = [c * unit for c in counts]
    heading = ["", "Total", "1 pupil", *JOURNEYS]
    pupils = ["Pupils", total, 1, *counts]
    seen = above(together(
        given("A pie chart will show how the %d pupils in class T travel to "
              "school." % total),
        table([heading, pupils, ["Degrees"] + [""] * 5])))
    done = table([heading, pupils, ["Degrees", "360°", degrees(unit)]
                  + [degrees(a) for a in angles]])
    return [
        question("full_turn", "How many degrees stand for all %d pupils?"
                 % total, "360°", ["The whole class is one full turn."],
                 figure=seen),
        question("one_share", "How many degrees stand for one pupil?",
                 degrees(unit), ["360 ÷ %d = %s" % (total, num(unit))],
                 figure=seen),
        question("sector_angles", "Complete the table to find the angles for "
                 "bus, walk and cycle.",
                 joined(degrees(a) for a in angles),
                 ["Multiply each number of pupils by %s." % num(unit)],
                 figure=seen, worked=done),
        question("angles_check", "How can you check your three angles without "
                 "doing the divisions again?", "They should add to 360°.",
                 ["%s = 360" % plus(angles)], figure=seen)]


POLLS = (
    ("Music", ("Jazz", "Folk", "Rock")), ("Colour", ("Red", "Blue", "Green")),
    ("Fruit", ("Apple", "Pear", "Plum")), ("Film", ("Comedy", "Drama",
                                                    "Action")),
    ("Pet", ("Cat", "Dog", "Fish")),
)


def votes_to_angles(rng):
    thing, names = pick(rng, POLLS[0], POLLS)
    counts = chosen(rng, (14, 10, 21), lambda r: (
        lambda t, a, b: (a, b, t - a - b))(
            r.choice((18, 20, 24, 30, 36, 40, 45, 60, 72)),
            r.randint(3, 30), r.randint(3, 30)))
    total = sum(counts)
    need(min(counts) >= 3 and len(set(counts)) == 3)
    unit = F(360, total)
    wrong = pick(rng, 10, (4, 5, 6, 8, 10, 12, 15))
    need(wrong != unit)
    angles = [c * unit for c in counts]
    seen = above(together(
        given("%d people voted. The results will be shown in a pie chart."
              % total),
        table([[thing, *names], ["Votes", *counts]])))
    return [
        question("angle_from_count", "Find the angle of the %s sector." % n,
                 degrees(a), ["One vote: 360 ÷ %d = %s, so %s" % (
                     total, num(unit), degrees(unit)),
                              "%d × %s = %s" % (c, num(unit), num(a))]
                 if i == 0 else ["%d × %s = %s" % (c, num(unit), num(a))],
                 figure=seen)
        for i, (n, c, a) in enumerate(zip(names, counts, angles))] + [
        question("wrong_unit", "A pupil uses %d° for every vote. How can you "
                 "tell that this is wrong?" % wrong,
                 "The angles would not add to 360°.",
                 ["%d × %d = %d" % (total, wrong, total * wrong)],
                 figure=seen)]


# ---- B. Construct and interpret --------------------------------------

def draw_from_angles(rng):
    a, b = chosen(rng, (60, 135), lambda r: (
        5 * r.randint(7, 20), 5 * r.randint(16, 32)))
    c = 360 - a - b
    need(a + b > 185 and c >= 50 and len({a, b, c}) == 3 and b not in (90,
                                                                       180))
    seen = above(together(
        given("A pie chart has three sectors.",
              "Sector A is %d°, sector B is %d° and sector C is the rest."
              % (a, b)), BLANK))
    drawn = lambda *sectors: pies(pie(sectors))
    first, second = ("A", a, "%d°" % a), ("B", b, "%d°" % b)
    return [
        question("draw_sector", "Draw and label sector A.",
                 "The new line is %d° from the first line." % a,
                 ["Measure clockwise from the line already drawn."],
                 figure=seen, worked=drawn(first)),
        question("next_sector", "Draw and label sector B next to sector A.",
                 "The new line is %d° from the edge of A." % b,
                 ["%d + %d = %d, so it is %d° from the first line." % (
                     a, b, a + b, a + b)], figure=seen,
                 worked=drawn(first, second)),
        question("last_sector", "Label sector C and work out its angle.",
                 "%d°" % c, ["360 − %d − %d = %d" % (a, b, c),
                             "Measure it to check your drawing."],
                 figure=seen, worked=drawn(first, second,
                                           ("C", c, "%d°" % c))),
        question("protractor_slip", "A pupil draws the end of sector B %d° from "
                 "the first line. What has the pupil done wrong?" % b,
                 "Measured from the first line, not from the edge of A",
                 ["Turn the protractor so that 0° is on the edge of A."],
                 figure=seen)]


COUNTED = (
    ("pets", "Pet", (("Cat", "cats"), ("Dog", "dogs"), ("Other", "other "
                                                        "pets"))),
    ("vehicles", "Vehicle", (("Van", "vans"), ("Car", "cars"),
                             ("Other", "other vehicles"))),
    ("trees", "Tree", (("Oak", "oak trees"), ("Birch", "birch trees"),
                       ("Other", "other trees"))),
    ("books", "Book", (("Poetry", "poetry books"), ("Fiction",
                                                    "fiction books"),
                       ("Other", "other books"))),
)


def draw_from_counts(rng):
    things, heading, kinds = pick(rng, COUNTED[0], COUNTED)
    total, first = chosen(rng, (36, 11), lambda r: (
        lambda t: (t, r.randint(3, t // 2 - 3)))(r.choice(
            (18, 20, 24, 30, 36, 40, 60, 72))))
    counts = [first, total // 2, total // 2 - first]
    need(counts[0] != counts[2] and min(counts) * 360 // total >= 30)
    names = [k[0] for k in kinds]
    many = [k[1] for k in kinds]
    unit = F(360, total)
    angles = [c * unit for c in counts]
    seen = above(together(
        table([[heading, *names], ["Number", *counts]]), BLANK))
    facts = above(table([[heading, *names], ["Number", *counts]]))
    gap = counts[1] - counts[2]
    return [
        question("draw_pie", "Draw and label a pie chart for the %d %s." % (
            total, things),
                 joined("%s %s" % (n, degrees(a)) for n, a in zip(
                     names, angles)),
                 ["360 ÷ %d = %s for each one" % (total, num(unit)),
                  "The sectors can start anywhere and go in any order."],
                 figure=seen, worked=pies(labelled(names, angles))),
        question("half_sector", "In the finished pie chart, the two edges of "
                 "one sector make a diameter. Which sector is it?", names[1],
                 ["%d is half of %d, so its angle is 180°." % (
                     counts[1], total)], figure=facts),
        question("fraction_of_pie", "What fraction of the %s are %s? Give it "
                 "in its simplest form." % (things, many[0]),
                 simplest(counts[0], total),
                 ["%d out of %d" % (counts[0], total)], figure=facts),
        question("count_difference", "How many more %s than %s are there?" % (
            many[1], many[2]), gap,
                 ["%d − %d = %d" % (counts[1], counts[2], gap)],
                 figure=facts)]


def read_backwards(rng):
    total, a, b = chosen(rng, (80, 24, 20), lambda r: (
        lambda t: (t, r.randint(4, t // 2), r.randint(4, t // 2)))(r.choice(
            (25, 32, 48, 50, 64, 75, 80, 100, 160, 200))))
    names = pick(rng, ("A", "B", "C"), (
        ("A", "B", "C"), ("P", "Q", "R"), ("X", "Y", "Z")))
    c = total - a - b
    angles = [turn(n, total) for n in (a, b, c)]
    need(whole(*angles) and min(angles) >= 36 and len({a, b, c}) == 3)
    seen = above(together(
        given("%d people voted for one option each." % total),
        pies(pie([(names[0], angles[0], degrees(angles[0])),
                  (names[1], angles[1], degrees(angles[1])),
                  (names[2], angles[2], "")]))))
    back = lambda angle, count: "%s/360 × %d = %d" % (num(angle), total,
                                                      count)
    return [
        question("fraction_from_angle", "What fraction of the people chose %s? "
                 "Give it in its simplest form." % names[0],
                 simplest(a, total), ["%s/360 = %s" % (
                     num(angles[0]), simplest(a, total))], figure=seen),
        question("count_from_angle", "How many people chose %s?" % names[0],
                 a, [back(angles[0], a)], figure=seen),
        question("count_from_angle", "How many people chose %s?" % names[1],
                 b, [back(angles[1], b)], figure=seen),
        question("count_of_rest", "How many people chose %s?" % names[2], c,
                 ["%d − %d − %d = %d" % (total, a, b, c)], figure=seen)]


SPORTS = (
    ("Tennis", "Swimming", "Athletics"), ("Rugby", "Cricket", "Rowing"),
    ("Chess", "Drama", "Choir"),
)


def recover_whole(rng):
    a, b, c = pick(rng, SPORTS[0], SPORTS)
    total, first, second = chosen(rng, (90, 21, 29), lambda r: (
        lambda t: (t, r.randint(4, t // 2), r.randint(4, t // 2)))(r.choice(
            (24, 30, 36, 40, 45, 60, 72, 90, 120, 180))))
    third = total - first - second
    unit = F(360, total)
    angles = [n * unit for n in (first, second, third)]
    need(min(angles) >= 40 and len({first, second, third}) == 3
         and second != 2 * first)
    seen = above(together(
        given("Each pupil chose one activity. %d pupils chose %s." % (
            first, a.lower())),
        pies(pie([(a, angles[0], degrees(angles[0])),
                  (b, angles[1], degrees(angles[1])), (c, angles[2], "")]))))
    return [
        question("whole_from_sector", "How many pupils are there altogether?",
                 total, ["%s ÷ %d = %s, so each pupil gets %s." % (
                     num(angles[0]), first, num(unit), degrees(unit)),
                         "360 ÷ %s = %d" % (num(unit), total)], figure=seen),
        question("count_from_angle", "How many pupils chose %s?" % b.lower(),
                 second, ["%s ÷ %s = %d" % (num(angles[1]), num(unit),
                                            second)], figure=seen),
        question("rest_angle", "What is the angle of the %s sector?" % c,
                 degrees(angles[2]), ["360 − %s − %s = %s" % (
                     *map(num, angles[:2]), num(angles[2]))], figure=seen),
        question("count_of_rest", "How many pupils chose %s?" % c.lower(),
                 third, ["%d − %d − %d = %d" % (total, first, second,
                                                third)], figure=seen)]


# ---- C. Reason and challenge -----------------------------------------

def suspect_chart(rng):
    total, walk, half = chosen(rng, (70, 14, 49), lambda r: (
        lambda t: (t, r.randint(4, t // 2), 2 * r.randint(4, t // 2) + 1))(
            r.choice((30, 50, 70, 90, 110, 130, 150))))
    # half counts half people, so half / 2 people cycle
    angle, cycle = turn(walk, total), F(180 * half, total)
    rest = 360 - angle - cycle
    need(whole(angle, cycle) and angle >= 40 and cycle >= 50 and rest >= 50
         and simplest(walk, total) != "%d/%d" % (walk, total)
         and len({angle, cycle, rest}) == 3)
    low, high = half // 2, half // 2 + 1
    fixes = [turn(n, total) for n in (low, high)]
    exact = lambda v: degrees(v) if whole(v) else "%d/%d°" % (
        v.numerator, v.denominator)
    result = "%s or %s" % tuple(map(exact, fixes))
    seen = above(together(
        given("%d people walk." % walk),
        pies(pie([("Walk", angle, degrees(angle)),
                  ("Cycle", cycle, degrees(cycle)), ("Bus", rest, "")]))))
    steps = ["%d people: %d/%d × 360 = %s" % (n, n, total, num(rounded(v, 1)))
             if whole(v) else "%d people: %d/%d × 360 ≈ %s" % (
                 n, n, total, num(rounded(v, 1)))
             for n, v in zip((low, high), fixes)]
    return [
        question("fraction_from_angle", "What fraction of the people walk? Give "
                 "it in its simplest form.", simplest(walk, total),
                 ["%s/360 = %s" % (num(angle), simplest(walk, total))],
                 figure=seen),
        question("whole_from_sector", "How many people does the whole chart "
                 "show?", total,
                 ["%s is %d people." % (simplest(walk, total), walk),
                  "%d ÷ %s = %d" % (walk, simplest(walk, total), total)],
                 figure=seen),
        question("impossible_count", "Work out how many people the Cycle sector "
                 "shows. What does your answer tell you?",
                 "%s people, so the chart is wrong" % num(F(half, 2)),
                 ["%s/360 × %d = %s" % (num(cycle), total, num(F(half, 2))),
                  "You cannot have half a person."], figure=seen),
        question("repair_angle", "Keep the total and the Walk sector. Find an "
                 "exact angle, as close as possible to %s, that would work for "
                 "the Cycle sector." % degrees(cycle), result,
                 steps + ["Both are equally close."], figure=seen)]


def compare_groups(case, rng):
    t, u = case
    totals = sum(t), sum(u)
    cycle = t[2], u[2]
    angles = [[turn(n, m) for n in s] for s, m in zip((t, u), totals)]
    both, everyone = sum(cycle), sum(totals)
    share = F(100 * both, everyone)
    exact = whole(10 * share)
    charts = [pie([(n, a, degrees(a) if n == "Cycle" else "")
                   for n, a in zip(JOURNEYS, angles[i])],
                  "Class %s: %d pupils" % ("TU"[i], totals[i]))
              for i in range(2)]
    seen = above(pies(*charts))
    parts = ["%s/360 × %d = %d" % (num(angles[i][2]), totals[i], cycle[i])
             for i in range(2)]
    return [
        question("compare_share", "In which class does a greater share of the "
                 "pupils cycle?", "Class U",
                 ["%s is a greater part of a full turn than %s." % (
                     degrees(angles[1][2]), degrees(angles[0][2]))],
                 figure=seen),
        question("compare_count", "In which class do more pupils cycle? Show "
                 "how you know.", "Class T",
                 ["T: " + parts[0], "U: " + parts[1]], figure=seen),
        question("combined_count", "How many pupils cycle in the two classes "
                 "altogether?", both,
                 ["%d + %d = %d" % (*cycle, both)], figure=seen),
        question("combined_percent", "What percentage of all the pupils in the "
                 "two classes cycle?" + (
                     "" if exact else " Give your answer to 1 decimal "
                     "place."), num(rounded(share, 1)) + "%",
                 ["%d + %d = %d pupils" % (*totals, everyone),
                  "%d ÷ %d × 100 %s %s" % (both, everyone,
                                           "=" if exact else "≈",
                                           num(rounded(share, 1)))],
                 figure=seen)]


def precision(rng):
    thing, names = pick(rng, ("Colour", ("Red", "Blue", "Green")), POLLS)
    counts = chosen(rng, (2, 2, 3), lambda r: tuple(
        r.randint(2, 9) for _ in range(3)))
    total = sum(counts)
    unit = F(360, total)
    angles = [c * unit for c in counts]
    near = [rounded(a, 0) for a in angles]
    early = rounded(unit, 0)
    lost = 360 - early * total         # an overlap when it is negative
    need(total in (7, 11, 13, 14, 17, 19, 21, 22, 23) and sum(near) == 360
         and min(near) >= 40 and lost)
    facts = together(
        given("%d people voted for one %s each." % (total, thing.lower())),
        table([[thing, *names], ["Votes", *counts]]))
    seen = above(together(*facts["parts"], BLANK))
    alone = above(facts)                 # when a question stands alone
    fraction = dict(seen, card=facts)    # no blank circle before it is needed
    return [
        question("exact_unit", "Write the exact angle for one vote as a "
                 "fraction.", "%s°" % simplest(360, total),
                 ["360 ÷ %d is not a whole number, so leave it as a fraction."
                  % total], figure=fraction),
        question("rounded_angles", "Work out the three angles, each to the "
                 "nearest degree.", joined(degrees(n) for n in near),
                 ["%d × 360 ÷ %d ≈ %s" % (c, total, num(n))
                  for c, n in sorted(set(zip(counts, near)))]
                 + ["%s = 360" % plus(near)], figure=alone),
        question("round_early", "A pupil uses %s° for every vote. Will the "
                 "sectors leave a gap or overlap? By how many degrees?" % num(
                     early),
                 "%s of %s°" % ("A gap" if lost > 0 else "An overlap",
                                num(abs(lost))),
                 ["%d × %s° = %s°" % (total, num(early), num(early * total)),
                  "A full turn is 360°."],
                 figure=alone),
        question("draw_pie", "Draw and label the pie chart.",
                 joined("%s %s" % (n, degrees(a)) for n, a in zip(
                     names, near)),
                 ["The sectors can start anywhere and go in any order."],
                 figure=seen, worked=pies(labelled(names, near)))]


def two_events(rng):
    total, a, b, second, some = chosen(rng, (120, 45, 27, 90, 36), lambda r: (
        lambda t, s: (t, r.randint(5, t // 2), r.randint(5, t // 2), s,
                      r.randint(5, s - 5)))(
                          r.choice((60, 72, 90, 120, 180)),
                          r.choice((30, 36, 40, 45, 60, 72, 90))))
    c = total - a - b
    angles = [turn(n, total) for n in (a, b, c)]
    there = turn(some, second)
    need(second < total and min(angles) >= 45 and len({a, b, c}) == 3
         and there > angles[0] and some < a and 40 <= there <= 300
         and there != 180)
    sectors = [("Sprint", angles[0], degrees(angles[0])),
               ("Jumps", angles[1], degrees(angles[1])),
               ("Distance", angles[2], "")]
    facts = given("%d people took part in sports day A." % total,
                  "%d people took part in sports day B, and %d of them chose "
                  "sprint." % (second, some))
    first = pie(sectors, "Sports day A")
    seen = above(together(facts, pies(first, pie(title="Sports day B"),
                                      true=True)))
    alone = above(together(facts, pies(first)))  # one question by itself
    return [
        question("count_of_rest", "How many people chose distance at sports day A?", c,
                 ["360 − %s − %s = %s" % (*map(num, angles[:2]),
                                          num(angles[2])),
                  "%s/360 × %d = %d" % (num(angles[2]), total, c)],
                 figure=seen),
        question("draw_pie", "Draw the pie chart for sports day B. Use two "
                 "sectors, Sprint and Other.",
                 "Sprint %s and Other %s" % (degrees(there),
                                             degrees(360 - there)),
                 ["%d/%d × 360 = %s" % (some, second, num(there))],
                 figure=seen,
                 worked=pies(labelled(("Sprint", "Other"),
                                      (there, 360 - there)))),
        question("claim", "A reporter says that more people chose sprint at "
                 "sports day B. Is the reporter right? Compare the numbers.", "No",
                 ["Sports day A: %s/360 × %d = %d" % (num(angles[0]), total,
                                                     a),
                  "Sports day B: %d. Its share is larger, but its number is "
                  "smaller." % some], figure=alone),
        question("choose_chart", "Which type of chart would make the two sprint "
                 "numbers easiest to compare?", "A bar chart",
                 ["Draw one bar for each sports day, on the same scale. A pie "
                  "chart shows shares."],
                 figure=alone)]


# ---- D. Independent practice -----------------------------------------

TRAVEL = (("Bus", "by bus"), ("Rail", "by rail"), ("Car", "by car"))


def practice_one(rng):
    total, a, b = chosen(rng, (48, 18, 12), lambda r: (
        lambda t: (t, r.randint(3, t // 2), r.randint(3, t // 2)))(r.choice(
            (24, 36, 48, 72))))
    c = total - a - b
    angles = [turn(n, total) for n in (a, b, c)]
    need(all(whole(v / 5) for v in angles) and min(angles) >= 45
         and a != b and max(angles) <= 170 and gcd(a, c) > 1)
    unit, some = chosen(rng, (5, 24), lambda r: (
        r.choice((2, 3, 4, 5, 6, 8, 9, 10)), r.randint(6, 40)))
    there = unit * some
    need(60 <= there <= 170 and 360 // unit != total)
    names = [n for n, _ in TRAVEL]
    seen = above(together(
        given("%d people were asked how they came to a concert." % total),
        pies(pie([(n, v, "") for n, v in zip(names, angles)]), true=True)))
    common = gcd(a, c)
    return [
        question("measure_count", "Measure the Bus sector. How many people came "
                 "by bus?", a, ["%s/360 × %d = %d" % (num(angles[0]), total,
                                                      a)], figure=seen),
        question("measure_count", "How many people came by rail?", b,
                 ["%s/360 × %d = %d" % (num(angles[1]), total, b)],
                 figure=seen),
        question("ratio_of_sectors", "Write the ratio of people who came by bus "
                 "to people who came by car. Give it in its simplest form.",
                 "%d : %d" % (a // common, c // common),
                 ["%s : %s = %d : %d" % (num(angles[0]), num(angles[2]),
                                         a // common, c // common)],
                 figure=seen),
        question("whole_from_sector", "In a second survey, %d people came by "
                 "bus. Their sector is %d°. How many people were in the second "
                 "survey?" % (some, there), 360 // unit,
                 ["%d ÷ %d = %d, so each person gets %d°." % (
                     there, some, unit, unit),
                  "360 ÷ %d = %d" % (unit, 360 // unit)], figure=seen)]


DRINKS = (("tea", "coffee", "water"), ("pizza", "pasta", "salad"),
          ("football", "tennis", "hockey"), ("comedy", "drama", "sport"))


def practice_two(rng):
    names = pick(rng, DRINKS[0], DRINKS)
    parts, each = chosen(rng, ((5, 3, 2), 6), lambda r: (
        tuple(sorted((r.randint(1, 8) for _ in range(3)), reverse=True)),
        r.randint(2, 12)))
    second, some = chosen(rng, (40, 10), lambda r: (
        lambda t: (t, r.randint(3, t - 3)))(r.choice(
            (20, 24, 30, 36, 40, 60))))
    share = sum(parts)
    total = share * each
    counts = [p * each for p in parts]
    angles = [F(360 * p, share) for p in parts]
    there = turn(some, second)
    both, everyone = counts[0] + some, total + second
    joint = turn(both, everyone)
    gap = parts[0] - parts[2]
    need(len(set(parts)) == 3 and gcd(gcd(*parts[:2]), parts[2]) == 1
         and whole(*angles, there, joint) and min(angles) >= 30 and gap > 1
         and there != angles[0] and total <= 150 and total != second
         and 40 <= there <= 200)
    proper = [n.capitalize() for n in names]
    facts = given(
        "In one survey, the ratio of %s to %s to %s was %d : %d : %d." % (
            *names, *parts),
        "%d more people chose %s than %s." % (gap * each, names[0],
                                              names[2]),
        "A second survey asked %d people. Its %s sector was %s." % (
            second, names[0], degrees(there)))
    seen = above(together(facts, BLANK))
    alone = above(facts)                 # one question by itself
    return [
        question("whole_from_ratio", "How many people took part in the first "
                 "survey?", total,
                 ["%d − %d = %d parts, so one part is %d ÷ %d = %d" % (
                     parts[0], parts[2], gap, gap * each, gap, each),
                  "%d parts: %d × %d = %d" % (share, share, each, total)],
                 figure=seen),
        question("draw_pie", "Draw and label a pie chart for the first survey.",
                 joined("%s %s" % (n, degrees(a)) for n, a in zip(
                     proper, angles)),
                 ["360 ÷ %d = %s for each part" % (share, num(F(360,
                                                               share)))],
                 figure=seen,
                 worked=pies(labelled(proper, angles))),
        question("combined_count", "How many people chose %s in the two surveys "
                 "altogether?" % names[0], both,
                 ["First: %d × %d = %d" % (parts[0], each, counts[0]),
                  "Second: %s/360 × %d = %d" % (num(there), second, some)],
                 figure=alone),
        question("combined_angle", "The two surveys are put together in one pie "
                 "chart. Find the angle of the %s sector." % proper[0],
                 degrees(joint),
                 ["%d + %d = %d people" % (total, second, everyone),
                  "%d/%d × 360 = %s" % (both, everyone, num(joint))],
                 figure=alone)]


# ---- The ladder ------------------------------------------------------

def sections(seed):
    case = travel(seed)
    builders = (
        share_one_turn, equal_slices, partial(ratio_table, case),
        votes_to_angles, draw_from_angles, draw_from_counts, read_backwards,
        recover_whole, suspect_chart, partial(compare_groups, case),
        precision, two_events, practice_one, practice_two)
    yield from ladder_kit.vary("statistics.pie", builders, plan.STAGES, seed,
                               plan.expected_form, attempts=6000)

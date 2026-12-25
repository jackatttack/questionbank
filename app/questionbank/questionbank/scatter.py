"""Scatter graphs v1: pairs, patterns, and how far to trust a line.

Role: generate · Part of: questionbank/statistics · Pure

All 14 stages, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/STATS_SCATTER.txt. practice(seed) holds the hours and marks that
stages 6, 7, 8 and 10 share. Fresh points are placed either side of a known
line, so the line on the key is a fair one, and any sensible line drawn by eye
is accepted.
"""

from fractions import Fraction as F
from functools import partial
from random import Random

from . import ladder_kit
from . import scatter_plan as plan
from .probability_work import chosen, name, need, pick
from .statistics_work import (
    above, asker, chart, fit, given, num, panels, points,
    scale, table, together)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)
OTHERS = "Other sensible answers are fine."
OWN_LINE = "Accept a value that matches your own line."
READING = 235                # height of a graph that is only read, in points


def pair(x, y):
    return "(%s, %s)" % (num(x), num(y))


def cloud(pairs):
    return points(pairs, join=False)


def strength(ys):
    """The square of the correlation with 1, 2, 3 …, and its sign."""
    n = len(ys)
    xs = range(1, n + 1)
    mx, my = F(sum(xs), n), F(sum(ys), n)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    need(syy)
    return sxy * sxy / (sxx * syy), (sxy > 0) - (sxy < 0)


def shaped(rng, count, high, test):
    """Random values whose pattern passes test(square, sign)."""
    def make(r):
        ys = tuple(r.randint(1, high) for _ in range(count))
        need(test(*strength(ys)))
        return ys
    return chosen(rng, None, make, tries=5000)


def either_side(rng, count, sizes=(1, 1, 2)):
    """Distances from a line: balanced, and never far on one side."""
    gaps = [rng.choice(sizes) * rng.choice((1, -1)) for _ in range(count)]
    half = count // 2
    need(sum(gaps) == 0 and abs(sum(gaps[:half])) <= 1
         and 0 < sum(g > 0 for g in gaps) < count)
    return gaps


def fair(pairs, slope, start):
    """The key's line must be close to the least squares line."""
    n = len(pairs)
    mx, my = F(sum(x for x, _ in pairs), n), F(sum(y for _, y in pairs), n)
    best = (sum((x - mx) * (y - my) for x, y in pairs)
            / sum((x - mx) ** 2 for x, _ in pairs))
    for x in (pairs[0][0], pairs[-1][0]):
        need(abs(best * (x - mx) + my - slope * x - start) <= F(5, 4))
    gaps = [y - slope * x - start for x, y in pairs]
    need(max(gaps) > 0 > min(gaps))


# ---- A. Establish meaning --------------------------------------------

def keep_pairs(rng):
    people = [name(rng, n) for n in ("Amy", "Ben", "Kai")]
    pairs = chosen(rng, ((3, 18), (1, 12), (2, 19)), lambda r: tuple(zip(
        r.sample(range(1, 8), 3), r.sample(range(8, 28), 3))))
    need(len(set(people)) == 3)
    ordered = sorted(pairs)
    best = max(pairs)
    top = max(y for _, y in pairs)
    need(list(pairs) != ordered and best[1] != top)
    who = people[pairs.index(best)]
    seen = above(table([["Pupil", *people],
                        ["Hours of practice"] + [x for x, _ in pairs],
                        ["Mark"] + [y for _, y in pairs]]))
    return [
        question("find_pair", "Who practised for the longest time?", who,
                 ["%s practised for %d hours." % (who, best[0])],
                 figure=seen),
        question("read_pair", "What was the mark of the pupil who practised "
                 "for the longest time?", best[1],
                 ["Stay in the same column."], figure=seen),
        question("order_pairs", "Write the three pairs (hours, mark) in order "
                 "of hours, smallest first.", ", ".join(
                     pair(*p) for p in ordered),
                 ["Move each mark with its hours."], figure=seen),
        question("keep_pairs", "Someone sorts the hours and the marks "
                 "separately. Why is this wrong?",
                 "It makes pairs that did not happen, such as %s." % pair(
                     best[0], top),
                 ["No pupil practised for %d hours and scored %d." % (
                     best[0], top)], figure=seen)]


RIDES = ("bike", "bus", "taxi", "scooter")


def one_cross(rng):
    ride = pick(rng, RIDES[0], RIDES)
    a, b, c, d = chosen(rng, (4, 6, 8, 10), lambda r: tuple(
        sorted(r.sample(range(2, 12), 4))))
    short, same, new = chosen(rng, (1, 2, 3), lambda r: tuple(
        sorted(r.sample(range(1, 6), 3))))
    pairs = [(short, a), (same, b), (same, c)]
    x, y = scale("Distance (km)", 6, 1), scale("Time (minutes)", 12, 2, 1)
    facts = given("The graph shows journeys by %s." % ride)
    seen = above(together(facts, chart(x, y, lines=[cloud(pairs)],
                                       tall=READING)))
    return [
        question("read_point", "How long did the %d km journey take?" % short,
                 "%d minutes" % a, ["Go up from %d, then across." % short],
                 figure=seen),
        question("repeated_x", "Two journeys were %d km long. How long did "
                 "each one take?" % same, "%d and %d minutes" % (b, c),
                 ["There are two crosses above %d." % same], figure=seen),
        question("add_point", "Add a journey of %d km that took %d minutes."
                 % (new, d), "A cross at %s" % pair(new, d),
                 ["%d across and %d up" % (new, d)], figure=seen,
                 worked=chart(x, y, lines=[cloud(pairs + [(new, d)])])),
        question("never_join", "Should the crosses be joined with lines? "
                 "Explain.", "No",
                 ["Each cross is a separate journey."], figure=seen)]


def use_scale(rng):
    ride = pick(rng, "taxi", RIDES)
    pairs = ((2, 8), (4, 13), (6, 17), (7, 20), (9, 24))
    if rng is not None:
        xs = sorted(rng.sample(range(1, 11), 5))
        rate, start = rng.choice((F(3, 2), 2, F(5, 2))), rng.randint(2, 5)
        pairs = tuple((v, int(rate * v) + start + rng.randint(-1, 2))
                      for v in xs)
    ys = [v for _, v in pairs]
    need(ys == sorted(ys) and len(set(ys)) == 5 and ys[-1] <= 30
         and pairs[-1][0] - pairs[0][0] >= 5)
    # Not all on one line: the steps are not in proportion.
    steps = {F(b[1] - a[1], b[0] - a[0]) for a, b in zip(pairs, pairs[1:])}
    need(len(steps) > 1)
    x, y = scale("Distance (km)", 10, 2, 1), scale("Time (minutes)", 30, 10, 1)
    facts = table([["Distance (km)"] + [p[0] for p in pairs],
                   ["Time (minutes)"] + ys])
    seen = above(together(facts, chart(x, y)))
    alone = above(facts)
    return [
        question("plot_pairs", "Draw a scatter graph for these %s journeys."
                 % ride, "Points at " + ", ".join(pair(*p) for p in pairs),
                 ["Distance goes across and time goes up."], figure=seen,
                 worked=chart(x, y, lines=[cloud(pairs)])),
        question("longest", "How many minutes did the journey with the "
                 "greatest distance take?", ys[-1],
                 ["The greatest distance is %d km." % pairs[-1][0]],
                 figure=alone),
        question("describe", "Describe the relationship between distance and "
                 "time.", "Longer journeys usually take more time.",
                 ["This is positive correlation."], figure=alone),
        question("not_exact", "Does the distance tell you the time exactly? "
                 "Explain.", "No",
                 ["Traffic, for example, can change the time.", OTHERS],
                 figure=alone)]


def small_graph(title, pairs, x, y, line=None):
    lines = [cloud(pairs)] + ([line] if line else [])
    return dict(chart(x, y, lines=lines), title=title)


def name_pattern(rng):
    lists = [(2, 5, 5, 9, 10), (9, 7, 8, 4, 2), (6, 2, 9, 2, 6)]
    order = [0, 1, 2]
    if rng is not None:
        lists = [
            shaped(rng, 5, 10, lambda s, sign: s > F(3, 4) and sign > 0),
            shaped(rng, 5, 10, lambda s, sign: s > F(3, 4) and sign < 0),
            shaped(rng, 5, 10, lambda s, sign: s < F(1, 25))]
        rng.shuffle(order)
    signs = [strength(v) for v in lists]
    need(signs[0][0] > F(3, 4) and signs[0][1] > 0
         and signs[1][0] > F(3, 4) and signs[1][1] < 0
         and signs[2][0] < F(1, 25) and max(lists[2]) - min(lists[2]) >= 6
         and len(set(lists[2])) >= 3)
    place = {kind: "ABC"[order.index(kind)] for kind in range(3)}
    x, y = scale("", 6, 1), scale("", 10, 2, 1)
    seen = above(panels(*[
        small_graph("Graph " + "ABC"[i], list(enumerate(lists[kind], 1)), x,
                    y) for i, kind in enumerate(order)]))
    return [
        question("spot_positive", "Which graph shows positive correlation?",
                 place[0], ["As one value goes up, so does the other."],
                 figure=seen),
        question("spot_negative", "Which graph shows negative correlation?",
                 place[1], ["As one value goes up, the other goes down."],
                 figure=seen),
        question("spot_none", "Which graph shows no correlation?", place[2],
                 ["The points do not follow a line up or down."],
                 figure=seen),
        question("values_sign", "Does negative correlation mean that the "
                 "values are negative? Explain.", "No",
                 ["All the values on graph %s are positive. The points go "
                  "down from left to right." % place[1]], figure=seen)]


# ---- B. Construct and interpret --------------------------------------

def strong_or_weak(rng):
    close, loose, swap = (2, 4, 7, 8, 10, 12), (1, 7, 3, 11, 6, 12), False
    if rng is not None:
        step = rng.choice((1, 2))
        start = rng.randint(1, 11 - 5 * step)
        close = tuple(start + step * i + rng.choice((0, 0, 1))
                      for i in range(6))
        loose = shaped(rng, 6, 12, lambda s, sign: F(2, 5) < s < F(7, 10)
                       and sign > 0)
        if rng.random() < 0.5:
            close, loose = close[::-1], loose[::-1]
        swap = rng.random() < 0.5
    (tight, sign), (wide, other) = strength(close), strength(loose)
    need(tight > F(24, 25) and F(2, 5) < wide < F(7, 10) and sign == other)
    lists = (loose, close) if swap else (close, loose)
    best, worst = ("B", "A") if swap else ("A", "B")
    x, y = scale("", 7, 1), scale("", 12, 2, 1)
    seen = above(panels(*[
        small_graph("Graph " + "AB"[i], list(enumerate(v, 1)), x, y)
        for i, v in enumerate(lists)]))
    way = "Positive" if sign > 0 else "Negative"
    return [
        question("closer_line", "On which graph are the points closer to a "
                 "straight line?", best,
                 ["This graph shows the stronger correlation."],
                 figure=seen),
        question("sign_of", "What type of correlation does graph %s show?"
                 % worst, way,
                 ["The points go %s from left to right, but they are spread "
                  "out." % ("up" if sign > 0 else "down")], figure=seen),
        question("steep_strong", "Does a steeper pattern always mean stronger "
                 "correlation? Explain.", "No",
                 ["Strength is about how close the points are to a line. A "
                  "new scale changes the steepness but not the strength."],
                 figure=seen),
        question("better_estimates", "Which graph would give more reliable "
                 "estimates?", best,
                 ["Its points are closer to a line."], figure=seen)]


def practice(seed):
    """Hours and marks for eight pupils, and the line 2x + c through them."""
    if seed == 0:
        return tuple((x, 2 * x + 10 + (1 if x % 2 else -1))
                     for x in range(1, 9)), 10
    rng = Random("statistics.practice.%d" % seed)
    while True:
        try:
            gaps = either_side(rng, 8)
            start = rng.randint(8, 12)
            pairs = tuple((x, 2 * x + start + g)
                          for x, g in enumerate(gaps, 1))
            fair(pairs, 2, start)
        except ValueError:
            continue
        ys = [y for _, y in pairs]
        if max(ys) <= 29 and strength(ys)[0] > F(4, 5):
            return pairs, start


def practice_axes(minor_x=F(1, 2), minor_y=1, title=True):
    return (scale("Hours of practice" if title else "", 10, 1, minor_x),
            scale("Mark out of 30" if title else "", 30, 5, minor_y))


def unusual(case, rng):
    pairs, start = case
    hours, mark = chosen(rng, (4, 4), lambda r: (r.randint(3, 7),
                                                 r.randint(2, 8)))
    line = 2 * hours + start
    need(line - mark >= 11)
    x, y = practice_axes()
    whole = list(pairs) + [(hours, mark)]
    seen = above(chart(x, y, lines=[cloud(whole)], tall=READING))
    with_line = chart(x, y, lines=[cloud(whole), fit(2, start, 0, 10, 30)])
    return [
        question("unusual_point", "Write the coordinates of the point that "
                 "does not fit the pattern.", pair(hours, mark),
                 ["%d hours of practice and a mark of %d" % (hours, mark)],
                 figure=seen),
        question("distance_to_line", "This graph has a line of best fit. How "
                 "many marks below the line is the unusual point?",
                 line - mark, ["The line is at %d for %d hours." % (
                     line, hours), "%d − %d = %d" % (line, mark, line - mark)],
                 figure=with_line),
        question("unusual_reason", "Suggest a reason for this unusual result.",
                 "The pupil may have been ill.",
                 ["The mark may have been written down wrongly.", OTHERS],
                 figure=seen),
        question("keep_or_remove", "Should the unusual point be removed "
                 "straight away? Explain.", "No",
                 ["Check it first. It could be a true result."],
                 figure=seen)]


def judge_line(case, rng):
    pairs, start = case
    shift, order = 5, [0, 1, 2]
    if rng is not None:
        shift = rng.choice((5, 6, -5, -6))
        rng.shuffle(order)
    flat = pick(rng, 10, (10, 15, 20))
    x, y = scale("Hours", 10, 2, 1), scale("Mark", 30, 10, 5)
    lines = [fit(2, start, 0, 10, 30), fit(2, start + shift, 0, 10, 30),
             fit(0, flat, 0, 10, 30)]
    need(all((py - 2 * px - start - shift) * shift < 0 for px, py in pairs))
    place = {kind: "ABC"[order.index(kind)] for kind in range(3)}
    seen = above(panels(*[
        small_graph("Line " + "ABC"[i], pairs, x, y, lines[kind])
        for i, kind in enumerate(order)]))
    high = shift > 0
    return [
        question("best_line", "Which line fits the points best?", place[0],
                 ["It follows the pattern, with points on both sides."],
                 figure=seen),
        question("line_offset", "What is wrong with line %s?" % place[1],
                 "It is too %s." % ("high" if high else "low"),
                 ["All the points are %s it." % (
                     "below" if high else "above")], figure=seen),
        question("line_slope", "What is wrong with line %s?" % place[2],
                 "It is flat, but the points go up.",
                 ["It does not follow the pattern."], figure=seen),
        question("through_origin", "Must a line of best fit go through (0, 0)? "
                 "Explain.", "No",
                 ["It must follow the points. A pupil who does not practise "
                  "could still get some marks."], figure=seen)]


def draw_line(case, rng):
    pairs, start = case
    up, back = chosen(rng, (F(9, 2), F(13, 2)), lambda r: tuple(
        r.randint(2, 7) + F(1, 2) for _ in range(2)))
    need(up != back)
    mark, wanted = 2 * up + start, 2 * back + start
    x, y = practice_axes()
    seen = above(chart(x, y, lines=[cloud(pairs)]))
    return [
        question("draw_fit", "Draw a line of best fit.",
                 "One straight line, with points on both sides",
                 ["This is one good line. Yours can be a little different."],
                 figure=seen, worked=chart(x, y, lines=[
                     cloud(pairs), fit(2, start, 0, 10, 30)])),
        question("estimate_y", "Use a line of best fit to estimate the mark "
                 "for %s hours of practice." % num(up), "About %s" % num(mark),
                 ["Go up from %s to the line, then across." % num(up),
                  OWN_LINE], figure=seen),
        question("estimate_x", "Use a line of best fit to estimate the hours "
                 "of practice for a mark of %s." % num(wanted),
                 "About %s hours" % num(back),
                 ["Go across from %s to the line, then down." % num(wanted),
                  OWN_LINE], figure=seen),
        question("fits_differ", "Why could another pupil’s estimates be a "
                 "little different from yours?",
                 "They may have drawn a different line.",
                 ["A line of best fit is drawn by eye."], figure=seen)]


# ---- C. Reason and challenge -----------------------------------------

SALES = (("cars", "car"), ("vans", "van"), ("motorbikes", "motorbike"),
         ("boats", "boat"))


def read_both_ways(rng):
    things, one = pick(rng, SALES[0], SALES)
    top, drop, age, older = chosen(rng, (60, 4, 4, 7), lambda r: (
        10 * r.randint(4, 8), r.choice((2, 4, 6)), r.randint(3, 8),
        r.randint(3, 8)))
    need(top - 10 * drop >= 10 and age != older)
    low, high = chosen(rng, (2, 9), lambda r: (r.randint(1, 2),
                                               r.randint(8, 9)))
    late = pick(rng, 12, (12, 13, 14, 15))
    price = lambda years: 100 * (top - drop * years)
    x = scale("Age (years)", 10, 1)
    y = scale("Price (£100s)", 10 * -(-top // 10), 10, 2)
    seen = above(together(
        given("This is the line of best fit for some used %s. Their ages were "
              "from %d to %d years." % (things, low, high)),
        chart(x, y, lines=[fit(-drop, top, 0, 10)], tall=READING)))
    return [
        question("estimate_y", "Estimate the price of a %s that is %d years "
                 "old." % (one, age), "£%d" % price(age),
                 ["The line is at %d for %d years." % (top - drop * age, age),
                  "%d × £100 = £%d" % (top - drop * age, price(age))],
                 figure=seen),
        question("estimate_x", "Estimate the age of a %s that costs £%d." % (
            one, price(older)), "%d years" % older,
                 ["£%d is %d on the vertical axis." % (
                     price(older), top - drop * older),
                  "Go across to the line, then down."], figure=seen),
        question("rate_of_line", "How much does the price change for each extra "
                 "year on this line?", "It falls by £%d." % (100 * drop),
                 ["From 0 to 10 years it falls from £%d to £%d." % (
                     price(0), price(10)), "£%d ÷ 10 = £%d" % (
                         1000 * drop, 100 * drop)], figure=seen),
        question("inside_range", "Is this line reliable for a %s that is %d "
                 "years old? Explain." % (one, late), "No",
                 ["%d is outside the ages in the data, which are %d to %d." % (
                     late, low, high)], figure=seen)]


def limits(case, rng):
    pairs, start = case
    hours, far = chosen(rng, (F(11, 2), 12), lambda r: (
        r.randint(2, 7) + F(1, 2), r.randint(12, 15)))
    mark, silly = 2 * hours + start, 2 * far + start
    need(silly > 30)
    x, y = practice_axes()
    seen = above(together(
        given("The line of best fit is y = 2x + %d, where x is the hours of "
              "practice and y is the mark." % start),
        chart(x, y, lines=[cloud(pairs), fit(2, start, 0, 10, 30)],
              tall=READING)))
    return [
        question("estimate_y", "Use the line to estimate the mark for %s hours "
                 "of practice." % num(hours), num(mark),
                 ["2 × %s + %d = %s" % (num(hours), start, num(mark))],
                 figure=seen),
        question("predict_equation", "Use the equation to predict the mark for "
                 "%d hours of practice." % far, silly,
                 ["2 × %d + %d = %d" % (far, start, silly)], figure=seen),
        question("reject_prediction", "Give a reason why the prediction for %d "
                 "hours is not sensible." % far,
                 "The test is only out of 30.",
                 ["Also, %d hours is outside the data, which stops at 8." % far],
                 figure=seen),
        question("no_guarantee", "Does more practice guarantee a higher mark? "
                 "Explain.", "No",
                 ["The pattern is about the whole group. Each pupil is "
                  "different."], figure=seen)]


# (what goes up together, a cause to doubt, what explains both, how).
# The first line must not give the explanation away.
LINKS = (
    ("On days when more ice creams are sold at a beach, there tend to be more "
     "rescues.",
     "banning ice cream would reduce rescues", "The temperature",
     "Hot weather brings more people to the beach. More people buy ice creams "
     "and more people swim."),
    ("On days when more umbrellas are sold in a town, the pavements tend to "
     "stay wet for longer.",
     "banning umbrellas would keep the pavements dry", "The amount of rain",
     "More rain makes more people buy umbrellas, and keeps the pavements "
     "wet."),
    ("In a primary school, pupils with larger shoes tend to have a higher "
     "reading age.",
     "wearing larger shoes helps a pupil to read", "The pupils’ ages",
     "Older pupils have larger feet and have had more practice at reading."),
    ("In weeks when more sunglasses are sold, there tend to be more cases of "
     "sunburn.",
     "banning sunglasses would reduce sunburn", "The amount of sunshine",
     "On sunny days more people buy sunglasses and more people burn."),
    ("In months when more gloves are sold, heating bills tend to be higher.",
     "banning gloves would make heating bills lower", "Cold weather",
     "In cold months people buy more gloves and use more heating."),
    ("When more fire engines go to a fire, there tends to be more damage.",
     "sending fewer fire engines would reduce the damage",
     "The size of the fire",
     "A larger fire needs more engines and does more damage."),
)


def cause_or_link(rng):
    fact, claim, both, why = pick(rng, LINKS[0], LINKS)
    size, base, up = chosen(rng, (1, 0, True), lambda r: (
        r.choice((1, 2)), r.randint(0, 2), r.random() < 0.5))
    ys = [size * v * v + base for v in range(-2, 3)]
    if not up:
        ys = [max(ys) + base - v for v in ys]
    curve = chart(scale("", 3, 1, 1, -3), scale("", 10, 2, 1),
                  lines=[cloud(list(zip(range(-2, 3), ys)))])
    seen = above(given(fact))
    return [
        question("sign_of", "What type of correlation does this suggest?",
                 "Positive",
                 ["When one is higher, the other is usually higher too."],
                 figure=seen),
        question("cause_or_link", "Does this evidence show that %s? Explain."
                 % claim, "No",
                 ["Correlation does not show that one thing causes the "
                  "other."], figure=seen),
        question("common_cause", "Suggest a factor that could increase both "
                 "numbers. Explain how.", both, [why, OTHERS], figure=seen),
        question("curved_pattern", "“No straight-line trend means no "
                 "relationship.” Do you agree? Describe the pattern.", "No",
                 ["The points make a curve, %s. A straight line would miss "
                  "this." % ("down and then up" if up else
                             "up and then down")],
                 figure=curve)]


def delivery(rng):
    rate, start = 4, 6
    ys = [15, 18, 24, 26, 31, 32, 38]
    if rng is not None:
        rate, start = rng.choice((3, 4)), rng.randint(4, 8)
        gaps = either_side(rng, 6) + [0]
        rng.shuffle(gaps)
        ys = [rate * x + start + g for x, g in zip(range(2, 9), gaps)]
    need(max(ys) <= 40 and strength(ys)[0] > F(9, 10))
    pairs = list(zip(range(2, 9), ys))
    fair(pairs, rate, start)
    half = chosen(rng, F(11, 2), lambda r: r.randint(3, 6) + F(1, 2))
    far = pick(rng, 20, (18, 20, 25, 30))
    x, y = scale("Number of stops", 10, 1), scale("Time (minutes)", 40, 10, 2)
    facts = table([["Stops"] + [p[0] for p in pairs], ["Minutes"] + ys])
    seen = above(together(facts, chart(x, y)))
    estimate = rate * half + start
    drawn = lambda *more: chart(x, y, lines=[cloud(pairs), *more])
    line = fit(rate, start, 0, 10, 40)
    return [
        question("plot_pairs", "Draw a scatter graph for this information.",
                 "Seven points, in the order of the table",
                 ["Stops go across and minutes go up. Do not join the "
                  "points."], figure=seen, worked=drawn()),
        question("estimate_y", "Draw a line of best fit. Use it to estimate the "
                 "time for %s stops." % num(half),
                 "About %s minutes" % num(estimate),
                 ["Go up from %s to the line, then across." % num(half),
                  OWN_LINE], figure=seen, worked=drawn(line)),
        question("whole_inputs", "Why is %s not a sensible number of stops?"
                 % num(half), "The number of stops is always whole.",
                 ["The line can be read there, but it cannot happen."],
                 figure=above(facts)),
        question("far_forecast", "A manager uses the line to predict the time "
                 "for %d stops. Comment on this." % far,
                 "The prediction is not reliable.",
                 ["%d is far outside the data, which goes from 2 to 8 stops."
                  % far, "The pattern may not continue."],
                 figure=above(facts))]


# ---- D. Independent practice -----------------------------------------

GOODS = ("toys", "books", "games", "shirts")


def practice_one(rng):
    goods = pick(rng, GOODS[0], GOODS)
    top, pairs = 22, [(2, 18), (3, 15), (4, 15), (5, 12), (6, 11), (7, 8)]
    if rng is not None:
        top = rng.randint(19, 23)
        gaps = either_side(rng, 6, (0, 1, 1, 2))
        pairs = [(x, top - 2 * x + g) for x, g in zip(range(2, 8), gaps)]
    ys = [v for _, v in pairs]
    need(strength(ys)[0] > F(4, 5) and min(ys) >= 2 and max(ys) <= 24)
    fair(pairs, -2, top)
    week, half, late = chosen(rng, (4, F(9, 2), 13), lambda r: (
        r.randint(2, 7), r.randint(2, 6) + F(1, 2), r.randint(12, 15)))
    shown = dict(pairs)[week]
    gap = shown - (top - 2 * week)
    need(gap != 0 and top - 2 * late < 0)
    stock = 100 * (top - 2 * half)
    x = scale("Weeks on sale", 10, 1, F(1, 2))
    y = scale("Stock left (hundreds)", 24, 4, 1)
    seen = above(together(
        given("Each point is a different type of %s. The line is a line of "
              "best fit." % goods[:-1]),
        chart(x, y, lines=[cloud(pairs), fit(-2, top, 0, 10)],
              tall=READING)))
    way = "above" if gap > 0 else "below"
    return [
        question("sign_of", "What type of correlation does the graph show?",
                 "Negative", ["Stock is usually lower after more weeks."],
                 figure=seen),
        question("estimate_y", "Use the line to estimate the stock left after "
                 "%s weeks." % num(half), num(stock),
                 ["The line is at %s, in hundreds." % num(top - 2 * half),
                  "%s × 100 = %s" % (num(top - 2 * half), num(stock))],
                 figure=seen),
        question("distance_to_line", "Compare the point at %d weeks with the "
                 "line. How much stock is it above or below the line?" % week,
                 "%d %s" % (100 * abs(gap), way),
                 ["Point: %d. Line: %d." % (100 * shown,
                                            100 * (top - 2 * week)),
                  "The difference is %d." % (100 * abs(gap))], figure=seen),
        question("inside_range", "Is the line useful for a type that has been "
                 "on sale for %d weeks? Explain." % late, "No",
                 ["%d weeks is outside the data. The line would give a "
                  "negative amount of stock." % late], figure=seen)]


def practice_two(rng):
    top, ys = 35, [31, 29, 30, 27, 26, 26, 23]
    if rng is not None:
        top = rng.randint(34, 38)
        ys = [int(top - F(3, 2) * x) + rng.choice((-1, 0, 0, 1))
              for x in range(2, 9)]
    rises = [i for i in range(6) if ys[i + 1] > ys[i]]
    need(len(rises) == 1 and strength(ys)[0] > F(4, 5)
         and min(ys) >= 21 and max(ys) <= 36)
    pairs = list(zip(range(2, 9), ys))
    fair(pairs, F(-3, 2), top)
    hours = pick(rng, 5, (3, 5, 7))
    estimate = top - F(3, 2) * hours
    x = scale("Hours of training each week", 10, 1)
    y = scale("Race time (minutes)", 36, 4, 1, 20)
    facts = table([["Hours"] + [p[0] for p in pairs], ["Minutes"] + ys])
    seen = above(together(
        given("Seven runners ran the same distance. The table shows their "
              "weekly training and their race times."), facts, chart(x, y)))
    alone = above(together(*seen["parts"][:2]))
    a, b = pairs[rises[0]], pairs[rises[0] + 1]
    proof = ["The runner with %d hours trained more, but was slower." % b[0]]
    level = [(p, q) for p, q in zip(pairs, pairs[1:]) if p[1] == q[1]]
    if level:
        p, q = level[0]
        proof.append("Another pair is %d and %d hours. Both runners took %d "
                     "minutes." % (p[0], q[0], p[1]))
    proof.append("Any pair works if the runner who trained more was not "
                 "faster.")
    return [
        question("plot_pairs", "Plot the results of the seven runners.",
                 "Seven points, in the order of the table",
                 ["The vertical axis starts at 20. Do not join the points."],
                 figure=seen, worked=chart(x, y, lines=[cloud(pairs)])),
        question("estimate_y", "Draw a line of best fit. Use your line to "
                 "estimate a typical time for a runner who trains for %d "
                 "hours a week." % hours,
                 "About %s minutes" % num(estimate),
                 ["Go up from %d to the line, then across." % hours, OWN_LINE,
                  "The runner who trained for %d hours took %d minutes. The "
                  "line shows a typical time, so the two can differ." % (
                      hours, dict(pairs)[hours])],
                 figure=seen, worked=chart(x, y, lines=[
                     cloud(pairs), fit(F(-3, 2), top, 0, 10, 36, 20)])),
        question("every_extra", "A coach says, “The runner who trains more "
                 "always runs faster.” Use two results to show that this is "
                 "not true.",
                 "%d hours: %d minutes. %d hours: %d minutes." % (*a, *b),
                 proof, figure=alone),
        question("other_causes", "Do these results prove that extra training "
                 "causes faster times? Explain. Suggest one other factor that "
                 "could affect race time.", "No",
                 ["The graph shows a link between different runners. It does "
                  "not show what caused it, or that training has no effect.",
                  "Fitness, experience or how hard they train could also "
                  "matter. Other sensible factors are fine."],
                 figure=alone)]


# ---- The ladder ------------------------------------------------------

def sections(seed):
    case = practice(seed)
    builders = (
        keep_pairs, one_cross, use_scale, name_pattern, strong_or_weak,
        partial(unusual, case), partial(judge_line, case),
        partial(draw_line, case), read_both_ways, partial(limits, case),
        cause_or_link, delivery, practice_one, practice_two)
    yield from ladder_kit.vary("statistics.scatter", builders, plan.STAGES,
                               seed, plan.expected_form, attempts=20000)

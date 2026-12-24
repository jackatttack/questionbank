"""Ratio stages 1-9: reading, ordering and connecting ratios.

Role: clean · Part of: questionbank/ratio · Pure

The Understanding ratio block of docs/RATIO_DESIGN.txt. Counters
introduce each idea before words. Seed zero is the reference Set A;
other seeds vary numbers and contexts but keep each stage's purpose.
Stages 4 and 9 borrow ratio_fraction forms through ratio.fractions.

A stage that would repeat an earlier question is regenerated, so each
block is free of duplicates before the ladder assembles it.
"""

from fractions import Fraction
from math import gcd
from random import Random
import hashlib
import json

from . import connections, ratio_model, ratio_plan
from .ratio_questions import (
    COLOURS, notation, fraction_text, working, counters, illustration,
    question,
)


# ---- Settings (editable) ---------------------------------------------

ORDER_CONTEXTS = (
    ("An animal shelter has", "dogs", "cats"),
    ("A chess club has", "boys", "girls"),
    ("A car park has", "cars", "vans"),
    ("A fruit bowl has", "apples", "pears"),
    ("A shelf has", "novels", "atlases"),
)

PART_CONTEXTS = (
    ("boys", "girls", "a club"),
    ("adults", "children", "a cinema queue"),
    ("cats", "dogs", "a vet's waiting room"),
)

MIX_CONTEXTS = (
    ("Red paint and blue paint are mixed", "red paint", "blue paint"),
    ("Sand and cement are mixed", "sand", "cement"),
    ("Orange squash and water are mixed", "orange squash", "water"),
)


# ---- Variation ------------------------------------------------------

def choose(rng, reference, alternatives):
    if rng is None:
        return reference
    return rng.choice(alternatives)


def distinct(rng, reference, size=2, low=2, high=9):
    """Different whole numbers, one per quantity."""
    if rng is None:
        return reference
    return tuple(rng.sample(range(low, high + 1), size))


def coprime_pair(rng, reference, low=1, high=9, ascending=False):
    if rng is None:
        return reference
    while True:
        pair = rng.sample(range(low, high + 1), 2)
        if gcd(*pair) == 1:
            return tuple(sorted(pair)) if ascending else tuple(pair)


def arrange(rng, counts, layout, colours):
    """Lay counters out; rows keep colours together, others mix them."""
    pools = [[colour] * count for colour, count in zip(colours, counts)]

    if layout == "row":
        return [colour for pool in pools for colour in pool]

    if rng is None:
        sequence = []
        while any(pools):
            for pool in pools:
                if pool:
                    sequence.append(pool.pop())
        return sequence

    sequence = [colour for pool in pools for colour in pool]
    rng.shuffle(sequence)
    return sequence


def fraction_line(numerator, denominator):
    """Write n/d, then its simplest form when that differs."""
    line = "%d/%d" % (numerator, denominator)
    value = Fraction(numerator, denominator)
    if value.denominator != denominator:
        line += " = " + fraction_text(value)
    return line


def fraction_link(ratio_level, fraction_level, capabilities, intention,
                  scaffolding="independent", reasoning="direct",
                  requested="fraction"):
    return connections.demand(
        "ratio.fractions",
        {"ratio": ratio_level, "fractions": fraction_level},
        capabilities, intention,
        scaffolding=scaffolding, reasoning=reasoning, requested=requested,
    )


# ---- Question families ----------------------------------------------

def counter_ratio(code, counts, layout, order, rng,
                  drawn_order=None, claimed=None, wording=None):
    """Read a ratio from coloured counters, in the order asked."""
    colours = COLOURS[:len(counts)]
    totals = dict(zip(colours, counts))
    drawn = drawn_order or colours
    sequence = arrange(rng, [totals[c] for c in drawn], layout, drawn)

    parts = [totals[colour] for colour in order]
    answer = notation(parts)

    if len(order) == 2:
        phrase = "%s counters to %s counters" % tuple(order)
    else:
        phrase = " to ".join(order) + " counters"

    steps = [
        "Count each colour: "
        + ", ".join("%d %s" % (totals[c], c) for c in order) + ".",
        "Write the numbers in the order asked: " + " to ".join(order) + ".",
        "The ratio is " + answer + ".",
    ]

    model = {
        "task": "read_counters",
        "order": list(order),
        "parts": parts,
        "ratio": ratio_model.representation(parts),
    }

    if claimed is None:
        prompt = wording or "Write the ratio of %s." % phrase
    else:
        prompt = (
            "Sam writes the ratio of %s as %s. Explain Sam's mistake "
            "and write the correct ratio." % (phrase, notation(claimed))
        )
        model["task"] = "error"
        model["claimed"] = list(claimed)
        steps.insert(0, "Sam has written the numbers in the wrong order.")

    return question(
        code, prompt, answer, model, working(*steps),
        figure=illustration(counters(sequence, layout)),
    )


def words_ratio(code, prompt, quantities, order):
    """Write a ratio from named quantities, in the order asked."""
    parts = [quantities[name] for name in order]
    answer = notation(parts)

    return question(
        code, prompt, answer,
        {
            "task": "words",
            "quantities": dict(quantities),
            "order": list(order),
            "parts": parts,
            "ratio": ratio_model.representation(parts),
        },
        working(
            "Match each number to its quantity: "
            + ", ".join("%d %s" % (quantities[n], n) for n in quantities)
            + ".",
            "Write them in the order asked: " + " to ".join(order) + ".",
            "The ratio is " + answer + ".",
        ),
    )


def from_total(code, prompt, total, known, known_name, other_name):
    """One quantity and the total are given; find the other first."""
    other = total - known
    parts = [known, other]
    answer = notation(parts)

    return question(
        code, prompt, answer,
        {
            "task": "from_total",
            "total": total,
            "parts": parts,
            "ratio": ratio_model.representation(parts),
        },
        working(
            "There are %d %s." % (known, known_name),
            "The rest are %s: %d − %d = %d." % (
                other_name, total, known, other),
            "The ratio is " + answer + ".",
        ),
    )


def grouped_counters(code, group, groups):
    """Identical groups of counters show the simplest form."""
    sequence = (["green"] * group[0] + ["orange"] * group[1]) * groups
    totals = [part * groups for part in group]
    answer = "%s = %s" % (notation(totals), notation(group))

    return question(
        code,
        "The counters are arranged in equal groups. Write the ratio of "
        "green to orange counters for all the counters, then use one "
        "group to write it in its simplest form.",
        answer,
        {"task": "groups", "group": list(group), "groups": groups},
        working(
            "Altogether there are %d green and %d orange: %s." % (
                totals[0], totals[1], notation(totals)),
            "There are %d identical groups." % groups,
            "One group has %d green and %d orange, so the simplest form "
            "is %s." % (group[0], group[1], notation(group)),
        ),
        figure=illustration(
            counters(sequence, "groups", group_size=sum(group))
        ),
    )


def missing(code, small, factor, hidden, scale_down=False):
    """Complete an equivalent ratio by scaling every part."""
    big = [part * factor for part in small]
    left, right = (big, list(small)) if scale_down else (list(small), big)
    answers = [right[index] for index in hidden]
    shown = ["?" if index in hidden else str(value)
             for index, value in enumerate(right)]

    plural = "s" if len(hidden) > 1 else ""
    operation = (
        "Every number on the left has been divided by %d." % factor
        if scale_down else
        "Every number on the left has been multiplied by %d." % factor
    )

    return question(
        code,
        "Find the missing number%s: %s = %s" % (
            plural, notation(left), " : ".join(shown)),
        " and ".join(str(answer) for answer in answers),
        {
            "task": "missing",
            "left": left,
            "right": right,
            "hidden": list(hidden),
            "answers": answers,
        },
        working(
            operation,
            "Do the same to every part: %s = %s." % (
                notation(left), notation(right)),
        ),
    )


# ---- Stage 1: reading a ratio from counters --------------------------

def reading(rng):
    pair = ("green", "orange")
    first = distinct(rng, (3, 5))

    return [
        counter_ratio("notation.counters", first, "row", pair, rng),
        counter_ratio(
            "notation.counters", first, "scattered", pair, rng,
            wording="These are the same counters, mixed up. Write the "
                    "ratio of green counters to orange counters.",
        ),
        counter_ratio(
            "notation.counters", distinct(rng, (6, 2)), "grid", pair, rng,
            wording="Write the ratio green : orange for these counters.",
        ),
        counter_ratio(
            "notation.counters", distinct(rng, (5, 9)), "row", pair, rng,
            drawn_order=("orange", "green"),
            wording="The orange counters are drawn first. Complete the "
                    "ratio green : orange = ? : ?",
        ),
    ]


# ---- Stage 2: order matters -----------------------------------------

def order_matters(rng):
    reverse = ("orange", "green")
    place, first, second = choose(rng, ORDER_CONTEXTS[0], ORDER_CONTEXTS)
    a, b = distinct(rng, (13, 17), 2, 5, 20)
    error_counts = distinct(rng, (2, 5))

    return [
        counter_ratio("notation.order", distinct(rng, (2, 7)),
                      "row", reverse, rng),
        words_ratio(
            "notation.order",
            "%s %d %s and %d %s. Write the ratio of %s to %s." % (
                place, a, first, b, second, second, first),
            {first: a, second: b},
            [second, first],
        ),
        counter_ratio("notation.order", distinct(rng, (4, 9)),
                      "scattered", reverse, rng),
        counter_ratio("notation.error", error_counts, "row",
                      ("green", "orange"), rng,
                      claimed=list(error_counts)[::-1]),
    ]


# ---- Stage 3: three-part ratios -------------------------------------

def three_part(rng):
    beads = distinct(rng, (4, 7, 2), 3, 2, 9)
    fruit = distinct(rng, (6, 3, 5), 3, 2, 9)

    return [
        counter_ratio("notation.three_part", distinct(rng, (2, 3, 4), 3, 1, 6),
                      "row", ("green", "orange", "pink"), rng),
        counter_ratio("notation.three_part", distinct(rng, (5, 1, 3), 3, 1, 6),
                      "scattered", ("pink", "green", "orange"), rng),
        words_ratio(
            "notation.three_part",
            "A bag holds %d red, %d blue and %d yellow beads. Write the "
            "ratio of red to blue to yellow beads." % beads,
            {"red": beads[0], "blue": beads[1], "yellow": beads[2]},
            ["red", "blue", "yellow"],
        ),
        words_ratio(
            "notation.three_part",
            "A fruit bowl holds %d apples, %d pears and %d bananas. Write "
            "the ratio of bananas to apples to pears." % fruit,
            {"apples": fruit[0], "pears": fruit[1], "bananas": fruit[2]},
            ["bananas", "apples", "pears"],
        ),
    ]


# ---- Stage 4: part-to-part and part-to-whole ------------------------

def counter_fraction(rng):
    counts = distinct(rng, (3, 4), 2, 2, 8)
    sequence = arrange(rng, counts, "row", ("green", "orange"))
    total = sum(counts)

    return question(
        "fraction.part_whole",
        "What fraction of the counters are green?",
        fraction_text(Fraction(counts[0], total)),
        {"task": "part_whole", "parts": list(counts), "selected": 0},
        working(
            "There are %d counters altogether." % total,
            "%d of them are green." % counts[0],
            fraction_line(counts[0], total),
        ),
        figure=illustration(counters(sequence, "row")),
        demand=fraction_link(
            1, 1, ["count_parts", "form_fraction_of_whole"],
            "See that the whole is every counter, not the other colour.",
            scaffolding="guided",
        ),
    )


def part_part(rng):
    first, second, place = choose(rng, PART_CONTEXTS[0], PART_CONTEXTS)
    a, b = coprime_pair(rng, (2, 5), 1, 9, ascending=True)

    return question(
        "fraction.part_part",
        "The ratio of %s to %s in %s is %s. The number of %s is what "
        "fraction of the number of %s?" % (
            first, second, place, notation((a, b)), first, second),
        fraction_text(Fraction(a, b)),
        {"task": "part_part", "parts": [a, b]},
        working(
            "For every %d %s there are %d %s." % (a, first, b, second),
            "Compare one part with the other part, not with the total.",
            fraction_line(a, b),
        ),
        demand=fraction_link(
            1, 2, ["compare_parts", "form_fraction"],
            "Contrast a part compared with a part against a part of "
            "the whole.",
            reasoning="comparison",
        ),
    )


def mixture_fraction(rng):
    sentence, first, second = choose(rng, MIX_CONTEXTS[0], MIX_CONTEXTS)
    parts = distinct(rng, (3, 5), 2, 1, 9)
    total = sum(parts)

    return question(
        "fraction.part_whole",
        "%s in the ratio %s. What fraction of the mixture is %s?" % (
            sentence, notation(parts), second),
        fraction_text(Fraction(parts[1], total)),
        {"task": "part_whole", "parts": list(parts), "selected": 1},
        working(
            "The mixture has %d + %d = %d equal parts." % (
                parts[0], parts[1], total),
            "%d of them are %s." % (parts[1], second),
            fraction_line(parts[1], total),
        ),
        demand=fraction_link(
            1, 2, ["count_parts", "form_fraction_of_whole"],
            "Add the parts to find the whole before writing a fraction.",
        ),
    )


def from_fraction(rng):
    if rng is None:
        numerator, denominator = 3, 8
    else:
        while True:
            denominator = rng.randint(3, 10)
            numerator = rng.randint(1, denominator - 1)
            if gcd(numerator, denominator) == 1:
                break

    other = denominator - numerator
    answer = notation((numerator, other))

    return question(
        "fraction.from_fraction",
        "In a car park, %d/%d of the cars are red. The rest are silver. "
        "Write the ratio of red cars to silver cars." % (
            numerator, denominator),
        answer,
        {"task": "from_fraction", "given": [numerator, denominator]},
        working(
            "Think of the cars as %d equal parts." % denominator,
            "%d parts are red, so %d − %d = %d parts are silver." % (
                numerator, denominator, numerator, other),
            "The ratio of red to silver is " + answer + ".",
        ),
        demand=fraction_link(
            2, 2, ["complement_fraction", "form_ratio"],
            "Turn a fraction of the whole back into a part-to-part ratio.",
            requested="ratio",
        ),
    )


def parts_and_wholes(rng):
    return [
        counter_fraction(rng),
        part_part(rng),
        mixture_fraction(rng),
        from_fraction(rng),
    ]


# ---- Stage 5: ratios from descriptions ------------------------------

def descriptions(rng):
    rice, water = distinct(rng, (2, 3), 2, 2, 6)
    won, lost = distinct(rng, (8, 5), 2, 2, 15)
    netball_won, netball_lost = distinct(rng, (9, 5), 2, 2, 12)
    boys, girls = distinct(rng, (13, 17), 2, 8, 18)

    return [
        words_ratio(
            "notation.description",
            "For every %d cups of rice, a recipe uses %d cups of water. "
            "Write the ratio of rice to water." % (rice, water),
            {"rice": rice, "water": water},
            ["rice", "water"],
        ),
        words_ratio(
            "notation.description",
            "A football team won %d games and lost %d. Write the ratio "
            "of wins to losses." % (won, lost),
            {"wins": won, "losses": lost},
            ["wins", "losses"],
        ),
        from_total(
            "notation.description",
            "A netball team played %d games and won %d of them. None were "
            "drawn. Write the ratio of wins to losses." % (
                netball_won + netball_lost, netball_won),
            netball_won + netball_lost, netball_won, "wins", "losses",
        ),
        from_total(
            "notation.description",
            "There are %d pupils in a class. %d are boys. Write the ratio "
            "of boys to girls." % (boys + girls, boys),
            boys + girls, boys, "boys", "girls",
        ),
    ]


# ---- Stages 6 and 7: one group makes the whole, then back -----------
#
# Teacher's note (17 Dec): take time to show how one group makes the
# whole before taking a whole apart. Stage 6 builds totals from equal
# groups; stage 7 splits totals into equal groups. Set A mirrors them
# (Ella's 5 bags of 3 red and 4 blue, then 15 red and 20 blue shared into
# 5 bags). Every prompt says what to find and in which order.

def counted(number, noun):
    """'1 orange counter', '3 orange counters'."""
    return "%d %s%s" % (number, noun, "" if number == 1 else "s")


def group_sequence(group, count):
    return (["green"] * group[0] + ["orange"] * group[1]) * count


def build_from_groups(group, count):
    """Equal groups drawn: find the totals, then the ratio of the whole."""
    totals = [part * count for part in group]
    return question(
        "notation.equivalent_groups",
        "Each group has %s and %s. There are %d groups. How many green "
        "counters and how many orange counters are there altogether? Write "
        "the ratio of green to orange using your two totals. "
        "Do not simplify it." % (
            counted(group[0], "green counter"),
            counted(group[1], "orange counter"), count),
        "%d green and %d orange; %s" % (totals[0], totals[1], notation(totals)),
        {"task": "groups", "group": list(group), "groups": count},
        working(
            "One group has %d green and %d orange." % tuple(group),
            "%d groups: %d × %d = %d green and %d × %d = %d orange." % (
                count, count, group[0], totals[0], count, group[1], totals[1]),
            "The ratio of green to orange is %s." % notation(totals),
        ),
        figure=illustration(counters(
            group_sequence(group, count), "groups", group_size=sum(group))),
    )


def build_bags(group, bags):
    """Identical bags bought: the whole is the bag repeated."""
    totals = [part * bags for part in group]
    return question(
        "notation.equivalent_groups",
        "Each bag contains %s and %s. Ella buys %d bags. How many red sweets "
        "and how many blue sweets does she have altogether? Write the ratio "
        "of red sweets to blue sweets using your two totals. "
        "Do not simplify it." % (
            counted(group[0], "red sweet"), counted(group[1], "blue sweet"),
            bags),
        "%d red and %d blue; %s" % (totals[0], totals[1], notation(totals)),
        {"task": "groups", "group": list(group), "groups": bags},
        working(
            "Every bag has %d red and %d blue." % tuple(group),
            "%d bags: %d × %d = %d red and %d × %d = %d blue." % (
                bags, bags, group[0], totals[0], bags, group[1], totals[1]),
            "The ratio of red to blue is %s." % notation(totals),
        ),
    )


def build_packets(group, packets):
    """One packet and a box of packets: two ratios for the same mixture."""
    totals = [part * packets for part in group]
    return question(
        "notation.equivalent_groups",
        "A packet holds %s and %s. A box holds %d of these packets. Write the "
        "ratio of red pens to blue pens for one packet and for the whole box. "
        "Use the actual numbers of pens each time. "
        "Explain why the two ratios are equivalent." % (
            counted(group[0], "red pen"), counted(group[1], "blue pen"),
            packets),
        "One packet %s; the box %s. The box is %d packets, so both parts are "
        "multiplied by %d." % (notation(group), notation(totals), packets,
                               packets),
        {"task": "groups", "group": list(group), "groups": packets},
        working(
            "One packet: %s." % notation(group),
            "The box: %d × %d = %d red and %d × %d = %d blue, so %s." % (
                packets, group[0], totals[0], packets, group[1], totals[1],
                notation(totals)),
            "Both parts are multiplied by %d, so %s and %s are equivalent." % (
                packets, notation(group), notation(totals)),
        ),
    )


def shared_bags(seed):
    """The same bags are built in stage 6 and taken apart in stage 7."""
    if seed == 0:
        return (3, 4), 5
    rng = Random("ratio.understanding.bags.%d" % seed)
    return coprime_pair(rng, (3, 4), 2, 6), rng.randint(3, 6)


def build_whole(rng, bag_example=None):
    group = coprime_pair(rng, (2, 1), 1, 3)
    first, second = (3, 5) if rng is None else tuple(rng.sample((2, 3, 4, 5), 2))
    sweets = coprime_pair(rng, (3, 4), 2, 6)
    bags = choose(rng, 5, (3, 4, 5, 6))
    if bag_example is not None:
        sweets, bags = bag_example
    pens = coprime_pair(rng, (2, 3), 1, 5)
    while rng is not None and pens == sweets:
        pens = coprime_pair(rng, (2, 3), 1, 5)
    packets = choose(rng, 4, (2, 3, 4, 5))
    return [
        build_from_groups(group, first),
        build_from_groups(group, second),
        build_bags(sweets, bags),
        build_packets(pens, packets),
    ]


def split_drawn(group, count):
    """Equal groups drawn: read one group, then both ratios."""
    totals = [part * count for part in group]
    return question(
        "notation.equivalent_groups",
        "These counters are in %d equal groups. How many green counters and "
        "how many orange counters are in one group? Write the ratio of green "
        "to orange for one group and for all the counters." % count,
        "%d green and %d orange in each group; one group %s, all the "
        "counters %s" % (group[0], group[1], notation(group), notation(totals)),
        {"task": "groups", "group": list(group), "groups": count},
        working(
            "Count one group: %d green and %d orange, so %s." % (
                group[0], group[1], notation(group)),
            "There are %d groups: %d green and %d orange altogether, so %s." % (
                count, totals[0], totals[1], notation(totals)),
            "Both ratios describe the same counters: %s = %s." % (
                notation(totals), notation(group)),
        ),
        figure=illustration(counters(
            group_sequence(group, count), "groups", group_size=sum(group))),
    )


def split_given(group, count, rng):
    """A mixed pile and a number of groups: share each colour equally."""
    totals = [part * count for part in group]
    sequence = arrange(rng, totals, "grid", ("green", "orange"))
    return question(
        "notation.equivalent_groups",
        "There are %s and %s. Split them into %d equal groups so that every "
        "group is the same. How many green counters and how many orange "
        "counters go in each group? Write the ratio of green to orange for all "
        "the counters and for one group." % (
            counted(totals[0], "green counter"),
            counted(totals[1], "orange counter"), count),
        "%d green and %d orange in each group; %s = %s" % (
            group[0], group[1], notation(totals), notation(group)),
        {"task": "groups", "group": list(group), "groups": count},
        working(
            "Share the green: %d ÷ %d = %d." % (totals[0], count, group[0]),
            "Share the orange: %d ÷ %d = %d." % (totals[1], count, group[1]),
            "Each group has %d green and %d orange, so %s = %s." % (
                group[0], group[1], notation(totals), notation(group)),
        ),
        figure=illustration(counters(sequence, "grid")),
    )


def split_bags(group, bags):
    """Sweets shared equally between bags: find one bag's ratio."""
    totals = [part * bags for part in group]
    return question(
        "notation.equivalent_groups",
        "Ella shares %s and %s equally between %d bags, so every bag holds "
        "the same sweets. How many red sweets and how many blue sweets are in "
        "one bag? Write the ratio of red sweets to blue sweets for one bag." % (
            counted(totals[0], "red sweet"), counted(totals[1], "blue sweet"),
            bags),
        "%d red and %d blue in one bag; %s = %s" % (
            group[0], group[1], notation(totals), notation(group)),
        {"task": "groups", "group": list(group), "groups": bags},
        working(
            "Red in one bag: %d ÷ %d = %d." % (totals[0], bags, group[0]),
            "Blue in one bag: %d ÷ %d = %d." % (totals[1], bags, group[1]),
            "So %s = %s." % (notation(totals), notation(group)),
        ),
    )


def most_groups(group, count, rng):
    """Choose the number of groups: the largest number dividing both."""
    totals = [part * count for part in group]
    sequence = arrange(rng, totals, "grid", ("green", "orange"))
    return question(
        "notation.equivalent_groups",
        "There are %s and %s. Split them into equal groups, with the same "
        "number of green counters and the same number of orange counters in "
        "every group. What is the largest number of groups you can make? "
        "Write the ratio of green to orange for one group." % (
            counted(totals[0], "green counter"),
            counted(totals[1], "orange counter")),
        "%d groups, each with %d green and %d orange; %s = %s" % (
            count, group[0], group[1], notation(totals), notation(group)),
        {"task": "groups", "group": list(group), "groups": count},
        working(
            "The number of groups must divide both %d and %d." % tuple(totals),
            "The largest number that divides both is %d." % count,
            "Each group: %d ÷ %d = %d green and %d ÷ %d = %d orange." % (
                totals[0], count, group[0], totals[1], count, group[1]),
            "So %s = %s." % (notation(totals), notation(group)),
        ),
        figure=illustration(counters(sequence, "grid")),
    )


def take_apart(rng, bag_example=None):
    drawn = coprime_pair(rng, (2, 3), 1, 4)
    drawn_count = choose(rng, 4, (2, 3, 4))
    given = coprime_pair(rng, (5, 3), 1, 6)
    given_count = choose(rng, 2, (2, 3))
    sweets = coprime_pair(rng, (3, 4), 2, 6)
    bags = choose(rng, 5, (3, 4, 5, 6))
    if bag_example is not None:
        sweets, bags = bag_example
    most = coprime_pair(rng, (3, 2), 1, 4)
    most_count = choose(rng, 4, (2, 3, 4))
    return [
        split_drawn(drawn, drawn_count),
        split_given(given, given_count, rng),
        split_bags(sweets, bags),
        most_groups(most, most_count, rng),
    ]


# ---- Stage 8: missing values in equivalent ratios -------------------

def three_part_base(rng):
    if rng is None:
        return (1, 2, 3)
    while True:
        parts = tuple(rng.sample(range(1, 7), 3))
        if gcd(gcd(*parts[:2]), parts[2]) == 1:
            return parts


def missing_values(rng):
    factors = (2, 3, 4, 5, 6)
    return [
        missing("notation.missing_value", coprime_pair(rng, (3, 4)),
                choose(rng, 3, factors), [1]),
        missing("notation.missing_value", coprime_pair(rng, (2, 5)),
                choose(rng, 4, factors), [0]),
        missing("notation.missing_value", coprime_pair(rng, (3, 4)),
                choose(rng, 2, factors), [1], scale_down=True),
        missing("notation.missing_value", three_part_base(rng),
                choose(rng, 4, (2, 3, 4, 5)), [1, 2]),
    ]


# ---- Stage 9: mixed practice and find the mistake -------------------

def share_fraction(rng):
    parts = distinct(rng, (4, 5), 2, 1, 9)
    total = sum(parts)

    return question(
        "fraction.part_whole",
        "Ali and Ben share sweets in the ratio %s. What fraction of the "
        "sweets does Ali get?" % notation(parts),
        fraction_text(Fraction(parts[0], total)),
        {"task": "part_whole", "parts": list(parts), "selected": 0},
        working(
            "The sweets are split into %d + %d = %d equal parts." % (
                parts[0], parts[1], total),
            "Ali gets %d of them." % parts[0],
            fraction_line(parts[0], total),
        ),
        demand=fraction_link(
            2, 2, ["count_parts", "form_fraction_of_whole"],
            "Use a ratio in context without counters or prompts.",
        ),
    )


def part_whole_error(rng):
    a, b = coprime_pair(rng, (2, 3), 1, 9, ascending=True)
    correct = Fraction(a, a + b)

    return question(
        "notation.error",
        "Mia says that if the ratio of boys to girls in a class is %s, "
        "then %s of the class are boys. Explain her mistake and give the "
        "correct fraction." % (notation((a, b)), fraction_text(Fraction(a, b))),
        fraction_text(correct),
        {"task": "part_whole_error", "parts": [a, b]},
        working(
            "Mia has compared the boys with the girls, not with the class.",
            "The class has %d + %d = %d equal parts." % (a, b, a + b),
            "Boys are " + fraction_line(a, a + b) + " of the class.",
        ),
    )


def mixed(rng):
    return [
        counter_ratio("notation.order", distinct(rng, (7, 3)),
                      "grid", ("orange", "green"), rng),
        missing("notation.missing_value", coprime_pair(rng, (5, 2)),
                choose(rng, 3, (2, 3, 4, 5, 6)), [1]),
        share_fraction(rng),
        part_whole_error(rng),
    ]


# ---- Public teaching stages -----------------------------------------

BUILDERS = (
    reading,
    order_matters,
    three_part,
    parts_and_wholes,
    descriptions,
    build_whole,
    take_apart,
    missing_values,
    mixed,
)


def signature(item):
    raw = json.dumps(
        [item["prompt"], item.get("figure")],
        sort_keys=True, separators=(",", ":"),
    ).encode()
    return hashlib.sha256(raw).hexdigest()


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    seen = set()

    for index, builder in enumerate(BUILDERS):
        title = ratio_plan.STAGES[index][0]

        for attempt in range(50):
            if seed == 0 and attempt == 0:
                rng = None
            else:
                rng = Random("ratio.understanding.%d.%d.%d"
                             % (index, seed, attempt))

            if builder in (build_whole, take_apart):
                rows = builder(rng, shared_bags(seed))
            else:
                rows = builder(rng)
            marks = [signature(item) for item in rows]

            if len(set(marks)) == len(marks) and not seen.intersection(marks):
                break
            if rng is None:
                raise ValueError("Set A repeats a question in " + title)
        else:
            raise ValueError("Could not vary " + title)

        actual = [item["form"] for item in rows]
        expected = [
            ratio_plan.expected_form(index + 1, position)
            for position in range(1, 5)
        ]

        if actual != expected:
            raise ValueError("Unexpected teaching sequence in " + title)

        seen.update(marks)
        yield title, rows
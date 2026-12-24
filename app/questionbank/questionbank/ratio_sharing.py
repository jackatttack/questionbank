"""Ratio stages 17-26: equal-sized piles.

Role: clean · Part of: questionbank/ratio · Pure

The teacher's model for sharing: split a ratio into equal-sized piles,
find one pile, then build every share from it. Set A opens with the
teacher's own example, 28 shared in the ratio 3 : 4, drawn as stacks of
counters, and closes with the matching misconception. Pictures fade:
drawn piles first, supporting pictures at the start of new ideas, then
none. Neighbouring questions are paired: the same ratio with a new
total, the same story asked the other way round.
"""

from fractions import Fraction
from math import gcd
from random import Random
import hashlib
import json

from . import ladder_kit
from . import ratio_plan
from .ratio_questions import (
    COLOURS, notation, working, piles, illustration, question,
)
from .ratio_simplifying import decimal_text, listing


# ---- Settings (editable) ---------------------------------------------

FIRST_STAGE = ratio_plan.stage_number(ratio_plan.SHARING[0])

NAME_PAIRS = (
    ("Ana", "Ben"), ("Asha", "Ben"), ("Cara", "Dev"), ("Ella", "Finn"),
    ("Gita", "Hal"), ("Isla", "Jay"), ("Amir", "Beth"),
)
NAME_TRIOS = (("Kim", "Lee", "Max"), ("Nia", "Omar", "Pip"),
              ("Rosa", "Sam", "Tia"))
ORDINALS = ("the first share", "the second share", "the third share")

PAIRS = tuple(
    (a, b) for a in range(1, 8) for b in range(1, 8)
    if a != b and gcd(a, b) == 1 and a + b <= 9
)
TRIPLES = tuple(
    (a, b, c)
    for a in range(1, 8) for b in range(1, 8) for c in range(1, 8)
    if len({a, b, c}) == 3 and gcd(gcd(a, b), c) == 1 and a + b + c <= 12
)
ANGLE_TRIPLES = tuple(t for t in TRIPLES if 180 % sum(t) == 0)


# ---- Quantities ------------------------------------------------------

def amount(value, unit=""):
    value = Fraction(value)
    if unit == "£":
        if value.denominator == 1:
            return "£%d" % value
        pence = value * 100
        if pence.denominator != 1:
            raise ValueError("Money must be whole pence")
        return "£%d.%02d" % divmod(int(pence), 100)
    number = decimal_text(value)
    if unit == "°":
        return number + "°"
    if unit:
        return "%s %s" % (number, unit)
    return number


def coefficient(number, letter="k"):
    return letter if number == 1 else "%d%s" % (number, letter)


def pile_groups(names, parts, values=None):
    return [
        {
            "name": names[index] if names else "",
            "colour": COLOURS[index],
            "piles": part,
            "value": values[index] if values else None,
        }
        for index, part in enumerate(parts)
    ]


# ---- Question families ----------------------------------------------

def share_question(code, prompt, parts, known, ask, names=None, unit="",
                   figure=None):
    """Find one pile from what is known, then build the shares asked.

    known: ("total", value), ("shares", indices, value) or
    ("difference", [smaller, larger], value). ask: "all", "total" or a
    list of share positions.
    """
    parts = list(parts)
    kind = known[0]

    if kind == "total":
        indices = list(range(len(parts)))
        known_piles = sum(parts)
    elif kind == "shares":
        indices = list(known[1])
        known_piles = sum(parts[i] for i in indices)
    elif kind == "difference":
        indices = list(known[1])
        known_piles = parts[indices[1]] - parts[indices[0]]
    else:
        raise ValueError("Unknown kind of known information")

    if known_piles <= 0:
        raise ValueError("The known piles must be positive")

    value = Fraction(known[-1])
    pile = value / known_piles
    shares = [part * pile for part in parts]
    labels = list(names) if names else [None] * len(parts)

    def who(i):
        return labels[i] or ORDINALS[i]

    def with_name(i):
        text = amount(shares[i], unit)
        return text if labels[i] is None else "%s %s" % (labels[i], text)

    if ask == "all":
        wanted = list(range(len(parts)))
        result = listing([with_name(i) for i in wanted])
    elif ask == "total":
        wanted = []
        result = amount(sum(shares), unit)
    else:
        wanted = list(ask)
        result = listing([amount(shares[i], unit) for i in wanted])

    if kind == "total":
        first = "Altogether there are %s = %d equal piles." % (
            " + ".join(str(p) for p in parts), known_piles)
    elif kind == "shares" and len(indices) == 1:
        i = indices[0]
        first = "%s has %d pile%s." % (
            who(i)[0].upper() + who(i)[1:], parts[i],
            "" if parts[i] == 1 else "s")
    elif kind == "shares":
        first = "%s together have %s = %d piles." % (
            listing([who(i) for i in indices]),
            " + ".join(str(parts[i]) for i in indices), known_piles)
        first = first[0].upper() + first[1:]
    else:
        small, large = indices
        first = "%s has %d − %d = %d more piles than %s." % (
            who(large)[0].upper() + who(large)[1:],
            parts[large], parts[small], known_piles, who(small))

    steps = [
        first,
        "One pile is %s ÷ %d = %s." % (
            amount(value, unit), known_piles, amount(pile, unit)),
    ]

    if ask == "total":
        steps.append("Altogether: %d × %s = %s." % (
            sum(parts), amount(pile, unit), amount(sum(shares), unit)))
    else:
        for i in wanted:
            steps.append("%s: %d × %s = %s." % (
                who(i)[0].upper() + who(i)[1:], parts[i],
                amount(pile, unit), amount(shares[i], unit)))

    answers = [sum(shares)] if ask == "total" else [shares[i] for i in wanted]

    return question(
        code, prompt, result,
        {
            "task": "share",
            "parts": parts,
            "known": {"kind": kind, "indices": indices, "value": str(value)},
            "ask": ask if isinstance(ask, str) else list(ask),
            "unit": unit,
            "pile": str(pile),
            "answers": [str(answer) for answer in answers],
        },
        working(*steps),
        figure=figure,
    )


def pile_k_question(code, prompt, letters, parts, known=None):
    """Call one pile k, then solve with the same equal-piles idea."""
    terms = ["%s = %s" % (l, coefficient(p)) for l, p in zip(letters, parts)]

    if known is None:
        return question(
            code, prompt, ", ".join(terms),
            {"task": "pile_k", "letters": list(letters),
             "parts": list(parts), "known": None},
            working(
                "Each part is a number of equal piles.",
                "Call the size of one pile k.",
                ", ".join(terms),
            ),
        )

    kind, value = known
    value = Fraction(value)

    if kind == "total":
        piles_known = sum(parts)
        equation = "%s = %s = %s" % (
            " + ".join(coefficient(p) for p in parts),
            coefficient(piles_known), amount(value))
    elif kind == "difference":
        piles_known = parts[1] - parts[0]
        equation = "%s − %s = %s = %s" % (
            coefficient(parts[1]), coefficient(parts[0]),
            coefficient(piles_known), amount(value))
    else:
        raise ValueError("Unknown kind of known information")

    k = value / piles_known
    values = ["%s = %s" % (l, amount(p * k)) for l, p in zip(letters, parts)]

    return question(
        code, prompt, ", ".join(values),
        {"task": "pile_k", "letters": list(letters), "parts": list(parts),
         "known": {"kind": kind, "value": str(value)}},
        working(
            "Let one pile be k: " + ", ".join(terms) + ".",
            equation + ".",
            "So k = %s." % amount(k),
            ", ".join(values),
        ),
    )


def share_error(code, parts, total, name):
    """The teacher's misconception: divide the total by each part."""
    piles_total = sum(parts)
    pile = Fraction(total, piles_total)
    shares = [amount(part * pile) for part in parts]

    return question(
        code,
        "%s shares %d in the ratio %s by working out %s. Explain the "
        "mistake and find the correct shares." % (
            name, total, notation(parts),
            " and ".join("%d ÷ %d" % (total, p) for p in parts)),
        "Divide %d into %d equal piles, not by each part: %s." % (
            total, piles_total, listing(shares)),
        {"task": "share_error", "parts": list(parts), "total": total},
        working(
            "%s has divided by each number in the ratio." % name,
            "The ratio %s makes %s = %d equal piles." % (
                notation(parts), " + ".join(str(p) for p in parts),
                piles_total),
            "One pile is %d ÷ %d = %s." % (total, piles_total, amount(pile)),
            "The shares are %s." % listing(shares),
        ),
    )


# ---- Variation helpers ----------------------------------------------

def pick(rng, reference, pool, avoid=()):
    if rng is None:
        return reference
    return rng.choice([item for item in pool if item not in avoid])


def awkward(rng, reference, pool, low, high, piles_of, denominators):
    """Parts and a known value whose single pile is not a whole number."""
    if rng is None:
        return reference
    for _ in range(500):
        parts = rng.choice(pool)
        value = rng.randint(low, high)
        pile = Fraction(value, piles_of(parts))
        if pile.denominator in denominators:
            return parts, value
    raise ValueError("Could not find a non-whole pile")


# ---- Stages ---------------------------------------------------------

def drawn(rng):
    names = pick(rng, ("Ana", "Ben"), NAME_PAIRS)
    first = pick(rng, (3, 4), PAIRS)
    u1 = pick(rng, 4, (2, 3, 4, 5))
    u2 = pick(rng, 5, range(3, 10), (u1,))
    names2 = pick(rng, ("Cara", "Dev"), NAME_PAIRS, (names,))
    second = pick(rng, (2, 5), PAIRS, (first,))
    u3 = pick(rng, 3, range(2, 7))
    names3 = pick(rng, ("Ella", "Finn"), NAME_PAIRS, (names, names2))
    third = pick(rng, (4, 1), [p for p in PAIRS if p[0] > p[1]],
                 (first, second))
    u4 = pick(rng, 6, range(2, 9))

    def drawn_share(people, parts, unit, things, stacks):
        total = sum(parts) * unit
        figure = illustration(piles(
            pile_groups(people, parts),
            per_pile=unit if stacks else None, above=total,
        ))
        return share_question(
            "share.total_drawn",
            "%s and %s share %d %s in the ratio %s. Use the equal piles to "
            "find how many each gets." % (
                people[0], people[1], total, things, notation(parts)),
            parts, ("total", total), "all", people, figure=figure,
        )

    return [
        drawn_share(names, first, u1, "sweets", True),
        drawn_share(names, first, u2, "sweets", False),
        drawn_share(names2, second, u3, "stickers", False),
        drawn_share(names3, third, u4, "marbles", False),
    ]


def sharing(rng):
    first = pick(rng, (3, 5), PAIRS)
    total = sum(first) * pick(rng, 5, range(3, 13))
    people = pick(rng, ("Amir", "Beth"), NAME_PAIRS)
    second = pick(rng, (4, 5), PAIRS)
    stickers = sum(second) * pick(rng, 6, range(2, 10))
    drink = pick(rng, (1, 2), ((1, 2), (1, 3), (2, 3), (1, 4), (2, 5)))
    volume = sum(drink) * pick(rng, 200, (50, 100, 150, 200))

    return [
        share_question(
            "share.total",
            "Share £%d in the ratio %s." % (total, notation(first)),
            first, ("total", total), "all", unit="£"),
        share_question(
            "share.total",
            "Share £%d in the ratio %s." % (total, notation(first[::-1])),
            first[::-1], ("total", total), "all", unit="£"),
        share_question(
            "share.total",
            "%s and %s share %d stickers in the ratio %s. How many does "
            "%s get?" % (people[0], people[1], stickers, notation(second),
                         people[1]),
            second, ("total", stickers), [1], people),
        share_question(
            "share.total",
            "A %d ml drink is made from juice and water in the ratio %s. "
            "How much juice is in the drink?" % (volume, notation(drink)),
            drink, ("total", volume), [0], ("juice", "water"), unit="ml"),
    ]


def three_way(rng):
    first = pick(rng, (2, 3, 5), TRIPLES)
    total = sum(first) * pick(rng, 6, range(2, 10))
    second = pick(rng, (1, 2, 3), TRIPLES, (first,))
    total2 = sum(second) * pick(rng, 8, range(2, 10))
    trio = pick(rng, ("Kim", "Lee", "Max"), NAME_TRIOS)
    third = pick(rng, (2, 3, 4), TRIPLES)
    money = sum(third) * pick(rng, 8, range(2, 13))
    angles = pick(rng, (1, 2, 3), ANGLE_TRIPLES)

    return [
        share_question(
            "share.three_part",
            "Share %d in the ratio %s." % (total, notation(first)),
            first, ("total", total), "all",
            figure=illustration(
                piles(pile_groups(None, first), above=total),
                role="supporting",
            )),
        share_question(
            "share.three_part",
            "Share %d in the ratio %s." % (total2, notation(second)),
            second, ("total", total2), "all"),
        share_question(
            "share.three_part",
            "%s, %s and %s share £%d in the ratio %s. How much does the "
            "person with the largest share get?" % (
                trio + (money, notation(third))),
            third, ("total", money), [third.index(max(third))], trio,
            unit="£"),
        share_question(
            "share.three_part",
            "The angles in a triangle are in the ratio %s. Find the "
            "largest angle." % notation(angles),
            angles, ("total", 180), [angles.index(max(angles))],
            unit="°"),
    ]


def other_share(rng):
    people = pick(rng, ("Asha", "Ben"), NAME_PAIRS)
    ratio = pick(rng, (3, 4), PAIRS)
    u1 = pick(rng, 5, range(2, 10))
    u2 = pick(rng, 7, range(2, 10), (u1,))
    mix = pick(rng, (1, 4), ((1, 4), (1, 3), (1, 5), (2, 5)))
    cement = mix[0] * pick(rng, 6, range(2, 10))
    choir = pick(rng, (5, 7), [p for p in PAIRS if min(p) >= 2])
    boys = choir[0] * pick(rng, 7, range(2, 10))

    return [
        share_question(
            "share.other_share",
            "%s and %s share money in the ratio %s. %s gets £%d. How much "
            "does %s get?" % (people[0], people[1], notation(ratio),
                              people[0], ratio[0] * u1, people[1]),
            ratio, ("shares", [0], ratio[0] * u1), [1], people, unit="£",
            figure=illustration(
                piles(pile_groups(people, ratio,
                                  ["£%d" % (ratio[0] * u1), "?"]),
                      arrangement="rows"),
                role="supporting",
            )),
        share_question(
            "share.other_share",
            "%s and %s share money in the ratio %s. %s gets £%d. How much "
            "does %s get?" % (people[0], people[1], notation(ratio),
                              people[1], ratio[1] * u2, people[0]),
            ratio, ("shares", [1], ratio[1] * u2), [0], people, unit="£"),
        share_question(
            "share.other_share",
            "Concrete is made from cement and sand in the ratio %s. A "
            "builder uses %d kg of cement. How much sand does she need?" % (
                notation(mix), cement),
            mix, ("shares", [0], cement), [1], ("cement", "sand"),
            unit="kg"),
        share_question(
            "share.other_share",
            "The ratio of boys to girls in a choir is %s. There are %d "
            "boys. How many girls are there?" % (notation(choir), boys),
            choir, ("shares", [0], boys), [1], ("boys", "girls")),
    ]


def from_share(rng):
    people = pick(rng, ("Asha", "Ben"), NAME_PAIRS)
    ratio = pick(rng, (3, 4), PAIRS)
    money = ratio[0] * pick(rng, 5, range(2, 10))
    cards = pick(rng, ("Gita", "Hal"), NAME_PAIRS, (people,))
    card_ratio = pick(rng, (2, 7), PAIRS, (ratio,))
    held = card_ratio[1] * pick(rng, 4, range(2, 10))
    trio = pick(rng, ("Kim", "Lee", "Max"), NAME_TRIOS)
    sweets = pick(rng, (1, 2, 3), TRIPLES)
    first_share = sweets[0] * pick(rng, 5, range(2, 10))
    mix = pick(rng, (5, 2), PAIRS)
    flour = mix[0] * pick(rng, 70, (20, 30, 40, 50, 60, 70, 80))

    return [
        share_question(
            "share.total_from_share",
            "%s and %s share some money in the ratio %s. %s gets £%d. How "
            "much money is shared altogether?" % (
                people[0], people[1], notation(ratio), people[0], money),
            ratio, ("shares", [0], money), "total", people, unit="£"),
        share_question(
            "share.total_from_share",
            "%s and %s share some cards in the ratio %s. %s gets %d cards. "
            "How many cards are there altogether?" % (
                cards[0], cards[1], notation(card_ratio), cards[1], held),
            card_ratio, ("shares", [1], held), "total", cards),
        share_question(
            "share.total_from_share",
            "%s, %s and %s share some sweets in the ratio %s. %s gets %d "
            "sweets. How many sweets are there altogether?" % (
                trio + (notation(sweets), trio[0], first_share)),
            sweets, ("shares", [0], first_share), "total", trio),
        share_question(
            "share.total_from_share",
            "A cake mix uses flour and sugar in the ratio %s. It uses %d g "
            "of flour. What is the total mass of flour and sugar?" % (
                notation(mix), flour),
            mix, ("shares", [0], flour), "total", ("flour", "sugar"),
            unit="g"),
    ]


def difference(rng):
    people = pick(rng, ("Cara", "Dev"), NAME_PAIRS)
    ratio = pick(rng, (2, 5), [p for p in PAIRS if p[0] < p[1]])
    u1 = pick(rng, 6, range(2, 10))
    u2 = pick(rng, 8, range(2, 10), (u1,))
    bag = pick(rng, (7, 3), [p for p in PAIRS if p[0] > p[1]])
    more = (bag[0] - bag[1]) * pick(rng, 5, range(2, 10))
    trio = pick(rng, ("Nia", "Omar", "Pip"), NAME_TRIOS)
    three = pick(rng, (2, 3, 7), [t for t in TRIPLES if t[0] < t[1] < t[2]])
    gap = (three[2] - three[0]) * pick(rng, 5, range(2, 10))

    def cara_dev(unit, figure=None):
        extra = (ratio[1] - ratio[0]) * unit
        return share_question(
            "share.difference",
            "%s and %s share sweets in the ratio %s. %s gets %d more "
            "sweets than %s. How many does each get?" % (
                people[0], people[1], notation(ratio), people[1], extra,
                people[0]),
            ratio, ("difference", [0, 1], extra), "all", people,
            figure=figure)

    return [
        cara_dev(u1, illustration(
            piles(pile_groups(people, ratio), arrangement="rows",
                  difference=(0, 1, (ratio[1] - ratio[0]) * u1)),
            role="supporting",
        )),
        cara_dev(u2),
        share_question(
            "share.difference",
            "A bag holds red and blue counters in the ratio %s. There are "
            "%d more red counters than blue. How many counters are there "
            "altogether?" % (notation(bag), more),
            bag, ("difference", [1, 0], more), "total", ("red", "blue")),
        share_question(
            "share.difference",
            "%s, %s and %s share some money in the ratio %s. %s gets £%d "
            "more than %s. How much does each get?" % (
                trio + (notation(three), trio[2], gap, trio[0])),
            three, ("difference", [0, 2], gap), "all", trio, unit="£"),
    ]


def combined(rng):
    trio = pick(rng, ("Kim", "Lee", "Max"), NAME_TRIOS)
    ratio = pick(rng, (2, 3, 4), TRIPLES)
    u1 = pick(rng, 8, range(2, 10))
    u2 = pick(rng, 9, range(2, 10), (u1,))
    numbers = pick(rng, (3, 5, 2), TRIPLES, (ratio,))
    first_two = (numbers[0] + numbers[1]) * pick(rng, 6, range(2, 10))
    pens = pick(rng, (4, 1, 3), TRIPLES, (ratio, numbers))
    outer = (pens[0] + pens[2]) * pick(rng, 5, range(2, 10))

    return [
        share_question(
            "share.combined",
            "%s, %s and %s share sweets in the ratio %s. %s and %s get %d "
            "sweets altogether. How many does %s get?" % (
                trio + (notation(ratio), trio[0], trio[1],
                        (ratio[0] + ratio[1]) * u1, trio[2])),
            ratio, ("shares", [0, 1], (ratio[0] + ratio[1]) * u1), [2],
            trio),
        share_question(
            "share.combined",
            "%s, %s and %s share sweets in the ratio %s. %s and %s get %d "
            "sweets altogether. How many does %s get?" % (
                trio + (notation(ratio), trio[1], trio[2],
                        (ratio[1] + ratio[2]) * u2, trio[0])),
            ratio, ("shares", [1, 2], (ratio[1] + ratio[2]) * u2), [0],
            trio),
        share_question(
            "share.combined",
            "Three numbers are in the ratio %s. The first two add up to "
            "%d. What do all three add up to?" % (
                notation(numbers), first_two),
            numbers, ("shares", [0, 1], first_two), "total"),
        share_question(
            "share.combined",
            "A box holds red, blue and green pens in the ratio %s. There "
            "are %d red and green pens altogether. How many blue pens are "
            "there?" % (notation(pens), outer),
            pens, ("shares", [0, 2], outer), [1],
            ("red pens", "blue pens", "green pens")),
    ]


def fractional(rng):
    halves = (2, 4, 5, 10)
    pennies = (2, 4, 5, 10, 20, 25)

    first, ten = awkward(rng, ((3, 1), 10), PAIRS, 5, 30, sum, halves)
    second, money = awkward(rng, ((3, 5), 14), PAIRS, 5, 40, sum, pennies)
    third, flour = awkward(rng, ((2, 3, 1), 9), TRIPLES, 5, 30, sum, halves)
    people = pick(rng, ("Cara", "Dev"), NAME_PAIRS)
    fourth, litres = awkward(rng, ((2, 5), 7), PAIRS, 3, 20,
                             lambda p: p[1], halves)

    return [
        share_question(
            "share.fractional_pile",
            "Share %d in the ratio %s." % (ten, notation(first)),
            first, ("total", ten), "all"),
        share_question(
            "share.fractional_pile",
            "Share £%d in the ratio %s." % (money, notation(second)),
            second, ("total", money), "all", unit="£"),
        share_question(
            "share.fractional_pile",
            "Share %d kg of flour in the ratio %s." % (flour, notation(third)),
            third, ("total", flour), "all", unit="kg"),
        share_question(
            "share.fractional_pile",
            "%s and %s share some juice in the ratio %s. %s gets %d litres. "
            "How much does %s get?" % (
                people[0], people[1], notation(fourth), people[1], litres,
                people[0]),
            fourth, ("shares", [1], litres), [0], people, unit="litres"),
    ]


def naming_k(rng):
    first = pick(rng, (3, 4), PAIRS)
    total = sum(first) * pick(rng, 9, range(3, 13))
    second = pick(rng, (2, 5), [p for p in PAIRS if p[0] < p[1]])
    gap = (second[1] - second[0]) * pick(rng, 7, range(3, 13))
    third = pick(rng, (1, 2, 4), TRIPLES)
    whole = sum(third) * pick(rng, 12, range(3, 13))

    return [
        pile_k_question(
            "share.pile_k",
            "x : y = %s. Call the size of one pile k. Write x and y in "
            "terms of k." % notation(first),
            ("x", "y"), first),
        pile_k_question(
            "share.pile_k",
            "x : y = %s and x + y = %d. Use k to find x and y." % (
                notation(first), total),
            ("x", "y"), first, ("total", total)),
        pile_k_question(
            "share.pile_k",
            "x : y = %s and y − x = %d. Use k to find x and y." % (
                notation(second), gap),
            ("x", "y"), second, ("difference", gap)),
        pile_k_question(
            "share.pile_k",
            "a : b : c = %s and a + b + c = %d. Use k to find a, b and c."
            % (notation(third), whole),
            ("a", "b", "c"), third, ("total", whole)),
    ]


def mixed(rng):
    first = pick(rng, (5, 3), PAIRS)
    total = sum(first) * pick(rng, 9, range(3, 13))
    club = pick(rng, (3, 5), [p for p in PAIRS if p[0] < p[1]])
    more = (club[1] - club[0]) * pick(rng, 6, range(2, 10))
    tea = pick(rng, (4, 1), [p for p in PAIRS if p[0] > p[1]])
    milk = tea[1] * pick(rng, 50, (20, 25, 30, 40, 50, 60))
    error = pick(rng, (3, 4), PAIRS)
    error_total = sum(error) * pick(rng, 4, range(2, 10))

    return [
        share_question(
            "share.total",
            "Share %d in the ratio %s." % (total, notation(first)),
            first, ("total", total), "all"),
        share_question(
            "share.difference",
            "The ratio of boys to girls in a club is %s. There are %d more "
            "girls than boys. How many members does the club have?" % (
                notation(club), more),
            club, ("difference", [0, 1], more), "total", ("boys", "girls")),
        share_question(
            "share.other_share",
            "Tea and milk are mixed in the ratio %s. %d ml of milk is "
            "used. How much tea is used?" % (notation(tea), milk),
            tea, ("shares", [1], milk), [0], ("tea", "milk"), unit="ml"),
        share_error("share.error", error, error_total,
                    pick(rng, "Sam", ("Sam", "Zara", "Tom", "Leila"))),
    ]


# ---- Public teaching stages -----------------------------------------

BUILDERS = (
    drawn,
    sharing,
    three_way,
    other_share,
    from_share,
    difference,
    combined,
    fractional,
    naming_k,
    mixed,
)


signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "ratio.sharing", BUILDERS, ratio_plan.STAGES, seed,
        ratio_plan.expected_form, first_stage=FIRST_STAGE, attempts=50)
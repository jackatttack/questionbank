"""Ratio stages 53-60: combining and changing ratios.

Role: clean · Part of: questionbank/ratio · Pure

Combining makes a shared quantity the same size in both ratios, first
when it already matches and then by scaling. Changing ratios keeps the
equal-piles idea: every quantity is a number of piles of size k, a
change adds or removes some amount, and the new ratio pins down k.

Foundation work ends with single changes (stage 55). The Higher stages
solve for k, use a quantity or total that stays the same, follow
transfers, several changes and mixtures.

Every change case is generated forwards from a pile size k, so its
numbers always fit together. Set A is authored; other seeds keep each
question's shape with fresh numbers.
"""

import re
from math import gcd
from random import Random
import hashlib
import json

from . import ladder_kit
from . import ratio_model, ratio_plan
from .ratio_questions import (
    COLOURS, notation, working, linked, change, illustration, question,
)
from .ratio_simplifying import simplest, listing


# ---- Settings (editable) ---------------------------------------------

FIRST_STAGE = ratio_plan.stage_number(ratio_plan.CHANGING[0])
NAMES = ("Tom", "Jo", "Sam", "Kim", "Mo", "Priya")
LIMIT = 12          # largest part allowed in a simplified new ratio


# ---- Variation helpers ----------------------------------------------

def coprime(rng, low=1, high=7, unequal=True):
    while True:
        a, b = rng.randint(low, high), rng.randint(low, high)
        if gcd(a, b) == 1 and (a != b or not unequal):
            return a, b


def case(rng, reference, make, equation=False, k_range=(2, 10)):
    """A base ratio, pile size k, changes and the simplified result."""
    if rng is None:
        base, k, changes = reference
    else:
        for _ in range(500):
            base = coprime(rng)
            k = rng.randint(*k_range)
            changes = make(rng, base, k)
            after = [b * k + d for b, d in zip(base, changes)]
            if any(value <= 0 for value in after):
                continue
            target = simplest(after)
            if max(target) > LIMIT or target == simplest(base):
                continue
            if equation and target[1] * base[0] == target[0] * base[1]:
                continue
            break
        else:
            raise ValueError("Could not find a change case")

    after = [b * k + d for b, d in zip(base, changes)]
    if any(value <= 0 for value in after):
        raise ValueError("A change cannot leave a quantity empty")
    return list(base), k, list(changes), simplest(after)


# ---- Question families ----------------------------------------------

def combine(code, prompt, left, right, names, ask="all", figure=False):
    model = ratio_model.combine(left, right)
    combined = model["combined"]
    shared = names[1]

    if ask == "all":
        answer = simplest(combined)
        result = notation(answer)
    else:
        answer = simplest([combined[0], combined[2]])
        result = notation(answer)

    steps = [
        "%s is %d part%s in the first ratio and %d in the second." % (
            shared, left[1], "" if left[1] == 1 else "s", right[0]),
    ]
    if left[1] == right[0]:
        steps.append("The shared part already matches.")
    else:
        steps.append("Make %s %d in both: %s = %s and %s = %s." % (
            shared, model["common"], notation(left),
            notation(model["aligned_left"]), notation(right),
            notation(model["aligned_right"])))
    steps.append("%s = %s." % (" : ".join(names), notation(combined)))
    if ask != "all":
        steps.append("%s : %s = %s." % (names[0], names[2], result))

    return question(
        code, prompt, result,
        {"task": "combine", "left": list(left), "right": list(right),
         "ask": ask},
        working(*steps),
        figure=illustration(linked(left, right, names), role="supporting")
        if figure else None,
    )


def changed(code, prompt, base, k, changes, ask, names, figure=None):
    """Quantities base × k change by `changes`; answer what is asked."""
    before = [b * k for b in base]
    after = [b + d for b, d in zip(before, changes)]
    target = simplest(after)

    if ask == "new_ratio":
        result = notation(target)
    elif ask in ("first", "second"):
        result = str(before[0 if ask == "first" else 1])
    elif ask == "total":
        result = str(sum(before))
    elif ask == "both":
        result = ", ".join("%s = %d" % (n, v) for n, v in zip(names, before))
    elif ask == "moved":
        result = str(max(abs(d) for d in changes))
    else:
        raise ValueError("Unknown question about a change")

    if ask == "new_ratio":
        steps = [
            "There are %s piles of %d: %s." % (
                " + ".join(str(b) for b in base), k, notation(before)),
            "After the change: %s." % notation(after),
            "%s = %s." % (notation(after), notation(target)),
        ]
    else:
        terms = ["%s = %s" % (n, "k" if b == 1 else "%dk" % b)
                 for n, b in zip(names, base)]
        changed_terms = [
            ("%s %s %d" % (t.split(" = ")[1], "+" if d > 0 else "−", abs(d))
             if d else t.split(" = ")[1])
            for t, d in zip(terms, changes)
        ]
        steps = [
            "Let one pile be k: %s." % ", ".join(terms),
            "After the change: (%s) : (%s) = %s." % (
                changed_terms[0], changed_terms[1], notation(target)),
            "%d(%s) = %d(%s), so k = %d." % (
                target[1], changed_terms[0], target[0], changed_terms[1], k),
            "At first: %s." % ", ".join(
                "%s = %d" % (n, v) for n, v in zip(names, before)),
        ]

    return question(
        code, prompt, result,
        {"task": "change", "base": base, "k": k, "changes": changes,
         "target": target, "ask": ask},
        working(*steps),
        figure=figure,
    )


def successive(code, prompt, base, k, first, second):
    before = [b * k for b in base]
    middle = [b + d for b, d in zip(before, first)]
    final = [m + d for m, d in zip(middle, second)]
    if min(final) <= 0:
        raise ValueError("A change cannot leave a quantity empty")

    return question(
        code, prompt, notation(simplest(final)),
        {"task": "successive", "base": base, "k": k, "first": first,
         "middle": simplest(middle), "second": second},
        working(
            "Use the first change to find the pile size: k = %d." % k,
            "At first: %s. After the first change: %s." % (
                notation(before), notation(middle)),
            "After the second change: %s = %s." % (
                notation(final), notation(simplest(final))),
        ),
    )


def mixture(code, prompt, first, first_volume, second, second_volume):
    blue = (first_volume * first[0] // sum(first)
            + second_volume * second[0] // sum(second))
    white = first_volume + second_volume - blue

    return question(
        code, prompt, notation(simplest([blue, white])),
        {"task": "mixture", "first": list(first), "first_volume":
         first_volume, "second": list(second),
         "second_volume": second_volume},
        working(
            "Paint A: %d litres in %s gives %d blue and %d white." % (
                first_volume, notation(first),
                first_volume * first[0] // sum(first),
                first_volume * first[1] // sum(first)),
            "Paint B: %d litres in %s gives %d blue and %d white." % (
                second_volume, notation(second),
                second_volume * second[0] // sum(second),
                second_volume * second[1] // sum(second)),
            "Altogether %d blue and %d white: %s." % (
                blue, white, notation(simplest([blue, white]))),
        ),
    )


def combine_error(code, left, right, name):
    wrong = [left[0], left[1], right[1]]
    model = ratio_model.combine(left, right)
    right_answer = simplest(model["combined"])

    return question(
        code,
        "A : B = %s and B : C = %s. %s writes A : B : C = %s. Explain the "
        "mistake and find the correct ratio." % (
            notation(left), notation(right), name, notation(wrong)),
        "B is %d parts in one ratio and %d in the other, so they cannot be "
        "joined directly. A : B : C = %s." % (
            left[1], right[0], notation(right_answer)),
        {"task": "combine_error", "left": list(left), "right": list(right),
         "wrong": wrong},
        working(
            "%s has joined the ratios without matching B." % name,
            "Make B %d in both: %s and %s." % (
                model["common"], notation(model["aligned_left"]),
                notation(model["aligned_right"])),
            "A : B : C = %s." % notation(right_answer),
        ),
    )


# ---- Change patterns ------------------------------------------------

def add_to(index, low=1, high=12):
    def make(rng, base, k):
        changes = [0, 0]
        changes[index] = rng.randint(low, high)
        return changes
    return make


def remove_from(index, low=1, high=8):
    def make(rng, base, k):
        changes = [0, 0]
        changes[index] = -rng.randint(low, min(high, base[index] * k - 1))
        return changes
    return make


def transfer(low=1, high=12):
    def make(rng, base, k):
        amount = rng.randint(low, high)
        return [-amount, amount] if rng.random() < 0.5 else [amount, -amount]
    return make


def both_up(low=2, high=12):
    def make(rng, base, k):
        amount = rng.randint(low, high)
        return [amount, amount]
    return make


# ---- Stages ---------------------------------------------------------

def shared_match(rng):
    if rng is None:
        first = ((2, 3), (3, 5))
        pets = ((4, 5), (5, 2))
        beads = ((3, 7), (7, 4))
        powers = (4, 5)
    else:
        def matched():
            a, b = coprime(rng, 1, 9)
            c = rng.choice([n for n in range(1, 10) if gcd(b, n) == 1
                            and n != b])
            return (a, b), (b, c)
        first, pets, beads = matched(), matched(), matched()
        powers = (rng.randint(2, 6), rng.randint(2, 6))

    return [
        combine("change.combine_equal",
                "A : B = %s and B : C = %s. Find A : B : C." % (
                    notation(first[0]), notation(first[1])),
                first[0], first[1], ("A", "B", "C"), figure=True),
        combine("change.combine_equal",
                "The ratio of cats to dogs at a shelter is %s. The ratio of "
                "dogs to rabbits is %s. Find the ratio of cats to rabbits in "
                "its simplest form." % (
                    notation(pets[0]), notation(pets[1])),
                pets[0], pets[1], ("cats", "dogs", "rabbits"), ask="ends"),
        combine("change.combine_equal",
                "In a bag, red : blue = %s and blue : green = %s. Find red : "
                "blue : green." % (notation(beads[0]), notation(beads[1])),
                beads[0], beads[1], ("red", "blue", "green")),
        combine("change.combine_equal",
                "b = %da and c = %db. Find the ratio a : c." % powers,
                (1, powers[0]), (1, powers[1]), ("a", "b", "c"), ask="ends"),
    ]


def shared_scale(rng):
    if rng is None:
        first = ((2, 3), (4, 5))
        paint = ((3, 4), (6, 5))
        school = ((5, 6), (9, 1))
    else:
        def scaled():
            while True:
                a, b = coprime(rng, 1, 7)
                c, d = coprime(rng, 1, 7)
                if b != c:
                    return (a, b), (c, d)
        first, paint, school = scaled(), scaled(), scaled()

    return [
        combine("change.combine_scale",
                "A : B = %s and B : C = %s. Find A : B : C." % (
                    notation(first[0]), notation(first[1])),
                first[0], first[1], ("A", "B", "C"), figure=True),
        combine("change.combine_scale",
                "A : B = %s and B : C = %s. Find A : C." % (
                    notation(first[0]), notation(first[1])),
                first[0], first[1], ("A", "B", "C"), ask="ends"),
        combine("change.combine_scale",
                "In a tin of buttons, red : blue = %s and blue : green = %s. "
                "Find red : blue : green." % (
                    notation(paint[0]), notation(paint[1])),
                paint[0], paint[1], ("red", "blue", "green")),
        combine("change.combine_scale",
                "In a school, boys : girls = %s and girls : teachers = %s. "
                "Find the ratio of boys to teachers." % (
                    notation(school[0]), notation(school[1])),
                school[0], school[1], ("boys", "girls", "teachers"),
                ask="ends"),
    ]


def single_changes(rng):
    box = case(rng, ((3, 1), 5, (0, 5)), add_to(1))
    other = list(box[2][::-1])
    swap_after = [b * box[1] + d for b, d in zip(box[0], other)]
    class_case = case(rng, ((2, 3), 6, (-3, 0)), remove_from(0))
    sweets = case(rng, ((2, 3), 6, (0, -6)), remove_from(1))

    base, k, changes, _ = box
    figure = None
    if changes[1] % k == 0 and sum(base) + changes[1] // k <= 10:
        before_cells = ["green"] * base[0] + ["orange"] * base[1]
        after_cells = before_cells + ["orange"] * (changes[1] // k)
        figure = illustration(change(
            [("Before", before_cells), ("After", after_cells)],
            above=sum(base) * k,
            mark=(1, len(before_cells), len(after_cells),
                  "+%d" % changes[1]),
        ), role="supporting")

    def class_prompt(c):
        b, kk, ch, _ = c
        return ("A class of %d pupils has boys and girls in the ratio %s. "
                "%d boys leave. What is the new ratio of boys to girls?" % (
                    sum(b) * kk, notation(b), -ch[0]))

    def sweet_prompt(c):
        b, kk, ch, _ = c
        return ("A bag holds %d red and blue sweets in the ratio %s. %d "
                "blue sweets are eaten. What is the new ratio of red to "
                "blue?" % (sum(b) * kk, notation(b), -ch[1]))

    return [
        changed("change.add_known",
                "A box holds %d counters, green to orange in the ratio %s. "
                "%d orange counters are added. Write the new ratio in its "
                "simplest form." % (sum(base) * k, notation(base),
                                    changes[1]),
                base, k, changes, "new_ratio", ("green", "orange"),
                figure=figure),
        changed("change.add_known",
                "The same box holds %d counters, green to orange in the "
                "ratio %s. This time %d green counters are added instead. "
                "Write the new ratio in its simplest form." % (
                    sum(base) * k, notation(base), other[0]),
                base, k, other, "new_ratio", ("green", "orange"))
        if other[0] > 0 and simplest(swap_after) != simplest(base)
        else _raise(),
        changed("change.add_known", class_prompt(class_case),
                *class_case[:3], "new_ratio", ("boys", "girls")),
        changed("change.add_known", sweet_prompt(sweets),
                *sweets[:3], "new_ratio", ("red", "blue")),
    ]


def _raise():
    raise ValueError("Regenerate this stage")


def equations(rng):
    club = case(rng, ((3, 2), 4, (0, 4)), add_to(1), equation=True)
    leave = [-club[2][1], 0]
    leave_after = [b * club[1] + d for b, d in zip(club[0], leave)]
    if min(leave_after) <= 0 or simplest(leave_after) == simplest(club[0]):
        raise ValueError("Regenerate this stage")
    jar = case(rng, ((5, 3), 6, (6, 0)), add_to(0), equation=True)
    xy = case(rng, ((4, 7), 20, (10, 10)), both_up(), equation=True,
              k_range=(2, 25))

    base, k, changes, target = club
    return [
        changed("change.original_from_change",
                "A club has boys and girls in the ratio %s. When %d more "
                "girls join, the ratio becomes %s. How many boys are in the "
                "club?" % (notation(base), changes[1], notation(target)),
                base, k, changes, "first", ("boys", "girls")),
        changed("change.original_from_change",
                "The same club has boys and girls in the ratio %s. If %d "
                "boys left instead, the ratio would be %s. How many girls "
                "are in the club?" % (notation(base), -leave[0],
                                      notation(simplest(leave_after))),
                base, k, leave, "second", ("boys", "girls")),
        changed("change.original_from_change",
                "A jar holds red and blue beads in the ratio %s. After %d "
                "more red beads are added, the ratio is %s. How many beads "
                "were in the jar to begin with?" % (
                    notation(jar[0]), jar[2][0], notation(jar[3])),
                *jar[:3], "total", ("red", "blue")),
        changed("change.original_from_change",
                "x : y = %s. When %d is added to each, the ratio becomes %s. "
                "Find x and y." % (notation(xy[0]), xy[2][0],
                                   notation(xy[3])),
                *xy[:3], "both", ("x", "y")),
    ]


CLUB = re.compile(
    r"The same club has boys and girls in the ratio (\d+ : \d+)\. If (\d+) "
    r"boys left instead, the ratio would be (\d+ : \d+)\. ")


def club_alone(row):
    """The second question of equations(), for a page without the first."""
    prompt, found = CLUB.subn(
        r"A club has boys and girls in the ratio \1. After \2 boys leave, the "
        r"ratio is \3. ", row["prompt"][0])
    if found != 1:
        raise ValueError("Expected the club question")
    return dict(row, prompt=[prompt] + row["prompt"][1:],
                expression=row["expression"].replace(
                    row["prompt"][0], prompt))


def invariants(rng):
    removed = case(rng, ((2, 5), 5, (0, -10)), remove_from(1, 2, 20))
    added = case(rng, ((2, 5), 5, (0, 15)), add_to(1, 2, 20))
    money = case(rng, ((3, 5), 10, (-10, 10)), transfer())
    swap = case(rng, ((5, 4), 4, (4, -4)), transfer())

    def kept(c, verb):
        b, k, ch, t = c
        return ("A box holds red and blue pens in the ratio %s. There are "
                "%d red pens. Some blue pens are %s, and the ratio becomes "
                "%s. How many blue pens were %s?" % (
                    notation(b), b[0] * k, verb, notation(t), verb))

    def handed(c, names):
        b, k, ch, t = c
        giver, taker = (names if ch[0] < 0 else names[::-1])
        return ("%s and %s have £%d between them in the ratio %s. %s gives "
                "%s some money, and the ratio becomes %s. How much money "
                "does %s give?" % (names[0], names[1], sum(b) * k,
                                   notation(b), giver, taker, notation(t),
                                   giver))

    return [
        changed("change.invariant_part", kept(removed, "removed"),
                *removed[:3], "moved", ("red", "blue")),
        changed("change.invariant_part", kept(added, "added"),
                *added[:3], "moved", ("red", "blue")),
        changed("change.invariant_total", handed(money, ("Amir", "Beth")),
                *money[:3], "moved", ("Amir", "Beth")),
        changed("change.invariant_total", handed(swap, ("Cara", "Dev")),
                *swap[:3], "moved", ("Cara", "Dev")),
    ]


def transfers(rng):
    gives = case(rng, ((5, 3), 12, (-12, 12)), transfer(), equation=True)
    back = [-d for d in gives[2]]
    back_after = [b * gives[1] + d for b, d in zip(gives[0], back)]
    if min(back_after) <= 0 or simplest(back_after) == simplest(gives[0]):
        raise ValueError("Regenerate this stage")
    classes = case(rng, ((4, 3), 5, (-6, 6)), transfer(), equation=True)
    jars = case(rng, ((7, 2), 4, (-4, 4)), transfer(), equation=True)

    def money_prompt(base, changes, target, ask_name):
        giver, taker = ("Ann", "Bob") if changes[0] < 0 else ("Bob", "Ann")
        return ("Ann and Bob share money in the ratio %s. %s gives %s £%d, "
                "and the ratio becomes %s. How much did %s have at first?"
                % (notation(base), giver, taker, abs(changes[0]),
                   notation(target), ask_name))

    def moved(base, changes, target, things, groups, ask):
        source, sink = groups if changes[0] < 0 else groups[::-1]
        return ("%s %s and %s are in the ratio %s. %d %s move from %s to "
                "%s, and the ratio becomes %s. %s" % (
                    things[0], groups[0], groups[1], notation(base),
                    abs(changes[0]), things[1], source, sink,
                    notation(target), ask))

    return [
        changed("change.transfer_amount",
                money_prompt(gives[0], gives[2], gives[3], "Ann"),
                *gives[:3], "first", ("Ann", "Bob")),
        changed("change.transfer_amount",
                money_prompt(gives[0], back, simplest(back_after), "Bob"),
                gives[0], gives[1], back, "second", ("Ann", "Bob")),
        changed("change.transfer_amount",
                moved(classes[0], classes[2], classes[3],
                      ("The pupils in", "pupils"), ("class A", "class B"),
                      "How many pupils were in class A at first?"),
                *classes[:3], "first", ("class A", "class B")),
        changed("change.transfer_amount",
                moved(jars[0], jars[2], jars[3],
                      ("The sweets in", "sweets"), ("jar A", "jar B"),
                      "How many sweets are there altogether?"),
                *jars[:3], "total", ("jar A", "jar B")),
    ]


def several(rng):
    if rng is None:
        first = ((3, 4), 6, (6, 0), (0, -4))
        second = ((2, 5), 4, (0, -4), (4, 0))
        paints = (((1, 3), 4, (3, 5), 8), ((2, 3), 5, (1, 4), 5))
    else:
        def pick():
            for _ in range(500):
                base, k, ch, t = case(rng, None, add_to(rng.randint(0, 1)))
                follow = [0, 0]
                follow[rng.randint(0, 1)] = rng.choice((-1, 1)) * \
                    rng.randint(1, 8)
                middle = [b * k + d for b, d in zip(base, ch)]
                final = [m + d for m, d in zip(middle, follow)]
                if min(final) > 0 and max(simplest(final)) <= LIMIT:
                    return base, k, ch, follow
            raise ValueError("Could not find two changes")

        def paint():
            a, b = coprime(rng, 1, 5)
            c, d = coprime(rng, 1, 5)
            return ((a, b), (a + b) * rng.randint(1, 3),
                    (c, d), (c + d) * rng.randint(1, 3))

        first, second = pick(), pick()
        paints = (paint(), paint())

    def story(base, k, ch, follow):
        target = simplest([b * k + d for b, d in zip(base, ch)])
        names = ("boys", "girls")
        joined = "%d %s join" % (abs(ch[0] or ch[1]),
                                 names[0] if ch[0] else names[1])
        if (ch[0] or ch[1]) < 0:
            joined = "%d %s leave" % (abs(ch[0] or ch[1]),
                                      names[0] if ch[0] else names[1])
        then = "%d %s %s" % (abs(follow[0] or follow[1]),
                             names[0] if follow[0] else names[1],
                             "join" if (follow[0] or follow[1]) > 0
                             else "leave")
        return ("A club has boys and girls in the ratio %s. %s, and the "
                "ratio becomes %s. Then %s. What is the ratio of boys to "
                "girls now?" % (notation(base), joined.capitalize(),
                                notation(target), then))

    def paint_story(p):
        (a, va, b, vb) = p
        return ("Paint A mixes blue and white in the ratio %s. Paint B mixes "
                "them in the ratio %s. %d litres of A are mixed with %d "
                "litres of B. What is the ratio of blue to white in the "
                "mixture?" % (notation(a), notation(b), va, vb))

    return [
        successive("change.successive", story(*first), *first),
        successive("change.successive", story(*second), *second),
        mixture("change.mixtures", paint_story(paints[0]), *paints[0]),
        mixture("change.mixtures", paint_story(paints[1]), *paints[1]),
    ]


def mixed(rng):
    if rng is None:
        joined = ((3, 4), (6, 7))
        error = ((2, 3), (4, 5))
    else:
        def scaled():
            while True:
                a, b = coprime(rng, 1, 7)
                c, d = coprime(rng, 1, 7)
                if b != c:
                    return (a, b), (c, d)
        joined, error = scaled(), scaled()

    top_up = case(rng, ((4, 1), 6, (0, 6)), add_to(1))
    solve = case(rng, ((2, 1), 10, (0, 5)), add_to(1), equation=True)
    name = NAMES[0] if rng is None else rng.choice(NAMES)

    return [
        combine("change.combine_scale",
                "A : B = %s and B : C = %s. Find A : B : C." % (
                    notation(joined[0]), notation(joined[1])),
                joined[0], joined[1], ("A", "B", "C")),
        changed("change.add_known",
                "A tray holds %d cakes, chocolate to lemon in the ratio %s. "
                "%d more lemon cakes are added. Write the new ratio in its "
                "simplest form." % (sum(top_up[0]) * top_up[1],
                                    notation(top_up[0]), top_up[2][1]),
                *top_up[:3], "new_ratio", ("chocolate", "lemon")),
        changed("change.original_from_change",
                "A garden has roses and tulips in the ratio %s. After %d "
                "more tulips are planted, the ratio is %s. How many roses "
                "are there?" % (notation(solve[0]), solve[2][1],
                                notation(solve[3])),
                *solve[:3], "first", ("roses", "tulips")),
        combine_error("change.error", error[0], error[1], name),
    ]


# ---- Public teaching stages -----------------------------------------

BUILDERS = (
    shared_match,
    shared_scale,
    single_changes,
    equations,
    invariants,
    transfers,
    several,
    mixed,
)


signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "ratio.changing", BUILDERS, ratio_plan.STAGES, seed,
        ratio_plan.expected_form, attempts=80,
        stage_numbers=[ratio_plan.stage_number(row)
                       for row in ratio_plan.CHANGING])
"""Fractions Q1-12: interpreting parts and reconstructing a whole.

Role: clean · Part of: questionbank/fractions · Pure

Three reusable stages introduce equal subdivisions, visual equivalence,
unequal pieces and reverse reasoning. Seed zero is the reference set.
"""

from fractions import Fraction
from random import Random

from .fraction_model import representation, reduced
from .fraction_questions import (
    question, notation, working, partition, unequal_bar,
    illustration, read_partition, shade_partition,
)
from . import fraction_plan


# ---- Variation ------------------------------------------------------

def choose(rng, reference, alternatives):
    if rng is None:
        return reference
    return rng.choice(alternatives)


def scattered(rng, parts, count):
    """Separate shading where possible without changing the quantity."""
    if rng is None:
        order = list(range(0, parts, 2)) + list(range(1, parts, 2))
        return sorted(order[:count])

    for _ in range(100):
        indices = sorted(rng.sample(range(parts), count))
        if indices[-1] - indices[0] + 1 > count:
            return indices

    raise ValueError("Could not distribute shaded parts")


def proper_pair(rng, reference, denominators, minimum=1):
    if rng is None:
        return reference

    parts = rng.choice(denominators)
    count = rng.randint(minimum, parts - 1)
    return count, parts


# ---- Stage 1 --------------------------------------------------------

def reading(rng):
    count, parts = proper_pair(rng, (3, 8), (6, 8, 10, 12))
    first = partition("grid", parts, range(count), rows=2)

    shade, cells = proper_pair(rng, (5, 12), (6, 8, 10, 12, 15, 18))
    rows = 3 if cells % 3 == 0 else 2
    second = partition("grid", cells, rows=rows)

    bars, length = proper_pair(rng, (3, 5), (4, 5, 6, 7, 8, 9))
    third = partition("bar", length, range(bars))

    sectors, total = proper_pair(rng, (2, 3), (3, 4, 5, 6, 8))
    fourth = partition("circle", total, range(sectors))

    return [
        read_partition("meaning.shaded", first),
        shade_partition(second, shade),
        read_partition("meaning.bar", third),
        read_partition("meaning.circle", fourth),
    ]


# ---- Stage 2 --------------------------------------------------------

def equivalent_match(rng):
    numerator, denominator = choose(
        rng, (2, 3),
        ((1, 2), (1, 3), (2, 3), (1, 4), (3, 4),
         (2, 5), (3, 5), (4, 5)),
    )
    scale = choose(rng, 2, (2, 3))
    parts = denominator * scale
    correct = numerator * scale

    choices = [correct - 1, correct, correct + 1]

    if rng is not None:
        rng.shuffle(choices)

    index = choices.index(correct)
    letter = "ABC"[index]

    source = partition("bar", denominator, range(numerator))
    options = [
        partition("bar", parts, range(count))
        for count in choices
    ]

    drawing = {
        "shape": "match",
        "source": source,
        "options": options,
    }

    return question(
        "equiv.visual",
        "Which of A, B or C shows the same fraction as the first bar? "
        "Explain your choice.",
        letter + ". " + notation(numerator, denominator)
        + " = " + notation(correct, parts),
        {
            "task": "match",
            "correct_index": index,
            "original": representation(numerator, denominator),
            "equivalent": representation(correct, parts),
        },
        working(
            "Each original piece is split into %d equal pieces." % scale,
            "The number of shaded pieces must also be multiplied by %d."
            % scale,
            "%s shows %s." % (letter, notation(correct, parts)),
        ),
        figure=illustration(drawing),
    )


def different_representations(rng):
    count, parts = proper_pair(rng, (3, 7), (5, 6, 7, 8, 9, 10), 2)
    bar = partition("bar", parts, scattered(rng, parts, count))

    sectors, total = proper_pair(rng, (3, 8), (5, 6, 7, 8, 9, 10), 2)
    rotation = choose(rng, 30, (15, 25, 30, 40, 50, 65))
    circle = partition(
        "circle", total, scattered(rng, total, sectors),
        rotation=rotation,
    )

    shaded, cells = proper_pair(rng, (7, 12), (8, 10, 12, 14, 16), 2)
    grid = partition("grid", cells, scattered(rng, cells, shaded), rows=2)

    return [
        read_partition("meaning.bar", bar),
        read_partition("meaning.circle", circle),
        read_partition("meaning.shaded", grid, unshaded=True),
        equivalent_match(rng),
    ]


# ---- Stage 3 --------------------------------------------------------

def misleading(widths, selected):
    shape = unequal_bar(widths, selected)
    shown = len(selected)
    pieces = len(widths)
    shaded = sum(widths[index] for index in selected)
    total = sum(widths)
    actual = Fraction(shaded, total)
    claim = Fraction(shown, pieces)

    if actual == claim:
        raise ValueError("The incorrect claim must be false")

    # Supply an exact unit scale so students can justify their answer.
    shape["unit_marks"] = True

    return question(
        "meaning.unequal_parts",
        "A student says that %s of the bar is shaded. "
        "Use the equal unit marks to explain the mistake and give "
        "the correct fraction in its simplest form."
        % notation(shown, pieces),
        str(actual),
        {
            "task": "unequal",
            "claimed": representation(shown, pieces),
            "shaded_units": shaded,
            "total_units": total,
            "value": reduced(actual),
        },
        working(
            "The pieces have different widths.",
            "There are %d equal units altogether." % total,
            "%d of those units are shaded." % shaded,
            notation(shaded, total) + " = " + str(actual)
            if actual.denominator != total else str(actual),
        ),
        figure=illustration(shape),
    )


def misleading_example(rng, second=False):
    if rng is None:
        if second:
            return misleading([2, 1, 4, 2, 1], [0, 2])
        return misleading([1, 1, 2, 2, 2], [0, 1, 2])

    for _ in range(100):
        pieces = rng.randint(4, 6)
        widths = [rng.randint(1, 3) for _ in range(pieces)]

        if len(set(widths)) == 1:
            continue

        if second:
            count = rng.randint(2, pieces - 2)
            selected = scattered(rng, pieces, count)
        else:
            selected = list(range(rng.randint(1, pieces - 1)))

        shaded = sum(widths[i] for i in selected)

        if Fraction(shaded, sum(widths)) != Fraction(len(selected), pieces):
            return misleading(widths, selected)

    raise ValueError("Could not create an unequal partition")


def reconstruct(numerator, denominator, unit):
    shown = numerator * unit
    total = denominator * unit

    drawing = {
        "shape": "partial_bar",
        "visible_parts": numerator,
        "known_length": shown,
        "unit": "cm",
    }

    solution = {
        "shape": "completed_bar",
        "parts": denominator,
        "given_parts": numerator,
        "unit_length": unit,
        "total_length": total,
        "unit": "cm",
    }

    return question(
        "meaning.whole",
        "The strip shown is %s of a longer strip. "
        "How long is the complete strip?"
        % notation(numerator, denominator),
        "%d cm" % total,
        {
            "task": "whole",
            "given_fraction": representation(numerator, denominator),
            "given_length": shown,
            "unit_length": unit,
            "whole_length": total,
        },
        working(
            "One part measures %d cm." % unit,
            "The complete strip measures %d × %d = %d cm."
            % (denominator, unit, total),
        ) if numerator == 1 else working(
            "%d equal parts measure %d cm." % (numerator, shown),
            "One part measures %d ÷ %d = %d cm."
            % (shown, numerator, unit),
            "The complete strip measures %d × %d = %d cm."
            % (denominator, unit, total),
        ),
        figure=illustration(drawing),
        explanation_figure=solution,
    )


def equal_parts_and_whole(rng):
    denominator = choose(rng, 4, (3, 4, 5, 6, 7, 8))
    unit = choose(rng, 6, tuple(range(2, 13)))

    numerator, parts = choose(
        rng, (3, 5),
        ((2, 3), (2, 5), (3, 5), (3, 7),
         (4, 7), (5, 8), (5, 6), (4, 9)),
    )
    second_unit = choose(rng, 7, tuple(range(3, 14)))

    return [
        misleading_example(rng),
        reconstruct(1, denominator, unit),
        misleading_example(rng, second=True),
        reconstruct(numerator, parts, second_unit),
    ]


# ---- Public teaching stages -----------------------------------------

BUILDERS = (
    reading,
    different_representations,
    equal_parts_and_whole,
)


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    for index, builder in enumerate(BUILDERS):
        rng = None if seed == 0 else Random(
            "fractions.meaning.%d.%d" % (index, seed)
        )
        title = fraction_plan.STAGES[index][0]
        rows = builder(rng)

        actual = [item["form"] for item in rows]
        expected = [
            fraction_plan.expected_form(index + 1, position)
            for position in range(1, 5)
        ]

        if actual != expected:
            raise ValueError("Unexpected teaching sequence in " + title)

        yield title, rows
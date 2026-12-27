"""Finding k, and working back to x, said as moves.

Role: clean · Part of: questionbank/ratio · Pure

    steps(question)     the lines to print in the answers

The stored working says "1/x² = 4 ÷ 36 = 1/9, so x = 3." It is part of the
question's ID, so it stays. The teacher puts in the pair that is known and
moves the number over to leave k. Working back, x² moves up whole. The cards do
the same, so that is what is printed. Any other question gives its own lines.
"""
from fractions import Fraction

from .ratio_proportion import formula, power, show

POWERS = {1: "x", 2: "x²", 3: "x³", Fraction(1, 2): "√x"}
UP = "Move %s up. It multiplies the other side."


def of(size, number):
    """3² = 9, or √16 = 4. Nothing to say for x on its own."""
    if size == 1:
        return ""
    value = show(power(number, size))
    if size == Fraction(1, 2):
        return "√%s = %s, so " % (show(number), value)
    return "%s%s = %s, so " % (show(number), POWERS[size][1:], value)


def find_k(n, x, y):
    size = abs(n)
    part = power(x, size)
    given = "Put in x = %s and y = %s: %s" % (show(x), show(y), of(size, x))
    if n < 0:
        k = y * part
        lines = [given + "%s = k/%s." % (show(y), show(part)), UP % show(part),
                 "k = %s × %s = %s." % (show(y), show(part), show(k))]
    else:
        k = y / part
        lines = [given + "%s = k × %s." % (show(y), show(part)),
                 "Move %s over as a division: k = %s/%s = %s." % (
                     show(part), show(y), show(part), show(k))]
    if part == 1:                            # nothing to move
        lines = [given + "k = %s." % show(k)]
    return k, lines


def find_x(n, k, y, x):
    size = abs(n)
    term, made = POWERS[size], power(x, size)
    lines = ["Put in y = %s: %s." % (
        show(y), formula(k, n).replace("y", show(y), 1))]
    found = "" if size == 1 else ", so x = %s" % show(x)
    if n < 0:
        lines += [UP % term, "%s × %s = %s." % (term, show(y), show(k)),
                  "Move %s over as a division: %s = %s/%s = %s%s." % (
            show(y), term, show(k), show(y), show(made), found)]
        if y == 1:
            lines = [lines[0], "Move %s up: %s = %s%s." % (
                term, term, show(made), found)]
    elif k == 1:
        lines.append("%s = %s%s." % (term, show(made), found))
        if size == 1:
            lines.pop()
    else:
        lines.append("Move %s over as a division: %s = %s/%s = %s%s." % (
            show(k), term, show(y), show(k), show(made), found))
    return lines


def steps(question):
    stored = [step["value"] for step in question.get("teaching_steps", ())]
    model = question.get("ratio_model") or {}
    if model.get("task") != "equation":
        return stored
    n, (x, y) = Fraction(model["n"]), map(Fraction, model["given"])
    law, _, rule, last = stored
    k, lines = find_k(n, x, y)
    if "y" in model:
        asked = Fraction(model["y"])
        lines_after = find_x(n, k, asked, power(asked / k, 1 / n))
    else:
        lines_after = [last]
    return [law] + lines + [rule] + lines_after

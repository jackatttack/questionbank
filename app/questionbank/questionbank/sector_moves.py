"""Working back from an arc or a sector's area, said as moves.

Role: clean · Part of: questionbank/geometry · Pure

    steps(question)     the lines to print in the answers

The stored working finds the fraction of the circle first. It is part of the
question's ID, so it stays. The teacher works from x/360 of the circle and
makes moves, as the arc_backwards card does, so that is what is printed. A
question of any other kind gives its own stored lines.
"""
from fractions import Fraction
from math import isqrt
import re

ANGLE = re.compile(r"radius of (\d+) cm and an (arc|area) of (\d*)π cm")
RADIUS = re.compile(r"angle of (\d+)° and an (arc|area) of (\d*)π cm")


def pi(number):
    return "π" if number == 1 else "%dπ" % number


def find_angle(radius, whole, part):
    full = 2 * radius if whole == "arc" else radius ** 2
    lines = (["Circumference = 2 × %d × π = %s cm" % (radius, pi(full))]
             if whole == "arc" else
             ["Area of the circle = %d² × π = %s cm²" % (radius, pi(full))])
    angle = Fraction(360 * part, full)
    return lines + [
        "x/360 × %s = %s" % (pi(full), pi(part)),
        "Cancel π. Move 360 up: %dx = %d × 360" % (full, part),
        "Move %d over as a division: x = %d ÷ %d = %d" % (
            full, part * 360, full, angle)]


def find_radius(angle, whole, part):
    share = Fraction(angle, 360)
    top, bottom = share.numerator, share.denominator
    wanted = "2πr" if whole == "arc" else "πr²"
    lines = ["%d/360 × %s = %s, and %d/360 = %d/%d" % (
        angle, wanted, pi(part), angle, top, bottom)]
    number, letter = (2 * top, "r") if whole == "arc" else (top, "r²")
    left = "%s%s" % (number if number > 1 else "", letter)
    lines.append("Cancel π. Move %d up: %s = %d × %d = %d" % (
        bottom, left, part, bottom, part * bottom))
    value = part * bottom // number
    if number > 1:
        lines.append("Move %d over as a division: %s = %d ÷ %d = %d" % (
            number, letter, part * bottom, number, value))
    if whole == "area":
        lines.append("Take the square root: r = %d" % isqrt(value))
    return lines


def steps(question):
    text = " ".join(map(str, question.get("prompt", ())))
    for kind, pattern, work in (("find_angle", ANGLE, find_angle),
                                ("find_radius", RADIUS, find_radius)):
        found = pattern.search(text)
        if found and question.get("form", "").endswith("circle_area." + kind):
            given, whole, part = found.groups()
            return work(int(given), whole, int(part or 1))
    return list(question.get("steps", ()))

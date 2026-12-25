"""Two right-angled triangles that share a side.

Role: model, clean · Part of: questionbank/trigonometry · Pure

A is above the line BDC and AD is perpendicular to it, so ABD and ACD both
have a right angle at D. A length is named by its ends and an angle by three
letters. The exact lengths live here, and a question states only a few.
"""

import math
import re

from . import geometry_composite as shapes
from .geometry_figure import figure, segment


# ---- Settings (editable) ---------------------------------------------

LETTERS = ("ABCD", "PQRS", "EFGH", "JKLM", "TUVW", "XYZW")
TURNS = (0, 0, 0, 180, 25, -25, 150)
FLATTEST, STEEPEST = 0.34, 1.5       # the height as a share of the base
NARROWEST = 0.24                     # the smaller part of the base
SMALLEST_ANGLE = 24                  # degrees, so a label fits inside


# ---- Side names ------------------------------------------------------

# angle: (opposite, adjacent, hypotenuse)
SIDES = {
    "ABD": ("AD", "BD", "AB"), "BAD": ("BD", "AD", "AB"),
    "ACD": ("AD", "DC", "AC"), "DAC": ("DC", "AD", "AC"),
}
WORDS = ("opposite", "adjacent", "hypotenuse")
RATIOS = {"sin": (0, 2), "cos": (1, 2), "tan": (0, 1)}


def need(condition):
    if not condition:
        raise ValueError("Unsuitable connected triangle")


def role(angle, side):
    return WORDS[SIDES[angle].index(side)]


def ratio(angle, first, second):
    """('sin', top side, bottom side) for the two sides of a triangle."""
    pair = {SIDES[angle].index(first), SIDES[angle].index(second)}
    name = next(n for n, places in RATIOS.items() if set(places) == pair)
    return name, SIDES[angle][RATIOS[name][0]], SIDES[angle][RATIOS[name][1]]


FUNCTIONS = {
    "sin": lambda d: math.sin(math.radians(d)),
    "cos": lambda d: math.cos(math.radians(d)),
    "tan": lambda d: math.tan(math.radians(d)),
}
INVERSES = {
    "sin": lambda v: math.degrees(math.asin(v)),
    "cos": lambda v: math.degrees(math.acos(v)),
    "tan": lambda v: math.degrees(math.atan(v)),
}


# ---- Numbers as text -------------------------------------------------

def whole(value):
    return abs(value - round(value)) < 1e-9


def rounded(value):
    """One decimal place, or a whole number when it is exactly one."""
    return str(round(value)) if whole(value) else "%.1f" % value


def carried(value):
    """A length part of the way through: 9.1925… is not rounded."""
    if whole(value):
        return str(round(value))
    if abs(value * 10000 - round(value * 10000)) < 1e-7:     # 0.8125 ends
        return ("%.4f" % value).rstrip("0")
    return "%.4f…" % (math.floor(value * 10000) / 10000)


def clear(value):
    """Reject an answer whose rounding hangs on a later decimal place."""
    need(whole(value) or abs((value * 10) % 1 - .5) > .006)
    return value


# ---- Working ---------------------------------------------------------

def equation(angle, degrees, first, second, names=None):
    """'tan(35°) = h/8' with names giving what each side is called."""
    names = names or {}
    name, top, bottom = ratio(angle, first, second)
    return "%s(%s°) = %s/%s" % (name, degrees, names.get(top, top),
                                names.get(bottom, bottom))


def solve(angle, degrees, known, value, wanted, name=None, last=False):
    """(length, working line) for one side from another and an angle."""
    function, top, bottom = ratio(angle, known, wanted)
    amount = FUNCTIONS[function](degrees)
    found = value * amount if wanted == top else value / amount
    text = "%s = %s %s %s(%s°) = %s cm" % (
        name or wanted, carried(value), "×" if wanted == top else "÷",
        function, degrees, rounded(found) if last else carried(found))
    return found, text


def solve_angle(angle, first, second, name=None):
    """(degrees, working lines) from two (side, length) pairs."""
    lengths = dict((first, second))
    function, top, bottom = ratio(angle, first[0], second[0])
    found = INVERSES[function](lengths[top] / lengths[bottom])
    share = "%s ÷ %s" % (carried(lengths[top]), carried(lengths[bottom]))
    name = name or angle
    return found, [
        "%s(%s) = %s" % (function, name, share),
        "%s = %s⁻¹(%s) = %s°" % (name, function, share, rounded(found))]


# ---- The figure ------------------------------------------------------

class Pair:
    """Triangle ABC cut by its height AD, built from three lengths."""

    def __init__(self, bd, height, dc):
        self.points = {"A": (0, height), "B": (-bd, 0), "C": (dc, 0),
                       "D": (0, 0)}
        self.lengths = {"BD": bd, "AD": height, "DC": dc, "BC": bd + dc,
                        "AB": math.hypot(bd, height),
                        "AC": math.hypot(dc, height)}
        self.angles = {
            "ABD": math.degrees(math.atan2(height, bd)),
            "BAD": math.degrees(math.atan2(bd, height)),
            "ACD": math.degrees(math.atan2(height, dc)),
            "DAC": math.degrees(math.atan2(dc, height)),
        }

    def legible(self, *labelled):
        base = self.lengths["BC"]
        need(FLATTEST <= self.lengths["AD"] / base <= STEEPEST)
        need(min(self.lengths["BD"], self.lengths["DC"]) / base >= NARROWEST)
        need(all(self.angles[name] >= SMALLEST_ANGLE for name in labelled))
        return self

    def draw(self, sides=None, angles=None, *, fills=(), height="shown",
             shared=False, ticks=(), turn=0, flip=False):
        """height: shown, highlight or hidden.

        The length of BC is only printed when D is hidden. Beside D it would
        look like the length of BD or DC, so the question states it.
        """
        sides, angles = dict(sides or {}), dict(angles or {})
        if height != "hidden":
            sides.pop("BC", None)
        whole_base = height == "hidden"
        away = {"AB": "C", "AC": "B", "BD": "A", "DC": "A", "BC": "A",
                "AD": "B"}
        edges = ["AB", "AC"] + (["BC"] if whole_base else ["BD", "DC"])
        rows = [segment(edge, label=sides.get(edge),
                        away=away[edge] if sides.get(edge) else None)
                for edge in edges]
        names = "ABC"
        if height != "hidden":
            names = "ABCD"
            rows.append(segment(
                "AD", "highlight" if height == "highlight"
                else "construction", sides.get("AD"),
                "B" if sides.get("AD") else None))
        return figure(
            shapes.transform(self.points, turn, flip), rows,
            names_visible=names,
            angles=[{"vertices": name, "label": label}
                    for name, label in angles.items()],
            rights=() if height == "hidden" else ("ADC",),
            fills=[{"vertices": name, "tone": tone}
                   for name, tone in fills],
            ticks=[{"edges": list(ticks)}] if ticks else (), shared=shared)


# ---- Vertex names ----------------------------------------------------

POINT = re.compile(r"(?<![A-Za-z])[ABCD]{2,4}(?![A-Za-z])"
                   r"|(?<=\bat )[ABCD]\b|(?<=\bfrom )[ABCD]\b"
                   r"|(?<=\bto )[ABCD]\b|(?<=\bangle )[ABCD]\b")


def rename(value, letters):
    """The same question with PQRS, say, in place of ABCD."""
    names = dict(zip("ABCD", letters))
    if isinstance(value, dict):
        return {names.get(key, key): rename(item, letters)
                for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [rename(item, letters) for item in value]
    if not isinstance(value, str) or value.startswith("geometry."):
        return value
    if value in names:
        return names[value]
    return POINT.sub(lambda m: "".join(names[c] for c in m.group(0)), value)

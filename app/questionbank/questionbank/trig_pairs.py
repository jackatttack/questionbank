"""A triangle seen as three opposite pairs of a side and an angle.

Role: model · Part of: questionbank/trigonometry · Pure

The sine rule's triangle. The first corner is bottom left, the second is
bottom right and the third is on top. A side is known by the corner opposite
it, so sides["A"] is BC.
"""

import math

from . import geometry_composite as shapes
from .triangle_figure import triangle_figure


# ---- Settings (editable) ---------------------------------------------

FLATTEST, STEEPEST = 0.3, 1.7       # height as a share of the width
LOOKS_RIGHT = 3.3                   # degrees either side of a right angle
SMALLEST = 24                       # degrees, so that a label fits


def need(condition):
    if not condition:
        raise ValueError("Unsuitable triangle")


def sin(degrees):
    return math.sin(math.radians(degrees))


def arcsin(value):
    return math.degrees(math.asin(value))


class Pairs:
    def __init__(self, names, angles, corner, length):
        """angles: the three sizes in order. length is opposite corner."""
        need(abs(sum(angles) - 180) < 1e-9 and min(angles) > 0)
        self.names = tuple(names)
        self.angles = dict(zip(names, angles))
        ratio = length / sin(self.angles[corner])
        self.sides = {n: ratio * sin(size)
                      for n, size in self.angles.items()}
        left, right, top = names
        turn = math.radians(self.angles[left])
        reach = self.sides[right]
        self.points = {left: (0, 0), right: (self.sides[top], 0),
                       top: (reach * math.cos(turn), reach * math.sin(turn))}

    def legible(self, smallest=SMALLEST):
        xs = [x for x, _ in self.points.values()]
        height = max(y for _, y in self.points.values())
        need(FLATTEST <= height / (max(xs) - min(xs)) <= STEEPEST)
        for size in self.angles.values():
            need(size >= smallest and (abs(size - 90) < 1e-9
                                       or abs(size - 90) > LOOKS_RIGHT))
        return self

    def side(self, corner):
        """BC for corner A."""
        return side_name(self.names, corner)

    def draw(self, sides=None, angles=None, focus=None, view=None,
             names=True):
        """sides and angles: corner to label. A right angle gets a square."""
        view = view or {}
        angles = dict(angles or {})
        rights = [n for n in angles if abs(self.angles[n] - 90) < 1e-9
                  and angles[n] == "90°"]
        for corner in rights:
            del angles[corner]
        return triangle_figure(
            shapes.transform(self.points, view.get("turn", 0),
                             view.get("flip", False)), self.names,
            sides=sides, angles=angles, rights=rights, focus=focus,
            show_names=names)


def side_name(names, corner):
    return "".join(sorted(n for n in names if n != corner))


def from_two_sides(angle, opposite, other, names="ABC"):
    """Every triangle with this angle at A, BC opposite it, and AC.

    B is found from its sine, so there may be none, one or two. The acute
    choice of B comes first. Both keep A and C in the same place.
    """
    value = other * sin(angle) / opposite
    if value > 1 + 1e-12:
        return []
    first = 90.0 if abs(value - 1) < 1e-12 else arcsin(value)
    choices = [first] if first == 90 else [first, 180 - first]
    return [Pairs(names, (angle, b, 180 - angle - b), names[0], opposite)
            for b in choices if angle + b < 180 - 1e-9]

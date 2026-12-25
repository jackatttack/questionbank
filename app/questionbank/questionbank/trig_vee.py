"""A triangle seen as a V: two arms, the angle between them and what follows.

Role: model · Part of: questionbank/trigonometry · Pure

The shared general triangle for area, and for the sine and cosine rules. The
V's point is at the origin with one arm along the x-axis. A height drops from
the end of the other arm, and lies outside the triangle when the angle is
obtuse.
"""

import math

from . import geometry_composite as shapes
from .geometry_figure import figure, segment
from .triangle_figure import comparison, triangle_figure


# ---- Settings (editable) ---------------------------------------------

TURNS = (0, 0, 180, 30, -30, 145, 205)
FLATTEST = 0.3             # smallest height as a share of the width
LOOKS_RIGHT = 3.3          # degrees either side of a right angle
FOCUS = {"hinge": "included", "arms": "arms"}


def need(condition):
    if not condition:
        raise ValueError("Unsuitable V")


class Vee:
    """Arms p (along the base) and q, with an angle in degrees.

    names lists the end of p, the point of the V and the end of q, so BAC has
    arms AB and AC. foot names the bottom of the height.
    """

    def __init__(self, p, q, degrees, names="BAC", foot="D"):
        self.p, self.q, self.degrees = p, q, degrees
        self.names, self.foot = names, foot
        turn = math.radians(degrees)
        end, point, other = names
        self.points = {point: (0, 0), end: (p, 0),
                       other: (q * math.cos(turn), q * math.sin(turn)),
                       foot: (q * math.cos(turn), 0)}
        self.height = q * math.sin(turn)
        self.area = p * self.height / 2
        self.across = math.dist(self.points[end], self.points[other])

    @property
    def arms(self):
        end, point, other = self.names
        return point + end, point + other

    @property
    def third(self):
        return "".join(sorted(self.names[0] + self.names[2]))

    def legible(self):
        xs = [x for x, _ in self.points.values()]
        need(FLATTEST <= self.height / (max(xs) - min(xs)) <= 1.7)
        if self.degrees != 90:
            # An angle that only looks right would mislead.
            for far, near in ((self.p, self.q), (self.q, self.p)):
                other = math.degrees(math.acos(
                    (near ** 2 + self.across ** 2 - far ** 2)
                    / (2 * near * self.across)))
                need(abs(other - 90) > LOOKS_RIGHT)
        return self

    # ---- Drawings, to the picks in GALLERY_REGISTER.txt 05A -----------

    def draw(self, p=None, q=None, angle=None, third=None, *, vee=None,
             turn=0, flip=False, names=True):
        """The triangle alone. vee: "hinge" marks the angle (B3), "arms" the
        two sides as well."""
        end, point, other = self.names
        square = self.degrees == 90 and angle is not None
        corners = {n: self.points[n] for n in self.names}
        return triangle_figure(
            shapes.transform(corners, turn, flip), self.names,
            sides={other: p, end: q, point: third},
            angles={} if square else {point: angle},
            rights=(point,) if square else (),
            focus=(FOCUS[vee], point) if vee and not square else None,
            show_names=names)

    def with_height(self, p=None, q=None, angle=None, height=None, part=None,
                    *, reveal=False, name_foot=True, turn=0, flip=False,
                    names=True):
        """The triangle and its height: E2 inside, F1 outside.

        part labels the base from the point to the foot. reveal shades the
        right-angled triangle that gives an inside height.
        """
        end, point, other = self.names
        foot, inside = self.foot, self.degrees < 90
        away = lambda label, name: name if label is not None else None
        rows = [segment(point + end, label=p, away=away(p, other)),
                segment(point + other, label=q, away=away(q, end)),
                segment(end + other),
                segment(other + foot, "guide", height,
                        away(height, point if part is None else end))]
        if part is not None:
            rows.append(segment(point + foot, label=part, away=other))
        if not inside:
            rows.append(segment(foot + point, "guide"))
        fills = [{"vertices": self.names, "tone": "green"}]
        if reveal and inside:
            fills.append({"vertices": point + foot + other, "tone": "peach"})
        marks = [] if angle is None else [
            {"vertices": end + point + other, "label": angle}]
        return figure(
            shapes.transform(self.points, turn, flip), rows,
            names_visible=("".join(self.names) + (foot if name_foot else "")
                           if names else ""),
            angles=marks, rights=[other + foot + (end if inside else point)],
            fills=fills)


def openings(vees, p, q, angles=True):
    """The same two arms at several angles, drawn at one scale (C1)."""
    return comparison([vee.draw(p, q, "%d°" % vee.degrees if angles else None,
                                vee="hinge") for vee in vees])


def from_sides(p, q, across, names="BAC"):
    """The V whose arms are p and q, with the third side given."""
    need(abs(p - q) < across < p + q)
    return Vee(p, q, math.degrees(math.acos(
        (p * p + q * q - across * across) / (2 * p * q))), names)

"""Teaching pictures for circles: points on the rim, chords and tangents.

Role: present · Part of: worksheet_studio/teaching_cards

    Circle(canvas, answer, places)   a circle with named points on it. places
                             are directions in degrees, as in geometry_circle
      .path                  straight lines through some points, such as "ACB"
      .angle                 the arc of angle ACB, with its label
      .square, .tick         a right angle, and a mark for equal lengths
      .rim                   part of the circle, drawn over
      .length                words beside a line, on the side away from a point
      .centre                O and its dot
      .tangent               the line UT, touching at the point at the bottom
      .add                   another point, such as P outside or X inside

It is an angle_kit.Sketch, so a front has one colour and what is asked for is
gold. An angle that is not the size its label says stops the drawing.
"""
from math import atan2, degrees, dist, hypot

from questionbank import geometry_circle

from .angle_kit import Sketch
from .shape_kit import arc, point, right_angle, ticks


class Circle(Sketch):
    def __init__(self, canvas, answer, places, radius=172, at=None):
        super().__init__(canvas, answer)
        self.radius = radius
        self.at = at or (300, 336 if answer else 392)
        self.places = places
        self.points = {
            name: (self.at[0] + x, self.at[1] - y) for name, (x, y) in
            geometry_circle.place(places, radius).items()}
        canvas.circle(*self.at, radius, self.ink, width=2.6)
        for name, direction in places.items():
            self.say(point(*self.at, radius + 23, direction), name, 18)

    def way(self, start, end):
        (x, y), (u, v) = self.points[start], self.points[end]
        return degrees(atan2(y - v, u - x)) % 360

    def path(self, names, colour=None, width=3):
        for a, b in zip(names, names[1:]):
            self.line(self.points[a], self.points[b], colour, width)

    def angle(self, names, size, words, colour, radius=48, away=28, large=22,
              at=None, pen=3.4):
        """The smaller angle at the middle letter."""
        a, corner, b = names
        start = self.way(corner, a)
        sweep = (self.way(corner, b) - start + 180) % 360 - 180
        if abs(abs(sweep) - size) > .001:
            raise ValueError("%s is %.3f, not %s" % (names, abs(sweep), size))
        self.sector(self.points[corner], start, start + sweep, radius, words,
                    colour, away, large, at=at, pen=pen)

    def square(self, names, size=17):
        a, corner, b = (self.points[name] for name in names)
        right_angle(self.canvas, corner, a, b, self.pale, size)

    def tick(self, names, at=.5):
        """at is how far along, from the first letter."""
        ticks(self.canvas, *(self.points[name] for name in names), self.pale,
              1, 18, at)

    def rim(self, start, end, colour, width=6):
        begin = self.places[start]
        arc(self.canvas, *self.at, self.radius, begin,
            geometry_circle.sweep(begin, self.places[end]), colour, width)

    def length(self, names, words, inside, colour=None, away=27, size=21):
        """inside is the point that the words keep away from."""
        (x, y), (u, v) = (self.points[name] for name in names)
        middle, long = ((x + u) / 2, (y + v) / 2), hypot(u - x, v - y)
        step = (v - y) / long * away, -(u - x) / long * away
        sides = [(middle[0] + way * step[0], middle[1] + way * step[1])
                 for way in (1, -1)]
        self.say(max(sides, key=lambda p: dist(p, self.points[inside])), words,
                 size, colour)

    def centre(self, away=(0, -21)):
        self.canvas.circle(*self.at, 4, self.ink, self.ink)
        self.say((self.at[0] + away[0], self.at[1] + away[1]), "O", 18)

    def add(self, name, right, up, label=None):
        self.points[name] = self.at[0] + right, self.at[1] - up
        if label:
            x, y = self.points[name]
            self.say((x + label[0], y + label[1]), name, 18)

    def tangent(self, reach=226):
        for name, far in (("U", -reach), ("T", reach)):
            self.add(name, *geometry_circle.along_tangent(270, far, self.radius),
                     label=(0, 23))
        self.path("UT")

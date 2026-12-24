"""Reusable quadratic graph illustrations for Worksheet Studio.

Role: present · Part of: worksheet_studio/quadratics · Pure

Extends CoordinateScene with independent axis scales, clipped
quadratic curves, mathematical guides and unscaled sketch axes.

Visual reference in quadratics_gallery_lab.py.

This module owns drawing geometry. QuestionBank owns exact
mathematics, answers and the selection of visible information.

Uses existing scene primitives so geometry_svg and geometry_typst
can consume the resulting diagrams without a new rendering backend.
"""

import math

from .coordinate_scene import CoordinateScene
from .fraction_scene import GREEN, RUST, PAPER


# ---- Settings (editable) -----------------------------------------------

CURVE_ERROR = 0.07       # Maximum midpoint deviation in canvas units.
POINT_RADIUS = 3.6       # Radius of an explicitly marked point.
GRID_TOP = 28            # Clearance for the vertical axis name.
GRID_BOTTOM = 32         # Clearance for labels below the grid.
GRID_LEFT = 38           # Clearance for negative tick labels.
GRID_RIGHT = 30          # Clearance for the horizontal axis name.


# ---- Mathematical drawing operations ----------------------------------

def evaluate(coefficients, x):
    a, b, c = coefficients
    return (a * x + b) * x + c


def crossings(coefficients, level):
    """Real input values where the curve meets a horizontal level."""
    a, b, c = map(float, coefficients)
    c -= float(level)
    if not a:
        return [] if not b else [-c / b]

    discriminant = b * b - 4 * a * c
    if discriminant < 0:
        return []
    if discriminant == 0:
        return [-b / (2 * a)]

    root = math.sqrt(discriminant)
    q = -0.5 * (b + math.copysign(root, b))
    return sorted((q / a, c / q))


def visible_intervals(coefficients, x_range, y_range):
    """Split at viewport crossings and retain visible intervals."""
    left, right = map(float, x_range)
    bottom, top = map(float, y_range)
    cuts = [left, right]

    for level in (bottom, top):
        for x in crossings(coefficients, level):
            if left < x < right:
                cuts.append(x)

    cuts = sorted(set(cuts))
    result = []

    for first, last in zip(cuts, cuts[1:]):
        middle = (first + last) / 2
        y = evaluate(coefficients, middle)

        if bottom - 1e-9 <= y <= top + 1e-9:
            if result and abs(result[-1][1] - first) < 1e-9:
                result[-1] = (result[-1][0], last)
            else:
                result.append((first, last))

    return result


def tick_values(low, high, step):
    if step <= 0:
        raise ValueError("Tick step must be positive")
    first = math.ceil(low / step)
    last = math.floor(high / step)
    return [i * step for i in range(first, last + 1)]


def number(value):
    return ("%g" % value).replace("-", "−")


# ---- Graph scene --------------------------------------------------------

class QuadraticGraphScene(CoordinateScene):
    """Studio graph with independently scaled mathematical axes."""

    def __init__(self, kind, x_range=(-5, 5), y_range=(-5, 10),
                 x_step=1, y_step=1, x_tick=1, y_tick=2,
                 sketch=False, height=300):

        from .fraction_scene import FractionScene

        FractionScene.__init__(self, kind, height=height)

        self.x_min, self.x_max = map(float, x_range)
        self.y_min, self.y_max = map(float, y_range)

        if not self.x_min < 0 < self.x_max:
            raise ValueError("Graph must include the y-axis")
        if not self.y_min < 0 < self.y_max:
            raise ValueError("Graph must include the x-axis")

        self.left = GRID_LEFT
        self.right = 360 - GRID_RIGHT
        self.top = GRID_TOP
        self.bottom = height - GRID_BOTTOM

        self.x_scale = (
            (self.right - self.left) / (self.x_max - self.x_min)
        )
        self.y_scale = (
            (self.bottom - self.top) / (self.y_max - self.y_min)
        )

        self.sketch = sketch
        self.x_tick = x_tick
        self.y_tick = y_tick

        # Tick labels are deliberately outside the plotting region.
        self._ticks_drawn = True

        self._graph_axes(x_step, y_step)

    def at(self, x, y):
        return (
            round(self.left + (float(x) - self.x_min) * self.x_scale, 4),
            round(self.bottom - (float(y) - self.y_min) * self.y_scale, 4),
        )

    def _graph_axes(self, x_step, y_step):
        self.rectangle(
            "grid_bg", self.left, self.top,
            self.right - self.left,
            self.bottom - self.top, PAPER,
        )

        if not self.sketch:
            for i, x in enumerate(tick_values(
                    self.x_min, self.x_max, x_step)):
                if x:
                    self.line(
                        "grid_x_%d" % i,
                        self.at(x, self.y_min),
                        self.at(x, self.y_max), "grid",
                    )

            for i, y in enumerate(tick_values(
                    self.y_min, self.y_max, y_step)):
                if y:
                    self.line(
                        "grid_y_%d" % i,
                        self.at(self.x_min, y),
                        self.at(self.x_max, y), "grid",
                    )

        ox, oy = self.at(0, 0)

        self.line("x_axis", (self.left - 5, oy),
                  (self.right + 7, oy), "boundary")
        self.line("y_axis", (ox, self.bottom + 5),
                  (ox, self.top - 7), "boundary")

        for i, sign in enumerate((-1, 1)):
            self.line(
                "x_tip_%d" % i,
                (self.right + 7, oy),
                (self.right + 1, oy + sign * 3.5),
                "boundary",
            )
            self.line(
                "y_tip_%d" % i,
                (ox, self.top - 7),
                (ox + sign * 3.5, self.top - 1),
                "boundary",
            )

        self.label("x_name", (self.right + 19, oy), "x", size=15)
        self.label("y_name", (ox, self.top - 18), "y", size=15)

        if self.sketch:
            return

        for i, x in enumerate(tick_values(
                self.x_min, self.x_max, self.x_tick)):
            px, _ = self.at(x, 0)
            self.line("xt_%d" % i, (px, oy - 2.6),
                      (px, oy + 2.6), "construction")
            self.label(
                "x_tick_%d" % i, (px, self.bottom + 15),
                number(x), size=12,
            )

        for i, y in enumerate(tick_values(
                self.y_min, self.y_max, self.y_tick)):
            _, py = self.at(0, y)
            self.line("yt_%d" % i, (ox - 2.6, py),
                      (ox + 2.6, py), "construction")
            self.label(
                "y_tick_%d" % i, (self.left - 9, py),
                number(y), anchor="end", size=12,
            )

    def curve(self, name, coefficients, role="highlight", domain=None):
        """Draw clipped smooth curve using bounded chord error."""
        coefficients = tuple(map(float, coefficients))
        a, b, c = coefficients

        if not a:
            raise ValueError("A quadratic requires non-zero a")

        lo, hi = self.x_min, self.x_max

        if domain is not None:
            lo = max(lo, float(domain[0]))
            hi = min(hi, float(domain[1]))

        if lo >= hi:
            return

        intervals = visible_intervals(
            coefficients, (lo, hi), (self.y_min, self.y_max)
        )

        for group, (u, v) in enumerate(intervals):
            # Exact midpoint error for a quadratic chord is
            # abs(a) * input_width**2 / 4 in output units.
            count = max(2, math.ceil(
                (v - u) * math.sqrt(
                    abs(a) * self.y_scale / (4 * CURVE_ERROR)
                )
            ))

            previous = None

            for i in range(count + 1):
                x = u + (v - u) * i / count
                y = evaluate(coefficients, x)
                y = min(self.y_max, max(self.y_min, y))
                current = self.at(x, y)

                if previous is not None:
                    self.line(
                        "%s_%d_%d" % (name, group, i),
                        previous, current, role,
                    )

                previous = current

    def straight(self, name, gradient, intercept,
                 role="construction"):
        self.plot_line(name, gradient, intercept, role)

    def guide(self, name, start, end):
        self.line(name, self.at(*start), self.at(*end), "guide")

    def symmetry(self, x):
        self.guide(
            "symmetry",
            (x, self.y_min), (x, self.y_max),
        )

    def horizontal(self, name, y):
        self.guide(name, (self.x_min, y), (self.x_max, y))

    def mark(self, name, x, y, accent=True, radius=POINT_RADIUS):
        if not (self.x_min - 1e-8 <= x <= self.x_max + 1e-8
                and self.y_min - 1e-8 <= y <= self.y_max + 1e-8):
            raise ValueError("Point outside graph: " + name)

        cx, cy = self.at(x, y)
        r = radius

        self.fill(name + "_dot", [
            ["M", cx - r, cy],
            ["A", r, r, 0, 1, 0, cx + r, cy],
            ["A", r, r, 0, 1, 0, cx - r, cy],
            ["Z"],
        ], RUST if accent else GREEN)

        self.circle(name + "_ring", (cx, cy), r, "boundary")

    def note(self, name, x, y, text, dx=0, dy=0,
             accent=False, size=15, anchor="middle"):
        px, py = self.at(x, y)
        self.label(
            name, (px + dx, py + dy), text,
            role="angle_label" if accent else "label",
            size=size, anchor=anchor,
        )

    def read_input(self, x, y):
        self.guide("read_up", (x, 0), (x, y))
        self.guide("read_across", (x, y), (0, y))
        self.mark("reading", x, y, False)

    def read_output(self, y, inputs):
        self.horizontal("output", y)

        for i, x in enumerate(inputs):
            self.guide("drop_%d" % i, (x, y), (x, 0))
            self.mark("answer_%d" % i, x, y, False)
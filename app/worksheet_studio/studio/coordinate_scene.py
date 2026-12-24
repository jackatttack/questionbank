"""Reusable 4-quadrant coordinate grid illustrations for Straight Lines and graphs.

Role: present · Part of: worksheet_studio/straight_lines · Pure

Built on FractionScene and geometry_svg so coordinate grids share the approved
Studio visual language. Supporting drawings show the given grid, points or
lines; explanatory drawings only add highlights, gradient triangles or plotted
solutions so support node ids remain a subset.
"""

from fractions import Fraction as F

from .fraction_scene import FractionScene, GREEN, PALE, RUST, PEACH, PAPER


# ---- Exact line clipping ----------------------------------------------

def _clip_line(m, c, x_min, x_max, y_min, y_max):
    """Return two (x, y) endpoints where y = m*x + c crosses the grid box."""
    m = F(m)
    c = F(c)
    pts = []
    for x in (F(x_min), F(x_max)):
        y = m * x + c
        if y_min <= y <= y_max:
            pts.append((x, y))
    if m != 0:
        for y in (F(y_min), F(y_max)):
            x = (y - c) / m
            if x_min <= x <= x_max:
                pts.append((x, y))
    unique = []
    for pt in pts:
        if pt not in unique:
            unique.append(pt)
    if len(unique) < 2:
        raise ValueError("Line does not cross grid box")
    unique.sort()
    return (float(unique[0][0]), float(unique[0][1])), (
        float(unique[-1][0]), float(unique[-1][1])
    )


# ---- Coordinate grid primitive ----------------------------------------

class CoordinateScene(FractionScene):
    """4-quadrant coordinate grid on the standard 360px Studio canvas."""

    def __init__(
        self,
        kind,
        x_range=(-5, 5),
        y_range=(-5, 5),
        tick_step=1,
        show_grid=True,
        height=316,
    ):
        super().__init__(kind, height=height)
        self.x_min, self.x_max = x_range
        self.y_min, self.y_max = y_range
        self.tick_step = tick_step

        # Keep square cells centred inside 360 x height with clean margins.
        pad_x = 34
        pad_top = 26
        pad_bottom = 26
        span_x = self.x_max - self.x_min
        span_y = self.y_max - self.y_min
        self.cell = min(
            (360 - 2 * pad_x) / span_x,
            (height - pad_top - pad_bottom) / span_y,
        )
        grid_w = self.cell * span_x
        grid_h = self.cell * span_y
        self.left = (360 - grid_w) / 2
        self.right = self.left + grid_w
        self.top = (height - grid_h) / 2
        self.bottom = self.top + grid_h

        self._draw_axes(show_grid)

    def at(self, x, y):
        """Convert mathematical (x, y) to canvas (px, py)."""
        px = self.left + (float(x) - self.x_min) * self.cell
        py = self.bottom - (float(y) - self.y_min) * self.cell
        return (round(px, 2), round(py, 2))

    def _draw_axes(self, show_grid):
        self.rectangle(
            "grid_bg", self.left, self.top,
            self.right - self.left, self.bottom - self.top, PAPER,
        )

        # Light solid unit gridlines
        if show_grid:
            for xv in range(self.x_min, self.x_max + 1):
                if xv == 0:
                    continue
                a = self.at(xv, self.y_min)
                b = self.at(xv, self.y_max)
                self.line("gx_%d" % xv, a, b, "grid")
            for yv in range(self.y_min, self.y_max + 1):
                if yv == 0:
                    continue
                a = self.at(self.x_min, yv)
                b = self.at(self.x_max, yv)
                self.line("gy_%d" % yv, a, b, "grid")

        # Main axes
        ox, oy = self.at(0, 0)
        self.line("x_axis", (self.left - 4, oy), (self.right + 8, oy), "boundary")
        self.line("y_axis", (ox, self.bottom + 4), (ox, self.top - 8), "boundary")

        # Axis arrowheads
        self.line("x_arr_a", (self.right + 8, oy), (self.right + 2, oy - 4), "boundary")
        self.line("x_arr_b", (self.right + 8, oy), (self.right + 2, oy + 4), "boundary")
        self.line("y_arr_a", (ox, self.top - 8), (ox - 4, self.top - 2), "boundary")
        self.line("y_arr_b", (ox, self.top - 8), (ox + 4, self.top - 2), "boundary")

        # Axis names
        self.label("x_name", (self.right + 18, oy), "x", size=14)
        self.label("y_name", (ox, self.top - 18), "y", size=14)

        # Tick marks (numbers are stamped on top in result() with paper halos)
        for xv in range(self.x_min, self.x_max + 1, self.tick_step):
            if xv == 0:
                continue
            tx, _ = self.at(xv, 0)
            self.line("xt_%d" % xv, (tx, oy - 3), (tx, oy + 3), "boundary")

        for yv in range(self.y_min, self.y_max + 1, self.tick_step):
            if yv == 0:
                continue
            _, ty = self.at(0, yv)
            self.line("yt_%d" % yv, (ox - 3, ty), (ox + 3, ty), "boundary")

        self._ticks_drawn = False

    def _stamp_tick(self, name, cx, cy, text, size=11):
        w = 15 if len(text) > 1 else 10
        h = 12
        self.rectangle(name + "_bg", cx - w / 2, cy - h / 2, w, h, PAPER)
        self.label(name, (cx, cy), text, size=size)

    def result(self):
        if not self._ticks_drawn:
            self._ticks_drawn = True
            ox, oy = self.at(0, 0)
            for xv in range(self.x_min, self.x_max + 1, self.tick_step):
                if xv == 0:
                    continue
                tx, _ = self.at(xv, 0)
                self._stamp_tick("xl_%d" % xv, tx, oy + 14, str(xv), size=11)
            for yv in range(self.y_min, self.y_max + 1, self.tick_step):
                if yv == 0:
                    continue
                _, ty = self.at(0, yv)
                self._stamp_tick("yl_%d" % yv, ox - 14, ty, str(yv), size=11)
            self._stamp_tick("origin_0", ox - 11, oy + 13, "0", size=10)
        return super().result()

    def plot_point(self, name, x, y, label=None, colour=RUST, dx=16, dy=-12):
        cx, cy = self.at(x, y)
        r = 4.2
        self.fill(name + "_dot", [
            ["M", cx - r, cy],
            ["A", r, r, 0, 1, 0, cx + r, cy],
            ["A", r, r, 0, 1, 0, cx - r, cy],
            ["Z"],
        ], colour)
        self.circle(name + "_ring", (cx, cy), r, "boundary")
        if label:
            lx = max(18, min(342, cx + dx))
            ly = max(14, min(self.height - 14, cy + dy))
            self.label(name + "_lbl", (lx, ly), label, size=12)

    def plot_line(self, name, m, c, role="highlight"):
        p1, p2 = _clip_line(m, c, self.x_min, self.x_max, self.y_min, self.y_max)
        self.line(name, self.at(*p1), self.at(*p2), role)

    def plot_vertical(self, name, x_val, role="highlight"):
        self.line(
            name,
            self.at(x_val, self.y_min),
            self.at(x_val, self.y_max),
            role,
        )

    def gradient_triangle(self, name, x1, y1, x2, y2, run_label=None, rise_label=None):
        p1 = self.at(x1, y1)
        corner = self.at(x2, y1)
        p2 = self.at(x2, y2)
        self.line(name + "_run", p1, corner, "angle")
        self.line(name + "_rise", corner, p2, "angle")
        if run_label:
            dy = 13 if y2 >= y1 else -13
            self.label(
                name + "_run_lbl",
                ((p1[0] + corner[0]) / 2, corner[1] + dy),
                run_label, role="angle_label", size=12,
            )
        if rise_label:
            dx = 16 if x2 >= x1 else -16
            self.label(
                name + "_rise_lbl",
                (corner[0] + dx, (corner[1] + p2[1]) / 2),
                rise_label, role="angle_label", size=12,
            )


# ---- Twelve gallery examples ------------------------------------------

def four_quadrants(explain):
    scene = CoordinateScene("lines_four_quadrants")
    pts = [
        ("A", 3, 2, 12, -12),
        ("B", -2, 4, -14, -12),
        ("C", -4, -3, -14, 14),
        ("D", 2, -3, 14, 14),
    ]
    for name, x, y, dx, dy in pts:
        scene.plot_point("pt_" + name, x, y, name, RUST, dx, dy)
        if explain:
            scene.label(
                "ans_" + name,
                (scene.at(x, y)[0] + dx * 1.9, scene.at(x, y)[1] + dy * 1.1),
                "(%d, %d)" % (x, y), role="angle_label", size=11,
            )
    return scene.result()


def axis_points(explain):
    scene = CoordinateScene("lines_axis_points")
    pts = [
        ("P", 3, 0, 0, -14),
        ("Q", 0, 3, 14, 0),
        ("R", -4, 0, 0, -14),
        ("S", 0, -4, 14, 0),
    ]
    for name, x, y, dx, dy in pts:
        scene.plot_point("pt_" + name, x, y, name, GREEN if x == 0 else RUST, dx, dy)
        if explain:
            ox, oy = scene.at(x, y)
            scene.label(
                "ans_" + name,
                (ox + (28 if x == 0 else 0), oy + (0 if x == 0 else -26)),
                "(%d, %d)" % (x, y), role="angle_label", size=11,
            )
    return scene.result()


def horiz_vert(explain):
    scene = CoordinateScene("lines_horiz_vert")
    scene.plot_line("line_y3", 0, 3, "highlight")
    scene.plot_vertical("line_xm2", -2, "boundary")
    if explain:
        scene.plot_point("hy1", 1, 3, None, RUST)
        scene.plot_point("hy2", 4, 3, None, RUST)
        scene.plot_point("vx1", -2, -3, None, GREEN)
        scene.plot_point("vx2", -2, 1, None, GREEN)
        scene.label("lbl_y3", scene.at(3.2, 3.6), "y = 3", role="angle_label", size=12)
        scene.label("lbl_xm2", scene.at(-3.2, -3.5), "x = -2", role="angle_label", size=12)
    return scene.result()


def plot_blank(explain):
    scene = CoordinateScene("lines_plot_blank")
    if explain:
        scene.plot_line("line_2xm1", 2, -1, "highlight")
        for x in (-2, -1, 0, 1, 2, 3):
            scene.plot_point("p_%d" % x, x, 2 * x - 1, None, RUST)
    return scene.result()


def y_intercept(explain):
    scene = CoordinateScene("lines_y_intercept")
    scene.plot_line("line_int", F(1, 2), -2, "highlight")
    if explain:
        scene.plot_point("c_pt", 0, -2, "(0, -2)", RUST, 26, 12)
    return scene.result()


def pos_gradient(explain):
    scene = CoordinateScene("lines_pos_gradient")
    scene.plot_line("line_pos", 2, -1, "highlight")
    scene.gradient_triangle("tri", 1, 1, 2, 3, "+1", "+2")
    if explain:
        scene.plot_point("p1", 1, 1, None, GREEN)
        scene.plot_point("p2", 2, 3, None, GREEN)
        scene.label("m_val", scene.at(-2.5, 3.5), "m = 2/1 = 2", role="angle_label", size=12)
    return scene.result()


def neg_gradient(explain):
    scene = CoordinateScene("lines_neg_gradient")
    scene.plot_line("line_neg", -2, 3, "highlight")
    if explain:
        scene.gradient_triangle("tri", 0, 3, 1, 1, "+1", "-2")
        scene.plot_point("p1", 0, 3, None, GREEN)
        scene.plot_point("p2", 1, 1, None, GREEN)
    return scene.result()


def frac_gradient(explain):
    scene = CoordinateScene("lines_frac_gradient")
    scene.plot_line("line_frac", F(1, 2), 1, "highlight")
    if explain:
        scene.gradient_triangle("tri", 0, 1, 2, 2, "+2", "+1")
        scene.plot_point("p1", 0, 1, None, GREEN)
        scene.plot_point("p2", 2, 2, None, GREEN)
    return scene.result()


def read_equation(explain):
    scene = CoordinateScene("lines_read_equation")
    scene.plot_line("line_eq", 2, 1, "highlight")
    if explain:
        scene.plot_point("c_pt", 0, 1, "c = 1", RUST, -24, -10)
        scene.gradient_triangle("tri", 0, 1, 1, 3, "+1", "+2")
    return scene.result()


def parallel_lines(explain):
    scene = CoordinateScene("lines_parallel")
    scene.plot_line("line_a", 2, 1, "highlight")
    scene.plot_line("line_b", 2, -3, "boundary")
    if explain:
        scene.gradient_triangle("tri_a", 0, 1, 1, 3, "+1", "+2")
        scene.gradient_triangle("tri_b", 1, -1, 2, 1, "+1", "+2")
    return scene.result()


def perpendicular_lines(explain):
    scene = CoordinateScene("lines_perpendicular")
    scene.plot_line("line_a", 2, 1, "highlight")
    scene.plot_line("line_b", F(-1, 2), 1, "boundary")
    if explain:
        scene.plot_point("meet", 0, 1, "(0, 1)", GREEN, -26, -12)
        scene.label("m1_lbl", scene.at(2.3, 4.2), "m = 2", role="angle_label", size=11)
        scene.label("m2_lbl", scene.at(3.2, -1.6), "m = -1/2", role="angle_label", size=11)
    return scene.result()


def intersection(explain):
    scene = CoordinateScene("lines_intersection")
    scene.plot_line("line_a", 2, 1, "highlight")
    scene.plot_line("line_b", -2, 5, "boundary")
    if explain:
        scene.plot_point("meet", 1, 3, "(1, 3)", RUST, 26, -10)
    return scene.result()


BUILDERS = {
    "four_quadrants": four_quadrants,
    "axis_points": axis_points,
    "horiz_vert": horiz_vert,
    "plot_blank": plot_blank,
    "y_intercept": y_intercept,
    "pos_gradient": pos_gradient,
    "neg_gradient": neg_gradient,
    "frac_gradient": frac_gradient,
    "read_equation": read_equation,
    "parallel_lines": parallel_lines,
    "perpendicular_lines": perpendicular_lines,
    "intersection": intersection,
}


def layout(kind, explain=False):
    if kind not in BUILDERS:
        raise ValueError("Unknown coordinate scene: " + str(kind))
    return BUILDERS[kind](explain)
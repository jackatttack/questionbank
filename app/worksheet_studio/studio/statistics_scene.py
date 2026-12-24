"""Drawings for the Statistics ladders: charts, dots, cards, stems and pie charts.

Role: present · Part of: worksheet_studio/statistics · Pure

Follows docs/STATS_VISUAL.txt. Every drawing is laid out at its printed size,
in points, so labels keep their size and grid squares can be measured. A chart
has one Axes object, and marks, ticks and grid lines all go through it, so they
cannot drift apart. Field names are in questionbank/statistics_work.py.
"""

from math import cos, hypot, radians, sin

from .geometry_scene import Scene
from .percentages_scene import box, finished, frame


# ---- Settings (editable) ---------------------------------------------

FILLS = {"a": "#d7eade", "b": "#f4d9c8", "c": "#eef4ec"}
EDGES = {"a": "construction", "b": "angle", "c": "construction"}
STROKES = {"a": "boundary", "b": "level", "c": "construction"}
INK = "#174e42"
LETTER = 0.56                # width of a typical letter, for a size of 1
BAR_SHARE = 0.62             # how much of its space a bar or a pair fills
DOT = 3.0
CROSS = 3.5
SECTORS = ("#d7eade", "#f4d9c8", "#eef4ec", "#bcd9ca", "#fbeee6")
TRUE_RADIUS = 35 * 72 / 25.4     # 35 mm, for a protractor


def wide(text, size):
    return LETTER * size * len(str(text))


def tidy(value):
    return ("%g" % value).replace("-", "−")


def steps(low, high, step):
    count = int(round((high - low) / step))
    return [low + step * i for i in range(count + 1)]


# ---- Axes ------------------------------------------------------------

class Axes:
    """One plotting rectangle, with both scales and everything around it."""

    def __init__(self, scene, fig, width, height, size):
        self.scene, self.fig, self.size = scene, fig, size
        self.x, self.y = fig["x"], fig["y"]
        numbered = self.y.get("numbers", True)
        self.y_labels = steps(self.y["low"], self.y["high"], self.y["step"])
        longest = max(wide(tidy(v), size) for v in self.y_labels)
        self.left = (longest + 12) if numbered else 40
        self.right = width - 8
        lines = 1 if self.y["title"] or fig.get("key") else 0
        self.top = 6 + lines * (size + 10)
        below = size + 9
        if self.x.get("groups"):
            below += size + 7
        if self.x["title"]:
            below += size + 6
        self.bottom = height - below
        self.height = height

    def across(self, value):
        """An x value, or the middle of space 0, 1, 2 … for categories."""
        if "labels" in self.x:
            space = (self.right - self.left) / len(self.x["labels"])
            return self.left + space * (value + 0.5)
        return self.left + (self.right - self.left) * (
            value - self.x["low"]) / (self.x["high"] - self.x["low"])

    def up(self, value):
        return self.bottom - (self.bottom - self.top) * (
            value - self.y["low"]) / (self.y["high"] - self.y["low"])

    def grid(self):
        scene = self.scene
        for i, v in enumerate(steps(self.y["low"], self.y["high"],
                                    self.y["minor"])):
            major = any(abs(v - w) < 1e-9 for w in self.y_labels)
            scene.line("grid_y_%d" % i, (self.left, self.up(v)),
                       (self.right, self.up(v)),
                       "guide_solid" if major else "grid")
        if self.x.get("lines"):
            for i in range(len(self.x["labels"])):
                scene.line("grid_x_%d" % i, (self.across(i), self.top),
                           (self.across(i), self.bottom), "guide_solid")
        if "labels" not in self.x:
            strong = steps(self.x["low"], self.x["high"], self.x["step"])
            for i, v in enumerate(steps(self.x["low"], self.x["high"],
                                        self.x["minor"])):
                major = any(abs(v - w) < 1e-9 for w in strong)
                scene.line("grid_x_%d" % i, (self.across(v), self.top),
                           (self.across(v), self.bottom),
                           "guide_solid" if major else "grid")

    def frame(self):
        """Axis lines, numbers, categories, titles and the key."""
        scene, size = self.scene, self.size
        scene.line("axis_x", (self.left, self.bottom),
                   (self.right, self.bottom), "boundary")
        scene.line("axis_y", (self.left, self.bottom), (self.left, self.top),
                   "boundary")
        if self.y.get("numbers", True):
            room = abs(self.up(self.y_labels[1]) - self.up(self.y_labels[0]))
            skip = 1 if room >= size * 1.05 else 2
            for i, v in enumerate(self.y_labels):
                if i % skip == 0:
                    scene.line("tick_y_%d" % i, (self.left - 4, self.up(v)),
                               (self.left, self.up(v)), "construction")
                    scene.label("number_y_%d" % i, (self.left - 7, self.up(v)),
                                tidy(v), anchor="end", size=size)
        if self.y["title"]:
            scene.label("title_y", (self.left - 2, self.top - size * 0.5 - 5),
                        self.y["title"], anchor="start", size=size)
        self.key()
        self.foot()

    def foot(self):
        """The numbers or categories under the x axis, and its title."""
        scene, size = self.scene, self.size
        y = self.bottom + size * 0.5 + 7
        if "labels" in self.x:
            for i, text in enumerate(self.x["labels"]):
                scene.label("number_x_%d" % i, (self.across(i), y), text,
                            size=size)
            y += self.groups(y)
        else:
            values = steps(self.x["low"], self.x["high"], self.x["step"])
            room = self.across(values[1]) - self.across(values[0])
            skip = 1
            while room * skip < max(wide(tidy(v), size) for v in values) + 5:
                skip += 1
            only = self.x.get("only")          # a scale with hidden numbers
            for i, v in enumerate(values):
                scene.line("tick_x_%d" % i, (self.across(v), self.bottom),
                           (self.across(v), self.bottom + 4), "construction")
                if i % skip == 0 if only is None else v in only:
                    scene.label("number_x_%d" % i, (self.across(v), y),
                                tidy(v), size=size)
        if self.x["title"]:
            scene.label("title_x", ((self.left + self.right) / 2,
                                    self.height - size * 0.5 - 2),
                        self.x["title"], size=size)

    def groups(self, y):
        """A line under each run of categories, such as one year."""
        if not self.x.get("groups"):
            return 0
        space = (self.right - self.left) / len(self.x["labels"])
        start, size = 0, self.size
        for g, (name, count) in enumerate(self.x["groups"]):
            a = self.left + space * start + 5
            b = self.left + space * (start + count) - 5
            line = y + size * 0.5 + 3
            self.scene.line("group_%d" % g, (a, line), (b, line),
                            "construction")
            self.scene.label("group_name_%d" % g, ((a + b) / 2,
                                                   line + size * 0.5 + 4),
                             name, size=size)
            start += count
        return size + 7

    def key(self):
        entries, size = self.fig.get("key") or (), self.size
        x = self.right
        y = self.top - size * 0.5 - 5
        for k in range(len(entries) - 1, -1, -1):
            name, look = entries[k]
            x -= wide(name, size)
            self.scene.label("key_%d" % k, (x, y), name, anchor="start",
                             size=size)
            x -= size + 5
            if self.fig.get("lines") or "labels" not in self.x:
                self.scene.line("key_mark_%d" % k, (x - 6, y),
                                (x + size, y), STROKES[look])
                x -= 6
            else:
                box(self.scene, "key_mark_%d" % k, x, y - size * 0.45, size,
                    size * 0.9, FILLS[look])
                frame(self.scene, "key_edge_%d" % k, x, y - size * 0.45, size,
                      size * 0.9, EDGES[look])
            x -= 14


def cross(scene, name, spot, role):
    x, y = spot
    for i, way in enumerate((1, -1)):
        scene.line("%s_%d" % (name, i), (x - CROSS, y - CROSS * way),
                   (x + CROSS, y + CROSS * way), role)


def blocks(scene, axes, fig):
    """Histogram bars: they touch, and share one edge where they meet."""
    for i, (left, right, height, look) in enumerate(fig.get("blocks", ())):
        a, b = axes.across(left), axes.across(right)
        top = axes.up(height)
        box(scene, "block_%d" % i, a, top, b - a, axes.bottom - top,
            FILLS[look])
    for i, (left, right, height, look) in enumerate(fig.get("blocks", ())):
        a, b = axes.across(left), axes.across(right)
        top = axes.up(height)
        role = "boundary" if look == "a" else "angle"
        scene.line("block_left_%d" % i, (a, axes.bottom), (a, top), role)
        scene.line("block_top_%d" % i, (a, top), (b, top), role)
        scene.line("block_right_%d" % i, (b, top), (b, axes.bottom), role)


def chart(fig, width, height, size):
    scene = Scene("statistics")
    axes = Axes(scene, fig, width, height, size)
    axes.grid()
    blocks(scene, axes, fig)
    count = len(axes.x.get("labels", ())) or 1
    space = (axes.right - axes.left) / count
    for i, (slot, place, places, low, high, look) in enumerate(fig["bars"]):
        whole = min(space * (BAR_SHARE + (0.14 if places > 1 else 0)),
                    80 * places)
        each = whole / places
        x = axes.across(slot) - whole / 2 + each * place
        top = axes.up(high)
        bottom = axes.up(max(low, axes.y["low"]))
        box(scene, "bar_%d" % i, x, top, each, bottom - top, FILLS[look])
        frame(scene, "bar_edge_%d" % i, x, top, each, bottom - top,
              EDGES[look])
    for i, line in enumerate(fig["lines"]):
        spots = [(axes.across(x), axes.up(y)) for x, y in line["points"]]
        role = STROKES[line["look"]]
        if line["join"]:
            for k, (a, b) in enumerate(zip(spots, spots[1:])):
                scene.line("join_%d_%d" % (i, k), a, b, role)
        if line.get("bare"):               # a line of best fit has no points
            continue
        for k, spot in enumerate(spots):
            if not line["join"] or line.get("mark") == "cross":
                cross(scene, "point_%d_%d" % (i, k), spot,
                      "angle" if line["look"] == "b" else "boundary")
            elif line["look"] == "b":
                scene.circle("point_%d_%d" % (i, k), spot, DOT, "angle")
            else:
                scene.circle("point_%d_%d" % (i, k), spot, DOT, "centre")
    for i, (x, y) in enumerate(fig["guides"]):
        spot = axes.across(x), axes.up(y)
        scene.line("guide_across_%d" % i, (axes.left, spot[1]), spot, "level")
        scene.line("guide_down_%d" % i, spot, (spot[0], axes.bottom), "level")
    axes.frame()
    return finished(scene, width, height)


def boxes(fig, width, height, size):
    """Box plots, one in each row. The height comes from the rows."""
    scene, rows = Scene("statistics"), fig["rows"]
    square = 12.0                             # a row is four squares tall
    tall = 6 + 4 * square * len(rows)
    y = {"title": "", "low": 0.0, "high": 4.0 * len(rows), "minor": 1.0,
         "step": 4.0, "numbers": False}
    height = tall + size + 9 + (size + 6 if fig["x"]["title"] else 0)
    axes = Axes(scene, {"x": fig["x"], "y": y}, width, height, size)
    axes.left = max([wide(name, size) + 14 for name, _, _ in rows if name]
                    or [14])
    axes.grid()
    scene.line("axis_x", (axes.left, axes.bottom), (axes.right, axes.bottom),
               "boundary")
    axes.foot()
    show = fig.get("show", ("ends", "box", "median", "whiskers"))
    for r, (name, five, look) in enumerate(rows):
        middle = axes.top + square * (4 * r + 2)
        if name:
            scene.label("row_%d" % r, (axes.left - 8, middle), name,
                        anchor="end", size=size)
        if not five:
            continue
        a, b, c, d, e = (axes.across(v) for v in five)
        role = "angle" if look == "b" else "boundary"
        half = square if "box" in show else square * 0.6
        if "box" in show:
            box(scene, "box_%d" % r, b, middle - half, d - b, 2 * half,
                FILLS[look])
            frame(scene, "box_edge_%d" % r, b, middle - half, d - b,
                  2 * half, role)
        if "median" in show:
            scene.line("median_%d" % r, (c, middle - half),
                       (c, middle + half), role)
        for part, start, end in (("low", a, b), ("high", e, d)):
            if "ends" in show:
                scene.line("%s_%d" % (part, r), (start, middle - square * 0.6),
                           (start, middle + square * 0.6), role)
            if "whiskers" in show:
                scene.line("whisker_%s_%d" % (part, r), (start, middle),
                           (end, middle), role)
    return finished(scene, width, height)


# ---- Lists and marks -------------------------------------------------

def cards(fig, width, height, size):
    """The observations themselves, in the order they were recorded."""
    scene = Scene("statistics")
    values = fig["values"]
    columns = min(fig.get("columns", len(values)), len(values))
    tall = size + 14
    names = fig.get("names")
    row = tall + (size + 8 if names else 8)
    gap = 7
    each = min((width - gap * (columns - 1)) / columns,
               max(wide(v, size) for v in values) + 22)
    while columns > 1 and each < max(wide(v, size) for v in values) + 6:
        columns = -(-columns // 2)
        each = min((width - gap * (columns - 1)) / columns,
                   max(wide(v, size) for v in values) + 22)
    left = (width - each * columns - gap * (columns - 1)) / 2
    for i, value in enumerate(values):
        line, place = divmod(i, columns)
        x, y = left + (each + gap) * place, 2 + row * line
        box(scene, "card_%d" % i, x, y, each, tall, FILLS["c"])
        frame(scene, "card_edge_%d" % i, x, y, each, tall)
        scene.label("card_text_%d" % i, (x + each / 2, y + tall / 2), value,
                    size=size)
        if names:
            scene.label("card_name_%d" % i, (
                x + each / 2, y + tall + size * 0.5 + 3), names[i],
                size=size - 1.5)
    return finished(scene, width, 4 + row * -(-len(values) // columns))


def numbered(fig, width, height, size):
    """1, 2, 3 … in rows of ten. A chosen number has a frame and a wash."""
    scene = Scene("statistics")
    each, tall = min(width / 10, 36.0), size + 8
    left = (width - each * 10) / 2
    for i in range(fig["count"]):
        row, column = divmod(i, 10)
        x, y = left + each * column, 2 + tall * row
        if i + 1 in fig["chosen"]:
            box(scene, "chosen_%d" % (i + 1), x + 2, y, each - 4, tall - 1,
                FILLS["b"])
            frame(scene, "chosen_edge_%d" % (i + 1), x + 2, y, each - 4,
                  tall - 1, "angle")
        scene.label("item_%d" % (i + 1), (x + each / 2, y + tall / 2 - 0.5),
                    i + 1, size=size)
    return finished(scene, width, 4 + tall * -(-fig["count"] // 10))


def dots(fig, width, height, size):
    """One dot for each observation. Equal steps up, so stacks compare."""
    scene = Scene("statistics")
    labels, step = fig["labels"], max(13.0, size + 3)
    space = min((width - 20) / len(labels), 74)
    left = (width - space * len(labels)) / 2
    base = 6 + step * fig["room"]
    for i, (label, count) in enumerate(zip(labels, fig["counts"])):
        x = left + space * (i + 0.5)
        for k in range(count):
            scene.circle("dot_%d_%d" % (i, k), (x, base - step * (k + 0.5)),
                         step * 0.36, "centre")
        scene.line("tick_%d" % i, (x, base), (x, base + 5), "construction")
        scene.label("number_%d" % i, (x, base + size * 0.5 + 9), label,
                    size=size)
    scene.line("base", (left, base), (left + space * len(labels), base),
               "boundary")
    scene.label("title", (width / 2, base + size * 1.5 + 15), fig["title"],
                size=size)
    return finished(scene, width, base + size * 2 + 19)


def pictogram(fig, width, height, size):
    """Equal symbols. Part of a symbol is filled across its width."""
    scene = Scene("statistics")
    rows = fig["rows"]
    most = max([-(-size_ // 1) for _, size_ in rows if size_] + [
        8 if any(s is None for _, s in rows) else 1])
    left = max(wide(label, size) for label, _ in rows) + 14
    symbol = min(24.0, (width - left - 4) / most - 5)
    row = symbol + 12
    y = 2
    for r, (label, amount) in enumerate(rows):
        scene.label("row_%d" % r, (left - 8, y + symbol / 2), label,
                    anchor="end", size=size)
        amount = amount or 0
        k = 0
        while amount > k + 1e-9:
            part = min(1.0, amount - k)
            x = left + (symbol + 5) * k
            box(scene, "symbol_%d_%d" % (r, k), x, y, symbol * part, symbol,
                "#8fbca6")
            if part < 1:
                frame(scene, "rest_%d_%d" % (r, k), x, y, symbol, symbol,
                      "guide")
            frame(scene, "symbol_edge_%d_%d" % (r, k), x, y, symbol * part,
                  symbol)
            k += 1
        y += row
        scene.line("under_%d" % r, (2, y - 6), (width - 2, y - 6), "grid")
    if fig.get("key"):
        x = left
        box(scene, "key", x, y, symbol, symbol, "#8fbca6")
        frame(scene, "key_edge", x, y, symbol, symbol)
        scene.label("key_text", (x + symbol + 7, y + symbol / 2),
                    "= " + fig["key"], anchor="start", size=size)
        y += row
    return finished(scene, width, y - 4)


def tiles(fig, width, height, size):
    """Rectangles made from equal square tiles, standing on one line."""
    scene = Scene("statistics")
    shapes = fig["shapes"]
    gap = 40
    side = min(18.0, (width - 20 - gap * (len(shapes) - 1)) / sum(
        w for _, w, _ in shapes))
    x = (width - side * sum(w for _, w, _ in shapes)
         - gap * (len(shapes) - 1)) / 2
    base = 4 + side * max(h for _, _, h in shapes)
    for s, (name, across, up) in enumerate(shapes):
        for i in range(across * up):
            row, column = divmod(i, across)
            left, top = x + side * column, base - side * (row + 1)
            box(scene, "tile_%d_%d" % (s, i), left, top, side, side,
                FILLS["ab"[s % 2]])
            frame(scene, "tile_edge_%d_%d" % (s, i), left, top, side, side)
        scene.label("shape_%d" % s, (x + side * across / 2,
                                     base + size * 0.5 + 7), name, size=size)
        x += side * across + gap
    return finished(scene, width, base + size + 12)


def stem(fig, width, height, size):
    """Digits line up on each side of the rule, smallest nearest the stem."""
    scene = Scene("statistics")
    blank, names = fig.get("blank"), fig.get("names")
    size += 1
    row = 24.0 if blank else size + 8
    pitch = size + 5
    left = fig.get("left") or []
    most = [max([len(r) for r in side] or [0]) for side in (left,
                                                            fig["leaves"])]
    middle = 2 * pitch                       # the column of stems
    need = pitch * sum(most) + middle * (1.5 if left else 1)
    start = 20.0 if blank else max(4.0, (width - need) / 2)
    a = start + pitch * most[0] + (middle / 2 if left else 0)
    b = a + middle * (1 if left else 0.8)
    top = size + 12 if names else 4.0
    foot = top + row * len(fig["stems"])
    if left:
        scene.line("rule_left", (a, top), (a, foot), "boundary")
    scene.line("rule", (b, top), (b, foot), "boundary")
    for r, digit in enumerate(fig["stems"]):
        y = top + row * (r + 0.5)
        scene.label("stem_%d" % r, ((a + b) / 2, y), digit, size=size)
        for k, leaf in enumerate(fig["leaves"][r]):
            scene.label("leaf_%d_%d" % (r, k), (b + pitch * (k + 0.8), y),
                        leaf, size=size)
        for k, leaf in enumerate(left[r] if left else ()):
            scene.label("left_%d_%d" % (r, k), (a - pitch * (k + 0.8), y),
                        leaf, size=size)
        if blank:
            scene.line("write_%d" % r, (start, top + row * (r + 1)),
                       (width - 8, top + row * (r + 1)), "grid")
    if names:
        scene.label("name_0", (a - 8, size * 0.5 + 3), names[0],
                    anchor="end", size=size)
        scene.label("name_1", (b + 8, size * 0.5 + 3), names[1],
                    anchor="start", size=size)
    y = foot + size * 0.5 + 9
    if blank:
        scene.label("key", (start, y + 6), "Key:", anchor="start", size=size)
        scene.line("key_line", (start + 32, y + 12), (width - 8, y + 12),
                   "grid")
        y += 16
    for k, text in enumerate(fig["keys"]):
        scene.label("key_%d" % k, (width / 2, y), text, size=size)
        y += size + 5
    return finished(scene, width, y)


# ---- Pie charts ------------------------------------------------------

def rim(centre, radius, turn):
    """A point on a circle, turn degrees clockwise from the top."""
    angle = radians(turn)
    return centre[0] + radius * sin(angle), centre[1] - radius * cos(angle)


def fits(spot, half, centre, radius, start, degrees):
    """Whether a label lies inside its sector, clear of the edges."""
    for dx in (-half[0], 0, half[0]):
        for dy in (-half[1], half[1]):
            x, y = spot[0] + dx - centre[0], centre[1] - spot[1] - dy
            if hypot(x, y) > radius - 4:
                return False
            for edge, way in ((start, 1), (start + degrees, -1)):
                angle = radians(edge)
                beyond = way * (x * cos(angle) - y * sin(angle))
                along = x * sin(angle) + y * cos(angle)
                if beyond < 3 and (degrees <= 180 or along > 0):
                    return False
    return True


def half_size(lines, size):
    return max(wide(t, size) for t in lines) / 2, len(lines) * size * 0.6


def inside(lines, centre, radius, start, degrees, size):
    """Where a label fits in its sector, or None."""
    for part in (0.62, 0.56, 0.68, 0.5, 0.74):
        trial = rim(centre, radius * part, start + degrees / 2)
        if fits(trial, half_size(lines, size), centre, radius, start,
                degrees):
            return trial
    return None


def words_of(sector):
    return [line for line in (sector[0], sector[2]) if line]


def outside(charts, radius, size):
    """The width of the longest label that will not fit in its sector."""
    widest = 0
    for one in charts:
        start = 0.0
        for sector in one["sectors"]:
            lines = words_of(sector)
            if lines and inside(lines, (0, 0), radius, start, sector[1],
                                size) is None:
                widest = max(widest, 2 * half_size(lines, size)[0])
            start += sector[1]
    return widest


def sector_label(scene, name, lines, centre, radius, start, degrees, size):
    """Inside the sector when there is room, or outside with a short line."""
    if not lines:
        return
    middle, anchor = start + degrees / 2, "middle"
    spot = inside(lines, centre, radius, start, degrees, size)
    if spot is None:
        scene.line("leader_" + name, rim(centre, radius - 5, middle),
                   rim(centre, radius + 7, middle), "construction")
        x, y = rim(centre, radius + 11, middle)
        across, down = sin(radians(middle)), -cos(radians(middle))
        if abs(across) > 0.35:
            anchor = "start" if across > 0 else "end"
        spot = x, y + down * half_size(lines, size)[1]
    for k, text in enumerate(lines):
        scene.label("sector_%s_%d" % (name, k), (
            spot[0], spot[1] + (k - (len(lines) - 1) / 2) * size * 1.2),
            text, anchor=anchor, size=size)


def one_pie(scene, p, fig, centre, radius, size):
    start = 0.0
    sectors = fig["sectors"]
    each = 360.0 / fig["slices"] if fig["slices"] else 0
    for i, (name, degrees, note) in enumerate(sectors):
        a, b = rim(centre, radius, start), rim(centre, radius,
                                               start + degrees)
        scene.add("sector_fill_%d_%d" % (p, i), "area", "fill",
                  colour=SECTORS[i % len(SECTORS)], commands=[
                      ["M", *centre], ["L", *a],
                      ["A", radius, radius, 0, int(degrees > 180), 1, *b],
                      ["Z"]])
        start += degrees
    scene.circle("rim_%d" % p, centre, radius, "boundary")
    turns, start = [0.0], 0.0
    for _, degrees, _ in sectors:
        start += degrees
        if start < 360 - 1e-6:
            turns.append(start)
    turns += [each * i for i in range(1, fig["slices"])]
    for i, turn in enumerate(turns):
        scene.line("ray_%d_%d" % (p, i), centre, rim(centre, radius, turn),
                   "boundary")
    scene.circle("centre_%d" % p, centre, 1.8, "centre")
    start = 0.0
    for i, sector in enumerate(sectors):
        sector_label(scene, "%d_%d" % (p, i), words_of(sector), centre,
                     radius, start, sector[1], size)
        start += sector[1]


def pies(fig, width, height, size):
    """Equal circles, side by side or one under another in a narrow space."""
    scene = Scene("statistics")
    charts = fig["pies"]
    along = len(charts) if width > 300 else 1
    if fig.get("true") and width >= 2 * TRUE_RADIUS + 2:
        radius = TRUE_RADIUS
    else:
        radius = 80.0 if width > 300 else 60.0
        beside = outside(charts, radius, size)
        if beside and along == 1:          # leave room for it at the side
            radius = min(radius, width / 2 - 12 - beside)
    edge = size * 2 + 14 if outside(charts, radius, size) else 6
    head = size + 10 if any(c["title"] for c in charts) else 0
    tall = 2 * (radius + edge) + head
    for p, one in enumerate(charts):
        row, column = divmod(p, along)
        x = width / 2 + (column - (along - 1) / 2) * min(width / along, 230)
        y = tall * row + head
        if one["title"]:
            scene.label("title_%d" % p, (x, tall * row + size * 0.5 + 3),
                        one["title"], size=size)
        one_pie(scene, p, one, (x, y + edge + radius), radius, size)
    return finished(scene, width, tall * -(-len(charts) // along))


STUDIES = {"chart": chart, "cards": cards, "dots": dots,
           "pictogram": pictogram, "stem": stem, "pies": pies,
           "numbered": numbered, "tiles": tiles, "boxes": boxes}


def build(fig, width, height, size):
    return STUDIES[fig["study"]](fig, width, height, size)

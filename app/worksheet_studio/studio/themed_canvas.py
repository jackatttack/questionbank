"""A Canvas that takes its colours from a theme.

Role: present · Part of: worksheet_studio/theme

    c = ThemedCanvas(hand, colours, front=True)
    c.lay(27, 162, 546, 416, BOARD)       a flat area, under all the ink
    c.on("orange", x, y)                  a role, in the shade for that place

It is the same pen as card_ink.Canvas, so every teaching kit draws on it
unchanged. Three things differ:

    a colour that a kit names becomes the theme's, for what is underneath
    flat areas, tabs and pale panels are part of the paper, so that in
    GoodNotes a lasso picks up the maths and leaves them behind
    paper-coloured shapes rub out what they cover, where the ordinary canvas
    paints over it. Nothing invisible is left to be picked up
"""
from math import ceil, dist

from goodink import Stroke
from goodink.paper import build_pdf

from . import chalk_pen
from .card_ink import INK, SIZE, Canvas, rgb
from .theme import BOARD, COLOURED, MEANS, PAPER, lightness

LETTER = 40                  # a stroke smaller than this is writing
SHEET = 20000                # a paper-coloured box this big is a sheet of paper
PALE = .78                   # a box lighter than this is a panel, not a shape


def fill_pdf(colour, x, y, wide, high, tall):
    return "%.4f %.4f %.4f rg %.2f %.2f %.2f %.2f re f" % (
        *rgb(colour.lstrip("#")), x, tall - y - high, wide, high)


def clear_of(stroke, within):
    """Whether a stroke is nowhere near (left, top, right, bottom)."""
    left, top, right, bottom = within
    across, down = zip(*stroke.points)
    return (max(across) < left or min(across) > right
            or max(down) < top or min(down) > bottom)


def cut(strokes, inside, closest=.5, within=None):
    """The strokes without the parts that inside(x, y) says are covered.
    within is a box round all of that, which saves looking at most strokes."""
    kept = []
    for stroke in strokes:
        if within and clear_of(stroke, within):
            kept.append(stroke)
            continue
        runs, run, touched = [], [], False
        points = stroke.points
        for i, point in enumerate(points):
            steps = 1
            if i:
                steps = max(1, ceil(dist(points[i - 1], point) / closest))
            for n in range(1, steps + 1):
                place = point if n == steps else tuple(
                    a + (b - a) * n / steps for a, b in zip(points[i - 1], point))
                if inside(*place):
                    touched = True
                    if len(run) > 1:
                        runs.append(run)
                    run = []
                else:
                    run.append(place)
        if not touched:
            kept.append(stroke)
            continue
        runs += [run] if len(run) > 1 else []
        kept += [Stroke(run, stroke.width, stroke.colour) for run in runs]
    return kept


def paper(tone):
    """Whether an older drawing means its own paper by this colour."""
    return MEANS.get(tone.lstrip("#").lower()) == "paper"


class ThemedCanvas(Canvas):

    def __init__(self, hand, colours, front=False, named=(), size=SIZE,
                 reworded=()):
        """named is the colours that a card's question names. reworded is
        ((older words, words for the colours here), ...)."""
        self.reworded = reworded
        self.colours, self.named = colours, named
        self.front = front
        self.surface = colours.theme.cards
        self.flats = []
        super().__init__(hand, size=size, band=None)
        self.ground = rgb(colours.under(self.surface).lstrip("#"))
        self.page.ground = self.ground
        self.settle()

    # The paper

    def lay(self, x, y, wide, high, surface, colour=None):
        """A flat area of paper. colour is a shade of it, for a panel."""
        colour = (colour or self.colours.under(surface)).lstrip("#")
        self.flats.append((x, y, wide, high, surface, colour))
        self.settle()

    def settle(self):
        self.background = "\n".join(
            fill_pdf(colour, x, y, wide, high, self.size[1])
            for x, y, wide, high, _, colour in self.flats)
        self.page.paper = build_pdf(self.size, self.background, self.ground)

    def sheet(self):
        wide, high = self.size
        return ['<path fill="#%s" d="M%.1f %.1fh%.1fv%.1fh-%.1fz"/>'
                % (colour, x * 10, y * 10, w * 10, h * 10, w * 10)
                for x, y, w, h, _, colour in [
                    (0, 0, wide, high, None,
                     self.colours.under(self.surface).lstrip("#")), *self.flats]]

    def under(self, x, y):
        """What is at this place: paper, the board, or the area's colour."""
        for left, top, wide, high, surface, _ in reversed(self.flats):
            if left <= x <= left + wide and top <= y <= top + high:
                return surface
        return self.surface

    # Colours

    @property
    def third(self):
        """For a kit's third quantity, which older drawings leave in ink."""
        return self.colours.role("sky", self.surface)

    def on(self, role, x, y):
        return self.plain(self.colours.role(role, self.under(x, y)))

    def plain(self, tone):
        """A front has no accents, so that turning it can add them. A colour
        that its question names stays."""
        theme = self.colours.theme
        shades = theme.on_dark
        accents = {"": theme.emphasis, "sky": shades.sky, "green": shades.green,
                   "orange": shades.orange}
        if self.front and any(tone == shade.lstrip("#").lower()
                              and name not in self.named
                              for name, shade in accents.items()):
            return type(tone)(theme.given.lstrip("#").lower())
        return tone

    def pick(self, colour, x, y, panel=False):
        return self.plain(
            self.colours.tone(colour, self.under(x, y), self.named, panel))

    # The pen

    def path(self, points, colour, width=1.7):
        xs, ys = zip(*points)
        middle = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        super().path(points, self.pick(colour, *middle), width)

    def loose(self, points, colour, width=1.7):
        self.path(chalk_pen.drifted(points, self.colours.theme.pen,
                                    self.size[0]), colour, width)

    def text(self, x, y, value, size, colour=INK, room=530, bold=False):
        for older, newer in self.reworded:
            value = str(value).replace(older, newer)
        super().text(x, y, value, size, self.pick(colour, x, y), room, bold)

    def rub(self, inside, within=None):
        self.page.strokes[:] = cut(self.page.strokes, inside, within=within)

    def box(self, x, y, width, height, colour):
        def covers(u, v):
            return x <= u <= x + width and y <= v <= y + height
        middle = x + width / 2, y + height / 2
        surface = self.under(*middle)
        tone = self.pick(colour, *middle)
        if (surface == COLOURED and width * height > SHEET
                and tone == self.colours.role("paper", COLOURED)):
            return None                  # a card is not a sheet of paper
        if surface == COLOURED and not self.front and paper(colour):
            self.rub(covers, (x, y, x + width, y + height))
            return None                  # a gap in a line, for a number
        # On a front no bar or tile stands out from the others.
        pale = lightness(colour) > PALE or (
            self.front and tone == self.colours.theme.given.lstrip("#").lower()
            and MEANS.get(colour.lstrip("#").lower()) == "emphasis")
        if pale:
            self.rub(covers, (x, y, x + width, y + height))
            tone = self.pick(colour, *middle, panel=True)
            if tone != self.colours.under(surface).lstrip("#"):
                self.lay(x, y, width, height, surface, tone)
            return None
        return super().box(x, y, width, height, tone)

    def move(self, across, up, right, down, top, bottom):
        """Move and scale what is between two heights, ink and paper alike.
        A letter keeps its shape when a picture is stretched."""
        def inside(ys):
            return min(ys) > top and max(ys) < bottom

        def place(x, y):
            return x * across + right, y * up + down
        moved = []
        for i, stroke in enumerate(self.page.strokes):
            xs, ys = zip(*stroke.points)
            if not inside(ys):
                continue
            moved.append(i)
            if max(max(xs) - min(xs), max(ys) - min(ys)) < LETTER:
                x, y = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
                (u, v), size = place(x, y), min(across, up)
                points = [(u + (a - x) * size, v + (b - y) * size)
                          for a, b in stroke.points]
            else:
                points = [place(*point) for point in stroke.points]
            self.page.strokes[i] = Stroke(points, stroke.width, stroke.colour)
        self.flats = [
            (*place(x, y), w * across, h * up, *rest)
            if inside((y, y + h)) else (x, y, w, h, *rest)
            for x, y, w, h, *rest in self.flats]
        self.settle()
        return moved

    def lower(self, moved, highest, start, end):
        """Put the row of writing that now reaches above highest at start. False
        when it would go past end."""
        def high(i):
            ys = [y for _, y in self.page.strokes[i].points]
            return min(ys), max(ys)
        over = [i for i in moved if high(i)[0] < highest]
        if not over:
            return True
        foot = max(high(i)[1] for i in over)
        row = [i for i in moved if high(i)[1] <= foot + 16]
        top = min(high(i)[0] for i in row)
        if start + foot + 16 - top > end or max(
                high(i)[1] - high(i)[0] for i in row) > 90:
            return False
        for i in row:
            stroke = self.page.strokes[i]
            self.page.strokes[i] = Stroke(
                [(x, y + start - top) for x, y in stroke.points],
                stroke.width, stroke.colour)
        return True

    def circle(self, x, y, radius, colour, fill=None, width=1.8):
        # A ring filled with paper is empty, whatever it now lies on. A tree's
        # letters, and an open end on a number line, need that.
        if fill and (self.pick(fill, x, y) == self.colours.under(
                self.under(x, y)).lstrip("#")
                or paper(fill) and not paper(colour)):
            self.rub(lambda u, v: dist((x, y), (u, v)) < radius)
            fill = None
        super().circle(x, y, radius, colour, fill, width)

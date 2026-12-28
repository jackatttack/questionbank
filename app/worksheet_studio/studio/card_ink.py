"""Write editable teaching pages directly with GoodInk.

Role: present · Part of: worksheet_studio/teaching_cards

Canvas is the paper and the pen: lines, boxes, circles and written maths.
card_kit.py has the teaching pictures that are drawn with it. A canvas can
be any size, so the same pictures work on a card or inside a worksheet.

Coordinates are points from the top left. Text is centred in a reserved
width. Only two flat paper colours live outside the strokes. Draw a solid
shape in a single pen movement so its fill can be selected as one object.
"""
from math import ceil, cos, pi, sin

from goodink import Page, Stroke, write_text
from goodink.paper import build_pdf


SIZE = (600, 840)
BLUE = "23566f"
PAPER = "fffef8"
GOLD = "ffd79c"
GREEN = "126958"
RED = "a3462c"
INK = "193c41"
FOREST = "174e42"         # Algebra's board. Number and Geometry use BLUE
MINT = "dfefe6"


def rgb(code):
    return tuple(value / 255 for value in bytes.fromhex(code))


def paper_band(top, board=BLUE, size=SIZE):
    return "%.4f %.4f %.4f rg 0 0 %d %d re f" % (
        *rgb(board), size[0], size[1] - top)


class Canvas:
    def __init__(self, hand, front=False, band=650, board=BLUE, size=SIZE):
        """board is the colour of a front, and of the band under a back.
        Choose it here: the saved paper is made now and cannot change.
        band=None leaves the band out."""
        self.hand, self.size = hand, size
        band = size[1] if band is None else band
        self.ground = rgb(board if front else PAPER)
        self.flat = (board, 0) if front else (board, band)
        self.background = "" if front else paper_band(band, board, size)
        self.page = Page(build_pdf(size, self.background, self.ground),
                         size, ground=self.ground)

    def sheet(self):
        """The paper under the ink, as SVG in tenths of a point."""
        board, top = self.flat
        wide, high = (part * 10 for part in self.size)
        return ['<path fill="#%s" d="M0 0H%dV%dH0z"/>' % (PAPER, wide, high),
                '<path fill="#%s" d="M0 %dH%dV%dH0z"/>'
                % (board, top * 10, wide, high)]

    def svg(self):
        """The same page as a picture, for a PDF. Tenths of a point."""
        wide, high = (part * 10 for part in self.size)
        parts = ['<svg xmlns="http://www.w3.org/2000/svg" '
                 'viewBox="0 0 %d %d">' % (wide, high),
                 *self.sheet(),
                 '<g fill="none" stroke-linecap="round" '
                 'stroke-linejoin="round">']
        for stroke in self.page.strokes:
            points = [(round(x * 10), round(y * 10)) for x, y in stroke.points]
            steps = ["%d %d" % (x - a, y - b) for (a, b), (x, y)
                     in zip(points, points[1:]) if (a, b) != (x, y)]
            parts.append('<path stroke="#%02x%02x%02x" stroke-width="%.1f" '
                         'd="M%d %dl%s"/>' % (
                             *(round(part * 255) for part in stroke.colour),
                             stroke.width * 10, *points[0],
                             " ".join(steps or ["0 1"])))
        return "".join(parts) + "</g></svg>"

    def path(self, points, colour, width=1.7):
        self.page.strokes.append(Stroke(points, width, rgb(colour)))

    def line(self, x, y, end_x, end_y, colour, width=1.7):
        self.path([(x, y), (end_x, end_y)], colour, width)

    def loose(self, points, colour, width=1.7):
        """A line that measures nothing: an arrow, or a branch of a tree. It
        is the same as path here. A themed page may give it a chalky drift."""
        self.path(points, colour, width)

    def box(self, x, y, width, height, colour):
        pen = min(3.2, width / 2, height / 2)
        count = max(1, ceil((height - pen) / (pen * 0.76)))
        left, right = x + pen / 2, x + width - pen / 2
        points = []
        for i in range(count + 1):
            row = y + pen / 2 + (height - pen) * i / count
            points.extend([(left, row), (right, row), (right, row)])
            left, right = right, left
        self.path(points, colour, pen)

    def circle(self, x, y, radius, colour, fill=None, width=1.8):
        if fill:
            # Spiral inwards with overlapping turns and a closed outer rim.
            turns = radius / 2.1
            count = ceil(turns * 40)
            points = []
            for i in range(count + 1):
                angle = 2 * pi * i / 40
                r = (radius - 1.2) * (1 - max(0, i - 40) / (count - 40))
                points.append((x + r * cos(angle), y + r * sin(angle)))
            self.path(points, fill, 3.2)
        rim = [(x + radius * cos(pi * i / 60), y + radius * sin(pi * i / 60))
               for i in range(121)]
        self.path(rim, colour, width)

    def text(self, x, y, value, size, colour=INK, room=530, bold=False):
        """Fit actual pen bounds, including powers, in the given width."""
        sample = Page()
        _, missing = write_text(sample, str(value), 0, 0, self.hand, size=10,
                                colour=rgb(colour), right=10000, seed=int(x + 31*y))
        if missing or not sample.strokes:
            raise ValueError("Cannot draw %r, missing %s" % (value, missing))
        xs, ys = zip(*(point for s in sample.strokes for point in s.points))
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        scale = min(size / 10, (room - 2) / max(1, max(xs) - min(xs)))
        pen = max(0.85, scale * (1.55 if bold else 1.12))
        for stroke in sample.strokes:
            points = [(x + (u - cx) * scale, y + (v - cy) * scale)
                      for u, v in stroke.points]
            self.page.strokes.append(Stroke(points, pen * stroke.width / 1.3,
                                            stroke.colour))

    def measure(self, value, size):
        """How wide text() would write this, with room to spare."""
        sample = Page()
        write_text(sample, str(value), 0, 0, self.hand, size=10, right=10000,
                   seed=0)
        across = [point[0] for s in sample.strokes for point in s.points]
        return (max(across) - min(across)) * size / 10 if across else 0

    def fraction(self, x, y, a, b, size, colour, width):
        self.text(x, y - size * .85, a, size, colour, width)
        self.line(x - width / 2, y, x + width / 2, y, colour, max(2, size * .08))
        self.text(x, y + size * .85, b, size, colour, width)

    def radical(self, x, y, value, width, size, colour):
        self.text(x, y, value, size, colour, width)
        left = x - width / 2
        corners = [(left + f * size, y + g * size)
                   for f, g in [(-.85, 0), (-.67, -.08), (-.42, .6), (-.1, -.82)]]
        corners.append((x + width / 2 + 2, y - .82 * size))
        self.path([point for point in corners for _ in range(2)], colour, size * .08)

"""Strokes and pages, and how a stroke becomes a GoodNotes ink record.

Role: contracts, clean · Part of: goodink/ink · Pure

Everything outside this file works in PDF points: 72 to the inch, (0, 0) at
the top left of the page, y going down. GoodNotes' own units stay in here.

    stroke_records(stroke, maker)   Stroke -> the bytes of one ink stroke
    clipboard_ink(strokes, maker)   strokes -> what GoodNotes puts on the clipboard
    read_strokes(data)              a page's ink bytes -> [Stroke]
"""
import math
import random
import time
import uuid

from . import codec

A4 = (595.28, 841.89)

# ---- Rules (do not tune) -------------------------------------------------
# Measured from files GoodNotes wrote. Changing one makes ink vanish or land
# in the wrong place.

UNITS = 132 / 72          # GoodNotes page units in one PDF point
WIDTH_UNITS = 2.0         # pen widths use a different scale: 2 in one point
SCHEMA = 24
ELEMENT_TAG = 5381
BALL_PEN = 'vuA(v)A(S(uu))A(S(uuuu))vA(f)'
FOUNTAIN_PEN = 'vA(v)A(u)A(u)A(v)A(v)A(u)A(u)A(u)A(u)A(v)'
WIDE_FOUNTAIN_PEN = 'vu' + FOUNTAIN_PEN[1:]
PENCIL = 'vuA(v)A(S(uuuuu))A(S(uuuuuuuuuuu))'


class Stroke:
    """One pen movement: points [(x, y), ...], a width and a colour."""

    def __init__(self, points, width=1.2, colour=(0, 0, 0), highlighter=False):
        self.points = [(float(x), float(y)) for x, y in points]
        self.width = float(width)
        self.colour = tuple(colour[:3])
        self.highlighter = highlighter


class Page:
    """A sheet of paper with ink on it. paper is a name from paper.py, or
    the bytes of a one-page PDF. ground is the paper's own colour."""

    def __init__(self, paper='squared', size=A4, strokes=(), ground=(1, 1, 1)):
        self.paper = paper
        self.ground = tuple(ground)
        self.size = size
        self.strokes = list(strokes)


class Maker:
    """The ids and counters one new document needs. seed makes it repeatable."""

    def __init__(self, seed=None):
        self.random = random.Random(seed)
        self.device = self.random.getrandbits(62) + 1
        self.now = float(int(time.time() * 1000))
        self.sequence = int(self.now)
        self.elements = 0

    def new_id(self):
        number = self.random.getrandbits(128)
        return str(uuid.UUID(int=number, version=4)).upper()

    def page_ids(self):
        """(page id, ink id). GoodNotes links them by the ink id being the
        page id plus one."""
        page = self.new_id()[:-1] + '%X' % self.random.randrange(15)
        return page, page[:-1] + '%X' % (int(page[-1], 16) + 1)

    def clock(self, version=1):
        """GoodNotes' "which edit is newer" stamp."""
        return (codec.field_int(1, version) +
                codec.field_int(2, self.random.getrandbits(32)))

    def next_sequence(self):
        self.sequence += 1
        return self.sequence


# ---- Writing -------------------------------------------------------------


def smooth_segments(points):
    """Join points with curves: [(control x, control y, end x, end y), ...].

    A point given twice in a row is a sharp corner. Elsewhere the curve runs
    through the midpoints between points, so it needs closely spaced points
    to follow a shape exactly (hand.py supplies them).
    """
    segments = []
    for index in range(1, len(points)):
        x, y = points[index]
        if index + 1 < len(points):
            next_x, next_y = points[index + 1]
            segments.append((x, y, (x + next_x) / 2, (y + next_y) / 2))
        else:
            segments.append((x, y, x, y))
    return segments


def ball_pen_geometry(stroke):
    """The compressed shape of a stroke."""
    points = [(x * UNITS, y * UNITS) for x, y in stroke.points]
    if not points:
        raise ValueError('a stroke needs at least one point')
    if any(not math.isfinite(value) for point in points for value in point):
        raise ValueError('a stroke has a point that is not a number')
    if len(set(points)) == 1:           # a dot: GoodNotes hides zero length
        x, y = points[0]
        points = [(x, y), (x + 0.3, y)]
    segments = smooth_segments(points)
    values = [2, stroke.width * WIDTH_UNITS, [0] + [1] * len(segments),
              list(points[0]), [n for row in segments for n in row], 1, []]
    return codec.compress_lz4(codec.pack_tpl(BALL_PEN, values))


def colour_message(rgb, alpha):
    """Colours as GoodNotes writes them: a zero is left out."""
    return b''.join(codec.field_float(number, value)
                    for number, value in enumerate(tuple(rgb) + (alpha,), 1)
                    if value)


def stroke_message(stroke, maker, element, clock):
    """The ink itself, the same in a document and on the clipboard."""
    order = (codec.field_int(1, maker.elements) +
             codec.field_int(2, maker.random.getrandbits(32)))
    alpha = 0.5 if stroke.highlighter else 1.0
    return (codec.field_bytes(1, element) +
            codec.field_bytes(2, ball_pen_geometry(stroke)) +
            codec.field_bytes(4, colour_message(stroke.colour, alpha)) +
            (codec.field_int(5, 1) if stroke.highlighter else b'') +
            codec.field_bytes(6, b'') +
            codec.field_bytes(7, codec.field_bytes(1, order)) +
            codec.field_bytes(9, b'') + codec.field_bytes(15, clock) +
            codec.field_bytes(20, b''))


def stroke_records(stroke, maker):
    """The two records GoodNotes keeps for a stroke: its label, its ink."""
    element, clock = maker.new_id(), maker.clock(2)
    maker.elements += 1
    label = (codec.field_bytes(1, element) + codec.field_bytes(2, clock) +
             codec.field_int(8, maker.device) +
             codec.field_int(9, maker.elements) +
             codec.field_int(14, ELEMENT_TAG) + codec.field_int(16, SCHEMA))
    ink = stroke_message(stroke, maker, element, clock) + codec.field_int(21, SCHEMA)
    return codec.record(label) + codec.record(codec.field_bytes(7, ink))


def clipboard_ink(strokes, maker):
    """The bytes GoodNotes copies: field 1 once for each stroke, holding the
    ink message without its schema number or label (seen on a phone,
    2026-12-25)."""
    out = b''
    for stroke in strokes:
        maker.elements += 1
        message = stroke_message(stroke, maker, maker.new_id(), maker.clock(2))
        out += codec.field_bytes(1, codec.field_bytes(7, message))
    return out


# ---- Reading -------------------------------------------------------------


def _curve_points(start, segments):
    """Points along GoodNotes' curves, a few for each segment."""
    points, (x0, y0) = [start], start
    for index in range(0, len(segments), 4):
        cx, cy, x1, y1 = segments[index:index + 4]
        length = math.hypot(cx - x0, cy - y0) + math.hypot(x1 - cx, y1 - cy)
        steps = max(1, min(12, int(length / 4)))
        for step in range(1, steps + 1):
            t = step / steps
            a, b, c = (1 - t) ** 2, 2 * t * (1 - t), t * t
            points.append((a * x0 + b * cx + c * x1, a * y0 + b * cy + c * y1))
        x0, y0 = x1, y1
    return points


def geometry_points(data):
    """Decode a stroke's shape: (points, width) in PDF points.

    Reads every pen seen so far: ball pen and highlighter, fountain and
    brush pens (their changing width becomes its average), and pencil.
    """
    layout, values = codec.unpack_tpl(codec.decompress_lz4(data))
    if layout in (BALL_PEN, BALL_PEN[:-5]):
        points = _curve_points(tuple(values[3][:2]), values[4]) if values[3] else []
        width = values[1] / WIDTH_UNITS
    elif layout == FOUNTAIN_PEN:
        # Marker pens have longer groups; the flags say how many panels.
        panels = values[1].count(1) or 1
        if len(values[3]) == panels * 6:
            spine = values[2][:3] + values[3]
        elif set(values[1]) - {0, 1}:
            groups = [values[3][i:i + 6] for i in range(0, len(values[3]), 9)]
            spine = values[2][:3] + [n for group in groups for n in group]
        else:
            spine = values[2] + values[3]
        points = list(zip(spine[0::3], spine[1::3]))
        radii = spine[2::3]
        width = 2 * sum(radii) / len(radii) / UNITS if radii else 1.0
    elif layout == WIDE_FOUNTAIN_PEN:
        points, radii = [tuple(values[3][:2])] if values[3] else [], []
        for index in range(0, len(values[4]) - 5, 6):
            x1, y1, x2, y2, r1, r2 = values[4][index:index + 6]
            points += [(x1, y1), (x2, y2)]
            radii += [r1, r2]
        width = 2 * sum(radii) / len(radii) / UNITS if radii else 1.0
    elif layout.startswith(PENCIL):
        points = [tuple(values[3][:2])] if values[3] else []
        for index in range(0, len(values[4]) - 10, 11):
            row = values[4][index:index + 11]
            points += [(row[1], row[2]), (row[6], row[7])]
        width = values[1] / WIDTH_UNITS
    else:
        raise ValueError('a pen this version cannot read: %s' % layout)
    return [(x / UNITS, y / UNITS) for x, y in points], width


def stroke_from_message(fields):
    """A Stroke from the fields of an ink message, or None if it was erased."""
    points, width = geometry_points(fields[2][0])
    if 14 in fields or not points:
        return None
    if fields.get(6, [b''])[0]:         # moved with the lasso
        move = codec.parse_message(fields[6][0])
        dx = move.get(1, [0])[0] / UNITS
        dy = move.get(2, [0])[0] / UNITS
        points = [(x + dx, y + dy) for x, y in points]
    colour = codec.parse_message(fields.get(4, [b''])[0])
    rgb = [colour.get(number, [0.0])[0] for number in (1, 2, 3)]
    return Stroke(points, width, rgb, highlighter=5 in fields)


def read_strokes(data, problems=None):
    """Every live stroke in a page's ink. Strokes that cannot be read are
    described in the problems list, when one is given, and skipped."""
    strokes = []
    for message in codec.split_records(data):
        fields = codec.parse_message(message)
        if list(fields) != [7]:
            continue                    # a label, picture, text box or shape
        try:
            stroke = stroke_from_message(codec.parse_message(fields[7][0]))
        except (ValueError, KeyError) as error:
            if problems is not None:
                problems.append(str(error))
            continue
        if stroke:
            strokes.append(stroke)
    return strokes
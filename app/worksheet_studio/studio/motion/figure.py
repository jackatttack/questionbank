"""Geometry drawn to scale, with angles that can be picked up and carried.

Role: present · Part of: worksheet_studio/motion · Pure

Give points once, as places on the board. Every angle is measured from those
points, and a label that disagrees with the drawing is refused. Directions are
in degrees anticlockwise from the right, as in trigonometry.
"""
from math import atan2, cos, degrees, hypot, radians, sin
from typing import NamedTuple

from studio.card_ink import FOREST, GREEN, PAPER
from studio.card_kit import MINT, PEACH, RUST
from .board import FILM, Bar, Board, Path, Piece, Stroke, between, inks

# ---- Settings (editable) ---------------------------------------------
SIDE = 488              # Middle of the notes beside the figure
ROOM = 370              # Text size times letters, for one note
LETTER, NUMBER = 23, 21 # Sizes of the letters at points and the angles
RADIUS = 34             # Reach of an ordinary angle
CARRY = 14              # Samples for one angle's journey
EDGE = 6                # Degrees between points along a curve
WRONG = .6              # A label may only differ from the drawing by rounding


def begin(hand, height=345):
    """A board whose palette has the tints that these figures use."""
    clip = Board(hand, height)
    halves = ["%02x%02x%02x" % tuple(round(between(int(PAPER[j:j+2], 16), int(tint[j:j+2], 16),
              FILM/255)) for j in (0, 2, 4)) for tint in (MINT, PEACH)]
    clip.palette = inks(True, halves)
    return clip


def note(name, text, y, colour=FOREST, size=26):
    """One line of working beside the figure, small enough to fit there."""
    return {name: Piece(text, SIDE, y, min(size, ROOM//len(text)), colour)}


def on(centre, angle, radius):
    """The place at an angle round a centre."""
    a = radians(angle)
    return centre[0] + radius*cos(a), centre[1] - radius*sin(a)


def heading(a, b):
    return degrees(atan2(a[1]-b[1], b[0]-a[0])) % 360


def mix(a, b, t):
    return between(a[0], b[0], t), between(a[1], b[1], t)


def wedge(name, at, first, size, colour=GREEN, radius=RADIUS):
    """An angle as a coloured slice, so that it can be moved and fitted."""
    steps = max(2, round(abs(size)/EDGE)+1)
    rim = [on(at, first + size*i/(steps-1), radius) for i in range(steps)]
    tint = PEACH if colour == RUST else MINT
    return {name: Path((at, *rim), colour, 2, tint)}


def rim(name, centre, first, size, radius, colour=FOREST, width=2.5):
    """Part of a circle, or all of it. A new one draws itself."""
    steps = max(2, round(abs(size)/EDGE)+1)
    points = tuple(on(centre, first + size*i/(steps-1), radius) for i in range(steps))
    return {name: Path(points, colour, width, "", False)}


def tag(name, text, at, direction, reach, colour=GREEN, size=NUMBER):
    x, y = on(at, direction, reach)
    return {name: Piece(text, x, y, size, colour)}


def line(name, a, b, colour=FOREST, width=2.5, dash=0):
    return {name: Stroke(*a, *b, colour, width, 1, dash)}


def arrow(name, a, b, t=1, colour=RUST, width=3, head=9):
    """A line that has gone t of the way, with its head on the end."""
    (x1, y1), (x, y) = a, mix(a, b, t)
    far = hypot(x-x1, y-y1)
    row = {name: Stroke(x1, y1, x, y, colour, width)}
    if far > 4:
        u, v = (x-x1)/far*head, (y-y1)/far*head
        for key, way in (("a", 1), ("b", -1)):
            row[name+key] = Stroke(x, y, x-u-way*v*.6, y-v+way*u*.6, colour, width)
    return row


def chevron(name, a, b, along=.2, colour=FOREST):
    """The arrow on a line that says it is parallel to another."""
    x, y = mix(a, b, along)
    d = heading(a, b)
    return {name+key: Stroke(x, y, *on((x, y), d+way, 10), colour, 2.5)
            for key, way in (("a", 150), ("b", 210))}


def tick(name, a, b, colour=FOREST):
    """The mark across a side that says it equals another."""
    middle, d = mix(a, b, .5), heading(a, b)
    return {name: Stroke(*on(middle, d+90, 7), *on(middle, d-90, 7), colour, 2.5)}


def square(name, v, toward, other, size=12, colour=FOREST):
    """The mark of a right angle at v, between two of its lines."""
    a, b = on(v, heading(v, toward), size), on(v, heading(v, other), size)
    c = a[0]+b[0]-v[0], a[1]+b[1]-v[1]
    return {name+"1": Stroke(*a, *c, colour, 2), name+"2": Stroke(*c, *b, colour, 2)}


def mirrored(p, a, b, t=1):
    """Fold p over the line through a and b."""
    d = heading(a, b)
    length = (p[0]-a[0])*cos(radians(d)) - (p[1]-a[1])*sin(radians(d))
    foot = on(a, d, length)
    k = cos(radians(180*t))
    return foot[0]+(p[0]-foot[0])*k, foot[1]+(p[1]-foot[1])*k


class Angle:
    """The angle a, v, b. It turns anticlockwise from va to vb unless that is reflex."""

    def __init__(self, a, v, b, reflex=False):
        self.at = v
        self.first = heading(v, a)
        size = (heading(v, b)-self.first) % 360
        self.size = size if (size <= 180.001) != reflex else size-360

    def draw(self, name, text="", colour=GREEN, radius=RADIUS, t=1, reach=0):
        """The slice and its label. A number has to agree with the drawing."""
        if text.endswith("°") and text[:-1].isdigit() and abs(int(text[:-1])-abs(self.size)) > WRONG:
            raise ValueError("%s is drawn as %.1f°" % (text, abs(self.size)))
        row = wedge(name, self.at, self.first, self.size*t, colour, radius)
        if text and t == 1:
            row.update(tag(name+"_", text, self.at, self.first+self.size/2,
                           reach or radius+18, colour))
        return row


def opens(clip, angle, name, text, caption, colour=GREEN, radius=RADIUS, wait=1500, reach=0,
          steps=9):
    """The angle opens from one of its sides."""
    clip.drive(lambda t: angle.draw(name, text, colour, radius, t, reach), caption, steps)
    clip.pause(caption, wait)


def carry(clip, angle, name, to, first, caption, colour=RUST, radius=RADIUS, text="", wait=1300,
          reach=0, steps=CARRY, turn=None):
    """Lift a copy of an angle and set it down at another point.

    first is the direction where its first side has to land. It takes the
    shorter way round unless turn says how many degrees to turn.
    """
    way = turn if turn is not None else (first-angle.first+180) % 360 - 180

    def make(t):
        return wedge(name, mix(angle.at, to, t), angle.first+way*t, angle.size, colour, radius)
    clip.drive(make, caption, steps)
    if text:
        clip.row.update(tag(name+"_", text, to, first+angle.size/2, reach or radius+18, colour))
    clip.pause(caption, wait)


class Over(NamedTuple):
    """A stacked fraction in a line of working."""
    top: str
    bottom: str


def working(clip, name, parts, y, colours=None, size=27, x=SIDE-12, room=242):
    """A line of working from text and fractions, made to fit beside the figure.

    parts are strings, or Over for a fraction. The pieces are name0, name1 and
    so on, and a fraction has a t, an l and a b. colours maps places to inks.
    """
    colours = colours or {}

    def measure(size):
        small = round(size*.86)
        return [max(clip.wide(Piece(t, 0, 0, small)) for t in p)+12 if isinstance(p, Over)
                else clip.wide(Piece(p, 0, 0, size)) for p in parts]
    gap = 6
    while sum(measure(size)) + gap*(len(parts)-1) > room and size > 16:
        size -= 1
    small, widths, row = round(size*.86), measure(size), {}
    edge = x - (sum(widths) + gap*(len(parts)-1))/2
    for i, (part, wide) in enumerate(zip(parts, widths)):
        key, ink, middle = "%s%d" % (name, i), colours.get(i, FOREST), edge + wide/2
        if isinstance(part, Over):
            row[key+"t"] = Piece(part.top, middle, y-small*.8, small, ink)
            row[key+"l"] = Bar(middle, y, wide/2)
            row[key+"b"] = Piece(part.bottom, middle, y+small*.8, small, ink)
        else:
            row[key] = Piece(part, middle, y, size, ink)
        edge += wide + gap
    return row


def laid(clip, items, y, x=SIDE-12, size=28, gap=9, room=236):
    """An equation whose pieces keep their own names, so that they can be moved.

    An item is (name, text), or (name, top, name, bottom) for a fraction.
    """
    def measure(size):
        return [clip.wide(Piece(item[1], 0, 0, size)) if len(item) == 2 else
                max(clip.wide(Piece(t, 0, 0, round(size*.9))) for t in item[1::2]) + 14
                for item in items]
    while sum(measure(size)) + gap*(len(items)-1) > room and size > 16:
        size -= 1
    small, widths, row = round(size*.9), measure(size), {}
    edge = x - (sum(widths) + gap*(len(items)-1))/2
    for i, (item, wide) in enumerate(zip(items, widths)):
        middle = edge + wide/2
        if len(item) == 2:
            row[item[0]] = Piece(item[1], middle, y, size)
        else:
            row[item[0]] = Piece(item[1], middle, y-small*.82, small)
            row["bar%d" % i] = Bar(middle, y, wide/2)
            row[item[2]] = Piece(item[3], middle, y+small*.82, small)
        edge += wide + gap
    return row


def show(clip, name, parts, y, caption, colours=None, wait=2100, size=27, hot=()):
    """Add a line of working and hold it. hot is the places to pick out."""
    clip.row.update(working(clip, name, parts, y, colours, size))
    clip.pause(caption, wait, [name+str(i) for i in hot])


def answer(clip, parts, y, caption, proof="", size=30, foot=322):
    """The last line, on one orange tile that a fraction can sit on."""
    row = working(clip, "answer", parts, y, dict.fromkeys(range(len(parts)), RUST), size)
    ends = [(p.x-(p.half if isinstance(p, Bar) else clip.wide(p)/2),
             p.x+(p.half if isinstance(p, Bar) else clip.wide(p)/2)) for p in row.values()]
    left, right = max(4, min(e[0] for e in ends)-9), min(596, max(e[1] for e in ends)+9)
    tall = 36 if any(isinstance(p, Bar) for p in row.values()) else 23
    clip.row["glow"] = Path(((left, y-tall), (right, y-tall), (right, y+tall), (left, y+tall)),
                            PEACH, 2, PEACH)
    clip.row.update(row)
    clip.finish(caption, proof, y=foot, x=SIDE-12)
    return clip


def beside(name, a, b, text, away, colour=FOREST, size=NUMBER+2, reach=0):
    """The name of a side, on the far side of its line from the point away."""
    reach = reach or 19 + 3*len(text)
    middle = mix(a, b, .5)
    d = heading(a, b) + 90
    one, two = on(middle, d, reach), on(middle, d+180, reach)
    far = max(one, two, key=lambda p: hypot(p[0]-away[0], p[1]-away[1]))
    return {name: Piece(text, *far, size, colour)}


def vector(name, a, b, colour=FOREST, width=3.5, head=9, along=.55):
    """A line with its arrow part of the way along, as vectors are drawn."""
    x, y = mix(a, b, along)
    d = heading(a, b)
    return {name: Stroke(*a, *b, colour, width),
            **{name+k: Stroke(x, y, *on((x, y), d+way, head), colour, 2.5)
               for k, way in (("a", 150), ("b", 210))}}


def column(name, across, up, x, y, colour=FOREST, size=25):
    """A column vector, with brackets that are as thin as the ones on the cards."""
    wide = 13 + 5*max(len(across), len(up))
    return {name+"x": Piece(across, x, y-17, size, colour),
            name+"y": Piece(up, x, y+17, size, colour),
            **{name+k: Path(((x+way*wide, y-32), (x+way*(wide+6), y), (x+way*wide, y+32)),
                            colour, 2.5, "", False) for k, way in (("l", -1), ("r", 1))}}


def compact(row, scale=.76):
    """Shrink a line of algebra to fit in the space beside the figure."""
    edges = [p.x for p in row.values()]
    middle = (min(edges)+max(edges))/2
    return {name: p._replace(x=SIDE-6 + (p.x-middle)*scale, size=round(p.size*scale))
            for name, p in row.items()}


def settle(clip, answer, y, caption, proof="", hot=()):
    """The answer beside the figure, with its check underneath."""
    clip.row.update(note("answer", answer, y, RUST, 32))
    clip.finish(caption, proof, ["answer", *hot], y=min(y+56, 322), x=SIDE)
    return clip

"""Move named pieces between two states on a board of any height.

Role: present · Part of: worksheet_studio/motion · Pure

TOOLS.txt, beside this file, says what every tool here can do.

Use this when one line of working is not enough, for example two equations
to compare or a bracket to expand. Working in moves.py stays the simplest
choice for a single equation.

A row maps names to Piece or Bar. Say what the next row is and which pieces
travel. A piece in both rows glides, one that has gone fades, and a new one
fades in. Everything else stays exactly where it was.
"""
from math import hypot, sin, pi
from typing import NamedTuple

from PIL import Image, ImageDraw
from studio.card_ink import BLUE, FOREST, GREEN, PAPER
from studio.card_kit import MINT, PEACH, RUST, SKY
from .moves import LINE, TICK, Working, smooth
from .signs import ABOVE, ARROW, with_signs

# ---- Settings (editable) ---------------------------------------------
GLIDE = 10          # Samples for one journey.
PINCH = 6           # Samples for a pair becoming one term.
GAP = 13            # Points between neighbouring terms.
SHADES = 11         # Steps from paper to pen. More is smoother but larger.
TOUCH = 5           # Between a number and its letter, when they are two pieces.
FILM = 150          # How solid the fill of a shape is, out of 255.
RESTING = .3        # Strength of an equation that is waiting its turn.

CLEAR = "clear"     # Give this as a height, and glide finds a path past the others.
HOPS = 0, 44, -44, 58, -58, 72, -72     # Heights it may choose from.

# ---- Safety limit -----------------------------------------------------
PIXELS = 24000000   # Samples times area, the limit in MOTION_AUTHORING.


class Piece(NamedTuple):
    text: str
    x: float
    y: float = LINE
    size: int = 32
    colour: str = FOREST


class Bar(NamedTuple):
    x: float
    y: float = LINE
    half: float = 31


class Box(NamedTuple):
    """A tile or one box of a grid. Swap wide and high to turn it on its side."""
    x: float
    y: float
    wide: float
    high: float
    colour: str = MINT


class Slash(NamedTuple):
    """A line through something that cancels. Give a rise to make it long and low."""
    x: float
    y: float
    half: float = 17
    rise: float = 0


class Stroke(NamedTuple):
    """One edge of a figure. A new one draws itself from its first end."""
    x1: float
    y1: float
    x2: float
    y2: float
    colour: str = FOREST
    width: int = 2
    done: float = 1          # How much of it has been drawn
    dash: int = 0            # Length of each dash, or 0 for a solid line


class Path(NamedTuple):
    """A shape or a curve through points. A new curve draws itself."""
    points: tuple
    colour: str = FOREST
    width: float = 3
    fill: str = ""           # A tint that the squares of a grid show through
    closed: bool = True
    done: float = 1
    dash: int = 0


class Arc(NamedTuple):
    """An angle, in Pillow's degrees: clockwise from the right. It opens itself."""
    x: float
    y: float
    radius: float
    first: float
    last: float
    colour: str = FOREST


class Dot(NamedTuple):
    """A counter, or a coin seen from the side when it is hollow and flat."""
    x: float
    y: float
    colour: str = FOREST
    wide: float = 16
    high: float = 16
    hollow: bool = False


class Shade(NamedTuple):
    """A blue tile, for a third kind of term. Use green and orange first."""
    names: list
    colour: str = SKY


class Drawing(NamedTuple):
    """What export needs to know about one authored story."""
    example: tuple           # The whole Card.shows it was drawn for
    make: object             # Takes the handwriting, returns a finished Board
    height: int = 300
    quote: str = ""          # The question, where the page repeats it
    heading: str = "LINEAR EQUATIONS    /    MOVES"
    title: str = "Watch the moves"
    board: str = FOREST      # The colour of the subject's cards


def blend(a, b, t):
    """Every number part of the way from a to b. Colours belong to b."""
    def part(p, q):
        if type(q) in (int, float):
            return between(p, q, t)
        if isinstance(q, tuple) and len(p) == len(q):
            return tuple(part(u, v) for u, v in zip(p, q))
        return q
    return type(b)(*map(part, a, b))


def dashes(points, dash):
    """Cut a line into pieces, or leave it whole."""
    if not dash:
        return [points]
    cuts, pen, left = [], [points[0]], dash
    for a, b in zip(points, points[1:]):
        length = hypot(b[0]-a[0], b[1]-a[1])
        gone = 0
        while length-gone > left:
            gone += left
            at = tuple(between(u, v, gone/length) for u, v in zip(a, b))
            cuts.append(pen + [at] if pen else [])
            pen, left = ([], dash*.7) if pen else ([at], dash)
        left -= length-gone
        if pen:
            pen.append(b)
    return [c for c in cuts + [pen] if len(c) > 1]


def entry(piece):
    """How a line or an angle looks before it has been drawn."""
    if isinstance(piece, Stroke) or isinstance(piece, Path) and not piece.closed:
        return piece._replace(done=0)
    if isinstance(piece, Arc):
        return piece._replace(last=piece.first)


def shade(group):
    return group if isinstance(group, Shade) else (group, MINT)


def between(a, b, t):
    return a + (b-a)*t


def inks(sky=False, extra=()):
    """One fixed palette, with few shades at each edge to keep the file small."""
    colours = [int(ink[j:j+2], 16) for ink in extra for j in (0, 2, 4)]
    papers = [(PAPER, (FOREST, RUST, GREEN)), (PEACH, (RUST,)), (MINT, (FOREST,))]
    for paper, pens in papers + [(SKY, (FOREST,)), (PAPER, (BLUE,))]*sky:
        for pen in pens:
            for i in range(SHADES):
                for j in (0, 2, 4):
                    a, b = int(paper[j:j+2], 16), int(pen[j:j+2], 16)
                    colours.append(round(between(a, b, i/(SHADES-1))))
    # Fill the rest with a pink that nothing is near. Repeats make saving slow.
    for i in range(256 - len(colours)//3):
        colours += (255, i, 255)
    table = Image.new("P", (1, 1))
    table.putpalette(colours)
    return table


class Board(Working):
    def __init__(self, hand, height=300, sky=False):
        """Sky adds the blue inks."""
        super().__init__(hand, {})
        self.sprite = with_signs(self.sprite)
        self.palette = inks(sky)
        self.size = 600, height
        self.drawn = None, None         # The last figure, and its picture
        self.back = None                # A picture behind everything. See grid.py

    def wide(self, piece):
        if isinstance(piece, Bar):
            return 2*piece.half
        return self.sprite(piece.text, piece.size, piece.colour).width - 6

    def beside(self, piece, text, gap=GAP):
        """Place text directly to the right of a piece, on the same line."""
        new = Piece(text, 0, piece.y)
        return new._replace(x=piece.x + self.wide(piece)/2 + gap + self.wide(new)/2)

    def equation(self, left, right, eq=300, y=LINE, sign="="):
        """Lay terms outwards from the equals sign. Each side maps name to text."""
        row = {"eq": Piece(sign, eq, y)}
        for names, way in ((list(left.items())[::-1], -1), (list(right.items()), 1)):
            edge = eq + way*(self.wide(row["eq"])/2 + GAP)
            for name, text in names:
                piece = Piece(text, 0, y)
                half = self.wide(piece)/2
                row[name] = piece._replace(x=edge + way*half)
                edge += way*(2*half + GAP)
        return row

    def line(self, texts, centre=300, y=LINE, gap=GAP, close=(), size=32):
        """Lay terms along one line about a centre. Names in close touch the one before."""
        row, edge = {}, 0
        for name, text in texts.items():
            piece = Piece(text, 0, y, size)
            edge += (TOUCH if name in close else gap) if row else 0
            row[name] = piece._replace(x=edge + self.wide(piece)/2)
            edge += self.wide(piece)
        return {name: p._replace(x=p.x + centre - edge/2) for name, p in row.items()}

    def show(self, caption, row, hot=(), cover=(), faint=(), scale=None, fade=None,
             cool=()):
        """Cover puts one tile behind each group of names, so they stay together."""
        image = self.back.copy() if self.back else Image.new("RGB", self.size, "#"+PAPER)
        pen = ImageDraw.Draw(image)
        for names, tint in map(shade, cover):
            boxes = [(p.x-self.wide(p)/2, p.y, p.x+self.wide(p)/2)
                     for p in (row[name] for name in names)]
            pen.rounded_rectangle((min(b[0] for b in boxes)-7, boxes[0][1]-21,
                                   max(b[2] for b in boxes)+7, boxes[0][1]+21),
                                  6, fill="#"+tint)

        def put(piece, colour, strength, size, tile=None):
            glyph = self.sprite(piece.text, piece.size, colour)
            if size != 1:
                glyph = glyph.resize((max(1, round(glyph.width*size)),
                                      max(1, round(glyph.height*size))), Image.LANCZOS)
            left, top = round(piece.x-glyph.width/2), round(piece.y-glyph.height/2)
            if tile:
                spare = round(ABOVE*size) if "√" in piece.text or ARROW in piece.text else 0
                pen.rounded_rectangle((left-2, top+1+spare, left+glyph.width+2,
                                       top+glyph.height-1-spare), 6, fill="#"+tile)
            if strength != 1:
                glyph = glyph.copy()          # The original is shared by every frame.
                glyph.putalpha(glyph.getchannel("A").point(lambda v: round(v*strength)))
            image.paste(glyph, (left, top), glyph)

        put(Piece(caption, 300, 32, 21), GREEN, 1, 1)
        def tinted(piece, strength):
            ink = piece.colour
            return "#%02x%02x%02x" % tuple(round(between(
                int(PAPER[j:j+2], 16), int(ink[j:j+2], 16), strength)) for j in (0, 2, 4))

        def figure(shapes):
            # Draw large and shrink, so that sloping lines and counters are smooth.
            # Most frames move a label past a still figure, so keep the last one.
            if self.drawn[0] == shapes:
                image.paste(self.drawn[1], (0, 0), self.drawn[1])
                return
            big = Image.new("RGBA", (3*image.width, 3*image.height), "#"+PAPER+"00")
            ink = ImageDraw.Draw(big)
            # Whatever is fading goes underneath, so that it cannot rub out an edge.
            for piece, strength in sorted(shapes, key=lambda pair: pair[1]):
                tint = tinted(piece, strength)
                if isinstance(piece, Path):
                    points = [(3*x, 3*y) for x, y in piece.points]
                    if piece.fill:
                        ink.polygon(points, "#%s%02x" % (piece.fill, round(FILM*strength)))
                    points = (points + points[:1] if piece.closed else
                              points[:max(2, round(piece.done*len(points)))])
                    for part in dashes(points, 3*piece.dash):
                        ink.line(part, tint, round(3*piece.width), joint="curve")
                    q = 1.5*piece.width - .5
                    for x, y in points if piece.closed and not piece.dash else ():
                        ink.ellipse((x-q, y-q, x+q, y+q), tint)
                    continue
                if isinstance(piece, Stroke):
                    end = (between(piece.x1, piece.x2, piece.done),
                           between(piece.y1, piece.y2, piece.done))
                    if piece.done > .01:
                        for part in dashes([(3*piece.x1, 3*piece.y1), (3*end[0], 3*end[1])],
                                           3*piece.dash):
                            ink.line(part, tint, round(3*piece.width))
                        for x, y in ((piece.x1, piece.y1), end) if not piece.dash else ():
                            q = 1.5*piece.width - .5
                            ink.ellipse((3*x-q, 3*y-q, 3*x+q, 3*y+q), tint)
                    continue
                w, h = (piece.radius, piece.radius) if isinstance(piece, Arc) else (
                    piece.wide/2, piece.high/2)
                box = [3*(piece.x-w), 3*(piece.y-h), 3*(piece.x+w), 3*(piece.y+h)]
                if isinstance(piece, Arc):
                    if abs(piece.last-piece.first) > 1:
                        ink.arc(box, *sorted((piece.first, piece.last)), tint, 7)
                elif piece.hollow:
                    ink.ellipse(box, "#"+PAPER, tint, 5)
                else:
                    ink.ellipse(box, tint)
            small = big.resize(image.size, Image.BOX)
            self.drawn = shapes, small
            image.paste(small, (0, 0), small)

        # Boxes, then figures and lines, then terms, so that every term stays readable.
        layers = Box, Path, Stroke, Arc, Dot, Bar, Piece, Slash
        shapes = [(p, (fade or {}).get(n, 1) * (RESTING if n in faint else 1))
                  for kind in (Path, Stroke, Arc, Dot) for n, p in row.items() if isinstance(p,
                                                                                             kind)]
        drawn = not shapes
        for name, piece in sorted(row.items(), key=lambda pair: layers.index(type(pair[1]))):
            if not drawn and not isinstance(piece, Box):
                figure(shapes)
                drawn = True
            if isinstance(piece, (Path, Stroke, Arc, Dot)):
                continue
            strength = (fade or {}).get(name, 1) * (RESTING if name in faint else 1)
            if not isinstance(piece, Piece):
                tint, fill = ("#%02x%02x%02x" % tuple(
                    round(between(int(PAPER[j:j+2], 16), int(ink[j:j+2], 16), strength))
                    for j in (0, 2, 4)) for ink in (FOREST, getattr(piece, "colour", FOREST)))
            if isinstance(piece, Box):
                w, h = piece.wide/2, piece.high/2
                fill = "#"+PAPER if name in faint else fill
                pen.rectangle((piece.x-w, piece.y-h, piece.x+w, piece.y+h), fill, tint, 2)
            elif isinstance(piece, Slash):
                reach = piece.half*strength
                rise = (piece.rise or piece.half)*strength
                if reach > 2 or not piece.rise:
                    pen.line((piece.x-reach, piece.y+rise, piece.x+reach, piece.y-rise),
                             "#"+RUST, 3)
            elif isinstance(piece, Bar):
                if piece.half > 1 and strength > .05:
                    pen.line((piece.x-piece.half, piece.y, piece.x+piece.half, piece.y),
                             tint, 3)
            else:
                tile = PEACH if name in hot else MINT if name in cool else None
                put(piece, RUST if name in hot else piece.colour, strength,
                    (scale or {}).get(name, 1), tile)
        return image

    def add(self, image, ms):
        if (len(self.frames)+1)*image.width*image.height > PIXELS:
            raise ValueError("Reduce the movement or split the story for the phone")
        super().add(image, ms)

    def pause(self, caption, ms=1500, hot=(), cover=(), faint=()):
        self.add(self.show(caption, self.row, hot, cover, faint), ms)

    def glide(self, after, caption, arc=None, start=None, steps=GLIDE, hot=(),
              cover=(), faint=()):
        """Carry pieces to their places in after.

        arc     height of the path for each named traveller, negative to dip,
                or CLEAR to have one chosen
        start   where a new piece comes from, for a copy of something shown
        A traveller changes its text as it passes the equals sign.
        """
        arc, start = dict(arc or {}), start or {}
        for name, height in arc.items():
            if height == CLEAR:
                arc[name] = self.clear(name, after, start)
        for i in range(1, steps):
            t = smooth(i/steps)
            row, fade = {}, {}
            for name in list(self.row) + [n for n in after if n not in self.row]:
                a, b = self.row.get(name), after.get(name)
                if a is None and name in start:
                    a = b._replace(x=start[name].x, y=start[name].y)
                if a is None:
                    a = entry(b)
                if a is None:
                    row[name], fade[name] = b, max(0, 2*t-1)
                elif b is None:
                    row[name], fade[name] = a, max(0, 1-2*t)
                elif isinstance(b, (Path, Stroke, Arc, Bar, Slash)):
                    row[name] = blend(a, b, t)
                elif isinstance(b, (Box, Dot)):
                    row[name] = blend(a, b, t)
                    row[name] = row[name]._replace(y=row[name].y - arc.get(name, 0)*sin(pi*t))
                else:
                    x = between(a.x, b.x, t)
                    changed = t >= .5
                    if name in arc and a.text != b.text:
                        eq = self.equals(name)
                        changed = changed if eq is None else (x-eq)*(b.x-eq) >= 0
                    row[name] = b._replace(
                        text=b.text if changed else a.text, x=x,
                        y=between(a.y, b.y, t) - arc.get(name, 0)*sin(pi*t))
            self.add(self.show(caption, row, hot,
                               [g for g in cover if set(shade(g)[0]) <= set(row)],
                               faint, fade=fade), TICK)
        self.row = after

    def drive(self, make, caption, steps=GLIDE, hot=(), cover=(), wait=0):
        """Draw make(t) for t from 0 to 1, for a journey that is not a straight line.

        make returns the pieces that change. The last ones stay on the board.
        """
        for i in range(1, steps+1):
            t = smooth(i/steps)
            row = {k: v for k, v in {**self.row, **make(t)}.items() if v is not None}
            self.add(self.show(caption, row, hot, cover), TICK)
        self.row = row
        if wait:
            self.pause(caption, wait, hot, cover)

    def clear(self, name, after, start):
        """The lowest hop that keeps a traveller off the other terms."""
        def box(piece, x, y):
            return x-self.wide(piece)/2, y-.42*piece.size, x+self.wide(piece)/2, y+.42*piece.size

        end = after[name]
        begin = self.row.get(name) or start[name]
        others = [(self.row.get(n), after.get(n)) for n in {**self.row, **after}
                  if n != name and isinstance(after.get(n, self.row.get(n)), Piece)]

        def cost(height):
            total = abs(height)*2
            for i in range(1, 12):
                t = smooth(i/12)
                y = between(begin.y, end.y, t) - height*sin(pi*t)
                mine = box(end, between(begin.x, end.x, t), y)
                if mine[1] < 46 or mine[3] > self.size[1]-6:
                    total += 4000                       # Off the board, or on the caption
                for a, b in others:
                    if a is None and t < .5 or b is None and t > .5:
                        continue
                    a, b = a or b, b or a
                    hers = box(b, between(a.x, b.x, t), between(a.y, b.y, t))
                    across = min(mine[2], hers[2]) - max(mine[0], hers[0])
                    down = min(mine[3], hers[3]) - max(mine[1], hers[1])
                    total += max(0, across) * max(0, down)
            return total
        return min(HOPS, key=cost)

    def step(self, caption, after, arc=None, hot=(), cover=(), start=None, before=1300,
             wait=1500, steps=GLIDE, faint=()):
        """Point at something, move it, then hold the result."""
        here = [n for n in hot if n in self.row]
        self.pause(caption, before, here, [g for g in cover if set(shade(g)[0]) <= set(self.row)],
                   faint)
        self.glide(after, caption, arc, start, steps, hot, cover, faint)
        self.pause(caption, wait, [n for n in hot if n in after],
                   [g for g in cover if set(shade(g)[0]) <= set(after)], faint)

    def finish(self, caption, proof="", hot=(), cover=(), y=None, ms=4300, x=300):
        """The last still, with a check along the foot of the board."""
        if proof:
            self.row["proof"] = Piece(proof, x, y or self.size[1]-30, 18, GREEN)
        self.pause(caption, ms, hot, cover)

    def close(self, names, result, after, said, wait=1500):
        """Some pieces become one, and it is held. After holds the result."""
        self.pinch({result: names}, after, said)
        self.pause(said, wait, [result])

    def equals(self, name):
        """The equals sign of the equation that a piece belongs to. See track."""
        prefix = name.rpartition(".")[0]
        eq = self.row.get(prefix + ".eq" if prefix else "eq")
        return eq.x if eq else None

    def centre(self, names):
        places = [(self.row[n].x, self.row[n].y) for n in names]
        return [(min(v)+max(v))/2 for v in zip(*places)]

    def pinch(self, pairs, after, caption, hot=(), faint=(), green=()):
        """Each group closes up as one, then opens as its result.

        pairs maps the result's name to the names that make it. The group
        keeps its order and spacing, so no term is ever drawn over another.
        Tiles are orange, or green for the results named in green.
        """
        going = {name: result for result, names in pairs.items() for name in names}
        for i in range(1, 2*PINCH):
            opening = i >= PINCH
            size = 1 - .55*smooth(min(i, 2*PINCH-i)/PINCH)
            t = smooth(i/(2*PINCH))
            row, scale, fade = {}, {}, {}
            for name in list(self.row) + [n for n in after if n not in self.row]:
                a, b = self.row.get(name), after.get(name)
                if name in going:
                    if opening:
                        continue
                    middle = self.centre(pairs[going[name]])
                    aim = after[going[name]]
                    row[name] = a._replace(
                        x=between(middle[0], aim.x, t)+(a.x-middle[0])*size,
                        y=between(middle[1], aim.y, t)+(a.y-middle[1])*size)
                    if isinstance(a, Bar):
                        row[name] = row[name]._replace(half=a.half*size)
                    if isinstance(a, Box):
                        row[name] = row[name]._replace(wide=a.wide*size, high=a.high*size)
                    scale[name] = size
                elif name in pairs:
                    if opening:
                        middle = self.centre(pairs[name])
                        row[name] = b._replace(x=between(middle[0], b.x, t),
                                               y=between(middle[1], b.y, t))
                        scale[name] = size
                elif a is None:
                    row[name], fade[name] = b, max(0, 2*t-1)
                elif b is None:
                    row[name], fade[name] = a, max(0, 1-2*t)
                elif a == b:
                    row[name] = b
                elif isinstance(b, (Path, Stroke, Arc)):
                    row[name] = blend(a, b, t)
                else:
                    row[name] = b._replace(x=between(a.x, b.x, t), y=between(a.y, b.y, t))
            lit = set(hot) | set(going) | set(pairs)
            cool = {name for name in lit if going.get(name, name) in green}
            self.add(self.show(caption, row, lit - cool, (), faint, scale, fade, cool), TICK)
        self.row = after


    def expand(self, jobs, after, caption, spoken):
        """Send a copy of what is outside to every term, then multiply.

        jobs pairs each outside name with {term name: name of its product}.
        Several brackets can open at once.
        """
        copies, start, pairs = dict(self.row), {}, {}
        for outside, terms in jobs:
            for term, product in terms.items():
                copy, aim = term + "*", self.row[term]
                copies[copy] = Piece(self.row[outside].text, aim.x, aim.y-41)
                start[copy] = self.row[outside]
                pairs[product] = [copy, term]
        self.glide(copies, caption, dict.fromkeys(start, 10), start,
                   hot=[outside for outside, _ in jobs] + list(start))
        self.pause(spoken, 1300, list(start))
        self.pinch(pairs, after, spoken)

    def product(self, outside, term, name, answer, x, caption, said, wait):
        """Drop a copy of each, side by side, then close them up as their product.

        The originals stay above, so the pupil can see what was used.
        """
        sign = Piece("×", x, answer.y)
        text = self.row[outside].text
        first = Piece(text, x-9-self.wide(Piece(text, 0))/2-8, answer.y)
        second = self.beside(sign, self.row[term].text, 8)
        start = {"first*": self.row[outside], "second*": self.row[term]}
        after = {**self.row, "sign*": sign, "first*": first, "second*": second}
        self.pause(caption, 900, [outside, term])
        self.glide(after, caption, {"first*": 0}, start,
                   hot=[outside, term, "first*", "second*"])
        self.pause(caption, wait, ["first*", "second*"])
        after = {k: v for k, v in after.items() if k not in ("sign*", "first*", "second*")}
        after[name] = answer
        self.pinch({name: ["first*", "sign*", "second*"]}, after, said)
        self.pause(said, 1400, [name])

    def under(self, coefficient, number, y=LINE):
        """The row before and after a coefficient goes underneath a number."""
        row = self.equation({"x": "x"}, {"total": number}, 300, y)
        x, total = row["x"], row["total"]
        width = self.wide(Piece(coefficient, 0))
        row["factor"] = Piece(coefficient, x.x-self.wide(x)/2-width/2-3, y)
        half = max(width, self.wide(total))/2 + 9
        return row, dict(row, total=total._replace(y=y-27, x=total.x+6),
                         bar=Bar(total.x+6, y, half),
                         factor=Piece(coefficient, total.x+6, y+27))

    def divide(self, coefficient, number, answer, proof=""):
        """The number in front of x goes underneath, then the fraction closes up.

        Give the three as they are written, for example "− 3", "− 21", "7".
        """
        plain = [int(v.replace("− ", "-")) for v in (coefficient, number, answer)]
        if plain[0]*plain[2] != plain[1]:
            raise ValueError("Check the exact division")
        caption = "Move %s over as a division" % coefficient
        self.row, after = self.under(coefficient, number)
        self.pause(caption, 1400, ["factor"])
        self.glide(after, caption, {"factor": -60}, hot=["factor"])
        self.pause("Simplify the fraction", 1700, ["factor"])
        after = self.equation({"x": "x"}, {"answer": answer})
        self.pinch({"answer": ["total", "bar", "factor"]}, after,
                   "%s ÷ %s = %s" % (number, coefficient, answer))
        if proof:
            self.row["proof"] = Piece(proof, 300, 250, 20, GREEN)
        self.pause("Read the answer", 3800, ["answer"])


def track(name, row):
    """Give each piece of one equation a shared prefix, so that two can be shown."""
    return {name + "." + key: piece for key, piece in row.items()}

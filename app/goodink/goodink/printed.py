"""Turn a printed PDF page into handwriting and hand-drawn lines.

Role: clean, present · Part of: goodink/printed · Pure

    result = ink_items(items, hand)
    result.strokes, result.size, result.missing

items are Letter and Shape records from pdf_page.py, or any part of a page.
Every word is written again in the hand's own letters, fitted to the space
the print used, so fractions, powers and labels stay where they belong.
Drawn lines are ruled, unless WOBBLE is set. Then every line is bent by the
same amount at the same place, so lines that met still meet.

Something painted over something else (a label's white backing, an open
circle on an axis) rubs out what is underneath, as ink cannot hide ink.
"""
import math
import random
import unicodedata
from collections import namedtuple

from .hand import CAPITAL, LETTER_GAP, POWERS, SWAPS, Hand
from .ink import Stroke
from .pdf_page import Letter, is_inside

# ---- Settings (editable) -------------------------------------------------

SCALE = 1.5              # size in GoodNotes compared with the printed card
WOBBLE = 0               # how far drawn lines wander, in points. 0 is a ruler, 0.35 gentle
CAPITAL_SIZE = 0.70      # a handwritten capital compared with the print size
PEN = 0.085              # pen thickness compared with the print size
WORD_AIR = 0.14          # extra space between words, compared with the print size
BOLD = 1.35              # how much thicker a bold word is
HATCH_GAP = 4.6          # space between lines of pale shading
STRONG_HATCH_GAP = 2.8   # the same for strong colours, such as chart bars
WIDEST, TALLEST = 520, 760       # bigger ink is made smaller to fit a page, in points
MARGIN = 6               # empty space kept around the ink, in points

# ---- Rules (do not tune) -------------------------------------------------

WHITE = 0.965            # a fill lighter than this is paper, not shading
SOLID = 8                # a filled shape this small is coloured in fully
CORNER = math.radians(28)
WIDE_ROOT = 0.92       # a root sign wider than this is stretched over a fraction
BRACKETS = ((0.389, 0.495), (0.422, 0.54), (0.458, 0.59), (0.523, 0.715),
            (0.663, 1.04), (0.736, 1.195))   # printed width -> half height
AXIS = 0.25              # height of the middle of = and brackets

Result = namedtuple('Result', 'strokes size missing')


class Mark:
    """A line waiting to be inked, still in the print's own position."""

    def __init__(self, points, width, colour, kind='line'):
        self.points, self.width, self.colour, self.kind = points, width, colour, kind


# ---- Small helpers -------------------------------------------------------

def box_of(lines):
    xs = [x for line in lines for x, _ in line]
    ys = [y for line in lines for _, y in line]
    return min(xs), min(ys), max(xs), max(ys)


def brightness(colour):
    return 0.3 * colour[0] + 0.59 * colour[1] + 0.11 * colour[2]


def deepen(colour):
    """A pale fill's colour, strong enough to see as thin lines."""
    if brightness(colour) < 0.72:
        return colour
    strength = 0.32 / max(0.05, 1 - min(colour))
    return tuple(max(0.0, 1 - (1 - part) * max(1, strength) - 0.12) for part in colour)


def spread(points, gap):
    """The same line with points no further apart than gap."""
    out = [points[0]]
    for a, b in zip(points, points[1:]):
        steps = max(1, math.ceil(math.dist(a, b) / gap))
        out += [(a[0] + (b[0] - a[0]) * n / steps, a[1] + (b[1] - a[1]) * n / steps)
                for n in range(1, steps + 1)]
    return out


def dashes(points, pattern):
    """Cut a line into its dashes."""
    pattern = pattern * 2 if len(pattern) % 2 else pattern
    if sum(pattern) < 0.5:
        return [points]
    out, run, turn, left = [], [points[0]], 0, pattern[0]
    for a, b in zip(points, points[1:]):
        length, done = math.dist(a, b), 0.0
        while length - done > left:
            done += left
            point = (a[0] + (b[0] - a[0]) * done / length,
                     a[1] + (b[1] - a[1]) * done / length)
            if turn % 2 == 0:
                out.append(run + [point])
            run = [point]
            turn += 1
            left = max(0.05, pattern[turn % len(pattern)])
        left -= length - done
        if turn % 2 == 0:
            run.append(b)
    if turn % 2 == 0 and len(run) > 1:
        out.append(run)
    return out


def rub_out(marks, lines):
    """Remove the parts of earlier marks that lie inside a painted shape."""
    left, top, right, bottom = box_of(lines)
    kept = []
    for mark in marks:
        a, b, c, d = box_of([mark.points])
        if c < left or a > right or d < top or b > bottom:
            kept.append(mark)
            continue
        run, cut = [], False
        for point in spread(mark.points, 0.8):
            if is_inside(point, lines):
                cut = True
                if len(run) > 1:
                    kept.append(Mark(run, mark.width, mark.colour, mark.kind))
                run = []
            else:
                run.append(point)
        if not cut:
            kept.append(mark)
        elif len(run) > 1:
            kept.append(Mark(run, mark.width, mark.colour, mark.kind))
    marks[:] = kept


# ---- Shading -------------------------------------------------------------

def hatch(lines, gap, slant=1):
    """Diagonal lines across a shape, each a (start, end) pair."""
    left, top, right, bottom = box_of(lines)
    found = []
    low = left - (bottom if slant > 0 else -top)
    high = right - (top if slant > 0 else -bottom)
    place = low + gap * 0.6
    while place < high:                 # points where x - slant * y = place
        crossings = []
        for line in lines:
            for (x1, y1), (x2, y2) in zip(line, line[1:] + line[:1]):
                a, b = x1 - slant * y1 - place, x2 - slant * y2 - place
                if (a > 0) != (b > 0):
                    t = a / (a - b)
                    crossings.append((y1 + (y2 - y1) * t, x1 + (x2 - x1) * t))
        crossings.sort()
        for (y1, x1), (y2, x2) in zip(crossings[::2], crossings[1::2]):
            if y2 - y1 > 1.2:
                found.append([(x1, y1), (x2, y2)])
        place += gap * 1.414
    return found


def colour_in(lines):
    """One zigzag that covers a small shape, such as a dot or arrowhead."""
    left, top, right, bottom = box_of(lines)
    outline = lines[0]
    points, y, forward = list(outline), top + 0.5, True
    while y < bottom:
        xs = sorted(x1 + (x2 - x1) * (y - y1) / (y2 - y1)
                    for (x1, y1), (x2, y2) in zip(outline, outline[1:] + outline[:1])
                    if (y1 > y) != (y2 > y))
        if len(xs) > 1:
            points += [(xs[0], y), (xs[-1], y)] if forward else [(xs[-1], y), (xs[0], y)]
            forward = not forward
        y += 0.8
    return points


# ---- The writer ----------------------------------------------------------

class Inker:

    def __init__(self, hand, chance, underline_bold):
        self.hand, self.chance = hand, chance
        self.underline_bold = underline_bold
        self.marks, self.missing, self.word_boxes = [], set(), []

    # Shapes

    def shape(self, item, letters):
        if item.fill:
            self.fill(item, letters)
        if item.stroke:
            for line in item.lines:
                pieces = dashes(line, item.dash) if item.dash else [line]
                for piece in pieces:
                    self.marks.append(Mark(piece, max(0.4, item.width), item.stroke))

    def fill(self, item, letters):
        lines = [line for line in item.lines if len(line) > 2]
        if not lines:
            return
        left, top, right, bottom = box_of(lines)
        if item.alpha > 0.95:
            rub_out(self.marks, lines)
        if min(item.fill) > WHITE - 0.03 and brightness(item.fill) > WHITE:
            return
        across, down = right - left, bottom - top
        if min(across, down) < 1.6:             # a filled sliver is a line
            level = across > down
            middle = (left + right) / 2, (top + bottom) / 2
            ends = ([(left, middle[1]), (right, middle[1])] if level
                    else [(middle[0], top), (middle[0], bottom)])
            self.marks.append(Mark(ends, max(0.4, min(across, down)), item.fill))
            return
        if max(across, down) <= SOLID and brightness(item.fill) < 0.8:
            for line in lines:
                self.marks.append(Mark(colour_in([line]), 0.9, item.fill))
            return
        inside = [l for l in letters if left <= l.x <= right and top <= l.y <= bottom
                  and is_inside((l.x + l.advance / 2, l.y - l.size * 0.3), lines)]
        written = sum(l.advance * l.size for l in inside)
        if written > 0.10 * across * down:
            # A panel of words. A plain rectangle is part of a table and has
            # its own lines; a rounded one needs its edge drawn.
            if not item.stroke and any(len(line) > 6 for line in lines):
                for line in lines:
                    self.marks.append(Mark(line, 0.8, deepen(item.fill)))
            return
        strong = brightness(item.fill) < 0.72
        gap = STRONG_HATCH_GAP if strong else HATCH_GAP
        for line in hatch(lines, gap):
            self.marks.append(Mark(line, 0.75 if strong else 0.55,
                                   deepen(item.fill), 'shading'))
        if not item.stroke and max(across, down) > SOLID:
            for line in lines:
                self.marks.append(Mark(line, 0.6, deepen(item.fill)))

    # Letters

    def glyph(self, character, x, y, width, letter, scale=1.0, room=None):
        """Write one character with its left edge at x, squeezed by width."""
        unit = letter.size * CAPITAL_SIZE / CAPITAL * scale
        lines, _ = self.hand.write(character, self.chance)
        pen = letter.size * PEN * scale ** 0.5 * (BOLD if letter.bold else 1)
        for line in lines:
            self.marks.append(Mark(
                [self.turn(letter, x + px * unit * width, y - py * unit) for px, py in line],
                pen, letter.colour, 'writing'))

    @staticmethod
    def turn(letter, x, y):
        """Follow the direction of slanted text."""
        ax, ay = letter.along
        if ay == 0 and ax > 0:
            return x, y
        dx, dy = x - letter.x, y - letter.y
        return letter.x + dx * ax - dy * ay, letter.y + dx * ay + dy * ax

    def spell(self, letter):
        """A printed letter as [(character, scale, raise)]. Joined letters
        such as ft come apart, and ², ₁ and ½ become small digits."""
        out = []
        for part in letter.text:
            way = unicodedata.decomposition(part)
            plain = unicodedata.normalize('NFKC', part)
            if part in POWERS:
                out.append((POWERS[part], 0.6, 0.34))
            elif way.startswith('<sub>'):
                out += [(c, 0.6, -0.14) for c in plain]
            elif way.startswith('<fraction>'):
                top, bottom = plain.split('\u2044')
                out += [(c, 0.55, 0.36) for c in top] + [('/', 0.8, 0)]
                out += [(c, 0.55, -0.05) for c in bottom]
            else:
                out += [(c, 1.0, 0) for c in plain]
        return [(SWAPS.get(c, c), scale, up) for c, scale, up in out]

    def measure(self, letters):
        """(letters as handwriting, their width with no gaps between them)."""
        first = letters[0]
        unit = first.size * CAPITAL_SIZE / CAPITAL
        spelt, natural = [], 0.0
        for letter in letters:
            vector = self.is_vector(letter, len(letters) == 1)
            for character, scale, up in self.spell(letter):
                if character not in self.hand.shapes:
                    if character.strip() and unicodedata.category(character) != 'Cf':
                        self.missing.add(character)
                    continue
                _, wide = self.hand.write(character, self.chance)
                spelt.append((character, scale, up, wide * scale, vector))
                natural += wide * scale * unit
        return spelt, natural

    def word(self, letters):
        """Write a run of touching letters across the space it was printed in."""
        spelt, natural = self.measure(letters)
        if not spelt:
            return
        first = letters[0]
        unit = first.size * CAPITAL_SIZE / CAPITAL
        printed = letters[-1].x + letters[-1].advance - first.x
        gaps = len(spelt) - 1
        usual = natural + gaps * LETTER_GAP * unit
        # Handwriting needs a little more air between words than print does.
        room = printed - (WORD_AIR * first.size if gaps > 0 else 0)
        squeeze = min(1.12, max(0.62, room / usual))
        total = usual * squeeze
        x = first.x + (printed - total) / 2
        if first.advance and len(spelt) > 1:
            x = max(first.x, x)
        self.place(letters, spelt, x, squeeze)

    def place(self, letters, spelt, x, squeeze):
        """Write a measured word with its left edge at x."""
        first = letters[0]
        unit = first.size * CAPITAL_SIZE / CAPITAL
        printed = letters[-1].x + letters[-1].advance - first.x
        for character, scale, up, wide, vector in spelt:
            self.glyph(character, x, first.y - up * first.size, squeeze, first, scale)
            if vector:
                low = first.y + 0.14 * first.size
                self.marks.append(Mark(
                    [(x - 0.5, low), (x + wide * unit * squeeze + 0.5, low)],
                    first.size * PEN, first.colour))
            x += (wide + LETTER_GAP) * unit * squeeze
        self.word_boxes.append([
            self.turn(first, first.x - 1.5, first.y + 0.22 * first.size),
            self.turn(first, first.x + printed + 1.5, first.y + 0.22 * first.size),
            self.turn(first, first.x + printed + 1.5, first.y - 0.76 * first.size),
            self.turn(first, first.x - 1.5, first.y - 0.76 * first.size)])

    def is_vector(self, letter, alone):
        """A vector is printed bold and written underlined."""
        text = letter.text
        if 0x1D400 <= ord(text[0]) <= 0x1D433:
            return True
        return (self.underline_bold and alone and letter.bold
                and len(text) == 1 and text.islower())

    def bracket(self, letter):
        """A bracket printed tall enough to hold a fraction or column."""
        share = letter.advance / letter.size
        for (w1, h1), (w2, h2) in zip(BRACKETS, BRACKETS[1:]):
            if share <= w2 or w2 == BRACKETS[-1][0]:
                half = h1 + (h2 - h1) * (share - w1) / (w2 - w1)
                break
        lines, wide = self.hand.write(letter.text, self.chance)
        _, low, _, high = box_of(lines)
        middle = letter.y - AXIS * letter.size
        across = min(letter.advance * 0.55, letter.size * 0.3)
        left = letter.x + (letter.advance - across) / 2
        for line in lines:
            self.marks.append(Mark(
                [(left + px / wide * across,
                  middle + half * letter.size * (1 - 2 * (py - low) / (high - low)))
                 for px, py in line],
                letter.size * PEN, letter.colour, 'writing'))

    @staticmethod
    def under_root(letter, bar, letters, items):
        """How far down the root's contents reach: one line of writing, or
        two when a fraction is inside. Its own line starts under the bar;
        the line of a fraction with the root on top starts before it."""
        (left, top), (right, _) = sorted(bar.lines[0])
        size = letter.size
        reach = top + size
        for item in items if letter.advance > WIDE_ROOT * size else ():
            if isinstance(item, Letter) or not item.stroke or len(item.lines) != 1:
                continue
            (a, y), (b, y2) = min(item.lines[0]), max(item.lines[0])
            if (len(item.lines[0]) == 2 and abs(y - y2) < 0.01 and a > left - 0.5
                    and b < right + 0.5 and top + 1 < y < top + 1.8 * size):
                reach = y + 1.2 * size
        under = [l.y for l in letters if left - 1 <= l.x <= right and top < l.y < reach]
        return max(under or [top + 0.9 * size])

    def root(self, letter, bar, letters, items):
        """A root sign, joined to its bar when it has one."""
        if bar is None:
            top, low = letter.y - 0.76 * letter.size, letter.y
            end = letter.x + letter.advance
            tail = []
        else:
            (end, top), (finish, _) = sorted(bar.lines[0])
            low = self.under_root(letter, bar, letters, items) + 0.1 * letter.size
            tail = [(finish, top)]
        wide, tall = end - letter.x, low - top
        self.marks.append(Mark(
            [(letter.x + wide * 0.08, top + tall * 0.56), (letter.x + wide * 0.26, top + tall * 0.5),
             (letter.x + wide * 0.52, low), (end, top)] + tail,
            letter.size * PEN, letter.colour, 'sign'))

    def over_arrow(self, letter, letters):
        """The arrow over AB. Print puts it before the letters it covers."""
        end = letter.x
        for other in letters:
            if (other is not letter and other.text != letter.text
                    and abs(other.y - letter.y) < letter.size * 0.6
                    and end - 1 <= other.x <= end + 1.5):
                end = other.x + other.advance
        y = letter.y - 0.62 * letter.size
        tip = letter.size * 0.2
        self.marks.append(Mark([(letter.x, y), (end, y)], letter.size * PEN * 0.8, letter.colour))
        self.marks.append(Mark([(end - tip, y - tip * 0.7), (end, y), (end - tip, y + tip * 0.7)],
                               letter.size * PEN * 0.8, letter.colour))

    def over_dot(self, letter):
        x, y = letter.x - 0.26 * letter.size, letter.y - 0.6 * letter.size
        self.marks.append(Mark([(x, y), (x + 0.2, y + 0.1)], letter.size * 0.12,
                               letter.colour, 'writing'))

    # The whole job

    def settle(self):
        """The words are all known and the shading is not yet trimmed round
        them. whole_page.py uses this moment."""

    def draw(self, items):
        letters = [item for item in items if isinstance(item, Letter)]
        bars, used = {}, set()
        for letter in letters:
            if letter.text == '√':
                bar = self.bar_after(letter, items)
                bars[id(letter)] = bar
                used.add(id(bar))
        waiting = []

        def finish():
            if waiting:
                self.word(list(waiting))
                waiting.clear()

        for item in items:
            if not isinstance(item, Letter):
                finish()
                if id(item) not in used:
                    self.shape(item, letters)
                continue
            special = item.text in '√⃗̇' or (
                item.text in '()[]' and item.advance > 0.41 * item.size)
            if waiting and (special or not self.follows(waiting[-1], item)):
                finish()
            if item.text == '√':
                self.root(item, bars[id(item)], letters, items)
            elif item.text == '⃗':
                self.over_arrow(item, letters)
            elif item.text == '̇':
                self.over_dot(item)
            elif special:
                self.bracket(item)
            else:
                waiting.append(item)
        finish()
        self.settle()
        shading = [mark for mark in self.marks if mark.kind == 'shading']
        if shading:
            for box in self.word_boxes:
                rub_out(shading, [box])
            self.marks = shading + [m for m in self.marks if m.kind != 'shading']

    @staticmethod
    def follows(a, b):
        """Whether b carries on the word a is in."""
        if a.colour != b.colour or a.along != b.along or a.bold != b.bold \
                or abs(a.size - b.size) > 0.01:
            return False
        ax, ay = a.along
        dx, dy = b.x - a.x, b.y - a.y
        gap = dx * ax + dy * ay - a.advance
        return abs(dy * ax - dx * ay) < 0.3 and -0.2 * a.size < gap < 0.12 * a.size

    @staticmethod
    def bar_after(letter, items):
        """The line over a root: the nearest that starts where the sign ends.
        Rows of surds can be close enough for the next row's to fit too."""
        end = letter.x + letter.advance
        # A wide sign is one stretched over a fraction, so its bar is higher.
        highest = (2.6 if letter.advance > WIDE_ROOT * letter.size else 1.2) * letter.size
        found = []
        for item in items:
            if isinstance(item, Letter) or not item.stroke or len(item.lines) != 1:
                continue
            line = item.lines[0]
            away = abs(line[0][1] - letter.y)
            if (len(line) == 2 and abs(line[0][1] - line[1][1]) < 0.01
                    and abs(min(line)[0] - end) < 1 and away < highest):
                found.append((away, len(found), item))
        return min(found)[2] if found else None


# ---- Finishing -----------------------------------------------------------

def bend(points, wobble, turns):
    """Move points by a slow wave that depends only on where they are."""
    a, b, c, d = turns
    return [(x + wobble * (math.sin(x / 19 + y / 15 + a) + 0.5 * math.sin(y / 8 - x / 21 + b)),
             y + wobble * (math.sin(x / 15 - y / 22 + c) + 0.5 * math.sin(x / 9 + y / 17 + d)))
            for x, y in points]


def keep_corners(points):
    """Repeat sharp corners, which tells the ink not to round them."""
    out = [points[0]]
    for a, b, c in zip(points, points[1:], points[2:]):
        out.append(b)
        turn = math.atan2(c[1] - b[1], c[0] - b[0]) - math.atan2(b[1] - a[1], b[0] - a[0])
        if abs(math.remainder(turn, 2 * math.pi)) > CORNER:
            out.append(b)
    return out + points[-1:]


def without_repeats(points):
    out = [points[0]]
    for point in points[1:]:
        if math.dist(point, out[-1]) > 0.02:
            out.append(point)
    return out


def ink_items(items, hand=None, seed=None, scale=SCALE, wobble=WOBBLE,
              underline_bold=False):
    """Strokes for printed items, moved so the ink starts near (0, 0).

    size is the ink's own size in points. missing holds characters the
    handwriting has no shape for. underline_bold writes a single bold small
    letter as a vector, p with a line under it.
    """
    chance = random.Random(seed)
    inker = Inker(hand or Hand(), chance, underline_bold)
    inker.draw(items)
    if not inker.marks:
        return Result([], (0, 0), inker.missing)
    turns = [chance.uniform(0, 6.3) for _ in range(4)]
    done = []
    for mark in inker.marks:
        points = mark.points
        if mark.kind != 'writing':
            points = without_repeats(points)
            if len(points) > 1:
                points = keep_corners(bend(spread(points, 7), wobble, turns))
        done.append((points, mark))
    left, top, right, bottom = box_of([points for points, _ in done])
    scale = min(scale, WIDEST / (right - left + 2 * MARGIN),
                TALLEST / (bottom - top + 2 * MARGIN))
    strokes = [Stroke([((x - left + MARGIN) * scale, (y - top + MARGIN) * scale)
                       for x, y in points], mark.width * scale, mark.colour)
               for points, mark in done]
    size = tuple((far - near + 2 * MARGIN) * scale
                 for near, far in ((left, right), (top, bottom)))
    return Result(strokes, size, inker.missing)
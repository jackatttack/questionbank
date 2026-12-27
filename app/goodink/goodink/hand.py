"""Turn typed text and maths into handwriting strokes.

Role: clean, present · Part of: goodink/hand · Pure

    hand = Hand()                         the built-in handwriting
    hand = load_hand(path)                handwriting learned from you
    hand = my_hand()                      yours if learned, or the built-in one
    write_text(page, text, x, y, hand)    write on a page; returns the next y

Markup inside text:
    x^2   x^{n+1}   a_1        powers and small lower letters
    frac{a}{b}   sqrt{b}       fractions and roots, which can be nested
A new line in the text starts a new line on the page, and long lines wrap.
"""
import json
import math
import os
import random

from .alphabet import CHARACTERS
from .ink import Stroke

# ---- Settings (editable) -------------------------------------------------

MESSINESS = 1.0          # 0 is identical letters every time, 2 is a hurry
PEN_WIDTH = 1.3          # ink thickness in points
LETTER_GAP = 1.15        # space between letters (a capital is 8 tall)
SPACE = 4.4              # width of a space, on the same scale
LINE_GAP = 6.0           # space between lines, on the same scale
SMALL = 0.62             # size of powers compared with normal letters

# ---- Places --------------------------------------------------------------

MY_HAND = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       'data', 'my_hand.json')

# ---- Rules (do not tune) -------------------------------------------------

CAPITAL = 8.0            # the alphabet's capital height; sizes divide by it
MIDDLE = 3.7             # height of the middle of = and -, for fraction bars
SWAPS = {'−': '-', '–': '-', '—': '-', '‐': '-', '‑': '-', '’': "'", '‘': "'", '“': '"',
         '”': '"', '⋅': '.', '·': '.', '*': '×', 'μ': 'µ', '\t': ' ', '\u00a0': ' '}
POWERS = dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ', '0123456789-+n'))


def parse_shape(text):
    """'0,0 1,2 | 3,4' -> [[(0, 0), (1, 2)], [(3, 4)]]"""
    return [[tuple(float(n) for n in pair.split(',')) for pair in part.split()]
            for part in text.split('|')]


def smooth_line(points, steps=5):
    """Fill in a flowing line through points; repeated points stay sharp."""
    out, runs, run = [], [], [points[0]]
    for point in points[1:]:
        if point == run[-1]:
            runs.append(run)
            run = [point]
        else:
            run.append(point)
    runs.append(run)
    for run in runs:
        if len(run) == 1:
            out += run if not out or out[-1] != run[0] else []
            continue
        first = (2 * run[0][0] - run[1][0], 2 * run[0][1] - run[1][1])
        last = (2 * run[-1][0] - run[-2][0], 2 * run[-1][1] - run[-2][1])
        ends = [first] + run + [last]
        # Seeing the corner twice keeps it sharp when GoodNotes adds curves.
        out.append(run[0])
        for a, b, c, d in zip(ends, ends[1:], ends[2:], ends[3:]):
            for step in range(1, steps + 1):
                t = step / steps
                out.append(tuple(
                    0.5 * (2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - s) * t * t
                           + (3 * q - p - 3 * r + s) * t ** 3)
                    for p, q, r, s in zip(a, b, c, d)))
    return out


class Hand:
    """A handwriting: for each character, one or more ways of writing it."""

    def __init__(self, learned=None, messiness=MESSINESS):
        self.messiness = messiness
        self.shapes = {character: [[smooth_line(part) for part in parse_shape(text)]]
                       for character, text in CHARACTERS.items()}
        self.learned = sorted(learned or {})
        for character, versions in (learned or {}).items():
            self.shapes[character] = [[[tuple(point) for point in part]
                                       for part in shape] for shape in versions]

    def write(self, character, chance):
        """One fresh copy of a character: (lines, width)."""
        shape = chance.choice(self.shapes[character])
        mess = self.messiness
        lean = chance.gauss(0, 0.03) * mess
        turn = chance.gauss(0, 0.016) * mess
        stretch = 1 + chance.gauss(0, 0.03) * mess
        tall = 1 + chance.gauss(0, 0.025) * mess
        lift = chance.gauss(0, 0.13) * mess
        waves = [(chance.uniform(0.3, 0.7), chance.uniform(0, 6.3)) for _ in range(2)]
        lines = []
        for part in shape:
            line = []
            for x, y in part:
                wobble_x = 0.07 * mess * math.sin(waves[0][0] * y + waves[0][1])
                wobble_y = 0.07 * mess * math.sin(waves[1][0] * x + waves[1][1])
                line.append((x * stretch + y * lean - y * turn + wobble_x,
                             y * tall + x * turn + lift + wobble_y))
            lines.append(line)
        left = min(x for line in lines for x, _ in line)
        lines = [[(x - left, y) for x, y in line] for line in lines]
        return lines, max(x for line in lines for x, _ in line)


def load_hand(path, messiness=MESSINESS):
    with open(path, encoding='utf-8') as file:
        saved = json.load(file)
    # Your own letters already vary, so they need less added mess.
    return Hand(saved['characters'], messiness * 0.5)


def my_hand():
    return load_hand(MY_HAND) if os.path.exists(MY_HAND) else Hand()


# ---- Layout --------------------------------------------------------------
# A box is (lines, width, height above the line, depth below it).


def _shift(lines, dx=0.0, dy=0.0, scale=1.0):
    return [[(x * scale + dx, y * scale + dy) for x, y in line] for line in lines]


def _group(text, start):
    """The text of a {group} (or one character) and where it ends."""
    if start >= len(text):
        raise ValueError('something is missing at the end of: ' + text)
    if text[start] != '{':
        return text[start], start + 1
    depth = 0
    for index in range(start, len(text)):
        depth += {'{': 1, '}': -1}.get(text[index], 0)
        if depth == 0:
            return text[start + 1:index], index + 1
    raise ValueError('a { has no matching } in: ' + text)


class Typesetter:
    """Lays out one piece of text. missing collects unknown characters."""

    def __init__(self, hand, chance):
        self.hand, self.chance, self.missing = hand, chance, set()

    def words(self, text):
        """Split at spaces, but never inside braces."""
        words, word, depth = [], '', 0
        for character in text:
            depth += {'{': 1, '}': -1}.get(character, 0)
            if character == ' ' and depth == 0:
                words.append(word)
                word = ''
            else:
                word += character
        return words + [word]

    def bar(self, width):
        """A nearly straight hand-drawn line."""
        sag = self.chance.gauss(0, 0.12) * self.hand.messiness
        tilt = self.chance.gauss(0, 0.012) * self.hand.messiness
        return [(width * n / 8, width * n / 8 * tilt + sag * math.sin(math.pi * n / 8))
                for n in range(9)]

    def fraction(self, top, bottom):
        (top_lines, top_width, top_up, top_down) = self.box(top)
        (low_lines, low_width, low_up, low_down) = self.box(bottom)
        scale = 0.85
        width = max(top_width, low_width) * scale + 1.6
        top_y = MIDDLE + 1.3 + top_down * scale
        low_y = MIDDLE - 1.3 - low_up * scale
        lines = _shift(top_lines, (width - top_width * scale) / 2, top_y, scale)
        lines += _shift([self.bar(width)], 0, MIDDLE)
        lines += _shift(low_lines, (width - low_width * scale) / 2, low_y, scale)
        return lines, width, top_y + top_up * scale, low_down * scale - low_y

    def root(self, inside):
        lines, width, up, down = self.box(inside)
        top, base = up + 1.3, -down
        sign = smooth_line([(0, base + 0.45 * (top - base)), (0.8, base + 0.52 * (top - base)),
                            (1.8, base), (1.8, base), (3.2, top), (3.2, top)])
        sign += [(3.2 + x, top + y) for x, y in self.bar(width + 1.8)][1:]
        return [sign] + _shift(lines, 4.2), width + 5.0, top, down

    def box(self, text):
        lines, x, up, down, index = [], 0.0, 5.0, 0.0, 0

        def place(part, gap=LETTER_GAP, dy=0.0, scale=1.0):
            nonlocal lines, x, up, down
            part_lines, width, part_up, part_down = part
            x += gap if x else 0
            lines += _shift(part_lines, x, dy, scale)
            x += width * scale
            up = max(up, dy + part_up * scale)
            down = max(down, part_down * scale - dy)

        while index < len(text):
            character = SWAPS.get(text[index], text[index])
            if text.startswith('frac{', index):
                top, index = _group(text, index + 4)
                bottom, index = _group(text, index)
                place(self.fraction(top, bottom), 1.3)
            elif text.startswith('sqrt{', index):
                inside, index = _group(text, index + 4)
                place(self.root(inside))
            elif character in '^_' and index + 1 < len(text):
                inside, index = _group(text, index + 1)
                raised = max(4.6, up - 3.4) if character == '^' else -1.9
                place(self.box(inside), 0.6, raised, SMALL)
            elif character in POWERS:
                place(self.box(POWERS[character]), 0.6, 4.6, SMALL)
                index += 1
            elif character == ' ':
                x += SPACE
                index += 1
            elif character in '{}':
                index += 1
            elif character in self.hand.shapes:
                part, width = self.hand.write(character, self.chance)
                heights = [y for line in part for _, y in line]
                gap = LETTER_GAP * (2.0 if character in '+-=×÷<>≤≥≠≈±→' else 1.0)
                place((part, width, max(heights), max(0.0, -min(heights))), gap)
                index += 1
            else:
                self.missing.add(character)
                index += 1
        return lines, x, up, down


def write_text(page, text, x, y, hand=None, size=15, colour=(0.05, 0.1, 0.35),
               pen=PEN_WIDTH, right=None, seed=None, line_height=None):
    """Write text with its first line's top at y. Returns (next y, missing).

    size is the height of a capital in points. right is where lines wrap
    (the page edge less a margin when left out). line_height, in points,
    puts writing lines a fixed distance apart, for lined or squared paper;
    tall lines, such as fractions, take as many as they need.
    """
    chance = random.Random(seed)
    typesetter = Typesetter(hand or Hand(), chance)
    scale = size / CAPITAL
    right = page.size[0] - 30 if right is None else right
    room = (right - x) / scale
    base = None
    for source in text.split('\n'):
        rows, row, row_width = [], [], 0.0
        for word in typesetter.words(source):
            box = typesetter.box(word)
            space = SPACE + chance.gauss(0, 0.3) * typesetter.hand.messiness
            if row and row_width + space + box[1] > room:
                rows.append(row)
                row, row_width = [], 0.0
            start = row_width + (space if row else 0.0)
            row.append((start, box))
            row_width = start + box[1]
        rows.append(row)
        for row in rows:
            up = max([CAPITAL] + [box[2] for _, box in row])
            down = max([0.0] + [box[3] for _, box in row])
            if base is None:
                base = y + up * scale
            else:
                step = (depth + LINE_GAP + up) * scale
                if line_height:
                    needed = (depth + up + 1.5) * scale
                    step = line_height * max(1, math.ceil(needed / line_height))
                base += step
            depth = down
            for start, box in row:
                for line in box[0]:
                    page.strokes.append(Stroke(
                        [(x + (start + px) * scale, base - py * scale) for px, py in line],
                        pen * chance.uniform(0.95, 1.05), colour))
    return base + (depth + LINE_GAP) * scale, typesetter.missing
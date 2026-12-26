"""Turn whole printed pages into handwritten notebook pages.

Role: clean, present · Part of: goodink/whole_page · Pure

    result = write_pages(pdf_bytes, hand, paper='answers')
    result.pages, result.missing          ready for document.write_document

printed.py rewrites one piece of a page for the clipboard. Here a page keeps
its size, and everything stays where it was printed, so a ladder or a
worksheet becomes a document that opens in GoodNotes. Three things differ
from the clipboard, because a full page is read like a page from a notebook:

    a line of words is written as one line, with even spaces and a slight
    drift, where print would leave gaps
    the page's own colour and its dotted answer spaces become the paper. Dots
    never go behind words, where one could be read as a decimal point
    a coloured table heading is left as paper, since its words stand out
    already and shading behind some cells but not others looks like a mistake

highlight draws a highlighter behind bold headings.
"""
import math
import random
from collections import namedtuple

from . import paper as papers
from .hand import CAPITAL, LETTER_GAP, Hand
from .ink import Page, Stroke
from .pdf_page import Letter, read_pdf
from .printed import (CAPITAL_SIZE, WHITE, Inker, box_of, brightness, keep_corners,
                      spread, without_repeats)

# ---- Settings (editable) -------------------------------------------------

PAPER = 'answers'                  # answers (dots in the answer spaces), squared or plain
ANSWER_GAP = 12                    # points between those dots
GROUND = (1.0, 0.996, 0.973)       # the paper's colour, a warm white
NARROWEST_SPACE = 0.26             # between words, compared with the print size
WIDEST_SPACE = 0.42
STRETCH, BOLD_STRETCH = 1.08, 1.18     # how far letters may widen to fill a line
DRIFT = 0.0022                     # how much a line of writing climbs or falls
MOST_DRIFT = 1.1                   # points, however long the line
POINT_WEIGHT = 1.65                # full stops and decimal points, pressed harder
POINT_AIR = 1.50                   # and given room, on the alphabet's scale
TUCK = 1.5                         # how far a j hangs under the letter before it
DOT_HEIGHT = 0.24                  # a middle dot's height, compared with the print size
HEADING_SIZE = 13                  # bold words this big or bigger are headings
HIGHLIGHTER = (1.0, 0.86, 0.36)

# ---- Rules (do not tune) -------------------------------------------------

PALE = 0.90
SAME_LINE = 0.3                    # points
WORD_GAPS = (0.10, 0.80)           # what counts as a space, compared with the size
GRID_PALE = 0.7
GRID_GAP = 60                      # points between the lines of a graph, at most
CLOSEST = 0.75                     # points nearer than this say nothing new
CURVE_GAP = 7                      # points between places along a drawn line

Result = namedtuple('Result', 'pages missing')


# ---- What is left out ----------------------------------------------------

def covers(shape, size):
    """The coloured sheet behind everything."""
    left, top, right, bottom = box_of(shape.lines)
    return right - left > 0.98 * size[0] and bottom - top > 0.98 * size[1]


def is_pale_box(item):
    """A plain rectangle in a very pale colour, as tables use."""
    return (not isinstance(item, Letter) and item.fill
            and len(item.lines) == 1 and len(item.lines[0]) in (4, 5)
            and brightness(item.fill) >= PALE and min(item.fill) <= WHITE)


def touching(a, b):
    """Whether two boxes share an edge, as cells of a table do."""
    across = min(a[2], b[2]) - max(a[0], b[0])
    down = min(a[3], b[3]) - max(a[1], b[1])
    return (across > -1.2 and down > 2) or (down > -1.2 and across > 2)


def show_white(items):
    """White letters on a coloured label would vanish once the label is only
    an outline, so they take the label's colour."""
    out = []
    for item in items:
        if isinstance(item, Letter) and min(item.colour) > WHITE:
            x, y = item.x + item.advance / 2, item.y - 0.3 * item.size
            for under in reversed(out):
                if not isinstance(under, Letter) and under.fill:
                    left, top, right, bottom = box_of(under.lines)
                    if left <= x <= right and top <= y <= bottom:
                        item = item._replace(colour=under.fill)
                        break
        out.append(item)
    return out


def table_headings(items):
    """The ids of pale boxes that are heading cells of a table: they touch
    others of the same colour, and most of them hold words."""
    boxes = [(item, box_of(item.lines)) for item in items if is_pale_box(item)]
    letters = [item for item in items if isinstance(item, Letter)]
    found, left = set(), list(boxes)
    while left:
        group, edge = [], [left.pop()]
        while edge:
            item, box = edge.pop()
            group.append((item, box))
            near = [other for other in left
                    if other[0].fill == item.fill and touching(box, other[1])]
            left = [other for other in left if not any(other is one for one in near)]
            edge += near
        worded = sum(any(a <= l.x <= c and b <= l.y <= d for l in letters)
                     for _, (a, b, c, d) in group)
        if worded >= max(1, 0.5 * len(group)):
            found.update(id(item) for item, _ in group)
    return found


def thin(points, closest):
    """Drop points that crowd the one before, for a smaller file. A point
    given twice marks a corner, so both are kept, and so are the ends."""
    kept = points[:1]
    for before, point, after in zip(points, points[1:], points[2:]):
        if point in (before, after) or math.dist(point, kept[-1]) >= closest:
            kept.append(point)
    return kept + points[1:][-1:]


def grid_boxes(items):
    """Boxes round the grids of graphs: many pale level lines, all as long
    as each other and one above the next."""
    rows = {}
    for item in items:
        if isinstance(item, Letter) or not item.stroke or brightness(item.stroke) < GRID_PALE:
            continue
        for line in item.lines:
            left, top, right, bottom = box_of([line])
            if bottom - top < 0.1 and right - left > 30:
                rows.setdefault((round(left), round(right)), []).append(top)
    boxes = []
    for (left, right), tops in rows.items():
        run = []
        for y in sorted(set(tops)) + [math.inf]:
            if run and y - run[-1] > GRID_GAP:
                if len(run) > 3:
                    boxes.append((left, run[0], right, run[-1]))
                run = []
            run.append(y)
    return boxes


def straight(points):
    """Only the ends of a line that print drew straight in many small steps."""
    (x1, y1), (x2, y2) = points[0], points[-1]
    long = math.dist(points[0], points[-1])
    if long < 1 or any(abs((x - x1) * (y2 - y1) - (y - y1) * (x2 - x1)) > 0.05 * long
                       for x, y in points):
        return points
    return [points[0], points[-1]]


# ---- Writing in lines ----------------------------------------------------

class PageInker(Inker):

    def __init__(self, hand, chance, underline_bold, highlight):
        super().__init__(hand, chance, underline_bold)
        self.words, self.swipes, self.highlight = [], [], highlight
        self.in_bold_line = False

    def word(self, letters):
        """Words wait until the whole page is known: see settle."""
        self.words.append(letters)

    def glyph(self, character, x, y, width, letter, scale=1.0, room=None):
        before = len(self.marks)
        unit = letter.size * CAPITAL_SIZE / CAPITAL * scale * width
        x += {'.': POINT_AIR / 2, 'j': -TUCK}.get(character, 0) * unit
        super().glyph(character, x, y, width, letter, scale, room)
        if character in '.,:;':
            for mark in self.marks[before:]:
                mark.width *= POINT_WEIGHT

    def measure(self, letters):
        spelt, _ = super().measure(letters)
        unit = letters[0].size * CAPITAL_SIZE / CAPITAL
        extra = {'.': POINT_AIR, 'j': -TUCK}
        spelt = [(character, scale, up, wide + extra.get(character, 0) * scale, vector)
                 for character, scale, up, wide, vector in spelt]
        return spelt, unit * sum(row[3] for row in spelt)

    def is_vector(self, letter, alone):
        """The a in a bold heading is only a word."""
        return super().is_vector(letter, alone and not self.in_bold_line)

    def spell(self, letter):
        if letter.text in '·⋅':
            return [('.', 1.0, DOT_HEIGHT)]
        return super().spell(letter)

    def settle(self):
        line = []
        for letters in self.words:
            if line and not self.goes_on(line[-1], letters):
                self.line(line)
                line = []
            line.append(letters)
        if line:
            self.line(line)

    @staticmethod
    def goes_on(before, after):
        """Whether a word is the next one in the same printed line."""
        a, b = before[-1], after[0]
        gap = (b.x - a.x - a.advance) / b.size
        return (a.along == b.along == (1.0, 0.0) and abs(a.y - b.y) < SAME_LINE
                and a.colour == b.colour and a.bold == b.bold
                and abs(a.size - b.size) < 0.01 and WORD_GAPS[0] < gap < WORD_GAPS[1])

    def line(self, words):
        """Write some words with even spaces. Sums keep the places they were
        printed in, so columns of working still line up."""
        worded = sum(sum(l.text.isalpha() for l in word) > 1 for word in words)
        if worded * 2 < len(words) or words[0][0].along != (1.0, 0.0):
            for word in words:
                super().word(word)
            return
        first = words[0][0]
        self.in_bold_line = first.bold and len(words) > 1
        unit = first.size * CAPITAL_SIZE / CAPITAL
        measured = [(word,) + self.measure(word) for word in words]
        self.in_bold_line = False
        measured = [row for row in measured if row[1]]
        if not measured:
            return
        usual = [natural + (len(spelt) - 1) * LETTER_GAP * unit for _, spelt, natural in measured]
        room = words[-1][-1].x + words[-1][-1].advance - first.x
        gaps = len(measured) - 1
        squeeze = (room - gaps * NARROWEST_SPACE * first.size) / sum(usual)
        squeeze = max(0.62, min(BOLD_STRETCH if first.bold else STRETCH, squeeze))
        space = (room - sum(usual) * squeeze) / gaps if gaps else 0
        space = min(WIDEST_SPACE * first.size, space)
        x, climb = first.x, self.chance.gauss(0, DRIFT)
        for (word, spelt, _), wide in zip(measured, usual):
            rise = max(-MOST_DRIFT, min(MOST_DRIFT, climb * (x - first.x)))
            moved = [letter._replace(y=letter.y + rise) for letter in word]
            self.place(moved, spelt, x, squeeze)
            x += wide * squeeze + space
        if self.highlight and first.bold and first.size >= HEADING_SIZE:
            y = first.y - 0.24 * first.size           # one swipe behind a heading
            self.swipes.append(Stroke([(first.x - 1, y + 0.6), (x - space + 1, y - 0.4)],
                                      first.size * 0.62, HIGHLIGHTER, highlighter=True))


# ---- Pages ---------------------------------------------------------------

def write_page(printed, hand, chance, paper=PAPER, ground=GROUND,
               underline_bold=False, highlight=False):
    """(Page, characters the handwriting has no shape for)"""
    hidden = table_headings(printed.items)
    items = [item._replace(fill=None) if id(item) in hidden else item
             for item in printed.items
             if isinstance(item, Letter) or not covers(item, printed.size)]
    items = show_white(items)
    inker = PageInker(hand, chance, underline_bold, highlight)
    inker.draw(items)
    strokes = inker.swipes
    for mark in inker.marks:
        points = straight(thin(mark.points, CLOSEST))
        if mark.kind != 'writing':
            points = without_repeats(points)
            if len(points) > 1:
                points = keep_corners(spread(points, CURVE_GAP))
        strokes.append(Stroke(points, mark.width, mark.colour))
    if paper == 'squared':             # a graph's own squares must stand alone
        paper = papers.build_paper(paper, printed.size, ground, grid_boxes(items))
    elif paper == 'answers':
        paper = papers.build_patches(printed.size, printed.patterned, ANSWER_GAP, ground)
    return Page(paper, printed.size, strokes, ground), inker.missing


def write_pages(pdf, hand=None, seed=None, progress=None, **look):
    """Every page of a Typst PDF by hand. look goes to write_page.

    progress(done, total) is called after each page. If it returns False the
    work stops and there is no result.
    """
    hand, chance = hand or Hand(), random.Random(seed)
    printed = read_pdf(pdf)
    pages, missing = [], set()
    for number, sheet in enumerate(printed, 1):
        page, absent = write_page(sheet, hand, chance, **look)
        pages.append(page)
        missing |= absent
        if progress is not None and progress(number, len(printed)) is False:
            return None
    return Result(pages, missing)

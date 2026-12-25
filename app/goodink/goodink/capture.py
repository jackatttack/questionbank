"""Learn someone's handwriting from a sheet they fill in inside GoodNotes.

Role: gather, clean, store · Part of: goodink/capture · Pure

    write_sheet(path)              a document with one box for each character
    learn_hand(sheet, save_to)     the filled-in sheet -> a handwriting file

The labels and guide lines are part of the paper, not ink, so everything
found on a filled-in sheet is the writer's own.
"""
import json
import os

from . import paper
from .alphabet import DIGITS, LETTERS, MARKS
from .document import read_document, write_document
from .hand import CAPITAL, Hand
from .ink import A4, Page, Stroke

# ---- Rules (do not tune) -------------------------------------------------
# A sheet must be read with the same layout it was made with.

SHEET = list(LETTERS) + list(DIGITS) + list(MARKS)
ACROSS, DOWN = 6, 9
LEFT, TOP = 24.0, 36.0
WIDE, TALL = 91.0, 86.0
BASELINE = 63.0          # from the top of a box down to its writing line
UNIT = 4.6               # points for one step of the alphabet's scale


def _box_corner(index):
    place = index % (ACROSS * DOWN)
    return LEFT + place % ACROSS * WIDE, TOP + place // ACROSS * TALL


def _sheet_paper(characters):
    tidy, labels, guides, frames = Hand(messiness=0), [], [], []
    grey, pale, blue = (0.45,) * 3, (0.82,) * 3, (0.62, 0.76, 0.95)
    for index, character in enumerate(characters):
        x, y = _box_corner(index)
        frames.append(Stroke([(x, y), (x + WIDE, y), (x + WIDE, y + TALL),
                              (x, y + TALL), (x, y)], 0.6, pale))
        for height, colour in ((0, blue), (CAPITAL, pale)):
            line = y + BASELINE - height * UNIT
            guides.append(Stroke([(x + 8, line), (x + WIDE - 8, line)], 0.6, colour))
        lines, _ = tidy.write(character, _Steady())
        labels += [Stroke([(x + 6 + px * 1.25, y + 16 - py * 1.25) for px, py in line],
                          0.8, grey) for line in lines]
    return paper.build_pdf(A4, paper.draw_lines(A4, frames + guides + labels))


class _Steady:
    """Stands in for random numbers when nothing should vary."""

    def gauss(self, middle, _):
        return middle

    def uniform(self, low, high):
        return (low + high) / 2

    def choice(self, options):
        return options[0]


def write_sheet(path):
    size = ACROSS * DOWN
    groups = [SHEET[start:start + size] for start in range(0, len(SHEET), size)]
    return write_document(path, 'My handwriting sheet',
                          [Page(_sheet_paper(group)) for group in groups])


def learn_hand(sheet, save_to):
    """Read a filled-in sheet and save the handwriting.

    Returns {'learned': [...], 'blank': [...], 'problems': [...]}. Boxes left
    blank keep using the built-in letters.
    """
    pages, problems = read_document(sheet)
    size = ACROSS * DOWN
    if len(pages) != -(-len(SHEET) // size):
        raise ValueError('expected the %d-page handwriting sheet, but this '
                         'document has %d pages' % (-(-len(SHEET) // size), len(pages)))
    shapes = {}
    for number, page in enumerate(pages):
        for stroke in page.strokes:
            xs, ys = zip(*stroke.points)
            column = int(((min(xs) + max(xs)) / 2 - LEFT) // WIDE)
            row = int(((min(ys) + max(ys)) / 2 - TOP) // TALL)
            index = number * size + row * ACROSS + column
            if not (0 <= column < ACROSS and 0 <= row < DOWN and index < len(SHEET)):
                problems.append('ignored a stroke outside the boxes on page %d'
                                % (number + 1))
                continue
            x, y = _box_corner(index)
            shapes.setdefault(SHEET[index], []).append(
                [[round((px - x) / UNIT, 3), round((y + BASELINE - py) / UNIT, 3)]
                 for px, py in stroke.points])
    if not shapes:
        raise ValueError('no handwriting found on the sheet')
    folder = os.path.dirname(save_to)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(save_to + '.new', 'w', encoding='utf-8') as file:
        json.dump({'format': 1, 'characters': {c: [s] for c, s in shapes.items()}},
                  file, ensure_ascii=False)
    os.replace(save_to + '.new', save_to)   # never leave a half-written file
    return {'learned': [c for c in SHEET if c in shapes],
            'blank': [c for c in SHEET if c not in shapes], 'problems': problems}
"""Pages for Sine rule.

Role: present · Part of: worksheet_studio/trigonometry · Pure

Drawings are those of Cosine rule. The wording adds the sine rule's fractions,
such as 8/sin(35°), which are set one over the other. StagePaper owns the page.
"""

import re

from questionbank import trig_sine_plan as plan
from questionbank.trig_moves import reworded

from . import stage_paper, trig_cosine_paper


TITLE = "Sine rule"

# ---- Settings (editable) ---------------------------------------------

LINES = {
    "opposite": 2, "letters": 3, "error": 7, "complete": 4, "pairs": 4,
    "why": 5, "formula": 3, "equation": 4, "reason": 6, "check": 5,
    "subject": 5, "side": 7, "predict": 7, "third": 8, "from_sine": 4,
    "angle": 8, "same_sine": 4, "how_many": 4, "both": 8, "reject": 6,
    "possible": 10, "shared": 7, "around": 9, "crossing": 8, "bearings": 5,
    "distance": 9, "review": 10, "challenge": 14,
}
CELL = (205, 118)
CARD = (290, 165)
KEY = (185, 105)

art = stage_paper.art


# ---- Wording ---------------------------------------------------------

SINE = r"sin\([^()]*\)"
PART = r"(?:\([^()]*(?:\([^()]*\)[^()]*)*\)|%s|__|(?:\d*√)?\d+(?:\.\d+)?|" \
    r"[A-Z]{2}|[a-fp-rxyz½])" % SINE
OVER = r"(?<![\w√])%s/%s(?!\w)" % (PART, PART)
# b sin(A), and a small letter on its own that is a side and not a word.
SIDE = (r"(?<![A-Za-z])[a-fp-r](?= sin\()|(?<=[Ss]ide )[a-fp-r]\b"
        r"|(?<=terms of )[a-fp-r]\b|(?<=is side )[a-fp-r]\b")
MATHS = re.compile("(?P<over>%s)|(?P<letter>%s)" % (OVER, SIDE))
# x = 7.1 cm stays on one line.
SHORT = re.compile(r"(?<!\w)[A-Zx]{1,2} = [\d.]+(?:°| [ck]m)")
GAP = '#box(width: 20pt, height: 11pt, stroke: .7pt)'


def term(value):
    """The top or the bottom of a fraction, as Typst mathematics."""
    if value.startswith("(") and value.endswith(")"):
        value = value[1:-1]
    pieces = []
    for word in re.findall(r"%s|\([^()]*\)|__|√\d+|½|×|[A-Za-z]+|"
                           r"\d+(?:\.\d+)?|\S" % SINE, value):
        if word.startswith("sin("):
            inside = word[4:-1]
            pieces.append('sin(%s)' % (
                inside if re.fullmatch("[a-z]", inside)
                else '"%s"' % inside))
        elif word == "__":
            pieces.append(GAP)
        elif word.startswith("√"):
            pieces.append("sqrt(%s)" % word[1:])
        elif word == "×":
            pieces.append("times")
        elif word == "½":
            pieces.append('"½"')
        elif word.startswith("("):
            pieces.append("(%s)" % term(word))
        elif re.fullmatch("[A-Z]+", word):
            pieces.append('"%s"' % word)
        else:
            pieces.append(word)
    return " ".join(pieces)


def split(value):
    """The two parts either side of the slash that is not in brackets."""
    depth = 0
    for index, letter in enumerate(value):
        depth += (letter == "(") - (letter == ")")
        if letter == "/" and not depth:
            return value[:index], value[index + 1:]
    raise ValueError("Expected a fraction: " + value)


def prose(value, size=11.5):
    """The usual wording, with these fractions and sides set as maths."""
    if re.fullmatch("[a-fp-r]", value):              # an answer such as c
        return "#text(%spt)[$%s$]" % (size, value)
    value = reworded(value)
    value = SHORT.sub(lambda m: m[0].replace(" ", "\u00a0"), value)
    pieces, start = [], 0
    for match in MATHS.finditer(value):
        if match.start() > start:
            pieces.append(trig_cosine_paper.prose(
                value[start:match.start()], size))
        if match["over"]:
            top, bottom = split(match["over"])
            maths = "display(frac(%s, %s))" % (term(top), term(bottom))
        else:
            maths = match["letter"]
        pieces.append("#text(%spt)[$%s$]" % (size, maths))
        start = match.end()
    if start < len(value):
        pieces.append(trig_cosine_paper.prose(value[start:], size))
    return "".join(pieces)


RENDERER = stage_paper.StagePaper(
    plan, TITLE, trig_cosine_paper.drawing, LINES,
    shared_size=CELL, cell_size=CELL, card_size=CARD, key_size=KEY,
    default_lines=8, prose=prose, key_figure_space=(6, 4), key_row_gap=16,
    once={13: (" on the ray",)},
)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)

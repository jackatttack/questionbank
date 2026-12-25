"""One ladder question as GoodNotes ink, with its diagram.

Role: clean, present · Part of: worksheet_studio/ink · Pure

    typst, place = source(sheet, stage, index)     stage and index count from 0
    result = ink(pdf_bytes, sheet, place)          strokes, size, missing

The ladder's own preview card is typeset for the question, so the wording,
algebra and drawing are exactly those of the ladder, for every ladder. The
goodink project then writes that page again by hand. The stage title and the
question number are left out: they belong to the ladder, not the notebook.
So is the stage's own line, unless note is True or the question has no words
of its own and would not say what to do.
"""

import re

from goodink.pdf_page import Letter, read_pdf
from goodink.printed import ink_items
from questionbank import ladders

from . import paper

# ---- Settings (editable) ---------------------------------------------

# A question that is only algebra needs to be told what to do. On paper the
# stage's heading says it, often with a hint, so a plain order is used here.
ORDERS = {
    "algebraic_fractions.full": "Simplify fully.",
    "expanding.full": "Expand.",
    "factorising.full": "Factorise fully.",
    "linear.full": "Solve.",
    "simplifying.full": "Simplify.",
    "substitution.full": "Work out the value.",
    "surds.full": "Simplify fully.",
}
ABOVE_GAP = 13           # points between the instruction and the question

# ---- Rules (do not tune) ---------------------------------------------

CARD_TEXT = "#set text(size:13pt)"       # every preview card sets this first
CARD_MARGIN = 9                          # and starts its question numbers here
LABEL = re.compile(r"Q?\d{1,3}")
MATHS_WORDS = {"sin", "cos", "tan", "sqrt"}


# ---- Choosing the words ----------------------------------------------

def is_wordless(question):
    shown = question.get("prompt") or [
        question.get("display", question.get("expression", ""))]
    words = set(re.findall(r"[A-Za-z]{3,}", " ".join(map(str, shown))))
    return not words - MATHS_WORDS


def order_for(sheet, stage, question):
    """What to do, for a question that does not say. "" when it does."""
    key = sheet["ladder"]
    if key not in ORDERS or not is_wordless(question):
        return ""
    if key == "surds.full":
        rule = ladders.LADDERS[key].instruction(stage + 1)
        if "ationalise" in rule or "conjugate of the denominator" in rule:
            return "Rationalise the denominator."
    if key == "expanding.full":
        shown = question.get("display", question.get("expression", ""))
        if shown.count("(") > 1 or re.search(r"\) [+-]|\)²| [+-] [^()]*\(", shown):
            return "Expand and simplify."
    return ORDERS[key]


# ---- Typesetting one question ----------------------------------------

def source(sheet, stage, index):
    """(Typst for a card, which question on it is wanted)."""
    group = sheet["sections"][stage]
    question = group["questions"][index]
    stages = (stage + 1, stage + 1)
    alone = dict(sheet, sections=list(sheet["sections"]))
    alone["sections"][stage] = dict(group, questions=[question])
    try:
        typst, place = paper.source(alone, cards=True, stages=stages), 0
    except ValueError:                   # some papers insist on a whole stage
        typst, place = paper.source(sheet, cards=True, stages=stages), index
    order = order_for(sheet, stage, question)
    if order:
        if CARD_TEXT not in typst:
            raise ValueError("The card has no place for its instruction")
        typst = typst.replace(
            CARD_TEXT, CARD_TEXT + "\n#text(12pt)[%s]#v(10pt)\n" % order, 1)
    return typst, place


# ---- Taking the question off the card --------------------------------

def labels(items):
    """Where each question's number starts and ends among the items."""
    found, index = [], 0
    while index < len(items):
        first = items[index]
        end = index + 1
        if (isinstance(first, Letter) and first.bold and abs(first.x - CARD_MARGIN) < 0.6
                and first.colour[0] > 2 * first.colour[2]):          # rust
            while (end < len(items) and isinstance(items[end], Letter)
                   and items[end].bold and abs(items[end].y - first.y) < 0.01):
                end += 1
            if LABEL.fullmatch("".join(item.text for item in items[index:end])):
                found.append((index, end))
        index = end
    return found


def lowered(item, distance):
    if isinstance(item, Letter):
        return item._replace(y=item.y + distance)
    return item._replace(lines=[[(x, y + distance) for x, y in line]
                                for line in item.lines])


def edges(items):
    """The highest and lowest points of some items."""
    ys = []
    for item in items:
        if isinstance(item, Letter):
            ys += [item.y - 0.7 * item.size, item.y]
        else:
            ys += [y for line in item.lines for _, y in line]
    return min(ys), max(ys)


def question_items(page, place, note=True):
    """The question wanted, under the stage's line when note is True."""
    items = [item for item in page.items
             if isinstance(item, Letter) or not covers(item, page.size)]
    marks = labels(items)
    if place >= len(marks):
        raise ValueError("The question could not be found on its card")
    end = marks[place + 1][0] if place + 1 < len(marks) else len(items)
    wanted = items[marks[place][1]:end]
    above = [item for item in items[:marks[0][0]]
             if note and not (isinstance(item, Letter) and item.bold)]  # the title
    if not wanted:
        raise ValueError("The question is empty")
    if above:
        distance = edges(wanted)[0] - ABOVE_GAP - edges(above)[1]
        # An instruction beside the first question's number stays level.
        above = [lowered(item, distance) for item in above]
    return above + wanted


def covers(shape, size):
    """True for the coloured page behind everything."""
    xs = [x for line in shape.lines for x, _ in line]
    ys = [y for line in shape.lines for _, y in line]
    return (max(xs) - min(xs) > 0.98 * size[0]
            and max(ys) - min(ys) > 0.98 * size[1])


# ---- Ink -------------------------------------------------------------

def ink(pdf, sheet, place, hand=None, note=True, **settings):
    page = read_pdf(pdf)[0]
    return ink_items(question_items(page, place, note), hand,
                     underline_bold=sheet["ladder"].startswith("vector"),
                     **settings)
"""A whole lesson in a theme: the ladder, its cards, a PDF and ink.

Role: clean, store · Part of: worksheet_studio/theme

    pdf(sheet, home)            the finished lesson, for printing
    ink(sheet, home)            the same pages for GoodNotes
    pdf(sheet, home, answers=True)    the worked answers that have a page

theme=CHALK can be any theme.Theme, and stages=(4, 5) keeps part of a ladder.
The ordinary exports (output.py, notebook.py and guided_lesson.py) do not use
this, and nothing here changes what they make. Both files come from one Typst
source and one set of cards, so the PDF and the ink cannot disagree.

Cards go where teaching_plans.py puts them, and the stages between two cards
share their pages (themed_flow.py).
"""
from collections import namedtuple
from functools import lru_cache
import os
from pathlib import Path
import random

from goodink import my_hand, write_document
from goodink.paper import build_pdf
from goodink.pdf_page import read_pdf
from goodink.printed import box_of
from goodink.whole_page import write_page
from questionbank import gcse, ladders, teaching_cards

from . import guided_lesson, hand_maths, library, output, page_picture
from . import teaching_margin, themed_cards
from .card_ink import rgb
from .theme import CHALK, PAPER, Colours
from .themed_canvas import fill_pdf
from .themed_paper import MARKS, Dress, once

HOME = library.HOME / "themed"

PLAIN = "#set page(background:none)\n"          # a card has its own strip and tab

Made = namedtuple("Made", "path pages strokes missing")


@lru_cache(maxsize=None)
def taught():
    """Every (area, topic) in the Library."""
    return {(skill.area, skill.topic) for skill in gcse.build().skills.values()}


@lru_cache(maxsize=None)
def area_of(ladder):
    """The part of the Library a ladder is in, such as Geometry."""
    plan = ladders.LADDERS[ladder]
    homes = {area for area, topic in taught() if topic == plan.TOPIC}
    area = getattr(plan, "AREA", None) or homes.pop()
    if homes and area not in homes:
        raise ValueError("Expected one area for " + ladder)
    return area


def dress(sheet, theme=CHALK, ink=False, zones=False):
    topic = ladders.LADDERS[sheet["ladder"]].TOPIC
    return Dress(Colours(theme, area_of(sheet["ladder"])), topic,
                 str(sheet["seed"] or "A"), ink, zones)


def runs(sheet, stages=None, cards=True):
    """guided_lesson's runs: ("stages", 8, 10) or ("cards", [...])."""
    if not cards:
        return [("stages", *(stages or (1, len(sheet["sections"]))))]
    try:
        return guided_lesson.lesson(sheet, stages)
    except ValueError:                   # a ladder with no cards placed
        return [("stages", *(stages or (1, len(sheet["sections"]))))]


def assemble(sheet, look, stages=None, cards=True, drawn=True):
    """The Typst for a lesson. For ink, or without drawn, each card is an
    empty page."""
    parts = []
    for run in runs(sheet, stages, cards):
        if run[0] == "stages":
            parts.append(look.practice(sheet, *run[1:]))
        elif look.ink or not drawn:
            parts += [PLAIN] + [guided_lesson.EMPTY] * len(run[1])
        else:
            parts.append(PLAIN + page_picture.source(
                themed_cards.pictures(key, look.colours, look.topic)
                [teaching_cards.faces(key).index(face)] for key, face in run[1]))
    return once("\n".join(parts))


def source(sheet, theme=CHALK, stages=None, ink=False):
    return assemble(sheet, dress(sheet, theme, ink), stages)


def answer_source(sheet, theme=CHALK, stages=None, ink=False):
    """The worked answers to these stages. Those with a layout of their own
    start a page, and the rest share pages."""
    look = dress(sheet, theme, ink)
    first, last = stages or (1, len(sheet["sections"]))
    groups, tiers = [], teaching_margin.estimates(sheet)
    for stage in range(first, last + 1):
        own = look.own_answers(sheet, stage) is not None
        same = stage == first or (tiers[stage - 1] or (0, 0))[1] == (
            tiers[stage - 2] or (0, 0))[1]
        if groups and same and not own and not groups[-1][2]:
            groups[-1][1] = stage
        else:
            groups.append([stage, stage, own])
    return once("\n".join(
        look.answers(sheet, *group[:2]) for group in groups))


def written(look, text, compile):
    """text with the handwriting that it leaves places for. look knows which."""
    ink = look.role("ink").lstrip("#")
    return (hand_maths.define(look.equations, compile, my_hand(), ink)
            + hand_maths.define(look.titles, compile, my_hand(),
                                look.role("paper").lstrip("#"), "titles") + text)


def pdf(sheet, home=HOME, theme=CHALK, stages=None, answers=False, name=""):
    """The path of the PDF. An unfinished one is never left behind."""
    path = place(home, name or title(sheet, stages, answers), ".pdf")
    look = dress(sheet, theme)
    text = (answer_source(sheet, theme, stages) if answers
            else assemble(sheet, look, stages))
    with output.LOCK:
        compile = output.kits.typst().compile
        output.write(path, compile(text if answers else
                                   written(look, text, compile)))
    return path


def title(sheet, stages, answers):
    look = ladders.LADDERS[sheet["ladder"]].TOPIC
    return "%s - %s %s%s" % (
        look, sheet["seed"] or "A", "Worked answers" if answers else
        "Themed lesson", " stages %d-%d" % stages if stages else "")


def place(home, name, kind):
    home = Path(home)
    home.mkdir(parents=True, exist_ok=True)
    return home / (name + kind)


# ---- Ink ---------------------------------------------------------------

def kind_of(item):
    """What a marked shape stands for, or None for one to be drawn."""
    fill = getattr(item, "fill", None)
    return fill and MARKS.get("%02x%02x%02x" % tuple(
        round(255 * part) for part in fill))


def paper_shape(kind, box, look, size):
    """PDF drawing commands for one marked shape."""
    left, top, right, bottom = box
    wide, tall = right - left, bottom - top
    quiet, theme = look.role("quiet"), look.colours.theme
    if kind == "ruled":
        count = max(1, round(tall / theme.writing_gap))
        return [fill_pdf(quiet, left, top + tall * i / count - .4, wide, .8,
                         size[1]) for i in range(1, count + 1)]
    if kind == "dotted":
        return [fill_pdf(quiet, left + 6 + 14 * i, top + 6 + 14 * j, 1.5, 1.5,
                         size[1])
                for i in range(int(wide / 14)) for j in range(int(tall / 14))]
    if kind == "hair":
        return [fill_pdf(quiet, left, top, wide, .8, size[1])]
    colour = {"pale": look.colours.pale, "quiet": quiet}.get(kind, look.colours.main)
    return [fill_pdf(colour, left, top, wide, tall, size[1])]


def ink_page(printed, look, hand, seed):
    """(Page, what could not be written) for one page of marked Typst."""
    kinds = [kind_of(item) for item in printed.items]
    ground = rgb(look.colours.under(PAPER).lstrip("#"))
    shapes = [line for kind, item in zip(kinds, printed.items) if kind
              for line in paper_shape(kind, box_of(item.lines), look,
                                      printed.size)]
    printed.items[:] = [item for kind, item in zip(kinds, printed.items)
                        if not kind]
    return write_page(printed, hand, random.Random(seed), ground=ground,
                      paper=build_pdf(printed.size, "\n".join(shapes), ground))


def pages(sheet, theme=CHALK, stages=None, hand=None, cards=True, text=None):
    """(goodink Pages, characters that could not be written). text is the Typst
    when it is more than the lesson: with a closing challenge, or answers."""
    look, hand = dress(sheet, theme, True), hand or my_hand()
    with output.LOCK:
        printed = output.kits.typst().compile(
            text or assemble(sheet, look, stages, cards))
    empty = set(guided_lesson.empty_pages(printed))
    faces = iter([face for run in runs(sheet, stages, cards) if run[0] == "cards"
                  for face in run[1]])
    drawn, made, missing = {}, [], set()
    for number, printed_page in enumerate(read_pdf(printed)):
        if number in empty:
            key, face = next(faces)
            if key not in drawn:
                drawn[key] = themed_cards.render(
                    teaching_cards.BY_KEY[key], look.colours, look.topic, hand)
            made.append(drawn[key][teaching_cards.faces(key).index(face)].page)
            continue
        page, absent = ink_page(printed_page, look, hand, number)
        made.append(page)
        missing |= absent
    if next(faces, None) is not None:
        raise ValueError("A card has no page to go on")
    return made, missing


def ink_pages(printed, look, hand=None):
    """The same for any marked PDF that has no cards in it."""
    hand, made, missing = hand or my_hand(), [], set()
    for number, page in enumerate(read_pdf(printed)):
        written, absent = ink_page(page, look, hand, number)
        made.append(written)
        missing |= absent
    return made, missing


def save(home, name, made, missing, motion=False):
    path = place(home, name, ".goodnotes")
    unfinished = path.with_suffix(".part")
    try:
        from .motion.export import write as send_pages
        send_pages(str(unfinished), name, made, motion=motion)
        os.replace(str(unfinished), str(path))
    finally:
        if unfinished.exists():
            unfinished.unlink()
    return Made(path, len(made), sum(len(page.strokes) for page in made),
                sorted(missing))


def ink(sheet, home=HOME, theme=CHALK, stages=None, name=""):
    """Made(path, pages, strokes, characters that could not be written)"""
    made, missing = pages(sheet, theme, stages)
    return save(home, name or title(sheet, stages, False), made, missing)

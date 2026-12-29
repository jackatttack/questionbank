"""Render a teaching deck and replace the previous export only on success.

Role: store · Part of: worksheet_studio/teaching_cards

A .goodnotes page holds pen strokes over its plain paper. The optional
one-page PDF proofs use the same paths and live beside the standalone deck.
pictures() gives the same pages to a PDF, for a ladder with cards inside.
"""
from functools import lru_cache
import os
from pathlib import Path
import tempfile

from goodink import write_document
from goodink.paper import build_pdf, draw_lines
from goodink import my_hand
from questionbank import teaching_cards
from . import (
    algebra_cards, book_club_cards, geometry_cards, number_cards,
    probability_cards, proportion_cards, race_day_cards, rates_cards, ratio_cards,
    sports_day_cards, transform_cards, trig_cards)
from .card_ink import BLUE, FOREST, PAPER, Canvas

# The cards of a family, its name, who draws it, and its board colour.
FAMILIES = (
    (teaching_cards.NUMBER, "NUMBER", number_cards, BLUE),
    (teaching_cards.GEOMETRY, "GEOMETRY", geometry_cards, BLUE),
    (teaching_cards.ALGEBRA, "ALGEBRA", algebra_cards, FOREST),
    (teaching_cards.PROBABILITY, "PROBABILITY", probability_cards, BLUE),
    (teaching_cards.RACE_DAY, "RACE DAY", race_day_cards, BLUE),
    (teaching_cards.SPORTS_DAY, "SPORTS DAY", sports_day_cards, BLUE),
    (teaching_cards.BOOK_CLUB, "BOOK CLUB", book_club_cards, BLUE),
    (teaching_cards.TRIGONOMETRY, "TRIGONOMETRY", trig_cards, BLUE),
    (teaching_cards.RATIO, "RATIO", ratio_cards, BLUE),
    (teaching_cards.RATES, "RATES", rates_cards, BLUE),
    (teaching_cards.PROPORTION, "PROPORTION", proportion_cards, BLUE),
    (teaching_cards.TRANSFORMATIONS, "TRANSFORMATIONS", transform_cards, BLUE),
)


def render(cards, hand=None):
    """A Canvas for each page of each card, in reading order."""
    hand = hand or my_hand()
    pages = []
    for card in cards:
        members, family, artist, board = next(
            row for row in FAMILIES if card in row[0])
        for face in teaching_cards.faces(card.key):
            front = face == "front"
            canvas = Canvas(hand, front=front, board=board,
                            band=638 if card.key == "interest" else 650)
            colour = PAPER if front else BLUE
            label = family if front else family + "    /    " + card.title.upper()
            canvas.text(154, 35, label, 9, colour, 242)
            canvas.text(550, 35, "%02d" % (members.index(card) + 1), 10, colour)
            if front:
                artist.front(canvas, card)
            else:
                heading, draw = (artist.BACKS if face == "back"
                                 else artist.SECOND)[card.key]
                canvas.text(300, 83, heading, 34, board, bold=True)
                draw(canvas)
            canvas.page.teaching_face = (card.key, face)
            pages.append(canvas)
    return pages


def every_face(keys):
    """(card key, face) for every page of these cards."""
    return [(key, face) for key in keys for face in teaching_cards.faces(key)]


def faces(wanted, hand=None):
    """A goodink Page for each (card key, face), in that order."""
    drawn, pages = {}, []
    for key, face in wanted:
        if key not in drawn:
            drawn[key] = render([teaching_cards.BY_KEY[key]], hand)
        pages.append(drawn[key][teaching_cards.faces(key).index(face)].page)
    return pages


@lru_cache(maxsize=None)
def drawings(key):
    return tuple(canvas.svg() for canvas in render([teaching_cards.BY_KEY[key]]))


def pictures(wanted):
    """The same pages as SVG. Kept, so that a second PDF does not redraw."""
    return [drawings(key)[teaching_cards.faces(key).index(face)]
            for key, face in wanted]


def write(cards, path, proofs=False, hand=None, motion=False):
    """Return the document path. An empty selection is an error."""
    cards = tuple(cards)
    if not cards:
        raise ValueError("Choose at least one teaching card")
    path = Path(path)
    canvases = render(cards, hand)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=str(path.parent)) as folder:
        pending = Path(folder) / path.name
        from .motion.export import write as send_pages
        send_pages(str(pending), path.stem, [item.page for item in canvases], motion=motion)
        if proofs:
            names = every_face(card.key for card in cards)
            for item, name in zip(canvases, names):
                page = item.page
                proof = Path(folder) / ("%s_%s.pdf" % name)
                drawing = item.background + "\n" + draw_lines(page.size, page.strokes)
                proof.write_bytes(build_pdf(page.size, drawing, item.ground))
                os.replace(str(proof), str(path.parent / proof.name))
        os.replace(str(pending), str(path))
    return str(path)

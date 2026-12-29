"""Finished files in the new look: ladders, answers, worksheets and one question.

Role: store · Part of: worksheet_studio/theme

    ladder(request, front, answers, ink)       (path, characters left out)
    worksheet(bank, request, answers)          the path of its PDF
    worksheet_ink(bank, request, answers)      (path, characters left out)
    question_ink(sheet, stage, index, answer)  (strokes, size, left out)

request is the one that output.prepare takes, so the new look sends the same
set, stages, cards and closing challenge as the usual one. Nothing here is used
until the teacher turns the new look on.
"""
import hashlib

from goodink import my_hand
from goodink.pdf_page import read_pdf

from questionbank import ladders, teaching_cards

from . import challenge_paper, library, notebook, output, page_picture
from . import themed_cards, themed_focus, themed_lesson, themed_worksheet
from .theme import CHALK, Colours

HOME = library.HOME / "themed"


def named(request, answers):
    sheet, stages = request["sheet"], request["stages"]
    return "%s - %s%s%s" % (
        request["title"].replace(":", ""), sheet["seed"] or "A",
        " Answers" if answers else
        " Guided lesson" if request["mode"] == "guided" else "",
        " stages %d-%d" % stages if stages else "")


def ending(text, look, request, answers):
    """The same closing challenge, in the theme's colours."""
    if not request.get("ending"):
        return text
    return look.repaint(challenge_paper.append(
        text, request["ending"], "Set " + look.label, answers))


def ladder(request, front="", answers=False, ink=False, home=HOME, theme=CHALK, motion=False):
    sheet, stages = request["sheet"], request["stages"]
    cards = request["mode"] == "guided"
    name = named(request, answers)
    look = themed_lesson.dress(sheet, theme, ink)
    text = (themed_lesson.answer_source(sheet, theme, stages, ink) if answers
            else themed_lesson.assemble(sheet, look, stages, cards))
    text = ending(text, look, request, answers)
    if ink:
        pages, missing = themed_lesson.pages(
            sheet, theme, stages, cards=cards and not answers, text=text)
        if front:
            pages = [notebook.front_sheet(front)[0]] + pages
        made = themed_lesson.save(home / "ink", name, pages, missing,
                                  motion=motion and cards and not answers)
        return str(made.path), made.missing
    mark = hashlib.sha256((front + text).encode()).hexdigest()[:16]
    path = themed_lesson.place(home / "pdf" / mark, name, ".pdf")
    if not path.is_file():
        with output.LOCK:
            compile = output.kits.typst().compile
            output.write(path, compile(front + "\n" + themed_lesson.written(
                look, text, compile)))
        notebook.tidy(home / "pdf", keep=80, kind="*/*.pdf")
    return str(path), ()


def worksheet(bank, request, answers=False, home=HOME):
    return str(themed_worksheet.pdf(
        bank, request, home / "worksheets" / request["ladder"], answers))


def worksheet_ink(bank, request, answers=False, home=HOME):
    made = themed_worksheet.ink(bank, request, home / "ink", answers)
    return str(made.path), made.missing


def all_answers_ink(bank, requests, home=HOME):
    """The answers to several worksheets, in one document."""
    pages, missing = [], set()
    for request in requests:
        found, absent = themed_worksheet.ink_pages(bank, request, True)
        pages, missing = pages + found, missing | set(absent)
    made = themed_lesson.save(home / "ink", requests[0]["title"].replace(
        ":", "") + " worksheet answers", pages, missing)
    return str(made.path), made.missing


def card_pages(wanted, theme=CHALK):
    """goodink pages for [(card key, face), ...]"""
    drawn = {}
    for key, _ in wanted:
        if key not in drawn:
            card = teaching_cards.BY_KEY[key]
            area = themed_lesson.area_of(card.ladder)
            drawn[key] = dict(zip(teaching_cards.faces(key), themed_cards.render(
                card, Colours(theme, area), ladders.LADDERS[card.ladder].TOPIC)))
    return [drawn[key][face].page for key, face in wanted]


def cards_pdf(title, keys, home=HOME, theme=CHALK):
    pictures = []
    for key in keys:
        card = teaching_cards.BY_KEY[key]
        pictures += themed_cards.pictures(
            key, Colours(theme, themed_lesson.area_of(card.ladder)),
            ladders.LADDERS[card.ladder].TOPIC)
    path = themed_lesson.place(home / "pdf", title + " teaching cards", ".pdf")
    with output.LOCK:
        output.write(path, output.kits.typst().compile(
            page_picture.source(pictures)))
    return str(path)


def question_ink(sheet, stage, index, answer=False, theme=CHALK, hand=None):
    """One question by itself, or its answer, with the facts it needs. The
    badge behind its number is paper, so it is not among the strokes."""
    look = themed_lesson.dress(sheet, theme, True)
    text = themed_focus.source(look, sheet, stage)
    with output.LOCK:
        printed = output.kits.typst().compile(text)
    page = read_pdf(printed)[2 * index + bool(answer)]
    written, missing = themed_lesson.ink_page(page, look, hand or my_hand(), index)
    return written.strokes, written.size, sorted(missing)

"""A ladder with its teaching cards inside it, as one document.

Role: present, clean · Part of: worksheet_studio/teaching_cards

    source(sheet, grades, stages)     the printed ladder, with an empty page
                                      wherever cards go
    source(..., drawn=True)           the same ladder, with the cards in it,
                                      as a finished PDF
    gaps(sheet, stages)               the cards for each empty page, in order
    fill(pdf, pages, gaps, hand)      the written pages, with the cards in

The ladder prints as one document, so that its page numbers run right
through and leave the cards out. questionbank/teaching_plans.py says where
the cards go. output.prepare(mode="guided") and notebook.make(cards=...) make
the handwritten one. output.prepare(mode="lesson") makes the PDF.
"""


from goodink.pdf_page import Letter, read_pdf
from questionbank import teaching_plans

from . import page_picture, paper, teaching_output

MARK = "CARDPAGE"        # printed on an empty page, to find it again
EMPTY = ('#page(paper:"a4",header:none,footer:none)'
         '[#text(20pt)[%s]#counter(page).update(n => n - 1)]' % MARK)


def lesson(sheet, stages=None):
    plan = teaching_plans.plan_for(sheet)
    if plan is None:
        raise ValueError("No teaching cards are placed in %s version %d"
                         % (sheet["ladder"], sheet["version"]))
    return teaching_plans.runs(plan, *(stages or (1, len(sheet["sections"]))))


def card_pages(wanted):
    return page_picture.source(teaching_output.pictures(wanted))


def source(sheet, grades=True, stages=None, drawn=False):
    return "\n".join(
        (card_pages(run[1]) if drawn else EMPTY) if run[0] == "cards" else
        paper.source(sheet, grades=grades, stages=run[1:])
        for run in lesson(sheet, stages))


def gaps(sheet, stages=None):
    return [run[1] for run in lesson(sheet, stages) if run[0] == "cards"]


def empty_pages(pdf):
    return [number for number, page in enumerate(read_pdf(pdf))
            if "".join(item.text for item in page.items
                       if isinstance(item, Letter)).strip() == MARK]


def fill(pdf, pages, cards, hand=None):
    """Put each gap's cards in place of its empty page."""
    empty = empty_pages(pdf)
    if len(empty) != len(cards):
        raise ValueError("Expected %d pages for cards, found %d"
                         % (len(cards), len(empty)))
    filled = []
    for number, page in enumerate(pages):
        if number in empty:
            filled.extend(teaching_output.faces(cards[empty.index(number)], hand))
        else:
            filled.append(page)
    return filled

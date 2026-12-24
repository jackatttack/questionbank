"""Ratio practice and answer papers.

Role: present · Part of: worksheet_studio/ratio · Pure

Follows fraction_paper: the same Ivory page, teaching margin, stage
headings and answer cells, with counters drawn by ratio_print. The
ladder grows block by block, so pages carry a DRAFT marker until it is
published.
"""

from questionbank import ladders
from . import paper, teaching_margin, ratio_print
from .fraction_paper import text, prose, visible_figure, answer_cell


# ---- Settings (editable) ---------------------------------------------

TITLE = "Ratio"
DRAFT = True        # mark pages DRAFT until the full ladder is published
SINGLE = set()      # stage numbers that take a whole practice page


# ---- Page furniture --------------------------------------------------

def page_style(cards):
    if cards:
        return """
#set page(width:286pt,height:auto,
 margin:(x:9pt,top:6pt,bottom:14pt),fill:cream)
#set text(size:13pt)
"""

    return """
#set page(
 paper:"a4",
 margin:(left:20mm,right:10mm,top:15mm,bottom:17mm),
 fill:cream,
 footer:context [
  #set text(size:9pt,fill:forest)
  %s   ·   QuestionBank
  #h(1fr)
  #counter(page).display("1 / 1",both:true)
 ],
)
""" % TITLE


def heading(seed, key):
    kicker = "QUESTIONBANK   /   GCSE RATIO"
    if DRAFT:
        kicker += "   /   DRAFT"

    return "\n".join([
        '#text(9pt,fill:rust,weight:"bold")['
        '%s#h(1fr)%s   /   SET %s]'
        % (kicker, "ANSWERS" if key else "PRACTICE", seed or "A"),
        "#v(6pt)",
        "#line(length:100%,stroke:1pt+forest)",
        "#v(8pt)",
        '#text(23pt,fill:forest,weight:"bold")[%s]' % TITLE,
        "#v(15pt)",
    ])


def groups(count, key=False, cards=False):
    result = []
    i = 1

    while i <= count:
        if cards:
            size = 1
        elif key:
            size = min(3, count - i + 1)
        elif i in SINGLE or i == count or i + 1 in SINGLE:
            size = 1
        else:
            size = 2

        result.append(tuple(range(i, i + size)))
        i += size

    return result


# ---- Question cells --------------------------------------------------

def practice_cell(item, number, single, cards, mode):
    drawing = visible_figure(item, mode)
    parts = [
        "[",
        "#block(breakable:false,width:100%)[",
        '#text(11pt,fill:rust,weight:"bold")[%02d]' % number,
        "#v(6pt)",
    ]

    for i, line in enumerate(item["prompt"]):
        if i:
            parts.append("#v(6pt)")
        size = 15 if i and len(line) < 42 else 12
        parts.append("#text(%dpt)[%s]" % (size, prose(line)))

    if drawing:
        parts.extend([
            "#v(9pt)",
            "#align(center)[%s]"
            % ratio_print.render(drawing, 200 if single else 176),
        ])

    if not cards:
        if single:
            lines = 7 if drawing else 11
        else:
            lines = 3 if drawing else 5
        parts.extend(["#v(9pt)", "#work(%d)" % lines])

    parts.extend(["]", "]"])
    return "\n".join(parts)


# ---- Whole paper -----------------------------------------------------

def source(sheet, style=None, key=False, cards=False,
           grades=True, mode="teaching", stages=None):
    """Typst for a Ratio paper; stages=(first, last) prints only that range.

    Pages are grouped as for the full ladder, then stages outside the
    range are dropped, so question numbers and stage pairings match the
    full paper wherever both stages are printed.
    """
    if mode not in ("teaching", "supported", "independent"):
        raise ValueError("Unknown visual support mode")

    style = style or paper.STYLE
    visible = sheet if key else ladders.student(sheet)
    sections = visible["sections"]
    estimates = teaching_margin.estimates(sheet) if grades else None

    pages = groups(len(sections), key, cards)
    if stages:
        first, last = stages
        if not 1 <= first <= last <= len(sections):
            raise ValueError("Stage range outside the ladder")
        pages = [tuple(stage for stage in page if first <= stage <= last)
                 for page in pages]
        pages = [page for page in pages if page]
    out = [style, page_style(cards)]

    for page_index, stages in enumerate(pages):
        if page_index:
            out.append("#pagebreak()")

        if not cards:
            out.append(heading(sheet["seed"], key))

        for position, stage in enumerate(stages):
            group = sections[stage - 1]
            rows = group["questions"]
            single = len(stages) == 1

            if position:
                out.append("#v(20pt)" if key else "#v(26pt)")

            if not cards:
                estimate = estimates[stage - 1] if estimates else None
                marker = teaching_margin.marker(stage, estimate)
                out.append(
                    marker
                    + '#text(15pt,fill:forest,weight:"bold")[%s]'
                    % text(group["title"])
                )
                out.append("#v(6pt)")
                out.append("#line(length:100%,stroke:0.6pt+pale)")
                out.append("#v(12pt)")

            cells = []
            for i, item in enumerate(rows):
                number = (stage - 1) * 4 + i + 1
                if key:
                    cells.append(answer_cell(item, number))
                else:
                    cells.append(
                        practice_cell(item, number, single, cards, mode)
                    )

            columns = 1 if cards else 2
            gap = 12 if key else 22 if single else 13

            out.append(
                "#grid(columns:%d,column-gutter:22pt,"
                "row-gutter:%dpt,\n%s)"
                % (columns, gap, ",\n".join(cells))
            )

    return "\n".join(out)
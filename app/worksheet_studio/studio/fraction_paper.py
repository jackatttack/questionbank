"""Fractions practice and answer papers.

Role: present · Part of: worksheet_studio/fractions · Pure
"""

import re
import json

from questionbank import ladders
from questionbank.shorter_ladders import FRACTIONS
from . import paper, paper_style, teaching_margin, fraction_print


FRACTION = re.compile(r"(?<!\d)(\d+|□)/(\d+|□)")

PARTS = {part.KEY: part for part in FRACTIONS}

# Stages of the whole ladder that have a page of their own.
SINGLE = {
    1, 2, 3, 4, 9, 15, 16, 17,
    18, 19, 20, 21, 22, 23, 24, 25,
    26, 27, 29, 31, 33, 35, 36, 38, 39,
    40, 41, 42, 43, 44, 45,
}


def text(value):
    return "#" + json.dumps(str(value), ensure_ascii=False)


def prose(value):
    value = str(value).replace(" - ", " − ")

    recurring = re.search(r"(\d+\.\d*)\((\d+)\)", value)
    if recurring:
        prefix, digits = recurring.groups()
        marked = (
            "dot(%s)" % digits
            if len(digits) == 1
            else "overline(%s)" % digits
        )
        return (
            prose(value[:recurring.start()])
            + "$" + prefix + " " + marked + "$"
            + prose(value[recurring.end():])
        )

    symbolic = re.search(r"1/([ab])\b", value)
    if symbolic:
        return (
            prose(value[:symbolic.start()])
            + "$frac(1,%s)$" % symbolic.group(1)
            + prose(value[symbolic.end():])
        )
    out = []
    start = 0

    for match in FRACTION.finditer(value):
        if match.start() > start:
            out.append(text(value[start:match.start()]))

        a, b = match.groups()
        a = a if a != "□" else '"□"'
        b = b if b != "□" else '"□"'
        out.append("$frac(%s,%s)$" % (a, b))
        start = match.end()

    if start < len(value):
        out.append(text(value[start:]))

    return "".join(out)


def title_of(sheet):
    part = PARTS.get(sheet["ladder"])
    return part.TITLE if part else "Fractions"


def place_of(sheet):
    """Which stage of the whole ladder a stage of this sheet is."""
    part = PARTS.get(sheet["ladder"])
    return part.place if part else lambda stage: stage


def page_style(cards, title="Fractions"):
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
""" % title


def heading(seed, key, title="Fractions"):
    return "\n".join([
        '#text(9pt,fill:rust,weight:"bold")['
        'QUESTIONBANK   /   GCSE NUMBER'
        '#h(1fr)%s   /   SET %s]'
        % ("ANSWERS" if key else "PRACTICE", seed or "A"),
        "#v(6pt)",
        "#line(length:100%,stroke:1pt+forest)",
        "#v(8pt)",
        '#text(23pt,fill:forest,weight:"bold")[%s]' % title,
        "#v(15pt)",
    ])


def groups(count, key=False, cards=False, place=lambda stage: stage):
    result = []
    i = 1

    while i <= count:
        if cards:
            size = 1
        elif key:
            size = min(3, count-i+1)
        elif i == count or place(i) in SINGLE or place(i+1) in SINGLE:
            size = 1
        else:
            size = 2

        result.append(tuple(range(i, i+size)))
        i += size

    return result


def visible_figure(item, mode):
    figure = item.get("figure")
    if not figure:
        return None

    if figure["role"] == "essential":
        return figure["drawing"]

    if mode == "supported":
        return figure["drawing"]

    if mode == "teaching" and figure.get("teaching"):
        return figure["drawing"]

    return None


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
            % fraction_print.render(drawing, 200 if single else 176),
        ])

    if not cards:
        if single:
            lines = 7 if drawing else 11
        else:
            lines = 3 if drawing else 5

        parts.extend([
            "#v(9pt)",
            "#work(%d)" % lines,
        ])

    parts.extend(["]", "]"])
    return "\n".join(parts)


def answer_cell(item, number):
    return (
        '[#block(breakable:false,width:100%%)['
        '#text(10pt,fill:rust,weight:"bold")[%02d]'
        '#h(6pt)#text(11pt)[%s]]]'
        % (number, prose(item["result"]))
    )


def source(sheet, style=None, key=False, cards=False,
           grades=True, mode="teaching", stages=None):
    if mode not in ("teaching", "supported", "independent"):
        raise ValueError("Unknown visual support mode")

    style = style or paper.STYLE
    visible = sheet if key else ladders.student(sheet)
    sections = visible["sections"]
    estimates = teaching_margin.estimates(sheet) if grades else None

    title, place = title_of(sheet), place_of(sheet)
    pages = paper_style.within(
        groups(len(sections), key, cards, place), stages)
    out = [style, page_style(cards, title)]

    for page_index, printed in enumerate(pages):
        if page_index:
            out.append("#pagebreak()")

        if not cards:
            head = heading(sheet["seed"], key, title)
            before = (printed[0]-1)*4      # questions so far

            if not key and place(printed[0]) == 40:
                head = head.replace(
                    "QUESTIONBANK   /   GCSE NUMBER",
                    "FOUNDATION COMPLETE   /   Q%d" % before,
                ).replace(
                    "PRACTICE   /",
                    "HIGHER EXTENSION   /",
                )

            if not key and place(printed[0]) == 45:
                head = head.replace(
                    "QUESTIONBANK   /   GCSE NUMBER",
                    "HIGHER COMPLETE   /   Q%d" % before,
                ).replace(
                    "PRACTICE   /",
                    "OPTIONAL CHALLENGE   /",
                )

            out.append(head)

        for position, stage in enumerate(printed):
            group = sections[stage-1]
            rows = group["questions"]
            single = len(printed) == 1

            if position:
                out.append("#v(20pt)" if key else "#v(26pt)")

            if not cards:
                estimate = estimates[stage-1] if estimates else None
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
                number = (stage-1)*4+i+1
                if key:
                    cell = answer_cell(item, number)
                else:
                    cell = practice_cell(
                        item, number, single, cards, mode
                    )
                cells.append(cell)

            columns = 1 if cards else 2
            gap = 12 if key else 22 if single else 13

            out.append(
                "#grid(columns:%d,column-gutter:22pt,"
                "row-gutter:%dpt,\n%s)"
                % (columns, gap, ",\n".join(cells))
            )

    return "\n".join(out)
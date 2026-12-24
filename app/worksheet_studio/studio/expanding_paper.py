"""Expanding brackets v2 practice, key and gallery cards.

Role: present · Part of: worksheet_studio/expanding · Pure
"""

from questionbank import ladders

from . import expanding_print as art
from . import paper_style
from . import teaching_margin


# ---- Teaching settings -----------------------------------------------

FOUNDATION_END = 72
HIGHER_END = 96

INSTRUCTIONS = {
    1: "Expand each expression.",
    2: "Use the diagrams where provided. Show your reasoning.",
    3: "Expand each expression carefully.",
    4: "Pay particular attention to negative signs.",
    5: "Expand and simplify.",
    6: "Expand and simplify. Use index notation.",
    7: "Give exact answers. Simplify any fractions.",
    8: "Expand and collect like terms.",
    9: "Expand and simplify each expression.",
    10: "Expand and collect like powers of x.",
    11: "Show your reasoning and correct any mistakes.",
    12: "Form an expression and simplify it.",
    13: "Complete the grids where shown. Expand and simplify.",
    14: "Expand and simplify each product.",
    15: "Expand and simplify each product.",
    16: "Expand and simplify. Explain your reasoning where requested.",
    17: "Show your working and include suitable units.",
    18: "Expand and simplify without a calculator.",
    19: "Expand and collect like terms.",
    20: "Expand fully and collect like powers of x.",
    21: "Expand fully. Choose an efficient multiplication order.",
    22: "Give exact answers without using a calculator.",
    23: "Show your working and give suitable units where required.",
    24: "Give clear mathematical reasons for your conclusions.",
    25: "Optional challenge. Show complete mathematical arguments.",
}


def page_style(cards):
    if cards:
        return """
#set page(
 width:286pt,height:auto,
 margin:(x:9pt,top:6pt,bottom:14pt),
 fill:cream,
)
#set text(size:13pt)
"""

    return """
#set page(
 paper:"a4",
 margin:(left:20mm,right:10mm,top:15mm,bottom:17mm),
 fill:cream,
 footer:context [
  #set text(size:9pt,fill:forest)
  Expanding brackets   ·   QuestionBank
  #h(1fr)
  #counter(page).display("1 / 1",both:true)
 ],
)
"""


def heading(seed, stage, key, grades):
    left = "QUESTIONBANK   /   GCSE ALGEBRA"
    right = "ANSWERS" if key else "PRACTICE"

    if not key and stage == 19:
        left = "FOUNDATION COMPLETE   /   Q72"
        right = "HIGHER EXTENSION"

    if not key and stage == 25:
        left = "HIGHER COMPLETE   /   Q96"
        right = "OPTIONAL CHALLENGE"

    parts = [
        '#text(9pt,fill:rust,weight:"bold")[%s'
        '#h(1fr)%s   /   SET %s]'
        % (left, right, seed or "A"),
        "#v(7pt)",
        "#line(length:100%,stroke:1pt+forest)",
        "#v(9pt)",
        '#text(23pt,fill:forest,weight:"bold")'
        '[Expanding brackets]',
    ]

    if grades and not key:
        parts[-1] += "#h(1fr)" + teaching_margin.grade_note()

    parts.append("#v(16pt)")

    return "\n".join(parts)


def page_groups(count, key=False, cards=False):
    size = 3 if key and not cards else 1

    return [
        tuple(range(i, min(i+size, count+1)))
        for i in range(1, count+1, size)
    ]


def domain_note(q):
    domain = q.get("domain")

    if not domain:
        return ""

    lower = domain["greater_than"]

    drawing = q.get("figure", {}).get("drawing", {})
    unit = drawing.get("unit")

    prefix = (
        "Lengths in cm. " if unit == "cm" else ""
    )

    return (
        '#text(9pt,fill:forest)[%sTake $x > %d$. '
        'Diagram not to scale.]'
        % (prefix, lower)
    )


def practice_cell(q, number, hint, cards):
    area_page = not cards and 65 <= number <= 68

    parts = [
        "[#block(width:100%,breakable:false)[",
        '#text(11pt,fill:rust,weight:"bold")[Q%d]' % number,
        "#v(4pt)" if area_page else "#v(7pt)",
        art.prompt(q, 11 if area_page else 12),
    ]

    if "figure" in q:
        drawing = q["figure"]["drawing"]

        width = 205 if not cards else 210

        if drawing["shape"] == "cuboid":
            width = 200

        if drawing["shape"] == "cutout":
            width = 165

        if area_page:
            width = 140 if drawing["shape"] == "cutout" else 178

        parts.extend([
            "#v(5pt)" if area_page else "#v(10pt)",
            "#align(center)[%s]" % art.render(drawing, width),
        ])

    note = domain_note(q)

    if note:
        parts.extend([
            "#v(5pt)",
            note,
        ])

    if not cards:
        parts.extend([
            "#v(6pt)" if area_page else "#v(10pt)",
            "#work(%d)" % hint["working_lines"],
        ])

    parts.append("]]")

    return "\n".join(parts)


def key_cell(q, number):
    return "\n".join([
        "[#block(width:100%,breakable:false)[",
        '#text(10pt,fill:rust,weight:"bold")[Q%d]' % number,
        "#v(4pt)",
        art.answer(q, 12),
        "]]",
    ])


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    if (
        sheet["ladder"] != "expanding.full"
        or sheet["version"] != 2
    ):
        raise ValueError("Expected Expanding v2")

    visible = sheet if key else ladders.student(sheet)
    groups = visible["sections"]

    estimates = (
        teaching_margin.estimates(sheet)
        if grades and not cards and not key
        else None
    )

    pages = paper_style.within(page_groups(len(groups), key, cards), stages)

    parts = [style, page_style(cards)]

    for index, printed in enumerate(pages):
        if index:
            parts.append("#pagebreak()")

        if not cards:
            parts.append(heading(
                sheet["seed"], printed[0], key, grades
            ))

        for position, stage in enumerate(printed):
            group = groups[stage-1]
            originals = sheet["sections"][stage-1]["questions"]

            if position:
                parts.append("#v(18pt)")

            if not cards:
                estimate = estimates[stage-1] if estimates else None

                parts.extend([
                    teaching_margin.marker(stage, estimate)
                    + '#text(15pt,fill:forest,weight:"bold")[%s]'
                    % art.text(group["title"]),
                    "#v(6pt)",
                    "#line(length:100%,stroke:0.6pt+pale)",
                    "#v(9pt)",
                ])

                if not key:
                    parts.extend([
                        art.prose(INSTRUCTIONS[stage], 11),
                        "#v(16pt)",
                    ])

            cells = []

            for i, q in enumerate(group["questions"]):
                number = (stage-1)*4+i+1

                if key:
                    cell = key_cell(q, number)
                else:
                    cell = practice_cell(
                        q, number,
                        originals[i]["layout"],
                        cards,
                    )

                cells.append(cell)

            columns = 1 if cards else 2

            gap = 15 if cards else 12 if key else 26

            if stage == 17 and not cards and not key:
                gap = 16

            parts.append(
                "#grid(columns:%d,column-gutter:22pt,"
                "row-gutter:%dpt,\n%s)"
                % (columns, gap, ",\n".join(cells))
            )

    return "\n".join(parts)
"""Simplifying expressions practice, key and preview cards.

Role: present · Part of: worksheet_studio/simplifying · Pure

Follows the Expanding paper: algebra typeset as mathematics through
expanding_print, one instruction line under each stage title, grade
margins. Two stages share a practice page; stages=(first, last) prints
a range with the original question numbers.
"""

from questionbank import ladders
from questionbank import simplifying_plan as legacy_plan
from questionbank import simplifying_v2
from questionbank.shorter_ladders import SIMPLIFYING

from . import expanding_print as art
from . import teaching_margin
from .expanding_paper import domain_note


TITLE = "Simplifying expressions"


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
  %s   ·   QuestionBank
  #h(1fr)
  #counter(page).display("1 / 1",both:true)
 ],
)
""" % TITLE


def heading(seed, key, grades):
    parts = [
        '#text(9pt,fill:rust,weight:"bold")[QUESTIONBANK   /   GCSE ALGEBRA'
        '#h(1fr)%s   /   SET %s]' % ("ANSWERS" if key else "PRACTICE",
                                    seed or "A"),
        "#v(7pt)",
        "#line(length:100%,stroke:1pt+forest)",
        "#v(9pt)",
        '#text(23pt,fill:forest,weight:"bold")[%s]' % TITLE,
    ]
    if grades and not key:
        parts[-1] += "#h(1fr)" + teaching_margin.grade_note()
    parts.append("#v(16pt)")
    return "\n".join(parts)


def page_groups(count, key=False, cards=False):
    size = 1 if cards else 3 if key else 2
    return [tuple(range(i, min(i + size, count + 1)))
            for i in range(1, count + 1, size)]


def with_drawings_alone(groups):
    """Two stages to a page, but a stage with drawings has its own."""
    pages = []
    for stage, group in enumerate(groups, 1):
        drawn = any("figure" in q for q in group["questions"])
        room = pages and len(pages[-1]) == 1 and not drawn and not any(
            "figure" in q for q in groups[pages[-1][0] - 1]["questions"])
        if room:
            pages[-1] += (stage,)
        else:
            pages.append((stage,))
    return pages


BOTH = "Simplify each expression."      # the stage's line says this too


def practice_cell(q, number, hint, cards):
    parts = [
        "[#block(width:100%,breakable:false)[",
        '#text(11pt,fill:rust,weight:"bold")[Q%d]' % number,
        "#v(7pt)",
        art.prompt(q, 12),
    ]
    if "figure" in q:
        parts.extend([
            "#v(10pt)",
            "#align(center)[%s]" % art.render(q["figure"]["drawing"], 190),
        ])
    note = domain_note(q)
    if note:
        parts.extend(["#v(5pt)", note])
    if not cards:
        parts.extend(["#v(10pt)", "#work(%d)" % hint["working_lines"]])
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
    plans = {1: legacy_plan, 2: simplifying_v2, 3: SIMPLIFYING}
    plan = plans[sheet["version"]]
    if sheet["ladder"] != plan.KEY:
        raise ValueError("Expected Simplifying expressions")

    visible = sheet if key else ladders.student(sheet)
    groups = visible["sections"]
    estimates = (teaching_margin.estimates(sheet)
                 if grades and not cards and not key else None)

    pages = page_groups(len(groups), key, cards)
    if sheet["version"] >= SIMPLIFYING.VERSION and not (key or cards):
        pages = with_drawings_alone(groups)
    if stages:
        first, last = stages
        if not 1 <= first <= last <= len(groups):
            raise ValueError("Stage range outside the ladder")
        pages = [tuple(s for s in page if first <= s <= last)
                 for page in pages]
        pages = [page for page in pages if page]

    parts = [style, page_style(cards)]

    for index, page in enumerate(pages):
        if index:
            parts.append("#pagebreak()")
        if not cards:
            parts.append(heading(sheet["seed"], key, grades))

        for position, stage in enumerate(page):
            group = groups[stage - 1]
            originals = sheet["sections"][stage - 1]["questions"]

            if position:
                parts.append("#v(18pt)")

            if not cards:
                estimate = estimates[stage - 1] if estimates else None
                parts.extend([
                    # In a block, so each number sits beside its own title.
                    '#block(width:100%%,above:22pt)[%s#text(15pt,fill:forest,'
                    'weight:"bold")[%s]]' % (
                        teaching_margin.marker(stage, estimate),
                        art.text(group["title"])),
                    "#v(6pt)",
                    "#line(length:100%,stroke:0.6pt+pale)",
                    "#v(9pt)",
                ])
                if not key:
                    parts.extend([art.prose(plan.instruction(stage), 11),
                                  "#v(14pt)"])

            cells = []
            for i, q in enumerate(group["questions"]):
                number = (stage - 1) * 4 + i + 1
                if key:
                    cells.append(key_cell(q, number))
                else:
                    if not cards and all(row.get("prompt", [""])[0] == BOTH
                                         for row in group["questions"]):
                        q = dict(q, prompt=q["prompt"][1:])
                    cells.append(practice_cell(q, number,
                                               originals[i]["layout"], cards))

            columns = 1 if cards else 2
            gap = 15 if cards else 12 if key else 22
            parts.append(
                "#grid(columns:%d,column-gutter:22pt,row-gutter:%dpt,\n%s)"
                % (columns, gap, ",\n".join(cells))
            )

    return "\n".join(parts)
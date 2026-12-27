"""Substitution practice, key and preview cards.

Role: present · Part of: worksheet_studio/substitution · Pure

Laid out like the Simplifying and Expanding papers. Substitution needs
decimals, fractions of expressions and roots of expressions, which
expanding_print's converter refuses, so a small converter here writes
the same Typst maths: (x + 4)/3 as a fraction, √(x + 7) as sqrt,
separate letters, × and ÷. Prose and table cells come from
expanding_print. Tables of values are drawn as grids.
"""

import re

from questionbank import ladders, progression
from questionbank import substitution_plan as plan

from . import expanding_print as art
from . import teaching_margin
from . import paper_style
from . import stage_paper


TITLE = "Substitution"
TOKEN = re.compile(
    r"\^\([^()]*\)|\d+(?:\.\d+)?|[a-zA-Z]|√|∛|π|[⁻⁰¹²³⁴⁵⁶⁷⁸⁹ⁿ]+"
    r"|[()+,=×÷/<>?\-]|\s+")
# A fractional index written ^(p/q): unit fractions print as one glyph.
FRACTION_INDEX = re.compile(r"(-?)(\d+)/(\d+)")
UNIT_GLYPHS = {"2": "½", "3": "⅓", "4": "¼"}
# A run of superscripts is one index: ² prints ^2, ⁻³ ^(-3), ¹² ^(12).
SUPERSCRIPT = {"⁻": "-", "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4",
               "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "ⁿ": "n"}
NAMES = {"√": "sqrt", "∛": "cbrt", "×": "times", "÷": "div", "π": "pi"}


# ---- Mathematics ------------------------------------------------------

def convert(value):
    value = str(value).replace("−", "-")
    value = re.sub(r"([√∛])([a-zA-Z0-9]+)", r"\1(\2)", value)
    pieces = []
    cursor = 0
    for match in TOKEN.finditer(value):
        if match.start() != cursor:
            raise ValueError("Unsupported notation in " + value)
        token = match.group()
        cursor = match.end()
        if token.isspace():
            continue
        if token.startswith("^("):
            if not pieces:
                raise ValueError("Power without a base in " + value)
            pieces[-1] += index_text(token[2:-1])
            continue
        if token[0] in SUPERSCRIPT:
            if not pieces:
                raise ValueError("Power without a base in " + value)
            index = "".join(SUPERSCRIPT[ch] for ch in token)
            pieces[-1] += "^" + (index if len(index) == 1 else "(" + index + ")")
        elif token == "?":
            pieces.append('"?"')
        elif token == "(" and pieces and pieces[-1] == "sqrt":
            pieces[-1] = "sqrt("
        elif token == "(" and pieces and pieces[-1] == "cbrt":
            pieces[-1] = "root(3,"
        else:
            pieces.append(NAMES.get(token, token))
    if cursor != len(value) or not pieces:
        raise ValueError("Unsupported notation in " + value)
    return " ".join(pieces)


def index_text(inner):
    """A bracketed index: ^(1/2) prints ½, ^(-3/2) prints -3/2 on one
    line, ^(3x) prints 3x (teacher's picks A3 and A2, 18 Dec)."""
    inner = inner.replace("−", "-").strip()
    match = FRACTION_INDEX.fullmatch(inner)
    if match:
        sign, top, bottom = match.groups()
        if top == "1" and bottom in UNIT_GLYPHS:
            return '^("%s%s")' % ("−" if sign else "", UNIT_GLYPHS[bottom])
        return "^(%s%s slash %s)" % (sign, top, bottom)
    return "^(%s)" % convert(inner)


def is_math(value):
    if value == "π":
        return bool(convert(value))
    if re.search(r"[A-Za-z]{3,}", value):
        return False
    try:
        convert(value)
    except ValueError:
        return False
    return bool(re.search(r"[0-9a-zA-Z]", value))


def maths(value, size=14, colour=None):
    options = "%spt" % size + (",fill:" + colour if colour else "")
    return "#text(%s)[$%s$]" % (options, convert(value))


def line(value, size=12, colour=None):
    if is_math(value):
        return maths(value, size, colour)
    return art.prose(value, size, colour)


def value_table(drawing, width=230):
    inputs = drawing["inputs"]
    first = 34
    other = round((width - first) / len(inputs), 2)
    shade = 'rgb("#e7f0e9")'
    cells = [art.table_cell(maths(drawing["variable"], 12, "forest"),
                            first, 26, shade)]
    cells += [art.table_cell(maths(v, 12, "forest"), other, 26, shade)
              for v in inputs]
    cells.append(art.table_cell(maths("y", 12, "forest"), first, 30, shade))
    cells += [art.table_cell("", other, 30) for _ in inputs]
    columns = ",".join(["%spt" % first] + ["%spt" % other] * len(inputs))
    return "#grid(columns:(%s),gutter:0pt,\n%s)" % (columns, ",\n".join(cells))


# ---- Pages -------------------------------------------------------------

def page_style(cards, title=TITLE):
    return paper_style.page_style(cards, title)


def heading(seed, key, grades, title=TITLE):
    return paper_style.heading(seed, key, grades, title)


def page_groups(count, key=False, cards=False):
    size = 1 if cards else 3 if key else 2
    return [tuple(range(i, min(i + size, count + 1)))
            for i in range(1, count + 1, size)]


def practice_cell(q, number, hint, cards):
    parts = [
        "[#block(width:100%,breakable:false)[",
        '#text(11pt,fill:rust,weight:"bold")[Q%d]' % number,
        "#v(7pt)",
    ]
    for i, value in enumerate(q["prompt"]):
        if i:
            parts.append("#v(4pt)")
        parts.append(line(value, 14 if is_math(value) else 12))
    if "figure" in q:
        parts.extend(["#v(9pt)",
                      "#align(center)[%s]" % value_table(q["figure"]["drawing"])])
    if not cards:
        parts.extend(["#v(10pt)", "#work(%d)" % hint["working_lines"]])
    parts.append("]]")
    return "\n".join(parts)


def key_cell(q, number):
    parts = [
        "[#block(width:100%,breakable:false)[",
        '#text(10pt,fill:rust,weight:"bold")[Q%d]' % number,
        "#v(4pt)",
        line(q["result"], 12, "forest"),
    ]
    if "solution" in q:
        parts.extend(["#v(3pt)", art.prose(q["solution"][1], 10)])
    parts.append("]]")
    return "\n".join(parts)


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    from questionbank import substitution_v2
    plans = {1: plan, 2: substitution_v2}
    if sheet["ladder"] != plan.KEY:
        raise ValueError("Expected Substitution")
    edition = plans[sheet["version"]]
    return compose(sheet, edition, TITLE, style, key, cards, grades, stages)


def compose(sheet, ladder_plan, title, style, key=False, cards=False,
            grades=True, stages=None, once=None):
    """Any ladder laid out like Substitution: stage headings, instructions
    from ladder_plan, two-column question cells and compact keys
    (Formulae uses this too).

    once is {stage: phrases} for words that the stage's line has said. A page
    leaves them out of its questions. A card or a lone question keeps them.
    """
    visible = sheet if key else ladders.student(sheet)
    groups = visible["sections"]
    estimates = (teaching_margin.estimates(sheet)
                 if grades and not cards and not key else None)

    pages = page_groups(len(groups), key, cards)
    if stages:
        first, last = stages
        if not 1 <= first <= last <= len(groups):
            raise ValueError("Stage range outside the ladder")
        pages = [tuple(s for s in page if first <= s <= last)
                 for page in pages]
        pages = [page for page in pages if page]

    parts = [style, page_style(cards, title)]
    crossing = None if cards or key else progression.transition(sheet)

    for index, page in enumerate(pages):
        if index:
            parts.append("#pagebreak()")
        if not cards:
            parts.append(heading(sheet["seed"], key, grades, title))

        for position, stage in enumerate(page):
            group = groups[stage - 1]
            originals = sheet["sections"][stage - 1]["questions"]

            if position:
                parts.append("#v(18pt)")

            if crossing and stage == crossing["foundation_stages"] + 1:
                parts.append(stage_paper.banner(
                    "FOUNDATION COMPLETE   /   Q%d"
                    % crossing["foundation_questions"], "HIGHER"))
            if not cards:
                estimate = estimates[stage - 1] if estimates else None
                # Sticky, so a title never ends one page while its questions
                # start the next.
                parts.append("#block(width:100%,above:0pt,below:0pt,"
                             "breakable:false,sticky:true)[")
                parts.extend([
                    # In a block, so each number sits beside its own title.
                    "#block(width:100%%,height:0pt,above:0pt,below:0pt)[%s]"
                    % teaching_margin.marker(stage, estimate),
                    '#text(15pt,fill:forest,weight:"bold")[%s]'
                    % art.text(group["title"]),
                    "#v(6pt)",
                    "#line(length:100%,stroke:0.6pt+pale)",
                    "#v(9pt)",
                ])
                if not key:
                    parts.extend([art.prose(ladder_plan.instruction(stage), 11),
                                  "#v(14pt)"])
                parts.append("]")

            cells = []
            for i, q in enumerate(group["questions"]):
                number = (stage - 1) * 4 + i + 1
                if key:
                    cells.append(key_cell(q, number))
                else:
                    if once and not cards and len(originals) > 1:
                        q = dict(q, prompt=stage_paper.without(
                            q["prompt"], once.get(stage, ())))
                    cells.append(practice_cell(q, number,
                                               originals[i]["layout"], cards))

            columns = 1 if cards else 2
            gap = 15 if cards else 12 if key else 22
            parts.append(
                "#grid(columns:%d,column-gutter:22pt,row-gutter:%dpt,\n%s)"
                % (columns, gap, ",\n".join(cells))
            )

    return "\n".join(parts)
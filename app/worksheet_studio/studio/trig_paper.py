"""Right-angled trigonometry practice, worked answers and preview cards.

Role: present · Part of: worksheet_studio/trigonometry · Pure

Four related diagrams share a page. The two columns preserve the
reference-angle contrasts authored in the teaching sequence.
"""

import json
import re

from questionbank import ladders, trig_right
from questionbank.trig_moves import reworded
from questionbank.shorter_ladders import TRIGONOMETRY
from . import geometry_typst, stage_paper, teaching_margin, trapezium_print


TITLE = "Right-angled trigonometry"
EDITIONS = {trig_right.VERSION: trig_right, TRIGONOMETRY.VERSION: TRIGONOMETRY}
PRINT_WIDTH = 218
CARD_WIDTH = 226
ANSWER_WIDTH = 174

NAMING = ("Label", "Which", "Write")     # prompts that need no calculation

EQUATION = re.compile(
    r"^(sin|cos|tan)\((θ|[0-9]+°)\) = ([OAHx0-9]+)/([OAHx0-9]+)$")
CLASSIFICATION = re.compile(r"^P = ([OAH]), Q = ([OAH])$")


def text(value):
    return "#" + json.dumps(str(value), ensure_ascii=False)


NUMBER = r"[0-9]+(?:\.[0-9]+)?"
FUNCTION = r"(?:sin|cos|tan)\([0-9]+°\)"
TERM = r"(?:%s|%s|x)" % (NUMBER, FUNCTION)
FRACTION = re.compile(r"^(%s)/(%s)$" % (TERM, TERM))
PRODUCT = re.compile(r"^(%s) × (%s)$" % (TERM, TERM))
COEFFICIENT = re.compile(r"^(%s)x$" % NUMBER)
SIMPLE = re.compile(r"^%s$" % TERM)
FUNCTION_VALUE = re.compile(r"^(sin|cos|tan)\(([0-9]+)°\)$")


def term(value):
    match = FUNCTION_VALUE.fullmatch(value)
    if match:
        return "%s(%s degree)" % match.groups()

    if SIMPLE.fullmatch(value):
        return value

    match = COEFFICIENT.fullmatch(value)
    if match:
        return match.group(1) + " x"

    match = FRACTION.fullmatch(value)
    if match:
        return "frac(%s, %s)" % tuple(term(v) for v in match.groups())

    match = PRODUCT.fullmatch(value)
    if match:
        return "%s times %s" % tuple(term(v) for v in match.groups())

    raise ValueError("Unsupported trigonometric term: " + value)


def length_notation(value):
    for symbol, typst in ((" = ", "="), (" ≈ ", "approx")):
        if value.count(symbol) == 1:
            first, second = value.split(symbol)
            try:
                return "$%s %s %s$" % (
                    term(first), typst, term(second))
            except ValueError:
                return None
    return None


ANGLE_FACT = re.compile(
    r"^(sin|cos|tan)\((θ|[0-9]+°)\) (=|≈) "
    r"([0-9]+(?:\.[0-9]+)?(?:/[0-9]+)?)$")

ANGLE_RESULT = re.compile(
    r"^θ (=|≈) ([0-9]+(?:\.[0-9]+)?)°$")

INVERSE_STEP = re.compile(
    r"^θ (=|≈) (sin|cos|tan)⁻¹\("
    r"([0-9]+(?:\.[0-9]+)?(?:/[0-9]+)?)\)$")


def relation(symbol):
    return "approx" if symbol == "≈" else "="


def angle_notation(value):
    """Typeset only recognised angle facts and inverse operations."""
    match = ANGLE_RESULT.fullmatch(value)
    if match:
        symbol, amount = match.groups()
        return "$theta %s %s degree$" % (
            relation(symbol), amount)

    match = INVERSE_STEP.fullmatch(value)
    if match:
        symbol, name, ratio = match.groups()
        return "$theta %s %s^(-1)(%s)$" % (
            relation(symbol), name, term(ratio))

    match = ANGLE_FACT.fullmatch(value)
    if match:
        name, angle, symbol, ratio = match.groups()
        argument = (
            "theta" if angle == "θ"
            else angle[:-1] + " degree")
        return "$%s(%s) %s %s$" % (
            name, argument, relation(symbol), term(ratio))

    return None


def notation(value):
    converted = trapezium_print.notation(value)
    if converted is not None:
        return converted

    converted = angle_notation(value)
    if converted is not None:
        return converted

    match = EQUATION.fullmatch(value)
    if match:
        name, angle, top, bottom = match.groups()
        angle = "theta" if angle == "θ" else angle[:-1] + " degree"
        return "$%s(%s) = frac(%s, %s)$" % (
            name, angle, top, bottom)

    match = CLASSIFICATION.fullmatch(value)
    if match:
        first, second = match.groups()
        return "$P = %s, quad Q = %s$" % (first, second)

    converted = length_notation(value)
    if converted is not None:
        return converted

    return text(value)


def page_style(cards):
    if cards:
        return """
#set page(width:286pt,height:auto,
  margin:(x:9pt,top:7pt,bottom:14pt),fill:cream)
#set text(size:13pt)
"""

    return """
#set page(
  paper:"a4",
  margin:(left:20mm,right:10mm,top:15mm,bottom:17mm),
  fill:cream,
  footer:context [
    #set text(size:9pt,fill:forest)
    Right-angled trigonometry
    #h(1fr)
    QuestionBank
    #h(1fr)
    #counter(page).display("1 / 1",both:true)
  ],
)
"""


def heading(group, stage, seed, key, estimate, grades, said):
    parts = [
        '#text(9pt,fill:rust,weight:"bold")['
        'QUESTIONBANK   /   GCSE GEOMETRY'
        '#h(1fr)%s   /   SET %s]'
        % ("WORKED ANSWERS" if key else "PRACTICE", seed or "A"),
        "#v(7pt)",
        "#line(length:100%,stroke:1pt+forest)",
        "#v(10pt)",
        '#text(23pt,fill:forest,weight:"bold")[%s]' % TITLE,
        "#v(8pt)",
    ]

    if key:
        parts.append(
            '#text(15pt,fill:forest,weight:"bold")[%02d   %s]'
            % (stage, text(group["title"])))
    else:
        parts.append(
            teaching_margin.marker(stage, estimate)
            + '#text(15pt,fill:forest,weight:"bold")[%s]'
            % text(group["title"]))
        parts.extend([
            "#v(7pt)",
            "#text(11pt)[%s]" % text(said),
        ])
        if grades:
            parts.extend(["#v(4pt)", teaching_margin.grade_note()])

    parts.extend([
        "#v(11pt)",
        "#line(length:100%,stroke:0.55pt+pale)",
        "#v(14pt)",
    ])
    return "\n".join(parts)


def number_label(number):
    return '#text(11pt,fill:rust,weight:"bold")[Q%d]' % number


def diagram(figure, width):
    return "#align(center)[%s]" % geometry_typst.figure(
        figure, width=width)


def judgement_cell(q, number):
    """Use one shared instruction for a page of angle judgements."""
    prompt = q["prompt"]

    if len(prompt) != 4 or "figure" not in q:
        raise ValueError("Expected a diagram and a pupil's claim")

    return "\n".join([
        "[#block(width:100%,breakable:false)[",
        number_label(number),
        "#v(3pt)",
        diagram(q["figure"], 186),
        "#v(5pt)",
        "#text(10.5pt)[%s] #h(3pt) #text(12pt)[%s]"
        % (text(prompt[1]), notation(prompt[2])),
        "#v(8pt)",
        "#work(4)",
        "]]",
    ])


def practice_cell(q, number, cards, local=True):
    """local prints the question's own instruction. It is left out when the
    line above the stage has said the same thing for all four."""
    parts = [
        "[#block(width:100%,breakable:false)[",
        number_label(number),
        "#v(5pt)",
    ]

    prompt = q["prompt"]
    has_figure = "figure" in q

    if has_figure:
        parts.append(diagram(
            q["figure"], CARD_WIDTH if cards else PRINT_WIDTH))

    if local:
        parts.extend([
            "#v(5pt)",
            "#text(11pt)[%s]" % text(prompt[0]),
        ])

    for line in prompt[1:]:
        converted = notation(line)
        size = 15 if converted.startswith("$") else 11
        if not has_figure and converted.startswith("$"):
            size = 17
            parts.append("#v(12pt)")
        parts.extend([
            "#v(5pt)",
            "#text(%dpt)[%s]" % (size, converted),
        ])

    if not cards:
        if not has_figure:
            lines = 5 if len(prompt) >= 3 else 7
        elif not prompt[0].startswith(NAMING):
            lines = 4 if len(prompt) > 1 else 5
        else:
            lines = 3 if len(prompt) > 1 else 2

        parts.extend(["#v(10pt)", "#work(%d)" % lines])

    parts.append("]]")
    return "\n".join(parts)


def answer_cell(q, number):
    """Keep each calculation together with its diagram and reasoning."""
    result, reason = q["solution"]
    model = q["trig_model"]
    solving = model["task"] in (
        "numeric_length", "trig_length",
        "reverse_angle", "inverse_angle", "angle_diagram",
    )
    claim = q.get("claim_check")

    parts = [
        "[#block(width:100%,breakable:false)[",
        number_label(number),
        "#v(9pt)",
    ]

    if "figure" in q:
        if claim and model["task"] == "angle_diagram":
            width = 128
        else:
            width = 138 if solving else ANSWER_WIDTH
        parts.extend([diagram(q["figure"], width), "#v(9pt)"])

    if claim:
        parts.extend([
            "#text(9.5pt,fill:rust)[Proposed answer] "
            "#h(4pt)#text(10.5pt)[%s]" % notation(claim["claim"]),
            "#v(9pt)",
        ])

    if solving:
        lines = []
        for step in q["teaching_steps"]:
            value = step["value"]
            if value == result:
                continue

            if step["kind"] == "maths":
                converted = notation(value)
                if not converted.startswith("$"):
                    raise ValueError("Unrecognised working: " + value)
                lines.append("[#text(11pt)[%s]]" % converted)
            elif not (claim and value == reason):
                lines.append("[#text(9.5pt)[%s]]" % text(reworded(value)))

        if lines:
            parts.append(
                "#stack(dir:ttb,spacing:7pt,\n%s)"
                % ",\n".join(lines))

        if claim:
            parts.extend([
                "#v(9pt)",
                "#text(9.5pt)[%s]" % text(reworded(reason)),
            ])

    else:
        parts.append("#text(10pt)[%s]" % text(reworded(reason)))
        for step in q.get("teaching_steps", ()):
            if step["kind"] == "maths" and step["value"] != result:
                parts.extend([
                    "#v(9pt)",
                    "#text(11pt)[%s]" % notation(step["value"]),
                ])

    parts.extend([
        "#v(9pt)",
        '#text(13pt,fill:forest,weight:"bold")[%s]' % notation(result),
        "]]",
    ])
    return "\n".join(parts)


def without_task(rows, said):
    """The questions without "Find the acute angle.", which their line says."""
    if len(rows) == 1 or said != "Find each acute angle.":
        return rows
    return [dict(q, prompt=[q["prompt"][0].replace(
        "Find the acute angle. ", "")] + q["prompt"][1:]) for q in rows]


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    plan = EDITIONS.get(sheet["version"])
    if plan is None or sheet["ladder"] != plan.KEY:
        raise ValueError("Unknown trigonometry edition")
    if key and cards:
        raise ValueError("Choose answers or preview cards")

    visible = sheet if key else ladders.student(sheet)
    groups = visible["sections"]
    first, last = stages or (1, len(groups))

    if not 1 <= first <= last <= len(groups):
        raise ValueError("Stage range outside trigonometry ladder")

    estimates = None
    if grades and not cards and not key:
        estimates = teaching_margin.estimates(sheet)

    parts = [style, page_style(cards)]
    crossings = {} if cards or key else stage_paper.crossings(sheet)

    for stage in range(first, last+1):
        group = groups[stage-1]
        rows = group["questions"]
        said = reworded(plan.instruction(stage))
        if len(rows) not in (1, 4):          # one, when it is copied alone
            raise ValueError("Expected four trigonometry questions")
        rows = without_task(rows, said)

        if stage != first:
            parts.append("#pagebreak()")

        if cards:
            parts.extend([
                '#text(12pt,fill:forest,weight:"bold")[%s]'
                % text(group["title"]),
                "#v(6pt)",
                "#text(10pt)[%s]" % text(said),
                "#v(12pt)",
            ])
        else:
            if stage in crossings:
                parts.append(crossings[stage])
            parts.append(heading(
                group, stage, visible["seed"], key,
                estimates[stage-1] if estimates else None,
                grades, said))

        local = len(rows) == 1 or len({q["prompt"][0] for q in rows}) > 1
        cells = []
        for i, q in enumerate(rows):
            number = (stage-1)*4+i+1
            if q.get("figure", {}).get("kind") == "right_trapezium":
                cell = (
                    trapezium_print.answer_cell(q, number)
                    if key else
                    trapezium_print.practice_cell(
                        q, number, cards, local, len(rows) == 1))
            elif key:
                cell = answer_cell(q, number)
            elif not cards and all(
                    len(row["prompt"]) == 4 for row in rows):
                cell = judgement_cell(q, number)
            else:
                cell = practice_cell(q, number, cards, local)
            cells.append(cell)

        parts.append(
            "#grid(columns:%d,column-gutter:20pt,"
            "row-gutter:%dpt,\n%s)"
            % (1 if cards else 2, 18 if cards else 15 if key else 26,
               ",\n".join(cells)))

    return "\n".join(parts)
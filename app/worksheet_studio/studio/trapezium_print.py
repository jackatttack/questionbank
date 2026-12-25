"""Native working and connected trapezium presentation.

Role: present · Part of: worksheet_studio/trigonometry · Pure
"""

import re
import json

from . import geometry_typst, trapezium_scene


PRACTICE_WIDTH = 187
CARD_WIDTH = 225
ANSWER_WIDTH = 145

RULES = (
    (r"d = (\d+) − (\d+) = (\d+)",
     r"d = \1 - \2 = \3"),

    (r"tan\((\d+)°\) = h/(\d+)",
     r"tan(\1 degree) = frac(h, \2)"),

    (r"cos\((\d+)°\) = (\d+)/s",
     r"cos(\1 degree) = frac(\2, s)"),

    (r"h = (\d+) × tan\((\d+)°\)",
     r"h = \1 times tan(\2 degree)"),

    (r"s = (\d+)/cos\((\d+)°\)",
     r"s = frac(\1, cos(\2 degree))"),

    (r"P = (\d+) \+ (\d+) \+ h \+ s",
     r"P = \1 + \2 + h + s"),

    (r"A = \((\d+) \+ (\d+)\) × h/2",
     r"A = frac((\1 + \2) times h, 2)"),
)

RESULT = re.compile(
    r"^([dhsPA]) (=|≈) ([0-9]+(?:\.[0-9]+)?) (cm²|cm)$")


def text(value):
    return "#" + json.dumps(str(value), ensure_ascii=False)


def notation(value):
    match = RESULT.fullmatch(value)
    if match:
        symbol, operation, amount, unit = match.groups()
        operation = "=" if operation == "=" else "approx"
        unit = '"cm"^2' if unit == "cm²" else '"cm"'
        return "$%s %s %s thin %s$" % (
            symbol, operation, amount, unit)

    for pattern, replacement in RULES:
        match = re.fullmatch(pattern, value)
        if match:
            return "$" + match.expand(replacement) + "$"

    return None


def diagram(figure, width):
    return "#align(center)[%s]" % geometry_typst.figure(
        figure, width=width)


def number_label(number):
    return '#text(11pt,fill:rust,weight:"bold")[Q%d]' % number


def practice_cell(q, number, cards, local=True, alone=False):
    figure = q["figure"]
    prompt = q["prompt"]
    independent = figure["support"] == "hidden"      # its line says how
    claim = len(prompt) > 1

    width = CARD_WIDTH if cards else PRACTICE_WIDTH
    if not cards and claim:
        width = 168

    parts = [
        "[#block(width:100%,breakable:false)[",
        number_label(number),
        "#v(3pt)",
        diagram(figure, width),
    ]

    if local:
        instruction = prompt[0]
        if independent and not alone:
            instruction = instruction.replace(
                " Give your answer to one decimal place.", "")
        parts.extend([
            "#v(4pt)",
            "#text(11pt)[%s]" % text(instruction),
        ])

    if claim:
        if len(prompt) != 4:
            raise ValueError("Expected a proposed measurement")
        proposal = notation(prompt[2])
        if proposal is None:
            raise ValueError("Unrecognised proposed measurement")

        parts.extend([
            "#v(4pt)",
            "#text(10pt)[%s] #h(3pt)#text(11pt)[%s]"
            % (text(prompt[1]), proposal),
            "#v(3pt)",
            "#text(10pt)[%s]" % text(prompt[3]),
        ])

    if not cards:
        lines = 4 if claim else 6
        if "run" in figure["labels"]:
            lines = 3
        parts.extend(["#v(7pt)", "#work(%d)" % lines])

    parts.append("]]")
    return "\n".join(parts)


def answer_cell(q, number):
    result, reason = q["solution"]
    model = q["trig_model"]
    claim = q.get("claim_check")
    figure = trapezium_scene.worked_figure(q["figure"])

    target = model["target"]
    if target == "difference":
        figure["labels"].pop("height", None)
        figure["labels"].pop("slope", None)
    elif target in ("height", "area"):
        figure["labels"].pop("slope", None)
    elif target == "slope":
        figure["labels"].pop("height", None)

    parts = [
        "[#block(width:100%,breakable:false)[",
        number_label(number),
        "#v(9pt)",
        diagram(figure, 132 if claim else ANSWER_WIDTH),
        "#v(9pt)",
    ]

    if claim:
        parts.extend([
            "#text(9.5pt,fill:rust)[Proposed] "
            "#h(3pt)#text(10pt)[%s]" % notation(claim["claim"]),
            "#v(9pt)",
        ])

    lines = []

    for step in q["teaching_steps"]:
        value = step["value"]
        if value == result or (claim and value == reason):
            continue

        if step["kind"] == "maths":
            converted = notation(value)
            if converted is None:
                raise ValueError("Unknown trapezium working: " + value)
            lines.append("[#text(10.5pt)[%s]]" % converted)
        else:
            lines.append("[#text(9.5pt)[%s]]" % text(value))

    if lines:
        parts.append(
            "#stack(dir:ttb,spacing:7pt,\n%s)"
            % ",\n".join(lines))

    if claim:
        parts.extend([
            "#v(9pt)",
            "#text(9.5pt)[%s]" % text(reason),
        ])

    final = notation(result)
    if final is None:
        raise ValueError("Unknown trapezium result: " + result)

    parts.extend([
        "#v(9pt)",
        '#text(12pt,fill:forest,weight:"bold")[%s]' % final,
        "]]",
    ])

    return "\n".join(parts)
"""Worked Fractions solutions and completed mathematical illustrations.

Role: present · Part of: worksheet_studio/fractions · Pure
"""

import json

from fractions import Fraction

from . import paper, fraction_print, geometry_typst
from .fraction_paper import PARTS, place_of, prose, text, title_of
from .fraction_scene import (
    FractionScene, GREEN, PALE, PEACH, RUST, DEEP, PAPER,
)


# ---- Presentation settings -------------------------------------------

DRAWING_WIDTH = 185
SOLUTION_SIZE = 11
PROMPT_SIZE = 11

SPLIT_STAGES = {
    23, 24, 29, 31, 32, 34, 35, 36, 37,
    41, 42, 43, 44, 45,
}


def value(record):
    return Fraction(
        record["numerator"], record["denominator"]
    )


def quantity(number, unit=""):
    number = str(number)
    if unit == "£":
        return "£" + number
    return (number + " " + unit).strip()


# ---- Completed illustrations -----------------------------------------

def completed_bar(d):
    s = FractionScene("completed_bar", 143)

    n = d["parts"]
    given = d["given_parts"]
    width = 320 / n

    s.bar("whole", 20, 40, 320, 52, n, given, GREEN, PALE)

    s.bracket(
        "given", 20, 20+given*width, 34,
        quantity(given*d["unit_length"], d.get("unit", "")),
        above=True,
    )
    s.bracket(
        "total", 20, 340, 99,
        quantity(d["total_length"], d.get("unit", "")),
    )

    return s.result()


def completed_quantity(d):
    s = FractionScene("completed_quantity_bar", 154)

    n = d["parts"]
    selected = d["selected_parts"]
    width = 320 / n
    unit = d.get("unit", "")

    s.bar("whole", 20, 43, 320, 52, n, selected, GREEN, PALE)

    s.bracket(
        "total", 20, 340, 36,
        quantity(value(d["whole"]), unit),
        above=True,
    )

    split = 20 + selected*width

    if selected:
        s.bracket(
            "selected", 20, split, 102,
            quantity(value(d["selected"]), unit),
        )

    if selected < n:
        s.bracket(
            "remaining", split, 340, 102,
            quantity(value(d["remaining"]), unit),
        )

    return s.result()


def completed_additive(d):
    s = FractionScene("completed_additive_bars", 205)

    terms = d["converted"]
    result = d["unreduced"]

    denominator = result["denominator"]
    whole_count = max(
        1,
        max(
            (t["numerator"] + denominator-1)//denominator
            for t in list(terms) + [result]
        ),
    )

    units = whole_count*denominator

    for i, term in enumerate(list(terms) + [result]):
        y = 10 + 67*i
        count = term["numerator"]

        if count < 0:
            raise ValueError("Negative illustrated sum")

        s.bar(
            "row" + str(i),
            34, y, 270, 38,
            units, count,
            (GREEN, RUST, DEEP)[i],
        )

        s.fraction(
            "fraction" + str(i),
            332, y+19,
            term["numerator"],
            term["denominator"],
        )

        if i:
            s.label(
                "operation" + str(i),
                (14, y+19),
                d["operation"] if i == 1 else "=",
                size=21,
            )

        for j in range(1, whole_count):
            x = 34 + 270*j/whole_count
            s.line(
                "whole%d_%d" % (i, j),
                (x, y-3), (x, y+41),
            )

    return s.result()


def completed_area(d):
    s = FractionScene("completed_fraction_area", 202)

    a = d["horizontal"]
    b = d["vertical"]

    cols = a["denominator"]
    rows = b["denominator"]

    x, y = 62, 42
    w, h = 270, 145

    selected_width = w*a["numerator"]/cols
    selected_height = h*b["numerator"]/rows

    s.rectangle("first", x, y, selected_width, h, PALE)
    s.rectangle(
        "overlap", x, y,
        selected_width, selected_height, GREEN,
    )

    for i in range(1, cols):
        location = x + w*i/cols
        s.line(
            "column" + str(i),
            (location, y), (location, y+h),
            "construction",
        )

    for i in range(1, rows):
        location = y + h*i/rows
        s.line(
            "row" + str(i),
            (x, location), (x+w, location),
            "construction",
        )

    s.outline("whole", x, y, w, h)
    s.outline(
        "selected", x, y,
        selected_width, selected_height, "angle",
    )

    s.label(
        "horizontal",
        (x+selected_width/2, 18),
        str(value(a)),
    )

    s.label(
        "vertical",
        (28, y+selected_height/2),
        str(value(b)),
    )

    return s.result()


def completed_division(d):
    s = FractionScene("completed_measurement_division", 168)

    amount = value(d["amount"])
    portion = value(d["portion"])

    denominator = d["units_per_whole"]
    group = d["units_per_portion"]
    complete = d["complete_portions"]
    remaining = d["remaining_units"]

    available = int(amount*denominator)
    whole_count = max(
        1,
        (available+denominator-1)//denominator,
    )

    units = denominator*whole_count
    unit = 320/units

    for i in range(complete):
        s.rectangle(
            "group" + str(i),
            20+i*group*unit, 38,
            group*unit, 48,
            GREEN if i % 2 == 0 else PALE,
        )

    if remaining:
        s.rectangle(
            "remainder",
            20+complete*group*unit, 38,
            remaining*unit, 48, PEACH,
        )

    for i in range(1, units):
        x = 20+i*unit
        s.line(
            "unit" + str(i),
            (x, 38), (x, 86),
            "construction",
        )

    s.outline("amount", 20, 38, 320, 48)

    for i in range(complete+1):
        x = 20+i*group*unit
        s.line(
            "boundary" + str(i),
            (x, 33), (x, 91),
            "angle",
        )

    s.label("amount_value", (180, 15), str(amount))

    s.bar(
        "one_portion", 20, 112,
        group*unit, 30, group, group, PEACH,
    )

    s.label(
        "portion_value",
        (max(42, 20+group*unit/2), 156),
        str(portion),
    )

    return s.result()


def explanation_scene(d):
    kind = d["shape"]

    functions = {
        "completed_bar": completed_bar,
        "completed_quantity_bar": completed_quantity,
        "completed_additive_bars": completed_additive,
        "completed_fraction_area": completed_area,
        "completed_measurement_division": completed_division,
    }

    if kind in functions:
        return functions[kind](d)

    return fraction_print.layout(d)


def render_scene(scene, width=DRAWING_WIDTH):
    scale = width/scene["width"]
    height = scene["height"]*scale

    art = geometry_typst.vector_art(scene)

    parts = [
        "#box(width:%.3fpt,height:%.3fpt,{" % (width, height),
        'place(top+left,image(bytes(%s),format:"svg",width:%.3fpt))'
        % (json.dumps(art), width),
    ]

    for node in scene["nodes"]:
        if node["kind"] != "label":
            continue

        x, y = node["position"]
        colour = (
            "rust" if node["role"] == "angle_label"
            else "forest"
        )
        size = max(9, node["size"]*scale)

        parts.extend([
            "context {",
            "let label = text(size:%.2fpt,fill:%s)[%s]"
            % (size, colour, prose(node["text"])),
            "let dims = measure(label)",
            "place(top+left,dx:%.3fpt-dims.width/2,"
            "dy:%.3fpt-dims.height/2,box(label))"
            % (x*scale, y*scale),
            "}",
        ])

    parts.append("})")
    return "\n".join(parts)


def drawing(item):
    if "explanation_figure" in item:
        figure = item["explanation_figure"]
        data = figure.get("drawing", figure)
        return render_scene(explanation_scene(data))

    figure = item.get("figure")

    if figure and figure.get("role") == "essential":
        return fraction_print.render(
            figure["drawing"], DRAWING_WIDTH
        )

    return ""


# ---- Worked solution composition -------------------------------------

def solution(item, number):
    result = str(item["result"])
    steps = [
        str(step["value"])
        for step in item["teaching_steps"]
    ]

    if steps and steps[-1].strip() == result.strip():
        steps.pop()

    parts = [
        "[#block(width:100%,breakable:false)[",
        '#text(12pt,weight:"bold",fill:rust)[Q%d]' % number,
        "#v(5pt)",
    ]

    for line in item["prompt"]:
        parts.append(
            "#text(%dpt,fill:forest)[%s]"
            % (PROMPT_SIZE, prose(line))
        )
        parts.append("#v(5pt)")

    diagram = drawing(item)

    if diagram:
        parts.extend([
            "#v(3pt)",
            "#align(center)[%s]" % diagram,
            "#v(7pt)",
        ])

    parts.extend([
        "#line(length:100%,stroke:0.5pt+pale)",
        "#v(7pt)",
    ])

    for line in steps:
        if line.startswith(("Alternative", "Alternatively")):
            parts.append("#v(5pt)")
            parts.append(
                '#text(10pt,fill:rust,weight:"bold")[%s]'
                % prose(line)
            )
        else:
            parts.append(
                "#text(%dpt)[%s]" % (
                    10 if len(steps) >= 20 else SOLUTION_SIZE,
                    prose(line),
                )
            )

        parts.append(
            "#v(1.5pt)" if len(steps) >= 20 else "#v(4pt)"
        )

    parts.extend([
        "#v(4pt)",
        '#block(width:100%,inset:7pt,fill:rgb("#edf4ed"),radius:4pt)[',
        '#text(11pt,fill:forest,weight:"bold")[%s]' % prose(result),
        "]",
        "]]",
    ])

    return "\n".join(parts)


def page_groups(sheet):
    pages = []
    place = place_of(sheet)

    for stage, group in enumerate(sheet["sections"], 1):
        rows = group["questions"]
        assert len(rows) == 4

        density = sum(
            len(item["teaching_steps"]) for item in rows
        )

        split = place(stage) in SPLIT_STAGES or density > 27

        if place(stage) == 45:
            pages.append((stage, group, 0, rows[:2]))
            pages.append((stage, group, 2, rows[2:3]))
            pages.append((stage, group, 3, rows[3:]))
        elif split:
            pages.append((stage, group, 0, rows[:2]))
            pages.append((stage, group, 2, rows[2:]))
        else:
            pages.append((stage, group, 0, rows))

    return pages


def source(sheet):
    if sheet["ladder"] != "fractions.full" and sheet["ladder"] not in PARTS:
        raise ValueError("Expected the Fractions ladder")

    parts = [
        paper.STYLE,
        """
#set page(
 paper:"a4",
 margin:(x:15mm,top:15mm,bottom:17mm),
 fill:cream,
 footer:context [
  #set text(size:9pt,fill:forest)
  %s   ·   Worked solutions
  #h(1fr)
  #counter(page).display("1 / 1",both:true)
 ],
)
#set par(leading:3pt)
""" % title_of(sheet),
    ]

    for index, (stage, group, offset, rows) in enumerate(
        page_groups(sheet)
    ):
        if index:
            parts.append("#pagebreak()")

        first = (stage-1)*4+offset+1
        last = first+len(rows)-1
        question_range = (
            "Q%d" % first
            if first == last
            else "Q%d–%d" % (first, last)
        )

        parts.extend([
            '#text(9pt,fill:rust,weight:"bold")['
            'QUESTIONBANK   /   WORKED SOLUTIONS'
            '#h(1fr)SET %s   /   %s]'
            % (sheet["seed"] or "A", question_range),
            "#v(7pt)",
            "#line(length:100%,stroke:1pt+forest)",
            "#v(9pt)",
            '#text(21pt,fill:forest,weight:"bold")[%s]' % title_of(sheet),
            "#v(6pt)",
            '#text(14pt,fill:forest,weight:"bold")[%02d   %s]'
            % (
                stage,
                text(
                    group["title"]
                    + (" · continued" if offset else "")
                ),
            ),
            "#v(17pt)",
        ])

        cells = [
            solution(item, first+i)
            for i, item in enumerate(rows)
        ]

        columns = 1 if len(rows) == 1 else 2

        parts.append(
            "#grid(columns:%d,column-gutter:23pt,"
            "row-gutter:22pt,\n%s)"
            % (columns, ",\n".join(cells))
        )

    return "\n".join(parts)
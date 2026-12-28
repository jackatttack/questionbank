"""Perimeter teaching papers and worked solutions.

Role: present · Part of: worksheet_studio/perimeter · Pure

Student composition consumes the public question projection.
Teacher composition uses the exact authored mathematical records.
"""

import ast
import json
import re

from questionbank import ladders, progression
from questionbank.linear_model import reduce_expression
from questionbank.linear_questions import linear, display

from . import geometry_typst, paper_style


# ---- Editorial settings ------------------------------------------------

KEY = "perimeter.linear"
VERSION = 1

PRINT_WIDTH = 208
PHONE_WIDTH = 240
PAIR_WIDTH = 404

PRACTICE_SPLIT = (6, 11)
ANSWER_SPLIT = (3, 4, 5, 6, 11)
ANSWER_DIAGRAMS = (3, 4, 5)

WORKING_LINES = (
    5, 5, 6, 6,
    7, 7, 8, 5,
    6, 7, 7, 8,
)

PRACTICE_PAGES = 12 + len(PRACTICE_SPLIT)
ANSWER_PAGES = 12 + len(ANSWER_SPLIT) + 1


# ---- Mathematical notation --------------------------------------------

def text(value):
    return "#" + json.dumps(str(value), ensure_ascii=False)


def symbolic(value):
    """Typeset restricted symbolic expressions without evaluating them."""
    source = str(value).strip()

    if not re.fullmatch(r"[0-9xpi. +*/()\-]+", source):
        raise ValueError("Unsupported symbolic expression: " + source)

    tree = ast.parse(source, mode="eval")

    def visit(node, parent=0):
        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("Invalid numeric literal")
            return str(node.value)

        if isinstance(node, ast.Name):
            if node.id not in ("x", "pi"):
                raise ValueError("Unexpected mathematical name")
            return node.id

        if isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.USub):
                return "-" + visit(node.operand, 3)
            if isinstance(node.op, ast.UAdd):
                return visit(node.operand, 3)
            raise ValueError("Unexpected unary operation")

        if not isinstance(node, ast.BinOp):
            raise ValueError("Unsupported mathematical operation")

        if isinstance(node.op, ast.Div):
            return "frac(%s, %s)" % (
                visit(node.left),
                visit(node.right),
            )

        if isinstance(node.op, ast.Mult):
            left = visit(node.left, 2)
            right = visit(node.right, 2)
            result = left + " " + right
            precedence = 2

        elif isinstance(node.op, ast.Add):
            result = (
                visit(node.left, 1)
                + " + "
                + visit(node.right, 1)
            )
            precedence = 1

        elif isinstance(node.op, ast.Sub):
            result = (
                visit(node.left, 1)
                + " - "
                + visit(node.right, 2)
            )
            precedence = 1

        else:
            raise ValueError("Unsupported symbolic operator")

        if precedence < parent:
            return "(" + result + ")"

        return result

    return visit(tree.body)


def simple(value):
    """Typeset displayed linear algebra while retaining brackets."""
    value = str(value).replace("−", "-").strip()

    if not re.fullmatch(r"[0-9xπ. +*/()=×\-]+", value):
        raise ValueError("Unsupported perimeter notation: " + value)

    value = value.replace("*", " ")
    value = value.replace("π", " pi ")
    value = value.replace("×", " times ")
    value = re.sub(
        r"(\d+)/(\d+)",
        lambda m: "frac(%s, %s)" % (m.group(1), m.group(2)),
        value,
    )

    # A space at both ends would put the maths on a line of its own.
    return value.strip()


def maths(content, size=12, colour=None):
    options = "%spt" % size

    if colour:
        options += ", fill:" + colour

    return "#text(%s)[$%s$]" % (options, content)


def prose(value):
    """Compose the public perimeter statements with native maths."""
    parts = re.split(
        r"((?:\d+(?:\.\d+)?π?(?: [+-] \d+π?)?) cm"
        r"|π = \d+\.\d+|\bx\b|π)",
        str(value),
    )

    out = []

    for index, part in enumerate(parts):
        if not part:
            continue

        if index % 2 == 0:
            out.append(text(part))
        elif part.endswith(" cm"):
            out.append("#box[$" + simple(part[:-3]) + "$~cm]")
        else:
            out.append("$" + simple(part) + "$")

    return "".join(out)


# ---- Student content ---------------------------------------------------

def statement(item):
    parts = []

    for line in item["prompt"]:
        if "=" in line and not line.startswith("Use"):
            parts.append(
                "#v(3pt)"
                + maths(simple(line), 12, "rust")
                + "#v(3pt)"
            )
        else:
            parts.append(prose(line))

    return "#v(4pt)".join(parts)


def illustration(item, phone=False):
    figure = item["figure"]
    paired = figure["kind"] == "perimeter_pair"

    if phone:
        width = PHONE_WIDTH
    elif paired:
        width = PAIR_WIDTH
    else:
        width = PRINT_WIDTH

    return (
        "#align(center)["
        + geometry_typst.figure(
            figure,
            width=width,
            stacked=phone and paired,
        )
        + "]"
    )


def number_label(number):
    return (
        '#text(13pt, weight:"bold", fill:rust)[%02d]'
        % number
    )


def practice_cell(item, number, stage, phone=False):
    paired = item["figure"]["kind"] == "perimeter_pair"
    long_question = stage == 11

    opening = (
        "#grid(columns:(23pt,1fr),"
        "[%s],[%s])"
        % (number_label(number), statement(item))
    )

    drawing = illustration(item, phone=phone)

    if paired and not phone:
        opening = (
            "#grid(columns:(23pt,1fr),"
            "[%s],[#text(11pt)[%s]])"
            % (
                number_label(number),
                prose(" ".join(item["prompt"])),
            )
        )

    if long_question and not phone:
        content = (
            "#grid(columns:(1fr,218pt), gutter:14pt,"
            "[%s],[%s])"
            % (opening, drawing)
        )
    else:
        gap = 4 if paired and not phone else 9
        content = opening + "#v(%dpt)\n" % gap + drawing

    if not phone:
        lines = WORKING_LINES[stage]

        if paired:
            lines = 7

        content += "#v(8pt)#work(%d)" % lines

    return (
        "block(width:100%, breakable:false)["
        + content
        + "]"
    )


# ---- Rectilinear working ----------------------------------------------

def reduced(source):
    record = reduce_expression(str(source))
    return display(linear(record.coefficient, record.constant))


def boundary_rows(edges, name="P"):
    """Trace individual simplified edges before collecting terms."""
    expressions = []

    for edge in edges:
        value = reduced(edge)

        if (
            " + " in value
            or " - " in value
            or value.startswith("-")
        ):
            value = "(" + value + ")"

        expressions.append(value)

    rows = []

    if len(expressions) > 5:
        middle = len(expressions) // 2
        first = " + ".join(expressions[:middle])
        second = " + ".join(expressions[middle:])
        rows.append(maths(name + " = " + simple(first), 11))
        rows.append("#h(17pt)" + maths("+ " + simple(second), 11))
    else:
        rows.append(
            maths(
                name + " = " + simple(" + ".join(expressions)),
                11,
            )
        )

    total = reduced(
        " + ".join("(" + str(edge) + ")" for edge in edges)
    )

    rows.append(maths(name + " = " + simple(total), 12))
    return rows, total


def missing_rows(edges):
    rows = []

    for edge in edges:
        rows.append(
            "#text(10pt, fill:forest)["
            + text(edge["name"].capitalize())
            + "] #h(4pt)"
            + maths(simple(edge["display"]), 11)
        )

    return rows


def solve_rows(left, right, root):
    """Show collecting unknowns, removing constants and division."""
    lhs = reduce_expression(str(left))
    rhs = reduce_expression(str(right))

    coefficient = lhs.coefficient - rhs.coefficient
    remaining = rhs.constant - lhs.constant

    if not coefficient:
        raise ValueError("Expected unique perimeter equation")

    if coefficient < 0:
        coefficient = -coefficient
        remaining = -remaining

    rows = []

    first = (
        simple(display(linear(lhs.coefficient, lhs.constant)))
        + " = "
        + simple(display(linear(rhs.coefficient, rhs.constant)))
    )
    rows.append(maths(first))

    stripped = (
        simple(display(linear(coefficient, 0)))
        + " = "
        + str(remaining)
    )

    if stripped != first and coefficient != 1:
        rows.append(maths(stripped))

    if coefficient != 1:
        rows.append(
            maths(
                "x = frac(%s, %s) = %s"
                % (remaining, coefficient, root),
                13,
                "forest",
            )
        )
    elif first != "x = " + str(root):
        rows.append(maths("x = " + str(root), 13, "forest"))

    return rows


def rectilinear_answer(item):
    record = item["equation"]
    root = record["solution"]["value"]
    rows = []

    if item["requested"] == "perimeter":
        for index, letter in enumerate(("A", "B")):
            rows.append(
                '#text(10pt, weight:"bold", fill:rust)[Shape %s]'
                % letter
            )
            rows.extend(missing_rows(item["missing_lengths"][index]))

            steps, total = boundary_rows(
                item["boundary"][index],
                "P_" + letter,
            )
            rows.extend(steps)

        rows.append(
            "#text(10pt, fill:forest)[Equate the two perimeters.]"
        )
        rows.extend(
            solve_rows(record["left"], record["right"], root)
        )

        first = reduce_expression(record["left"])
        a = first.coefficient
        b = first.constant

        substitution = "%s times %s" % (a, root)

        if b > 0:
            substitution += " + " + str(b)
        elif b < 0:
            substitution += " - " + str(abs(b))

        rows.append(
            maths(
                "P = " + substitution + " = " + item["final_value"],
                12,
                "forest",
            )
            + "~cm"
        )

        return rows

    rows.extend(missing_rows(item["missing_lengths"]))

    steps, total = boundary_rows(item["boundary"])
    rows.extend(steps)

    rows.extend(solve_rows(record["left"], record["right"], root))

    requested = item["requested"]

    if requested != "x":
        dimension = item["geometry"]["dimensions"][requested]
        expression = display(dimension)
        substitution = expression.replace("x", "(" + str(root) + ")")

        rows.append(
            maths(
                simple(expression)
                + " = "
                + simple(substitution)
                + " = "
                + item["final_value"],
                12,
                "forest",
            )
            + "~cm"
        )

    return rows


# ---- Curved working ----------------------------------------------------

def curved_boundary(item):
    figure = item["figure"]
    kind = figure["shape"]
    labels = figure["labels"]

    def dimension(name):
        value = simple(labels[name])
        if "+" in value or "-" in value:
            return "(" + value + ")"
        return value

    supplied = item["curved_equation"]["supplied_pi"]

    if supplied is not None:
        pi = supplied + " times "
    else:
        pi = "pi "

    if kind == "circle_diameter":
        return pi + dimension("diameter")

    radius = dimension("radius")

    if kind == "circle":
        if supplied is not None:
            return "2 times " + pi + radius
        return "2 pi " + radius

    if kind == "semicircle":
        return "pi " + radius + " + 2 " + radius

    if kind in ("arc_only", "sector"):
        arc = (
            "frac(%d, 360) times 2 pi " % figure["angle"]
        ) + radius

        if kind == "sector":
            return radius + " + " + arc + " + " + radius

        return arc

    straight = dimension("straight_length")
    cap = "pi " + radius

    if kind == "single_cap":
        return (
            straight + " + " + cap + " + "
            + straight + " + 2 " + radius
        )

    if kind == "stadium":
        return (
            straight + " + " + cap + " + "
            + straight + " + " + cap
        )

    raise ValueError("Unsupported curved boundary " + kind)


def curved_answer(item):
    record = item["curved_equation"]
    kind = item["figure"]["shape"]
    rows = []

    advice = {
        "circle": "Use twice the radius to obtain the diameter.",
        "circle_diameter": "The labelled length is the diameter.",
        "semicircle": "Add the semicircular arc and the diameter.",
        "arc_only": "Take the required fraction of the circumference.",
        "sector": "Include the arc and both straight radii.",
        "single_cap": "Include the straight end and the semicircular arc.",
        "stadium": "The two semicircular ends form a complete circle.",
    }

    rows.append(
        "#text(10pt, fill:forest)["
        + text(advice[kind])
        + "]"
    )

    right = symbolic(record["right"])
    initial = curved_boundary(item) + " = " + right
    rows.append(maths(initial, 12))

    supplied = record["supplied_pi"]

    if supplied is not None:
        if kind != "circle" or item["figure"]["labels"]["radius"] != "x":
            raise ValueError("Unexpected supplied-pi teaching form")

        rows.append(
            maths(
                "x = frac(%s, 2 times %s)"
                % (right, supplied)
            )
        )
        rows.append(
            maths(
                "x approx " + record["solution"]["decimal"],
                13,
                "forest",
            )
        )
        return rows

    previous = initial

    for step in item["working"]:
        if "left" not in step:
            continue

        left = symbolic(step["left"])

        if step.get("approximate"):
            value = left + " approx " + step["right"]
        else:
            value = left + " = " + symbolic(step["right"])

        if value == previous:
            continue

        final = step is item["working"][-1]
        rows.append(
            maths(
                value,
                13 if final else 12,
                "forest" if final else None,
            )
        )
        previous = value

    return rows


# ---- Teacher content ---------------------------------------------------

def answer_rows(item):
    rows = []
    diagnostic = item.get("diagnostic")

    if diagnostic:
        rows.append(
            '#text(10pt, weight:"bold", fill:rust)[The mistake]'
        )
        rows.append(
            "#text(11pt)["
            + prose(diagnostic["explanation"])
            + "]"
        )

        if diagnostic["code"] == "arc_only_for_sector":
            rows.append(
                "#text(11pt)["
                + prose(diagnostic["correction"])
                + "]"
            )

    if "curved_equation" in item:
        rows.extend(curved_answer(item))
    else:
        rows.extend(rectilinear_answer(item))

    return rows


def answer_cell(item, number):
    rows = answer_rows(item)
    stage = (number - 1) // 4

    parts = []

    if stage in ANSWER_DIAGRAMS:
        missing = item["missing_lengths"]
        count = len(missing)

        drawing = geometry_typst.figure(
            item["figure"],
            width=174,
        )

        recovery = []

        for edge in missing:
            recovery.append(
                '#text(10pt, weight:"bold", fill:forest)['
                + text(edge["name"].capitalize())
                + "]#v(4pt)\n"
                + maths(simple(edge["display"]), 11)
            )

        parts.append(
            "#grid(columns:(180pt,1fr), gutter:14pt,"
            "align:(center + horizon, left + horizon),"
            "["
            + drawing
            + "],["
            + "#v(11pt)\n".join(recovery)
            + "])"
        )

        parts.append("#v(8pt)")
        parts.append(
            "#line(length:100%, stroke:0.4pt + pale)"
        )
        parts.append("#v(7pt)")

        rows = rows[count:]

    elif number in (27, 28):
        parts.append(
            "#align(center)["
            + geometry_typst.figure(
                item["figure"],
                width=410,
            )
            + "]#v(12pt)"
        )

    parts.append("#v(4pt)\n".join(rows))

    return (
        "block(width:100%, breakable:false)["
        "#grid(columns:(27pt,1fr),"
        "["
        + number_label(number)
        + "],["
        + "\n".join(parts)
        + "])]"
    )


# ---- Page composition --------------------------------------------------

def page_style(cards):
    if cards:
        return """
#set page(width:286pt, height:auto,
  margin:(x:9pt,top:5pt,bottom:14pt),fill:cream)
#set text(size:13pt)
"""

    return """
#set page(
  paper:"a4",
  margin:(x:15mm,top:15mm,bottom:17mm),
  fill:cream,
  footer:context [
    #set text(size:9pt,fill:forest)
    Perimeter and linear equations
    #h(1fr)
    #counter(page).display("1 / 1",both:true)
  ],
)
"""


def heading(group, stage, seed, key, continued, estimate=None):
    title = group["title"]
    if continued:
        title += " · continued"

    label = "WORKED ANSWERS" if key else "PRACTICE"

    parts = [
        '#text(9pt, fill:rust, weight:"bold")['
        'QUESTIONBANK   /   GCSE GEOMETRY'
        '#h(1fr)%s   /   SET %s]'
        % (label, seed or "A"),
        "#v(7pt)",
        "#line(length:100%,stroke:1pt+forest)",
        "#v(10pt)",
        '#text(23pt,weight:"bold",fill:forest)[Perimeter]',
        "#v(6pt)",
        '#text(14pt,fill:forest,weight:"bold")[%02d   %s]'
        % (stage + 1, text(title)),
    ]

    if not key:
        from . import teaching_margin

        parts[-1] = (
            teaching_margin.marker(stage + 1, estimate)
            + '#text(14pt,fill:forest,weight:"bold")[%s]'
            % text(title)
        )

        parts.extend([
            "#v(7pt)",
            "#text(10pt)[Lengths are in centimetres. "
            "Diagrams are not to scale. Show your working.]",
        ])

    parts.append("#v(19pt)")
    return "\n".join(parts)


def page_groups(rows, stage, key):
    if key and stage == 6:
        return [
            (0, rows[:2]),
            (2, rows[2:3]),
            (3, rows[3:4]),
        ]

    split = ANSWER_SPLIT if key else PRACTICE_SPLIT

    if stage in split:
        return [(0, rows[:2]), (2, rows[2:])]

    return [(0, rows)]


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    if (sheet["ladder"], sheet["version"]) != (KEY, VERSION):
        raise ValueError("Unknown Perimeter edition")

    if cards and key:
        raise ValueError("Teacher previews require a separate mode")

    visible = sheet if key else ladders.student(sheet)

    if len(visible["sections"]) != 12:
        raise ValueError("Expected twelve Perimeter stages")

    practice = not key and not cards
    estimates = None
    page = page_style(cards)

    if practice:
        from . import teaching_margin

        page = page.replace(
            "x:15mm,top:15mm",
            "left:20mm,right:10mm,top:15mm",
        )

        if grades:
            estimates = teaching_margin.estimates(sheet)
            page = page.replace(
                "Perimeter and linear equations",
                "Perimeter and linear equations"
                "#h(1fr) Approximate grade guidance",
            )

    boundary = progression.transition(sheet)
    parts = [style, page]
    pages = 0
    first, last = stages or (1, 12)
    paper_style.within([tuple(range(1, 13))], stages)   # refuse a bad range

    for stage, group in enumerate(visible["sections"]):
        if not first <= stage + 1 <= last:
            continue
        rows = group["questions"]

        if len(rows) != 4:
            raise ValueError("Expected four questions per stage")

        groups = (
            [(0, rows)]
            if cards
            else page_groups(rows, stage, key)
        )

        for offset, selected in groups:
            if pages:
                parts.append("#pagebreak()")
            pages += 1

            if cards:
                parts.append(
                    "#text(10pt,fill:forest)[Lengths in centimetres. "
                    "Diagrams are not to scale.]#v(13pt)"
                )
            else:
                head = heading(
                    group, stage, visible["seed"], key, bool(offset),
                    estimates[stage] if estimates else None,
                )
                if practice and not offset and (
                        stage == boundary["foundation_stages"]):
                    head = head.replace(
                        "QUESTIONBANK   /   GCSE GEOMETRY",
                        "FOUNDATION COMPLETE   /   Q%d"
                        % boundary["foundation_questions"],
                    ).replace("PRACTICE   /", "HIGHER EXTENSION   /")
                parts.append(head)

            cells = []

            for index, item in enumerate(selected):
                number = 4 * stage + offset + index + 1

                if key:
                    cell = answer_cell(item, number)
                else:
                    cell = practice_cell(
                        item,
                        number,
                        stage,
                        phone=cards,
                    )

                cells.append(cell)

            columns = (
                1 if cards or key or stage in PRACTICE_SPLIT
                else 2
            )

            gap = 22 if cards else (15 if key else 24)

            if stage == 6 and not cards and not key:
                gap = 12

            parts.append(
                "#grid(columns:%d,column-gutter:22pt,"
                "row-gutter:%dpt,\n%s)"
                % (columns, gap, ",\n".join(cells))
            )

    expected = (
        12 if cards
        else ANSWER_PAGES if key
        else PRACTICE_PAGES
    )

    if not stages and pages != expected:
        raise ValueError("Unexpected editorial page count")

    return "\n".join(parts)
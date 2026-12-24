"""Mathematical typography and diagrams for Expanding v2.

Role: present · Part of: worksheet_studio/expanding · Pure
"""

import json
import re
import html


FOREST = "#174e42"
RUST = "#a54930"
PALE = "#cbd8ce"
GREEN = "#dcebe1"
CREAM = "#fffef8"
INK = "#202e2b"


# ---- Mathematical notation -------------------------------------------


def text(value):
    return "#" + json.dumps(str(value), ensure_ascii=False)


TOKEN = re.compile(
    r"sqrt\([0-9]+\)"
    r"|[0-9]+/[0-9]+"
    r"|[0-9]+"
    r"|[xyabckn]"
    r"|[²³⁴]"
    r"|[()+,=×≡≤<>÷\-]"
    r"|\s+"
)


def convert(value):
    value = str(value).replace("−", "-")
    result = []
    cursor = 0

    for match in TOKEN.finditer(value):
        if cursor != match.start():
            raise ValueError(
                "Unsupported mathematical notation: "
                + repr(value[cursor:match.start()])
                + " in " + value
            )

        token = match.group()
        cursor = match.end()

        if token.isspace():
            continue

        if token in ("²", "³", "⁴"):
            if not result:
                raise ValueError("Power without a base")

            result[-1] += {
                "²": "^2",
                "³": "^3",
                "⁴": "^4",
            }[token]

        elif "/" in token:
            a, b = token.split("/")
            result.append("frac(%s,%s)" % (a, b))

        elif token.startswith("sqrt("):
            result.append(token)

        elif token == "≡":
            result.append("equiv")

        elif token == "×":
            result.append("times")

        elif token == "÷":
            result.append("div")

        elif token == "≤":
            result.append("lt.eq")

        else:
            result.append(token)

    if cursor != len(value):
        raise ValueError(
            "Unsupported notation at end of " + value
        )

    if not result:
        raise ValueError("Empty mathematical expression")

    return " ".join(result)


def maths(value, size=14, colour=None):
    options = "%spt" % size

    if colour:
        options += ",fill:" + colour

    if str(value) == "?":          # a gap on a facts card's recall page
        return '#text(%s,fill:rust,weight:"bold")[?]' % options.split(",")[0]

    return "#text(%s)[$%s$]" % (
        options, convert(value)
    )


def is_math(value):
    try:
        convert(value)
        return bool(re.search(r"[0-9xyabckn]", value))
    except ValueError:
        return False


def prose(value, size=11, colour=None):
    """Typeset embedded exact fractions and surds within prose."""
    value = str(value)

    pattern = re.compile(
        r"(-?\d+/\d+[xyabckn]?[²³⁴]?"
        r"|-?\d*sqrt\(\d+\)"
        r"|a ≤ b ≤ c"
        r"|\bx\b)"
    )

    output = []
    cursor = 0

    for match in pattern.finditer(value):
        if match.start() > cursor:
            output.append(text(value[cursor:match.start()]))

        output.append("$" + convert(match.group()) + "$")
        cursor = match.end()

    if cursor < len(value):
        output.append(text(value[cursor:]))

    options = "%spt" % size

    if colour:
        options += ",fill:" + colour

    return "#text(%s)[%s]" % (
        options, "".join(output)
    )


def line(value, size=12, colour=None):
    if is_math(value):
        return maths(value, size, colour)

    return prose(value, size, colour)


# ---- Native multiplication grids ------------------------------------


def table_cell(content, width, height, fill=None):
    settings = (
        "width:%spt,height:%spt,"
        "stroke:0.65pt+forest"
        % (width, height)
    )

    if fill:
        settings += ",fill:" + fill

    return (
        "[#block(%s)[#align(center+horizon)[%s]]]"
        % (settings, content)
    )


def multiplication_grid(drawing, width=210):
    rows = drawing["rows"]
    columns = drawing["columns"]
    values = drawing.get("cells")

    if not rows or not columns:
        raise ValueError("Empty multiplication grid")

    if values is not None:
        if len(values) != len(rows):
            raise ValueError("Incorrect grid height")

        if any(len(row) != len(columns) for row in values):
            raise ValueError("Incorrect grid width")

    count = len(columns)+1

    first_width = round(width*0.30, 2)
    other_width = round(
        (width-first_width)/len(columns), 2
    )

    widths = [first_width] + [other_width]*len(columns)

    size = 11 if width >= 190 else 10

    headings = rows + columns

    if any("sqrt" in value for value in headings):
        size -= 1

    cells = [
        table_cell(
            maths("×", size+1, "forest"),
            widths[0], 27,
            'rgb("#dcebe1")',
        )
    ]

    for j, heading in enumerate(columns):
        cells.append(table_cell(
            maths(heading, size, "forest"),
            widths[j+1], 27,
            'rgb("#e7f0e9")',
        ))

    for i, heading in enumerate(rows):
        cells.append(table_cell(
            maths(heading, size, "forest"),
            widths[0], 30,
            'rgb("#e7f0e9")',
        ))

        for j in range(len(columns)):
            content = ""

            if values is not None and values[i][j] is not None:
                value = values[i][j]

                cell_size = size

                if len(value) > 12:
                    cell_size -= 1

                content = maths(value, cell_size)

            focused = [i, j] in drawing.get("focus", ())
            cells.append(table_cell(
                content, widths[j+1], 30,
                'rgb("#f7dfcf")' if focused else None,
            ))

    return (
        "#grid(columns:(%s),gutter:0pt,\n%s)"
        % (
            ",".join("%spt" % w for w in widths),
            ",\n".join(cells),
        )
    )


# ---- Native area partition -------------------------------------------


def area_partition(drawing, width=210):
    widths = drawing["widths"]
    height = drawing["height"]
    answers = drawing.get("areas")

    if len(widths) != 2:
        raise ValueError("Expected two area partitions")

    if answers is not None and len(answers) != 2:
        raise ValueError("Expected two area answers")

    left = round(width*0.18, 2)
    first = round(width*0.48, 2)
    second = round(width-left-first, 2)

    cells = [
        "[]",
        "[#align(center)[%s]]" % maths(widths[0], 12),
        "[#align(center)[%s]]" % maths(widths[1], 12),
        "[#align(center+horizon)[%s]]" % maths(height, 12),
    ]

    for i, size in enumerate((first, second)):
        content = maths(answers[i], 12) if answers else ""

        cells.append(table_cell(
            content,
            size,
            53,
            'rgb("#dcebe1")' if i == 0 else 'rgb("#edf4ed")',
        ))

    return (
        "#grid(columns:(%spt,%spt,%spt),"
        "rows:(22pt,53pt),gutter:0pt,\n%s)"
        % (left, first, second, ",\n".join(cells))
    )


# ---- SVG geometry ----------------------------------------------------


class Canvas:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.parts = []

    def path(self, d, fill="none", stroke=FOREST,
             weight=1.65, dash=None):

        extra = (
            ' stroke-dasharray="%s"' % dash
            if dash else ""
        )

        self.parts.append(
            '<path d="%s" fill="%s" stroke="%s" '
            'stroke-width="%s" stroke-linejoin="round" '
            'stroke-linecap="round"%s/>'
            % (d, fill, stroke, weight, extra)
        )

    def line(self, x1, y1, x2, y2, **options):
        self.path(
            "M %s %s L %s %s" % (x1, y1, x2, y2),
            **options
        )

    def rect(self, x, y, width, height, fill=GREEN):
        self.path(
            "M %s %s h %s v %s h -%s Z"
            % (x, y, width, height, width),
            fill=fill,
        )

    def label(self, x, y, value, size=17,
              anchor="middle", colour=INK):

        value = str(value).replace(" - ", " − ")
        value = html.escape(value)

        self.parts.append(
            '<text x="%s" y="%s" text-anchor="%s" '
            'font-size="%s" fill="%s" '
            'font-family="Georgia, STIX Two Math, serif">'
            '%s</text>'
            % (x, y, anchor, size, colour, value)
        )

    def svg(self):
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" '
            'width="%s" height="%s" viewBox="0 0 %s %s">'
            '%s</svg>'
            % (
                self.width, self.height,
                self.width, self.height,
                "".join(self.parts),
            )
        )


def rectangle(drawing):
    first, second = drawing["sides"]

    canvas = Canvas(300, 133)

    canvas.rect(35, 34, 164, 82)
    canvas.label(117, 23, first, 18)
    canvas.label(211, 81, second, 17, "start")

    return canvas.svg()


def cutout(drawing):
    outer = drawing["outer"]
    inner = drawing["inner"]

    canvas = Canvas(280, 196)

    canvas.path(
        "M 40 32 H 184 V 176 H 87 V 129 H 40 Z",
        fill=GREEN,
    )

    canvas.path(
        "M 40 129 V 176 H 87",
        stroke=RUST,
        weight=1.25,
        dash="4 4",
    )

    canvas.label(112, 21, outer, 17)
    canvas.label(194, 108, outer, 17, "start")

    canvas.label(63.5, 153, inner, 15, colour=RUST)

    canvas.line(
        40, 183, 87, 183,
        stroke=RUST, weight=1,
    )

    canvas.line(
        40, 179, 40, 187,
        stroke=RUST, weight=1,
    )

    canvas.line(
        87, 179, 87, 187,
        stroke=RUST, weight=1,
    )

    return canvas.svg()


def cuboid(drawing):
    length, width, height = drawing["sides"]

    canvas = Canvas(340, 194)

    canvas.path(
        "M 43 66 L 103 23 H 249 L 189 66 Z",
        fill="#edf4ed",
    )

    canvas.path(
        "M 189 66 L 249 23 V 119 L 189 162 Z",
        fill="#bdd9ca",
    )

    canvas.rect(43, 66, 146, 96, GREEN)

    canvas.path(
        "M 43 162 L 103 119 H 249 M 103 119 V 23",
        stroke="#719788",
        weight=1.1,
        dash="4 4",
    )

    canvas.label(116, 185, length, 17)

    canvas.label(
        68, 35, width, 16,
        anchor="middle",
    )

    canvas.label(
        258, 78, height, 16,
        anchor="start",
    )

    return canvas.svg()


def compare_rectangles(drawing):
    left = drawing["left"]
    right = drawing["right"]

    canvas = Canvas(360, 171)

    canvas.rect(24, 42, 90, 90)
    canvas.rect(180, 57, 124, 60, "#e7f0e9")

    canvas.label(69, 30, left[0], 16)
    canvas.label(122, 92, left[1], 15, "start")

    canvas.label(242, 45, right[0], 16)
    canvas.label(310, 92, right[1], 14, "start")

    canvas.label(69, 155, "Square", 14, colour=FOREST)
    canvas.label(242, 155, "Rectangle", 14, colour=FOREST)

    return canvas.svg()


GEOMETRY = {
    "rectangle": rectangle,
    "cutout": cutout,
    "cuboid": cuboid,
    "compare_rectangles": compare_rectangles,
}


def render(drawing, width=210):
    shape = drawing["shape"]

    if shape == "multiplication_grid":
        return multiplication_grid(drawing, width)

    if shape == "area_partition":
        return area_partition(drawing, width)

    if shape not in GEOMETRY:
        raise ValueError("Unsupported expanding illustration: " + shape)

    source = GEOMETRY[shape](drawing)

    return (
        '#image(bytes(%s),format:"svg",width:%spt)'
        % (json.dumps(source, ensure_ascii=False), width)
    )


# ---- Question presentation -------------------------------------------


def prompt(q, size=12):
    if "prompt" not in q:
        return maths(
            q.get("display", q.get("expression")),
            size+3,
        )

    parts = []

    for i, value in enumerate(q["prompt"]):
        if i:
            parts.append("#v(5pt)")

        if is_math(value):
            expression_size = size+2

            if len(value) > 43:
                expression_size = size

            parts.append(maths(value, expression_size))
        else:
            parts.append(prose(value, size))

    return "\n".join(parts)


def answer(q, size=12):
    if "solution" in q:
        result, note = q["solution"]

        return (
            line(result, size, "forest")
            + "\n#v(3pt)\n"
            + prose(note, size-2)
        )

    return line(q["result"], size, "forest")


def working(q, size=11):
    parts = []

    for step in q["teaching_steps"]:
        value = step["value"]

        if step["kind"] == "math":
            actual_size = size+1

            if len(value) >= 45:
                actual_size = size-1

            parts.append(maths(value, actual_size))

        elif step["kind"] == "text":
            parts.append(prose(value, size))

        else:
            raise ValueError(
                "Unknown expansion step: " + step["kind"]
            )

        parts.append("#v(4pt)")

    return "\n".join(parts)
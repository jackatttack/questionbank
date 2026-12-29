"""Simultaneous equations worksheet settings, notation and worked layouts.

Role: present · Part of: worksheet_studio/simultaneous · Pure

mixed() sets one line of a question. An equation such as 3x + 2y = 18 is set
in columns of fixed width, so any two printed under each other line up: x
under x, y under y, equals under equals. The ladder, the app and homework
sheets all use it. An equation in any other order is printed as it is.

working() is the worked layout the teacher chose (I2), with the matching pair
shaded (match), crossed out (strike, G1 and H1) or underlined (under, F3), and
a frame round a whole equation that is multiplied (frame, J2). E1 colours the
terms (colour).
"""

import re

from questionbank.shorter_ladders import SIMULTANEOUS as plan

from . import expanding_print as art
from . import quadratic_solving_scene as solving_scene
from . import quadratics_paper
from . import simultaneous_scene, stage_paper
from .geometry_typst import render_coordinate


# ---- Settings (editable) ---------------------------------------------

# Working lines for each kind of question.
LINES = {
    "test_pair": 3, "missing_value": 3, "another_pair": 3, "pair_table": 1,
    "pair_halves": 4, "pair_count": 5, "test_both": 5, "pair_search": 2,
    "pair_adjust": 5, "objects_first": 4, "objects_second": 4,
    "objects_extra": 5, "objects_both": 6, "write_equation": 2,
    "organise_easy": 4,
    "match": 2, "operation": 3, "check_step": 5, "first_value": 7,
    "put_back": 6, "put_back_error": 9, "solve": 17, "first_sign": 16,
    "solve_negative": 17, "solve_zero": 17, "two_ways": 15, "two_methods": 14,
    "sign_error": 15,
    "copy_total": 4, "copy_compare": 3, "copy_explain": 4, "scale": 2,
    "scale_error": 5, "make_match": 4, "solve_one": 17,
    "solve_one_negative": 17, "common_multiple": 3, "common_choice": 5,
    "common_signs": 5, "scale_both": 6, "solve_two": 18, "scale_repair": 14,
    "organise": 3, "organise_solve": 17, "model": 5, "model_solve": 16,
    "model_target": 16,
    "brackets": 18, "fractions": 18, "decimals": 18, "exact": 18,
    "read_graph": 2, "explain_graph": 7, "draw_line": 2, "draw_both": 6,
    "count_solutions": 6, "find_constant": 8, "replace": 8, "substitute": 11,
    "substitute_error": 12, "not_enough": 7, "hidden_equation": 13,
    "review_exact": 15, "find_coefficients": 10, "review_claims": 9,
    "line_through": 18,
}

EXTRA = 1.5                  # points added to a line that is only algebra
# Column widths for a size of 12: the x term, the y term, equals, the number.
X, Y, EQUALS, NUMBER = 31, 40, 16, 27
FULL_HEIGHT = ',top-edge:"bounds",bottom-edge:"bounds"'     # for fractions
PAIR_SPACE = 5               # above and below a row of columns
SIGN = 19                    # the part of the y column that holds its sign
SIDE = 27                    # in worked layouts, for a sign or a multiplier
WORKED_SIZE = 11
GREEN = 'rgb("#1f7a5c")'     # x terms when the colours are kept (E1)
ROW_ROOM, FRACTION_ROOM = 3.2, 6     # above and below a line of working
SHADE = 'rgb("#e3eee6")'
RECTANGLE_WIDTH = 150
OBJECTS_WIDTH = 205
TABLE_ROW = 21

# Widths of printed letters and signs, for a size of 1.
WIDTHS = {"+": 1.23, "-": 1.23, "(": 0.39, ")": 0.39, "x": 0.57, "y": 0.52}
AFTER_EQUALS = 4             # before a right side that is not one number

WORDS = ("ax", "by", "mx")   # products of letters that are not words


# ---- Notation --------------------------------------------------------

TOKEN = re.compile(r"\d+\.\d+|\d+/\d+|[a-z]/\d+|\d+|[a-z]|[-+=×÷(),:]|□|\s+")
SIGNS = {"×": "times", "÷": "div", "□": quadratics_paper.ANSWER_BOX, ":": '":"',
         ",": "\\,"}


def convert(value):
    """Typst mathematics for one expression or equation."""
    value = value.replace("−", "-")
    whole = re.fullmatch(r"(.*?)\(([^()]+)\)/(\d+)(.*)", value)
    if whole:
        before, top, bottom, after = whole.groups()
        return " ".join(part for part in (
            convert(before) if before.strip() else "",
            "frac(%s, %s)" % (convert(top), bottom),
            convert(after) if after.strip() else "") if part)
    output, cursor = [], 0
    for match in TOKEN.finditer(value):
        if match.start() != cursor:
            raise ValueError("Unsupported notation: " + value)
        cursor, token = match.end(), match.group()
        if token.isspace():
            continue
        if re.fullmatch(r"\w+/\d+", token):
            token = "frac(%s, %s)" % tuple(token.split("/"))
        output.append(SIGNS.get(token, token))
    if cursor != len(value) or not output:
        raise ValueError("Unsupported notation: " + value)
    return " ".join(output)


def is_algebra(value):
    if any(word not in WORDS for word in re.findall(r"[A-Za-z]{2,}", value)):
        return False
    try:
        convert(value)
    except ValueError:
        return False
    return bool(re.search(r"[a-z□]|[=×÷+]", value))


def typeset(value):
    source = convert(value)
    return ("$display(%s)$" if "frac" in source else "$%s$") % source


# Algebra inside a sentence. The word "a" is a letter only beside a sign, in
# "Let a be" and in "a and b". Whole numbers on their own stay as text.
TERM = r"\d*\.?\d*(?:mx|[xyk]|[bcdglmprstw](?![\w']))"
LETTER_A = r"(?:\d+a(?!\w)|(?<=Let )a(?= be )|a(?= [-+=] )|a(?= and b\b))"
PAIR = r"\(-?[\d./]+, (?:-?[\d./]+|□)\)"
BIT = r"[-+]?(?:%s|%s|%s|\d+\([^()]*\)|\([^()]*[xy][^()]*\)|\d+(?:/\d+)?(?:\.\d+)?)" % (
    PAIR, LETTER_A, TERM)
RUN = re.compile(r"(?<![\w£.])%s(?: [-+×÷=:] %s)*(?!\w)" % (BIT, BIT))


def inline(value):
    value = str(value)
    if is_algebra(value):
        return typeset(value)
    output, cursor = [], 0
    for match in RUN.finditer(value):
        found = match.group()
        if re.fullmatch(r"-?[\d./]+", found) and not found.startswith("-") and (
                "/" not in found):
            continue
        output.append(art.text(value[cursor:match.start()]))
        output.append("#box[%s]" % typeset(found))
        cursor = match.end()
    output.append(art.text(value[cursor:]))
    return "".join(output)


# ---- Equations in columns --------------------------------------------

COEFFICIENT = r"\d*(?:\.\d+)?a?"
ALIGNED = re.compile(r"(-?%sx|\d+) ([-+]) ((?:%s|b)y) = (-?[\d.]+|k)"
                     % (COEFFICIENT, COEFFICIENT))


def aligned(value):
    """(x term, sign, y term, number), or None when it is in another order."""
    match = ALIGNED.fullmatch(str(value))
    return match.groups() if match else None


def second_term(sign, term):
    """The y term with its sign in a column of its own."""
    if not term:
        return ""
    term = "#h(1fr)$%s$" % convert(term)
    if not sign:
        return term
    return "#box(width:%.2fem)[#h(1fr)$%s$#h(1fr)]%s" % (SIGN / 12, sign, term)


def matching_column(rows):
    """Only cue an unambiguous pair in the printed equations."""
    if len(rows) != 2 or not all(rows):
        return None
    first, second = rows
    x = first[0].endswith("x") and first[0].lstrip("-") == second[0].lstrip("-")
    y = first[2] == second[2]
    if x != y:
        return "x" if x else "y"


def equation_row(parts, size, column=None, colour=None):
    first, sign, second, number = parts
    left = "$%s$" % convert(first)
    right = second_term(sign, second)
    if column == "x":
        left = '#text(fill:rgb("%s"))[%s]' % (colour, left)
    elif column == "y":
        right = '#text(fill:rgb("%s"))[%s]' % (colour, right)
    wide = [round(w * size / 12, 1) for w in (X, Y, EQUALS, NUMBER)]
    return ("#block(above:%spt,below:%spt)[#text(%spt)[#grid(columns:(%s),"
            "align:(right,left,center,right),\n"
            "[%s],[%s],[$=$],[%s])]]"
            % (PAIR_SPACE, PAIR_SPACE, size, ",".join("%spt" % w for w in wide),
               left, right, "$%s$" % convert(number)))


def equals_only(value, size):
    """An equation in some other order, with its equals sign under the
    others. None when the left side is too long for the columns."""
    left, _, right = value.partition(" = ")
    if not right or not {"x", "y"} <= set(value) or re.search(r"[:,]", value):
        return None
    longest = sum(WIDTHS.get(letter, 0.5) for letter in left if letter != " ") * size
    room = (X + Y) * size / 12
    number = re.fullmatch(r"-?[\d.]+", right)
    space = 2 * PAIR_SPACE if "/" in left else PAIR_SPACE
    if "/" not in left and longest > room:
        return None
    return ("#block(above:%spt,below:%spt)[#text(%spt%s)[#grid(columns:(%.1fpt,%.1fpt,%s),"
            "align:(right+horizon,center+horizon,%s+horizon),[%s],[$=$],[%s])]]"
            % (space, space, size, FULL_HEIGHT if "/" in left else "", room, EQUALS * size / 12,
               "%.1fpt" % (NUMBER * size / 12) if number else "auto",
               "right" if number else "left", typeset(left),
               typeset(right) if number else "#h(%.1fpt)%s" % (
                   AFTER_EQUALS * size / 12, typeset(right))))


def mixed(value, size=11, colour=None):
    """One printed line, in whichever of the three ways suits it."""
    value = str(value)
    parts = aligned(value)
    if parts:
        return equation_row(parts, size + EXTRA)
    if is_algebra(value):
        size += EXTRA
        row = equals_only(value, size)
        if row:
            return row
    options = "%spt" % size + (",fill:" + colour if colour else "")
    return "#text(%s)[%s]" % (options, inline(value))


# ---- Worked layouts --------------------------------------------------

def term(coefficient, letter, first=False):
    """Pieces of a term: its sign and its size."""
    text = str(coefficient)
    sign = "-" if text.startswith("-") else "+"
    size = text.lstrip("-")
    body = letter if size == "1" else size + letter
    return ("-" + body if sign == "-" else body) if first else (sign, body)


def cell(content, **options):
    settings = ",".join("%s:%s" % (name.replace("_", "-"), value)
                        for name, value in options.items())
    return "grid.cell(%s)[%s]" % (settings, content)


def crossed(content):
    return ("#box(width:100%%)[%s#place(bottom+right,dy:1pt,line(start:(0pt,0pt),"
            "end:(-2.45em,0.9em),stroke:1.3pt+rust))]" % content)


def underlined(content):
    return ("#box(width:100%%)[%s#place(bottom+right,dy:3.5pt,line(length:26pt,"
            "stroke:1.6pt+rust))]" % content)


def edges(*sides, colour="forest", weight="0.8pt"):
    return "(%s)" % ",".join("%s:%s+%s" % (side, weight, colour) for side in sides)


def term_row(line, place, names):
    """One aligned equation in the letters given. place is "top", "bottom" or "" in a shaded pair."""
    a, b, c = line["row"]
    first = "$%s$" % convert(term(a, names[0], True)) if a else ""
    sign, body = term(b, names[1]) if b else ("", "")
    if not a and sign == "+":
        sign = ""
    second = second_term(sign, body)
    if line.get("colour"):
        first = "#text(fill:%s)[%s]" % (GREEN, first)
        second = "#text(fill:rust)[%s]" % second
    side, options = "", [{}, {}, {}, {}]
    if "sign" in line:
        side = "#text(fill:rust)[%s]" % (
            "?" if line["sign"] == "?" else "$%s$" % convert(line["sign"]))
    if "frame" in line:
        side = '#text(fill:rust,weight:"bold")[%s]' % art.text(line["frame"])
        frame = dict(colour="rust", weight="1pt")
        options = [{"stroke": edges("top", "bottom", *more, **frame)}
                   for more in (("left",), (), (), ("right",))]
    for name, change in (("strike", crossed), ("under", underlined)):
        if line.get(name) == "x":
            first = change(first)
        elif line.get(name) == "y":
            second = change(second)
    if "match" in line:
        column = 0 if line["match"] == "x" else 1
        options[column] = {"fill": SHADE,
                           "stroke": edges(place, "left", "right") if place else "none"}
    contents = first, second, "$=$", "$%s$" % convert(str(c))
    return ",".join(["[%s]" % side] + [
        cell(text, **choice) if choice else "[%s]" % text
        for text, choice in zip(contents, options)] + ["[]"])


def equals_row(text):
    """A line of algebra with its equals sign under the others."""
    left, _, right = text.partition(" = ")
    room = FRACTION_ROOM if "/" in text else ROW_ROOM
    if re.fullmatch(r"-?\d+", right):
        end = "[$%s$],[]" % convert(right)
    else:
        end = cell(typeset(right), colspan=2, align="left+horizon",
                   inset="(left:12pt,y:%spt)" % room)
    return "%s,[$=$],%s" % (cell(typeset(left), colspan=3, align="right+horizon",
                                 inset="(x:1.5pt,y:%spt)" % room), end)


def across(content, inset="(y:3pt)"):
    return cell(content, colspan=6, align="left", inset=inset)


def working(fig):
    """The lines of a worked solution in one set of columns."""
    size = fig.get("size", WORKED_SIZE)
    lines = fig["lines"]
    rows = []
    for i, line in enumerate(lines):
        if "row" in line:
            pair = lines[i + 1] if i + 1 < len(lines) else {}
            place = "top" if "match" in line and "match" in pair else (
                "bottom" if "match" in line else "")
            rows.append(term_row(line, place, fig.get("names", "xy")))
        elif "line" in line:
            rows.append(equals_row(line["line"]))
        elif "rule" in line:
            rows.append("grid.hline(start:1,end:5,stroke:0.8pt+forest)")
        elif "divide" in line:
            rows.append(across("#line(length:%spt,stroke:0.5pt+pale)"
                               % (SIDE + (X + Y + EQUALS + NUMBER) * size / 12),
                               "(top:5pt,bottom:4pt)"))
        elif "gap" in line:
            rows.append(across("", "(y:%spt)" % (line["gap"] / 2)))
        elif "check" in line:
            rows.append(across("#text(9pt,fill:forest)[Check: %s]" % typeset(line["check"]),
                               "(top:4pt,left:%spt)" % (SIDE - 14)))
        else:
            rows.append(across("#text(9.5pt)[%s]" % inline(line["note"]),
                               "(top:1pt,bottom:5pt)"))
    wide = [SIDE] + [round(w * size / 12, 1) for w in (X, Y, EQUALS, NUMBER)]
    return ("#text(%spt)[#grid(columns:(%s,%s),inset:(x:1.5pt,y:%spt),"
            "align:(center+horizon,right+horizon,left+horizon,center+horizon,"
            "right+horizon,left+horizon),\n%s)]"
            % (size, ",".join("%spt" % w for w in wide),
               "auto" if "size" in fig else "1fr", ROW_ROOM, ",\n".join(rows)))


# ---- Other drawings --------------------------------------------------

def coloured(value):
    """Keep the two object colours on the terms of any equation (E1)."""
    pieces = re.split(r"(\d*[xy])", value)
    return "#h(3pt)".join(
        "#text(fill:%s)[$%s$]" % (GREEN if piece.endswith("x") else "rust", convert(piece))
        if re.fullmatch(r"\d*[xy]", piece) else "$%s$" % convert(piece)
        for piece in pieces if piece.strip())


def equations(fig, width):
    if fig.get("colour"):
        return "\n#v(7pt)\n".join("#text(14pt)[%s]" % coloured(row) for row in fig["rows"])
    if len(fig["rows"]) == 1:              # nothing to line up with
        lines = "#text(16pt)[%s]" % typeset(fig["rows"][0])
    else:
        lines = "\n#v(6pt)\n".join(equation_row(aligned(row), 15)
                                   for row in fig["rows"])
    return ("#box(fill:%s,radius:6pt,inset:(x:16pt,y:11pt))[%s]" % (SHADE, lines))


def grid_table(fig, width):
    """Headings across the top. The row that works is shaded in the answer."""
    count = len(fig["heads"])
    narrow, wide = 30, 58
    widths = [narrow, narrow] + [wide] * (count - 2)
    cells = [art.table_cell(typeset(head), w, TABLE_ROW, SHADE)
             for head, w in zip(fig["heads"], widths)]
    for i, row in enumerate(fig["rows"]):
        shade = 'rgb("#f7dfcf")' if fig.get("focus") == i else None
        cells += [art.table_cell("" if value is None else "$%s$" % value, w, TABLE_ROW, shade)
                  for value, w in zip(row, widths)]
    return "#text(11pt)[#grid(columns:(%s),gutter:0pt,\n%s)]" % (
        ",".join("%spt" % w for w in widths), ",\n".join(cells))


def key_line(line):
    """A sample of a line beside its equation, so colour is never needed."""
    stroke = "3pt+rust" if line["style"] == "second" else "2pt+forest"
    return ("#box(baseline:-3pt,line(length:20pt,stroke:%s))#h(5pt)#text(10.5pt)[%s]"
            % (stroke, typeset(line["text"])))


def graph(fig, max_width, max_height):
    scene = simultaneous_scene.build(fig)
    width = min(max_width, max_height * scene["width"] / scene["height"])
    source = render_coordinate(scene, width, typeset=inline)
    if any("text" in line for line in fig["lines"]):
        source += "\n#v(5pt)\n" + "#h(16pt)".join(key_line(line) for line in fig["lines"])
    return source


def drawing(fig, max_width, max_height):
    kind = fig["kind"]
    if kind == "working":
        # A larger one, for a facts card, sits in the middle of its space.
        width = "auto" if "size" in fig else "%spt" % min(max_width, 225)
        return "#block(width:%s)[%s]" % (width, working(fig))
    if kind == "equations":
        source = equations(fig, max_width)
    elif kind == "grid_table":
        source = grid_table(fig, max_width)
    elif kind == "graph_task":
        source = quadratics_paper.graph_task(fig, max_width)
    elif kind == "line_graph":
        source = graph(fig, max_width, max_height)
    elif kind == "rectangle_area":
        source = render_coordinate(solving_scene.build(fig),
                                   min(max_width, RECTANGLE_WIDTH), typeset=inline)
    else:
        source = render_coordinate(simultaneous_scene.build(fig),
                                   min(max_width, OBJECTS_WIDTH), typeset=inline)
    return "#align(center)[%s]" % source


def steps(question):
    """The worked layout already shows the working, so it is not repeated."""
    if question.get("explanation_figure", {}).get("kind") == "working":
        return ()
    return stage_paper.teaching_steps(question)


# ---- Worksheet -------------------------------------------------------

RENDERER = stage_paper.StagePaper(
    plan, "Linear simultaneous equations", drawing, LINES,
    shared_size=(215, 150),
    cell_size=(235, 270),
    card_size=(240, 260),
    key_size=(225, 200),
    above_size=(400, 200),
    steps=steps,
    prose=mixed,
    key_figure_space=(8, 6),
    key_row_gap=20,
)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
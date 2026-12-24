"""Pages for Exact trigonometric values: notation, drawings, working space.

Role: present · Part of: worksheet_studio/trigonometry · Pure

√3/2, sin²(30°) and tan(θ) in a question are printed as mathematics. Triangles
and squares are drawn by composite_scene, the quarter circle by
exact_trig_scene and the table by number_notation.
"""

import re

from questionbank import exact_trig_plan as plan

from . import composite_scene, exact_trig_scene, number_notation, stage_paper
from .geometry_typst import coordinate_label, render_coordinate
from .vector_paper import level


# ---- Settings (editable) ---------------------------------------------

ABOVE = (330, 196)           # one drawing for the whole stage
CELL = (212, 146)            # a drawing inside one question
KEY = (196, 146)
CARD = (330, 230)
LARGEST = 1.12               # keeps the labels of every triangle one size
TABLE = 440
TABLE_SMALL = 300
TABLE_BOX = "#box(width:34pt,height:24pt)"

# Working lines for each kind of question.
LINES = {
    "equal_sides": 4, "equal_angles": 5, "midpoint_halves": 4,
    "congruent_halves": 7, "half_angle": 5, "half_angles_all": 5,
    "half_sides_wrong": 8, "name_hypotenuse": 4, "height_equation": 5,
    "height_exact": 8, "height_rounded": 8, "square_facts": 5,
    "square_isosceles": 6, "square_angles": 7, "square_diagonal": 8,
    "bigger_diagonal": 8, "missing_height": 6, "missing_halves": 6,
    "missing_square": 7, "repair_angle": 6, "draw_half": 16,
    "draw_square": 16, "role_and_length": 5, "write_three": 9,
    "same_hypotenuse": 6, "equal_values": 7, "tan_product": 7,
    "swap_mistake": 9, "write_value": 7, "equal_legs": 8, "size_mistake": 9,
    "from_drawing": 14, "part_as_trig": 4, "unit_point": 6, "draw_radius": 3,
    "read_endpoint": 7, "tan_from_parts": 5, "tan_undefined": 8,
    "tan_mistake": 9, "complete_row": 4, "compare_rows": 11,
    "recall_values": 11, "find_theta": 9, "equal_theta": 11,
    "check_value": 9, "rationalise_value": 9, "same_value": 10,
    "repair_value": 11, "combine_values": 11, "square_value": 9,
    "square_identity": 10, "square_mistake": 10, "rounded_value": 12,
    "explain_swap": 8, "prove_identity": 11, "any_square": 13,
    "any_triangle": 13, "exact_length": 8, "exact_hypotenuse": 9,
    "exact_height": 7, "exact_area": 12, "side_from_diagonal": 8,
    "square_measures": 13, "exact_context": 14,
}


# ---- Notation --------------------------------------------------------

LETTER = r"(?<![A-Za-z'])[xyknhr](?![A-Za-z'])"
TOKEN = "|".join((
    r"(?:sin|cos|tan)²?(?=\()", r"\b[A-Z]{2,3}\b", r"\d+(?:\.\d+)?°?", "θ",
    LETTER, r"(?<!cm)²", r"[√+−=×÷/()]", r"\s"))
RUN = re.compile("(?:%s)+" % TOKEN)
MAIN = re.compile(r"[√θ=/×÷]|(?<!cm)²|sin|cos|tan|" + LETTER)
PIECE = re.compile(TOKEN)
SPACED = {"+": "+", "−": "−", "×": "times", "÷": "div"}
PAIR = re.compile(r"\(([^(),]+), ([^(),]+)\)")


def mathematics(run):
    """One side of a statement as Typst mathematics."""
    tokens = [t for t in PIECE.findall(run) if t.strip()]
    source, rest = terms(tokens)
    if rest:
        raise ValueError("Unsupported notation: " + run)
    return source


def terms(tokens):
    """Products and fractions, joined by signs, up to a closing bracket."""
    found, after = [], False
    while tokens and tokens[0] != ")":
        if tokens[0] == "=":
            tokens = tokens[1:]
            found.append("thick = thick" if tokens else "thick =")
            after = False
        elif tokens[0] in SPACED:
            sign, tokens = SPACED[tokens[0]], tokens[1:]
            found.append("med %s med" % sign if after else sign)
            after = False
        else:
            top, bare, tokens = product(tokens)
            if tokens[:1] == ["/"]:
                _, low, tokens = product(tokens[1:])
                top = "frac(%s, %s)" % (bare, low)
            found.append(top)
            after = True
    return " ".join(found), tokens


def product(tokens):
    """Everything written side by side, such as 2x or 3√2.

    It comes back twice. The second has no outer bracket, for a fraction.
    """
    found, bare = [], None
    while tokens and tokens[0] not in ("/", "=", ")") and (
            tokens[0] not in SPACED):
        named = tokens[0][:3] in ("sin", "cos", "tan")
        text, inside, tokens = atom(tokens)
        found.append("thin " + text if named and found else text)
        bare = inside
    if not found:
        raise ValueError("Unsupported notation")
    whole = " ".join(found)
    return whole, bare if len(found) == 1 and bare else whole, tokens


def bracket(tokens):
    inside, tokens = terms(tokens[1:])
    if tokens[:1] != [")"]:
        raise ValueError("A bracket is not closed")
    return inside, tokens[1:]


def atom(tokens):
    text, bare = tokens[0], None
    if text == "(":
        bare, tokens = bracket(tokens)
        source = "(%s)" % bare
    elif text[:3] in ("sin", "cos", "tan"):
        inside, tokens = bracket(tokens[1:])
        # Quoted, because the operator would leave a gap before the bracket.
        power = "^2 " if text.endswith("²") else ""
        source = 'upright("%s")%slr((%s))' % (text[:3], power, inside)
    elif text == "√":
        inside, _, tokens = atom(tokens[1:2] + tokens[2:])
        source = "sqrt(%s)" % inside
    else:
        tokens = tokens[1:]
        source = ('"%s"' % text if text.isupper() else "theta"
                  if text == "θ" else text.replace("°", " degree"))
    if tokens[:1] == ["²"]:
        source, bare, tokens = source + "^2", None, tokens[1:]
    return source, bare, tokens


def trimmed(run):
    """Leave out spaces, and a bracket that belongs to the sentence."""
    start, end = 0, len(run)
    while start < end:
        part = run[start:end]
        spare = part.count("(") - part.count(")")
        if part[0].isspace() or spare > 0 and part[0] == "(":
            start += 1
        elif part[-1].isspace() or spare < 0 and part[-1] == ")":
            end -= 1
        else:
            break
    return start, end


def prose(value, size=11, colour=None):
    """Words with exact values set as mathematics."""
    value = PAIR.sub("(\\1,\u00a0\\2)", str(value))     # kept on one line
    alone = re.fullmatch(RUN, value) and size > 10 and MAIN.search(value)
    options = "%spt%s" % (size + 1 if alone else size,
                          ",fill:" + colour if colour else "")
    output, cursor = [], 0
    for match in RUN.finditer(value):
        run = match.group()
        start, end = trimmed(run)
        run = run[start:end]
        if not MAIN.search(run):
            continue
        first, last = match.start() + start, match.start() + end
        if first > cursor:
            output.append(number_notation.prose(value[cursor:first], size,
                                                colour))
        output.append(level(run, options, mathematics))
        cursor = last
    if cursor < len(value):
        output.append(number_notation.prose(value[cursor:], size, colour))
    return "".join(output)


def label(text):
    """A length or an angle on a drawing."""
    if MAIN.search(text) or text.endswith("°"):
        number, _, unit = text.partition(" cm")
        return "$%s$%s" % (mathematics(number), " cm" if _ else "")
    return coordinate_label(text)


# ---- Drawings --------------------------------------------------------

def drawing(fig, max_width, max_height):
    if fig["study"] == "table":
        width = TABLE if max_width >= ABOVE[0] else TABLE_SMALL
        return "#align(center)[%s]" % number_notation.table_source(
            fig["rows"], width, prose, TABLE_BOX)
    if fig["study"] == "radius":
        scene = exact_trig_scene.build(fig, max_width, max_height)
        width = scene["width"]
    else:
        natural = composite_scene.raw_scene(fig["shape"])["width"]
        found = composite_scene.fitted(
            fig["shape"], min(max_width, natural * LARGEST), max_height)
        scene, width = found["scene"], found["width"]
    return "#align(center)[%s]" % render_coordinate(scene, width, label)


RENDERER = stage_paper.StagePaper(
    plan, plan.TOPIC, drawing, LINES,
    shared_size=CELL, cell_size=CELL, card_size=CARD, key_size=KEY,
    above_size=ABOVE, steps=stage_paper.teaching_steps, prose=prose,
    key_figure_space=(8, 5), key_row_gap=18, own_page=True)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)

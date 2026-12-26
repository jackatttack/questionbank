"""How each ladder's words, algebra and drawings are typeset on a worksheet.

Role: clean, present · Part of: worksheet_studio/worksheets · Pure

Every ladder already has a paper that knows its notation. notation(key)
picks that paper's own functions, so a worksheet question looks the same
as it does in its ladder.

    kit = notation("fractions.full")
    kit.line("3/4 + 1/2", 12)      Typst for one line of a question
    kit.figure(question)           (Typst, width) for its drawing, or None
    kit.roomy(question)            the same, larger, for a worded question.
                                   None when a larger one is no clearer
    kit.stacked                    True when short lines go under each other,
                                   as a pair of equations must
"""

from collections import namedtuple
import re

from . import expanding_print as art

# ---- Settings (editable) ---------------------------------------------

# Widest and tallest a drawing may be, in points. Three drawings fit
# across the page when none is wider than THIRD, two up to HALF.
THIRD = 132
HALF = 214
FULL = 404
WORD_SIZE = 10.5

SIZES = {
    "angles.foundations": (THIRD, 92),
    "angles.parallel": (THIRD, 96),
    "angles.triangles": (THIRD, 96),
    "angles.polygons": (THIRD, 110),
    "bearings.full": (HALF, 110),
    "pythagoras.full": (THIRD, 104),
    "averages.full": (HALF, 96),
    "factors.full": (HALF, 100),
    "quadratics.graphs": (HALF, 200),
}
ROOMY = 1.5       # a worded question's drawing is this much taller, so that
                  # labels such as 3x + 26 clear the lines
STUDIO_SIZE = (HALF, 150)        # any other ladder drawn by StagePaper

# Named-point drawings start small, to fit more on a page. One whose labels
# would touch a line is drawn at the next height until they are clear.
COMPOSITE_HEIGHTS = (122, 142, 170, 200)
CIRCLE_HEIGHTS = (142, 156, 170, 200)

BOX = ("#box(width:1.1em,height:1em,baseline:16%,stroke:0.8pt+rust)")

ARROWS_AND_ROOTS = ("vector.full", "trigonometry.exact")
ROOM = "#box(width:0pt,height:2.5em,baseline:1.1em)"

Kit = namedtuple("Kit", "line figure roomy stacked", defaults=(None, False))


# ---- Lines of a question ---------------------------------------------

def sized(source, size):
    return "#text(%spt)[%s]" % (size, source)


def linear_line(value, size):
    from . import linear_paper
    try:
        return sized(linear_paper.notation(value), size)
    except ValueError:
        return sized(linear_paper.sentence(value), size)


def factorising_line(value, size):
    from . import factorising_paper, paper
    if not re.search(r"[A-Za-z]{3,}", value.replace("sqrt", "")):
        try:
            return factorising_paper.maths(value, size)
        except ValueError:
            pass
    return sized(paper.prose(value), size)


def expression_line(value, size):
    """Expanding and Simplifying, where ? stands for a missing term."""
    if "?" in value and not re.search(r"[A-Za-z]{2,}", value):
        return " ".join(
            BOX if piece == "?" else expression_line(piece.strip(), size)
            if re.search(r"[0-9a-z]", piece) else
            sized("$%s$" % piece.strip(), size) if piece.strip() else ""
            for piece in re.split(r"(\?)", value))
    return art.line(value, size)


def perimeter_line(value, size):
    from . import perimeter_paper
    source = perimeter_paper.prose(value)
    if re.fullmatch(r"x [=≈] [\d./pi() +*-]+", value):       # an answer
        sign, number = value[2], value[4:]
        source = "$x %s %s$" % ("approx" if sign == "≈" else "=",
                                perimeter_paper.symbolic(number)
                                if "pi" in number or "/" in number
                                else number)
    # "$ pi $" would be set as a separate centred equation.
    return sized(re.sub(r"\$ (.*?) \$", r"$\1$", source), size)


def true_minus(value):
    """-3 in a sentence with a minus sign, not a hyphen."""
    return re.sub(r"(?<!\w)-(?=\d)", "−", value)


def fraction_line(value, size):
    from . import fraction_paper
    return sized(fraction_paper.prose(true_minus(value)), size)


def list_line(value, size):
    return art.prose(true_minus(value), size)


# Only a complete algebraic quotient is safe to stack. Leave dates,
# numeric fractions and prose to the ordinary fractions renderer.
RATIO_QUOTIENT = re.compile(
    r"(?<![\w/.])"
    r"(\([0-9xy²³ +−-]+\)|\d*[xy][²³]?|\d+(?=/[xy]))/"
    r"(\([0-9xy²³ +−-]+\)|xy|[xy][²³]?|\d+)(?![\w/]|\.\d)"
)


def ratio_line(value, size):
    """Stack algebraic quotients and keep the surrounding sentence intact."""
    parts = []
    start = 0
    for match in RATIO_QUOTIENT.finditer(value):
        parts.append(ratio_words(value[start:match.start()]))
        top, bottom = (art.convert(term.strip("()")) for term in match.groups())
        parts.append("$frac(%s,%s)$" % (top, bottom))
        start = match.end()
    parts.append(ratio_words(value[start:]))
    return sized("".join(parts), size)


def ratio_words(value):
    from . import fraction_paper
    pieces = re.split(r"(?<![A-Za-z])(\d*(?:kx|[xyk])[²³]?)(?![A-Za-z])", value)
    return "".join(
        "$%s$" % art.convert(piece) if i % 2 else fraction_paper.prose(piece)
        for i, piece in enumerate(pieces) if piece)


def substitution_line(value, size):
    from . import substitution_paper
    subject = re.fullmatch(r"\[(\w)\]", value)
    if subject:
        return sized("#text(fill:rust)[\\[$%s$\\]]" % subject.group(1), size)
    if value.startswith("when "):
        return (sized(art.text("when "), size)
                + substitution_paper.maths(value[5:], size))
    return substitution_paper.line(value, size)


# Keep a rise over a run together even with a negative subtrahend.
# Match differences only, never arbitrary bracketed prose or coordinate pairs.
DIFFERENCE = r"([-−]?\d+\s*[-−]\s*(?:\([-−]\d+\)|\d+))"
GRADIENT = re.compile(r"\(" + DIFFERENCE + r"\)\s*/\s*\(" + DIFFERENCE + r"\)")


def straight_line(value, size):
    from . import straight_lines_paper
    parts = []
    start = 0
    for match in GRADIENT.finditer(value):
        before = value[start:match.start()]
        if before:
            parts.append(straight_lines_paper.line(before, size, size))
        top, bottom = (art.convert(term) for term in match.groups())
        parts.append(sized("$frac(%s,%s)$" % (top, bottom), size))
        start = match.end()
    if start < len(value) or not parts:
        parts.append(straight_lines_paper.line(value[start:], size, size))
    return "".join(parts)


def polygon_line(value, size):
    """Use a stacked quotient in the regular polygon proof."""
    renderer = stage_paper_for("angles.polygons")
    if "360/n" not in value:
        return renderer.prose(value, size)
    return sized("$frac(360,n)$", size).join(
        renderer.prose(part, size) if part else "" for part in value.split("360/n"))


def tall_line(prose):
    """A tall fraction needs room, or it touches the line below it."""
    def line(value, size):
        source = prose(value, size)
        return (ROOM if "frac(" in source else "") + source
    return line


def trig_line(value, size):
    from . import trig_paper
    return sized(trig_paper.notation(value), size)


def equations_line(value, size):
    """Equations in columns, at the size of the words around them."""
    from . import simultaneous_paper
    return simultaneous_paper.mixed(value, min(size, WORD_SIZE))


# ---- Drawings --------------------------------------------------------

def rectangle_figure(question):
    from . import paper
    sides = [paper.algebra(side) for side in question["figure"]["sides"]]
    return "#drawing([%s],[%s])" % tuple(sides), 142


def expanding_figure(question):
    from . import expanding_paper
    drawing = question["figure"]["drawing"]
    width = {"cutout": 124, "cuboid": 150}.get(drawing["shape"], THIRD)
    note = expanding_paper.domain_note(question)
    return (art.render(drawing, width)
            + ("\n#v(3pt)\n" + note if note else "")), width


def essential_figure(printer, question):
    from . import fraction_paper
    drawing = fraction_paper.visible_figure(question, "independent")
    return (printer.render(drawing, 176), 176) if drawing else None


def fraction_figure(question):
    from . import fraction_print
    return essential_figure(fraction_print, question)


def ratio_figure(question):
    from . import ratio_print
    return essential_figure(ratio_print, question)


def shape_figure(question):
    """Perimeter shapes. A pair of shapes needs the whole width."""
    from . import geometry_typst
    pair = question["figure"]["kind"] == "perimeter_pair"
    width = FULL if pair else 166
    return geometry_typst.figure(question["figure"], width=width), width


def trig_figure(question):
    from . import geometry_typst
    return geometry_typst.figure(question["figure"], width=206), 206


def line_figure(question):
    from . import straight_lines_paper
    return straight_lines_paper.render_figure(question["figure"]), 204


def composite_figure(question):
    from . import composite_scene
    figure = question["figure"]
    for height in COMPOSITE_HEIGHTS:
        result = composite_scene.fitted(figure, HALF, height)
        if not result["issues"]:
            break
    return geometry(result), HALF


def circle_figure(question):
    from . import circle_paper
    for height in CIRCLE_HEIGHTS:
        result = circle_paper.fit(question["figure"], HALF, height)
        if not result["issues"]:
            break
    return geometry(result, circle_paper.label), HALF


def geometry(result, *label):
    from .geometry_typst import render_coordinate
    return render_coordinate(result["scene"], result["width"], *label)


def grid_figure(question):
    """A grid to draw on. A long one takes the whole width of the page."""
    from . import transform_paper, vector_paper
    size = transform_paper.homework_size(question["figure"], HALF, FULL)
    return vector_paper.drawing(question["figure"], *size), size[0]


# ---- One kit for each ladder -----------------------------------------

KITS = {
    "linear.full": Kit(linear_line, None),
    "expanding.full": Kit(expression_line, expanding_figure),
    "simplifying.full": Kit(expression_line, expanding_figure),
    "factorising.full": Kit(factorising_line, rectangle_figure),
    "perimeter.linear": Kit(perimeter_line, shape_figure),
    "fractions.full": Kit(fraction_line, fraction_figure),
    "ratio.full": Kit(ratio_line, ratio_figure),
    "ratio.sharing": Kit(ratio_line, ratio_figure),
    "proportion.full": Kit(ratio_line, ratio_figure),
    "ratio.problems": Kit(ratio_line, ratio_figure),
    "substitution.full": Kit(substitution_line, None),
    "formulae.full": Kit(substitution_line, None),
    "algebraic_fractions.full": Kit(substitution_line, None),
    "surds.full": Kit(substitution_line, None),
    "indices.full": Kit(substitution_line, None),
    "straight_lines.full": Kit(straight_line, line_figure),
    "trigonometry.right": Kit(trig_line, trig_figure),
    "angles.connected": Kit(art.prose, composite_figure),
    "circle.theorems": Kit(art.prose, circle_figure),
    "circle.tangents": Kit(art.prose, circle_figure),
    "circle.connected": Kit(art.prose, circle_figure),
}


# Ladders that use their own drawings but need different wording.
LINES = {"averages.full": list_line,
         "angles.polygons": polygon_line,
         "simultaneous.linear": equations_line}
STACKED = ("simultaneous.linear",)


def stage_paper_for(key):
    """The ladder's StagePaper, from whichever paper module prints it."""
    from importlib import import_module
    from . import paper
    names = {settings.get("renderer") for (ladder, _), settings
             in paper.EDITIONS.items() if ladder == key}
    for name in names - {None}:
        module = import_module("." + name, __package__)
        found = getattr(module, "RENDERERS", {}).get(key)
        if found or hasattr(module, "RENDERER"):
            return found or module.RENDERER
    raise ValueError("No worksheet notation for " + key)


def notation(key):
    """The Kit for one ladder. New StagePaper ladders need no entry."""
    from questionbank import ladders
    key = ladders.parent(key)
    if key in KITS:
        return KITS[key]
    renderer = stage_paper_for(key)
    line = LINES.get(key, renderer.prose)
    if key in ARROWS_AND_ROOTS:
        line = tall_line(line)
    if key.startswith(("transformation.", "vector.")):
        return Kit(line, grid_figure)
    width, height = SIZES.get(key, STUDIO_SIZE)

    def figure(question):
        return renderer.drawing(question["figure"], width, height), width

    def roomy(question):
        return renderer.drawing(question["figure"], HALF, height * ROOMY), HALF

    return Kit(line, figure,
               roomy if key.startswith("angles.") else None, key in STACKED)
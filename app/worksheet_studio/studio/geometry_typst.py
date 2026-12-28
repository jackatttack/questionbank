"""Vector mathematical illustrations for Typst.

Role: present · Part of: worksheet_studio/geometry · Pure

The geometry comes from the approved shared scene.
Text is composed separately using native Typst mathematics.
"""

import json
import math
import re

from . import geometry_scene
from . import geometry_svg


# ---- Print settings ----------------------------------------------------

FIGURE_WIDTH = 204
PAIR_GAP = 16
PAIR_WIDTH = 440

MIN_LABEL_PT = 9.5
LABEL_SCALE = 1.0

ANGLE_COLOUR = geometry_svg.ACCENT
LABEL_COLOUR = geometry_svg.INK


def number(value):
    value = float(value)
    if not math.isfinite(value):
        raise ValueError("Non-finite drawing coordinate")
    return ("%.5f" % value).rstrip("0").rstrip(".") or "0"


def pt(value):
    return number(value) + "pt"


def quoted(value):
    return json.dumps(str(value), ensure_ascii=False)


def notation(value):
    """Translate public geometry labels into native mathematics.

    Preserve established expressions. Additional forms support named
    vertices, indexed points, side symbols and physical measurements.
    Only recognised mathematical forms enter Typst source.
    """
    value = str(value).strip().replace("−", "-")

    if re.fullmatch(r"[0-9]+(?:\.[0-9]+)?°", value):
        return "$" + value[:-1] + " degree$"

    if value == "θ":
        return "$theta$"

    # Gallery artwork may use mathematical italic Unicode glyphs.
    # Native Typst mathematics supplies its own italic letterforms.
    italic = {
        "𝑎": "a", "𝑏": "b", "𝑐": "c", "𝑑": "d",
        "ℎ": "h", "𝑘": "k", "𝑟": "r", "𝑠": "s",
        "𝑥": "x", "𝑦": "y", "𝑧": "z",
    }
    value = italic.get(value, value)

    if re.fullmatch(r"[A-Za-z]", value):
        return "$" + value + "$"

    subscript = re.fullmatch(r"([A-Za-z])([₀₁₂₃₄₅₆₇₈₉]+)", value)
    if subscript:
        digits = subscript.group(2).translate(
            str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789"))
        return "$" + subscript.group(1) + "_(" + digits + ")$"

    measurement = re.fullmatch(
        r"([0-9]+(?:\.[0-9]+)?|[a-z])\s+(mm|cm|m|km)", value)
    if measurement:
        amount, unit = measurement.groups()
        return '$' + amount + ' thin "' + unit + '"$'

    if not re.fullmatch(r"[0-9xyabkr +().\-]+", value):
        raise ValueError("Unsupported geometric label: " + value)

    value = re.sub(r"(?<=[xyabkr])(?=[xyabkr(])", " ", value)
    return "$" + value + "$"


def vector_art(scene, paint=None):
    """Produce text-free SVG using the approved geometry renderer.
    paint is as in render_coordinate."""
    if scene["shape"] == "pair":
        raise ValueError("A pair contains two vector illustrations")

    width = scene["width"]
    height = scene["height"]

    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'width="%s" height="%s" viewBox="0 0 %s %s">'
        % (width, height, width, height)
    ]

    for node in scene["nodes"]:
        if node["kind"] != "label":
            art = geometry_svg.draw(node)
            colour = paint and paint(node)
            if colour:
                art = re.sub("#[0-9a-fA-F]{6}", colour, art)
            parts.append(art)

    parts.append("</svg>")
    return "".join(parts)


# ---- Mixed text and coordinate illustrations --------------------------

def coordinate_label(value):
    """Preserve mathematical tick labels and ordinary diagram text."""
    from . import expanding_print as art
    text = str(value).strip()
    if text in ("x", "y") or re.fullmatch(r"[+\-]?\d+", text):
        return "$%s$" % text
    return art.text(text)


def render_coordinate(scene, width=FIGURE_WIDTH, typeset=coordinate_label,
                      paint=None):
    """Place a vector scene with native mixed-text labels.

    Used by coordinate plots, angle diagrams, statistical illustrations,
    factor trees and other diagrams containing ordinary text.

    Existing mathematical-only illustrations continue to use single().
    typeset(text) can supply a ladder's own notation for the labels.
    paint(node) can give a part its own colour, "#rrggbb", or None.
    """
    scale = float(width) / scene["width"]
    height = scene["height"] * scale
    svg = vector_art(scene, paint)
    parts = [
        "#box(width:%.3fpt,height:%.3fpt,{" % (width, height),
        'place(top+left,image(bytes(%s),format:"svg",width:%.3fpt,height:%.3fpt))'
        % (json.dumps(svg, ensure_ascii=False), width, height),
    ]
    for node in scene["nodes"]:
        if node["kind"] != "label":
            continue
        x, y = node["position"]
        colour = "rust" if node["role"] == "angle_label" else "forest"
        own = paint and paint(node)
        if own:
            colour = 'rgb("%s")' % own
        is_tick = node["id"].startswith(("xl_", "yl_", "origin_"))
        floor = 6.8 if is_tick else 8.5
        size = max(floor, node["size"] * scale)
        dy_shift = -1.5 if node["id"] == "y_name" else 0.0
        anchor = {
            "start": "0pt",
            "middle": "dims.width / 2",
            "end": "dims.width",
        }.get(node.get("anchor", "middle"), "dims.width / 2")
        parts.extend([
            "context {",
            "let label = text(size:%.2fpt,fill:%s)[%s]"
            % (size, colour, typeset(node["text"])),
            "let dims = measure(label)",
            "place(top+left,dx:%.3fpt-(%s),dy:%.3fpt-dims.height/2,"
            "box(width:dims.width+1pt,label))"
            % (x * scale, anchor, y * scale + dy_shift),
            "}",
        ])
    parts.append("})")
    return "\n".join(parts)


# ---- Mathematical illustrations --------------------------------------
def label_source(node, scale):
    """Measure a complete mathematical expression before anchoring it."""
    x, y = node["position"]
    x *= scale
    y *= scale

    size = max(
        MIN_LABEL_PT,
        node["size"] * scale * LABEL_SCALE,
    )

    colour = (
        ANGLE_COLOUR
        if node["role"] == "angle_label"
        else LABEL_COLOUR
    )

    anchor = {
        "start": "0pt",
        "middle": "dims.width / 2",
        "end": "dims.width",
    }[node["anchor"]]

    content = notation(node["text"])

    return (
        "  context {\n"
        "    let label = text(size: %s, fill: rgb(%s))[%s]\n"
        "    let dims = measure(label)\n"
        "    let xpos = %s - (%s)\n"
        "    let ypos = %s - dims.height / 2\n"
        "    place(top + left, dx: xpos, dy: ypos,\n"
        "      box(width: dims.width + 1pt, label))\n"
        "  }"
        % (
            pt(size),
            quoted(colour),
            content,
            pt(x),
            anchor,
            pt(y),
        )
    )


def single(scene, width=FIGURE_WIDTH):
    """Render one illustration into a fixed-size Typst box."""
    if scene.get("version") != 1:
        raise ValueError("Unsupported geometry scene version")

    if scene["shape"] == "pair":
        raise ValueError("Use pair() for a paired illustration")

    if not 0 < width <= 600:
        raise ValueError("Invalid illustration width")

    scale = float(width) / scene["width"]
    height = scene["height"] * scale
    art = vector_art(scene)

    parts = [
        "#box(width: %s, height: %s, {"
        % (pt(width), pt(height)),
        "  place(top + left, image(bytes(%s), "
        'format: "svg", width: %s, height: %s))'
        % (quoted(art), pt(width), pt(height)),
    ]

    for node in scene["nodes"]:
        if node["kind"] == "label":
            parts.append(label_source(node, scale))

    parts.append("})")
    return "\n".join(parts)


def pair(scene, width=PAIR_WIDTH, stacked=False):
    """Give both members of a comparison equal drawing space."""
    children = scene["children"]

    if len(children) != 2:
        raise ValueError("Expected two comparison shapes")

    child_width = width if stacked else (width - PAIR_GAP) / 2
    cells = []

    for letter, child in zip(("A", "B"), children):
        cells.append(
            "[#align(center)["
            '#text(size: 10pt, weight: "bold", fill: rgb("%s"))[%s]'
            "#v(3pt)\n%s]]"
            % (
                geometry_svg.ACCENT,
                letter,
                single(child, child_width),
            )
        )

    return (
        "#grid(columns: %d, gutter: %s,\n%s)"
        % (
            1 if stacked else 2,
            pt(PAIR_GAP),
            ",\n".join(cells),
        )
    )


def render(scene, width=None, stacked=False):
    if scene["shape"] == "pair":
        return pair(
            scene,
            width=width or PAIR_WIDTH,
            stacked=stacked,
        )

    return single(scene, width or FIGURE_WIDTH)


def figure(public_figure, width=None, stacked=False):
    """Public entrypoint for student-facing illustrations.

    General triangles position their labels at the actual output width.
    Existing figure families retain their established layout path.
    """
    if public_figure.get("kind") == "composite_geometry":
        actual_width = FIGURE_WIDTH if width is None else width
        if not math.isfinite(actual_width) or not 0 < actual_width <= 600:
            raise ValueError("Invalid composite illustration width")
        from . import composite_scene
        return render_coordinate(
            composite_scene.layout(public_figure, actual_width),
            actual_width)

    if public_figure.get("kind") == "triangle_geometry":
        from . import triangle_scene
        actual_width = FIGURE_WIDTH if width is None else width
        scene = triangle_scene.layout(public_figure, actual_width)
        return single(scene, actual_width)

    return render(
        geometry_scene.layout(public_figure),
        width=width,
        stacked=stacked,
    )
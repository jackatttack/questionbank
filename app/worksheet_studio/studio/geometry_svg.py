"""SVG renderer for reusable mathematical scenes.

Role: present · Part of: worksheet_studio/geometry · Pure
"""

import html
import re

from .geometry_scene import point


# ---- Visual language --------------------------------------------------

INK = "#193b34"
BOUNDARY = "#174e42"
FILL = "#e8f1e9"
GUIDE = "#819a8e"
CONSTRUCTION = "#627d73"
ACCENT = "#ab4e32"

STROKES = {
    "boundary": (BOUNDARY, 2.05),
    "construction": (CONSTRUCTION, 1.35),
    "guide": (GUIDE, 1.2),
    "grid": ("#d2dfd6", 0.85),
    "guide_solid": ("#b9c9bf", 1.0),
    "angle": (ACCENT, 1.45),
    "highlight": (ACCENT, 3.2),
    "level": (ACCENT, 2.0),
    "median_level": ("#426d89", 2.0),
}

# Unit blocks for averages towers: (fill, edge, dash). Colours from the
# teacher-reviewed averages gallery.
BLOCK_STYLES = {
    "tower": ("#77aa91", None, ""),
    "quiet": ("#d7eade", None, ""),
    "highlight": ("#174e42", None, ""),
    "middle": ("#ab4e32", None, ""),
    "surplus": ("#ab4e32", None, ""),
    "space": ("#fffdf7", "#ab4e32", "3 3"),
    "equal": ("#174e42", None, ""),
    "median": ("#426d89", None, ""),
    "gold": ("#d7aa58", None, ""),
    "unknown": ("#edf3ec", "#698176", "3 3"),
    "prime": ("#d7eade", "#174e42", ""),
    "blank": ("#fffdf7", "#ab4e32", "4 3"),
    "chip": ("#fffdf7", "#174e42", ""),
    "prime_2": ("#a9d0bb", None, ""),
    "prime_3": ("#ecd09a", None, ""),
    "prime_5": ("#a9c3d6", None, ""),
    "prime_7": ("#c9bfdc", None, ""),
    "prime_other": ("#d7eade", "#174e42", ""),
    "faded": ("#f3f6f1", "#cbd9cf", ""),
    "kept": ("#fffdf7", "#193b34", ""),
}
DASHES = {"guide": "5 4", "level": "6 4", "median_level": "4 3"}


def number(value):
    return "%.4g" % value


def xy(position):
    return " ".join(number(v) for v in position)


def maths(value):
    """Use one continuous text run for mathematical labels."""
    variables = {
        "x": "𝑥",
        "y": "𝑦",
        "a": "𝑎",
        "b": "𝑏",
        "k": "𝑘",
        "r": "𝑟",
        "d": "𝑑",
        "h": "ℎ",
        "s": "𝑠",
    }
    source = str(value).replace("-", "−")
    return html.escape(
        "".join(variables.get(character, character) for character in source)
    )


def stroke(role):
    colour, thickness = STROKES[role]
    style = (
        'fill="none" stroke="%s" stroke-width="%s" '
        'stroke-linecap="round" stroke-linejoin="round"'
        % (colour, thickness)
    )
    if role in DASHES:
        style += ' stroke-dasharray="%s"' % DASHES[role]
    return style


def block(node, tag):
    """One unit block: a small filled rectangle, dashed when it is a space."""
    fill, edge, dash = BLOCK_STYLES[node["role"]]
    if edge:
        outline = 'stroke="%s" stroke-width="1.3"' % edge
        if dash:
            outline += ' stroke-dasharray="%s"' % dash
    else:
        outline = 'stroke="none"'
    return ('<rect %s x="%s" y="%s" width="%s" height="%s" rx="2" '
            'fill="%s" %s/>' % (tag, number(node["x"]), number(node["y"]),
                                number(node["w"]), number(node["h"]),
                                fill, outline))


def draw(node):
    kind = node["kind"]
    role = node["role"]
    identity = html.escape(node["id"], quote=True)
    tag = 'data-component="%s"' % identity

    if kind == "block":
        return block(node, tag)

    if kind == "line":
        return (
            '<path %s d="M %s L %s" %s/>'
            % (tag, xy(node["a"]), xy(node["b"]), stroke(role))
        )

    if kind == "area":
        commands = " ".join(
            " ".join(
                str(value) if isinstance(value, str) else number(value)
                for value in command
            )
            for command in node["commands"]
        )
        colour = node.get("colour", FILL)
        if not re.fullmatch(r"#[0-9a-fA-F]{6}", colour):
            raise ValueError("Invalid scene fill colour")
        return '<path %s d="%s" fill="%s"/>' % (tag, commands, colour)

    if kind == "circle":
        cx, cy = node["centre"]
        if role == "centre":
            style = 'fill="%s"' % BOUNDARY
        elif role == "fill":
            style = 'fill="%s"' % FILL
        else:
            style = stroke(role)

        return (
            '<circle %s cx="%s" cy="%s" r="%s" %s/>'
            % (tag, cx, cy, node["radius"], style)
        )

    if kind == "arc":
        centre = node["centre"]
        radius = node["radius"]
        start = node["start"]
        sweep = node["sweep"]

        if abs(sweep) == 360:
            return (
                '<circle %s cx="%s" cy="%s" r="%s" %s/>'
                % (tag, centre[0], centre[1], radius, stroke(role))
            )

        first = point(centre, radius, start)
        last = point(centre, radius, start + sweep)

        return (
            '<path %s d="M %s A %s %s 0 %d %d %s" %s/>'
            % (
                tag, xy(first), radius, radius,
                int(abs(sweep) > 180),
                int(sweep > 0),
                xy(last), stroke(role),
            )
        )

    if kind == "label":
        x, y = node["position"]
        colour = ACCENT if role == "angle_label" else INK
        return (
            '<text %s x="%s" y="%s" '
            'text-anchor="%s" '
            'font-family="Georgia, STIX Two Math, Times New Roman, serif" '
            'font-size="%s" fill="%s">%s</text>'
            % (
                tag, number(x), number(y + node["size"] * 0.32),
                node["anchor"], node["size"],
                colour, maths(node["text"]),
            )
        )

    raise ValueError("Unknown scene component " + kind)


def svg(scene):
    if scene["shape"] == "pair":
        raise ValueError("Render paired diagrams using pair_html")

    title = scene["shape"].replace("_", " ").capitalize()
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'viewBox="0 0 %s %s" role="img" '
        'preserveAspectRatio="xMidYMid meet">'
        % (scene["width"], scene["height"]),
        "<title>%s</title>" % html.escape(title),
    ]
    parts.extend(draw(node) for node in scene["nodes"])
    parts.append("</svg>")
    return "".join(parts)


def pair_html(scene):
    return '<div class="geo-pair">' + "".join(
        '<div><div class="geo-letter">%s</div>%s</div>'
        % (letter, svg(child))
        for letter, child in zip(("A", "B"), scene["children"])
    ) + "</div>"


def render(scene):
    if scene["shape"] == "pair":
        return pair_html(scene)
    return svg(scene)
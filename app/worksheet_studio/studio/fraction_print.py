"""Vector illustrations for generated fraction questions.

Role: present · Part of: worksheet_studio/fractions · Pure
"""

import json
from fractions import Fraction
from math import gcd

from .fraction_scene import FractionScene, GREEN, PALE, PEACH, RUST
from .geometry_scene import point
from . import geometry_typst


def value(record):
    return Fraction(record["numerator"], record["denominator"])


def partition(s, name, d, x, y, w, h):
    n = d["parts"]
    shaded = set(d["shaded"])

    if d["shape"] == "circle":
        radius = min(w, h) / 2
        centre = (x + w / 2, y + h / 2)
        start = -90 + d.get("rotation", 0)

        for i in sorted(shaded):
            a = point(centre, radius, start + 360 * i / n)
            b = point(centre, radius, start + 360 * (i + 1) / n)
            s.fill(name + "sector" + str(i), [
                ["M", *centre],
                ["L", *a],
                ["A", radius, radius, 0, 0, 1, *b],
                ["Z"],
            ], GREEN)

        for i in range(n):
            p = point(centre, radius, start + 360 * i / n)
            s.line(name + "r" + str(i), centre, p, "construction")

        s.circle(name + "rim", centre, radius)
        return

    rows = d.get("rows", 1)
    cols = n // rows
    assert rows * cols == n

    dx = w / cols
    dy = h / rows

    for i in sorted(shaded):
        row, col = divmod(i, cols)
        s.rectangle(
            name + "fill" + str(i),
            x + col * dx, y + row * dy, dx, dy, GREEN,
        )

    for i in range(1, cols):
        a = x + i * dx
        s.line(name + "v" + str(i), (a, y), (a, y+h), "construction")

    for i in range(1, rows):
        a = y + i * dy
        s.line(name + "h" + str(i), (x, a), (x+w, a), "construction")

    s.outline(name + "edge", x, y, w, h)


def layout(d):
    kind = d["shape"]
    s = FractionScene(kind, 120)

    if kind in ("bar", "grid", "circle"):
        if kind == "circle":
            s.height = 164
            partition(s, "given", d, 106, 8, 148, 148)
        elif kind == "grid":
            s.height = 146
            partition(s, "given", d, 60, 8, 240, 130)
        else:
            s.height = 84
            partition(s, "given", d, 15, 14, 330, 56)

    elif kind == "match":
        s.height = 215
        source = d["source"]

        if source["shape"] == "circle":
            partition(s, "source", source, 141, 3, 78, 78)
        else:
            partition(s, "source", source, 44, 16, 294, 40)

        for i, option in enumerate(d["options"]):
            y = 92 + i * 40
            s.label("letter" + str(i), (18, y+13), "ABC"[i], size=20)
            partition(s, "option" + str(i), option, 44, y, 294, 26)

    elif kind == "unequal_bar":
        s.height = 106
        widths = d["widths"]
        unit = 330 / sum(widths)
        cursor = 15

        for i, width in enumerate(widths):
            if i in d["shaded"]:
                s.rectangle("shade" + str(i), cursor, 13, width*unit, 59, GREEN)
            cursor += width * unit

        s.outline("outline", 15, 13, 330, 59)
        cursor = 15

        for i, width in enumerate(widths[:-1]):
            cursor += width * unit
            s.line("cut" + str(i), (cursor, 13), (cursor, 72))

        for i in range(sum(widths)+1):
            x = 15 + unit * i
            s.line("unit" + str(i), (x, 76), (x, 89), "angle")

    elif kind == "partial_bar":
        s.height = 110
        n = d["visible_parts"]
        s.bar("visible", 47, 10, 266, 49, n, n)
        s.bracket(
            "length", 47, 313, 66,
            "%s %s" % (d["known_length"], d.get("unit", "cm")),
        )

    elif kind == "equivalent_bars":
        s.height = 119
        partition(s, "first", d["source"], 15, 8, 330, 40)
        partition(s, "second", d["target"], 15, 69, 330, 40)

    elif kind == "multiple_bars":
        counts = d["shaded_counts"]
        n = d["parts_per_whole"]
        cols = min(3, len(counts))
        rows = (len(counts) + cols - 1) // cols
        s.height = 64 * rows + 8
        width = (330 - 12 * (cols-1)) / cols

        for i, count in enumerate(counts):
            row, col = divmod(i, cols)
            s.bar(
                "whole" + str(i),
                15 + col*(width+12), 8 + row*64,
                width, 46, n, count,
            )

    elif kind == "number_line":
        s.height = 110
        lo, hi = d["minimum"], d["maximum"]
        divisions = d["subdivisions"]
        total = (hi-lo) * divisions

        s.line("axis", (20, 54), (340, 54))

        for i in range(total+1):
            x = 20 + 320 * i / total
            major = i % divisions == 0
            length = 13 if major else 7

            s.line(
                "tick" + str(i),
                (x, 54-length), (x, 54+length),
                "boundary" if major else "construction",
            )

            if major:
                s.label(
                    "integer" + str(i),
                    (x, 88), lo + i // divisions, size=19,
                )

        for i, marker in enumerate(d.get("markers", [])):
            position = value(marker["position"])
            x = 20 + 320 * float((position-lo)/(hi-lo))
            s.circle("dot" + str(i), (x, 54), 4, "centre")
            s.label(
                "mark" + str(i), (x, 19),
                marker["label"], size=21,
            )
            s.line("pointer" + str(i), (x, 32), (x, 47), "angle")

    elif kind == "quantity_bar":
        n = d["parts"]
        selected = d["selected_parts"]
        s.height = 110

        if selected > n:
            raise ValueError("Quantity bar exceeds one whole")

        s.bar("amount", 17, 10, 326, 49, n, selected)

        split = 17 + 326 * selected / n
        bounds = {
            "whole": (17, 343),
            "selected": (17, split),
            "remaining": (split, 343),
        }
        left, right = bounds[d["known"]]
        known = str(value(d["known_value"]))
        unit = d.get("unit", "")

        if unit == "£":
            label = "£" + known
        else:
            label = (known + " " + unit).strip()

        s.bracket("known", left, right, 66, label)

    elif kind == "additive_bars":
        s.height = 116

        for i, term in enumerate(d["terms"]):
            s.bar(
                "term" + str(i), 16, 8+i*60, 328, 39,
                term["denominator"], term["numerator"],
                GREEN if i == 0 else RUST,
            )

    elif kind == "fraction_area":
        s.height = 188
        horizontal = d["horizontal"]
        vertical = d["vertical"]
        cols = horizontal["denominator"]
        rows = vertical["denominator"]
        count = horizontal["numerator"]

        s.rectangle("selected", 58, 36, 270*count/cols, 138, GREEN)

        for i in range(1, cols):
            x = 58 + 270*i/cols
            s.line("column" + str(i), (x, 36), (x, 174), "construction")

        for i in range(1, rows):
            y = 36 + 138*i/rows
            s.line("row" + str(i), (58, y), (328, y), "construction")

        s.outline("whole", 58, 36, 270, 138)
        end = 36 + 138 * vertical["numerator"] / rows
        s.line("side", (48, 36), (48, end), "angle")
        s.line("top", (48, 36), (55, 36), "angle")
        s.line("bottom", (48, end), (55, end), "angle")
        s.label("vertical", (22, (36+end)/2), str(value(vertical)))
        s.label("horizontal", (58+135*count/cols, 14), str(value(horizontal)))

    elif kind == "fraction_rectangle":
        s.height = 170
        a = value(d["length"])
        b = value(d["width"])
        scale = min(230/float(a), 110/float(b))
        w, h = float(a)*scale, float(b)*scale
        x, y = 200-w/2, 94-h/2
        s.rectangle("inside", x, y, w, h, PALE)
        s.outline("edge", x, y, w, h)
        s.label("length", (200, y-19), str(a)+" cm")
        s.label("width", (x-37, 94), str(b)+" cm")

    elif kind == "measurement_division":
        s.height = 165
        a, b = d["amount"], d["portion"]
        av, bv = value(a), value(b)
        denominator = (
            a["denominator"] * b["denominator"]
            // gcd(a["denominator"], b["denominator"])
        )

        wholes = max(1, -(-av.numerator // av.denominator),
                     -(-bv.numerator // bv.denominator))
        width = 320 / wholes
        units = denominator * wholes

        s.bar(
            "amount", 20, 35, 320, 39,
            units, int(av*denominator),
        )
        s.bar(
            "portion", 20, 103, width*float(bv), 31,
            int(bv*denominator), int(bv*denominator), PEACH,
        )

        for i in range(1, wholes):
            x = 20 + width*i
            s.line("whole" + str(i), (x, 31), (x, 78))

        s.label("amount_label", (180, 14), str(av))
        s.label(
            "portion_label",
            (max(38, 20+width*float(bv)/2), 151),
            str(bv),
        )

    elif kind == "successive_bars":
        s.height = 150
        a, b = d["first"], d["second"]
        split = 18 + 324 * float(value(a))
        s.bar(
            "original", 18, 10, 324, 42,
            a["denominator"], a["numerator"], PEACH, GREEN,
        )
        s.line("guide1", (split, 55), (split, 91), "guide")
        s.line("guide2", (342, 55), (342, 91), "guide")
        s.bar(
            "remaining", split, 94, 342-split, 41,
            b["denominator"], 0, GREEN, PALE,
        )

    else:
        raise ValueError("Unknown fraction drawing: " + kind)

    return s.result()


def render(drawing, width=196):
    """Keep text in Typst and geometry in vector paths."""
    from .fraction_paper import prose

    scene = layout(drawing)
    scale = width / scene["width"]
    height = scene["height"] * scale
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
        colour = "rust" if node["role"] == "angle_label" else "forest"
        size = max(9.5, node["size"]*scale)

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
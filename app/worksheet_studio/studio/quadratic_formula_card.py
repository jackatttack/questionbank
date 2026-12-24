"""The quadratic formula card and its worked example.

Role: present · Part of: worksheet_studio/quadratics · Pure

Printed across the page above a stage. Each card receives typeset, which
turns the family's printed notation into a Typst equation. In the worked
example the three values are coloured so they can be followed into the
formula. The brackets carry the same meaning without the colour.
"""

import re

from questionbank.quadratic_model import FORMULA

from . import expanding_print as art


# ---- Settings (editable) ---------------------------------------------

COLOURS = {"a": "rust", "b": "forest", "c": 'rgb("#2f5d8a")'}
PAPER = 'rgb("#f3f7f1")'
FORMULA_SIZE = 15
STEP_SIZE = 12
ENTRY_SIZE = 10.5
CARD_WIDTH = 300


def box(content, width):
    return ("#block(width:%spt,fill:%s,stroke:0.7pt+pale,radius:5pt,"
            "inset:(x:14pt,y:11pt),breakable:false)[\n%s\n]"
            % (width, PAPER, content))


def coloured(letter, value):
    return "#text(fill:%s,$%s$)" % (COLOURS[letter], value)


def equation(source, size=STEP_SIZE):
    return "#text(%spt)[%s]" % (size, source)


def label(value):
    return '#text(9.5pt,fill:rust,weight:"bold")[%s]' % art.text(value)


def formula_card(fig, width, typeset):
    return box("#align(center)[%s]" % equation(typeset(FORMULA), FORMULA_SIZE),
               min(width, CARD_WIDTH))


def with_values(source, values):
    """Swap the letters in the typeset formula for bracketed values."""
    return re.sub(r"(?<![\w.])([abc])(?![\w.])",
                  lambda m: coloured(m[1], "(%s)" % values[m[1]]), source)


def formula_example(fig, width, typeset):
    values = dict(zip("abc", fig["coefficients"]))
    named = "#h(14pt)".join(
        "#box[%s]" % coloured(k, "%s = %s" % (k, values[k])) for k in "abc")
    left = "\n#v(8pt)\n".join([
        label("Worked example"),
        "#text(11pt)[%s]%s" % (art.text("Solve "), equation(typeset(fig["equation"]), 13)),
        equation(named),
        equation(typeset(FORMULA), 13),
        equation(with_values(typeset(FORMULA), values), 13),
    ])
    steps = []
    for name, entry, value in zip(("Type this, using the plus sign",
                                   "Then change it to a minus sign"),
                                  fig["entries"], fig["values"]):
        steps += [label(name), equation(typeset(entry), ENTRY_SIZE),
                  equation(typeset(value))]
    right = "\n#v(5pt)\n".join(steps + [
        label("To two decimal places"),
        "#text(%spt)[%s]" % (STEP_SIZE, "#text(10.5pt)[ or ]".join(
            "#box[%s]" % typeset(part) for part in fig["rounded"].split(" or "))),
        label("Exact answer"), equation(typeset(fig["exact"])),
        "#text(10pt)[%s%s]" % (art.text("Estimates from the graph: "), " and ".join(
            "#box[%s]" % typeset(part) for part in fig["estimates"].split(" and "))),
    ])
    return box("#grid(columns:(1fr,1.12fr),column-gutter:18pt,align:top+left,\n"
               "[%s],\n[%s])" % (left, right), width)


CARDS = {"formula_card": formula_card, "formula_example": formula_example}

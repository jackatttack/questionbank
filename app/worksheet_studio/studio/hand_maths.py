"""Short pieces of maths in the hand's own writing, for a printed page.

Role: present · Part of: worksheet_studio/theme

    define(equations, compile, hand)     Typst that sets a list, hands, with a
                                         picture for each (maths, size)

Typst lays each one out on a page of its own, goodink writes those pages, and
the strokes come back as a picture of the same size. So fractions and powers
are where print would put them, and a GoodNotes page of the same lesson looks
the same.
"""
import json
import random

from goodink.pdf_page import read_pdf
from goodink.whole_page import write_page

AIR = 3                      # points round each, so that no stroke is cut
INK = "202e2b"


def picture(page):
    """The strokes of a goodink Page as SVG."""
    wide, high = page.size
    lines = "".join(
        '<path stroke="#%02x%02x%02x" stroke-width="%.2f" d="M%s"/>' % (
            *(round(255 * part) for part in stroke.colour), stroke.width,
            "L".join("%.2f %.2f" % point for point in stroke.points))
        for stroke in page.strokes)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.3f %.3f" '
            'width="%.3f" height="%.3f"><g fill="none" stroke-linecap="round" '
            'stroke-linejoin="round">%s</g></svg>' % (wide, high, wide, high, lines))


def define(equations, compile, hand, ink=INK, name="hands"):
    if not equations:
        return "#let %s = ()\n" % name
    pages = "\n#pagebreak()\n".join(
        "#text(%gpt)[%s]" % (size, maths) for maths, size in equations)
    printed = read_pdf(compile(
        "#set page(width:auto,height:auto,margin:%dpt)\n#set text(font:"
        '"Libertinus Serif",fill:rgb("#%s"))\n#show math.equation: set text('
        'font:"New Computer Modern Math",top-edge:"bounds",bottom-edge:"bounds")'
        "\n%s" % (AIR, ink, pages)))
    if len(printed) != len(equations):
        raise ValueError("Expected a page for each piece of maths")
    drawn = []
    for i, page in enumerate(printed):
        written, missing = write_page(page, hand, random.Random(i), paper="plain")
        if missing:
            raise ValueError("Cannot write %s" % sorted(missing))
        drawn.append('box(width:%.3fpt,height:%.3fpt,image(bytes(%s),format:"svg",width:100%%))'
                     % (*page.size, json.dumps(picture(written))))
    return "#let %s = (%s,)\n" % (name, ",\n".join(drawn))

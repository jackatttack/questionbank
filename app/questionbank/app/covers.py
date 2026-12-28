"""Mathematical cover illustrations for the QuestionBank library.

Role: present · Part of: questionbank/app · Pure

Each registered ladder has a small hand-authored SVG illustration.
The artwork identifies a mathematical idea and contains no generated
student material. All drawings share a 180 by 104 coordinate system.
"""

from html import escape
from math import cos, sin, pi


# ---- Settings (editable) -----------------------------------------------

PINE = "#175747"
INK = "#20483e"
CLAY = "#ae5133"
SAGE = "#82a996"
MINT = "#d4e7db"
PEACH = "#f1d8c8"
ORANGE = "#d98a68"
RULE = "#b4cbbd"

PAPERS = {
    "Number": "#f1f3e8",
    "Algebra": "#edf4ec",
    "Geometry": "#eef4f0",
    "Ratio": "#f8efe3",
    "Statistics": "#f3f1e6",
    "Probability": "#f6efe4",
}


# ---- Drawing vocabulary ------------------------------------------------

def path(d, stroke=PINE, width=1.8, fill="none", dash=""):
    extra = ' stroke-dasharray="%s"' % dash if dash else ""
    return (
        '<path d="%s" stroke="%s" stroke-width="%s" fill="%s" '
        'stroke-linejoin="round" stroke-linecap="round"%s/>'
        % (d, stroke, width, fill, extra)
    )


def line(x1, y1, x2, y2, colour=PINE, width=1.8, dash=""):
    return path(
        "M%g %gL%g %g" % (x1, y1, x2, y2),
        colour, width, dash=dash,
    )


def circle(x, y, radius, fill=MINT, stroke=PINE, width=1.5):
    return (
        '<circle cx="%g" cy="%g" r="%g" fill="%s" '
        'stroke="%s" stroke-width="%g"/>'
        % (x, y, radius, fill, stroke, width)
    )


def box(x, y, width, height, fill=MINT, stroke=PINE, weight=1.4):
    return (
        '<rect x="%g" y="%g" width="%g" height="%g" '
        'fill="%s" stroke="%s" stroke-width="%g" rx="1"/>'
        % (x, y, width, height, fill, stroke, weight)
    )


def text(x, y, value, size=17, colour=INK, italic=False):
    return (
        '<text x="%g" y="%g" text-anchor="middle" '
        'font-family="Georgia,Times New Roman,serif" '
        'font-style="%s" font-size="%g" fill="%s">%s</text>'
        % (x, y, "italic" if italic else "normal",
           size, colour, escape(str(value)))
    )


def arrow(x1, y1, x2, y2, colour=CLAY):
    from math import atan2
    angle = atan2(y2 - y1, x2 - x1)
    result = line(x1, y1, x2, y2, colour, 1.6)
    for offset in (-0.55, 0.55):
        result += line(
            x2, y2,
            x2 - 6 * cos(angle + offset),
            y2 - 6 * sin(angle + offset),
            colour, 1.6,
        )
    return result


def fraction(x, y, top, bottom, width=48, size=18, colour=INK):
    return (
        text(x, y - 7, top, size, colour, True)
        + line(x - width / 2, y, x + width / 2, y, colour, 1.3)
        + text(x, y + size, bottom, size, colour, True)
    )


# ---- Number ------------------------------------------------------------

def factors():
    parts = [
        line(90, 22, 56, 49, SAGE),
        line(90, 22, 124, 49, SAGE),
        line(124, 49, 101, 80, SAGE),
        line(124, 49, 147, 80, SAGE),
    ]
    for x, y, value, prime in (
        (90, 19, 30, False),
        (56, 49, 2, True),
        (124, 49, 15, False),
        (101, 81, 3, True),
        (147, 81, 5, True),
    ):
        parts.append(circle(
            x, y, 12,
            PEACH if prime else MINT,
            CLAY if prime else PINE,
        ))
        parts.append(text(x, y + 5, value, 15, CLAY if prime else INK))
    return "".join(parts)


def fractions():
    parts = []
    for row, (numerator, denominator) in enumerate(((3, 4), (6, 8))):
        y = 20 + row * 40
        width = 104 / denominator
        for i in range(denominator):
            fill = (SAGE if row == 0 else ORANGE) if i < numerator else "#fffdf5"
            parts.append(box(19 + width * i, y, width, 23, fill, PINE, 1))
        parts.append(fraction(145, y + 11, numerator, denominator, 20, 15))
    return "".join(parts)


def indices():
    return (
        text(45, 61, "x", 35, PINE, True)
        + text(59, 38, "3", 18, CLAY)
        + text(78, 57, "×", 24, SAGE)
        + text(101, 61, "x", 35, PINE, True)
        + text(115, 38, "2", 18, CLAY)
        + path("M59 25Q87 4 115 25", CLAY, 1.2)
        + text(87, 20, "+", 16, CLAY)
        + text(90, 87, "=  x⁵", 21, PINE, True)
    )


def standard_form():
    """Three digits crossing the decimal point, and the short way to say so."""
    parts = [line(90, 12, 90, 66, CLAY, 1.6)]
    for x in (30, 50, 70, 110, 130, 150):
        parts.append(line(x, 12, x, 66, RULE, 1))
    for left, y in ((30, 15), (70, 42)):
        parts.append(box(left + 2, y, 56, 21, MINT))
        parts += [text(left + 10 + 20 * i, y + 16, digit, 16, PINE, True)
                  for i, digit in enumerate("407")]
    parts.append(path("M91 25Q112 24 118 39", CLAY, 1.4))
    return ("".join(parts) + text(82, 92, "4.07 × 10", 20, PINE, True)
            + text(129, 83, "2", 13, CLAY, True))


def displays():
    """Two groups of bars on one baseline."""
    parts = [line(22, 12, 22, 86, PINE, 1.8), line(22, 86, 184, 86, PINE, 1.8)]
    for i, (a, b) in enumerate(((60, 44), (50, 26), (38, 32))):
        x = 32 + 52 * i
        parts.append(box(x, 86 - a, 18, a, MINT, PINE))
        parts.append(box(x + 18, 86 - b, 18, b, CLAY, PINE))
    return "".join(parts)


def pie():
    """One whole turn, shared by three groups."""
    def edge(turn, size=40):
        angle = turn * pi / 180
        return 100 + size * sin(angle), 50 - size * cos(angle)

    parts, start = [], 0
    for sweep, fill in ((144, MINT), (108, CLAY), (108, "#fffdf7")):
        a, b = edge(start), edge(start + sweep)
        parts.append('<path d="M100 50L%.1f %.1fA40 40 0 0 1 %.1f %.1fZ" '
                     'fill="%s" stroke="%s" stroke-width="1.8" '
                     'stroke-linejoin="round"/>' % (*a, *b, fill, PINE))
        start += sweep
    return "".join(parts)


def sampling():
    """A list of people, with a few chosen in equal steps."""
    parts = []
    for i in range(24):
        row, column = divmod(i, 8)
        x, y = 30 + 20 * column, 22 + 28 * row
        fill = CLAY if i % 5 == 2 else MINT
        parts.append('<circle cx="%d" cy="%d" r="4.5" fill="%s"/>'
                     % (x, y - 5, fill))
        parts.append(path("M%d %dQ%d %d %d %d" % (x - 7, y + 10, x, y - 3,
                                                  x + 7, y + 10), fill, 3))
    return "".join(parts)


def scatter():
    """Points that rise, with a line of best fit."""
    parts = [line(28, 12, 28, 86, PINE, 1.8), line(28, 86, 180, 86, PINE, 1.8),
             line(34, 76, 174, 20, CLAY, 2.4)]
    for x, y in ((44, 66), (60, 72), (78, 52), (94, 58), (112, 40), (130, 44),
                 (146, 26), (164, 32)):
        parts += [line(x - 4, y - 4, x + 4, y + 4, PINE, 2.2),
                  line(x - 4, y + 4, x + 4, y - 4, PINE, 2.2)]
    return "".join(parts)


def histogram():
    """Touching bars with different widths."""
    parts = [line(22, 12, 22, 86, PINE, 1.8), line(22, 86, 184, 86, PINE, 1.8)]
    for x, wide, tall, fill in ((22, 26, 24, MINT), (48, 26, 68, CLAY),
                                (74, 54, 46, MINT), (128, 52, 24, MINT)):
        parts.append(box(x, 86 - tall, wide, tall, fill, PINE))
    return "".join(parts)


def box_plots():
    """Two box plots on one scale."""
    parts = [line(24, 86, 188, 86, PINE, 1.8)]
    parts += [line(x, 86, x, 90, PINE, 1.4) for x in range(28, 189, 20)]
    for y, colour, (a, b, c, d, e) in (
            (32, PINE, (36, 70, 92, 128, 172)),
            (62, CLAY, (52, 84, 112, 134, 160))):
        parts += [line(a, y, b, y, colour, 2), line(d, y, e, y, colour, 2)]
        parts += [line(x, y - 5, x, y + 5, colour, 2) for x in (a, e)]
        parts += [line(x, y - 10, x, y + 10, colour, 2.2) for x in (b, c, d)]
        parts += [line(b, v, d, v, colour, 2.2) for v in (y - 10, y + 10)]
    return "".join(parts)


def cumulative():
    """A graph that climbs, and the lines used to read its middle."""
    parts = [line(28, 10, 28, 86, PINE, 1.8), line(28, 86, 184, 86, PINE, 1.8),
             line(28, 48, 93, 48, CLAY, 2), line(93, 48, 93, 86, CLAY, 2),
             path("M28 86L52 78L78 56L130 24L182 12", PINE, 2.4)]
    for x, y in ((52, 78), (78, 56), (130, 24)):
        parts += [line(x - 4, y - 4, x + 4, y + 4, PINE, 2),
                  line(x - 4, y + 4, x + 4, y - 4, PINE, 2)]
    return "".join(parts)


def tables():
    """Stems on the left of the rule, and their leaves in order."""
    parts = [line(58, 12, 58, 88, PINE, 1.8)]
    for i, (stem, leaves) in enumerate((("1", "2449"), ("2", "035"),
                                        ("3", "1"))):
        y = 32 + 24 * i
        parts.append(text(40, y, stem, 17, PINE, True))
        for k, leaf in enumerate(leaves):
            parts.append(box(66 + 28 * k, y - 16, 22, 21, MINT))
            parts.append(text(77 + 28 * k, y, leaf, 16, CLAY, True))
    return "".join(parts)


def inequalities():
    """The numbers from −2 up to 3: one end left out, one end included."""
    parts = [line(16, 48, 184, 48, PINE, 1.6)]
    for i in range(7):
        parts.append(line(28 + 24 * i, 42, 28 + 24 * i, 54, PINE, 1.6))
    parts.append(line(58, 48, 172, 48, CLAY, 6))
    parts.append('<circle cx="52" cy="48" r="7" fill="%s" stroke="%s" '
                 'stroke-width="3"/>' % ("#fffdf7", CLAY))
    parts.append('<circle cx="172" cy="48" r="8" fill="%s"/>' % CLAY)
    return "".join(parts) + text(52, 78, "−2", 15, PINE, True) + text(
        172, 78, "3", 15, PINE, True)


def sequences():
    """Three pictures that grow by one column, with one tile that stays."""
    parts = []
    for picture, left in ((1, 16), (2, 52), (3, 106)):
        for column in range(picture):
            for row in range(3):
                parts.append(box(left + 18 * column, 14 + 18 * row, 16, 16,
                                 MINT, PINE))
        parts.append(box(left, 74, 16, 16, CLAY, PINE))
    return "".join(parts)


def percentages():
    """A hundred square with 35 shaded, and the number it shows."""
    parts = [box(20, 14, 76, 22.8, MINT, "none"),
             box(20, 36.8, 38, 7.6, MINT, "none")]
    for i in range(11):
        at = 7.6 * i
        parts.append(line(20, 14 + at, 96, 14 + at, SAGE, 0.7))
        parts.append(line(20 + at, 14, 20 + at, 90, SAGE, 0.7))
    parts.append(path("M20 14H96V90H20Z", PINE, 1.8))
    return "".join(parts) + text(137, 63, "35%", 27, CLAY, True)


def surds():
    return (
        box(44, 23, 58, 58, MINT)
        + line(44, 81, 102, 23, CLAY, 2.3)
        + path("M44 72H53V81", PINE, 1.2)
        + text(73, 96, "1", 15)
        + text(32, 57, "1", 15)
        + text(129, 55, "√2", 25, CLAY)
    )


# ---- Algebra -----------------------------------------------------------

def algebraic_fractions():
    return (
        fraction(90, 50, "x² − 9", "x + 3", 84, 23)
        + path("M35 25V76M145 25V76", SAGE, 1)
    )


def expanding():
    return (
        text(90, 59, "3(x + 4)", 29, PINE, True)
        + path("M46 34Q62 12 78 34", CLAY, 1.6)      # both from the 3
        + path("M46 34Q87 -14 128 34", CLAY, 1.6)
        + path("M71 31L78 34L79 26M120 32L128 34L128 25", CLAY, 1.5)
        + text(90, 87, "3x + 12", 18, CLAY, True)
    )


def factorising():
    return (
        box(40, 30, 67, 44, MINT)
        + box(107, 30, 33, 44, PEACH)
        + text(73, 22, "x", 16, INK, True)
        + text(123, 22, "3", 16, CLAY)
        + text(28, 57, "x", 16, INK, True)
        + text(73, 58, "x²", 21, PINE, True)
        + text(123, 58, "3x", 17, CLAY, True)
        + text(90, 94, "x(x + 3)", 16, PINE, True)
    )


def factorising_quadratics():
    """The factor pairs of 12, with the pair that makes 7x picked out."""
    parts = [text(90, 29, "x² + 7x + 12", 21, PINE, True)]
    for i, pair in enumerate(("1 × 12", "2 × 6", "3 × 4")):
        works = i == 2
        parts.append(box(14 + 52 * i, 42, 48, 22, PEACH if works else MINT,
                         CLAY if works else SAGE, 1.6 if works else 1))
        parts.append(text(38 + 52 * i, 58, pair, 14, CLAY if works else INK))
    parts.append(text(90, 90, "(x + 3)(x + 4)", 18, CLAY, True))
    return "".join(parts)


def formulae():
    return (
        text(90, 33, "A = πr²", 25, PINE, True)
        + arrow(90, 43, 90, 57)
        + text(90, 83, "r = √(A/π)", 21, CLAY, True)
    )


def linear():
    return (
        path("M90 57L75 84H105Z", PINE, 1.5, MINT)
        + line(26, 56, 154, 56, PINE, 2.5)
        + box(31, 30, 30, 23, MINT)
        + text(46, 47, "x", 19, PINE, True)
        + circle(73, 43, 10, PEACH, CLAY)
        + text(73, 48, "2", 14, CLAY)
        + box(115, 30, 31, 23, MINT)
        + text(130, 47, "7", 18)
    )


def linear_move():
    """A term changes sides, and its sign changes with it."""
    return (
        text(52, 36, "4x", 24, PINE, True)
        + text(84, 36, "+7", 24, CLAY, True)
        + text(127, 36, "= 27", 24, PINE, True)
        + path("M86 45C92 62 128 54 138 63", CLAY, 1.9)
        + path("M131 57L139 64L129 67", CLAY, 1.9)
        + text(47, 88, "4x", 24, PINE, True)
        + text(88, 88, "= 27", 24, PINE, True)
        + text(135, 88, "−7", 24, CLAY, True)
    )


def simplifying():
    return (
        text(42, 44, "3x", 23, PINE, True)
        + text(66, 44, "+", 18)
        + text(89, 44, "2y", 23, CLAY, True)
        + text(112, 44, "+", 18)
        + text(133, 44, "x", 23, PINE, True)
        + path("M28 49H55M122 49H144", PINE, 1.4)
        + path("M77 49H101", CLAY, 1.4)
        + text(90, 79, "4x + 2y", 23, INK, True)
    )


def straight_lines():
    parts = []
    for x in range(30, 151, 15):
        parts.append(line(x, 10, x, 94, RULE, .55))
    for y in range(17, 93, 15):
        parts.append(line(24, y, 156, y, RULE, .55))
    parts.extend([
        arrow(22, 62, 158, 62, PINE),
        arrow(75, 95, 75, 8, PINE),
        line(30, 77, 150, 17, CLAY, 2.5),
        path("M60 62H120V32", PINE, 1.5, "none", "4 3"),
        circle(60, 62, 3.5, CLAY, CLAY),
        circle(120, 32, 3.5, CLAY, CLAY),
    ])
    return "".join(parts)


def substitution():
    return (
        box(34, 13, 48, 24, MINT, SAGE)
        + box(98, 13, 48, 24, PEACH, CLAY)
        + text(58, 30, "a = 3", 16, PINE, True)
        + text(122, 30, "b = 5", 16, CLAY, True)
        + arrow(58, 42, 69, 59, PINE)
        + arrow(122, 42, 114, 59, CLAY)
        + text(90, 85, "2a + b", 26, INK, True)
    )


# ---- Ratio -------------------------------------------------------------

def ratio():
    parts = []
    for count, y, fill, stroke in (
        (3, 20, SAGE, PINE),
        (5, 48, PEACH, CLAY),
    ):
        for i in range(count):
            parts.append(box(30 + i * 24, y, 22, 20, fill, stroke, 1.2))
    parts.append(text(90, 92, "3 : 5", 22, INK))
    return "".join(parts)


def sharing():
    """One total split into 2 parts and 3 parts of the same size."""
    parts = [path("M30 27V20H150V27", INK, 1.6)]
    for i in range(5):
        fill, stroke = (SAGE, PINE) if i < 2 else (PEACH, CLAY)
        parts.append(box(31 + i * 24, 34, 22, 26, fill, stroke, 1.3))
    parts.append(text(54, 86, "£24", 17, PINE))
    parts.append(text(114, 86, "£36", 17, CLAY))
    return "".join(parts)


def proportion():
    """A straight line through the origin beside an inverse curve."""
    return (
        path("M22 14V86H82M100 14V86H160", INK, 1.6)
        + line(22, 86, 74, 22, PINE, 2.6)
        + path("M106 20C110 58 122 74 156 79", CLAY, 2.6)
        + text(66, 74, "kx", 16, PINE, True)
        + text(144, 48, "k/x", 16, CLAY, True)
    )


def ratio_problems():
    """A ratio becomes an equation between two fractions."""
    return (
        text(90, 36, "x : y = 3 : 4", 21, INK, True)
        + arrow(90, 46, 90, 60, CLAY)
        + text(90, 86, "4x = 3y", 23, PINE, True)
    )


def mixed_shares():
    """A bar, and under one part of it the share of that part."""
    return (
        path("M22 26H112V50H22Z", PINE, 1.6, SAGE)
        + path("M112 26H158V50H112Z", PINE, 1.6, MINT)
        + path("M22 58H67V82H22Z", PINE, 1.6, PEACH)
        + path("M67 58H112V82H67Z", PINE, 1.6, MINT)
        + text(67, 44, "2/3", 15, INK)
        + text(135, 44, "1/3", 15, INK)
        + text(135, 75, "2 : 1", 15, PINE)
        + text(44.5, 75, "50%", 14, CLAY)
    )


# ---- Geometry ----------------------------------------------------------

def angle_foundations():
    return (
        path("M48 78L129 78M48 78L89 13", PINE, 2)
        + path("M48 78L76 78A28 28 0 0 0 63 54Z", CLAY, 1.4, PEACH)
        + circle(48, 78, 2.5, PINE, PINE)
        + text(89, 60, "θ", 22, CLAY, True)
    )


def bearings():
    return (
        circle(84, 59, 31, "none", RULE, 1)
        + arrow(84, 90, 84, 18, PINE)
        + line(43, 59, 125, 59, RULE, 1, "3 3")
        + text(84, 13, "N", 13, PINE)
        + path("M84 59L84 34A25 25 0 0 1 106 47Z", CLAY, 1.3, PEACH)
        + arrow(84, 59, 143, 25, CLAY)
        + circle(84, 59, 2.8, PINE, PINE)
        + text(143, 51, "060°", 15, CLAY)
    )


def parallel():
    return (
        path("M24 32H156M24 72H156", PINE, 2)
        + path("M128 27L135 32L128 37M128 67L135 72L128 77", PINE, 1.5)
        + line(52, 94, 128, 10, CLAY, 2)
        + path("M108 32H125A17 17 0 0 1 97 45Z", CLAY, 1.2, PEACH)
        + path("M72 72H89A17 17 0 0 1 61 85Z", CLAY, 1.2, PEACH)
    )


def perimeter():
    return (
        path("M33 21H94V47H145V82H33Z", PINE, 2, MINT)
        + path("M33 21H94V47H145", CLAY, 2.5)
        + text(64, 15, "x + 2", 13, CLAY, True)
        + text(119, 40, "4", 14, CLAY)
        + text(89, 97, "3x", 14, PINE, True)
    )


def connected():
    """A triangle between parallel lines, with a pair of alternate angles."""
    return (
        path("M84 26L46 82H132Z", PINE, 1.9, MINT)
        + path("M20 26H160M20 82H160", PINE, 2)
        + path("M126 21L133 26L126 31M146 77L153 82L146 87", PINE, 1.5)
        + path("M46 82H62A16 16 0 0 0 55 68.8Z", CLAY, 1.2, PEACH)
        + path("M84 26H68A16 16 0 0 0 75 39.2Z", CLAY, 1.2, PEACH)
    )


def hidden_radius():
    """The radius that makes two isosceles triangles."""
    return (
        path("M84.4 93.6L90.0 54.0L56.8 31.6Z", PINE, 1.9, MINT)
        + path("M128.8 44.3L90.0 54.0L56.8 31.6Z", PINE, 1.9, PEACH)
        + path("M50.0 54.0A40 40 0 1 1 130.0 54.0A40 40 0 1 1 50.0 54.0Z",
             PINE, 2)
        + path("M56.8 31.6L90.0 54.0", CLAY, 3)
    )


def tangent_chord():
    """The angle by a tangent and its match in the alternate segment."""
    return (
        path("M52.0 48.0A38 38 0 1 1 128.0 48.0A38 38 0 1 1 52.0 48.0Z",
             PINE, 2)
        + path("M57.1 29.0L65.6 43.7A17 17 0 0 0 74.1 29.6Z", PINE, 1.2, MINT)
        + path("M90.0 86.0L99.0 71.6A17 17 0 0 1 107.0 86.0Z",
             CLAY, 1.2, PEACH)
        + path("M90.0 86.0L57.1 29.0L124.2 31.3", PINE, 1.9)
        + path("M90.0 86.0L124.2 31.3", CLAY, 2.6)
        + path("M34 86H146", PINE, 2)
    )


def star_trek():
    """The angle at the centre and its partner on the circumference."""
    return (
        path("M50.0 54.0A40 40 0 1 1 130.0 54.0A40 40 0 1 1 50.0 54.0Z", PINE, 2)
        + path("M87.2 14.1L79.9 27.2A15 15 0 0 0 93.8 27.6Z", PINE, 1.2, MINT)
        + path("M90.0 54.0L79.4 59.6A12 12 0 0 0 98.9 62.0Z", CLAY, 1.2, PEACH)
        + path("M54.7 72.8L87.2 14.1L119.7 80.8", PINE, 1.9)
        + path("M54.7 72.8L90.0 54.0L119.7 80.8", PINE, 1.9)
        + path("M54.7 72.8A40 40 0 0 0 119.7 80.8", CLAY, 3)
    )


def polygons():
    points = [
        (90 + 42 * cos(-pi / 2 + i * 2 * pi / 5),
         52 + 42 * sin(-pi / 2 + i * 2 * pi / 5))
        for i in range(5)
    ]
    outline = "M" + "L".join("%g %g" % p for p in points) + "Z"
    parts = [path(outline, PINE, 1.9, MINT)]
    for i in (2, 3):
        parts.append(line(*points[0], *points[i], CLAY, 1.5, "4 3"))
    return "".join(parts)


def moves():
    """A triangle and its reflection, either side of a fold."""
    return (
        path("M80 78V26L30 78Z", PINE, 1.9, MINT)
        + path("M100 78V26L150 78Z", CLAY, 1.9, PEACH)
        + line(90, 12, 90, 94, PINE, 1.8, "5 4")
        + line(80, 26, 100, 26, SAGE, 1.2, "2 3")
        + line(30, 78, 150, 78, SAGE, 1.2, "2 3")
    )


def turning():
    """A triangle and its quarter turn about a marked point."""
    return (
        path("M98 74H154L98 38Z", PINE, 1.9, MINT)
        + path("M82 74V18L46 74Z", CLAY, 1.9, PEACH)
        + path("M116 90A26 26 0 0 0 90 64", CLAY, 1.6)
        + line(86, 86, 94, 94, PINE, 2)
        + line(86, 94, 94, 86, PINE, 2)
    )


def enlarging():
    """A triangle and its enlargement, on rays from one centre."""
    return (
        line(18, 86, 162, 74, SAGE, 1.2, "3 4")
        + line(18, 86, 106, 14, SAGE, 1.2, "3 4")
        + path("M58 80L80 81L62 50Z", PINE, 1.9, MINT)
        + path("M98 74L142 76L106 14Z", CLAY, 1.9, PEACH)
        + line(14, 82, 22, 90, PINE, 2)
        + line(14, 90, 22, 82, PINE, 2)
    )


def combining():
    """A triangle, its dashed first image, and where it finishes."""
    return (
        path("M46 80V32L14 80Z", PINE, 1.9, MINT)
        + path("M66 80V32L98 80Z", SAGE, 1.4, "none", "4 3")
        + path("M150 80V32L118 80Z", CLAY, 1.9, PEACH)
        + line(56, 14, 56, 92, PINE, 1.8, "5 4")
        + line(108, 14, 108, 92, PINE, 1.8, "5 4")
    )


def arrows():
    """Two vectors of a triangle, and the route between their tips."""
    return (
        line(34, 84, 146, 84, PINE, 2)
        + line(34, 84, 104, 18, PINE, 2)
        + line(146, 84, 104, 18, CLAY, 2)
        + path("M88 78L96 84L88 90", PINE, 2)
        + path("M66 45L76 44L74 54", PINE, 2)
        + path("M119 53L121 43L130 49", CLAY, 2)
    )


def similarity():
    """A triangle and its enlargement, with one matching side picked out."""
    return (
        path("M20 82H62L48 50Z", PINE, 1.9, MINT)
        + path("M76 82H160L132 18Z", PINE, 1.9, MINT)
        + line(20, 82, 62, 82, CLAY, 3) + line(76, 82, 160, 82, CLAY, 3)
        + text(41, 98, "1", 15, CLAY, True) + text(118, 98, "2", 15, CLAY, True)
    )


def pythagoras():
    return (
        path("M61 61H109V25Z", PINE, 1.7, "#fffdf6")
        + path("M61 61H109V109H61Z", PINE, 1.4, MINT)
        + path("M109 25H145V61H109Z", PINE, 1.4, MINT)
        + path("M61 61L109 25L73 -23L25 13Z", CLAY, 1.6, PEACH)
        + path("M102 61V54H109", PINE, 1.2)
    )


def triangles():
    return (
        path("M26 79L66 18L105 79Z", PINE, 1.8, MINT)
        + path("M66 18L134 25L153 79H105Z", PINE, 1.8, "none")
        + path("M66 18L105 79", CLAY, 2.2)
        + path("M37 79A11 11 0 0 0 32 70", CLAY, 1.5)
        + path("M142 79A11 11 0 0 1 149 69", CLAY, 1.5)
    )


def trigonometry():
    return (
        path("M29 80H144V16Z", PINE, 2, MINT)
        + path("M134 80V70H144", PINE, 1.4)
        + path("M29 80H60A31 31 0 0 0 56 65Z", CLAY, 1.4, PEACH)
        + text(76, 71, "θ", 18, CLAY, True)
        + text(155, 53, "x", 18, PINE, True)
        + text(80, 39, "12", 15, PINE)
    )


def connected_triangles():
    """Two right-angled triangles joined along one height."""
    return (
        path("M22 82H72V16Z", PINE, 2, MINT)
        + path("M72 82H158L72 16Z", PINE, 2, PEACH)
        + path("M72 16V82", CLAY, 3)
        + path("M82 82V72H72", PINE, 1.4)
        + text(82, 58, "h", 18, CLAY, True)
    )


def triangle_area():
    """Two arms, the angle between them and a dashed height."""
    return (
        path("M22 84H158L98 16Z", PINE, 2, MINT)
        + '<path d="M98 16V84" fill="none" stroke="%s" stroke-width="1.6" '
          'stroke-dasharray="4 3"/>' % PINE
        + path("M88 84V74H98", PINE, 1.4)
        + path("M46 84A24 24 0 0 0 39.8 67.8", CLAY, 2.4)
        + text(56, 76, "C", 13, CLAY, True)
        + text(50, 44, "a", 16, PINE, True)
        + text(126, 98, "b", 16, PINE, True)
    )


def cosine_rule():
    """The V at an angle, and the side across from it."""
    return (
        path("M52 82H150L24 18Z", "none", 0, MINT)
        + path("M150 82L24 18", CLAY, 3)
        + path("M24 18L52 82H150", PINE, 2.2)
        + path("M72 82A20 20 0 0 0 44 63.7", CLAY, 2.2)
        + text(24, 58, "b", 16, PINE, True)
        + text(100, 99, "c", 16, PINE, True)
        + text(102, 42, "a", 18, CLAY, True)
    )


def sine_rule():
    """Two sides, each in the colour of the angle opposite it."""
    return (
        path("M20 84H156L62 16Z", "none", 0, MINT)
        + path("M20 84H156", PINE, 2.2)
        + path("M156 84L62 16", CLAY, 3)
        + path("M20 84L62 16", PINE, 3)
        + path("M42 84A22 22 0 0 0 31.6 65.3", CLAY, 3)
        + path("M132 84A24 24 0 0 1 136.6 70", PINE, 3)
        + text(118, 42, "a", 18, CLAY, True)
        + text(28, 46, "b", 18, PINE, True)
    )


def circle_measures():
    """A circle with one sector lifted out of it."""
    return (
        path("M80 54L80 14A40 40 0 1 0 120 54Z", PINE, 2.2, MINT)
        + path("M90 44L90 4A40 40 0 0 1 130 44Z", CLAY, 2.2, PEACH)
        + text(62, 66, "π", 24, PINE, True)
        + text(101, 68, "r", 14, CLAY, True)
    )


def exact_values():
    """Half an equilateral triangle, with its three exact sides."""
    return (
        path("M44 84H136L90 6Z", PINE, 1.6, "none")
        + path("M44 84H90V6Z", PINE, 2, MINT)
        + path("M80 84V74H90", PINE, 1.4)
        + line(90, 84, 90, 6, CLAY, 2.2)
        + text(56, 42, "2", 15, PINE)
        + text(106, 58, "√3", 16, CLAY)
        + text(67, 97, "1", 15, PINE)
    )


# ---- Statistics --------------------------------------------------------

def averages():
    values = (2, 4, 3, 5, 1)
    parts = [line(25, 84, 155, 84, PINE, 1.3)]
    for i, value in enumerate(values):
        for j in range(value):
            parts.append(box(
                33 + i * 24, 72 - 12 * j, 18, 11,
                MINT if j < 3 else PEACH,
                PINE if j < 3 else CLAY,
                1,
            ))
    parts.extend([
        line(22, 48, 158, 48, CLAY, 1.7, "4 3"),
        text(90, 16, "x̄ = 3", 16, CLAY, True),
    ])
    return "".join(parts)


def connected_quadratics():
    """A line and a parabola, with the two points where they meet."""
    parts = [line(24, 80, 156, 80, SAGE, 1.3), line(82, 96, 82, 10, SAGE, 1.3)]
    parts.append(path("M42 16Q82 144 122 16", PINE, 2.4))
    parts.append(line(32, 86, 146, 18, CLAY, 2.2))
    for x, y in ((63.9, 66.9), (115, 36.5)):
        parts.append(circle(x, y, 4, PEACH, CLAY))
    return "".join(parts)


def completing_the_square():
    """x², two strips of 3x, and the corner that completes the square."""
    return (
        box(48, 12, 54, 54, MINT) + box(102, 12, 27, 54, MINT)
        + box(48, 66, 54, 27, MINT) + box(102, 66, 27, 27, PEACH, CLAY, 1.8)
        + text(75, 46, "x²", 21, PINE, True) + text(115.5, 44, "3x", 14, INK)
        + text(75, 85, "3x", 14, INK) + text(115.5, 85, "9", 15, CLAY, True)
    )


def quadratic_formula():
    """The whole formula, with a, b and c in place."""
    return (
        text(24, 59, "x =", 18, PINE, True)
        + text(68, 43, "−b ±", 17, PINE, True)
        + path("M91 38L95 36L99 46L104 25L173 25", CLAY, 1.6)
        + text(139, 43, "b² − 4ac", 15, CLAY, True)
        + line(46, 53, 174, 53, PINE, 1.6)
        + text(110, 75, "2a", 17, PINE, True)
    )


def quadratic_graphs():
    """A parabola, its axis of symmetry, both roots and the turning point."""
    parts = [line(24, 62, 156, 62, SAGE, 1.3), line(52, 96, 52, 10, SAGE, 1.3),
             line(98, 12, 98, 96, SAGE, 1.1, "4 3")]
    parts.append(path("M46 8Q98 164 150 8", PINE, 2.4))
    for x, y, fill, edge in ((69, 62, MINT, PINE), (127, 62, MINT, PINE),
                             (98, 86, PEACH, CLAY)):
        parts.append(circle(x, y, 4, fill, edge))
    return "".join(parts)


def simultaneous():
    """Two equations lined up, one letter crossed out, and what is left."""
    return (
        text(52, 32, "3x", 18, PINE, True) + text(92, 32, "+ 2y", 18, CLAY, True)
        + text(140, 32, "= 18", 18, PINE, True)
        + text(52, 58, "5x", 18, PINE, True) + text(92, 58, "− 2y", 18, CLAY, True)
        + text(140, 58, "= 14", 18, PINE, True)
        + text(22, 58, "+", 18, CLAY, True)
        + line(72, 34, 112, 19, CLAY, 2) + line(72, 60, 112, 45, CLAY, 2)
        + line(34, 67, 162, 67, PINE, 1.6)
        + text(52, 88, "8x", 18, PINE, True) + text(140, 88, "= 32", 18, PINE, True)
    )


def solving_quadratics():
    """One product equal to zero, split into two solutions."""
    return (
        text(90, 31, "(x − 3)(x + 2) = 0", 20, PINE, True)
        + line(20, 43, 160, 43, SAGE, 1.2)
        + line(90, 43, 90, 57, SAGE, 1.2, "3 3")
        + line(90, 77, 90, 92, SAGE, 1.2, "3 3")
        + box(20, 55, 54, 25, MINT)
        + box(106, 55, 54, 25, PEACH, CLAY)
        + text(47, 73, "x = 3", 15, PINE, True)
        + text(133, 73, "x = −2", 15, CLAY, True)
        + text(90, 72, "or", 15, CLAY)
    )


# ---- Probability -------------------------------------------------------

def probability_tree():
    parts = []
    for x, y, spread in ((16, 52, 24), (86, 28, 12), (86, 76, 12)):
        for sign in (-1, 1):
            end = y + sign * spread
            parts.append(line(x, y, x+70, end))
            parts.append(circle(x+70, end, 6, ORANGE if sign < 0 else MINT))
    return "".join(parts)


def probability():
    """Ten counters, the three successful ones filled, and the fraction."""
    parts = []
    for i in range(10):
        row, column = divmod(i, 5)
        x, y = 22 + column * 23, 38 + row * 27
        if i in (1, 4, 7):
            parts.append(circle(x, y, 9.5, ORANGE, CLAY, 1.6)
                         + circle(x, y, 6.4, "none", PEACH, 1))
        else:
            parts.append(circle(x, y, 9.5, MINT, SAGE, 1.1))
    parts.append(text(152, 45, "3", 24, CLAY) + line(138, 53, 166, 53, PINE, 1.8)
                 + text(152, 76, "10", 24, PINE))
    return "".join(parts)


# ---- Parts of longer ladders -------------------------------------------

def adding_powers():
    """Multiply the numbers, add the powers."""
    return (
        text(37, 58, "4 × 10", 19, PINE, True) + text(68, 47, "6", 13, CLAY)
        + text(87, 57, "×", 18, SAGE)
        + text(128, 58, "3 × 10", 19, PINE, True) + text(159, 47, "2", 13, CLAY)
        + path("M68 33Q113 4 159 33", CLAY, 1.5) + text(113, 30, "+", 17, CLAY)
        + text(76, 92, "1.2 × 10", 21, INK, True) + text(118, 81, "9", 14, CLAY)
    )


def light_signal():
    """A signal from one planet to another."""
    return (
        path("M30 86A62 62 0 0 1 92 24", RULE, 1.4, dash="4 4")
        + path("M30 100A124 124 0 0 1 154 14", RULE, 1.4, dash="4 4")
        + circle(38, 88, 11, ORANGE, CLAY) + circle(66, 34, 6, MINT)
        + circle(134, 21, 9, SAGE) + arrow(76, 33, 119, 24)
        + text(122, 74, "3 × 10", 22, PINE, True) + text(157, 62, "5", 14, CLAY)
    )


def adding_fractions():
    return (
        fraction(32, 47, 1, 3, 26, 24) + text(60, 54, "+", 24, CLAY)
        + fraction(88, 47, 1, 4, 26, 24) + text(116, 54, "=", 24, CLAY)
        + fraction(148, 47, 7, 12, 34, 24)
    )


def fraction_of_the_rest():
    """One third, then a quarter of what is left."""
    parts = [box(22, 16, 136, 25, MINT), box(22, 16, 136 / 3, 25, ORANGE)]
    left = 22 + 136 / 3
    parts += [line(left, 41, left, 62, RULE, 1.4), line(158, 41, 158, 62, RULE, 1.4)]
    width = (158 - left) / 4
    parts += [box(left + width * i, 62, width, 25, SAGE if i else ORANGE)
              for i in range(4)]
    return "".join(parts)


def perpendicular_lines():
    """The perpendicular bisector of a segment."""
    return (
        line(30, 80, 142, 24, PINE, 2.4) + line(64, 8, 109, 98, CLAY, 2.2, "6 4")
        + path("M94 48L98.5 57L89.5 61.5", CLAY, 1.4)
        + circle(30, 80, 4, PINE, PINE) + circle(142, 24, 4, PINE, PINE)
        + circle(86, 52, 4, CLAY, CLAY)
        + line(55, 61, 61, 72, PINE, 1.6) + line(111, 33, 117, 44, PINE, 1.6)
    )


def similar_areas():
    """Three times as long, nine times the area."""
    parts = [box(26, 63, 24, 24, ORANGE)]
    parts += [box(76 + 24 * i, 15 + 24 * j, 24, 24,
                  ORANGE if (i, j) == (0, 2) else MINT)
              for i in range(3) for j in range(3)]
    return "".join(parts) + text(38, 102, "1", 14, CLAY) + text(112, 102, "9", 14, CLAY)


# ---- Registry ----------------------------------------------------------

ARTWORK = {
    "factors.full": factors,
    "fractions.full": fractions,
    "fractions.understanding": fractions,
    "fractions.calculating": adding_fractions,
    "fractions.problems": fraction_of_the_rest,
    "indices.full": indices,
    "standard_form.full": standard_form,
    "standard_form.writing": standard_form,
    "standard_form.calculating": adding_powers,
    "standard_form.problems": light_signal,
    "percentages.full": percentages,
    "sequences.full": sequences,
    "inequalities.full": inequalities,
    "statistics.displays": displays,
    "statistics.tables": tables,
    "statistics.pie": pie,
    "statistics.sampling": sampling,
    "statistics.scatter": scatter,
    "statistics.histogram": histogram,
    "statistics.cumulative": cumulative,
    "statistics.box": box_plots,
    "surds.full": surds,
    "algebraic_fractions.full": algebraic_fractions,
    "expanding.full": expanding,
    "factorising.full": factorising,
    "quadratics.factorising": factorising_quadratics,
    "quadratics.solving": solving_quadratics,
    "quadratics.graphs": quadratic_graphs,
    "quadratics.formula": quadratic_formula,
    "quadratics.square": completing_the_square,
    "quadratics.connected": connected_quadratics,
    "simultaneous.linear": simultaneous,
    "formulae.full": formulae,
    "linear.full": linear,
    "simplifying.full": simplifying,
    "straight_lines.full": straight_lines,
    "straight_lines.equations": straight_lines,
    "straight_lines.perpendicular": perpendicular_lines,
    "substitution.full": substitution,
    "ratio.full": ratio,
    "ratio.sharing": sharing,
    "proportion.full": proportion,
    "ratio.problems": ratio_problems,
    "number.mixed": mixed_shares,
    "angles.foundations": angle_foundations,
    "bearings.full": bearings,
    "angles.parallel": parallel,
    "perimeter.linear": perimeter,
    "angles.polygons": polygons,
    "angles.connected": connected,
    "circle.theorems": star_trek,
    "circle.tangents": tangent_chord,
    "circle.connected": hidden_radius,
    "pythagoras.full": pythagoras,
    "similarity.full": similarity,
    "similarity.lengths": similarity,
    "similarity.volumes": similar_areas,
    "transformation.moves": moves,
    "transformation.turn": turning,
    "transformation.scale": enlarging,
    "transformation.combine": combining,
    "vector.full": arrows,
    "angles.triangles": triangles,
    "trigonometry.right": trigonometry,
    "trigonometry.connected": connected_triangles,
    "trigonometry.area": triangle_area,
    "trigonometry.cosine": cosine_rule,
    "trigonometry.sine": sine_rule,
    "area.circles": circle_measures,
    "trigonometry.exact": exact_values,
    "averages.full": averages,
    "probability.foundations": probability,
    "probability.trees": probability_tree,
}


# The Library shows these in place of an older drawing, which front pages and
# the diagram collection still have.
NEWER = {"linear.full": linear_move}


def cover(key, title=""):
    """The picture for the Library."""
    return illustration(key, title, NEWER.get(key))


def illustration(key, title="", draw=None):
    """Return a self-contained SVG suitable for an illustrated card."""
    draw = draw or ARTWORK.get(key)
    if draw is None:
        body = text(90, 61, "∑", 34, PINE)
    else:
        body = draw()

    if key == "pythagoras.full":
        body = '<g transform="translate(22 22) scale(.72)">%s</g>' % body

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'viewBox="0 0 180 104" preserveAspectRatio="xMidYMid meet" '
        'role="img" aria-label="%s">%s</svg>'
        % (escape(title or key, quote=True), body)
    )
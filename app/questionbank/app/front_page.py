"""The front page of a ladder: a big title over its library drawing.

Role: present · Part of: questionbank/app · Pure

    source(row, look, label="Set A", under="Answers")

Returns Typst for one A4 page, to go in front of a ladder's own pages. It
does not count as page 1. row is a library row (library_data.load_rows).
under is a second line for anything but the plain ladder: its answers, or a
range of stages.

Every area has a colour, so a shelf of ladders can be sorted by eye. The
title is set as large as its longest word allows.
"""

import json

from . import covers

# ---- Settings (editable) -----------------------------------------------

# (colour, a pale version of it, a warm accent that shows on it)
COLOURS = {
    "Number": ("#174e42", "#e3eee6", "#eba27a"),
    "Algebra": ("#a54930", "#f8ebe1", "#f6cfae"),
    "Ratio": ("#8c611a", "#f7efdc", "#ffd59a"),
    "Geometry": ("#23566f", "#e4eef3", "#eba27a"),
    "Probability": ("#6a3b57", "#f3e8ee", "#eba27a"),
    "Statistics": ("#4f6330", "#ebf0df", "#f0b184"),
}
OTHER = COLOURS["Number"]
CREAM = "#fffef8"

# What the front page switch says, in the order it goes round.
LOOKS = {
    "chalk": "Front page: chalk",
    "card": "Front page: card",
    "light": "Front page: light",
    "off": "Front page: off",
}
LOOK = "chalk"           # until the teacher picks another
FEWEST = 4               # stages worth a front page

BIGGEST, SMALLEST = 116, 40      # points, for the title
UNDER = 54                       # points, for the line under it
TITLE_HEIGHT = 285               # points the title and that line may fill

HELPERS = """
#let front-title(words, under, colour, accent) = context {
  let set-in(size, body) = text(font: "Libertinus Serif", size: size,
    weight: "bold", hyphenate: false, fill: colour, body)
  let line = words.map(box).join(" ")
  let high = %d * 1pt - if under == none { 0pt } else { %d * 1.7pt }
  let size = %d * 1pt
  set par(leading: 0.32em)
  while size > %d * 1pt and (
    words.any(word => measure(set-in(size, word)).width > 511pt)
    or measure(block(width: 511pt, set-in(size, line))).height > high
  ) { size -= 2pt }
  block(width: 511pt, spacing: 0pt, set-in(size, line))
  if under != none {
    v(32pt, weak: false)
    text(font: "Libertinus Serif", weight: "bold", size: %d * 1pt, fill: accent, under)
  }
}
""" % (TITLE_HEIGHT, UNDER, BIGGEST, SMALLEST, UNDER)


# ---- Drawing -----------------------------------------------------------

def mix(one, two, share):
    """share of the way from one colour to the other."""
    a, b = ([int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (one, two))
    return "#" + "".join("%02x" % round(x + (y - x) * share)
                         for x, y in zip(a, b))


def drawing(key):
    """The library's own drawing, in a typeface that prints."""
    return covers.illustration(key).replace(
        "Georgia,Times New Roman,serif", "Libertinus Serif")


def chalk(key, colour, accent, svg=None):
    """The same drawing as chalk on a coloured board. svg is another cover."""
    inks = {
        covers.PINE: CREAM, covers.INK: CREAM,
        covers.CLAY: accent, covers.ORANGE: accent,
        covers.SAGE: mix(colour, CREAM, .55),
        covers.RULE: mix(colour, CREAM, .55),
        covers.MINT: mix(colour, CREAM, .2),
        covers.PEACH: mix(colour, accent, .3),
    }
    svg = svg or drawing(key)
    # The whites of a drawing are all "#fffdf" and one more figure.
    for last in "567":
        inks["#fffdf" + last] = mix(colour, CREAM, .1)
    # Two steps, so that a new colour is never taken for an old one.
    for place, ink in enumerate(inks):
        svg = svg.replace(ink, "ink%02d;" % place)
    for place, ink in enumerate(inks.values()):
        svg = svg.replace("ink%02d;" % place, ink)
    return svg


def picture(svg, width):
    return '#image(bytes(%s),format:"svg",width:%s)' % (
        json.dumps(svg, ensure_ascii=False), width)


# ---- The page ----------------------------------------------------------

def content(words):
    """Plain words as Typst content, whatever marks they hold."""
    return "[#%s]" % json.dumps(words, ensure_ascii=False)


def tier_labels(tier, back, ink):
    return "#h(5pt)".join(
        '#box(fill:rgb("%s"),inset:(x:9pt,y:6pt),radius:3pt)'
        '[#text(14pt,weight:"bold",fill:rgb("%s"))%s]' % (back, ink, content(name))
        for name in tier.split(" + "))


def facts(row, label):
    parts = []
    if row.get("stages"):
        parts = ["%d stages" % row["stages"], "%d questions" % row["questions"]]
    return "  ·  ".join(parts + [label])


def crossing(row, ink):
    """Where Foundation stops, on its own line above the facts."""
    if not row.get("crossing"):
        return ""
    return ('#place(bottom,dx:42pt,dy:-66pt,text(14pt,fill:rgb("%s"))%s)'
            % (ink, content(row["crossing"])))


def source(row, look=LOOK, label="Set A", under=None, colours=None):
    """colours is (the main one, a pale one, an accent), or the usual ones."""
    if look == "off":
        return ""
    if look not in LOOKS:
        raise ValueError("Unknown front page: %s" % look)
    colour, pale, accent = colours or COLOURS.get(row["area"], OTHER)
    light = look == "light"
    ground, title = (CREAM, colour) if light else (colour, CREAM)
    if light:
        art = ('#place(bottom,dy:-90pt,dx:42pt,block(width:511pt,radius:14pt,'
               'inset:18pt,fill:rgb("%s"))[%s])' % (pale, picture(drawing(row["key"]), "100%")))
    elif look == "card":
        art = ('#place(bottom,dy:-90pt,dx:42pt,block(width:511pt,radius:14pt,'
               'inset:18pt,fill:rgb("%s"))[%s])' % (CREAM, picture(drawing(row["key"]), "100%")))
    else:
        art = '#place(bottom,dy:-90pt,dx:22pt)[%s]' % picture(
            chalk(row["key"], colour, accent), "551pt")
    band = ('#place(rect(width:100%%,height:50pt,fill:rgb("%s")))' % colour
            if light else "")
    words = "".join(content(word) + "," for word in row["title"].split())
    return HELPERS + """
#page(paper:"a4",margin:0pt,fill:rgb("%s"),header:none,footer:none)[
#set text(font:"Libertinus Serif",fill:rgb("%s"))
%s
#place(dx:42pt,dy:%s,text(18pt,weight:"bold",tracking:1.5pt,fill:rgb("%s"))%s)
#place(dx:42pt,dy:84pt)[#front-title((%s),%s,rgb("%s"),rgb("%s"))]
%s
%s
#place(bottom,dx:42pt,dy:-38pt,box(width:511pt)[#text(17pt)%s #h(1fr) %s])
#counter(page).update(0)
]
""" % (
        ground, "#202e2b" if light else CREAM, band, "18pt" if light else "42pt",
        CREAM if light else pale, content(row["area"].upper()), words,
        content(under) if under else "none", title,
        "#a54930" if light and colour != "#a54930" else (colour if light else accent),
        art, crossing(row, colour if light else pale), content(facts(row, label)),
        tier_labels(row["tier"], *((colour, CREAM) if light else (CREAM, colour))))

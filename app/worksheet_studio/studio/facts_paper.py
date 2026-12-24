"""Facts cards on paper: one page of what to know, and one to recall it.

Role: present · Part of: worksheet_studio/facts · Pure

    source(card, title, tier)               the facts page
    source(card, title, tier, recall=True)  the same page with gaps
    book([(card, title, tier), ...])        every facts page in one document

The words and mathematics come from questionbank/facts. The drawings are
each ladder's own, so a card looks like the ladder it belongs to. The
design and how to add a card: questionbank/docs/FACTS_CARDS.txt.
"""

from importlib import import_module
import json
import re

from questionbank.facts import figures

from . import composite_scene, geometry_typst, paper


# ---- Settings (editable) -----------------------------------------------

HERO = (230, 176)            # the light box in the dark panel
HERO_ART = (222, 166)
# Facts in a row -> size of each picture
ART = {1: (200, 110), 2: (225, 110), 3: (160, 110), 4: (118, 96)}
MATHS = {1: 15, 2: 15, 3: 14, 4: 12}
PANEL_SIZE = 19              # mathematics shown large in the light box
PANEL_NARROW = (206, 150)
CUE_TINT = 'rgb("#f8ebe1")'
PLAIN_TINT = 'rgb("#eef4ec")'      # behind the mathematics of a fact
GLOW = 'rgb("#f3c9a8")'            # the words to know, on the dark panel
CIRCLE_SIZE = 104            # circle size compared with its labels

HELPERS = r"""
#let gap(body, ink: rust) = context {
  let d = measure(body)
  let w = calc.min(calc.max(30pt, d.width * 1.15), 118pt)
  box(width: w, height: 0.8em, stroke: (bottom: 0.8pt + ink))
}
#let slot(body, ink: rust) = box(width: 1.5em, height: 1em, baseline: 0.15em,
  radius: 1pt, stroke: 0.7pt + ink)
#let fit(w, h, body) = context {
  let d = measure(body)
  let s = calc.min(1, w / d.width, h / d.height)
  if s == 1 { body } else { scale(s * 100%, reflow: true, body) }
}
#let across(size, body) = layout(area => {
  let line = text(size, body)
  let d = measure(line)
  let s = calc.min(1, area.width / d.width)
  if s == 1 { line } else { scale(s * 100%, reflow: true, origin: left, line) }
})
#let boxes(size, tint, ..bodies) = layout(area => {
  let count = bodies.pos().len()
  let room = (area.width - 14pt * (count - 1)) / count - 18pt
  let lines = bodies.pos().map(body => {
    let line = text(size, fill: forest, body)
    line
  })
  let s = calc.min(1, room / calc.max(..lines.map(line => measure(line).width)))
  let lines = if s == 1 { lines } else {
    lines.map(line => scale(s * 100%, reflow: true, line))
  }
  let tall = calc.max(..lines.map(line => measure(line).height)) + 18pt
  grid(columns: (1fr,) * count, column-gutter: 14pt, ..lines.map(line =>
    block(width: 100%, height: tall, fill: tint, radius: 4pt,
      inset: (x: 9pt), align(left + horizon, line))))
})
"""


# A letter standing for a number, inside a sentence: x, 7x, b², angle a.
LETTER = re.compile(
    r"(?<![A-Za-z'’/])(\d*[bcdnpqxyz]²?|m(?!²)|a(?= =)|(?<=angle )a(?= )"
    r"|(?<=An )a(?= )|(?<=[(√])a)(?![A-Za-z'’³])")


# ---- Words and mathematics ---------------------------------------------

def pieces(value):
    """(text, is it to be recalled?) for each part around the {braces}."""
    if value.count("{") != value.count("}"):
        raise ValueError("Unmatched braces: " + value)
    return [(part, i % 2 == 1) for i, part in
            enumerate(re.split(r"\{(.*?)\}", value)) if part]


def gapped(value, recall, ink="rust"):
    """The inside of an equation, with each {part} left whole or a gap.

    A gap in an exponent is an empty box, since a line there looks like a
    minus sign.
    """
    out = []
    for part, hidden in pieces(value):
        if hidden and recall:
            exponent = "".join(out).endswith("^(")
            out.append("#%s(ink:%s)[$%s$] " % (
                "slot" if exponent else "gap", ink, part))
        else:
            out.append(" " + part + " " if hidden else part)
    return "".join(out)


def maths(value, recall, ink="rust"):
    return "$display(#$%s$)$" % gapped(value, recall, ink)


def words(value, recall, ink="rust", gap_ink="rust"):
    """Plain words, with each {part} coloured or made a gap."""
    out = []
    for part, hidden in pieces(value):
        part = part.replace("-axis", "\u2011axis")   # never split at a hyphen
        text = "".join("$%s$" % " ".join(re.findall(r"\d+|\S", piece)).replace(
            " ²", "^2") if i % 2 else paper.text(piece)
            for i, piece in enumerate(LETTER.split(part)) if piece)
        if hidden and recall:
            text = "#gap(ink:%s)[%s]" % (gap_ink, text)
        elif hidden:
            text = '#text(fill:%s,weight:"bold")[%s]' % (ink, text)
        out.append(text)
    return "".join(out)


def example(value, recall):
    """A worked line: $mathematics$ among words. A {gap} may be in either."""
    if recall and "{" not in value:
        return ""
    parts = re.split(r"(\$[^$]*\$)", value)
    return "".join(
        maths(part[1:-1], recall) if part.startswith("$")
        else words(part, recall) for part in parts if part)


# ---- Drawings ----------------------------------------------------------

def label(text):
    """A label on a named-point drawing: ? in rust, algebra in italics."""
    if text == "?":
        return '#text(weight:"bold",fill:rust)[?]'
    algebra = re.fullmatch(r"(\d*)([a-z])", text)
    if algebra:
        return "$%s$" % " ".join(part for part in algebra.groups() if part)
    if text == "180° − 2x":
        return "$180 degree - 2 x$"
    return paper.text(text)


def quadratics_label(text):
    from .quadratics_paper import typeset
    return label(text) if text == "?" else typeset(text)


# Drawn here with this module's labels, so letters match the mathematics.
SCENES = {"angles.parallel": "angles_scene",
          "angles.polygons": "angles_scene",
          "angles.foundations": "angles_scene",
          "pythagoras.full": "pythagoras_scene"}


def named_points(figure, width, height):
    circle = CIRCLE_SIZE if figure.get("circles") else None
    result = composite_scene.fitted(figure, width, height, circle)
    return geometry_typst.render_coordinate(
        result["scene"], result["width"], label)


def drawing(ladder, figure, width, height):
    """Typst for a public figure, printed by the ladder it came from."""
    from . import (expanding_print, fraction_print, ratio_print,
                   straight_lines_paper, worksheet_notation)
    kind = figure.get("kind")
    if kind == "composite_geometry":
        return named_points(figure, width, height)
    if kind == "missing_corner":       # only the square, without the grid
        from .quadratic_square_scene import missing_corner
        scene = missing_corner(figure)
        return geometry_typst.render_coordinate(
            scene, min(width, height * scene["width"] / scene["height"]),
            quadratics_label)
    if ladder in SCENES:
        scene = import_module("." + SCENES[ladder], __package__).build(figure)
        return geometry_typst.render_coordinate(
            scene, min(width, height * scene["width"] / scene["height"]),
            label)
    if ladder == "expanding.full":
        return expanding_print.render(figure, min(width, 190))
    if ladder == "fractions.full":
        return fraction_print.render(figure, width)
    if ladder == "ratio.full":
        return ratio_print.render(figure, width)
    if ladder == "straight_lines.full":
        return straight_lines_paper.render_figure(figure)
    if ladder in ("perimeter.linear", "trigonometry.right"):
        return geometry_typst.figure(figure, width=width)
    return worksheet_notation.stage_paper_for(ladder).drawing(
        figure, width, height)


def art(fact, size, recall):
    ladder, figure = figures.draw(fact.picture, recall)
    width, height = size
    return "#fit(%spt,%spt)[%s]" % (
        width, height, drawing(ladder, figure, width, height))


# ---- Page --------------------------------------------------------------

def pill(name):
    """Higher in rust, Foundation in pale green."""
    fill, ink = (("pale", "forest") if name.startswith("F")
                 else ("rust", "cream"))
    return ('#box(fill:%s,radius:2pt,inset:(x:5pt,y:2.5pt))'
            '[#text(8pt,fill:%s,weight:"bold",tracking:0.7pt)[%s]]'
            % (fill, ink, name.upper()))


def small_caps(value, ink):
    return ('#text(9pt,fill:%s,weight:"bold",tracking:0.6pt)[#%s]'
            % (ink, json.dumps(value.upper(), ensure_ascii=False)))


def page(title):
    """As wide as A4 and as tall as the card, so a small topic is short."""
    return ("#set page(width:595.28pt,height:auto,"
            "margin:(x:15mm,top:0mm,bottom:16mm),fill:cream,"
            "footer-descent:7mm,footer:text(8.5pt,fill:forest)"
            "[%s  ·  Facts card #h(1fr) QuestionBank])\n"
            "#set par(leading:5pt,spacing:0pt)\n" % title)


def hero(card, title, tier, recall):
    """The dark panel: the light box on the left, the main idea beside it."""
    idea = card.big
    if idea.picture:
        light = art(idea, HERO_ART, recall)
    else:
        light = ("#fit(%spt,%spt)[#set par(leading:10pt)"
                 "\n#text(%spt,fill:forest)[$ %s $]]") % (
            PANEL_NARROW + (PANEL_SIZE, gapped(idea.panel, recall)))
    dark = [small_caps("The big idea", "pale"), "#v(12pt)",
            '#text(17pt,fill:cream,weight:"bold")[%s]' % paper.text(idea.name),
            "#v(15pt)",
            "#across(17pt)[#text(fill:cream)[%s]]" % maths(
                idea.maths, recall, "cream"),
            "#v(15pt)",
            "#text(12pt,fill:cream)[%s]" % words(
                idea.say, recall, GLOW, "cream")]
    worked = example(idea.eg, recall)
    if worked:
        dark += ["#v(12pt)", '#text(11.5pt,fill:pale,top-edge:"bounds",'
                 'bottom-edge:"bounds")[%s]'
                 % worked.replace("fill:rust", "fill:" + GLOW)
                 .replace("ink:rust", "ink:cream")]
    heading = "Recall  /  fill the gaps from memory" if recall else (
        "Facts to know")
    return "\n".join([
        "#block(width:100%,outset:(x:15mm),fill:forest,"
        "inset:(top:12mm,bottom:16pt))[",
        small_caps(heading, "pale") + "#h(1fr)" + "#h(5pt)".join(
            pill(name) for name in tier.split(" + ")),
        "#v(11pt)",
        '#text(25pt,fill:cream,weight:"bold")[%s]' % title,
        "#v(12pt)",
        "#grid(columns:(%spt,1fr),column-gutter:20pt,align:horizon,"
        "[#block(fill:cream,radius:8pt,width:%spt,height:%spt)"
        "[#align(center+horizon)[%s]]]," % (HERO[0], HERO[0], HERO[1], light),
        "[%s])]" % "\n".join(dark)])


def name_line(fact, mixed):
    name = ('#text(12.5pt,fill:forest,weight:"bold")[%s]'
            % paper.text(fact.name))
    if fact.higher and mixed:
        name += "#h(5pt)" + pill("H")
    return name


def words_block(fact, recall):
    """The sentence, and the worked line under it."""
    parts = ["#text(10.5pt)[%s]" % words(fact.say, recall)]
    worked = example(fact.eg, recall)
    if worked:
        # Measured by its ink, so a fraction never touches the line above.
        parts += ["#v(8pt)", '#text(10.5pt,fill:forest,top-edge:"bounds",'
                  'bottom-edge:"bounds")[%s]' % worked]
    return "\n".join(parts)


def columns(cells, align="top"):
    return "#grid(columns:(%s),column-gutter:14pt,align:%s,%s)" % (
        ",".join(["1fr"] * len(cells)), align,
        ",".join("[%s]" % cell for cell in cells))


def cue(fact, recall):
    if not fact.cue:
        return ""
    return ("#block(fill:%s,radius:4pt,width:100%%,inset:(x:8pt,y:6pt))"
            '[#text(10pt)[#text(fill:rust,weight:"bold")[↓] #h(3pt) %s]]'
            % (CUE_TINT, words(fact.cue, recall)))


def group_row(group, mixed, recall):
    """Facts side by side, with their pictures, names and mathematics level."""
    facts = group.facts
    count = len(facts)
    if count == 1 and not facts[0].picture:
        return single_line(facts[0], mixed, recall)
    size = ART[count]
    rows = []
    if any(fact.cue for fact in facts):
        rows += [columns([cue(fact, recall) for fact in facts]), "#v(5pt)"]
    drawn = any(fact.picture for fact in facts)
    if drawn:
        rows += [columns([
            "#block(height:%spt,width:100%%)[#align(center+horizon)[%s]]"
            % (size[1], art(fact, size, recall)) if fact.picture else ""
            for fact in facts]), "#v(7pt)"]
    rows += [columns([name_line(fact, mixed) for fact in facts], "horizon"),
             "#v(9pt)"]
    lines = [maths(fact.maths, recall) for fact in facts]
    if drawn:
        rows += [columns(["#across(%spt)[#text(fill:forest)[%s]]"
                          % (MATHS[count], line) for line in lines],
                         "horizon"), "#v(9pt)"]
    else:
        rows += ["#boxes(%spt,%s,%s)" % (
            MATHS[count], PLAIN_TINT,
            ",".join("[%s]" % line for line in lines)), "#v(9pt)"]
    rows.append(columns([words_block(fact, recall) for fact in facts]))
    return "\n".join(rows)


def single_line(fact, mixed, recall):
    """One fact without a picture: words on the left, mathematics beside."""
    return ("#grid(columns:(1fr,1fr),column-gutter:14pt,align:horizon,"
            "[%s\n#v(9pt)\n%s],[#boxes(14pt,%s,[%s])])" % (
                name_line(fact, mixed), words_block(fact, recall),
                PLAIN_TINT, maths(fact.maths, recall)))


def body(card, title, tier, recall):
    """Everything on one card's page."""
    mixed = "+" in tier
    parts = [page(title), hero(card, title, tier, recall)]
    for i, group in enumerate(card.groups):
        parts.append("#v(15pt)" if i == 0 else "#v(15pt)\n"
                     "#line(length:100%,stroke:0.7pt+pale)\n#v(12pt)")
        parts += [small_caps(group.title, "rust"), "#v(11pt)",
                  group_row(group, mixed, recall)]
    return "\n".join(parts)


def source(card, title, tier, recall=False):
    return paper.STYLE + HELPERS + body(card, title, tier, recall)


def book(entries, recall=False):
    """entries are (card, title, tier). Every card starts a new page."""
    return paper.STYLE + HELPERS + "\n#pagebreak(weak:true)\n".join(
        body(card, title, tier, recall) for card, title, tier in entries)
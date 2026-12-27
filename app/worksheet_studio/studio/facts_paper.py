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

IDEA_BOX = (230, 164)        # the light box beside one idea
READING_BOX = (262, 202)     # the same for a diagram to read
BOX_EDGE = (8, 10)           # room round a drawing in either
NARROWER = {"chance_scale": 0.78}  # drawings whose labels reach past the edge
TILE = {2: (112, 104), 3: (146, 92), 4: (106, 84)}   # picture on a tile
TILE_WIDE = {2: 220, 3: 146, 4: 106}   # the same, for a picture on top
TILE_MATHS = {2: 15, 3: 16, 4: 13}
STEP_MATHS = 14
# Facts in a row -> size of each picture
ART = {1: (225, 112), 2: (225, 96), 3: (160, 94), 4: (118, 90)}
MATHS = {1: 15, 2: 15, 3: 14, 4: 12}
PANEL_SIZE = 19              # mathematics shown large in the light box
PANEL_NARROW = (206, 140)
CUE_TINT = 'rgb("#f8ebe1")'
PLAIN_TINT = 'rgb("#eef4ec")'      # behind the mathematics of a fact
WRONG_TINT = 'rgb("#faf0e9")'      # behind a mistake
WRONG_INK = 'rgb("#8d8a80")'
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
  let line = text(size, top-edge: "bounds", bottom-edge: "bounds", body)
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
#let tiles(count, tint, room, ..bodies) = layout(area => {
  let gutter = 10pt
  let wide = (area.width - gutter * (count - 1)) / count
  let cells = ()
  for some in bodies.pos().chunks(count) {
    let tall = calc.max(..some.map(body =>
      measure(block(width: wide - 2 * room, body)).height)) + 2 * room
    for body in some {
      cells.push(block(width: wide, height: tall, fill: tint, radius: 6pt,
        inset: room, align(left + top, body)))
    }
  }
  grid(columns: (wide,) * count, gutter: gutter, ..cells)
})
#let badge(number) = box(width: 17pt, height: 17pt, radius: 9pt,
  fill: forest, align(center + horizon, text(10pt, fill: cream,
    weight: "bold", number)))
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


def example(value, recall, always=False):
    """$Mathematics$ among words. A {gap} may be in either.

    A worked line with nothing to recall is left off the recall page. always
    keeps it: a sentence is needed there too.
    """
    if recall and "{" not in value and not always:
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
    width *= NARROWER.get(fact.picture, 1)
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
            "margin:(x:15mm,top:0mm,bottom:14mm),fill:cream,"
            "footer-descent:6mm,footer:text(8.5pt,fill:forest)"
            "[%s  ·  Facts card #h(1fr) QuestionBank])\n"
            "#set par(leading:5pt,spacing:0pt)\n" % title)


def hero(card, title, tier, recall):
    """The dark panel: the title, then an opening that suits the topic."""
    start = card.opening
    heading = "Recall  /  fill the gaps from memory" if recall else (
        "Facts to know")
    parts = [
        "#block(width:100%,outset:(x:15mm),fill:forest,"
        "inset:(top:10mm,bottom:14pt))[",
        small_caps(heading, "pale") + "#h(1fr)" + "#h(5pt)".join(
            pill(name) for name in tier.split(" + ")),
        "#v(11pt)",
        '#text(25pt,fill:cream,weight:"bold")[%s]' % title]
    if start.kind != "idea":
        parts += ["#v(17pt)", heading_line(start.label, "pale", recall)]
        if start.say:
            parts += ["#v(9pt)", "#text(12pt,fill:cream)[%s]" % on_dark(
                example(start.say, recall, always=True))]
    parts += ["#v(%spt)" % (14 if start.kind == "idea" else 11),
              OPENINGS[start.kind](start, "+" in tier, recall), "]"]
    return "\n".join(parts)


def heading_line(title, ink, recall=False):
    """Small capitals, unless there is algebra: x must not become X."""
    if "$" not in title:
        return small_caps(title, ink)
    return '#text(12pt,fill:%s,weight:"bold")[%s]' % (
        ink, example(title, recall, always=True))


def on_dark(source):
    """The same words, in inks that show on the dark panel."""
    return source.replace("fill:rust", "fill:" + GLOW).replace(
        "ink:rust", "ink:cream")


def beside(size, inside, words_beside, snug=False):
    """A light box on the left of the dark panel, with words beside it.

    snug makes the box only as tall as a wide drawing needs.
    """
    tall = "height:auto,inset:(y:18pt)" if snug else "height:%spt" % size[1]
    return ("#grid(columns:(%spt,1fr),column-gutter:20pt,align:horizon,"
            "[#block(fill:cream,radius:8pt,width:%spt,%s)"
            "[#align(center+horizon)[%s]]],[%s])" % (
                size[0], size[0], tall, inside, words_beside))


def within(size):
    return size[0] - BOX_EDGE[0], size[1] - BOX_EDGE[1]


def idea_opening(start, mixed, recall):
    idea = start.facts[0]
    if idea.picture:
        light = art(idea, within(IDEA_BOX), recall)
    else:
        light = ("#fit(%spt,%spt)[#set par(leading:10pt)"
                 "\n#text(%spt,fill:forest)[$ %s $]]") % (
            PANEL_NARROW + (PANEL_SIZE, gapped(idea.panel, recall)))
    dark = [small_caps(start.label, "pale"), "#v(12pt)",
            '#text(17pt,fill:cream,weight:"bold")[%s]' % paper.text(idea.name)]
    if idea.maths:
        dark += ["#v(15pt)", "#across(17pt)[#text(fill:cream)[%s]]" % maths(
            idea.maths, recall, "cream")]
    dark += ["#v(15pt)", "#text(12pt,fill:cream)[%s]" % on_dark(
        example(idea.say, recall, always=True))]
    worked = example(idea.eg, recall)
    if worked:
        dark += ["#v(12pt)", '#text(11.5pt,fill:pale,top-edge:"bounds",'
                 'bottom-edge:"bounds")[%s]' % on_dark(worked)]
    return beside(IDEA_BOX, light, "\n".join(dark))


def rules_opening(start, mixed, recall):
    """Each rule on its own light tile."""
    across = start.across
    pictured = any(fact.picture for fact in start.facts)
    tiles = []
    for fact in start.facts:
        said = [name_line(fact, mixed)]
        if fact.maths:
            said += ["#v(%spt)" % (8 if pictured else 11),
                     "#across(%spt)[#text(fill:forest)[%s]]" % (
                         TILE_MATHS[across], maths(fact.maths, recall))]
        said += ["#v(%spt)" % (8 if pictured else 11),
                 words_block(fact, recall)]
        said = "\n".join(said)
        if fact.picture:
            size = TILE[across]
            if start.tall:
                size = TILE_WIDE[across], start.tall
            drawn = ("#block(height:%spt,width:100%%)"
                     "[#align(center+horizon)[%s]]" % (
                         size[1], art(fact, size, recall)))
            said = ("#grid(columns:(%spt,1fr),column-gutter:9pt,"
                    "align:horizon,[%s],[%s])" % (size[0], drawn, said)
                    if across == 2 and not start.tall else drawn + "\n#v(7pt)\n" + said)
        tiles.append("[%s]" % said)
    return "#tiles(%d,cream,10pt,%s)" % (across, ",".join(tiles))


def method_opening(start, mixed, recall):
    """One example, worked down a light panel."""
    lines = step_lines(start.facts, recall)
    if start.picture:
        drawn = art(start, (150, 150), recall)
        lines = ("#grid(columns:(1fr,150pt),column-gutter:12pt,align:horizon,"
                 "[%s],[#align(center)[%s]])" % (lines, drawn))
    return ("#block(fill:cream,radius:8pt,width:100%%,inset:(x:13pt,y:12pt))"
            "[%s]" % lines)


def reading_opening(start, mixed, recall):
    """A diagram on the left, and what each part of it means."""
    said = []
    for fact in start.facts:
        lines = ['#text(13pt,fill:cream,weight:"bold")[%s]'
                 % paper.text(fact.name)]
        if fact.higher and mixed:
            lines[0] += "#h(5pt)" + pill("H")
        if fact.maths:
            lines += ["#v(7pt)", "#across(14pt)[#text(fill:cream)[%s]]"
                      % maths(fact.maths, recall, "cream")]
        lines += ["#v(7pt)", "#text(11pt,fill:cream)[%s]" % on_dark(
            example(fact.say, recall, always=True))]
        said.append("\n".join(lines))
    return beside(READING_BOX, art(start, within(READING_BOX), recall),
                  "\n#v(13pt)\n".join(said), snug=True)


def compare_opening(start, mixed, recall):
    return ("#block(fill:cream,radius:8pt,width:100%%,inset:(x:4pt,y:4pt))"
            "[%s]" % table_of(start.heads, start.facts, mixed, recall))


OPENINGS = {"idea": idea_opening, "rules": rules_opening,
            "method": method_opening, "reading": reading_opening,
            "compare": compare_opening}


# ---- Rows under the opening --------------------------------------------

def step_lines(facts, recall):
    """Numbered lines of working, with what was done beside each."""
    cells = []
    for i, fact in enumerate(facts, 1):
        cells += ['[#badge("%d")]' % i,
                  "[#across(%spt)[#text(fill:forest)[%s]]]" % (
                      STEP_MATHS, maths(fact.maths, recall)),
                  "[#text(10.5pt)[%s]]" % example(
                      fact.say, recall, always=True)]
    return ("#grid(columns:(17pt,1.15fr,1fr),column-gutter:11pt,"
            "row-gutter:11pt,align:horizon,%s)" % ",".join(cells))


def table_of(heads, rows, mixed, recall):
    """The first column names each row, unless it is all gaps."""
    named = not all(fact.cells[0].startswith("{") for fact in rows)
    cells = ['[#text(9.5pt,fill:rust,weight:"bold")[%s]]' % example(
        head, recall, always=True) for head in heads]
    if not any(heads):
        cells = []
    for fact in rows:
        for i, cell in enumerate(fact.cells):
            line = example(cell, recall, always=True)
            if i == 0 and named:
                line = '#text(11.5pt,fill:forest,weight:"bold")[%s]' % line
                if fact.higher and mixed:
                    line += "#h(4pt)" + pill("H")
            cells.append('[#text(10.5pt)[%s]]' % line)
    return ("#table(columns:(%s),align:left+horizon,inset:(x:8pt,y:7pt),"
            "stroke:(x,y)=>if y>0 {(top:0.6pt+pale)},%s)" % (
                ",".join(["auto" if named else "1fr"]
                         + ["1fr"] * (len(heads) - 1)),
                ",".join(cells)))


def mistake_row(facts, mixed, recall):
    """A wrong line crossed off, with the right one under it."""
    tiles = []
    for fact in facts:
        lines = [name_line(fact, mixed), "#v(9pt)",
                 "#grid(columns:(12pt,1fr),column-gutter:5pt,"
                 "row-gutter:10pt,align:horizon,"
                 '[#text(13pt,fill:rust,weight:"bold")[$times$]],'
                 "[#across(12.5pt)[#text(fill:%s)[%s]]],"
                 "[#text(12pt,fill:forest)[$checkmark$]],"
                 "[#across(12.5pt)[#text(fill:forest)[%s]]])" % (
                     WRONG_INK, maths(fact.wrong, recall),
                     maths(fact.maths, recall))]
        if fact.say:
            lines += ["#v(9pt)", words_block(fact, recall)]
        tiles.append("[%s]" % "\n".join(lines))
    return "#tiles(%d,%s,9pt,%s)" % (len(facts), WRONG_TINT, ",".join(tiles))


def name_line(fact, mixed):
    name = ('#text(12.5pt,fill:forest,weight:"bold")[%s]'
            % paper.text(fact.name))
    if fact.higher and mixed:
        name += "#h(5pt)" + pill("H")
    return name


def words_block(fact, recall):
    """The sentence, and the worked line under it."""
    parts = ["#text(10.5pt)[%s]" % example(
        fact.say, recall, always=True)]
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
    if group.kind == "table":
        return table_of(group.heads, facts, mixed, recall)
    if group.kind == "steps":
        return step_lines(facts, recall)
    if group.kind == "mistakes":
        return mistake_row(facts, mixed, recall)
    count = len(facts)
    if count == 1:
        return (pictured_line if facts[0].picture else single_line)(
            facts[0], mixed, recall)
    size = ART[count]
    rows = []
    if any(fact.cue for fact in facts):
        rows += [columns([cue(fact, recall) for fact in facts]), "#v(5pt)"]
    drawn = any(fact.picture for fact in facts)
    if drawn:
        rows += [columns([art(fact, size, recall) if fact.picture else ""
                          for fact in facts], "center+horizon"), "#v(9pt)"]
    rows += [columns([name_line(fact, mixed) for fact in facts], "horizon"),
             "#v(9pt)"]
    lines = [maths(fact.maths, recall) for fact in facts]
    if drawn:
        if any(fact.maths for fact in facts):
            rows += [columns([
                "#across(%spt)[#text(fill:forest)[%s]]" % (MATHS[count], line)
                if fact.maths else "" for fact, line in zip(facts, lines)],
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


def pictured_line(fact, mixed, recall):
    """One fact with its picture on the left and the words beside it."""
    said = [name_line(fact, mixed)]
    if fact.maths:
        said += ["#v(10pt)", "#across(15pt)[#text(fill:forest)[%s]]"
                 % maths(fact.maths, recall)]
    said += ["#v(10pt)", words_block(fact, recall)]
    return ("#grid(columns:(%spt,1fr),column-gutter:18pt,align:horizon,"
            "[#align(center)[%s]],[%s])" % (
                ART[1][0], art(fact, ART[1], recall), "\n".join(said)))


def body(card, title, tier, recall):
    """Everything on one card's page."""
    mixed = "+" in tier
    parts = [page(title), hero(card, title, tier, recall)]
    for i, group in enumerate(card.groups):
        parts.append("#v(14pt)" if i == 0 else "#v(12pt)\n"
                     "#line(length:100%,stroke:0.7pt+pale)\n#v(11pt)")
        parts += [heading_line(group.title, "rust", recall),
                  "#v(%spt)" % (4 if group.kind == "table" else 10),
                  group_row(group, mixed, recall)]
        if group.kind == "table":
            parts.append("#v(-7pt)")
    return "\n".join(parts)


def source(card, title, tier, recall=False):
    return paper.STYLE + HELPERS + body(card, title, tier, recall)


def book(entries, recall=False, by_hand=False):
    """entries are (card, title, tier). Every card starts a new page.

    by_hand is for writing out as ink: dark words on plain paper.
    """
    made = paper.STYLE + HELPERS + "\n#pagebreak(weak:true)\n".join(
        body(card, title, tier, recall) for card, title, tier in entries)
    return for_ink(made) if by_hand else made


def for_ink(source):
    """The same cards with no dark panel, since a pen cannot write in white.

    Boxes keep only their edges, so nothing is shaded behind words.
    """
    label = 'fill:cream,weight:"bold",tracking'     # inside a Higher label
    source = source.replace(label, "<<pill>>")
    for old, new in (
            ("fill:forest,inset:(top:10mm", "inset:(top:10mm"),
            ("fill: tint, radius", "stroke: 0.8pt + tint.darken(28%), radius"),
            (",cream,10pt,", ",%s,10pt," % PLAIN_TINT),
            ("fill:" + GLOW, "fill:rust"), ("ink:cream", "ink:rust")):
        source = source.replace(old, new)
    source = re.sub(r"(#text\([^()]*?)fill:(?:cream|pale)", r"\1fill:forest", source)
    return source.replace("<<pill>>", label)
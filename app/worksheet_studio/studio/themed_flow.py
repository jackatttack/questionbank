"""Practice pages that fill the paper, in a theme.

Role: present · Part of: worksheet_studio/theme · Pure

    LAYOUT                       the Typst that packs stages onto pages
    lesson(dress, sheet, 8, 10)  the call for these stages

Teaching cards break a ladder into short runs, so a run rarely fills its last
page. The layout here measures every question, packs whole stages while they
fit, and then shares what is left of each page among its questions as space to
write in. Only Typst knows how big a question is, so the sums are in Typst.

A question gives four things: its words, its drawing, its lines and any space
to draw in. Words and drawings come from the ladder's own paper module. In a
row, drawings start level and so do the lines under them.
"""
import json
from math import cos, dist, radians, sin
import re

from questionbank import ladders, progression, scaffolding

from . import (
    circle_paper, fraction_paper, fraction_print, linear_paper, paper,
    stage_paper, teaching_margin, worksheet_notation)

# ---- Settings (editable) ---------------------------------------------

EQUATION = 21                # a short equation, in handwriting
PLAIN = 19                   # the same, in a ladder with longer ones
INSIDE = 18                  # one among the words of a question
ONE_STEP = 25                # one move to make, so it can be larger
LONGEST = 34                 # characters that still count as short
WORDS = 11.5
ASKS = 12.5                  # the words of a question, on its tile
TITLE = 21                   # a stage, in handwriting on its board
CIRCLE = (236, 200)          # the most room for a circle
ANGLE_LETTER = 1.3           # how much larger its angles are written
CLEAR = 4                    # and how far they stay from a line
TREE = 118                   # points to draw a tree in, before any spare

# Where a student draws a tree of their own. It has more room, two to a page.
TREES = {("probability.trees", stage): room for stage, room in
         ((9, TREE), (11, TREE), (12, 215), (13, TREE))}

# An equation on a line of its own, inside a question.
ALONE = re.compile(r"#text\(1[56]pt\)\[(\$[^$]*\$)\]")

LAYOUT = r"""
#let body-width = 510pt
// zones puts an unseen link over each question, for a screen to find.
#let page-room = 841.89pt - top-margin - bottom-margin
#let label = 42pt
#let gap = 20pt
#let between = 15pt
#let smallest = 0.82      // the least a drawing may be of its own size

// Space for writing: whole lines, never closer than the theme allows.
#let lines-for(n) = calc.max(2, calc.round(n * 13 / (writing / 1pt))) * writing

#let wide(c) = (body-width - (c - 1) * gap) / c

// One line of maths, made smaller only if it would leave its tile.
#let fits(body) = block(above:9pt,below:10pt,width:100%,layout(size => {
  let now = measure(body).width
  if now <= size.width {body} else {
    scale(x:size.width / now * 100%,y:size.width / now * 100%,reflow:true,body)}
}))
// A flat colour behind something, as tall as that thing or as it is told.
// The layer is measured so that ink can put it in the paper.
#let over(kind, w, inset, body, h:auto) = {
  let high = if h == auto {measure(block(width:w,inset:inset,body)).height} else {h}
  block(width:w,height:high,{
    place(top+left,flat(w,high,kind,6pt))
    block(width:w,height:high,inset:inset,body)})
}
// A question on its tile. One with no words of its own is only a number.
#let words(q, c, h:auto) = if q.words == [] {
  block(width:wide(c),height:h,badge(q.n))
} else {
  over("pale",wide(c),(x:9pt,y:6pt),h:h,grid(columns:(label - 2pt,1fr),
    rows:if h == auto {auto} else {1fr},
    align:if q.short {left+horizon} else {left+top},badge(q.n),
    block(width:100%,inset:(top:if q.short {0pt} else {2pt}),{
      set par(leading:0.7em); q.words})))
}
#let tall(body, w) = if body == none {0pt} else {measure(block(width:w,body)).height}

// How a row of questions lines up, and the least room that it needs. fit makes
// its drawings a little smaller, so that a stage can keep to one page.
#let row-of(stage, cells, c, fit:1) = {
  let head = calc.max(..cells.map(q => measure(words(q,c)).height))
  let art = fit * calc.max(..cells.map(q => tall(q.figure,wide(c))))
  let room = calc.max(..cells.map(q => lines-for(q.lines) + q.draw))
  (cells:cells, c:c, head:head, art:art, fit:fit,
   high: head + (if art > 0pt {art + 8pt} else {0pt}) + 7pt + room)
}

// Three lines, say, however much room there is, spaced out to suit it.
#let few(n, room) = block(width:100%,height:room,for i in range(n) {
  place(top+left,dy:(i + 1) * calc.min(room / n, 1.7 * writing),hair)})

#let show-row(r, extra) = grid(columns:(wide(r.c),)*r.c,column-gutter:gap,
  ..r.cells.map(q => {
    let least = lines-for(q.lines)
    if zones {place(link("qb:" + str(q.n), box(width:wide(r.c),height:r.high + extra)))}
    block(height:r.head,words(q,r.c,h:r.head))
    if r.art > 0pt { v(8pt); block(height:r.art,width:100%,
      if q.figure != none {align(center+horizon,if r.fit == 1 {q.figure} else {
        scale(x:r.fit * 100%,y:r.fit * 100%,reflow:true,block(width:wide(r.c),q.figure))})}) }
    v(7pt)
    let room = r.high + extra - r.head - 7pt - (if r.art > 0pt {r.art + 8pt} else {0pt})
    let inside = pad(left:if r.c == 1 {label} else {0pt},
      if q.draw > 0pt { dotted(room - least - 6pt); v(6pt); ruled(least) }
      else if q.few > 0 { few(q.few,room) }
      else { ruled(room) })
    inside
  }))

#let heading(s, again) = {
  let side = text(9.5pt,fill:cream,if again [continued] else {s.grades})
  let room = body-width - 28pt - measure(side).width - 14pt
  let now = measure(s.title).width
  let title = if now <= room {s.title} else {
    scale(x:room / now * 100%,y:room / now * 100%,reflow:true,s.title)}
  over("main",body-width,(x:14pt,y:0pt),h:33pt,
    grid(columns:(1fr,auto),rows:1fr,align:(left+horizon,right+horizon),title,side))
  v(10pt)
}
#let guidance(s) = if s.said != none {block(width:100%,s.said); v(11pt)}
#let ask(s) = if s.once != none {block(text(13pt,fill:forest,weight:"bold",s.once)); v(11pt)}
#let opening(s, quiet) = {
  if s.note != none {s.note}
  heading(s,false); if not quiet {guidance(s)}
  if s.top != none {s.top; v(13pt)}
  ask(s)}
#let reopening(s) = {heading(s,true); if s.again != none {s.again; v(13pt)}; ask(s)}

#let columns-for(s) = {
  let room = wide(2) - label
  if s.across {return 1}
  if s.cells.any(q => q.short and measure(q.words).width > room - 16pt) {1} else {2}
}
#let cut(s, c, fit:1) = {
  let rows = ()
  let start = 0
  for size in (if s.apart > 0 {(s.apart, s.cells.len() - s.apart)} else {(s.cells.len(),)}) {
    rows += s.cells.slice(start, start + size).chunks(c).enumerate().map(((i, group)) =>
      row-of(s, group, c, fit:fit) + (fresh: start > 0 and i == 0))
    start += size
  }
  rows
}

#let pack(stages) = {
  let pages = ((),)
  let used = 0pt
  let before = none
  for (i, s) in stages.enumerate() {
    let rows = cut(s, columns-for(s))
    let quiet = before != none and before == s.key
    let head = tall(opening(s,quiet),body-width)
    let total = head + rows.map(r => r.high).sum() + between * (rows.len() - 1)
    let art = rows.map(r => r.art).sum()
    let over = total - page-room
    if over > 0pt and s.apart == 0 and over + 2pt <= (1 - smallest) * art {
      rows = cut(s, columns-for(s), fit:1 - (over + 2pt) / art)
      total = page-room - 1pt
    }
    if pages.last().len() > 0 {
      let left = page-room - used - 26pt
      let first = head + rows.first().high
      if s.note != none or first > left or (total > left and left < 0.5 * page-room) {
        pages.push(()); used = 0pt; before = none; quiet = false
        head = tall(opening(s,false),body-width)
      } else { used += 26pt }
    }
    before = s.key
    pages.last().push((kind:"open",stage:i,quiet:quiet,gap:used > 0pt))
    used += head
    for (j, r) in rows.enumerate() {
      let lead = if j == 0 {0pt} else {between}
      if j > 0 and (r.fresh or used + lead + r.high > page-room + 1pt) {
        pages.push(((kind:"again",stage:i),)); used = tall(reopening(s),body-width); lead = 0pt
        before = none
      }
      used += lead + r.high
      pages.last().push((kind:"row",stage:i,row:r,lead:lead))
    }
  }
  pages
}

#let used-by(page, stages) = page.map(p => {
  if p.kind == "row" {p.lead + p.row.high}
  else if p.kind == "again" {tall(reopening(stages.at(p.stage)),body-width)}
  else {tall(opening(stages.at(p.stage),p.quiet),body-width) + if p.gap {26pt} else {0pt}}
}).sum()

// A stage on its own with room to spare has one question to a line.
#let settle(page, stages) = {
  let rows = page.filter(p => p.kind == "row")
  let cells = rows.map(p => p.row.cells).flatten()
  let alone = page.map(p => p.stage).dedup().len() == 1
  if alone and cells.all(q => q.figure == none and q.draw == 0pt) and rows.any(p => p.row.c > 1) {
    let i = page.first().stage
    let one = page.filter(p => p.kind != "row") + cells.enumerate().map(((j, q)) =>
      (kind:"row",stage:i,row:row-of(stages.at(i),(q,),1),lead:if j == 0 {0pt} else {between}))
    if used-by(one, stages) + 12pt * cells.len() <= page-room {return one}
  }
  page
}

#let span(numbers) = {
  let (a, b) = (calc.min(..numbers), calc.max(..numbers))
  if a == b {str(a)} else {str(a) + "–" + str(b)}
}

#let lesson(topic, set-name, ..given) = context {
  let stages = given.pos()
  let pages = pack(stages).map(page => settle(page, stages))
  for (n, page) in pages.enumerate() {
    if n > 0 {pagebreak()}
    let here = page.map(p => p.stage).dedup().map(i => stages.at(i))
    let asked = page.filter(p => p.kind == "row").map(p => p.row.cells).flatten().map(q => q.n)
    let marks = here.map(s => s.mark)
    let grades = here.map(s => s.range).flatten()
    furniture(topic,
      (if marks.len() > 1 {marks.first() + "–" + marks.last()} else {marks.first()},
       here.map(s => s.tier).filter(t => t != "").dedup().join(" + "),
       set-name).filter(t => t != none).join("  ·  "),
      ((if grades.len() > 0 {"Approximate grades " + span(grades)}),
       "Q" + span(asked)).filter(t => t != none).join("   ·   "))
    let rows = page.filter(p => p.kind == "row")
    let spare = page-room - used-by(page, stages) - 9pt
    // Shared equally, but never so much that a line of work looks lost.
    let most = if rows.any(p => p.row.cells.any(q => q.draw > 0pt)) {260pt}
      else if rows.any(p => p.row.art > 0pt) {5 * writing} else {6 * writing}
    let extra = calc.max(0pt, calc.min(spare / rows.len(), most))
    for p in page {
      let s = stages.at(p.stage)
      if p.kind == "open" {if p.gap {v(26pt)}; opening(s,p.quiet)}
      else if p.kind == "again" {reopening(s)}
      else {if p.lead > 0pt {v(p.lead)}
        show-row(p.row,extra)}
    }
  }
}
"""


# ---- One question ----------------------------------------------------

def content(source):
    return "[%s]" % source if source else "none"


def cell(number, words, figure="", lines=3, draw=0, short=False, few=0):
    """few is how many lines to write on, when more would only be clutter."""
    return ("(n:%d,words:%s,figure:%s,lines:%d,draw:%dpt,few:%d,short:%s)" % (
        number, content(words) if words else "[]", content(figure), lines, draw, few,
        str(short or not words).lower()))


def upright(maths):
    """An equation by itself, with any fraction at its full height."""
    return "#{show math.equation:math.display;[%s]}" % maths


def linear_cell(dress, stage, q, original, number, cue):
    if "prompt" not in q:
        lines = original["layout"]["working_lines"]
        if len(q["display"]) <= LONGEST:
            return cell(number, dress.equation(
                upright(linear_paper.notation(q["display"])),
                ONE_STEP if cue == scaffolding.ONE_MOVE else EQUATION), lines=lines, short=True,
                few=3 if cue == scaffolding.ONE_MOVE else 0)
        return cell(number, linear_paper.maths(q["display"], 16), lines=lines)
    words = "#text(%gpt)[%s]" % (ASKS, ALONE.sub(lambda found: inside(dress, found[1]),
                      linear_paper.student(q)))
    return cell(number, words,
                lines=max(4, original["layout"]["working_lines"]))


STACKED = re.compile(r"\(((?:[^()]|\([^()]*\))+)\)/(?:\(([^()]+)\)|(\d+))")


def fraction_words(dress, line):
    """The ladder's words, with real minus signs and every fraction stacked."""
    line = worksheet_notation.true_minus(line).replace(" - ", " − ")
    parts, start = [], 0
    for found in STACKED.finditer(line):
        parts.append(fraction_paper.prose(line[start:found.start()]))
        parts.append('$display(frac("%s","%s"))$' % (
            found[1], found[2] or found[3]))
        start = found.end()
    return dress.large("".join(parts) + fraction_paper.prose(line[start:]))


def fraction_cell(dress, stage, q, original, number, cue):
    # visible_figure always preserves an essential drawing.
    mode = "teaching" if cue == scaffolding.DIAGRAM else "independent"
    drawing = fraction_paper.visible_figure(q, mode)
    words = "#v(7pt)".join("#text(%dpt)[%s]" % (
        12 if re.search("[a-z]{3}", line) else 16, fraction_words(dress, line))
        for i, line in enumerate(q["prompt"]))
    return cell(number, words, "" if not drawing
                else fraction_print.render(drawing, 176), 5)


def surd_line(dress, line, cue):
    """Carry the card's pen into short questions. Only the first has a cue."""
    match = ALONE.fullmatch(line)
    if not match:
        return line
    maths = match[1]
    if cue:
        # Tint only what is already printed. No worked steps or extra hints.
        if cue == scaffolding.ROOTS:
            maths = '#{show math.root: set text(fill:rgb("%s")); [%s]}' % (
                dress.role("green"), maths)
        elif cue in (scaffolding.PRODUCT, scaffolding.SIGNS):
            operator = "times" if cue == scaffolding.PRODUCT else "[+-]"
            maths = re.sub(r" (?P<op>%s) " % operator,
                           lambda m: ' #text(fill:rgb("%s"))[$%s$] ' %
                           (dress.role("orange"), m["op"]), maths)
    equation = dress.equation(maths, EQUATION)
    # Match the margin around each handwritten PDF expression in ink.
    if dress.ink:
        from .hand_maths import AIR
        return "#box(inset:%gpt)[%s]" % (AIR, equation)
    return equation


def inside(dress, maths):
    """An equation among the words of a question."""
    return "#fits[%s]" % dress.equation(upright(maths), INSIDE)


def by_hand(dress, line, plain=False):
    """The maths of a line that is only maths, in the card's pen, or None.
    line is as its ladder prints it at 16 points. plain is the whole of a
    question, which has a line to itself if it is long."""
    match = ALONE.fullmatch(line)
    if not match:
        return None
    return dress.equation(upright(match[1]), PLAIN) if plain else inside(
        dress, match[1])


def kit_cell(kit, surds=False):
    """For a ladder with a paper of its own: its worksheet notation, which
    reads the same words and draws the same pictures."""
    def make(dress, stage, q, original, number, cue):
        plain = "prompt" not in q
        lines = [q["display"]] if plain else list(map(str, q["prompt"]))
        if (surds and lines and "√" in lines[0]
                and len(lines[0]) <= LONGEST and not q.get("figure")
                and lines[0] == original.get("expression")):
            words = surd_line(dress, kit.line(lines[0], 16), cue)
            # Keep the claim and the request to explain a mistake below the sum.
            for extra in lines[1:]:
                words += "#v(5pt)" + kit.line(extra, WORDS + 1)
            working = (original.get("layout") or {}).get("working_lines", 4)
            return cell(number, words, lines=max(3, working), short=len(lines) == 1)
        words = "#v(6pt)".join(
            by_hand(dress, kit.line(line, 16), plain)
            or kit.line(line, 16 if plain else ASKS) for line in lines)
        # Fractions at their full height, as a hand writes them.
        words = "#{show math.equation: math.display;[%s]}" % words
        drawn = (kit.roomy or kit.figure)(q) if q.get("figure") and (
            kit.roomy or kit.figure) else None
        lines_for = (original.get("layout") or {}).get("working_lines", 4)
        return cell(number, words, "#align(center)[%s]" % drawn[0] if drawn
                    else "", max(3, lines_for),
                    short=plain and len(lines[0]) <= LONGEST)
    return make


class Pages:
    """What a StagePaper ladder gives, taken from its own renderer."""

    def __init__(self, dress, sheet):
        self.dress, self.sheet = dress, sheet
        self.renderer = worksheet_notation.stage_paper_for(sheet["ladder"])

    def drawing(self, fig, cue, beside):
        if cue == scaffolding.CIRCLE and fig.get("circles"):
            return circle(self.dress, fig, CIRCLE)
        return self.renderer.drawing(
            fig, *self.renderer.size_for_cell(fig, False, beside))

    def stage(self, group, original, stage, first, cues):
        r, rows = self.renderer, group["questions"]
        shared = stage_paper.shared_figure(rows)
        above = stage_paper.above_figure(rows)
        top = [r.drawing(above, *r.above_size)] if above else []
        if shared:                       # one drawing for the whole stage
            top.append(r.drawing(shared, *(
                r.shared_figure_size(shared) if r.shared_figure_size
                else r.shared_size)))
        again = ""
        apart = 1 if stage in r.predict_first else 0
        if apart and above:
            again = top[0]
        before = r.second_page.get(stage)
        if before and above and len(rows) > before:
            apart = before
            again = r.drawing(stage_paper.facts_only(above), *r.above_size)
        opening = r.opening(rows, stage)
        if opening:
            words, places = opening
            if len(places) < len(rows):
                words = "%s %s" % (stage_paper.numbered(
                    [first + i for i in places]), words)
            top.append(r.prose(words, WORDS))
        prompts = []
        for i, q in enumerate(rows):
            lines = q["prompt"][1:] if opening and i in opening[1] else q["prompt"]
            prompts.append(r.shorter(lines, stage) if len(rows) > 1 else lines)
        same = len(rows) > 1 and len({tuple(p) for p in prompts}) == 1
        trees = TREES.get((self.sheet["ladder"], stage), 0)
        cells = []
        for i, (q, lines) in enumerate(zip(rows, prompts)):
            fig = q.get("figure")
            own = fig and not (fig.get("shared") or fig.get("above"))
            cells.append(cell(
                first + i,
                "" if same else self.prompt(lines, cues[i]),
                self.drawing(fig, cues[i], bool(shared)) if own else "",
                5 if trees else r.work_lines(original["questions"][i]),
                trees))
        return dict(
            cells=cells, top="#v(12pt)".join(top), again=again, apart=apart,
            once="#v(4pt)".join(r.prose(line, 13) for line in prompts[0])
            if same else "",
            across=trees > TREE,
            said=r.instruction(self.sheet, group, stage), prose=r.prose)

    def prompt(self, lines, cue):
        if cue == scaffolding.MATCH:
            from . import simultaneous_paper as pair
            rows = [pair.aligned(line) for line in lines]
            column = pair.matching_column(rows)
            if column:
                size = WORDS + 1 + pair.EXTRA
                colour = self.dress.role("orange")
                return "#v(5pt)".join(self.dress.large(
                    pair.equation_row(row, size, column, colour)) for row in rows)
        return "#v(5pt)".join(self.words(line) for line in lines)

    def words(self, line):
        return by_hand(self.dress, self.renderer.prose(line, 16)) or (
            self.dress.large(self.renderer.prose(line, ASKS)))


# ---- Circles ---------------------------------------------------------

def circle_roles(figure):
    """{vertex: role}. An angle at the centre is orange and one on the rim is
    green, whether it is given or asked for, so colour never points at the
    answer."""
    centres = {row[0] for row in figure["circles"]}
    return {row["vertices"][1]: "orange" if row["vertices"][1] in centres
            else "green" for row in figure.get("angles", ())}


def larger(node):
    """An angle's label, written larger. In a narrow angle it moves away from
    the corner until it is clear of both lines. If there is no room to do
    that, it is only as large as fits."""
    place, small = node["placement"], node["size"]
    if place["kind"] != "sector" or abs(place["sweep"]) >= 180:
        return dict(node, size=small * ANGLE_LETTER)
    now = dist(place["origin"], node["position"])
    half = sin(radians(abs(place["sweep"]) / 2))
    for grown in (ANGLE_LETTER, 1.2, 1.1, 1):
        high = small * grown
        across = high * sum(.36 if letter == "°" else .58
                            for letter in node["text"]) / 2
        needed = max(
            across * abs(sin(radians(edge))) + .36 * high * abs(cos(radians(edge)))
            for edge in (place["start"], place["start"] + place["sweep"]))
        away = max(now, (needed + CLEAR) / half)
        if away <= max(now, place["limit"] - (grown - 1) * small):
            break
    else:
        away = now
    return dict(node, size=high, position=[
        a + away * b for a, b in zip(place["origin"], place["direction"])])


def circle(dress, figure, size):
    """The ladder's own drawing. Lines take the colour of the angle that they
    make, and the angles are written larger."""
    roles = circle_roles(figure)
    figure = dict(figure, angles=[
        {k: v for k, v in row.items() if k != "tone"}
        for row in figure.get("angles", ())])
    fitted = circle_paper.fit(figure, *size)
    marked = {"angle_" + "".join(row["vertices"]): roles[row["vertices"][1]]
              for row in figure["angles"]}
    scene = dict(fitted["scene"], nodes=[
        larger(node) if node["kind"] == "label"
        and node["id"].startswith("angle_") else node
        for node in fitted["scene"]["nodes"]])

    def paint(node):
        """Part of an angle has its colour. Its sector stays clear, so that
        ink is not shaded behind the number."""
        name = node["id"]
        angle, _, part = name.rpartition("_")
        if angle in marked:
            return dress.role("paper" if part == "fill" else marked[angle])
        if name.startswith("edge_") and name[5] in roles:
            return dress.role(roles[name[5]])
        return dress.role("sky" if name.startswith("arc_") else "ink")
    return "#align(center)[%s]" % circle_paper.render_coordinate(
        scene, fitted["width"], circle_paper.label, paint)


# ---- A run of stages -------------------------------------------------

CELLS = {"linear.full": linear_cell}


def cells_for(sheet):
    key = ladders.parent(sheet["ladder"])
    if key == "fractions.full":
        return fraction_cell
    if key in CELLS:
        return CELLS[key]
    try:
        worksheet_notation.stage_paper_for(key)
    except ValueError:
        return kit_cell(worksheet_notation.notation(key), surds=key == "surds.full")
    return None                          # Pages has its StagePaper


def said_by(sheet, stage):
    """The instruction above a stage that paper.py prints."""
    says = paper.EDITIONS[sheet["ladder"], sheet["version"]].get("practice", {})
    if not isinstance(says, dict) or not says:   # only where its pages start
        plan = ladders.LADDERS[sheet["ladder"]]
        return plan.instruction(stage) if hasattr(plan, "instruction") else ""
    earlier = [start for start in says if start < stage]
    return says[max(earlier)] if earlier else ""


def stages_of(dress, sheet, first, last):
    """[(stage number, title, estimate, note, its parts)]"""
    return [row for row, cues in stages_with_cues(dress, sheet, first, last)]


def stages_with_cues(dress, sheet, first, last):
    """Yield the rendered row and the same cues for the single-question view."""
    make = cells_for(sheet)
    if make is None:
        pages = Pages(dress, sheet)
    visible = ladders.student(sheet)
    estimates = teaching_margin.estimates(sheet)
    notes = stage_paper.crossings(sheet)
    number = 1
    for stage, group in enumerate(visible["sections"], 1):
        rows, start = group["questions"], number
        number += len(rows)
        if not first <= stage <= last:
            continue
        original = sheet["sections"][stage - 1]
        cues = scaffolding.for_stage(visible, stage, rows)
        if make:
            found = dict(cells=[make(dress, stage, q, full, start + i, cues[i])
                                for i, (q, full) in enumerate(
                                    zip(rows, original["questions"]))],
                         said=said_by(sheet, stage))
        else:
            found = pages.stage(group, original, stage, start, cues)
        row = stage, group["title"], estimates[stage - 1], notes.get(stage, ""), found
        yield row, cues


def lesson(dress, sheet, first, last):
    stages = [one_stage(*row[:4], **row[4], dress=dress)
              for row in stages_of(dress, sheet, first, last)]
    return "%s\n#lesson(%s,%s,%s)" % (
        dress.start(), json.dumps(dress.topic, ensure_ascii=False),
        json.dumps("Set " + dress.label, ensure_ascii=False), ",\n".join(stages))


def one_stage(stage, title, estimate, note, cells, said="", prose=None, top="",
              again="", apart=0, once="", across=False, dress=None):
    grades, tier = estimate or ("", "")
    span = [int(part) for part in grades.lstrip("G").split("–")] if grades else []
    said_as = (prose(said, WORDS) if prose else "#text(%spt)[%s]" % (
        WORDS, stage_paper.art.text(said))) if said else ""
    return (
        '(mark:"%02d",title:%s,tier:"%s",range:(%s),grades:%s,note:%s,key:%s,'
        "said:%s,top:%s,again:%s,once:%s,across:%s,apart:%d,cells:(%s,))" % (
            stage, content(dress.chalked("%d   %s" % (stage, title), TITLE)
                           if dress else stage_paper.art.text(title)),
            tier.capitalize() if tier else "",
            "".join("%d," % n for n in span),
            content(stage_paper.art.text(grades.replace("G", "Grades ")))
            if grades else "[]",
            content(note), json.dumps(said, ensure_ascii=False) if said else "none",
            content(said_as), content(top), content(again), content(once),
            str(across).lower(), apart, ",".join(cells)))

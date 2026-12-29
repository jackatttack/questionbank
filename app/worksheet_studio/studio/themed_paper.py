"""Practice pages and worked answers in a theme, as Typst.

Role: present · Part of: worksheet_studio/theme · Pure

    dress = Dress(colours, topic, label, ink=False)
    dress.practice(sheet, 8, 10)     the questions of these stages
    dress.answers(sheet, 9)          one stage's worked answers

themed_flow.py lays the questions out. Answers are laid out here, from
the working that the sheet already holds.

ink=True is for GoodNotes. Everything that is not maths or words, such as the
strip, the lines to write on and the labels behind the question numbers, is
drawn there in a MARKS colour. themed_lesson takes those shapes out and puts
them in the paper, so that a lasso misses them.

Short equations are handwriting in print too. equation() leaves a place for
each, and hand_maths.py writes them all at once when the PDF is made. For ink
they stay typeset, because goodink is about to write the whole page anyway.
"""
from math import dist, hypot
import re

from questionbank import equation_moves, ladders

from . import factorising_paper, linear_paper, paper, stage_paper
from . import teaching_margin, themed_flow, trees_paper
from .theme import PAPER
from .themed_flow import circle

# ---- Settings (editable) -----------------------------------------------

SIDE, TOP, BOTTOM = 42.6, 56, 42     # points round a page
CIRCLE_ANSWER = (180, 150)
TREE_ANSWER = (212, 150)
WHOLE = 90       # points. A sentence does not break maths narrower than this

# In an ink page, what a shape of this colour stands for.
MARKS = {"ff00f1": "ruled", "ff00f2": "dotted", "ff00f3": "badge",
         "ff00f4": "hair", "ff00f5": "main", "ff00f6": "pale",
         "ff00f7": "quiet"}

HEX = re.compile(r"#([0-9a-fA-F]{6})\b")
INLINE = re.compile(r"\$frac\((\w+), ?(\w+)\)\$")
text = stage_paper.art.text


FURNITURE = r"""
#let side = %(side)gpt
#let top-margin = %(top)gpt
#let bottom-margin = %(bottom)gpt
#let writing = %(gap)gpt
%(shapes)s
#let badge(n) = box(width:31pt,height:18pt,{
  place(flat(31pt,18pt,"badge",3pt))
  align(center+horizon,text(11pt,fill:cream,weight:"bold")[Q#n])})
#let work(n) = ruled(if n == 2 {36pt} else {n * 13pt})

// Everything on a page that is not a question, placed on a whole sheet.
#let sheet(topic, about, foot, name:none) = box(width:595.28pt,height:841.89pt,{
  place(flat(595.28pt,%(rule)gpt,"main",0pt))
  place(dx:side,dy:25pt,text(10pt,fill:forest)[*%(area)s*#h(8pt)/#h(8pt)#topic])
  place(top+right,dx:-side,dy:25pt,text(10pt,fill:forest,about))
  place(dx:side,dy:806pt,box(width:510pt,hair))
  place(dx:side,dy:814pt,box(width:510pt,grid(columns:(1fr,auto,1fr),
    align:(left,center,right),..([#if name == none {topic} else {name}  ·  %(set)s],foot,
    context counter(page).display("1 / 1",both:true)).map(t => text(9pt,fill:forest,t)))))
})
#let furniture(topic, about, foot) = place(dx:-side,dy:-top-margin,sheet(topic,about,foot))
"""

PRINTED = r"""
#let tones = (badge:forest,main:forest,pale:rgb("%(pale)s"),
  quiet:rgb("%(quiet)s"))
#let flat(w, h, kind, r) = rect(width:w,height:h,radius:r,fill:tones.at(kind))
#let hair = line(length:100%%,stroke:0.8pt+rgb("%(quiet)s"))
#let ruled(high) = block(width:100%%,height:high,layout(size => {
  let count = calc.max(1,int(calc.round(size.height / writing)))
  for i in range(count) {place(top+left,dy:(i + 1) * size.height / count,hair)}
}))
#let dotted(high) = block(width:100%%,height:high,fill:tiling(size:(14pt,14pt),
  relative:"self",place(dx:6pt,dy:6pt,circle(radius:0.8pt,fill:rgb("%(quiet)s")))))
"""

INKED = r"""
#let tones = (badge:rgb("#ff00f3"),main:rgb("#ff00f5"),pale:rgb("#ff00f6"),
  quiet:rgb("#ff00f7"))
#let flat(w, h, kind, r) = rect(width:w,height:h,fill:tones.at(kind))
#let hair = rect(width:100%,height:1pt,fill:rgb("#ff00f4"))
#let ruled(high) = block(width:100%,height:high,fill:rgb("#ff00f1"))
#let dotted(high) = block(width:100%,height:high,fill:rgb("#ff00f2"))
"""


# A short x = 5 in a sentence goes to the next line whole.
KEEP = ('#show math.equation.where(block:false): it => context {'
        'let below = measure(box(it)).height - measure(box({'
        'set text(bottom-edge:"baseline");it})).height\n'
        'if measure(it).width < %gpt {box(it,baseline:below)} else {it}}\n' % WHOLE)


def once(source):
    """A file of many parts says KEEP once. Each time more would measure all
    of the maths again inside the last, and soon never finish."""
    before, keep, after = source.partition(KEEP)
    return before + keep + after.replace(KEEP, "")


class Style(str):
    """The Typst that pages start with, and the look that goes with it."""
    look = None


class Dress:

    def __init__(self, colours, topic, label, ink=False, zones=False):
        self.colours, self.topic, self.label = colours, topic, label
        self.ink = ink
        self.zones = zones           # an unseen link over each question
        self.equations = []          # (Typst, size) of each to be handwritten
        self.titles = []             # the same, to be written on a board
        self.style = Style(self.repaint(paper.STYLE) + self.furniture()
                           + self.fonts())
        self.style.look = self

    # Colours

    def role(self, name):
        return "#" + self.colours.role(name, PAPER)

    def repaint(self, source):
        """The theme's colour for each one that a drawing names. This works on
        the finished source, so no drawing module is ever changed."""
        return HEX.sub(lambda found: "#" + self.colours.tone(
            found.group(1), PAPER), source)

    # The page

    def furniture(self):
        theme = self.colours.theme
        shapes = INKED if self.ink else PRINTED % dict(
            quiet=self.role("quiet"), pale=self.colours.pale)
        return FURNITURE % dict(
            side=SIDE, top=TOP, bottom=BOTTOM, gap=theme.writing_gap,
            shapes=shapes, rule=theme.header.rule, area=self.colours.area.upper(),
            set=self.label if " " in self.label else "Set " + self.label)

    def fonts(self):
        return (KEEP + '#show math.equation: set text(top-edge:"bounds",'
                'bottom-edge:"bounds")\n' + (
                # The hand's letters are as wide as this print's, so a line
                # of ink that has fractions in it keeps even spaces.
                "" if self.ink else
                '#set text(font:("%s","Libertinus Serif"))\n'
                % self.colours.theme.print_font))

    def start(self):
        return (self.style + '\n#set page(paper:"a4",margin:(x:side,top:'
                "top-margin,bottom:bottom-margin),fill:cream,header:none,"
                "footer:none,background:none)\n#let zones = %s\n"
                % str(self.zones).lower() + themed_flow.LAYOUT)

    def page(self, right=""):
        """For pages that Typst breaks by itself. Each says the same."""
        return (self.style + '\n#set page(paper:"a4",margin:(x:side,top:'
                "top-margin,bottom:bottom-margin),fill:cream,header:none,"
                "footer:none,background:context sheet([%s],[%s],[%s]))\n" % (
                    text(self.topic), text(right or "Set " + self.label),
                    text("Approximate grade guidance")))

    def title(self, words, size=20, mark="", rule=True):
        return ('#block(width:100%%,sticky:true)[#text(%dpt,fill:forest,'
                'weight:"bold")[%s%s]%s]' % (
                    size, "#text(weight:\"medium\")[%s]#h(9pt)" % mark
                    if mark else "", text(words), "#v(7pt)#hair" * rule))

    # What a ladder's own layout asks for (paper.py and stage_paper.py)

    def page_style(self, cards, title):
        return self.page()

    def heading(self, seed, key, grades, title):
        return self.title(title) + "#v(12pt)"

    def opening(self, title, subtitle, crossed=None):
        """crossed is two notes for a page where one part of the ladder ends
        and the next begins."""
        line = stage_paper.banner(*crossed) if crossed else ""
        return "%s%s#v(9pt)%s#v(14pt)" % (line, self.title(self.topic), subtitle)

    # Maths

    def equation(self, maths, size):
        if self.ink:
            return "#text(%gpt)[%s]" % (size, maths)
        if (maths, size) not in self.equations:
            self.equations.append((maths, size))
        return "#hands.at(%d)" % self.equations.index((maths, size))

    def chalked(self, words, size):
        """A title in handwriting, in the colour of paper, for a board."""
        if self.ink:
            return "#text(%gpt,fill:cream)[%s]" % (size, text(words))
        # All of each letter, so that no tail is cut off.
        title = ('#text(font:"%s",top-edge:"ascender",'
                 'bottom-edge:"descender")[%s]') % (
            self.colours.theme.print_font, text(words)), size
        if title not in self.titles:
            self.titles.append(title)
        return "#titles.at(%d)" % self.titles.index(title)

    @staticmethod
    def large(source):
        """Chances inside a sentence, large enough to read in ink."""
        return INLINE.sub(r"$display(frac(\1, \2))$", source)

    # Stages

    def practice(self, sheet, first, last=None):
        last = last or first
        return self.repaint(themed_flow.lesson(self, sheet, first, last))

    def number(self, n):
        return "#badge(%d)" % n

    def own_answers(self, sheet, number):
        """The maker of a stage's answers when they have a page to themselves."""
        stages, make = ANSWERS.get(ladders.parent(sheet["ladder"]), ((), None))
        return make if number in stages else None

    def answers(self, sheet, number, last=None):
        """Worked answers to a stage, or to several that share their pages."""
        last = last or number
        make = self.own_answers(sheet, number)
        _, tier = teaching_margin.estimates(sheet)[number - 1] or ("", "")
        right = "  ·  ".join(filter(None, (
            "%02d" % number if number == last else "%02d–%02d" % (number, last),
            tier.capitalize() if tier else "",
            "Worked answers", "Set " + self.label)))
        parts = []
        for stage in range(number, last + 1):
            group = sheet["sections"][stage - 1]
            first = 1 + sum(len(part["questions"])
                            for part in sheet["sections"][:stage - 1])
            parts.append(self.title(group["title"], mark="%02d" % stage,
                                    rule=make is None)
                         + (make or plain_answers)(
                             self, group["questions"], first, sheet, stage))
        return self.repaint("%s#let zones = false\n%s\n%s" % (
            self.page(right), themed_flow.LAYOUT, "#v(24pt)".join(parts)))


def coloured(colour, content):
    return '#text(fill:rgb("%s"))[%s]' % (colour, content)


def rows(cells, gap=14):
    """One under another."""
    return "#v(%dpt)" % gap + ("#v(%dpt)" % gap).join(cells)


# ---- Equations ---------------------------------------------------------

MOVED = re.compile(r"(.*) ([+-] \d+x?)$")


def moved(line, dress):
    """The line where a term has just crossed, with that term in orange, or a
    number that has just gone underneath in green."""
    under = re.fullmatch(r"x = (-?\d+)/(\d+)", line)
    if under:
        top, bottom = under.groups()
        return "$x = frac(%s, #text(fill:rgb(\"%s\"))[$%s$])$" % (
            top, dress.role("green"), bottom)
    crossed = MOVED.match(line)
    if crossed and " = " in crossed[1]:
        return linear_paper.notation(crossed[1]) + coloured(
            dress.role("orange"), linear_paper.notation(crossed[2]).replace(
                "$+", '$"" +').replace("$-", '$"" -'))
    return linear_paper.notation(line) if line else ""


def substitute(q):
    """The check: the left side worked out with the answer in it."""
    found = re.fullmatch(r"x = (-?\d+)", q["result"])
    sides = q["expression"].split(" = ")
    if not found or len(sides) != 2 or not re.fullmatch(
            r"[0-9x+\- ]+", sides[0]):
        return ""
    value = found.group(1) if not found.group(1).startswith("-") else (
        "(%s)" % found.group(1))
    left = re.sub(r"(\d+)x", r"\1 times %s" % value, sides[0])
    left = re.sub(r"\bx\b", value, left)
    return "$%s = %s$" % (left, sides[1])


def equation_working(dress, q, claimed=True):
    """Each move, the line it makes, and that line tidied. claimed leaves in
    what a student said."""
    lines = []
    if q.get("prompt"):
        # What was claimed and why it is wrong, then the solving.
        for words in ([q["prompt"][0]] if claimed else []) + [q["solution"][1]]:
            lines.append("grid.cell(colspan:3)[%s]"
                         % linear_paper.sentence(words))
    before = q["expression"]
    for step in q["working"]:
        for words, line, tidy in equation_moves.step(
                before, step["action"], step["display"]):
            last = tidy == q["result"]
            shown = linear_paper.maths(tidy, 14)
            lines += ["[%s]" % text(words),
                      "[#text(14pt)[%s]]" % moved(line, dress),
                      "[%s]" % (coloured(dress.role("sky"), "#strong[%s]"
                                         % shown) if last else shown)]
        before = step["display"]
    proof = substitute(q)
    if proof:
        lines += ["[%s]" % text("Check"), "grid.cell(colspan:2)[%s]" % proof]
    return ("#grid(columns:(39%%,33%%,1fr),row-gutter:14pt,align:horizon,%s)"
            % ",\n".join(lines))


def equations_answers(dress, questions, first, sheet, number):
    return rows([
        "#block(width:100%%,breakable:false,stroke:(top:0.7pt+pale),"
        "inset:(top:11pt))[#grid(columns:(label,1fr),[%s],[%s#v(9pt)%s])]"
        % (dress.number(n), linear_paper.maths(q["expression"], 17),
           equation_working(dress, q))
        for n, q in enumerate(questions, first)], 17)


# ---- Angles in a circle ------------------------------------------------

def shared_arc(figure):
    """The arc that both angles stand on, for the ladder's own drawing: from
    one end to the other, on the far side of the circumference's angle."""
    points, (centre, _) = figure["points"], figure["circles"][0]
    a, _, b = next(row["vertices"] for row in figure["angles"]
                   if row["vertices"][1] == centre)
    x, y = points[centre]
    towards = [points[a][i] + points[b][i] - 2 * points[centre][i]
               for i in (0, 1)]
    far = dist((x, y), points[a]) / hypot(*towards)
    middle = [x + towards[0] * far, y + towards[1] * far]
    return dict(figure, points=dict(points, S=middle), arcs=[
        {"ends": [a, b], "through": "S", "centre": centre, "role": "highlight"}])


def solved(figure, found):
    """The drawing with what was found written in, and the arc that shows why.
    Only an answer has these."""
    return shared_arc(dict(figure, angles=[
        dict(row, label=found) if found and row.get("accent") else row
        for row in figure["angles"]]))


HALVED = re.compile(r"(?:2 × )?(\d+(?:\.\d+)?°)(?: (÷ 2))? = (\d+(?:\.\d+)?°)")


def circle_working(dress, q):
    """(lines of working, the size of the angle found)"""
    lines, found = [], None
    for step in q["steps"]:
        sum_ = HALVED.search(step)
        if not sum_:
            lines.append(stage_paper.art.prose(step, 11.5))
            continue
        given, by, found = sum_[1], sum_[2] or "× 2", sum_[3]
        # Halving goes from the centre to the rim, and doubling comes back.
        roles = ("orange", "green") if by.startswith("÷") else (
            "green", "orange")
        lines.append('#text(17pt,weight:"bold")[%s#h(7pt)%s =#h(7pt)%s]' % (
            coloured(dress.role(roles[0]), text(given)), text(by),
            coloured(dress.role(roles[1]), text(found))))
    lines.append('#text(13pt,fill:forest,weight:"bold")[%s]'
                 % stage_paper.art.prose(q["result"], 13))
    return lines, found


def circles_answers(dress, questions, first, sheet, number):
    cells = []
    for n, q in enumerate(questions, first):
        lines, found = circle_working(dress, q)
        cells.append(
            "#block(width:100%%,breakable:false,stroke:(top:0.7pt+pale),"
            "inset:(top:9pt))[#grid(columns:(label,%dpt,1fr),gutter:9pt,"
            "[%s],[%s],align(horizon)[%s])]" % (
                CIRCLE_ANSWER[0], dress.number(n),
                circle(dress, solved(q["figure"], found), CIRCLE_ANSWER),
                "#v(10pt)".join(lines)))
    return rows(cells, 6)


# ---- Trees -------------------------------------------------------------

ROUTE = re.compile(r"([A-Z]{2}) = ")


def tree_working(dress, q, size=None):
    """(the finished tree, lines of working), one colour to a route."""
    figure = q["explanation_figure"]
    tones = {route: dress.role(role) for route, role in
             zip(figure["routes"], ("green", "orange", "sky"))}
    lines = []
    for step in stage_paper.teaching_steps(q):
        route = ROUTE.match(step)
        line = trees_paper.prose(step, 11)
        lines.append(coloured(tones[route[1]], line)
                     if route and route[1] in tones else line)
    lines.append(coloured(dress.role("sky"), "#strong[%s]"
                          % trees_paper.prose(q["result"], 17)))
    return trees_paper.drawing(
        figure, *(size or TREE_ANSWER), tones), lines


def trees_answers(dress, questions, first, sheet, number):
    cells = []
    for n, q in enumerate(questions, first):
        tree, lines = tree_working(dress, q)
        cells.append(
            "#block(width:100%%,breakable:false,stroke:(top:0.7pt+pale),"
            "inset:(top:9pt))[#grid(columns:(label,1fr),[%s],[%s])#v(8pt)"
            "#grid(columns:(%dpt,1fr),gutter:18pt,[%s],align(horizon)[%s])]" % (
                dress.number(n), " ".join(trees_paper.prose(line, 11)
                                          for line in q["prompt"]),
                TREE_ANSWER[0], tree,
                "#v(4pt)".join(lines)))
    return rows(cells, 10)


# ---- Any other ladder --------------------------------------------------

def explained(q):
    """The steps that a question stores, whichever way it stores them."""
    found = [step["value"] if isinstance(step, dict) else step[1]
             for step in q.get("teaching_steps", ())] or q.get("steps") or [
        step["display"] for step in q.get("working", ())
        if step.get("display")] or q.get("solution", ())
    lines = [line for each in found for line in
             (each if isinstance(each, (list, tuple)) else [each])]
    return [line for line in lines if line != q["result"]]


def plain_working(dress, q, sheet, asked=True):
    """The steps, picture and answer that its ladder prints. asked puts the
    question first."""
    ladder = ladders.parent(sheet["ladder"])
    renderer = None
    if ladder == "linear.full":
        words = lambda line, size: linear_paper.sentence(line)
    elif ladder == "fractions.full":
        words = lambda line, size: "#text(%gpt)[%s]" % (
            size, themed_flow.fraction_words(dress, line))
    else:
        try:
            renderer = themed_flow.worksheet_notation.stage_paper_for(ladder)
            words = renderer.prose
        except ValueError:               # a ladder with a paper of its own
            words = themed_flow.worksheet_notation.notation(ladder).line
    parts = [words(line, 11.5) for line in
             q.get("prompt") or [q.get("display") or q["expression"]]
             ] if asked else []
    if ladder == "linear.full":
        return parts + [linear_paper.answer(q)]
    if ladder == "factorising.full" and any(
            not isinstance(step, dict) for step in q.get("teaching_steps", ())):
        return parts + [factorising_paper.answer(q)]
    parts += [words(line, 11.5) for line in (
        renderer.steps(q) if renderer else explained(q))]
    if renderer and q.get("explanation_figure"):
        parts.append(renderer.drawing(q["explanation_figure"],
                                      *renderer.key_size))
    return parts + [coloured(dress.role("sky"), "#strong[%s]"
                             % words(q["result"], 14))]


def plain_answers(dress, questions, first, sheet, number):
    """Two columns, odd and even, that each run on without waiting for the
    other. A short answer leaves no hole beside a long one."""
    cells = [
        "#block(width:100%%,breakable:false)[#grid(columns:(label,1fr),[%s],[%s])]"
        % (dress.number(n), "#stack(spacing:11pt,%s)" % ",".join(
            "[%s]" % part for part in plain_working(dress, q, sheet)))
        for n, q in enumerate(questions, first)]
    return "#v(14pt)#grid(columns:(1fr,1fr),column-gutter:20pt,[%s],[%s])" % tuple(
        "#v(18pt)".join(cells[start::2]) for start in (0, 1))


# ---- Which answers have a layout of their own --------------------------

ANSWERS = {
    "linear.full": (range(1, 6), equations_answers),
    "circle.theorems": (range(8, 11), circles_answers),
    "probability.trees": (range(11, 14), trees_answers),
}

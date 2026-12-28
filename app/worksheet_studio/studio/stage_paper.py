"""Shared flowing worksheet composition for illustrated teaching ladders.

Role: present · Part of: worksheet_studio/rendering · Pure

StagePaper receives the teaching plan, title, drawing function and
presentation settings. It owns question cells, answer cells, stage
headings, shared figures, working space and page flow.

Topic modules retain their specialised drawings and teaching settings.
All dimensions are in Typst points.
"""

from questionbank import equation_moves, ladders, progression

from . import expanding_print as art
from . import paper_style
from . import teaching_margin


# ---- Common composition ----------------------------------------------

def shared_figure(rows):
    """Return the stage's shared illustration, if present."""
    for q in rows:
        fig = q.get("figure")
        if fig and fig.get("shared"):
            return fig
    return None


def above_figure(rows):
    """Return the figure printed across the page above a stage, if any.

    A question on its own may need less than the page does, such as no blank
    chart. The page prints the fullest one, whichever question has it.
    """
    figures = [q["figure"] for q in rows
               if q.get("figure") and q["figure"].get("above")]
    return max(figures, key=how_full, default=None)


def how_full(figure):
    parts = figure.get("parts", ())
    return len(parts) + sum(len(p.get("pies", ())) for p in parts)


def without(prompt, phrases):
    """A prompt's lines without some words. A line left empty goes."""
    lines = []
    for value in prompt:
        for phrase in phrases:
            value = value.replace(phrase, "")
        value = " ".join(value.split())
        if value:
            lines.append(value)
    return lines


def facts_only(figure):
    """The words and tables of a figure, without a graph or a chart."""
    return dict(figure, parts=[part for part in figure["parts"]
                               if part["study"] in ("given", "table")])


def numbered(numbers):
    """The questions a paragraph is for: Questions 81 and 82."""
    if len(numbers) == numbers[-1] - numbers[0] + 1 and len(numbers) > 2:
        return "Questions %d to %d." % (numbers[0], numbers[-1])
    return "Questions %s and %d." % (
        ", ".join(map(str, numbers[:-1])), numbers[-1])


def grid_of(cells, columns, gap):
    return ("#grid(columns:%d,column-gutter:16pt,row-gutter:%dpt,\n%s)"
            % (columns, gap, ",\n".join(cells)))


def plain_steps(question):
    """Steps represented as a sequence of visible strings."""
    return question.get("steps", ())


def teaching_steps(question):
    """Steps represented as structured mathematical teaching records."""
    return (step["value"] for step in question.get("teaching_steps", ()))


def moved_steps(question):
    """The same steps, with a term moving over instead of "from both sides".
    Only what is printed changes. The question keeps its stored working."""
    return map(equation_moves.reworded, teaching_steps(question))


def banner(left, right):
    """A clear line between one part of the ladder and the next."""
    return ('#text(9pt,fill:rust,weight:"bold")[%s #h(1fr) %s]\n'
            "#v(7pt)#line(length:100%%,stroke:1pt+rust)\n#v(14pt)"
            % (art.text(left), art.text(right)))


def crossings(sheet):
    """Lines printed before a stage: where Higher and the optional
    challenge begin. Keys are stage numbers."""
    found = {}
    boundary = progression.transition(sheet)
    if boundary:
        found[boundary["foundation_stages"] + 1] = banner(
            "FOUNDATION COMPLETE   /   Q%d"
            % boundary["foundation_questions"], "HIGHER")
    challenge = progression.challenge(sheet)
    if challenge:
        found[challenge["index"] + 1] = banner(
            "MAIN TEACHING COMPLETE   /   Q%d" % challenge["questions"],
            "OPTIONAL CHALLENGE")
    return found


# ---- Shared stage renderer -------------------------------------------

class StagePaper:
    """Composition settings for one illustrated teaching ladder.

    Size pairs are (maximum width, maximum height).
    Optional size functions select dimensions for specialist figures.
    A default_lines value of None honours question layout hints.
    predict_first names stages whose first question asks for a prediction.
    It prints on its own page, before the questions that give the answer away.
    own_page starts every stage of a practice set on a new page.
    once is {stage: phrases} for words that the stage's line has already said.
    They are left out of its questions when the stage prints together. The
    questions keep them, so homework and a question on its own still make
    sense.
    common lists stages where several questions open with the same paragraph.
    A page prints that paragraph once, above them.
    second_page is {stage: how many questions}. The rest of the stage goes on
    a new page, under the facts from above the stage without their graph.
    """

    def __init__(self, plan, title, drawing, work_lines, *,
                 shared_size, cell_size, card_size, key_size,
                 narrow_width=None, default_lines=None,
                 measure_size=None, figure_size=None,
                 shared_figure_size=None, steps=plain_steps, prose=art.prose,
                 key_figure_space=(5, 0), key_row_gap=12, shared_columns=2,
                 above_size=(510, 260), predict_first=(),
                 own_page=False, once=None, common=(),
                 second_page=None):
        self.plan = plan
        self.title = title
        self.drawing = drawing
        self.line_counts = work_lines
        self.shared_size = shared_size
        self.cell_size = cell_size
        self.card_size = card_size
        self.key_size = key_size
        self.narrow_width = narrow_width
        self.default_lines = default_lines
        self.measure_size = measure_size
        self.figure_size = figure_size
        self.shared_figure_size = shared_figure_size
        self.steps = steps
        self.prose = prose
        self.key_figure_space = key_figure_space  # points above, below
        self.key_row_gap = key_row_gap
        self.shared_columns = shared_columns
        self.above_size = above_size
        self.predict_first = predict_first
        self.own_page = own_page
        self.once = once or {}
        self.common = common
        self.second_page = second_page or {}

    def work_lines(self, original):
        code = original["form"].rsplit(".", 1)[-1]
        default = self.default_lines
        if default is None:
            default = original.get("layout", {}).get("working_lines", 3)
        return self.line_counts.get(
            original["form"], self.line_counts.get(code, default))

    def size_for_cell(self, fig, cards, narrow):
        if self.figure_size:
            return self.figure_size(fig, cards)
        if cards:
            return self.card_size
        if fig.get("measure") and self.measure_size:
            return self.measure_size
        if narrow and self.narrow_width is not None:
            return self.narrow_width, self.cell_size[1]
        return self.cell_size

    def shorter(self, prompt, stage):
        """The prompt without the words in once."""
        return without(prompt, self.once.get(stage, ()))

    def opening(self, rows, stage):
        """(paragraph, [places]) for the words that a page says once, or
        None. One question alone keeps its own words."""
        if stage not in self.common:
            return None
        openings = [q["prompt"][0] if len(q.get("prompt", ())) > 1 else None
                    for q in rows]
        for words in openings:
            if words and openings.count(words) > 1:
                return words, [i for i, own in enumerate(openings)
                               if own == words]
        return None

    def figure_of(self, q, cards):
        """The drawing for a cell. A panel may have a shorter one for cards."""
        fig = q.get("figure")
        return fig.get("card", fig) if fig and cards else fig

    def practice_cell(self, q, original, number, cards, narrow=False):
        parts = [
            "[#block(width:100%,breakable:false)[",
            '#text(11pt,fill:rust,weight:"bold")[Q%d]' % number,
            "#v(5pt)",
        ]
        for i, value in enumerate(q["prompt"]):
            if i:
                parts.append("#v(4pt)")
            parts.append(self.prose(value, 11.5))

        fig = self.figure_of(q, cards)
        if fig and (cards or not (fig.get("shared") or fig.get("above"))):
            size = self.size_for_cell(fig, cards, narrow)
            parts.extend(["#v(7pt)", self.drawing(fig, *size)])

        if not cards:
            parts.extend(["#v(6pt)", "#work(%d)" % self.work_lines(original)])
        parts.append("]]")
        return "\n".join(parts)

    def key_cell(self, q, number):
        parts = [
            "[#block(width:100%,breakable:false)[",
            '#text(10pt,fill:rust,weight:"bold")[Q%d]' % number,
            "#v(4pt)",
            "#text(fill:forest)[%s]" % self.prose(q["result"], 11.5),
        ]
        worked = q.get("explanation_figure")
        if worked:
            above, below = self.key_figure_space
            parts.extend(["#v(%dpt)" % above,
                          self.drawing(worked, *self.key_size)])
            if below:
                parts.append("#v(%dpt)" % below)
        for value in self.steps(q):
            parts.extend(["#v(2.5pt)", self.prose(value, 9.5)])
        parts.append("]]")
        return "\n".join(parts)

    def instruction(self, sheet, group, stage):
        """What a stage tells the student.

        A sheet saved from an earlier version asks that version, if the plan
        still has it in EARLIER. Otherwise it finds its stage by title, as
        the plan may have fewer stages now. One that has gone has no line.
        """
        earlier = getattr(self.plan, "EARLIER", {}).get(sheet.get("version"))
        if earlier is not None:
            return earlier.instruction(stage)
        titles = [row[0] for row in getattr(self.plan, "STAGES", ())]
        if not titles or sheet.get("version") == getattr(
                self.plan, "VERSION", sheet.get("version")):
            return self.plan.instruction(stage)
        if group["title"] in titles:
            return self.plan.instruction(titles.index(group["title"]) + 1)
        return ""

    def stage_heading(self, group, stage, estimate, key, cards, said):
        if cards:
            return [
                '#text(12pt,fill:forest,weight:"bold")[%s]' % art.text(group["title"]),
                "#v(6pt)",
                "#text(10pt)[%s]" % art.text(said),
                "#v(12pt)",
            ]

        head = [
            teaching_margin.marker(stage, estimate)
            + '#text(15pt,fill:forest,weight:"bold")[%s]' % art.text(group["title"]),
            "#v(6pt)",
            "#line(length:100%,stroke:0.6pt+pale)",
            "#v(8pt)",
        ]
        if said and not key:
            head.extend([self.prose(said, 11), "#v(12pt)"])
        return head

    def banners(self, sheet):
        return crossings(sheet)

    def shared_body(self, cells, figure):
        size = (self.shared_figure_size(figure)
                if self.shared_figure_size else self.shared_size)
        return ("#grid(columns:(1fr, auto),column-gutter:18pt,align:top,\n"
                "[%s],\n[%s])"
                % (grid_of(cells, self.shared_columns, 14),
                   self.drawing(figure, *size)))

    def source(self, sheet, style, key=False, cards=False, grades=True,
               stages=None):
        if sheet["ladder"] != self.plan.KEY:
            raise ValueError("Expected " + self.title)
        if key and cards:
            raise ValueError("Choose answers or preview cards")

        visible = sheet if key else ladders.student(sheet)
        groups = visible["sections"]
        first, last = stages or (1, len(groups))
        if not 1 <= first <= last <= len(groups):
            raise ValueError("Stage range outside the ladder")

        estimates = (teaching_margin.estimates(sheet)
                     if grades and not cards and not key else None)

        marks = self.banners(sheet) if not cards and not key else {}

        look = getattr(style, "look", paper_style)
        parts = [style, look.page_style(cards, self.title)]
        if not cards:
            parts.append(look.heading(
                sheet["seed"], key, grades, self.title))

        for stage in range(first, last + 1):
            group = groups[stage - 1]
            rows = group["questions"]
            originals = sheet["sections"][stage - 1]["questions"]
            if stage in marks:
                if stage != first:
                    parts.append("#pagebreak()")
                parts.append(marks[stage])
            elif stage != first:
                fresh = cards or self.own_page and not key
                parts.append("#pagebreak()" if fresh else "#v(18pt)")

            estimate = estimates[stage - 1] if estimates else None
            head = self.stage_heading(
                group, stage, estimate, key, cards,
                self.instruction(sheet, group, stage))
            shared = shared_figure(rows) if not cards and not key else None
            above = above_figure(rows) if not cards and not key else None
            if above:
                head.extend([self.drawing(above, *self.above_size), "#v(14pt)"])

            opening = None if cards or key else self.opening(rows, stage)
            if opening:
                words, places = opening
                if len(places) < len(rows):
                    words = "%s %s" % (
                        numbered([(stage - 1) * 4 + i + 1 for i in places]),
                        words)
                head.extend([self.prose(words, 11.5), "#v(14pt)"])

            cells = []
            for i, q in enumerate(rows):
                number = (stage - 1) * 4 + i + 1
                if opening and i in opening[1]:
                    q = dict(q, prompt=q["prompt"][1:])
                if stage in self.once and len(rows) > 1 and not key:
                    q = dict(q, prompt=self.shorter(q["prompt"], stage))
                if key:
                    cells.append(self.key_cell(q, number))
                else:
                    cells.append(self.practice_cell(
                        q, originals[i], number, cards, narrow=bool(shared)))

            if shared:
                body = self.shared_body(cells, shared)
                parts.append("#block(breakable:false)[\n%s\n%s\n]"
                             % ("\n".join(head), body))
                continue

            if stage in self.predict_first and not (cards or key):
                again = ["#v(16pt)"]
                if above:
                    again = [self.drawing(above, *self.above_size),
                             "#v(14pt)"]
                parts.append("#block(breakable:false)[\n%s\n%s\n]"
                             % ("\n".join(head), grid_of(cells[:1], 1, 16)))
                parts.append("#pagebreak()")
                parts.extend(again + [grid_of(cells[1:], 2, 16)])
                continue

            before = self.second_page.get(stage)
            if before and above and len(rows) > before and not (cards or key):
                parts.append("#block(breakable:false)[\n%s\n%s\n]"
                             % ("\n".join(head), grid_of(cells[:before], 2, 16)))
                parts.extend(["#pagebreak()",
                              self.drawing(facts_only(above), *self.above_size),
                              "#v(14pt)", grid_of(cells[before:], 2, 16)])
                continue

            columns = 1 if cards else 2
            gap = 15 if cards else self.key_row_gap if key else 16
            first_row, rest = cells[:columns], cells[columns:]
            parts.append("#block(breakable:false)[\n%s\n%s\n]"
                         % ("\n".join(head), grid_of(first_row, columns, gap)))
            if rest:
                parts.extend(["#v(%dpt)" % gap, grid_of(rest, columns, gap)])

        return "\n".join(parts)
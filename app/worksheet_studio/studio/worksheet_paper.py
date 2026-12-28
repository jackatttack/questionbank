"""Homework worksheets and their answer sheets, set in Typst.

Role: present · Part of: worksheet_studio/worksheets · Pure

    source(worksheet)                 the questions
    source(worksheet, key=True)       the answers to the same questions

A worksheet record comes from questionbank/worksheets.py and offers more
questions than the page needs. The layout below measures every question at
its printed size, picks the number of columns that suits each exercise and
adds rows in turn until the sheet is full. The answer sheet repeats the
same measurements, so it always matches.

The layout is Typst code because only Typst knows how big a question is.
"""

import json

from questionbank import reasoning

from . import teaching_margin
from .paper import STYLE
from .worksheet_notation import notation

# ---- Settings (editable) ---------------------------------------------

PAGES = 2                # a sheet of paper, both sides
FILL_LEAST = 0.5         # a last page emptier than this is dropped
TEXT_SIZE = 11.5         # worded questions
MATHS_SIZE = 13          # a lettered part that is only algebra
ANSWER_SIZE = 11.5
NOTE = "Show your working on paper."

SECTIONS = {"practice": "", "apply": "Apply", "extension": "Extension"}
LEVEL_DOTS = {"easy": 1, "medium": 2, "hard": 3}

# Points. row is the space between rows of parts, exercise the space
# between numbered questions.
SPACES = {"row": 13, "exercise": 19, "gutter": 16, "number": 23,
          "letter": 19}


# ---- Typst layout ----------------------------------------------------

LAYOUT = r"""
#show math.frac: math.display
#set par(leading: 5pt, spacing: 0pt)

#let page-width = 595.28pt - 2 * side
#let inner = page-width - number-width
#let page-height = 841.89pt - top-margin - bottom-margin

// A single line sits on the same baseline as its letter, so a tall fraction
// lines up with (a). Anything longer hangs beside the letter.
#let beside(mark, width, body, single, air: 0pt) = if single {
  pad(y: air, par(hanging-indent: width, box(width: width, mark) + body))
} else { grid(columns: (width, 1fr), mark, body) }

#let part(n, it) = beside(
  text(fill: rust, size: 10.5pt)[(#numbering("a", n))],
  letter-width, it.body, it.single, air: it.air)

// tag marks a Higher question on a sheet that also has Foundation ones.
#let numbered(n, body, tag: none) = grid(columns: (number-width, 1fr),
  { text(fill: rust, weight: "bold", size: 12pt)[#n]
    if tag != none { v(5pt); tag } }, body)

#let headline(n, say, tag: none) = numbered(n, {
  text(fill: forest, weight: "bold", say)
  if tag != none { h(7pt); tag } })

#let section-line(name) = [
  #text(9pt, fill: rust, weight: "bold", tracking: 0.6pt)[#upper(name)]
  #h(6pt)
  #box(width: 1fr, baseline: -3pt, line(length: 100%, stroke: 0.6pt + pale))
]

// How many parts sit side by side: as many as the widest one allows.
#let columns-for(ex) = {
  let widest = calc.max(..ex.items.map(it =>
    if it.width > 0pt { it.width } else { measure(it.body).width }))
  let label = if ex.lettered { letter-width } else { number-width }
  for c in (4, 3, 2) {
    let room = (inner + (if ex.lettered { 0pt } else { number-width })
      - (c - 1) * gutter) / c - label
    if widest <= room and (ex.lettered or c < 3) { return c }
  }
  if calc.max(..ex.items.map(it => it.width)) > 230pt { return 1 }
  2
}

#let prepare(ex) = {
  let c = columns-for(ex)
  let lettered = ex.lettered
  let across = if lettered { inner } else { page-width }
  let label = if lettered { letter-width } else { number-width }
  let wide = (across - (c - 1) * gutter) / c
  let items = ex.items.map(it => it + (
    height: measure(block(width: wide, if lettered { part(1, it) }
      else { numbered(1, it.body, tag: ex.tag) })).height))
  let head = if ex.say == none { 0pt } else {
    measure(block(width: page-width, headline(1, ex.say, tag: ex.tag))).height + 11pt }
  ex + (c: c, wide: wide, items: items, head: head,
    most: calc.max(1, calc.quo(items.len(), c)))
}

// The first n parts, put back into ladder order and cut into rows.
#let rows-of(ex, count) = {
  let chosen = ex.items.slice(0, calc.min(count * ex.c, ex.items.len()))
  chosen.sorted(key: it => it.rank).chunks(ex.c)
}

// Place rows on pages. A heading never leaves its first row.
#let flow(exs, counts) = {
  let pages = ((),)
  let used = header-height
  let section = "practice"
  for (i, ex) in exs.enumerate() {
    let label = if ex.section != section and ex.label != "" { ex.label }
    section = ex.section
    for (j, row) in rows-of(ex, counts.at(i)).enumerate() {
      let tall = calc.max(..row.map(it => it.height))
      let lead = if j == 0 { ex.head + (if label != none { 22pt } else { 0pt })
        } else { 0pt }
      let space = if pages.last().len() == 0 { 0pt }
        else if j == 0 { exercise-space } else { row-space }
      if used + space + lead + tall > page-height {
        pages.push(())
        used = 0pt
        space = 0pt
      }
      used += space + lead + tall
      pages.last().push((ex: i, row: row, first: j == 0, space: space,
        label: if j == 0 { label }))
    }
  }
  (pages: pages, used: used)
}

// Add rows to each exercise in turn while everything still fits.
#let fill(exs, limit) = {
  let counts = exs.map(_ => 1)
  let open = exs.map(_ => true)
  while open.any(o => o) {
    for i in range(exs.len()) {
      if not open.at(i) { continue }
      let trial = counts
      trial.at(i) += 1
      if trial.at(i) > exs.at(i).most or flow(exs, trial).pages.len() > limit {
        open.at(i) = false
      } else { counts = trial }
    }
  }
  counts
}

#let planned(raw) = {
  let exs = raw.map(prepare)
  let counts = fill(exs, most-pages)
  let result = flow(exs, counts)
  if result.pages.len() == most-pages and most-pages > 1 and (
      result.used < fill-least * page-height) {
    let shorter = fill(exs, most-pages - 1)
    if flow(exs, shorter).pages.len() < most-pages {
      counts = shorter
      result = flow(exs, counts)
    }
  }
  (exs: exs, counts: counts, ..result)
}

// The number printed beside each exercise. Worded questions use one each.
#let first-numbers(plan) = {
  let next = 1
  let found = ()
  for (i, ex) in plan.exs.enumerate() {
    found.push(next)
    next += if ex.lettered { 1 } else {
      rows-of(ex, plan.counts.at(i)).flatten().len() }
  }
  found
}

// Both papers use the student layout to decide whether there is room.
// Never displace a numbered question or give the student an answer.
// Reclaim at most 5pt per gap on the last page. No row moves to
// another page and even the closest pair of rows retains 8pt.
#let reserve = 76pt
#let gaps(rows) = rows.filter(r => r.space > 0pt).len()
#let discussion(plan) = prompt != none and (
  plan.used + reserve <= page-height + 5pt * gaps(plan.pages.last()))
#let panel(body) = block(width: 100%, breakable: false, inset: 8pt,
  fill: rgb("#edf3e9"), radius: 4pt, [
    #text(size: 10pt, weight: "bold", fill: forest)[Think it through]
    #h(4pt) #text(size: 11pt, body)
  ])

#let questions(raw, header) = context {
  let plan = planned(raw)
  let numbers = first-numbers(plan)
  let done = plan.exs.map(_ => 0)
  for (p, rows) in plan.pages.enumerate() {
    if p > 0 { pagebreak() } else { header }
    // Spread what is left over between the rows, a little at a time.
    let used = rows.map(r => {
      let ex = plan.exs.at(r.ex)
      r.space + calc.max(..r.row.map(it => it.height)) + (if r.first {
        ex.head + (if r.label != none { 22pt } else { 0pt }) } else { 0pt })
    }).sum() + (if p == 0 { header-height } else { 0pt })
    // Keep the same exercise selection as saved sheets. A split drill
    // repeats its instructions using spare space before spreading rows.
    let show-prompt = p == plan.pages.len() - 1 and discussion(plan)
    let free = page-height - used - (if show-prompt { reserve } else { 0pt })
    let spare = calc.max(-5pt * gaps(rows), free - 10pt)
    let first = rows.at(0, default: none)
    if p > 0 and first != none and not first.first and plan.exs.at(first.ex).lettered {
      let ex = plan.exs.at(first.ex)
      let label = numbers.at(first.ex)
      let available = free + 5pt * gaps(rows)
      if ex.say != none and ex.head <= available + 15pt {
        let lift = calc.max(0pt, ex.head - available)
        if lift > 0pt { v(-lift) }
        block(below: 11pt, headline(label, ex.say, tag: ex.tag))
        spare = calc.max(-5pt * gaps(rows), free + lift - ex.head - 6pt)
      } else {
        // Very long instructions would push a question off the paper.
        place(dy: -18pt, text(9pt, fill: forest)[Question #label · continued])
      }
    }
    let extra = calc.min(spare / calc.max(1, gaps(rows)), 11pt)
    for r in rows {
      let ex = plan.exs.at(r.ex)
      if r.space > 0pt { v(r.space + extra) }
      if r.label != none { block(height: 22pt, section-line(r.label)) }
      if r.first and ex.say != none {
        block(below: 11pt, headline(numbers.at(r.ex), ex.say, tag: ex.tag))
      }
      let cells = ()
      for it in r.row {
        done.at(r.ex) += 1
        let n = done.at(r.ex)
        cells.push(if ex.lettered { part(n, it) }
          else { numbered(numbers.at(r.ex) + n - 1, it.body, tag: ex.tag) })
      }
      pad(left: if ex.lettered { number-width } else { 0pt },
        grid(columns: (ex.wide,) * ex.c, column-gutter: gutter, ..cells))
    }
    if show-prompt { v(14pt); panel(prompt) }
  }
}

#let answers(raw, header) = context {
  let plan = planned(raw)
  let numbers = first-numbers(plan)
  header
  for (i, ex) in plan.exs.enumerate() {
    let chosen = rows-of(ex, plan.counts.at(i)).flatten()
    if i > 0 {
      v(7pt)
      line(length: 100%, stroke: 0.45pt + pale)
      v(7pt)
    }
    if ex.lettered {
      let widest = calc.max(..chosen.map(it => measure(it.answer).width))
      // Match the student grid unless an explanation needs more room.
      let c = 1
      for n in range(2, ex.c + 1).rev() {
        if widest + letter-width <= (inner - (n - 1) * gutter) / n {
          c = n
          break
        }
      }
      block(width: 100%, numbered(numbers.at(i), grid(columns: (1fr,) * c,
        column-gutter: gutter, row-gutter: 8pt,
        ..chosen.enumerate().map(((n, it)) => part(n + 1,
          (body: it.answer, single: true, air: it.answer-air))))))
    } else {
      // Long explanations need the width of a sentence. Short results
      // still sit side by side. Measure the selected answers only.
      let room = (page-width - gutter) / 2 - number-width
      let long = chosen.any(it => measure(it.answer).width > room)
      grid(columns: if long { (1fr,) } else { (1fr, 1fr) },
        column-gutter: gutter, row-gutter: 10pt,
        ..chosen.enumerate().map(((n, it)) =>
          numbered(numbers.at(i) + n, pad(y: it.answer-air, it.answer))))
    }
  }
  if discussion(plan) { v(14pt); panel(prompt) }
}
"""


# ---- Content ---------------------------------------------------------

def words(value):
    return "#" + json.dumps(str(value), ensure_ascii=False)


def is_short(line):
    """A few symbols, or a tag such as [x] or 'when x = 3'."""
    return len(line) <= 24 and ". " not in line


def air(source):
    """Room above and below a tall fraction. Typst lets a line this tall
    overlap the space between lines, so rows of fractions would touch."""
    return 3 if "frac(" in source or "/" in source and "$" in source else 0


def question_body(question, kit, lettered):
    """One question as Typst, its drawing's width (0 if none), and whether it
    is a single line."""
    parts = []
    lines = question["lines"]
    single = lettered and len(lines) == 1
    if (lettered and not kit.stacked and len(lines) > 1
            and all(is_short(line) for line in lines)):
        parts.append("#h(9pt)".join(
            kit.line(line, MATHS_SIZE if i == 0 else TEXT_SIZE)
            for i, line in enumerate(lines)))
        single = True
    else:
        for line in lines:
            alone = not any(len(word) > 2 and word.isalpha()
                            for word in line.replace("(", " ").split())
            parts.append(kit.line(line, MATHS_SIZE if alone else TEXT_SIZE))
    width = 0
    if "figure" in question and kit.figure:
        draw = kit.figure if lettered else kit.roomy or kit.figure
        drawn = draw(question)
        if drawn:
            parts.append("#align(center)[%s]" % drawn[0])
            width = drawn[1]
            single = False
    body = parts[0] if parts else ""
    for before, after in zip(parts, parts[1:]):
        # Rows of equations carry their own space.
        rows = before.startswith("#block(") or after.startswith("#block(")
        body += ("\n" if rows else "#v(6pt)\n") + after
    return body, width, single and not (kit.stacked and body.startswith("#block("))


def exercise_source(exercise, kit, key, mixed):
    lettered = exercise["kind"] == "drill"
    items = []
    for question in exercise["questions"]:
        body, width, single = question_body(question, kit, lettered)
        answer = kit.line(question["result"], ANSWER_SIZE) if key else ""
        items.append("(rank: %d, width: %spt, single: %s, air: %spt, "
                     "answer-air: %spt, body: [%s], answer: [%s])"
                     % (question["rank"], width, str(single).lower(), air(body),
                        air(answer), body, answer))
    say = ("[%s]" % kit.line(exercise["say"], TEXT_SIZE)
           if exercise["say"] else "none")
    tag = ("[%s]" % teaching_margin.tier_mark("higher")
           if mixed and exercise["tier"] == "higher" else "none")
    return ("(lettered: %s, section: %s, label: %s, tag: %s, say: %s, "
            "items: (\n%s,))"
            % (str(lettered).lower(), json.dumps(exercise["section"]),
               json.dumps(SECTIONS[exercise["section"]]), tag, say,
               ",\n".join(items)))


# ---- The page --------------------------------------------------------

def level_mark(level):
    """One, two or three filled dots, so a student is not told 'easy'."""
    filled = LEVEL_DOTS[level]
    return "#h(3pt)".join(
        "#box(circle(radius:2.6pt,stroke:0.8pt+rust%s))"
        % (",fill:rust" if n < filled else "") for n in range(3))


def header(worksheet, title, key):
    right = ("ANSWERS" if key else
             "NAME #box(width:150pt,baseline:1pt,line(length:100%,"
             "stroke:0.6pt+pale)) #h(8pt) DATE #box(width:62pt,baseline:1pt,"
             "line(length:100%,stroke:0.6pt+pale))")
    return """[#block(height:header-height - 6pt)[
#text(9pt,fill:rust,weight:"bold")[WORKSHEET #h(7pt) %s #h(9pt) %s #h(1fr) %s]
#v(7pt)
#line(length:100%%,stroke:1pt+forest)
#v(9pt)
#text(22pt,fill:forest,weight:"bold")[%s] #h(1fr) #text(9.5pt,fill:forest)[%s]]#v(6pt)]""" % (
        level_mark(worksheet["level"]), worksheet["tier"].upper(), right,
        words(title),
                "" if key else words(NOTE))


def parts(worksheet, title=None, key=False):
    """What decides a sheet, as Typst: its measurements, how it chooses, and
    the questions it chooses from. Another look must start from the same, so
    that it prints the same questions (themed_worksheet.py)."""
    title = title or worksheet["topic"]
    kit = notation(worksheet["ladder"])
    pair = reasoning.discussion(worksheet["ladder"], worksheet["level"],
                                worksheet["seed"])
    prompt = "[%s]" % words(pair[1 if key else 0]) if pair else "none"
    settings = "\n".join([
        "#let prompt = " + prompt,
        "#let side = 15mm",
        "#let top-margin = 13mm",
        "#let bottom-margin = 15mm",
        "#let header-height = 68pt",
        "#let number-width = %spt" % SPACES["number"],
        "#let letter-width = %spt" % SPACES["letter"],
        "#let gutter = %spt" % SPACES["gutter"],
        "#let row-space = %spt" % SPACES["row"],
        "#let exercise-space = %spt" % SPACES["exercise"],
        "#let most-pages = %d" % PAGES,
        "#let fill-least = %s" % FILL_LEAST,
        """#set page(paper:"a4",margin:(x:side,top:top-margin,
bottom:bottom-margin),fill:cream,footer:context [
#set text(size:9pt,fill:forest)
%s   ·   QuestionBank #h(1fr) Sheet %d #h(1fr) #counter(page).display("1 / 1",both:true)])"""
        % (words(title), worksheet["seed"]),
        "#set text(size:%spt)" % TEXT_SIZE,
    ])
    mixed = "+" in worksheet["tier"]
    exercises = ",\n".join(exercise_source(e, kit, key, mixed)
                           for e in worksheet["exercises"] if e["questions"])
    return [STYLE, settings, LAYOUT, "#let exercises = (\n%s,)" % exercises]


def source(worksheet, title=None, key=False):
    """The complete Typst document for the questions or the answers."""
    title = title or worksheet["topic"]
    return "\n".join(parts(worksheet, title, key) + [
        "#%s(exercises, %s)" % ("answers" if key else "questions",
                                header(worksheet, title, key))])

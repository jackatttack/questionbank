"""Homework worksheets in a theme. The same questions, laid out again.

Role: present, store · Part of: worksheet_studio/theme

    pdf(bank, request, home)                   the questions
    pdf(bank, request, home, answers=True)     their answers
    ink(bank, request, home)                   the questions for GoodNotes

A request is worksheet_output's: {"ladder", "title", "level", "number"}.

The ordinary worksheet measures its questions to decide how many fit, so its
layout is also what chooses them. That choice is made first here, by the same
code with the same measurements (worksheet_paper.parts). Only then are the
chosen questions placed on a themed page. So a sheet has the same questions, in
the same order with the same letters, and the same answers, in either look.

Two neighbours that ask about one table or chart share it, when their data is
identical and neither asks for a drawing. A question with a picture is given
lines to work on beside it, as long as that adds no page. Other sheets keep
show your working on paper.
"""
import hashlib
import json
import re

from questionbank import challenges, ladders, worksheets

from . import challenge_paper, library, output, themed_lesson, worksheet_paper
from .theme import CHALK, Colours
from .themed_paper import Dress
from .worksheet_notation import notation

HOME = library.HOME / "themed"

# ---- Settings (editable) ---------------------------------------------

DRAWS = re.compile(
    r"\b(draw|plot|sketch|mark|shade|join|add)\b"
    r"|\bcomplete the (?!table|class|frequenc|width|total)", re.I)
WORDS = 11

LAYOUT = r"""
#let label = 39pt
#let first-top = 106pt        // where questions start on the first page
#let next-top = 48pt          // and on any other
#let page-end = 799pt
#let body-width = 510pt

#let dots(level) = range(3).map(i =>
  box(baseline:-1pt,flat(5.4pt,5.4pt,if i < level {"main"} else {"quiet"},2.7pt))).join(h(3pt))

#let page-top(about, title, note, first) = {
  place(sheet-page(about))
  if first {
    place(dx:side,dy:43pt,box(width:body-width,{
      text(22pt,fill:forest,weight:"bold",title)
      if note != none {h(1fr); text(9.5pt,fill:forest,note)}}))
    place(dx:side,dy:73pt,box(width:body-width,hair))
    if not answers-page {
      place(dx:side,dy:83pt,text(9.5pt,fill:forest)[Name])
      place(dx:side + 32pt,dy:94pt,box(width:255pt,hair))
      place(dx:side + 325pt,dy:83pt,text(9.5pt,fill:forest)[Date])
      place(dx:side + 353pt,dy:94pt,box(width:157pt,hair))
    }
  }
}

#let old(body) = {set text(font:"Libertinus Serif"); body}
// An exercise starts with a bar in the area's colour and its number.
#let start(n, body, tag) = grid(columns:(number-width,1fr),{
    place(dx:-9pt,dy:-1pt,flat(3pt,14pt,"main",0pt))
    text(fill:forest,weight:"bold",size:12pt)[#n]},{
    text(fill:forest,weight:"bold",body)
    if tag != none {h(7pt); tag}})
#let asked(n, words, tag) = grid(columns:(label,1fr),align:(left+top,left+top),
  {badge(n); if tag != none {v(4pt); tag}},block(inset:(top:3pt),words))
#let high(body, w) = measure(block(width:w,body)).height

// Neighbours that ask about the same thing become one unit.
#let units-of(ex, more, numbers, chosen, tight) = {
  let units = ()
  for (j, k) in chosen.enumerate() {
    let q = more.at(k)
    let line = (n:numbers + j,words:if tight {old(q.words)} else {q.words},tag:ex.tag)
    if q.key != none and units.len() > 0 and units.last().key == q.key and q.joins {
      units.last().asks.push(line)
      units.last().figure = q.given
    } else {
      units.push((key:q.key,asks:(line,),figure:q.figure))
    }
  }
  units
}
#let unit-body(u) = {
  u.asks.map(a => asked(a.n,a.words,a.tag)).join(v(9pt))
  if u.figure != none {v(8pt); u.figure}
}
#let half = (body-width - 20pt) / 2
#let wide-body(u) = {
  let tall = high(unit-body(u), half)
  grid(columns:(half,1fr),column-gutter:20pt,unit-body(u),
    {v(16pt); ruled(calc.max(2, calc.floor((tall - 16pt) / writing)) * writing)})
}

// The sheet as blocks: (h, space before, body, gap that may stretch).
#let blocks-of(plan, extras, wide, tight) = {
  let numbers = first-numbers(plan)
  let blocks = ()
  let section = "practice"
  let waiting = ()                     // worded units not yet in a row
  let count = 0
  let place-units(units, blocks, count, columns, lead) = {
    let row = ()
    let push(blocks, body, lead) = {
      blocks.push((h:high(body, body-width),space:if lead {exercise-space} else {row-space},body:body)); blocks}
    let first = lead
    for u in units {
      let spread = u.figure != none and wide.at(count, default:false)
      if (spread or columns == 1) and row.len() > 0 {
        blocks = push(blocks, grid(columns:(half,half),column-gutter:20pt,..row), first); row = (); first = false }
      if spread {blocks = push(blocks, wide-body(u), first); first = false}
      else if columns == 1 {blocks = push(blocks, unit-body(u), first); first = false}
      else {
        row.push(unit-body(u))
        if row.len() == 2 {
          blocks = push(blocks, grid(columns:(half,half),column-gutter:20pt,..row), first); row = (); first = false }
      }
      count += 1
    }
    if row.len() > 0 {blocks = push(blocks, grid(columns:(half,half),column-gutter:20pt,..row), first)}
    (blocks:blocks,count:count)
  }
  let stream = (units:(),columns:2)
  let flush(stream, blocks, count) = if stream.units.len() == 0 {(blocks:blocks,count:count)}
    else {place-units(stream.units, blocks, count, stream.columns, true)}
  for (i, ex) in plan.exs.enumerate() {
    let named = if ex.section != section and ex.label != "" {ex.label}
    let chosen = range(calc.min(plan.counts.at(i) * ex.c, ex.items.len())).sorted(
      key:k => ex.items.at(k).rank)
    // Worded exercises follow each other without a break.
    if ex.lettered or named != none or ex.say != none or ex.c != stream.columns {
      let done = flush(stream, blocks, count)
      blocks = done.blocks; count = done.count
      stream = (units:(),columns:ex.c)
    }
    section = ex.section
    if named != none {
      blocks.push((h:16pt,space:exercise-space,body:section-line(named),stay:true)) }
    if ex.say != none {
      let body = start(numbers.at(i), ex.say, ex.tag)
      blocks.push((h:high(body, body-width),space:if named == none {exercise-space} else {8pt},body:body,stay:true)) }
    if ex.lettered {
      for (j, row) in chosen.chunks(ex.c).enumerate() {
        let body = old(pad(left:number-width,grid(columns:(ex.wide,)*ex.c,column-gutter:gutter,
          ..row.enumerate().map(((m, k)) => part(j * ex.c + m + 1, ex.items.at(k))))))
        blocks.push((h:high(body, body-width),space:if j == 0 {11pt} else {row-space},body:body,
          again:if j > 0 {start(numbers.at(i), if ex.say != none {ex.say} else [continued], ex.tag)}))
      }
    } else {
      stream.units += units-of(ex, extras.at(i), numbers.at(i), chosen, tight)
    }
  }
  let done = flush(stream, blocks, count)
  (blocks:done.blocks, count:done.count)
}

#let paged(blocks, tail, squeeze) = {
  let pages = ((),)
  let used = first-top
  for (i, b) in blocks.enumerate() {
    let space = if pages.last().len() == 0 {0pt} else {b.space - (if b.at("stay", default:false) {0pt} else {squeeze})}
    // A heading stays with what follows it, and a section with its heading.
    let need = b.h
    let j = i
    while blocks.at(j).at("stay", default:false) and j + 1 < blocks.len() {
      j += 1; need += blocks.at(j).space + blocks.at(j).h }
    if pages.last().len() > 0 and used + space + need > page-end + .5pt {
      pages.push(()); used = next-top; space = 0pt }
    // A drill that goes over the page says its instruction again.
    if pages.last().len() == 0 and pages.len() > 1 and b.at("again", default:none) != none {
      let tall = high(b.again, body-width)
      pages.last().push((h:tall,space:0pt,body:b.again,stay:true))
      used += tall; space = 11pt }
    used += space + b.h
    pages.last().push(b + (space:space))
  }
  if tail > 0pt and used + tail > page-end {pages.push(()); used = next-top}
  (pages:pages,used:used + tail)
}

#let think(body) = {
  let inside = block(width:body-width,inset:8pt)[
    #text(10pt,weight:"bold",fill:forest)[Think it through]#h(5pt)#text(11pt,body)]
  let tall = high(inside, body-width)
  block(width:body-width,height:tall,{place(flat(body-width,tall,"pale",4pt)); inside})
}

#let themed-questions(raw, extras, about, title, note, beside) = context {
  let plan = planned(raw)              // the ordinary sheet's own choice
  let asks = discussion(plan)
  let limit = plan.pages.len()
  dressed(context {
    let tail = if asks {14pt + high(think(prompt), body-width)} else {0pt}
    // Never more pages than before. A full sheet closes its gaps a little,
    // and then sets its questions in the narrower print of the older one.
    let best(wide) = {
      let found = none
      for tight in (false, true) {
        if found != none and found.pages.len() <= limit {break}
        let made = blocks-of(plan, extras, wide, tight)
        for squeeze in (0pt, 3pt, 6pt, 8pt) {
          if found == none or found.pages.len() > limit {
            found = paged(made.blocks, tail, squeeze) + (
              count:made.count,easy:not tight and squeeze == 0pt)}
        }
      }
      found
    }
    let result = best(())
    let wide = range(result.count).map(_ => false)
    for i in range(if beside {result.count} else {0}) {
      let trial = wide
      trial.at(i) = true
      let other = best(trial)
      if other.pages.len() <= limit and (other.easy or result.pages.len() > limit) {wide = trial; result = other}
    }
    let lined = wide.any(w => w)
    for (n, page) in result.pages.enumerate() {
      if n > 0 {pagebreak()}
      place(dx:-side,dy:0pt,page-top(about, title, if lined {none} else {note}, n == 0))
      let from = if n == 0 {first-top} else {next-top}
      v(from)
      let last = n == result.pages.len() - 1
      let used = page.map(b => b.space + b.h).sum(default:0pt) + (if last {tail} else {0pt})
      let gaps = page.filter(b => b.space > 0pt and not b.at("stay", default:false)).len()
      let extra = calc.max(0pt, calc.min((page-end - from - used - 4pt) / calc.max(1, gaps), 13pt))
      for b in page {
        if b.space > 0pt {v(b.space + if b.at("stay", default:false) {0pt} else {extra})}
        b.body
      }
      if last and asks {v(14pt); think(prompt)}
    }
  })
}
// One heading, letter and number for each that the questions have.
#let themed-answers(raw, finished, about, title) = context {
  let plan = planned(raw)
  let numbers = first-numbers(plan)
  let asks = discussion(plan)
  dressed({
    v(first-top - 24pt)
    for (i, ex) in plan.exs.enumerate() {
      let chosen = rows-of(ex, plan.counts.at(i)).flatten()
      if i > 0 {v(9pt); hair; v(9pt)}
      if ex.lettered {
        let widest = calc.max(..chosen.map(it => measure(old(it.answer)).width))
        let c = 1
        for n in range(2, ex.c + 1).rev() {
          if widest + letter-width <= (inner - (n - 1) * gutter) / n {c = n; break}
        }
        start(numbers.at(i), old(text(weight:"regular",fill:black,grid(columns:(1fr,)*c,
          column-gutter:gutter,row-gutter:8pt,..chosen.enumerate().map(((n, it)) => part(n + 1,
            (body:it.answer,single:true,air:it.answer-air)))))), none)
      } else {
        let room = half - label
        let long = chosen.any(it => measure(it.answer).width > room)
        grid(columns:if long {(1fr,)} else {(1fr,1fr)},column-gutter:20pt,row-gutter:9pt,
          ..chosen.enumerate().map(((n, it)) => {
            let drawn = finished.at(i).at(ex.items.position(other => other == it))
            asked(numbers.at(i) + n, pad(y:it.answer-air,old(it.answer)), none)
            if drawn != none {v(6pt); pad(left:label,drawn)}}))
      }
    }
    if asks {v(16pt); think(prompt)}
  })
}
"""


# ---- What each question brings ---------------------------------------

def is_blank(part):
    """A chart with nothing on it yet, for a student to draw on."""
    return part.get("study") == "chart" and not any(
        part.get(name) for name in ("blocks", "bars", "lines", "points"))


def given_of(question):
    """(the data a question is about, its key), or (None, None) when it must
    not be shared: there is none, or it leaves a blank to draw on."""
    figure = question.get("figure")
    if not figure or figure.get("kind") != "statistics":
        return None, None
    draws = DRAWS.search(" ".join(question["lines"]))
    parts = figure["parts"] if figure["study"] == "set" else [figure]
    # above and shared only say where a ladder prints it.
    data = [{name: value for name, value in part.items()
             if name not in ("above", "shared")}
            for part in parts if not is_blank(part)]
    if not data or draws and len(data) < len(parts):
        return None, None
    return (dict(kind="statistics", study="set", parts=data),
            json.dumps(data, sort_keys=True, ensure_ascii=False))


def brings(question, kit):
    draw = kit.roomy or kit.figure

    def drawn(figure):
        made = draw(dict(question, figure=figure)) if figure and draw else None
        return "[#align(center)[%s]]" % made[0] if made else "none"
    data, key = given_of(question)
    # A question that draws can lead a group ("Complete the histogram", then one
    # that reads it). It never joins one, so nobody draws over a graph in use.
    draws = DRAWS.search(" ".join(question["lines"]))
    return "(words:[%s],figure:%s,given:%s,key:%s,joins:%s)" % (
        "#v(5pt)".join(kit.line(line, WORDS) for line in question["lines"]),
        drawn(question.get("figure")), drawn(data),
        json.dumps(key, ensure_ascii=False) if key else "none",
        "false" if draws else "true")


def extras(worksheet):
    kit = notation(worksheet["ladder"])
    return "(%s,)" % ",\n".join(
        "(%s,)" % ",\n".join(
            "(words:[],figure:none,given:none,key:none,joins:false)"
            if exercise["kind"] == "drill" else brings(question, kit)
            for question in exercise["questions"])
        for exercise in worksheet["exercises"] if exercise["questions"])


def finished(worksheet):
    """The drawing that each answer needs: one for a question that draws."""
    kit = notation(worksheet["ladder"])

    def shown(question):
        figure = question.get("finished")
        if not figure or figure.get("kind") != "statistics" or not DRAWS.search(
                " ".join(question["lines"])):
            return "none"
        return "[%s]" % kit.figure(dict(question, figure=figure))[0]
    return "(%s,)" % ",\n".join(
        "(%s,)" % ",".join(map(shown, exercise["questions"]))
        for exercise in worksheet["exercises"] if exercise["questions"])


# ---- The whole sheet -------------------------------------------------

def dress(request, theme=CHALK, ink=False):
    area = themed_lesson.area_of(request["ladder"])
    return Dress(Colours(theme, area), request["title"],
                 "Sheet %d" % request["number"], ink)


def source(worksheet, look, title, answers=False):
    """The Typst for one sheet. What chooses the questions comes first and is
    never restyled: only its colours change, which take no room."""
    style, settings, layout, exercises = worksheet_paper.parts(
        worksheet, title, answers)
    text = worksheet_paper.words
    about = "%s, dots(%d)" % (
        ", ".join("[%s]" % text(word) for word in (
            ("Answers",) if answers else ()) + (worksheet["tier"],)),
        worksheet_paper.LEVEL_DOTS[worksheet["level"]])
    parts = [
        style, "#let rust = forest", settings, layout, exercises,
        look.furniture(),
        "#let answers-page = %s" % str(bool(answers)).lower(),
        "#let dressed(body) = {%s; body}" % ";".join(
            line.lstrip("#") for line in look.fonts().strip().splitlines()),
        "#let sheet-page(about) = sheet([Worksheet %d],about.join([  ·  ]),"
        "[%s],name:[%s])" % (worksheet["seed"], text("QuestionBank"),
                              text(title)),
        LAYOUT]
    if answers:
        parts += [
            '#set page(margin:(x:side,top:28pt,bottom:43pt),footer:none,'
            "background:context dressed(page-top((%s),[%s],none,"
            "counter(page).get().first() == 1)))" % (about, text(title)),
            "#themed-answers(exercises,%s,(%s),[%s])" % (
                finished(worksheet), about, text(title))]
    else:
        parts += [
            "#set page(margin:(x:side,top:0pt,bottom:0pt),footer:none)",
            "#themed-questions(exercises,%s,(%s),[%s],[%s],%s)" % (
                extras(worksheet), about, text(title),
                text(worksheet_paper.NOTE), str(any(
                    q.get("figure", {}).get("kind") == "statistics"
                    for e in worksheet["exercises"]
                    for q in e["questions"])).lower())]
    extra = challenges.homework(worksheet["ladder"], worksheet["level"],
                                worksheet["seed"])
    if extra:
        name, problem = extra
        parts.append(
            "#set page(margin:(x:side,top:52pt,bottom:43pt),background:"
            "context dressed(sheet-page((%s))))\n#show: dressed\n%s" % (
                about, challenge_paper.block(
                    name, problem, "CHALLENGE" if answers else
                    "CHALLENGE   ·   SHOW YOUR REASONING", answers,
                    further=False)))
    return look.repaint("\n".join(parts))


def built(bank, request):
    return worksheets.build(bank, request["ladder"], request["level"],
                            request["number"])


def name_of(request, answers=False):
    return "%s - %s %d%s" % (
        request["title"], request["level"].capitalize(), request["number"],
        " answers" if answers else "")


def pdf(bank, request, home=HOME, answers=False, theme=CHALK):
    """Its path. One that was made from the same Typst is used again."""
    text = source(built(bank, request), dress(request, theme), request["title"],
                  answers)
    mark = hashlib.sha256(text.encode()).hexdigest()[:16]
    path = themed_lesson.place(home / mark, name_of(request, answers), ".pdf")
    if path.is_file():
        return path
    with output.LOCK:
        output.write(path, output.kits.typst().compile(text))
    return path


def ink_pages(bank, request, answers=False, theme=CHALK):
    """(goodink pages, characters that could not be written)"""
    look = dress(request, theme, True)
    text = source(built(bank, request), look, request["title"], answers)
    with output.LOCK:
        printed = output.kits.typst().compile(text)
    return themed_lesson.ink_pages(printed, look)


def ink(bank, request, home=HOME, answers=False, theme=CHALK):
    """themed_lesson.Made, for GoodNotes."""
    return themed_lesson.save(home, name_of(request, answers),
                              *ink_pages(bank, request, answers, theme))

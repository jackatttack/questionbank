"""One question on its own, and the same question answered.

Role: present · Part of: worksheet_studio/theme · Pure

    source(dress, sheet, 9)        Typst: a question, then its answer, for each
                                   question in the stage. Two pages to each

A page is as wide as a phone and as tall as it needs to be. Both begin with the
same thing in the same place: what the stage says, any drawing that its
questions share, the words and the picture. The answer adds colour and working
under them, so that turning one into the other moves nothing.

The words, pictures and steps are those of the practice pages (themed_flow) and
of the worked answers (themed_paper).
"""
from questionbank import scaffolding

from . import stage_paper, themed_flow, themed_paper

# ---- Settings (editable) -----------------------------------------------

WIDE = 340                   # points across, on every phone and tablet
CIRCLE = (280, 226)          # a circle has the page to itself here
TREE = (300, 210)

PAGE = r"""
#set page(width:%(wide)dpt,height:auto,margin:(x:15pt,top:14pt,bottom:18pt),
  fill:cream,header:none,footer:none,background:none)
#set text(size:13pt)
#let inside = %(wide)dpt - 30pt
// A drawing made for a wider page is made smaller, never larger.
#let fitted(body) = context {
  let now = measure(body)
  let share = calc.min(1, inside / calc.max(now.width, 1pt))
  align(center,box(width:now.width * share,height:now.height * share,
    place(top+left,scale(x:share * 100%%,y:share * 100%%,origin:top+left,
      box(width:now.width,body)))))
}
#let face(s, q, working) = page({
  if s.said != none {s.said; v(10pt)}
  if s.top != none {fitted(s.top); v(12pt)}
  if s.once != none {text(15pt,fill:forest,weight:"bold",s.once); v(10pt)}
  let art = if working == none {q.figure} else {q.solved}
  // With no words of its own, a question's number sits beside its picture.
  if q.words == [] and art != none {
    block(width:100%%,height:0pt,spacing:0pt,place(top+left,badge(q.n)))}
  else {context over("pale",inside,(x:9pt,y:9pt),
    grid(columns:(40pt,1fr),align:(left+top,if q.short {left+horizon} else {left+top}),
      badge(q.n),block(inset:(top:2pt),q.words))); v(10pt)}
  if art != none {fitted(art)}
  if working != none {v(12pt); hair; v(12pt); working}
})
"""


def working(look, sheet, stage, q):
    """(what the answer adds, the picture as it is once answered or None)"""
    make = look.own_answers(sheet, stage)
    if make is themed_paper.equations_answers:
        return themed_paper.equation_working(look, q, claimed=False), None
    if make is themed_paper.circles_answers:
        lines, found = themed_paper.circle_working(look, q)
        return "#v(11pt)".join(lines), themed_flow.circle(
            look, themed_paper.solved(q["figure"], found), CIRCLE)
    if make is themed_paper.trees_answers:
        tree, lines = themed_paper.tree_working(look, q, TREE)
        return "#fitted[%s]#v(10pt)%s" % (tree, "#v(7pt)".join(lines)), None
    return "#v(9pt)".join(
        "#fitted[%s]" % part if part.startswith(("#align", "#box", "#grid"))
        else part for part in themed_paper.plain_working(
            look, q, sheet, asked=False)), None


def source(look, sheet, stage):
    row, cues = next(themed_flow.stages_with_cues(look, sheet, stage, stage))
    parts, questions = row[4], sheet["sections"][stage - 1]["questions"]
    faces = []
    for q, cell, cue in zip(questions, parts["cells"], cues):
        after, picture = working(look, sheet, stage, q)
        before = themed_flow.content(themed_flow.circle(
            look, q["figure"], CIRCLE)) if cue == scaffolding.CIRCLE else "none"
        faces.append(
            "#{let q = %s\nlet drawn = %s\n"
            "let q = q + (figure:if drawn != none {drawn} else {q.figure})\n"
            "let q = q + (solved:%s)\nface(s,q,none)\nface(s,q,[%s])}" % (
                cell, before,
                themed_flow.content(picture) if picture else "q.figure", after))
    stage_row = themed_flow.one_stage(*row[:4], **dict(parts, cells=["none"]))
    return look.repaint("%s%s\n#let s = %s\n%s" % (
        look.start(), PAGE % {"wide": WIDE}, stage_row, "\n".join(faces)))

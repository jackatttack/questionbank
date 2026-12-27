"""Linear v3 worked pages.

Role: present · Part of: worksheet_studio/linear · Pure
The sheet owns every equation and action. Never solve a replacement question.
questionbank/equation_moves.py says each stored action as a move.
"""
import re

from questionbank import equation_moves as moves

from . import linear_paper as art
from . import paper

LONGEST = 24         # characters of an equation that fit one of three columns


def inside(equation, action):
    """(words, line, words for the next line) when an inner bracket, or a
    subtracted one, is worth a line of its own. Otherwise None."""
    if action != "Expand and collect where needed." or equation.count(" = ") != 1:
        return None
    left, right = equation.split(" = ")
    inner = re.search(r"(\d+)\(x ([+-]) (\d+)\)", left)
    if inner and left.count("(") == 2:
        scale, sign, constant = inner.groups()
        expanded = f"({scale}x {sign} {int(scale) * int(constant)})"
        return ("Expand the inner bracket first.",
                equation.replace(inner[0], expanded, 1), "Expand, then combine.")
    subtraction = re.fullmatch(r"(\d+) - \(x ([+-]) (\d+)\)", left)
    if subtraction:
        sign = "-" if subtraction[2] == "+" else "+"
        return ("Subtract both terms in the bracket.",
                f"{subtraction[1]} - x {sign} {subtraction[3]} = {right}", "Combine.")
    return None


def journey(question):
    excluded = question.get("rational_equation", {}).get("excluded", ())
    steps = [(step["action"], step["display"]) for step in question["working"]]
    return question["expression"], excluded, steps


def row(left, right):
    return '#grid(columns:(47%%, 1fr),gutter:10pt,[%s],[%s])' % (left, right)


def lead(left, right):
    """The equation, over the column its moves are written in."""
    return "#grid(columns:(36%%, 1fr),gutter:8pt,[%s],[%s])" % (left, right)


def step_row(words, line, tidy, final=False):
    """What was done, the move being made, and the line it leaves."""
    after = art.maths(tidy, 13, "forest" if final else None)
    if len(line) > LONGEST or len(tidy) > LONGEST:
        # Too wide for three columns, so the two lines stack.
        both = "#v(5pt)".join(([art.maths(line, 12)] if line else []) + [after])
        return lead(art.text(words), both)
    return "#grid(columns:(36%%, 33%%, 1fr),gutter:8pt,[%s],[%s],[%s])" % (
        art.text(words), art.maths(line, 12) if line else "", after)


def solution(q, number):
    label = '#text(fill:rust,weight:"bold")[Q%d]' % number
    if q["form"].startswith("algebra.linear_reason.") and q["form"].endswith("_error"):
        correction = [art.sentence(moves.reworded(q["solution"][1]))]
        for step in q["working"]:
            colour = "forest" if step["display"] == q["result"] else None
            correction.append(art.maths(step["display"], 13, colour))
        return label + "#v(5pt)" + row(art.student(q), "#v(4pt)".join(correction))
    if q.get("prompt") and not (q.get("context") or q.get("rational_equation")):
        # For parameter and error questions the internal solve can give
        # away a hidden parameter or solve a different task.
        return label + "#v(6pt)" + row(art.student(q), art.answer(q))

    equation, excluded, steps = journey(q)
    parts = [lead(label, art.maths(equation, 15))]
    if q.get("context"):
        meaning, _, conclusion = q["solution"][1].partition(". ")
        parts.insert(1, art.text(meaning + "."))
    if excluded:
        limits = ",  ".join("$x != %s$" % art.notation(x)[1:-1] for x in excluded)
        parts.append(lead("Keep denominators non-zero.", limits))
    previous = equation
    for number, (action, line) in enumerate(steps):
        extra = inside(previous, action) if number == 0 else None
        if extra:
            words, expanded, action = extra
            parts.append(step_row(words, "", expanded))
            rows = [(action, "", line)]
        else:
            rows = moves.step(previous, action, line)
        previous = line
        parts.extend(step_row(*each, final=each[2] == q["result"]) for each in rows)
    if q.get("context"):
        parts.append('#text(fill:forest)[%s]' % art.sentence(conclusion))
    elif q.get("rational_equation", {}).get("rejected") is not None:
        parts.append('#text(fill:rust)[%s]  %s' % (
            art.text(q["result"] + "."), art.sentence(q["solution"][1])))
    return "#v(8pt)".join(parts)


def source(sheet, stages=None):
    first, last = stages or (1, len(sheet["sections"]))
    if not 1 <= first <= last <= len(sheet["sections"]):
        raise ValueError("Invalid linear stage range")
    pages = []
    number = 1
    for stage, section in enumerate(sheet["sections"], 1):
        questions = section["questions"]
        if first <= stage <= last:
            title = 'LINEAR EQUATIONS    /    WORKED    ·    SET %s    /    STAGE %d' % (
                sheet["seed"] or "A", stage)
            heading = ('#text(10pt,fill:rust,weight:"bold")[%s]#v(7pt)'
                       '#text(19pt,fill:forest,weight:"bold")[%s]#v(12pt)'
                       % (art.text(title), art.text(section["title"])))
            # The longer reasoning prompts need the full column height.
            prose = all(q.get("prompt") and not q.get("context") for q in questions)
            padding = 6 if prose else (10 if stage >= 24 else 16)
            blocks = [
                '#block(width:100%%,breakable:false,stroke:(top:0.6pt+pale),'
                'inset:(y:%dpt))[%s]' % (padding, solution(q, number + i))
                for i, q in enumerate(questions)
            ]
            pages.append(heading + "\n".join(blocks))
        number += len(questions)
    return (paper.STYLE + '\n#set page(paper:"a4",margin:16mm)\n'
            + '#set text(size:11pt)\n' + "\n#pagebreak()\n".join(pages))

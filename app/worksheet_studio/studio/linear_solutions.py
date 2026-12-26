"""Linear v3 worked pages.

Role: present · Part of: worksheet_studio/linear · Pure
The sheet owns every equation and action. Never solve a replacement question.
"""
import re

from . import linear_paper as art
from . import paper


def cancel(side, factor):
    """Distribute the common multiplier over a sum of simple fractions."""
    pattern = r"(\(x [+-] \d+\)|x)/(\d+)|\d+"
    terms = re.split(r" ([+-]) (?!\d+\))", side)
    result = []
    for term in terms:
        if term in ("+", "-"):
            result.append(term)
            continue
        match = re.fullmatch(pattern, term)
        if not match:
            return f"{factor}({side})"
        if not match[1]:
            result.append(str(factor * int(term)))
            continue
        multiple, remainder = divmod(factor, int(match[2]))
        if remainder:
            return f"{factor}({side})"
        result.append(("" if multiple == 1 else str(multiple)) + match[1])
    return " ".join(result)


def intermediate(equation, action):
    """Show one operation before simplification, using the printed numbers."""
    if equation.count(" = ") != 1:
        return None
    left, right = equation.split(" = ")
    change = re.fullmatch(r"(Add|Subtract) (\d+x?|x) (?:to|from) both sides\.", action)
    if change:
        sign = "+" if change[1] == "Add" else "-"
        term = " " + sign + " " + change[2]
        return action, left + term + " = " + right + term, "Collect like terms."

    divide = re.fullmatch(r"Divide both sides by (-?\d+)\.", action)
    if divide:
        divisor = divide[1]
        if divisor.startswith("-"):
            divisor = "(" + divisor + ")"
        return action, f"({left})/{divisor} = ({right})/{divisor}", "Simplify."

    multiply = re.search(r"clear denominators by multiplying by (\d+)\.", action)
    if multiply:
        factor = multiply[1]
        instruction = f"Multiply every term by {factor}."
        sides = [f"{factor}({side})" for side in (left, right)]
        if equation.count("/") >= 2 and left.startswith("(x "):
            sides = [cancel(side, int(factor)) for side in (left, right)]
        return instruction, " = ".join(sides), "Simplify."

    if action == "Expand and collect where needed.":
        inner = re.search(r"(\d+)\(x ([+-]) (\d+)\)", left)
        if inner and left.count("(") == 2:
            scale, sign, constant = inner.groups()
            expanded = f"({scale}x {sign} {int(scale) * int(constant)})"
            return "Expand the inner bracket first.", equation.replace(inner[0], expanded, 1), "Expand and collect."
        subtraction = re.fullmatch(r"(\d+) - \(x ([+-]) (\d+)\)", left)
        if subtraction:
            sign = "-" if subtraction[2] == "+" else "+"
            return "Subtract both terms in the bracket.", (
                f"{subtraction[1]} - x {sign} {subtraction[3]} = {right}"), "Collect the constants."
    return None


def journey(question):
    excluded = question.get("rational_equation", {}).get("excluded", ())
    steps = [(step["action"], step["display"]) for step in question["working"]]
    return question["expression"], excluded, steps


def row(left, right):
    return '#grid(columns:(47%%, 1fr),gutter:10pt,[%s],[%s])' % (left, right)


def solution(q, number):
    label = '#text(fill:rust,weight:"bold")[Q%d]' % number
    if q["form"].startswith("algebra.linear_reason.") and q["form"].endswith("_error"):
        correction = [art.sentence(q["solution"][1])]
        for step in q["working"]:
            colour = "forest" if step["display"] == q["result"] else None
            correction.append(art.maths(step["display"], 13, colour))
        return label + "#v(5pt)" + row(art.student(q), "#v(4pt)".join(correction))
    if q.get("prompt") and not (q.get("context") or q.get("rational_equation")):
        # For parameter and error questions the internal solve can give
        # away a hidden parameter or solve a different task.
        return label + "#v(6pt)" + row(art.student(q), art.answer(q))

    equation, excluded, steps = journey(q)
    parts = [row(label, art.maths(equation, 15))]
    if q.get("context"):
        meaning, _, conclusion = q["solution"][1].partition(". ")
        parts.insert(1, art.text(meaning + "."))
    if excluded:
        limits = ",  ".join("$x != %s$" % art.notation(x)[1:-1] for x in excluded)
        parts.append(row("Keep denominators non-zero.", limits))
    previous = equation
    illustrated = False
    for action, line in steps:
        if not illustrated and not excluded and not q.get("context"):
            extra = intermediate(previous, action)
            if extra:
                instruction, expanded, action = extra
                parts.append(row(art.text(instruction), art.maths(expanded, 12)))
                illustrated = True
        previous = line
        colour = "forest" if line == q["result"] else None
        parts.append(row(art.text(action), art.maths(line, 13, colour)))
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

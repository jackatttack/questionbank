"""Mathematical presentation for the Linear equations teaching ladder.

Role: present · Part of: worksheet_studio/linear · Pure

The student renderer consumes only the projected question fields.
The answer renderer may use the private mathematical working.
"""

import json
import re

from questionbank import equation_moves


# ---- Mathematical notation --------------------------------------------


def text(value):
    return "#" + json.dumps(str(value), ensure_ascii=False)


def notation(source):
    """Translate the restricted equation notation into Typst mathematics."""
    source = str(source).strip()
    if not re.fullmatch(r"[0-9xkab(),. +*/=\-]+", source):
        raise ValueError("Unsupported linear notation: " + source)

    source = source.replace("*", " ")
    source = re.sub(
        r"(\([^()]+\)|\d+|x)/(\([^()]+\)|x)(?![a-z0-9])",
        lambda match: "frac(%s, %s) " % (
            match.group(1).strip("()"),
            match.group(2).strip("()"),
        ),
        source,
    )
    source = re.sub(r"(?<=[xkab])(?=[xkab(])", " ", source)

    source = re.sub(
        r"\((\d+) \+ (\d+)/(\d+)\)(?=\s*x)",
        lambda match: "%s frac(%s, %s) "
        % (match.group(1), match.group(2), match.group(3)),
        source,
    )

    source = re.sub(
        r"\(([^()]+)\)/(\d+)",
        lambda match: "frac(%s, %s) "
        % (match.group(1), match.group(2)),
        source,
    )

    source = re.sub(
        r"(\d+|x)/(\d+)",
        lambda match: "frac(%s, %s) "
        % (match.group(1), match.group(2)),
        source,
    )

    if "/" in source:
        raise ValueError("Unrecognised fraction: " + source)

    return "$" + source.strip() + "$"


def maths(source, size=16, colour=None):
    options = "%dpt" % size
    if colour:
        options += ",fill:" + colour
    return "#text(%s)[%s]" % (options, notation(source))


def sentence(source):
    """Typeset short equations embedded in authored explanatory prose."""
    source = str(source)
    pattern = (
        r"(\b(?:x|k) = -?\d+(?:/\d+)?"
        r"|\b\d+x [+-] \d+ = -?\d+(?:/\d+)?"
        r"|\b\d+x = -?\d+(?:/\d+)?)"
    )
    pieces = re.split(pattern, source)
    return "".join(
        notation(part) if index % 2 else text(part)
        for index, part in enumerate(pieces)
        if part
    )


# ---- Student questions -------------------------------------------------


def student(item, screen=False):
    if "prompt" not in item:
        expression = item["display"]
        size = 15 if screen and len(expression) > 28 else 16
        return maths(expression, size)

    prompt = item["prompt"]
    if len(prompt) == 1:
        return sentence(prompt[0])

    if len(prompt) != 3:
        raise ValueError("Unexpected Linear equations prompt")

    opening, expression, instruction = prompt
    mistake = "A student starts with "
    comparison = "Consider the equation "

    if opening.startswith(mistake):
        original = opening[len(mistake):].rstrip(".")
        return (
            text("A student starts with")
            + "#v(5pt)"
            + maths(original, 15)
            + "#v(7pt)"
            + "#text(10pt,fill:rust,weight:\"bold\")[THEIR NEXT LINE]"
            + "#v(4pt)"
            + maths(expression, 15)
            + "#v(6pt)"
            + text("Explain the mistake and solve the original equation.")
        )

    if opening.startswith(comparison):
        original = opening[len(comparison):].rstrip(".")
        return (
            text("Compare these two equations.")
            + "#v(6pt)"
            + maths(original, 15)
            + "#v(7pt)"
            + maths(expression, 15)
            + "#v(6pt)"
            + text("Do they have exactly the same solution? Justify your answer.")
        )

    return (
        sentence(opening)
        + "#v(6pt)"
        + maths(expression, 16)
        + "#v(6pt)"
        + sentence(instruction)
    )


# ---- Teacher key -------------------------------------------------------


def answer(item):
    if "rational_equation" in item:
        record = item["rational_equation"]
        parts = []
        if record["excluded"]:
            restrictions = [
                "$x != %s$" % notation(value)[1:-1]
                for value in record["excluded"]
            ]
            parts.append(
                '#text(11pt,fill:rust)['
                + text("Restrictions  ")
                + ",  ".join(restrictions)
                + "]#v(5pt)"
            )

        for step in item["working"]:
            expression = step["display"]
            if expression != item["result"]:
                parts.append(maths(expression, 12))
                parts.append("#v(4pt)")

        if record["rejected"] is not None:
            parts.append(
                '#text(13pt,weight:"bold",fill:forest)['
                + text("No solution")
                + "]#v(5pt)"
                + sentence(item["solution"][1])
            )
        else:
            parts.append(maths(item["result"], 14, "forest"))

        return "".join(parts)
    if item.get("context"):
        return (
            "#text(14pt,weight:\"bold\",fill:forest)["
            + text(item["result"])
            + "]#v(5pt)"
            + maths(item["expression"], 13)
            + "#v(5pt)"
            + sentence(item["solution"][1])
        )

    if "solution" in item:
        result, explanation = item["solution"]
        if item.get("answer_kind") == "text":
            final = "#text(14pt,weight:\"bold\",fill:forest)[" + text(result) + "]"
        else:
            final = maths(result, 14, "forest")

        if "same_solution" in item:
            final = (
                "#text(13pt,weight:\"bold\",fill:forest)["
                + text("Yes" if item["same_solution"] else "No")
                + "]#v(4pt)"
                + final
            )

        return final + "#v(5pt)" + sentence(
            equation_moves.reworded(explanation))

    steps = item.get("working", [])
    final = item["result"]
    intermediate = [
        step["display"] for step in steps
        if step["display"] != final
    ]

    parts = []
    for expression in intermediate:
        parts.append(maths(expression, 12))
        parts.append("#v(4pt)")
    parts.append(maths(final, 14, "forest"))
    return "".join(parts)


def body(item, key=False, screen=False):
    if key:
        return answer(item)
    return student(item, screen)
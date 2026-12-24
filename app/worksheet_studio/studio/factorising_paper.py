"""Presentation of connected Factorising questions.

Role: present · Part of: worksheet_studio/factorising · Pure
"""

import re
from . import paper


def convert(source):
    if not re.fullmatch(
        r"[0-9xyabknsqrt(),. +*/=²³⁴!>\-]+",
        source,
    ):
        raise ValueError("Unsupported notation: " + source)

    source = source.replace("²", "^2")
    source = source.replace("³", "^3")
    source = source.replace("⁴", "^4")

    source = re.sub(
        r"(?<=[xyabkn])(?=[xyabkn(])",
        " ",
        source,
    )

    source = re.sub(
        r"(?<=\d)(?=sqrt\()",
        " ",
        source,
    )

    if "/" in source:
        source = re.sub(
            r"(\([^()]+\)|[xy])/(\([^()]+\))",
            lambda m: "frac(%s, %s)" % (
                m.group(1).strip("()"),
                m.group(2).strip("()"),
            ),
            source,
        )

        if "/" in source:
            raise ValueError("Unsupported fraction: " + source)

    return source


def maths(value, size=14, colour=None):
    options = "%dpt" % size

    if colour:
        options += ",fill:" + colour

    return "#text(%s)[$%s$]" % (
        options,
        convert(value),
    )


def student(item, screen=False):
    prompt = item["prompt"]

    if len(prompt) == 1:
        return paper.text(prompt[0])

    opening, expression, instruction = prompt
    gap = "#v(6pt)" if screen else "#v(3pt)"

    return (
        paper.text(opening)
        + gap
        + maths(expression, 15 if screen else 16)
        + gap
        + paper.text(instruction)
    )


def answer(item):
    parts = []
    steps = item["teaching_steps"]

    for index, (kind, value) in enumerate(steps):
        final = index == len(steps) - 1

        if kind == "math":
            parts.append(
                maths(
                    value,
                    12,
                    "forest" if final else None,
                )
            )
        elif kind == "text":
            parts.append(
                "#text(10pt,fill:forest)["
                + paper.text(value)
                + "]"
            )
        elif kind == "fraction":
            parts.append(
                "#text(12pt)[$frac(%s, %s)$]"
                % (convert(value[0]), convert(value[1]))
            )
        else:
            raise ValueError("Unknown working step")

    return "#v(4pt)\n".join(parts)


def body(item, key=False, screen=False):
    if key:
        return answer(item)

    return student(item, screen)
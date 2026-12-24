"""Detailed mathematical teaching reference for Expanding v2.

Role: present · Part of: worksheet_studio/expanding · Pure
"""

from . import paper
from . import expanding_print as art
from .expanding_paper import domain_note


# ---- Layout settings -------------------------------------------------

SPLIT_STAGES = {
    2, 6, 7, 11, 12, 13, 14, 15, 16, 17, 18,
    19, 20, 21, 22, 23, 24,
}


def page_groups(sheet):
    pages = []

    for stage, group in enumerate(sheet["sections"], 1):
        rows = group["questions"]

        if len(rows) != 4:
            raise ValueError("Expected four questions per stage")

        density = sum(len(q["teaching_steps"]) for q in rows)

        if stage == 23:
            pages.extend([
                (stage, group, 0, rows[:1]),
                (stage, group, 1, rows[1:2]),
                (stage, group, 2, rows[2:]),
            ])

        elif stage == 25:
            pages.extend([
                (stage, group, 0, rows[:2]),
                (stage, group, 2, rows[2:3]),
                (stage, group, 3, rows[3:]),
            ])

        elif stage in SPLIT_STAGES or density > 24:
            pages.extend([
                (stage, group, 0, rows[:2]),
                (stage, group, 2, rows[2:]),
            ])

        else:
            pages.append((stage, group, 0, rows))

    return pages


def solution(q, number, wide=False):
    steps = list(q["teaching_steps"])

    if (
        steps
        and steps[-1]["kind"] == "math"
        and steps[-1]["value"].strip() == q["result"].strip()
    ):
        steps.pop()

    size = 11 if wide else 10
    math_size = 13 if wide else 11

    parts = [
        "[#block(width:100%,breakable:false)[",
        '#text(12pt,weight:"bold",fill:rust)[Q%d]' % number,
        "#v(6pt)",
        art.prompt(q, 12 if wide else 11),
    ]

    public = q.get("figure")
    explanation = q.get("explanation_figure")

    paired_volume = (
        wide
        and public
        and explanation
        and public["drawing"]["shape"] == "cuboid"
    )

    if paired_volume:
        parts.extend([
            "#v(12pt)",
            "#grid(columns:(1fr,1fr),column-gutter:18pt,",
            "[#align(center)[",
            '#text(10pt,fill:forest,weight:"bold")[Cuboid]',
            "#v(8pt)",
            art.render(public["drawing"], 215),
            "]],",
            "[#align(center)[",
            '#text(10pt,fill:forest,weight:"bold")'
            '[Base area × height]',
            "#v(8pt)",
            art.render(explanation, 215),
            "]])",
            "#v(7pt)",
            domain_note(q),
        ])

    if public and not paired_volume:
        drawing = public["drawing"]
        shape = drawing["shape"]

        if shape not in ("multiplication_grid", "area_partition"):
            width = 160 if shape == "cutout" else 195

            parts.extend([
                "#v(7pt)",
                "#align(center)[%s]" % art.render(drawing, width),
            ])

            note = domain_note(q)

            if note:
                parts.extend(["#v(4pt)", note])

    if explanation and not paired_volume:
        parts.extend([
            "#v(8pt)",
            "#align(center)[%s]"
            % art.render(explanation, 220 if wide else 200),
        ])

    parts.extend([
        "#v(9pt)",
        "#line(length:100%,stroke:0.55pt+pale)",
        "#v(8pt)",
    ])

    for step in steps:
        value = step["value"]

        if step["kind"] == "math":
            actual = math_size

            if not wide and len(value) > 42:
                actual = 10

            parts.append(art.maths(value, actual))
        elif step["kind"] == "text":
            parts.append(art.prose(value, size))
        else:
            raise ValueError("Unknown teaching step")

        parts.append("#v(3pt)")

    parts.extend([
        "#v(5pt)",
        '#block(width:100%,inset:7pt,'
        'fill:rgb("#edf4ed"),radius:4pt)[',
        art.answer(q, 12 if wide else 11),
        "]",
        "]]",
    ])

    return "\n".join(parts)


def source(sheet):
    if (
        sheet["ladder"] != "expanding.full"
        or sheet["version"] != 2
    ):
        raise ValueError("Expected Expanding v2")

    parts = [
        paper.STYLE,
        """
#set page(
 paper:"a4",
 margin:(x:15mm,top:15mm,bottom:17mm),
 fill:cream,
 footer:context [
  #set text(size:9pt,fill:forest)
  Expanding brackets   ·   Worked solutions
  #h(1fr)
  #counter(page).display("1 / 1",both:true)
 ],
)
#set par(leading:3pt)
""",
    ]

    for index, data in enumerate(page_groups(sheet)):
        stage, group, offset, rows = data

        if index:
            parts.append("#pagebreak()")

        first = (stage-1)*4+offset+1
        last = first+len(rows)-1

        label = (
            "Q%d" % first
            if first == last
            else "Q%d–%d" % (first, last)
        )

        parts.extend([
            '#text(9pt,fill:rust,weight:"bold")['
            'QUESTIONBANK   /   WORKED SOLUTIONS'
            '#h(1fr)SET %s   /   %s]'
            % (sheet["seed"] or "A", label),
            "#v(7pt)",
            "#line(length:100%,stroke:1pt+forest)",
            "#v(9pt)",
            '#text(21pt,fill:forest,weight:"bold")'
            '[Expanding brackets]',
            "#v(6pt)",
            '#text(14pt,fill:forest,weight:"bold")[%02d   %s]'
            % (
                stage,
                art.text(
                    group["title"]
                    + (" · continued" if offset else "")
                ),
            ),
            "#v(17pt)",
        ])

        wide = len(rows) == 1

        cells = [
            solution(q, first+i, wide)
            for i, q in enumerate(rows)
        ]

        parts.append(
            "#grid(columns:%d,column-gutter:23pt,"
            "row-gutter:22pt,\n%s)"
            % (1 if wide else 2, ",\n".join(cells))
        )

    return "\n".join(parts)
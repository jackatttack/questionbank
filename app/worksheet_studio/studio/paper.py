"""Shared Typst rendering for teaching ladders, practice papers and keys.

Role: present · Part of: worksheet_studio/paper · Pure

Each supported ladder edition declares its own page starts and instructions.
QuestionBank supplies the mathematics and preferred working space.
"""

import json
import re
from questionbank import ladders, spacing

# ---- Paper settings (editable) ----------------------------------------

EDITIONS = {
    ("linear.full", 1): {
        "practice": {
            0: "Solve each equation. Show your working where appropriate.",
            3: "Solve each equation unless instructed otherwise.",
            5: "Solve each equation. Pay attention to the order of operations.",
            8: "Solve for x. Give exact answers unless instructed otherwise.",
            10: "Expand brackets where necessary and solve each equation.",
            12: "Show each stage of your working.",
            14: "Solve each equation. Give fractional answers in their simplest form.",
            16: "Form and solve an equation for each problem.",
            17: "Define your unknown and form an equation.",
            18: "Form an equation and interpret your answer in context.",
            19: "Identify each mistake and explain how to correct it.",
            20: "Give mathematical reasons for your conclusions.",
            21: "Show your reasoning clearly.",
        },
        "answers": (0, 4, 8, 12, 16, 18, 20),
    },
    ("expanding.full", 1): {
        "practice": {
            0: "Expand each expression.",
            4: "Expand and simplify.",
            8: "Give reasons and show your working.",
            9: "Give reasons and show your working.",
        },
        "answers": (0, 8),
    },
    ("factorising.full", 1): {
        "practice": {
            0: "Factorise each expression fully unless instructed otherwise.",
            3: "Factorise each quadratic fully.",
            5: "Factorise fully. Explain your reasoning where requested.",
            6: "Show your working and give exact answers.",
            7: "Higher tier. Factorise each expression fully.",
            10: "Higher tier. Show your reasoning and factorise fully where appropriate.",
        },
        "answers": (0, 5, 7),
    },
}
EDITIONS[("linear.full", 2)] = {
    "practice": {
        **EDITIONS[("linear.full", 1)]["practice"],
        22: "Higher tier. Solve each equation and state any excluded values.",
        23: "Higher tier. Clear the denominators and check your answers.",
    },
    "answers": (0, 4, 8, 11, 14, 16, 17, 18, 20, 22, 23),
}
EDITIONS[("circle.theorems", 1)] = {
    "renderer": "circle_paper",
    "practice": tuple(range(28)),
    "answers": tuple(range(0, 28, 3)),
}
EDITIONS[("circle.tangents", 1)] = {
    "renderer": "circle_paper",
    "practice": tuple(range(24)),
    "answers": tuple(range(0, 24, 3)),
}
EDITIONS[("circle.connected", 1)] = {
    "renderer": "circle_paper",
    "practice": tuple(range(20)),
    "answers": tuple(range(0, 20, 3)),
}
EDITIONS[("simultaneous.linear", 1)] = {
    "renderer": "simultaneous_paper",
    "practice": tuple(range(40)),
    "answers": tuple(range(0, 40, 3)),
}
EDITIONS[("quadratics.connected", 1)] = {
    "renderer": "quadratics_paper",
    "practice": tuple(range(16)),
    "answers": tuple(range(0, 16, 3)),
}
EDITIONS[("quadratics.connected", 2)] = {
    "renderer": "quadratics_paper",
    "practice": tuple(range(17)),
    "answers": tuple(range(0, 17, 3)),
}
EDITIONS[("quadratics.square", 1)] = {
    "renderer": "quadratics_paper",
    "practice": tuple(range(29)),
    "answers": tuple(range(0, 29, 3)),
}
EDITIONS[("quadratics.formula", 1)] = {
    "renderer": "quadratics_paper",
    "practice": tuple(range(16)),
    "answers": tuple(range(0, 16, 3)),
}
EDITIONS[("quadratics.graphs", 1)] = {
    "renderer": "quadratics_paper",
    "practice": tuple(range(28)),
    "answers": tuple(range(0, 28, 3)),
}
EDITIONS[("quadratics.solving", 1)] = {
    "renderer": "quadratics_paper",
    "practice": tuple(range(24)),
    "answers": tuple(range(0, 24, 3)),
}
EDITIONS[("quadratics.factorising", 1)] = {
    "renderer": "quadratics_paper",
    "practice": tuple(range(30)),
    "answers": tuple(range(0, 30, 3)),
}
EDITIONS[("angles.foundations", 1)] = {
    "renderer": "angles_paper",
    "practice": tuple(range(18)),
    "answers": tuple(range(0, 18, 3)),
}
EDITIONS[("angles.parallel", 1)] = {
    "renderer": "angles_paper",
    "practice": tuple(range(20)),
    "answers": tuple(range(0, 20, 3)),
}
EDITIONS[("angles.triangles", 1)] = {
    "renderer": "angles_paper",
    "practice": tuple(range(18)),
    "answers": tuple(range(0, 18, 3)),
}
EDITIONS[("angles.polygons", 1)] = {
    "renderer": "angles_paper",
    "practice": tuple(range(18)),
    "answers": tuple(range(0, 18, 3)),
}
EDITIONS[("angles.polygons", 2)] = {
    "renderer": "angles_paper",
    "practice": tuple(range(19)),
    "answers": tuple(range(0, 19, 3)),
}
EDITIONS[("angles.connected", 1)] = {
    "renderer": "angles_paper",
    "practice": tuple(range(17)),
    "answers": tuple(range(0, 17, 3)),
}
EDITIONS[("pythagoras.full", 1)] = {
    "renderer": "pythagoras_paper",
    "practice": tuple(range(28)),
    "answers": tuple(range(0, 28, 3)),
}
EDITIONS[("pythagoras.full", 2)] = {
    "renderer": "pythagoras_paper",
    "practice": tuple(range(29)),
    "answers": tuple(range(0, 29, 3)),
}
EDITIONS[("bearings.full", 1)] = {
    "renderer": "bearings_paper",
    "practice": tuple(range(28)),
    "answers": tuple(range(0, 28, 3)),
}
EDITIONS[("indices.full", 1)] = {
    "renderer": "indices_paper",
    "practice": tuple(range(30)),
    "answers": tuple(range(0, 30, 3)),
}
EDITIONS[("indices.full", 2)] = {
    "renderer": "indices_paper",
    "practice": tuple(range(31)),
    "answers": tuple(range(0, 31, 3)),
}

EDITIONS[("averages.full", 1)] = {        # all 28 stages
    "renderer": "averages_paper",
    "practice": tuple(range(28)),
    "answers": tuple(range(0, 28, 3)),
}
EDITIONS[("probability.trees", 1)] = {
    "renderer": "trees_paper",
    "practice": tuple(range(28)),
    "answers": tuple(range(28)),
}
EDITIONS[("probability.foundations", 1)] = {
    "renderer": "probability_paper",
    "practice": tuple(range(26)),
    "answers": tuple(range(0, 26, 3)),
}
EDITIONS[("statistics.cumulative", 1)] = {
    "renderer": "cumulative_paper",
    "practice": tuple(range(14)),
    "answers": tuple(range(0, 14, 3)),
}
EDITIONS[("statistics.box", 1)] = {
    "renderer": "box_paper",
    "practice": tuple(range(14)),
    "answers": tuple(range(0, 14, 3)),
}
EDITIONS[("statistics.histogram", 1)] = {
    "renderer": "histogram_paper",
    "practice": tuple(range(16)),
    "answers": tuple(range(0, 16, 3)),
}
EDITIONS[("statistics.scatter", 1)] = {
    "renderer": "scatter_paper",
    "practice": tuple(range(14)),
    "answers": tuple(range(0, 14, 3)),
}
EDITIONS[("statistics.sampling", 1)] = {
    "renderer": "sampling_paper",
    "practice": tuple(range(14)),
    "answers": tuple(range(0, 14, 3)),
}
EDITIONS[("statistics.pie", 1)] = {
    "renderer": "pie_paper",
    "practice": tuple(range(14)),
    "answers": tuple(range(0, 14, 3)),
}
EDITIONS[("statistics.tables", 1)] = {
    "renderer": "tables_paper",
    "practice": tuple(range(14)),
    "answers": tuple(range(0, 14, 3)),
}
EDITIONS[("statistics.displays", 1)] = {
    "renderer": "displays_paper",
    "practice": tuple(range(14)),
    "answers": tuple(range(0, 14, 3)),
}
EDITIONS[("inequalities.full", 1)] = {
    "renderer": "inequalities_paper",
    "practice": tuple(range(32)),
    "answers": tuple(range(0, 32, 3)),
}
EDITIONS[("inequalities.full", 2)] = {
    "renderer": "inequalities_paper",
    "practice": tuple(range(33)),
    "answers": tuple(range(0, 33, 3)),
}
EDITIONS[("sequences.full", 1)] = {
    "renderer": "sequences_paper",
    "practice": tuple(range(32)),
    "answers": tuple(range(0, 32, 3)),
}
EDITIONS[("similarity.full", 1)] = {
    "renderer": "similarity_paper",
    "practice": tuple(range(40)),
    "answers": tuple(range(0, 40, 3)),
}
EDITIONS[("transformation.moves", 1)] = {
    "renderer": "moves_paper",
    "practice": tuple(range(24)),
    "answers": tuple(range(0, 24, 3)),
}
EDITIONS[("transformation.turn", 1)] = {
    "renderer": "turn_paper",
    "practice": tuple(range(24)),
    "answers": tuple(range(0, 24, 3)),
}
EDITIONS[("transformation.scale", 1)] = {
    "renderer": "scale_paper",
    "practice": tuple(range(28)),
    "answers": tuple(range(0, 28, 3)),
}
EDITIONS[("transformation.combine", 1)] = {
    "renderer": "combine_paper",
    "practice": tuple(range(16)),
    "answers": tuple(range(0, 16, 3)),
}
EDITIONS[("trigonometry.exact", 1)] = {
    "renderer": "exact_trig_paper",
    "practice": tuple(range(25)),
    "answers": tuple(range(0, 25, 3)),
}
EDITIONS[("vector.full", 1)] = {
    "renderer": "vector_paper",
    "practice": tuple(range(32)),
    "answers": tuple(range(0, 32, 3)),
}
EDITIONS[("percentages.full", 1)] = {
    "renderer": "percentages_paper",
    "practice": tuple(range(36)),
    "answers": tuple(range(0, 36, 3)),
}
EDITIONS[("standard_form.full", 1)] = {
    "renderer": "standard_form_paper",
    "practice": tuple(range(76)),
    "answers": tuple(range(0, 76, 3)),
}
EDITIONS[("standard_form.full", 2)] = {
    "renderer": "standard_form_paper",
    "practice": tuple(range(72)),
    "answers": tuple(range(0, 72, 3)),
}
EDITIONS[("factors.full", 1)] = {         # all 30 stages
    "renderer": "factors_paper",
    "practice": tuple(range(30)),
    "answers": tuple(range(0, 30, 3)),
}
EDITIONS[("trigonometry.connected", 1)] = {
    "renderer": "trig_connected_paper",
    "practice": tuple(range(16)),
    "answers": tuple(range(0, 16, 3)),
}
EDITIONS[("trigonometry.cosine", 1)] = {
    "renderer": "trig_cosine_paper",
    "practice": tuple(range(28)),
    "answers": tuple(range(0, 28, 3)),
}
EDITIONS[("area.circles", 1)] = {
    "renderer": "circle_area_paper",
    "practice": tuple(range(20)),
    "answers": tuple(range(0, 20, 3)),
}
EDITIONS[("trigonometry.sine", 1)] = {
    "renderer": "trig_sine_paper",
    "practice": tuple(range(27)),
    "answers": tuple(range(0, 27, 3)),
}
EDITIONS[("trigonometry.sine", 2)] = {
    "renderer": "trig_sine_paper",
    "practice": tuple(range(21)),
    "answers": tuple(range(0, 21, 3)),
}
EDITIONS[("number.mixed", 1)] = {
    "renderer": "mixed_paper",
    "practice": tuple(range(18)),
    "answers": tuple(range(0, 18, 3)),
}
EDITIONS[("trigonometry.area", 1)] = {
    "renderer": "trig_area_paper",
    "practice": tuple(range(20)),
    "answers": tuple(range(0, 20, 3)),
}
EDITIONS[("trigonometry.right", 1)] = {
    "renderer": "trig_paper",
    "practice": tuple(range(34)),
    "answers": tuple(range(34)),
}
EDITIONS[("straight_lines.full", 2)] = {
    "renderer": "straight_lines_paper",
    "practice": tuple(range(44)),
    "answers": tuple(range(0, 44, 3)),
}
EDITIONS[("straight_lines.full", 1)] = {
    "renderer": "straight_lines_paper",
    "practice": tuple(range(26)),
    "answers": tuple(range(0, 26, 3)),
}
EDITIONS[("simplifying.full", 2)] = {
    "renderer": "simplifying_paper",
    "practice": tuple(range(40)),
    "answers": tuple(range(0, 40, 3)),
}
EDITIONS[("surds.full", 2)] = {
    "renderer": "surds_paper",
    "practice": tuple(range(24)),
    "answers": tuple(range(0, 24, 3)),
}
EDITIONS[("surds.full", 1)] = {
    "renderer": "surds_paper",
    "practice": tuple(range(16)),
    "answers": tuple(range(0, 16, 3)),
}
EDITIONS[("perimeter.linear", 1)] = {
    "renderer": "perimeter_paper",
    "practice": tuple(range(12)),
    "answers": tuple(range(12)),
}
EDITIONS[("factorising.full", 2)] = {
    "practice": {
        0: "Factorise each expression fully unless instructed otherwise.",
        3: "Factorise each quadratic fully.",
        5: "Factorise fully. Explain your reasoning where requested.",
        6: "Show your working and give exact answers.",
        7: "Factorise fully unless instructed otherwise.",
        9: "Higher tier. Factorise each expression fully.",
        12: "Show your reasoning and factorise fully where appropriate.",
        13: "Factorise each expression fully.",
        14: "Show your working and give exact answers.",
        15: "Optional challenge. Give clear mathematical arguments.",
    },
    "answers": (0, 5, 7, 9, 12, 14, 15),
}
EDITIONS[("factorising.full", 3)] = {
    "practice": {
        0: "Take out the common factor. The same idea works with letters.",
        1: "Expand, then reverse it: factorising undoes expanding.",
        2: "Factorise each expression. Check by expanding your answer.",
        3: "Factorise fully: take out the highest common factor.",
        4: "Factorise fully. A letter can be a common factor too.",
        5: "Factorise each expression fully.",
        7: "Expand to check each answer. Factorise fully.",
        8: "Factorise each quadratic fully.",
        10: "Factorise fully. Explain your reasoning where requested.",
        11: "Show your working and give exact answers.",
        12: "Factorise fully unless instructed otherwise.",
        14: "Higher tier. Factorise each expression fully.",
        17: "Show your reasoning and factorise fully where appropriate.",
        18: "Factorise each expression fully.",
        19: "Show your working and give exact answers.",
        20: "Optional challenge. Give clear mathematical arguments.",
    },
    "answers": (0, 3, 5, 7, 10, 12, 14, 17, 19, 20),
}
# First stage (0-based) printed with the connected Factorising worked answers.
FACTOR_CONNECTED = {
    ("factorising.full", 2): 14,
    ("factorising.full", 3): 19,
}
EDITIONS[("fractions.full", 1)] = {
    "renderer": "fraction_paper",
    "practice": tuple(range(45)),
    "answers": tuple(range(0, 45, 3)),
}
EDITIONS[("ratio.full", 1)] = {
    "renderer": "ratio_paper",
    "practice": tuple(range(80)),
    "answers": tuple(range(0, 80, 3)),
}
for _edition, _renderer, _stages in (
        (("trigonometry.right", 2), "trig_paper", 22),
        (("simplifying.full", 3), "simplifying_paper", 26),
        (("simultaneous.linear", 2), "simultaneous_paper", 32),
        (("standard_form.writing", 1), "standard_form_paper", 34),
        (("standard_form.calculating", 1), "standard_form_paper", 25),
        (("standard_form.problems", 1), "standard_form_paper", 13),
        (("fractions.understanding", 1), "fraction_paper", 17),
        (("fractions.calculating", 1), "fraction_paper", 17),
        (("fractions.problems", 1), "fraction_paper", 11),
        (("straight_lines.equations", 1), "straight_lines_paper", 29),
        (("straight_lines.perpendicular", 1), "straight_lines_paper", 14),
        (("similarity.lengths", 1), "similarity_paper", 19),
        (("similarity.volumes", 1), "similarity_paper", 21)):
    EDITIONS[_edition] = {
        "renderer": _renderer,
        "practice": tuple(range(_stages)),
        "answers": tuple(range(0, _stages, 3)),
    }
for _key, _stages in (("ratio.sharing", 31), ("proportion.full", 29),
                      ("ratio.problems", 16)):
    EDITIONS[(_key, 1)] = {
        "renderer": "ratio_family_paper",
        "practice": tuple(range(_stages)),
        "answers": tuple(range(0, _stages, 3)),
    }
EDITIONS[("simplifying.full", 1)] = {
    "renderer": "simplifying_paper",
    "practice": tuple(range(13)),
    "answers": tuple(range(0, 13, 3)),
}
EDITIONS[("substitution.full", 2)] = {
    "renderer": "substitution_paper",
    "practice": tuple(range(32)),
    "answers": tuple(range(0, 32, 3)),
}
EDITIONS[("substitution.full", 1)] = {
    "renderer": "substitution_paper",
    "practice": tuple(range(12)),
    "answers": tuple(range(0, 12, 3)),
}
EDITIONS[("formulae.full", 2)] = {
    "renderer": "formulae_paper",
    "practice": tuple(range(28)),
    "answers": tuple(range(0, 28, 3)),
}
EDITIONS[("formulae.full", 1)] = {
    "renderer": "formulae_paper",
    "practice": tuple(range(18)),
    "answers": tuple(range(0, 18, 3)),
}
EDITIONS[("algebraic_fractions.full", 2)] = {
    "renderer": "algebraic_fractions_paper",
    "practice": tuple(range(31)),
    "answers": tuple(range(0, 31, 3)),
}
EDITIONS[("algebraic_fractions.full", 3)] = {
    "renderer": "algebraic_fractions_paper",
    "practice": tuple(range(32)),
    "answers": tuple(range(0, 32, 3)),
}
EDITIONS[("algebraic_fractions.full", 1)] = {
    "renderer": "algebraic_fractions_paper",
    "practice": tuple(range(16)),
    "answers": tuple(range(0, 16, 3)),
}
EDITIONS[("expanding.full", 2)] = {
    "renderer": "expanding_paper",
    "practice": tuple(range(25)),
    "answers": tuple(range(0, 25, 3)),
}
EDITIONS[("linear.full", 3)] = {
    "practice": {
        0: "Solve each equation. Show your working where appropriate.",
        3: "Solve each equation unless instructed otherwise.",
        5: "Solve each equation. Pay attention to the order of operations.",
        7: "Solve each equation. Get the x terms together first.",
        9: "Solve for x. Give exact answers unless instructed otherwise.",
        11: "Expand brackets where necessary and solve each equation.",
        13: "Show each stage of your working.",
        15: "Solve each equation. Give fractional answers in their simplest form.",
        17: "Form and solve an equation for each problem.",
        18: "Define your unknown and form an equation.",
        19: "Form an equation and interpret your answer in context.",
        20: "Identify each mistake and explain how to correct it.",
        21: "Give mathematical reasons for your conclusions.",
        22: "Higher tier. Show your reasoning clearly.",
        23: "Higher tier. Solve each equation and state any excluded values.",
        24: "Higher tier. Clear the denominators and check your answers.",
    },
    "answers": (0, 4, 7, 9, 12, 15, 17, 18, 19, 21, 22, 23, 24),
}
STYLE = r"""
#let forest = rgb("#174e42")
#let rust = rgb("#a54930")
#let cream = rgb("#fffef8")
#let pale = rgb("#cbd8ce")
#set text(font: "Libertinus Serif", size: 12pt, fill: rgb("#202e2b"))
#show math.equation: set text(font: "New Computer Modern Math")
#set par(leading: 4pt)
#set block(spacing: 0pt)
#let work(n) = block(width:100%, height:if n == 2 {36pt} else {n * 13pt}, fill: tiling(size:(12pt,12pt))[
 #place(dx:5pt,dy:5pt,circle(radius:0.65pt,fill:pale))
])
#let drawing(top, side, cut: none) = block(width:142pt,height:90pt)[
 #place(dx:10pt,dy:0pt,box(width:80pt,align(center,top)))
 #place(dx:10pt,dy:18pt, rect(width:if cut == none {80pt} else {64pt},height:if cut == none {42pt} else {64pt},stroke:1pt + forest,fill:rgb("#dcebe1")))
 #place(dx:if cut == none {96pt} else {80pt},dy:35pt,side)
 #if cut != none {
   place(dx:10pt,dy:60pt,rect(width:22pt,height:22pt,stroke:1pt + forest,fill:cream))
   place(dx:15pt,dy:63pt,cut)
 }
]
"""


def text(t):
    # A word joiner after a slash between characters keeps units such as
    # km/h, g/cm³ and x/y on one line.
    t = re.sub(r"(?<=[A-Za-z0-9²³])/(?=[A-Za-z0-9(])", "/\u2060", t)
    return "#" + json.dumps(t, ensure_ascii=False)


def algebra(t):
    """Translate the small algebra notation used by QuestionBank."""
    if not re.fullmatch(r"[0-9xyabk(), +²³⁴≡=×\-]+", t):
        raise ValueError("Unsupported algebra notation: " + t)
    t = re.sub(r"(?<=[xyabk])(?=[xyabk(])", " ", t)
    t = t.replace("²", "^2").replace("³", "^3").replace("⁴", "^4")
    t = re.sub(r"(\^[234])(?=[xyabk])", r"\1 ", t)
    t = t.replace("≡", " equiv ").replace("×", " times ")
    return "$" + t + "$"


def prose(t):
    # Keep a complete length together even at the edge of a column.
    parts = re.split(r"(\(x [+-] \d+\) cm|\bx cm\b)", t)
    return "".join(
        text(v) if i % 2 == 0 else "#box[" + algebra(v[:-3]) + "~cm]"
        for i, v in enumerate(parts)
    )


def body(q, key, screen=False):
    if key:
        if "solution" in q:
            a, b = q["solution"]
            return "#text(14pt)[" + algebra(a) + "]#v(5pt)" + text(b)
        return "#text(14pt)[" + algebra(q["result"]) + "]"
    if "prompt" not in q:
        return "#text(16pt)[" + algebra(q["display"]) + "]"
    p = q["prompt"]
    if "figure" in q:
        f = q["figure"]
        if f["kind"] == "rectangle":
            a, b = f["sides"]
            diagram = "#drawing([%s],[%s])" % (algebra(a), algebra(b))
        elif f["kind"] == "cutout":
            a = algebra(f["outer"])
            diagram = "#drawing([%s],[%s],cut:[%s])" % (a, a, algebra(str(f["inner"])))
        else:
            raise ValueError(f["kind"])
        if screen:
            return prose(" ".join(p)) + "#v(8pt)#align(center)[" + diagram + "]"
        return "#grid(columns:(1fr,142pt),gutter:10pt,[%s],[%s])" % (
            prose(" ".join(p)),
            diagram,
        )
    if "shapes" in q:
        return prose(" ".join(p))
    a, b, c = p
    return text(a) + "#v(5pt)#text(16pt)[" + algebra(b) + "]#v(4pt)" + text(c)


def section(group, hints, start, key=False, cards=False, linear=False,
            factor_connected=False):
    rows = group["questions"]
    render_body = body
    if factor_connected:
        from . import factorising_paper
        render_body = factorising_paper.body
    if linear:
        from . import linear_paper
        render_body = linear_paper.body
    cols = min(h["columns"] for h in hints)
    mixed_pair = (
        not cards
        and not key
        and len(hints) == 4
        and [h["columns"] for h in hints] == [2, 2, 2, 1]
        and "figure" not in rows[-1]
    )
    if mixed_pair:
        cols = 2
    heading = (
        '#block(width:100%,sticky:true,inset:(bottom:4pt),stroke:(bottom:0.6pt+pale))[#text(14pt,weight:"bold",fill:forest)['
        + text(group["title"])
        + "]]"
    )
    if cards:
        # The stage control already names the section. Long expressions need a full row.
        heading = ""
        if any(len(q.get("display", "")) > 10 for q in rows):
            cols = 1
    if key and any(len(q.get("result", "")) > 27 for q in rows):
        cols = 1
    if linear:
        if cards:
            if any("prompt" in q for q in rows):
                cols = 1
            elif any(
                "/" in q.get("display", "")
                or len(q.get("display", "")) > 10
                for q in rows
            ):
                cols = 1
        elif start == 13:
            cols = 2
        elif not key and start in (77, 81):
            cols = 2
        elif start == 93:
            cols = 2
        elif key and any(
            q.get("context") or q["form"].startswith("algebra.linear_reason.")
            for q in rows
        ):
            cols = 1
    cells = []
    for n, (q, h) in enumerate(zip(rows, hints), start):
        space = "" if key or cards else "#v(4pt)#work(%d)" % h["working_lines"]
        cells.append(
            'block(width:100%%,breakable:false)[#grid(columns:(24pt,1fr), [#text(fill:rust,weight:"bold")[%d]], [%s])%s]'
            % (n, render_body(q, key, cards), space)
        )
    instructions = ""
    domains = [q["domain"] for q in rows if "domain" in q]
    if domains and not key:
        if any(domain != domains[0] for domain in domains):
            raise ValueError("Mixed diagram domains need individual instructions")
        instructions = (
            "#v(5pt)Lengths in centimetres. Take $x > %d$. Diagrams are not to scale."
            % domains[0]["greater_than"]
        )
    if cards:
        return (instructions + "#v(12pt)" if instructions else "") + (
            "#grid(columns:%d,column-gutter:8pt,row-gutter:14pt,\n%s)"
            % (cols, ",\n".join(cells))
        )
    return (
        heading
        + instructions
        + "#v(10pt)\n#grid(columns:%d,column-gutter:18pt,row-gutter:%dpt,\n%s)"
        % (cols, 10, ",\n".join(cells))
    )


# Per-edition layout tweaks, keyed by zero-based stage index.
#   working_lines  extra working lines for every question in that stage
#   split_answers  split that stage's answer key after N questions
LAYOUT = {
    ("linear.full", 3): {
        "working_lines": {21: 3},
        "split_answers": {24: 2},
    },
}


def source(sheet, key=False, cards=False, grades=True, stages=None,
           style=STYLE):
    """style is the Typst that every page starts with. One that also has a
    look, such as themed_paper.Style, supplies the page and its heading."""
    edition = (sheet["ladder"], sheet["version"])
    if edition not in EDITIONS:
        raise ValueError("Unknown ladder edition: %s v%s" % edition)
    settings = EDITIONS[edition]
    renderer = settings.get("renderer")
    if renderer:
        # Each renderer module exposes source(sheet, STYLE, key, cards,
        # grades, stages); imported lazily so Studio starts fast.
        from importlib import import_module
        module = import_module("." + renderer, __package__)
        return module.source(sheet, style, key=key, cards=cards,
                             grades=grades, stages=stages)
    starts = settings["answers"] if key else settings["practice"]
    first, last = stages or (1, len(sheet["sections"]))
    if not 1 <= first <= last <= len(sheet["sections"]):
        raise ValueError("Stage range outside the ladder")
    # A range that begins mid-page still needs that page's heading.
    opening = max(start for start in starts if start < first)
    visible = sheet if key else ladders.student(sheet)
    label = str(sheet["seed"] or "A")
    title = text(sheet["topic"])
    if cards:
        page = """#set page(width:286pt,height:auto,margin:(x:9pt,top:5pt,bottom:14pt),fill:cream)
#set text(size:13pt)"""
    else:
        page = """#set page(paper:"a4",margin:(x:15mm,top:16mm,bottom:17mm),fill:cream,
footer:context text(size:9pt,fill:forest)[%s  ·  Set %s #h(1fr) #counter(page).display("1 / 1",both:true)])""" % (
            title,
            label,
        )
    practice = not key and not cards
    if practice and grades:
        page = page.replace(
            "#h(1fr) #counter(page)",
            "#h(1fr) Approximate grade guidance "
            "#h(1fr) #counter(page)",
        )

    look = None if cards else getattr(style, "look", None)
    parts = [style, look.page_style(cards, title) if look else page]
    estimates = None
    boundary = None
    challenge = None
    tweaks = LAYOUT.get(edition, {})

    if practice:
        from questionbank import progression
        boundary = progression.transition(sheet)
        challenge = progression.challenge(sheet)
        from . import teaching_margin
        if not look:
            parts.append(teaching_margin.practice_style(grades))
        if grades:
            estimates = teaching_margin.estimates(sheet)

    start = 1
    for i, (group, original) in enumerate(zip(visible["sections"], sheet["sections"])):
        if not first <= i + 1 <= last:
            start += len(group["questions"])
            continue
        hints = [q.get("layout") or spacing.hint(q) for q in original["questions"]]

        lines = tweaks.get("working_lines", {}).get(i)
        if practice and lines:
            hints = [dict(hint, working_lines=lines) for hint in hints]

        opens = i == first - 1
        if cards:
            if not opens:
                parts.append("#pagebreak()")
        elif opens or i in starts:
            if not opens:
                parts.append("#pagebreak()")
            if key:
                subtitle = (
                    "Worked answers" if edition[0] == "linear.full"
                    else "Answer key"
                )
            else:
                subtitle = settings["practice"][opening if opens else i]

            transition_page = (
                practice
                and boundary is not None
                and i == boundary["foundation_stages"]
            )

            page_label = "ANSWERS" if key else "PRACTICE"
            if transition_page:
                page_label = "HIGHER EXTENSION"

            challenge_page = (
                practice
                and challenge is not None
                and i == challenge["index"]
            )

            if challenge_page:
                page_label = "GRADE 9 CHALLENGE"

            parts.append(
                """#text(9pt,fill:rust,weight:"bold")[QUESTIONBANK   /   GCSE ALGEBRA #h(1fr) %s   /   SET %s]
#v(7pt)#line(length:100%%,stroke:1pt+forest)
#v(10pt)#text(size:24pt,weight:"bold",fill:forest)[%s]
#v(4pt)%s#v(18pt)"""
                % (page_label, label, title, text(subtitle))
            )

            if look:
                crossed = None
                if challenge_page:
                    crossed = ("HIGHER COMPLETE   /   Q%d"
                               % challenge["questions"], page_label)
                elif transition_page:
                    crossed = ("FOUNDATION COMPLETE   /   Q1–%d"
                               % boundary["foundation_questions"], page_label)
                parts[-1] = look.opening(title, text(subtitle), crossed)

            if challenge_page:
                parts[-1] = parts[-1].replace(
                    "QUESTIONBANK   /   GCSE ALGEBRA",
                    "HIGHER COMPLETE   /   Q%d" % challenge["questions"],
                ).replace(
                    "stroke:1pt+forest",
                    "stroke:1pt+rust",
                )

            if transition_page:
                count = boundary["foundation_questions"]
                parts[-1] = parts[-1].replace(
                    "QUESTIONBANK   /   GCSE ALGEBRA",
                    "FOUNDATION COMPLETE   /   Q1–%d" % count,
                ).replace(
                    "stroke:1pt+forest",
                    "stroke:1pt+rust",
                )
        else:
            parts.append("#v(%dpt)" % (14 if key else (30 if i < 4 else 15)))
        if practice:
            estimate = estimates[i] if estimates else None
            # In a block, so each number sits beside its own title.
            parts.append("#block(width:100%%,height:0pt,above:0pt,below:0pt)"
                         "[%s]" % teaching_margin.marker(i + 1, estimate))

        split = tweaks.get("split_answers", {}).get(i)
        if key and not cards and split:
            first = dict(group, questions=group["questions"][:split])
            second = dict(
                group,
                title=group["title"] + " · continued",
                questions=group["questions"][split:],
            )

            parts.append(section(
                first, hints[:split], start, True, False,
                linear=True,
            ))

            parts.extend([
                "#pagebreak()",
                '#text(9pt,fill:rust,weight:"bold")['
                'QUESTIONBANK   /   GCSE ALGEBRA'
                '#h(1fr)ANSWERS   /   SET %s]' % label,
                "#v(7pt)#line(length:100%,stroke:1pt+forest)",
                '#v(10pt)#text(size:24pt,weight:"bold",fill:forest)[%s]'
                % title,
                "#v(4pt)Worked answers · continued#v(18pt)",
            ])

            parts.append(section(
                second, hints[split:], start + split, True, False,
                linear=True,
            ))
        else:
            parts.append(section(
                group, hints, start, key, cards,
                linear=edition[0] == "linear.full",
                factor_connected=i >= FACTOR_CONNECTED.get(edition, 10 ** 6),
            ))

        start += len(group["questions"])
    return "\n".join(parts)
"""Review twelve fraction illustrations in the Studio diagram viewer.

Role: present · Part of: worksheet_studio/fractions · Pure

Fixed teaching examples compare independent questions, visual
support and worked explanations before seeded ladder development.
"""

import html
from . import fraction_scene, geometry_svg


# ---- Authored review examples ---------------------------------------

EXAMPLES = (
    (
        "equal", "Equal parts", True,
        "What fraction of the bar is shaded?",
        "The whole is divided into five equal parts. Three are shaded.",
        "3/5",
    ),
    (
        "unequal", "Unequal parts", True,
        "A student says three fifths of this bar is shaded. "
        "Explain why the student is wrong.",
        "The five pieces have different widths. Divide the bar into "
        "eight equal pieces instead. Four are shaded.",
        "4/8 = 1/2",
    ),
    (
        "equivalent", "Equivalent fractions", False,
        "Explain why 3/4 and 6/8 represent the same quantity.",
        "Split every quarter into two equal pieces. The shaded length "
        "stays exactly the same.",
        "3/4 = 6/8",
    ),
    (
        "circles", "Equivalent areas", True,
        "What fraction of each circle is shaded? "
        "Compare the two shaded areas.",
        "The circles are the same size. Each third can be split into "
        "two sixths without changing the shaded area.",
        "2/3 = 4/6",
    ),
    (
        "improper", "Beyond one whole", False,
        "Write 7/4 as a mixed number.",
        "Four quarters make one whole. Three quarters remain.",
        "7/4 = 1¾",
    ),
    (
        "line", "Fractions on a line", True,
        "Mark the position of 7/4 on this number line.",
        "Each interval is one quarter. Count seven intervals from zero.",
        "7/4 = 1¾",
    ),
    (
        "add", "A common partition", False,
        "Calculate 1/2 + 1/3.",
        "Use sixths as the common unit. One half is three sixths "
        "and one third is two sixths.",
        "3/6 + 2/6 = 5/6",
    ),
    (
        "multiply", "A fraction of a fraction", False,
        "Find 2/3 of 3/4.",
        "Take two of the three rows within the shaded three quarters. "
        "The overlap occupies six of the twelve equal cells.",
        "2/3 × 3/4 = 6/12 = 1/2",
    ),
    (
        "eighths", "How many eighths?", False,
        "Calculate 3/4 ÷ 1/8.",
        "The lower strip shows portions of one eighth. Six of these "
        "portions fit into three quarters.",
        "3/4 ÷ 1/8 = 6",
    ),
    (
        "halves", "Part of another group", False,
        "Calculate 3/4 ÷ 1/2.",
        "One complete half fits. There is a quarter of the original "
        "whole left. That quarter is half of another portion.",
        "3/4 ÷ 1/2 = 1½",
    ),
    (
        "reverse", "Reconstruct the whole", False,
        "Three fifths of a number is 24. Find the number.",
        "Three equal parts total 24, so each part is worth 8. "
        "The original quantity contains five such parts.",
        "24 ÷ 3 × 5 = 40",
    ),
    (
        "successive", "A changing whole", False,
        "A pupil spends one third of her money, then one quarter "
        "of what remains. What fraction of her original money is left?",
        "After the first purchase two thirds remain. The second "
        "purchase uses one quarter of those two thirds, which is "
        "one sixth of the original amount.",
        "2/3 × 3/4 = 1/2",
    ),
)


# ---- Presentation ---------------------------------------------------

def gallery(act):
    parts = [
        '<div class="geo-root">',
        '<div class="geo-head">',
        '<div class="geo-kicker">QUESTIONBANK &nbsp; / &nbsp; NUMBER</div>',
        '<h2>Fractions</h2>',
        '<small>Explore twelve mathematical ideas. Tap an illustration '
        'to compare the question, its support and its explanation.</small>',
        '</div>',
        '<div class="bar">',
        act("Geometry", "geo:open"),
        act("Fractions", "frac:open", "act first"),
        act("Ratio", "ratio:open"),
        act("Lines", "lines:open"),
        '</div>',
        '<div class="geo-grid">',
    ]

    for index, example in enumerate(EXAMPLES):
        kind, title = example[:2]
        scene = fraction_scene.layout(kind)
        parts.extend([
            '<div class="geo-card" role="button" data-qb="frac:%d:support">'
            % index,
            '<div class="geo-number">%02d</div>' % (index + 1),
            geometry_svg.render(scene),
            '<div class="geo-name">%s</div>' % html.escape(title),
            '</div>',
        ])

    parts.extend(['</div>', '</div>'])
    return parts


def inspect(index, mode, act):
    if not 0 <= index < len(EXAMPLES):
        raise ValueError("Unknown fraction example")
    if mode not in ("question", "support", "explain"):
        raise ValueError("Unknown fraction presentation")

    kind, title, essential, prompt, explanation, answer = EXAMPLES[index]
    count = len(EXAMPLES)
    parts = [
        '<div class="geo-inspect">',
        '<div class="bar">',
        act("‹ Fractions", "frac:open"),
        act("Previous", "frac:%d:%s" % ((index - 1) % count, mode)),
        act("Next", "frac:%d:%s" % ((index + 1) % count, mode)),
        '</div>',
        '<div class="geo-head">',
        '<div class="geo-kicker">FRACTIONS &nbsp; / &nbsp; %02d OF %02d</div>'
        % (index + 1, count),
        '<h2>%s</h2>' % html.escape(title),
        '<small>%s</small>' % (
            "Essential diagram" if essential else "Optional visual support"
        ),
        '</div>',
        '<div class="sets">',
    ]

    for key, label in (
        ("question", "Question"),
        ("support", "Support"),
        ("explain", "Explanation"),
    ):
        parts.append(act(
            label,
            "frac:%d:%s" % (index, key),
            "act chosen" if mode == key else "act",
        ))

    parts.extend([
        '</div>',
        '<div class="geo-question"><p>%s</p></div>' % html.escape(prompt),
    ])

    if essential or mode != "question":
        scene = fraction_scene.layout(kind, explain=mode == "explain")
        parts.extend([
            '<div class="geo-large">',
            geometry_svg.render(scene),
            '</div>',
        ])

    if mode == "explain":
        parts.extend([
            '<div class="geo-question">',
            '<div class="geo-kicker">REASONING</div>',
            '<p>%s</p>' % html.escape(explanation),
            '<div class="geo-maths">%s</div>' % html.escape(answer),
            '</div>',
        ])
    elif mode == "question" and not essential:
        parts.append(
            '<div class="geo-foot">Select Support to introduce '
            'the visual model.</div>'
        )

    parts.append('</div>')
    return parts
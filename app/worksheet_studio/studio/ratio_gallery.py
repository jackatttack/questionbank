"""Review twelve ratio illustrations in the Studio diagram viewer.

Role: present · Part of: worksheet_studio/ratio · Pure

Mirrors fraction_gallery: fixed teaching examples compare the independent
question, its visual support and the worked explanation before seeded
Ratio ladder development. Equal piles appear in two styles for choice.
"""

import html
from . import ratio_scene, geometry_svg


# ---- Authored review examples ---------------------------------------

EXAMPLES = (
    (
        "counters", "Reading a ratio", True,
        "Write the ratio of green counters to orange counters.",
        "Count each colour. The order of the words gives the order "
        "of the numbers.",
        "3 : 5",
    ),
    (
        "part_whole", "Part and whole", True,
        "What fraction of the counters are green?",
        "Three of the seven counters are green. The whole is all seven "
        "counters, not the four orange ones.",
        "3/7",
    ),
    (
        "groups", "Equal groups", True,
        "Write the ratio of green to orange counters in its simplest form.",
        "The counters split into three identical groups. Each group "
        "holds 2 green and 3 orange.",
        "6 : 9 = 2 : 3",
    ),
    (
        "piles_bar", "Equal piles: bar", False,
        "Share 28 in the ratio 3 : 4.",
        "Seven equal piles make 28, so one pile is 4. Three piles make "
        "12 and four piles make 16.",
        "28 ÷ 7 = 4     12 : 16",
    ),
    (
        "piles_stacks", "Equal piles: stacks", False,
        "Ana and Ben share 28 sweets in the ratio 3 : 4. "
        "How many does each get?",
        "Make seven equal piles. Each pile holds 4 sweets. Ana takes "
        "three piles and Ben takes four.",
        "Ana 12, Ben 16",
    ),
    (
        "known_share", "One share known", False,
        "Asha and Ben share money in the ratio 3 : 4. Asha gets £15. "
        "How much does Ben get?",
        "Asha's three piles hold £15, so one pile is £5. "
        "Ben has four piles.",
        "15 ÷ 3 = 5     4 × 5 = £20",
    ),
    (
        "difference", "Using the difference", False,
        "Cara and Dev share sweets in the ratio 2 : 5. Dev gets 18 more "
        "than Cara. How many does each get?",
        "Dev has three more piles than Cara. Those three piles hold 18, "
        "so one pile is 6.",
        "18 ÷ 3 = 6     Cara 12, Dev 30",
    ),
    (
        "three_share", "Three-part sharing", False,
        "Share 60 in the ratio 2 : 3 : 5.",
        "Ten equal piles make 60, so one pile is 6.",
        "12 : 18 : 30",
    ),
    (
        "ratio_table", "Finding one", False,
        "A recipe for 4 people uses 300 g of flour. How much flour is "
        "needed for 6 people?",
        "Divide both quantities by 4 to find the flour for one person, "
        "then multiply both by 6.",
        "300 ÷ 4 × 6 = 450 g",
    ),
    (
        "number_line", "Double number line", False,
        "£10 is worth €12. How many euros is £35 worth?",
        "The two lines stay in proportion. Every £5 matches €6, and £35 "
        "is seven steps of £5.",
        "35 ÷ 5 × 6 = €42",
    ),
    (
        "before_after", "Before and after", False,
        "A box holds 20 counters, green to orange in the ratio 3 : 1. "
        "Five orange counters are added. Write the new ratio in its "
        "simplest form.",
        "Four equal piles make 20, so each pile is 5. Adding five orange "
        "counters adds one more orange pile.",
        "15 : 10 = 3 : 2",
    ),
    (
        "combine", "Combining ratios", False,
        "A : B = 2 : 3 and B : C = 4 : 5. Find A : B : C.",
        "B must be the same size in both. Split each B into 12 equal "
        "units. A is then 8 units and C is 15.",
        "8 : 12 : 15",
    ),
)


# ---- Presentation ---------------------------------------------------

def gallery(act):
    parts = [
        '<div class="geo-root">',
        '<div class="geo-head">',
        '<div class="geo-kicker">QUESTIONBANK &nbsp; / &nbsp; RATIO</div>',
        '<h2>Ratio</h2>',
        '<small>Explore twelve ratio models. Tap an illustration '
        'to compare the question, its support and its explanation.</small>',
        '</div>',
        '<div class="bar">',
        act("Geometry", "geo:open"),
        act("Fractions", "frac:open"),
        act("Ratio", "ratio:open", "act first"),
        act("Lines", "lines:open"),
        '</div>',
        '<div class="geo-grid">',
    ]

    for index, example in enumerate(EXAMPLES):
        kind, title = example[:2]
        scene = ratio_scene.layout(kind)
        parts.extend([
            '<div class="geo-card" role="button" data-qb="ratio:%d:support">'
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
        raise ValueError("Unknown ratio example")
    if mode not in ("question", "support", "explain"):
        raise ValueError("Unknown ratio presentation")

    kind, title, essential, prompt, explanation, answer = EXAMPLES[index]
    count = len(EXAMPLES)
    parts = [
        '<div class="geo-inspect">',
        '<div class="bar">',
        act("‹ Ratio", "ratio:open"),
        act("Previous", "ratio:%d:%s" % ((index - 1) % count, mode)),
        act("Next", "ratio:%d:%s" % ((index + 1) % count, mode)),
        '</div>',
        '<div class="geo-head">',
        '<div class="geo-kicker">RATIO &nbsp; / &nbsp; %02d OF %02d</div>'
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
            "ratio:%d:%s" % (index, key),
            "act chosen" if mode == key else "act",
        ))

    parts.extend([
        '</div>',
        '<div class="geo-question"><p>%s</p></div>' % html.escape(prompt),
    ])

    if essential or mode != "question":
        scene = ratio_scene.layout(kind, explain=mode == "explain")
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
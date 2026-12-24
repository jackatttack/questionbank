"""Angles visual studies inside the QuestionBank gallery.

Role: present · Part of: worksheet_studio/angles · Pure

Reuse the authored illustrations from the original design lab.
"""

from html import escape
from angles_gallery_lab import STUDIES, svg


EXAMPLES = tuple(
    ("%s%d" % (code, number), title, name, caption, builder, argument)
    for code, title, entries in STUDIES
    for number, (name, caption, builder, argument)
    in enumerate(entries, 1)
)


def illustration(example):
    builder, argument = example[-2:]
    return svg(builder(argument))


def gallery(act):
    parts = [
        '<div class="geo-root">',
        '<div class="geo-head">',
        '<div class="geo-kicker">QUESTIONBANK / GEOMETRY</div>',
        '<h2>Angles</h2>',
        '<small>24 illustrations · 9 studies. '
        'How far can we get with one idea?</small>',
        '</div>',
        '<div class="bar">',
        act("Geometry", "geo:open"),
        act("Angles", "angles:open", "act first"),
        act("Fractions", "frac:open"),
        act("Ratio", "ratio:open"),
        act("Lines", "lines:open"),
        '</div>',
    ]
    index = 0
    for code, title, entries in STUDIES:
        parts.extend([
            '<div class="geo-head">',
            '<div class="geo-kicker">STUDY %s</div>' % code,
            '<h3>%s</h3>' % escape(title),
            '</div>',
            '<div class="geo-grid">',
        ])
        for entry in entries:
            example = EXAMPLES[index]
            parts.extend([
                '<div class="geo-card" role="button" data-qb="angles:%d">'
                % index,
                '<div class="geo-number">%s</div>' % example[0],
                illustration(example),
                '<div class="geo-name">%s</div>' % escape(example[2]),
                '</div>',
            ])
            index += 1
        parts.append('</div>')
    parts.append('</div>')
    return parts


def inspect(index, act):
    if not 0 <= index < len(EXAMPLES):
        raise ValueError("Unknown angle illustration")
    example = EXAMPLES[index]
    code, title, name, caption = example[:4]
    count = len(EXAMPLES)
    return [
        '<div class="geo-inspect">',
        '<div class="bar">',
        act("‹ Angles", "angles:open"),
        act("Previous", "angles:%d" % ((index - 1) % count)),
        act("Next", "angles:%d" % ((index + 1) % count)),
        '</div>',
        '<div class="geo-head">',
        '<div class="geo-kicker">%s · %02d OF %02d</div>'
        % (code, index + 1, count),
        '<h2>%s</h2>' % escape(name),
        '<small>%s</small>' % escape(title),
        '</div>',
        '<div class="geo-large">',
        illustration(example),
        '</div>',
        '<div class="geo-question"><p>%s</p></div>' % escape(caption),
        '</div>',
    ]
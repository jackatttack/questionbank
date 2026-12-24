"""Diagram inspection gallery for the existing EditorKit viewer.

Role: present · Part of: worksheet_studio/geometry
"""

import html

from . import geometry_scene, geometry_svg


# ---- Gallery selection ------------------------------------------------

REFERENCE = (
    3, 8, 16, 19, 20, 21, 24, 25, 28,
    29, 30, 31, 32, 37, 38, 39, 40,
    41, 42, 43, 44, 45, 46, 47, 48,
)

TITLES = {
    "rectangle": "Rectangle",
    "corner": "L-shaped boundary",
    "notch": "Indented boundary",
    "circle": "Circle · radius",
    "circle_diameter": "Circle · diameter",
    "semicircle": "Semicircle",
    "arc_only": "Arc length",
    "sector": "Sector",
    "single_cap": "One curved end",
    "stadium": "Two curved ends",
    "pair": "Equal perimeters",
}

CATEGORIES = {
    "rectangle": "straight",
    "corner": "straight",
    "notch": "straight",
    "circle": "curved",
    "circle_diameter": "curved",
    "semicircle": "curved",
    "arc_only": "curved",
    "sector": "curved",
    "single_cap": "compound",
    "stadium": "compound",
    "pair": "pairs",
}


CSS = """
.qb .geo-head{padding:10px 8px 12px}
.qb .geo-kicker{font:700 10px/1.3 -apple-system,sans-serif;
letter-spacing:2px;color:#a44d32;text-transform:uppercase;margin:0 0 7px}
.qb .geo-head h2{font:normal 30px/1.15 Georgia,serif;
letter-spacing:-.6px;margin:0 0 7px}
.qb .geo-head small{margin:0}
.qb .geo-filters{display:flex;gap:6px;overflow-x:auto;
padding:8px 5px 12px;scrollbar-width:none}
.qb .geo-filters::-webkit-scrollbar{display:none}
.qb .geo-filters button{flex:none;border:1px solid #ccdace;
background:#fffef8;color:#174e42;border-radius:19px;
padding:8px 13px;font:600 13px -apple-system,sans-serif}
.qb .geo-filters button.active{background:#174e42;color:#fffef8;
border-color:#174e42}
.qb .geo-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));
gap:9px;padding:0 5px}
.qb .geo-card{border:1px solid #d7e1d6;border-radius:13px;
padding:10px 5px 12px;min-width:0;background:#fffefb;
color:#174e42;cursor:pointer;overflow:hidden}
.qb .geo-card:active{background:#edf4ec}
.qb .geo-card svg,.qb .geo-large svg{display:block;width:100%;height:auto}
.qb .geo-number{font:600 11px -apple-system,sans-serif;
color:#a04d32;letter-spacing:.6px;padding:0 6px 4px}
.qb .geo-name{font:600 13px/1.3 -apple-system,sans-serif;
padding:6px 5px 0;letter-spacing:-.15px}
.qb .geo-card .geo-name{text-align:left}
.qb .geo-card.wide{grid-column:1/-1}
.qb .geo-pair{display:grid;grid-template-columns:1fr 1fr;gap:3px}
.qb .geo-letter{text-align:center;color:#a04d32;
font:italic 15px Georgia,serif}
.qb .geo-large{padding:8px 0;margin:7px auto;
max-width:540px;border-top:1px solid #cedbd2;
border-bottom:1px solid #cedbd2}
.qb .geo-large .geo-pair{grid-template-columns:1fr;gap:15px}
.qb .geo-question{font:17px/1.5 Georgia,serif;color:#20352f;
padding:8px 10px}
.qb .geo-question p{margin:4px 0 10px}
.qb .geo-maths{font:italic 20px/1.45 Georgia,serif;
color:#174e42;margin:10px 0}
.qb .geo-foot{font-size:12px;color:#61786d;padding:9px 8px}
.qb .geo-rule{height:1px;background:#d4e0d6;margin:12px 8px}
.qb .geo-inspect{padding:0 5px}
.qb .geo-count{font-size:12px;color:#61786d;margin:0 8px 10px}
@media(min-width:650px){
.qb .geo-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.qb .geo-card.wide{grid-column:span 2}
.qb .geo-large .geo-pair{grid-template-columns:1fr 1fr}
}
"""


JS = """
(function(){
 document.addEventListener('click',function(event){
  var button=event.target.closest('[data-geo-filter]');
  if(!button)return;
  var root=button.closest('.geo-root');
  if(!root)return;
  var category=button.getAttribute('data-geo-filter');
  var total=0;
  root.querySelectorAll('[data-geo-category]').forEach(function(card){
   var visible=category==='all'||card.dataset.geoCategory===category;
   card.hidden=!visible;
   if(visible)total++;
  });
  root.querySelectorAll('[data-geo-filter]').forEach(function(item){
   item.classList.toggle('active',item===button);
  });
  var count=root.querySelector('.geo-count');
  if(count)count.textContent=total+' illustrations';
 });
})();
"""


def examples(seed):
    """Build only the public material required for visual inspection."""
    from questionbank import perimeter_full

    rows = []
    number = 0
    for stage, (title, questions) in enumerate(
        perimeter_full.sections(seed), 1
    ):
        for question in questions:
            number += 1
            if number not in REFERENCE:
                continue

            figure = question["figure"]
            scene = geometry_scene.layout(figure)
            kind = scene["shape"]

            name = TITLES[kind]
            if kind == "sector" and figure["angle"] > 180:
                name = "Major sector"

            rows.append({
                "number": number,
                "stage": stage,
                "stage_title": title,
                "name": name,
                "category": CATEGORIES[kind],
                "prompt": list(question["prompt"]),
                "scene": scene,
            })

    return rows


def header(seed, act):
    return [
        '<div class="geo-head">',
        '<div class="geo-kicker">QUESTIONBANK &nbsp; / &nbsp; GEOMETRY</div>',
        "<h2>Diagram gallery</h2>",
        "<small>Perimeter and linear equations · Set %s</small>"
        % (seed or "A"),
        "</div>",
        '<div class="sets">',
        act("Set A", "geo:A", "act chosen" if seed == 0 else "act"),
        act("Set 17", "geo:17", "act chosen" if seed == 17 else "act"),
        act("Fresh examples", "geo:fresh"),
        act("Fractions ›", "frac:open"),
        "</div>",
    ]


def gallery(rows, seed, act):
    out = ['<div class="geo-root">']
    out.extend(header(seed, act))
    out.append('<div class="geo-filters">')

    for key, title in (
        ("all", "All"),
        ("straight", "Straight"),
        ("curved", "Curved"),
        ("compound", "Compound"),
        ("pairs", "Pairs"),
    ):
        out.append(
            '<button class="%s" data-geo-filter="%s">%s</button>'
            % ("active" if key == "all" else "", key, title)
        )

    out.append("</div>")
    out.append(
        '<div class="geo-count">%d illustrations</div>' % len(rows)
    )
    out.append('<div class="geo-grid">')

    for index, row in enumerate(rows):
        scene = row["scene"]
        wide = " wide" if scene["shape"] == "pair" else ""
        out.append(
            '<div class="geo-card%s" data-geo-category="%s" '
            'data-qb="inspect:%d" role="button">'
            % (wide, row["category"], index)
        )
        out.append(
            '<div class="geo-number">%02d</div>' % row["number"]
        )
        out.append(geometry_svg.render(scene))
        out.append(
            '<div class="geo-name">%s</div>' % html.escape(row["name"])
        )
        out.append("</div>")

    out.append("</div>")
    out.append(
        '<div class="geo-foot">Tap a drawing to inspect it. '
        'Lengths in centimetres. Diagrams are not to scale.</div>'
    )
    out.append("</div>")
    return out


def inspect(rows, index, seed, act):
    row = rows[index]
    out = ['<div class="geo-inspect">']
    out.append(
        '<div class="bar">'
        + act("‹ Gallery", "geo:back")
        + act("Previous", "inspect:%d" % ((index - 1) % len(rows)))
        + act("Next", "inspect:%d" % ((index + 1) % len(rows)))
        + "</div>"
    )
    out.append('<div class="geo-head">')
    out.append(
        '<div class="geo-kicker">SET %s &nbsp; / &nbsp; QUESTION %02d</div>'
        % (seed or "A", row["number"])
    )
    out.append("<h2>%s</h2>" % html.escape(row["name"]))
    out.append(
        "<small>Stage %d · %s</small>" % (
            row["stage"], html.escape(row["stage_title"])
        )
    )
    out.append("</div>")
    out.append('<div class="geo-large">')
    out.append(geometry_svg.render(row["scene"]))
    out.append("</div>")
    out.append(
        "<small>Lengths in centimetres. Diagram not to scale.</small>"
    )
    out.append('<div class="geo-question">')

    for n, line in enumerate(row["prompt"]):
        style = "geo-maths" if len(row["prompt"]) == 4 and n == 2 else ""
        out.append(
            '<p class="%s">%s</p>' % (style, html.escape(line))
        )

    out.append("</div>")
    out.append(
        '<div class="bar">'
        + act("Another example", "geo:another:%d" % index, "act first")
        + act("Review note", "geonote:%d" % index)
        + "</div>"
    )
    out.append("</div>")
    return out
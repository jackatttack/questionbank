"""Ivory visual library pages for browsing and discussing illustrations.

Role: present · Part of: questionbank/app · Pure

Returns page fragments for the Editorkit host. Each action carries a
small route. Illustration references and history remain in Python.
"""

from html import escape

from . import covers
from . import visual_catalogue as catalogue
from . import visual_feedback as feedback
from . import visual_studies


CSS = """
body{background:#fffef8!important;padding:0!important;margin:0!important}
.qbv{
    --paper:#fffef8;--pine:#134b3f;--ink:#203f36;
    --sub:#60776e;--edge:#d4dfd5;--wash:#edf3e9;
    --warm:#a4482d;--peach:#f7e9df;
    background:var(--paper);color:var(--ink);
    font:15px/1.4 -apple-system,system-ui,sans-serif;
    max-width:850px;margin:auto;padding:14px 11px 55px;
    color-scheme:light;
}
.qbv,.qbv *{box-sizing:border-box}
.qbv h1,.qbv h2,.qbv h3,.qbv p{margin:0}
.qbv h1,.qbv h2{
    font-family:Georgia,serif;font-weight:normal;color:var(--pine);
}
.qbv h1{font-size:28px;line-height:1.18}
.qbv h2{font-size:21px;margin:19px 0 9px}
.qbv .kicker{
    color:var(--warm);font-weight:800;letter-spacing:1.8px;
    font-size:10px;text-transform:uppercase;margin-bottom:6px;
}
.qbv .sub{font-size:13px;color:var(--sub);margin:5px 0 12px}
.qbv .shelf{
    display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;
}
.qbv .vcard{
    background:#fffefa;border:1px solid var(--edge);
    border-radius:12px;overflow:hidden;cursor:pointer;
}
.qbv .vcard:active,.qbv .vrow:active{background:var(--wash)}
.qbv .picture{
    background:#edf3ed;height:92px;
    display:flex;align-items:center;justify-content:center;
    padding:7px;overflow:hidden;
}
.qbv .picture svg,.qbv .large svg{
    display:block;max-width:100%;width:100%;height:auto;
    max-height:100%;pointer-events:none;
}
.qbv .picture>div,.qbv .large>div{width:100%;max-width:100%}
.qbv .words{padding:9px 10px 11px}
.qbv .name{font-size:14px;font-weight:650;color:var(--pine);line-height:1.3}
.qbv .meta{
    font-size:11px;color:var(--sub);margin-top:5px;
    overflow-wrap:anywhere;
}
.qbv .tag{
    display:inline-block;font-size:10px;font-weight:700;
    padding:3px 7px;border-radius:6px;
    background:var(--wash);color:var(--pine);margin:5px 4px 0 0;
}
.qbv .tag.study{background:#f7ead7;color:#965b21}
.qbv .tag.available{background:#e6eef3;color:#385e76}
.qbv .tag.historical{background:#ebe9e6;color:#625f5b}
.qbv .tag.remove{background:#f9ded8;color:#993f2d}
.qbv .toolbar{
    display:flex;gap:6px;flex-wrap:wrap;
    margin:10px 0 14px;
}
.qbv .vbutton{
    display:inline-block;flex:1 1 auto;
    border:1px solid #c4d5ca;border-radius:9px;
    background:#fffef8;padding:10px 9px;
    color:var(--pine);font-weight:600;font-size:13px;
    text-align:center;cursor:pointer;
}
.qbv .vbutton.primary{background:var(--pine);color:white;border-color:var(--pine)}
.qbv .vbutton.soft{background:var(--wash);border-color:var(--wash)}
.qbv .vbutton.destructive{color:var(--warm);background:var(--peach);border-color:var(--peach)}
.qbv .vbutton:active{opacity:.65}
.qbv .large{
    display:flex;align-items:center;justify-content:center;
    padding:14px 8px;min-height:150px;
    background:#f2f5ed;border:1px solid var(--edge);
    border-radius:13px;margin:13px 0;
}
.qbv .large svg{max-height:330px}
.qbv .caption{
    color:var(--ink);font-size:14px;line-height:1.5;
    margin:10px 4px 16px;
}
.qbv .vrow{
    display:flex;align-items:center;gap:10px;
    padding:12px 3px;border-top:1px solid var(--edge);
    cursor:pointer;
}
.qbv .grow{flex:1;min-width:0}
.qbv .arrow{font-size:22px;color:#79998a}
.qbv .entry{
    border-left:2px solid #9bb8a7;margin:12px 0;
    padding:3px 10px;
}
.qbv .entry p{font-size:14px;white-space:pre-wrap;overflow-wrap:anywhere}
.qbv .entry .meta{margin:0 0 5px}
.qbv textarea.ek-input{
    background:#fffefa!important;color:var(--ink)!important;
    -webkit-text-fill-color:var(--ink)!important;
    font-size:16px!important;border:1px solid var(--edge)!important;
    border-radius:10px!important;padding:10px!important;
    width:100%!important;
}
.qbv details>summary{
    color:var(--sub);font-size:13px;
    padding:10px 0;cursor:pointer;
}
.qbv .source{
    font:11px/1.5 ui-monospace,Menlo,monospace;
    color:var(--sub);overflow-wrap:anywhere;padding:8px;
    border-radius:7px;background:var(--wash);
}
@media(min-width:520px){
    .qbv .shelf{grid-template-columns:repeat(3,minmax(0,1fr))}
    .qbv .picture{height:112px}
}
@media(min-width:750px){
    .qbv .shelf{grid-template-columns:repeat(4,minmax(0,1fr))}
}
"""

# ---- Archived illustration presentation --------------------------------

CSS += """
.qbv .archive-heading{
    padding:19px 0 3px;margin-top:23px;
    border-top:1px solid var(--edge);
}
.qbv .archive-heading h1{font-size:25px}
.qbv .tag.experimental{background:#f3e6d9;color:#954827}
.qbv .tag.production{background:#e2efe4;color:#175c41}
.qbv .archive-study{
    font-size:11px;font-weight:750;color:var(--warm);
    letter-spacing:1.1px;margin:15px 0 8px;
}
.qbv .archive-code{
    font-size:11px;font-weight:700;color:var(--warm);
    margin-bottom:4px;
}
.qbv .archive-art{
    display:block;width:100%;min-width:0;
    overflow-x:auto;
}
.qbv .archive-art svg{
    width:100%;max-width:100%;height:auto;
    display:block;max-height:none;
}
.qbv .archive-panels{
    display:grid;grid-template-columns:minmax(0,1fr);
    gap:14px;width:100%;
}
.qbv .archive-panel{
    background:#fffef8;border-radius:9px;padding:8px;
}
.qbv .archive-label{
    font-size:13px;text-align:center;color:var(--sub);margin:7px 0 2px;
}
.qbv .archive-art .equation{
    text-align:center;color:#174e42;
    font-family:Georgia,serif;font-size:21px;
    padding:6px 4px 8px;
}
.qbv .archive-art .values,.qbv .archive-art .search{
    width:96%;margin:10px auto 16px;
    border-collapse:collapse;font-family:Georgia,serif;
    font-size:15px;text-align:center;color:#193b34;
    font-variant-numeric:tabular-nums;
}
.qbv .archive-art .values td{
    padding:7px 2px;border:1px solid #cfddd3;
}
.qbv .archive-art .values td:first-child{
    font-weight:bold;font-style:italic;background:#e8f1e9;
}
.qbv .archive-art .values .focus{background:#f7dfcf;color:#963f28}
.qbv .archive-art .search td{
    padding:11px 4px;border-bottom:1px solid #dce5dd;
}
.qbv .archive-art .search th{
    font:600 12px -apple-system,sans-serif;
    padding:8px 2px;color:#627d73;
}
.qbv .archive-art .search td:last-child{
    color:#ab4e32;font-weight:600;
}
.qbv .archive-art .callout{
    margin:12px 8px;padding:13px;border-radius:10px;
    background:#e8f1e9;color:#174e42;
    text-align:center;font-size:15px;font-weight:600;
}
.qbv .archive-art .prompt{
    margin:5px 10px 12px;color:#193b34;font-size:14px;
}
.qbv .archive-notation .sheet{
    border:1px solid #d9d4c3;border-radius:12px;
    padding:10px 12px;background:#fffdf5;
}
.qbv .archive-notation .q{
    display:flex;align-items:baseline;gap:12px;
    padding:9px 2px;border-top:1px solid var(--edge);
}
.qbv .archive-notation .q:first-child,
.qbv .archive-notation .step:first-child{border-top:0}
.qbv .archive-notation .q b{
    color:var(--warm);font-size:12px;min-width:24px;
}
.qbv .archive-notation .m{
    font:22px/1.6 "Times New Roman",Georgia,serif;color:var(--ink);
}
.qbv .archive-notation .m i{font-style:italic}
.qbv .archive-notation .m sup{
    font-size:.62em;vertical-align:.85em;line-height:0;
}
.qbv .archive-notation .fr{
    display:inline-flex;flex-direction:column;
    vertical-align:middle;text-align:center;
    line-height:1;margin:0 1px;
}
.qbv .archive-notation .fr .ft{
    border-bottom:1px solid currentColor;padding:0 1px 1px;
}
.qbv .archive-notation .fr .fb{padding:1px 1px 0}
.qbv .archive-notation .fr.big{font-size:.8em;vertical-align:-.35em}
.qbv .archive-notation .step{
    display:flex;align-items:center;gap:12px;
    padding:7px 2px;border-top:1px solid var(--edge);
}
.qbv .archive-notation .lab{
    min-width:80px;font:700 10px/1.2 system-ui;
    letter-spacing:.08em;text-transform:uppercase;color:var(--warm);
}
.qbv .archive-notation .chain{
    display:flex;align-items:center;gap:6px;flex-wrap:wrap;
}
.qbv .archive-notation .arr{
    font:600 11px/1.2 system-ui;color:var(--warm);text-align:center;
}
.qbv .notation-preview{
    font:26px Georgia,serif;color:var(--pine);text-align:center;
}
.qbv .notation-preview sup{font-size:.64em}
.qbv .archive-thumb{
    display:flex;align-items:center;justify-content:center;
    width:100%;height:100%;overflow:hidden;pointer-events:none;
}
.qbv .archive-thumb svg{max-height:100%;width:100%;height:auto}
@media(min-width:620px){
    .qbv .archive-panels{grid-template-columns:repeat(2,minmax(0,1fr))}
}
"""

JS = """
ekTouch.buttons('data-visual',function(node){
    var command=node.getAttribute('data-visual');
    var field=document.querySelector('.qbv textarea');
    ekSend('visual',{
        command:command,
        note:field?field.value:''
    });
});
"""


def button(title, command, style=""):
    return (
        '<span class="vbutton %s" data-visual="%s">%s</span>'
        % (style, escape(command, quote=True), escape(title))
    )


def tag(status):
    return '<span class="tag %s">%s</span>' % (
        status.lower(), escape(status))


def badges(item):
    return (
        tag(item["status"])
        + '<div class="meta">%s</div>' % escape(item["origin"])
    )


def row(title, detail, command):
    return (
        '<div class="vrow" data-visual="%s">'
        '<div class="grow"><div class="name">%s</div>'
        '<div class="meta">%s</div></div>'
        '<span class="arrow">›</span></div>'
        % (escape(command, quote=True), escape(title), escape(detail))
    )


def collection_card(key):
    group = catalogue.COLLECTIONS[key]
    detail = ""
    if group.get("archive"):
        detail = (
            '<div class="meta">%d illustrations · %d studies</div>'
            % (group["count"], group["studies"])
        )

    return (
        '<div class="vcard" data-visual="collection:%s">'
        '<div class="picture">%s</div>'
        '<div class="words"><div class="name">%s</div>'
        '%s%s</div></div>'
        % (
            key, covers.illustration(group["cover"], group["title"]),
            escape(group["title"]), badges(group), detail,
        )
    )


def shelf(title, keys):
    available = [key for key in keys if key in catalogue.COLLECTIONS]
    if not available:
        return ""
    return (
        '<h2>%s</h2><div class="shelf">' % escape(title)
        + "".join(collection_card(key) for key in available)
        + "</div>"
    )


def home(records):
    parts = [
        '<div class="qbv">',
        '<div class="kicker">QuestionBank / Visual library</div>',
        '<h1>Diagrams</h1>',
        '<div class="sub">Mathematical illustrations and teaching studies.</div>',
        '<div class="toolbar">',
        button("Comments · %d" % len(feedback.discussions(records)), "feedback"),
        button("Loved", "loved"),
        button("Removal · %d" % len(feedback.removal_queue(records)), "removal"),
        '</div>',
        shelf("Collections", catalogue.CORE_COLLECTIONS),
    ]

    if catalogue.ARCHIVE:
        count = sum(g["count"] for g in catalogue.ARCHIVE.values())
        studies = sum(g["studies"] for g in catalogue.ARCHIVE.values())
        parts.extend([
            '<div class="archive-heading">',
            '<div class="kicker">Design archive</div>',
            '<h1>In development</h1>',
            '<div class="sub">%d illustrations · %d studies<br>'
            'Explore original alternatives and experimental work.</div>'
            % (count, studies),
            '</div>',
        ])
        covered = set()
        for title, keys in visual_studies.SECTIONS:
            parts.append(shelf(title, keys))
            covered.update(keys)
        remaining = [
            key for key in catalogue.ARCHIVE if key not in covered
        ]
        parts.append(shelf("Further studies", remaining))

    if catalogue.ARCHIVE_ERROR:
        parts.append(
            '<div class="sub">Archive unavailable · %s</div>'
            % escape(catalogue.ARCHIVE_ERROR)
        )

    parts.append("</div>")
    return "".join(parts)


def thumbnail(item):
    if "format" not in item:
        return item["svg"]

    if item["format"] == "notation":
        samples = {
            "A1": "25<sup>−³⁄₂</sup>",
            "A2": "25<sup>−3/2</sup>",
            "A3": "16<sup>−½</sup>",
            "B1": "(5³)<sup>−1</sup>",
            "B2": "√25 = 5",
            "B3": "25 → 5 → 125",
        }
        return (
            '<div class="notation-preview">%s</div>'
            % samples.get(item["code"], "xⁿ")
        )

    markup = item["svg"]
    start = markup.find("<svg")
    end = markup.find("</svg>", start)
    if start >= 0 and end >= start:
        return (
            '<div class="archive-thumb">'
            + markup[start:end + 6]
            + '</div>'
        )

    return (
        '<div class="notation-preview">%s</div>'
        % escape(item["code"])
    )


def collection_page(key, items, records, seed=0):
    group = catalogue.COLLECTIONS[key]
    states = feedback.states(records)
    removed = {
        feedback.identity(event["visual"])
        for event in feedback.removal_queue(records)
    }

    parts = [
        '<div class="qbv"><div class="toolbar">',
        button("‹ Collections", "home"),
        '</div>',
        '<h1>%s</h1>' % escape(group["title"]),
        '<div class="sub">%d illustrations · %s</div>' % (
            len(items), escape(group["description"])),
        badges(group),
    ]

    if group["fresh"]:
        parts.extend([
            '<div class="toolbar">',
            button("Set A", "seta"),
            button("Fresh examples", "fresh", "primary"),
            '</div>',
            '<div class="sub">Set %s</div>' % (seed or "A"),
        ])

    if group.get("archive"):
        parts.append(
            '<div class="sub">Original development alternatives. '
            'Select an illustration to inspect it and leave feedback.</div>'
        )

    current_study = None
    parts.append('<div class="shelf" style="margin-top:13px">')
    for index, item in enumerate(items):
        if item.get("study") and item["study"] != current_study:
            current_study = item["study"]
            parts.extend([
                '</div>',
                '<div class="archive-study">%s</div>'
                % escape(current_study),
                '<div class="shelf">',
            ])
        ref = item["reference"]
        identity = feedback.identity(ref)
        state = states.get(identity)
        markers = ""

        if state and state["verdict"] == "love":
            markers += '<span class="tag">♥ Loved</span>'
        if state and state["history"]:
            markers += '<span class="tag">%d notes</span>' % len(state["history"])
        if identity in removed:
            markers += '<span class="tag remove">Removal</span>'

        parts.append(
            '<div class="vcard" data-visual="inspect:%d">'
            '<div class="picture">%s</div>'
            '<div class="words"><div class="name">%s</div>'
            '%s</div></div>'
            % (
                index,
                thumbnail(item),
                escape(
                    (item.get("code", "") + " · " if item.get("code") else "")
                    + ref["title"]
                ),
                markers,
            )
        )

    parts.append("</div></div>")
    return "".join(parts)


def discussion(ref, records):
    events = feedback.history(ref, records)
    if not events:
        return '<div class="sub">No comments yet.</div>'

    parts = []
    for event in reversed(events):
        seed = event["visual"].get("seed")
        suffix = " · Set %s" % (seed or "A") if seed is not None else ""
        parts.append(
            '<div class="entry"><div class="meta">%s · %s%s</div>'
            '<p>%s</p></div>'
            % (
                escape(event["time"][:10]),
                escape(feedback.LABELS[event["action"]]),
                suffix,
                escape(event["note"]),
            )
        )
    return "".join(parts)


def inspect_page(item, index, count, records, field):
    ref = item["reference"]
    group = catalogue.COLLECTIONS[item["collection"]]
    marked = feedback.marked_for_removal(ref, records)
    state = feedback.states(records).get(feedback.identity(ref))
    loved = state and state["verdict"] == "love"

    parts = [
        '<div class="qbv"><div class="toolbar">',
        button("‹ Gallery", "back"),
        button("Previous", "previous"),
        button("Next", "next"),
        '</div>',
        '<div class="kicker">%s · %d of %d</div>' % (
            escape(ref["collection"]), index + 1, count),
        '<h1>%s</h1>' % escape(ref["title"]),
        badges(item),
    ]

    if marked:
        parts.append('<span class="tag remove">Marked for deletion</span>')

    if item["collection"] in ("fractions", "ratio", "lines"):
        parts.extend([
            '<div class="toolbar">',
            button("Support", "mode:support",
                   "primary" if ref["variant"] == "support" else ""),
            button("Explanation", "mode:explain",
                   "primary" if ref["variant"] == "explain" else ""),
            '</div>',
        ])

    if item.get("study"):
        parts.append(
            '<div class="archive-study">%s · %s</div>'
            % (escape(item["code"]), escape(item["study"]))
        )

    artwork = item["svg"]
    if item.get("format"):
        artwork = '<div class="archive-art">' + artwork + '</div>'

    parts.extend([
        '<div class="large">%s</div>' % artwork,
        '<div class="caption">%s</div>' % escape(item["caption"]),
    ])

    if item.get("format") == "notation":
        parts.append(
            '<div class="sub">Original notation study · '
            'HTML design mockup. Printed worksheets use Typst.</div>'
        )

    if group["fresh"]:
        parts.append(
            '<div class="toolbar">'
            + button("Another variation", "another", "soft")
            + '</div>'
        )

    parts.extend([
        '<div class="toolbar">',
        button("♥ Loved" if loved else "♡ Love this", "save:love",
               "primary" if loved else "soft"),
        button("Keep illustration" if marked else "Mark for deletion",
               "save:retain" if marked else "save:remove",
               "destructive"),
        '</div>',
        '<h2>Comments</h2>',
        field,
        '<div class="toolbar">',
        button("Save comment", "save:comment", "primary"),
        button("Teaching idea", "save:idea"),
        '</div>',
        discussion(ref, records),
        '<details><summary>Rendering details</summary>',
        '<div class="source">%s<br>%s<br>Variant %s'
        '<br>Seed %s</div></details>'
        % (
            escape(ref["source"]),
            escape(ref["key"]),
            escape(ref["variant"]),
            escape(str(ref["seed"] if ref["seed"] is not None else "Fixed")),
        ),
        '</div>',
    ])
    return "".join(parts)


def feedback_page(records, mode):
    groups = feedback.discussions(records)
    if mode == "loved":
        groups = [item for item in groups if item["verdict"] == "love"]
    elif mode == "removal":
        groups = [
            item for item in groups
            if feedback.marked_for_removal(item["visual"], records)
        ]

    title = {
        "feedback": "Visual feedback",
        "loved": "Loved illustrations",
        "removal": "Marked for deletion",
    }[mode]

    parts = [
        '<div class="qbv"><div class="toolbar">',
        button("‹ Collections", "home"),
        '</div><h1>%s</h1>' % title,
    ]

    if mode == "removal":
        parts.append(
            '<div class="sub">These are requests for review. '
            'No illustration or source file has been deleted.</div>'
        )

    if not groups:
        parts.append('<div class="sub">Nothing here yet.</div>')

    for item in groups:
        ref = item["visual"]
        parts.append(
            '<h2>%s</h2><div class="sub">%s · %s</div>'
            % (
                escape(ref["title"]),
                escape(ref["collection"]),
                escape(ref["variant"]),
            )
        )
        parts.append(discussion(ref, records))

    parts.append("</div>")
    return "".join(parts)
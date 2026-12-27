"""The illustrated QuestionBank teaching library.

Role: present · Part of: questionbank/app · Pure

Builds the library surface from catalogue records and teacher preferences.
Cards and pin controls send separate actions to the application host.
"""

from html import escape

from . import covers, catalogue_data, library_data


# ---- Settings (editable) -----------------------------------------------

CSS = """
body{
    background:#fffef8!important;
    margin:0!important;
    padding:0!important;
}
.qbl{
    --paper:#fffef8;
    --pine:#134b3f;
    --ink:#203f36;
    --sub:#63786e;
    --warm:#a4482d;
    --edge:#d2dfd4;
    --wash:#edf3e9;
    color-scheme:light;
    background:var(--paper);
    color:var(--ink);
    font:15px/1.35 -apple-system,system-ui,sans-serif;
    padding:15px 11px 50px;
    max-width:880px;
    margin:auto;
}
.qbl,.qbl *{box-sizing:border-box}
.qbl h1,.qbl h2,.qbl p{margin:0}
.qbl h1{
    font:normal 28px/1.15 Georgia,serif;
    color:var(--pine);
}
.qbl .eyebrow{
    font-size:10px;
    font-weight:800;
    letter-spacing:2px;
    text-transform:uppercase;
    color:var(--warm);
    margin-bottom:6px;
}
.qbl .subtitle{
    font-size:13px;color:var(--sub);
    margin:5px 0 13px;
}
.qbl .searchbox{
    margin:10px 0 15px;
}
.qbl input.ek-input{
    background:#f0f3eb!important;
    color:var(--ink)!important;
    border:1px solid var(--edge)!important;
    border-radius:11px!important;
    padding:11px 12px!important;
    font-size:16px!important;
    width:100%!important;
    -webkit-text-fill-color:var(--ink)!important;
}
.qbl .section-title{
    display:flex;align-items:center;
    gap:8px;margin:20px 0 9px;
}
.qbl .section-title h2{
    font:normal 21px Georgia,serif;
    color:var(--pine);flex:1;
}
.qbl .subtle{
    font-size:12px;color:var(--sub);
}
.qbl .book-grid{
    display:grid;
    grid-template-columns:repeat(2,minmax(0,1fr));
    gap:9px;
}
.qbl .search-grid{align-items:start}
.qbl .book{
    position:relative;
    background:#fffefa;
    border:1px solid var(--edge);
    border-radius:12px;
    overflow:hidden;
}
.qbl .book-main{cursor:pointer;min-height:100%}
.qbl .search-grid .book-main{min-height:0}
.qbl .book-main:active{background:#edf3e9}
.qbl .book-art{
    display:flex;
    align-items:center;
    justify-content:center;
    height:83px;
    padding:5px 9px;
}
.qbl .book-art svg{
    display:block;width:100%;height:100%;
    pointer-events:none;
}
.qbl .book-label{padding:9px 10px 11px}
.qbl .book-name{
    color:var(--pine);
    font-size:14px;
    font-weight:650;
    line-height:1.25;
    overflow-wrap:anywhere;
}
.qbl .book-info{
    font-size:11.5px;
    color:var(--sub);
    margin-top:5px;
    line-height:1.35;
    font-variant-numeric:tabular-nums;
}
.qbl .tier{
    display:inline-block;min-width:16px;padding:0 3px;margin-right:4px;
    border:1px solid var(--pine);border-radius:4px;color:var(--pine);
    font-size:10.5px;font-weight:700;line-height:1.35;text-align:center;
}
.qbl .tier.higher{
    background:var(--warm);border-color:var(--warm);color:#fffef8;
}
.qbl .tiers{display:flex;gap:6px;margin:0 0 4px}
.qbl .tiers span{
    flex:1;text-align:center;padding:9px 4px;border-radius:9px;
    background:var(--wash);color:var(--pine);font-size:13.5px;
    font-weight:600;cursor:pointer;border:1px solid transparent;
}
.qbl .tiers .chosen{
    background:var(--paper);border-color:var(--warm);color:var(--warm);
}
.qbl .facts-link{
    display:flex;align-items:center;gap:10px;margin:0 0 12px;
    padding:12px 14px;border-radius:12px;background:var(--pine);
    color:#fffef8;cursor:pointer;
}
.qbl .facts-link:active{background:#0e3a30}
.qbl .facts-link b{font:normal 19px Georgia,serif;display:block}
.qbl .facts-link small{color:#c9dcd2;font-size:12.5px}
.qbl .facts-link i{
    margin-left:auto;font-style:normal;font-size:24px;color:#c9dcd2;
}
.qbl .bookmark{
    display:flex;
    position:absolute;
    top:0;right:0;
    width:35px;height:35px;
    justify-content:center;
    align-items:center;
    color:#648476;
    font-size:21px;
    cursor:pointer;
    line-height:1;
}
.qbl .bookmark.chosen{color:var(--warm)}
.qbl .family{
    border-top:1px solid var(--edge);
}
.qbl .family:last-child{border-bottom:1px solid var(--edge)}
.qbl .family>summary{
    display:flex;align-items:center;
    gap:11px;padding:12px 2px;
    cursor:pointer;list-style:none;
}
.qbl summary::-webkit-details-marker{display:none}
.qbl .family>summary:after{
    content:"›";color:#6c9281;
    font-size:25px;line-height:1;
    width:19px;text-align:center;
}
.qbl .family[open]>summary:after{transform:rotate(90deg)}
.qbl .family-title{
    font:normal 20px Georgia,serif;
    color:var(--pine);flex:1;
}
.qbl .family-icon{
    display:flex;align-items:center;justify-content:center;
    border-radius:10px;width:57px;height:45px;
}
.qbl .family-icon svg{width:53px;height:40px;pointer-events:none}
.qbl .family-count{
    font:600 12px -apple-system,sans-serif;
    color:var(--sub);
}
.qbl .family>.book-grid{padding:0 0 15px}
.qbl .recent{
    display:flex;align-items:center;
    gap:10px;padding:8px 0;
    border-top:1px solid #e2e9df;
    cursor:pointer;
}
.qbl .recent-name{
    flex:1;font-size:14px;
    font-weight:600;color:var(--pine);
}
.qbl .recent-arrow{color:#7a9b8b;font-size:21px}
.qbl .empty{
    font-size:14px;color:var(--sub);
    padding:12px 0;
}
.qbl .clear{
    color:var(--warm);
    font-weight:600;
    cursor:pointer;
    padding:6px;
}
.qbl .stage-match{
    display:block;color:var(--pine);background:#edf3e9;
    font-size:13px;line-height:1.35;padding:10px;
    min-height:44px;box-sizing:border-box;cursor:pointer;
    border-top:1px solid var(--edge);overflow-wrap:anywhere;
}
.qbl .stage-match b{display:block;color:var(--warm)}
.qbl .stage-match:active{background:#dbe9dc}
.qbl .more-stages summary{
    cursor:pointer;color:var(--pine);font-size:13px;padding:12px 10px;
}
.qbl .family-tools{
    display:flex;gap:9px;
    margin:0 0 9px;
}
.qbl .small-action{
    color:var(--pine);font-size:12px;
    font-weight:600;cursor:pointer;
    padding:7px 10px;background:var(--wash);
    border-radius:8px;
}
@media(min-width:520px){
    .qbl .book-grid{grid-template-columns:repeat(3,minmax(0,1fr))}
    .qbl .book-art{height:100px}
}
@media(min-width:760px){
    .qbl .book-grid{grid-template-columns:repeat(4,minmax(0,1fr))}
}
"""

JS = """
ekTouch.buttons('data-library',function(node){
    var command=node.getAttribute('data-library');
    if(command==='expand'||command==='collapse'){
        document.querySelectorAll('.qbl .family').forEach(function(group){
            group.open=command==='expand';
        });
        return;
    }
    ekSend('library',{command:command});
});
window.ekKeepers=window.ekKeepers||{};
window.ekKeepers.qbLibrary={
    keep:function(){
        return Array.from(document.querySelectorAll('.qbl .family[open]'))
            .map(function(group){return group.id;});
    },
    restore:function(ids){
        if(!ids)return;
        document.querySelectorAll('.qbl .family').forEach(function(group){
            group.open=ids.indexOf(group.id)>=0;
        });
    }
};
"""


# ---- Library components ------------------------------------------------

def tier_marks(tier):
    """F, H or both, from a row's tier such as 'Foundation + Higher'."""
    return "".join(
        '<span class="tier %s">%s</span>' % (name.lower(), name[0])
        for name in library_data.TIERS[1:] if name in tier)


def tier_choice(chosen):
    return '<div class="tiers">%s</div>' % "".join(
        '<span class="%s" data-library="tier:%s" role="button">%s</span>'
        % ("chosen" if name == chosen else "", name, name)
        for name in library_data.TIERS)


def icon(row):
    background = covers.PAPERS.get(row["area"], "#edf3e9")
    return (
        '<div class="family-icon" style="background:%s">%s</div>'
        % (background, covers.illustration(row["key"], row["title"]))
    )


def card(row, pins, query=""):
    key = escape(row["key"], quote=True)
    title = escape(row["title"])
    background = covers.PAPERS.get(row["area"], "#edf3e9")
    pinned = row["key"] in pins

    if row["stages"] is None:
        info = "Open ladder"
    else:
        info = "%d stages · %d questions" % (
            row["stages"], row["questions"])

    # Keep stage actions beside the topic button so a tap has one target.
    links = [
        '<span class="stage-match" role="button" data-library="stage:%s:%d">'
        '<b>Stage %d ›</b>%s</span>' % (key, number, number, escape(stage))
        for number, stage in library_data.stage_matches(row, query)
    ] if query else []
    match = links[0] if links else ""
    if len(links) > 1:
        match += (
            '<details class="more-stages"><summary>%d more</summary>%s</details>'
            % (len(links) - 1, "".join(links[1:]))
        )

    return (
        '<div class="book">'
        '<div class="book-main" data-library="open:%s">'
        '<div class="book-art" style="background:%s">%s</div>'
        '<div class="book-label"><div class="book-name">%s</div>'
        '<div class="book-info">%s</div></div></div>%s'
        '<span class="bookmark%s" data-library="pin:%s" '
        'role="button" aria-label="%s %s">%s</span></div>'
        % (
            key, background,
            covers.illustration(row["key"], row["title"]),
            title, tier_marks(row["tier"]) + info, match,
            " chosen" if pinned else "", key,
            "Unpin" if pinned else "Pin", title,
            "★" if pinned else "☆",
        )
    )


def grid(rows, pins, query=""):
    layout = "book-grid search-grid" if query else "book-grid"
    return '<div class="%s">%s</div>' % (layout, "".join(
        card(row, pins, query) for row in rows
    ))


def heading(title, right=""):
    return (
        '<div class="section-title"><h2>%s</h2>%s</div>'
        % (escape(title), right)
    )


def recent_row(row):
    return (
        '<div class="recent" data-library="open:%s">%s'
        '<div class="recent-name">%s</div>'
        '<span class="recent-arrow">›</span></div>'
        % (escape(row["key"], quote=True), icon(row), escape(row["title"]))
    )


def send_button(name, rows, ready):
    """Every ladder in this group as one folder. ready is "pdf" or
    "goodnotes", and the small button beside it swaps them. The words change
    while they are made (notebook_desk.py), and then a tap stops it."""
    if not ready or len(rows) < 2 or name == catalogue_data.OLDER:
        return ""
    return (
        '<div class="family-tools"><span class="small-action" id="send-%s" '
        'data-library="send:%s">%s</span>'
        '<span class="small-action" data-library="format:%s">%s</span></div>'
        % (escape(name.lower()), escape(name), send_words(len(rows), ready),
           *(("goodnotes", "Use GoodNotes") if ready == "pdf" else
             ("pdf", "Use PDF"))))


def send_words(count, ready="goodnotes"):
    return ("Share all %d as PDFs" if ready == "pdf" else
            "✎ Send all %d to GoodNotes") % count


def family(area, rows, pins, ready=False):
    return (
        '<details class="family" id="collection-%s">'
        '<summary>%s<div class="family-title">%s</div>'
        '<span class="family-count">%d %s</span></summary>'
        '%s</details>'
        % (
            escape(area.lower().replace(" ", "-")), icon(rows[0]), escape(area), len(rows),
            "ladder" if len(rows) == 1 else "ladders",
            send_button(area, rows, ready) + grid(rows, pins),
        )
    )


def content(rows, preferences, query="", ready=False):
    """ready is what whole groups are sent as, or nothing for no button."""
    pins = preferences["pins"]
    tier = preferences.get("tier", "All")
    rows = library_data.in_tier(rows, tier)
    parts = [tier_choice(tier)]

    if query.strip():
        matches = library_data.search(rows, query)
        parts.append(heading(
            "%d result%s" % (
                len(matches), "" if len(matches) == 1 else "s"),
            '<span class="clear" data-library="clear">Clear</span>',
        ))
        if matches:
            parts.append(grid(matches, pins, query))
        else:
            parts.append('<div class="empty">No matching topics or stages.</div>')
        return "".join(parts)

    pinned = library_data.selected(rows, pins)
    recent = library_data.selected(rows, preferences["recent"])

    if pinned:
        parts.append(heading("Pinned"))
        parts.append(send_button("Pinned", pinned, ready))
        parts.append(grid(pinned, pins))

    if recent:
        parts.append(heading("Recently opened"))
        parts.extend(recent_row(row) for row in recent[:3])

    parts.append(heading("Collections"))
    parts.append(
        '<div class="family-tools">'
        '<span class="small-action" data-library="expand">Expand all</span>'
        '<span class="small-action" data-library="collapse">Collapse all</span>'
        '</div>'
    )

    for area, items in catalogue_data.collections(rows).items():
        parts.append(family(area, items, pins, ready))

    if not pinned:
        parts.append(
            '<div class="empty">Tap a star to pin a favourite ladder.</div>'
        )
    return "".join(parts)


FACTS_LINK = (
    '<div class="facts-link" data-library="facts" role="button">'
    '<span><b>Facts cards</b><small>The key facts for every ladder</small>'
    '</span><i>›</i></div>'
)


def page_html(rows, preferences, search_field, ready=False):
    current = library_data.in_use(rows)
    stage_count = sum(row["stages"] or 0 for row in current)
    subtitle = "%d teaching ladders" % len(current)
    if all(row["stages"] is not None for row in rows):
        subtitle += " · %d stages" % stage_count

    return (
        '<div class="qbl">'
        '<div class="eyebrow">GCSE Mathematics</div>'
        '<h1>Teaching library</h1>'
        '<div class="subtitle">%s</div>'
        '%s'
        '<div class="searchbox">%s</div>'
        '<div id="library-content">%s</div></div>'
        % (subtitle, FACTS_LINK, search_field, content(rows, preferences, ready=ready))
    )
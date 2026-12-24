"""QuestionBank's review desk.

Role: present · Part of: questionbank/app · Pure

Groups outstanding blocks by ladder and suggests an unfinished block.
Verdicts remain in Worksheet Studio's edition-aware review history.
"""

from collections import defaultdict
from html import escape

from . import covers


# ---- Review presentation -----------------------------------------------

CSS = """
.qbr{
    padding:15px 12px 40px;
    font:15px/1.4 -apple-system,system-ui,sans-serif;
    background:#fffef8;
    color:#203f36;
}
.qbr *{box-sizing:border-box}
.qbr h1,.qbr h2,.qbr h3{margin:0;font-family:Georgia,serif;font-weight:normal}
.qbr h1{font-size:28px;color:#134b3f}
.qbr h2{font-size:21px;margin:20px 0 10px;color:#134b3f}
.qbr h3{font-size:22px;color:#fffef8}
.qbr .kicker{
    color:#a4482d;font-size:10px;font-weight:800;
    letter-spacing:2px;text-transform:uppercase;margin-bottom:6px;
}
.qbr .intro{font-size:13px;color:#63796e;margin:5px 0 13px}
.qbr .stats{display:flex;gap:7px;margin:13px 0}
.qbr .stat{
    flex:1;min-width:0;background:#edf3e9;
    padding:10px;border-radius:10px;font-size:11px;color:#587568;
}
.qbr .stat strong{
    display:block;font:25px Georgia,serif;color:#134b3f;
}
.qbr .stat.warm{background:#f6e8dd}
.qbr .stat.warm strong{color:#a4482d}
.qbr .suggestion{
    background:#134b3f;color:#fffef8;
    padding:16px;border-radius:13px;margin:12px 0 17px;
}
.qbr .suggestion .kicker{color:#b4d7c4}
.qbr .suggestion .description{
    font-size:13px;line-height:1.45;color:#d6e8dc;margin:8px 0;
}
.qbr .start{
    display:inline-block;background:#fffef8;color:#134b3f;
    font-size:14px;font-weight:700;border-radius:8px;
    padding:10px 15px;cursor:pointer;margin-top:5px;
}
.qbr .send{
    display:inline-block;border:1px solid #aabeb3;border-radius:8px;
    padding:10px 15px;color:#134b3f;font-size:14px;font-weight:700;
    cursor:pointer;
}
.qbr .send:active{background:#edf3e9}
.qbr .block{
    border:1px solid #d4dfd5;border-radius:11px;
    overflow:hidden;margin-bottom:8px;
}
.qbr .block>summary{
    display:flex;align-items:center;gap:10px;
    cursor:pointer;padding:10px;list-style:none;
}
.qbr .block>summary:before{display:none}
.qbr .block>summary::-webkit-details-marker{display:none}
.qbr .block>summary:after{
    content:"›";font-size:23px;color:#779b89;
}
.qbr .block[open]>summary:after{transform:rotate(90deg)}
.qbr .block[open]>summary{background:#edf3e9}
.qbr .mini{
    width:57px;height:43px;display:flex;align-items:center;
    justify-content:center;border-radius:8px;background:#e9f1e7;
}
.qbr .mini svg{width:54px;height:40px}
.qbr .grow{flex:1;min-width:0}
.qbr .name{font-weight:650;color:#134b3f;font-size:15px}
.qbr .meta{font-size:12px;color:#60786b;margin-top:3px}
.qbr .entry{
    padding:12px;border-top:1px solid #e0e8df;cursor:pointer;
}
.qbr .entry:active{background:#ecf2e9}
.qbr .entry-title{color:#134b3f;font-size:14px;font-weight:650}
.qbr .range-label{color:#a4482d;font-size:12px;font-weight:700}
.qbr .track{
    height:5px;background:#e6ede4;border-radius:5px;
    overflow:hidden;margin:9px 0 4px;
}
.qbr .fill{height:100%;background:#4d896f}
.qbr .issue{border-left:3px solid #ad5131;padding-left:12px}
.qbr .note{font-size:13px;line-height:1.45;margin-top:6px;color:#536e60}
"""


def grouped_blocks(rows, waiting):
    titles = {row["key"]: row["title"] for row in rows}
    groups = defaultdict(list)
    for index, entry, counts in waiting:
        groups[entry["ladder"]].append((index, entry, counts))

    for items in groups.values():
        items.sort(key=lambda item: item[1]["first"])

    return sorted(
        groups.items(),
        key=lambda item: titles.get(item[0], item[0]).casefold(),
    )


def next_block(waiting):
    """Prefer started blocks, then the earliest stage of each ladder."""
    if not waiting:
        return None
    return min(
        waiting,
        key=lambda item: (
            not bool(item[2][0] or item[2][1]),
            item[1]["ladder"],
            item[1]["first"],
        ),
    )


def block_title(entry):
    title = entry["title"]
    if ":" in title:
        return title.split(":", 1)[1].strip().capitalize()
    return title


def progress(counts):
    happy, needs, total = counts
    if not happy and not needs:
        return "Not started"
    label = "%d of %d approved" % (happy, total)
    if needs:
        label += " · %d need work" % needs
    return label


def entry_html(index, entry, counts):
    happy, needs, total = counts
    return (
        '<div class="entry" data-qb="review:%d">'
        '<div class="range-label">Stages %d–%d</div>'
        '<div class="entry-title">%s</div>'
        '<div class="track"><div class="fill" style="width:%.1f%%"></div></div>'
        '<div class="meta">%s</div></div>'
        % (
            index, entry["first"], entry["last"],
            escape(block_title(entry)),
            100 * happy / max(total, 1),
            escape(progress(counts)),
        )
    )


def build(rows, waiting, flagged):
    titles = {row["key"]: row["title"] for row in rows}
    groups = grouped_blocks(rows, waiting)
    suggestion = next_block(waiting)

    parts = [
        '<div class="qbr">',
        '<div class="kicker">QuestionBank / Editorial</div>',
        '<h1>Review desk</h1>',
        '<div class="intro">Inspect a teaching sequence or return to a flagged stage.</div>',
        '<div class="send" data-qb="sendfeedback">Send feedback</div>',
        '<div class="stats">',
        '<div class="stat"><strong>%d</strong>Ladders</div>' % len(groups),
        '<div class="stat"><strong>%d</strong>Open blocks</div>' % len(waiting),
        '<div class="stat warm"><strong>%d</strong>Flagged stages</div>' % len(flagged),
        '</div>',
    ]

    if suggestion:
        index, entry, counts = suggestion
        started = bool(counts[0] or counts[1])
        parts.extend([
            '<div class="suggestion">',
            '<div class="kicker">%s</div>' % (
                "Continue reviewing" if started else "Suggested next"),
            '<h3>%s</h3>' % escape(
                titles.get(entry["ladder"], entry["ladder"])),
            '<div class="description">Stages %d–%d · %s</div>'
            % (entry["first"], entry["last"], escape(block_title(entry))),
            '<div class="description">%s</div>' % escape(entry["note"]),
            '<span class="start" data-qb="review:%d">%s　›</span>'
            % (index, "Continue" if started else "Start review"),
            '</div>',
        ])
    else:
        parts.append('<div class="intro">All registered review blocks are complete.</div>')

    if flagged:
        parts.append('<h2>Needs work</h2>')
        for item in flagged:
            parts.append(
                '<div class="entry issue" data-qb="stage:%s:%d">'
                '<div class="range-label">%s · Stage %d</div>'
                '<div class="name">%s</div>'
                '<div class="note">%s</div></div>'
                % (
                    escape(item["ladder"], quote=True), item["stage"],
                    escape(titles.get(item["ladder"], item["ladder"])),
                    item["stage"], escape(item["title"]),
                    escape(item["note"] or "No note recorded"),
                )
            )

    if groups:
        parts.append('<h2>Choose a ladder</h2>')

    for n, (key, entries) in enumerate(groups):
        title = titles.get(key, key)
        parts.append(
            '<details class="block" id="review-group-%d">'
            '<summary><div class="mini">%s</div>'
            '<div class="grow"><div class="name">%s</div>'
            '<div class="meta">%d open %s</div></div></summary>'
            % (
                n, covers.illustration(key, title), escape(title),
                len(entries), "block" if len(entries) == 1 else "blocks",
            )
        )
        parts.extend(entry_html(*item) for item in entries)
        parts.append("</details>")

    parts.append("</div>")
    return "".join(parts)
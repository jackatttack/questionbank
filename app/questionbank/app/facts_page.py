"""The facts cards: the wall that shows them all, and the reader for one.

Role: present · Part of: questionbank/app · Pure

    build(rows, show, busy, failed, pictures)       the wall's markup
    reader(row, show, picture, back, busy, failed)  one card's markup. more
                                                    has its illustrated pages
    picture(row, source)     one card on the wall, patched in when it is drawn

Every button sends one command to FactsDesk through the page:

    close                    from the wall to the library
    back                     from the reader to where it was opened
    show:facts               choose complete cards, or show:recall for gaps
    card:circle.theorems     read one ladder's card
    apply:1 apply:2          choose a set of three reasoning questions
    apply-pdf apply-key apply-share    open either PDF or share student work
    previous next            the card before or after it
    pdf share                the card being read, opened or sent as a PDF
    open-area:Algebra        every card in an area, in one PDF
    share-area:Algebra       the same PDF, to send. all is every card there is
    open-teaching share-teaching    every teaching card, in one PDF
    format:pdf format:goodnotes     what all of these make: export_choice.py
"""

from html import escape

from questionbank import reasoning
from questionbank.worksheet_plans import LEVELS
from . import catalogue_data, covers, export_choice, ladder_menu


# ---- Settings (editable) -----------------------------------------------

SHOWS = (("facts", "Facts", "Everything worth knowing, filled in."),
         ("recall", "Recall", "The same cards with gaps to fill in from "
                              "memory."))

READER_PICTURE = ".qbf-sheet"            # what a pinch enlarges

CSS = """
.qbf .practice{padding:14px 0;border-top:1px solid var(--edge)}
.qbf .practice h2{color:var(--warm);font-size:14px;margin:0 0 6px}
.qbf .practice p{font:18px/1.38 Georgia,serif;margin:0 0 8px}
.qbf .practice summary{padding:11px 0;color:var(--pine);font-weight:600;
    cursor:pointer;min-height:44px;box-sizing:border-box}
.qbf .practice summary:before{content:"+  "}
.qbf .practice details[open] summary:before{content:"−  "}
.qbf .practice summary{list-style:none}
.qbf .explanation{background:var(--wash);color:var(--pine);
    padding:12px;border-radius:8px;font-size:16px;line-height:1.45}
.qbf .book{cursor:pointer}
.qbf .book:active{background:var(--wash)}
.qbf .face{aspect-ratio:210/262;overflow:hidden;background:#fffefa;
    border-bottom:1px solid var(--edge)}
.qbf .face img{display:block;width:100%;pointer-events:none}
.qbf .face .book-art{height:100%;opacity:.5}
.qbf .facts-area{display:flex;align-items:center;gap:7px;margin:20px 0 9px}
.qbf .facts-area h2{flex:1;font:normal 21px Georgia,serif;color:var(--pine)}
.qbf .facts-area .small{flex:0 0 auto;padding:8px 13px;font-size:13px}
.qbf .format{margin:12px 0 4px}
.qbf .busy{background:var(--wash);border-radius:10px;padding:11px 13px;
    font-size:14px;color:var(--pine);margin:10px 0}
.qbf .failed{padding:10px 0}
.qbf.qbm{max-width:880px}
.qbf .bar{display:flex;align-items:center;gap:8px}
.qbf .bar .back{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;
    white-space:nowrap}
.qbf .turn{width:46px;height:40px;border-radius:10px;background:var(--wash);
    color:var(--pine);font-size:25px;line-height:36px;text-align:center;
    cursor:pointer}
.qbf .turn:active{background:#dbe7d8}
.qbf .actions{display:flex;gap:7px;padding:0 0 12px}
.qbf .actions .main{background:var(--pine);border-color:var(--pine);
    color:#fffef8}
.qbf .actions .main:active{background:#0e3a30}
.qbf-sheet{border:1px solid var(--edge);border-radius:8px;overflow:hidden;
    background:#fffefa}
.qbf-sheet img{display:block;width:100%}
.qbf-sheet img+img{border-top:9px solid var(--wash)}
.qbf-sheet .wait{padding:90px 20px;text-align:center;font-size:14px;
    color:var(--sub)}
"""

JS = """
ekTouch.buttons('data-facts',function(node){
    ekSend('facts',{command:node.getAttribute('data-facts')});
});
"""


# ---- Pieces ------------------------------------------------------------

def button(command, name, style):
    return ('<div class="%s" data-facts="%s" role="button">%s</div>'
            % (style, escape(command, quote=True), escape(name)))


def shows(chosen, apply=False):
    options = [("show:" + key, key, name) for key, name, _ in SHOWS]
    if apply:
        options.append(("apply:1", "apply", "Apply"))
    return ('<div class="levels" style="padding:12px 0">%s</div>'
            % "".join(button(command, name,
                             "level chosen" if key == chosen else "level")
                      for command, key, name in options))


def news(busy, failed):
    """Progress or an error, in the space kept for it on the wall."""
    return ('<div class="busy">%s</div>' % escape(busy) if busy else "") + (
        '<div class="failed">%s</div>' % escape(failed) if failed else "")


def slot(key):
    """The id of a card's picture on the wall."""
    return "facts-" + key.replace(".", "-").replace("_", "-")


def picture(row, source):
    """The card itself. Until it is drawn, source is "" and the topic's
    artwork stands in, faded. None means it could not be drawn."""
    if source:
        return '<img src="%s" alt="">' % source
    return ('<div class="book-art" style="background:%s">%s</div>'
            % (covers.PAPERS.get(row["area"], "#edf3e9"),
               covers.illustration(row["key"], row["title"])))


def cell(row, source):
    from . import library_page
    return ('<div class="book" data-facts="card:%s" role="button">'
            '<div class="face" id="%s">%s</div>'
            '<div class="book-label"><div class="book-name">%s</div>'
            '<div class="book-info">%s</div></div></div>'
            % (escape(row["key"], quote=True), slot(row["key"]),
               picture(row, source), escape(row["title"]),
               library_page.tier_marks(row["tier"])))


def pdf_heading(title, opens, shares, format=""):
    """With one button for GoodNotes, or two for a PDF."""
    if format == "goodnotes":
        return ('<div class="facts-area"><h2>%s</h2>%s</div>' % (
            escape(title), button(shares, "✎ GoodNotes", "small ink")))
    return ('<div class="facts-area"><h2>%s</h2>%s%s</div>' % (
        escape(title), button(opens, "PDF", "small"),
        button(shares, "Share", "small")))


def area_heading(value, title, format=""):
    """A heading with every card under it in one file, to open or to send."""
    return pdf_heading(title, "open-area:" + value, "share-area:" + value,
                       format)


# ---- The wall ----------------------------------------------------------

def build(rows, show="facts", busy="", failed="", pictures=None, teaching=0,
          format="", animated=0, enabled=False):
    """rows are the ladders with a card, already filtered by tier. pictures
    is {ladder key: image source}, for the cards drawn so far. teaching is
    how many teaching cards those ladders have. format is what the switch
    says, or "" for no switch."""
    pictures = pictures or {}
    notes = {key: note for key, _, note in SHOWS}
    parts = ['<div class="qbl qbm qbf">',
             button("close", "‹ Library", "back"),
             "<h1>Facts cards</h1>", shows(show),
             '<div class="subtle">%s Tap a card to read or share it.</div>'
             % escape(notes[show]),
             '<div id="facts-news">%s</div>' % news(busy, failed),
             export_choice.switch("facts", "format:", format) if format else "",
             area_heading("all", "All %d cards" % len(rows), format)]
    if teaching:
        parts.append(pdf_heading("%d teaching cards" % teaching,
                                 "open-teaching", "share-teaching", format))
        if animated and format == "goodnotes":
            parts.append(button("motion:" + ("off" if enabled else "on"),
                                "Teaching animations (%d) · %s" %
                                (animated, "On" if enabled else "Off"), "back"))
    for area, items in catalogue_data.collections(rows).items():
        parts.append(area_heading(area, area, format))
        parts.append('<div class="book-grid">%s</div>' % "".join(
            cell(row, pictures.get(row["key"], "")) for row in items))
    parts.append("</div>")
    return "".join(parts)


# ---- The reader --------------------------------------------------------

def practice(key, number):
    """Each explanation starts folded. No answers go into the card PDF."""
    other = 2 if number == 1 else 1
    parts = ['<div class="actions">',
             button("apply:%d" % other, "Try set " + ("B" if other == 2 else "A"),
                    "small"), "</div>"]
    parts.extend(['<div class="actions">',
                  button("apply-pdf", "Worksheet", "small main"),
                  button("apply-key", "Answers", "small"),
                  button("apply-share", "Share sheet", "small"), "</div>"])
    for level, label in zip(LEVELS, reasoning.LABELS):
        prompt, answer = reasoning.discussion(key, level, number)
        parts.append(
            '<div class="practice"><h2>%s · %s</h2><p>%s</p>'
            '<details><summary>Explanation</summary>'
            '<div class="explanation">%s</div></details></div>'
            % ("A" if number == 1 else "B", label, escape(prompt), escape(answer)))
    return "".join(parts)


def reader(row, show, source, back, busy="", failed="", practice_set=0,
           more=(), format=""):
    """back names the page the way back leads to. more has the pictures that
    follow the card, for a ladder with illustrated pages. Scroll to them."""
    sheet = ("".join('<img src="%s" alt="">' % each
                     for each in (source, *more)) if source else
             '<div class="wait">%s</div>' % (
                 "This card could not be drawn." if failed
                 else "Drawing the card…"))
    top = "".join([
        '<div class="qbl qbm qbf"><div class="bar">',
        button("back", "‹ " + back, "back"),
        button("previous", "‹", "turn"), button("next", "›", "turn"),
        "</div><h1>%s</h1>" % escape(row["title"]),
        shows("apply" if practice_set else show, row["key"] in reasoning.SET_A)])
    if practice_set:
        return (top + '<div id="apply-news">' + news(busy, failed)
                + "</div>" + practice(row["key"], practice_set) + "</div>")
    return top + "".join([
        export_choice.switch("facts", "format:", format) if format else "",
        '<div class="actions">', *(
            [button("share", "✎ Send to GoodNotes", "small main")]
            if format == "goodnotes" else
            [button("share", "Share", "small main"),
             button("pdf", "Open PDF", "small")]), "</div>",
        news(busy, failed),
        '<div class="qbf-sheet">%s</div></div>' % sheet])


STYLE = ladder_menu.CSS + CSS

"""The page that shows every facts card, opened from the top of the Library.

Role: present · Part of: questionbank/app · Pure

    build(rows, chosen, recall, busy, failed)   the page's markup

Every button sends one command to FactsDesk through the page:

    close                go back to the library
    show:facts           choose complete cards, or show:recall for gaps
    card:circle.theorems one ladder's card
    area:Algebra         every card in an area, in one PDF
    area:all             every card there is
"""

from html import escape

from . import catalogue_data, covers, ladder_menu


# ---- Settings (editable) -----------------------------------------------

SHOWS = (("facts", "Facts", "Everything worth knowing, filled in."),
         ("recall", "Recall", "The same cards with gaps to fill in from "
                              "memory."))

CSS = """
.qbf .book{cursor:pointer}
.qbf .book:active{background:var(--wash)}
.qbf .together{display:inline-block;color:var(--warm);font-size:13px;
    font-weight:600;padding:8px 2px;cursor:pointer}
.qbf .busy{background:var(--wash);border-radius:10px;padding:11px 13px;
    font-size:14px;color:var(--pine);margin:10px 0}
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


def cell(row):
    from . import library_page
    return ('<div class="book" data-facts="card:%s" role="button">'
            '<div class="book-art" style="background:%s">%s</div>'
            '<div class="book-label"><div class="book-name">%s</div>'
            '<div class="book-info">%s</div></div></div>'
            % (escape(row["key"], quote=True),
               covers.PAPERS.get(row["area"], "#edf3e9"),
               covers.illustration(row["key"], row["title"]),
               escape(row["title"]), library_page.tier_marks(row["tier"])))


# ---- Page --------------------------------------------------------------

def build(rows, show="facts", busy="", failed=""):
    """rows are the ladders with a card, already filtered by tier."""
    notes = {key: note for key, _, note in SHOWS}
    parts = ['<div class="qbl qbm qbf">',
             button("close", "‹ Library", "back"),
             "<h1>Facts cards</h1>",
             '<div class="levels" style="padding:12px 0 6px">%s</div>'
             % "".join(button("show:" + key, name,
                              "level chosen" if key == show else "level")
                       for key, name, _ in SHOWS),
             '<div class="subtle">%s</div>' % escape(notes[show])]
    if busy:
        parts.append('<div class="busy">%s</div>' % escape(busy))
    if failed:
        parts.append('<div class="failed">%s</div>' % escape(failed))
    parts.append(button("area:all", "All %d cards in one PDF" % len(rows),
                        "together"))
    for area, items in catalogue_data.collections(rows).items():
        parts.append('<div class="section-title"><h2>%s</h2></div>'
                     % escape(area))
        parts.append('<div class="book-grid">%s</div>'
                     % "".join(cell(row) for row in items))
        if len(items) > 1:
            parts.append(button("area:" + area, "All %s cards in one PDF"
                                % area, "together"))
    parts.append("</div>")
    return "".join(parts)


STYLE = ladder_menu.CSS + CSS
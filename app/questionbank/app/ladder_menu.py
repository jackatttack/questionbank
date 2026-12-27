"""The menu a ladder opens: teach the ladder, or make a worksheet from it.

Role: present · Part of: questionbank/app · Pure

    build(row, level, busy, made)   the menu's markup

Every button sends one command to WorksheetDesk through the page:

    close                go back to the library
    ladder               open the teaching ladder, at the chosen part
    facts recall         read the facts card, or the same card with gaps
    facts-share          send the facts card as a PDF
    part:higher          choose the part (full, foundation or higher)
    level:easy           choose the worksheet level (easy, medium or hard)
    worksheet            make a new worksheet at the chosen level
    open answers share share-answers    the worksheet made last
    notebook notebook-answers           the same, handwritten for GoodNotes
    look:squared look:highlight         change how GoodNotes pages look
    format:pdf format:goodnotes         what is made: export_choice.py
"""

from html import escape

from questionbank import progression

from . import covers, export_choice, library_page


# ---- Settings (editable) -----------------------------------------------

LEVELS = (
    ("easy", "Easy", "Entry level questions from the start of the ladder."),
    ("medium", "Medium", "The main content, with no extension."),
    ("hard", "Hard", "The last stages and an extension. Mostly Higher where there is any."),
)

PART_NAMES = {"full": "All", "foundation": "Foundation",
              "higher": "Higher"}

CSS = """
.qbm{padding:14px 14px 40px;max-width:560px}
.qbm .back{display:inline-block;color:var(--pine);font-weight:600;
    font-size:15px;padding:8px 12px 8px 4px;cursor:pointer}
.qbm .hero{display:flex;align-items:center;gap:14px;margin:6px 0 18px}
.qbm .hero-art{flex:0 0 118px;height:88px;border-radius:12px;padding:7px;
    display:flex;align-items:center;justify-content:center}
.qbm .hero-art svg{width:100%;height:100%;pointer-events:none}
.qbm .hero h1{font-size:25px}
.qbm .hero .subtle{margin-top:5px}
.qbm .choice{border:1px solid var(--edge);border-radius:14px;
    background:#fffefa;margin-bottom:12px;overflow:hidden}
.qbm .go{display:flex;align-items:center;gap:10px;padding:17px 15px;
    cursor:pointer}
.qbm .go:active{background:var(--wash)}
.qbm .go-words{flex:1}
.qbm .go-name{font:normal 21px Georgia,serif;color:var(--pine)}
.qbm .go-note{font-size:13px;color:var(--sub);margin-top:3px}
.qbm .arrow{color:#6c9281;font-size:26px;line-height:1}
.qbm .solid{background:var(--pine)}
.qbm .solid:active{background:#0e3a30}
.qbm .solid .go-name{color:#fffef8}
.qbm .solid .go-note,.qbm .solid .arrow{color:#c9dcd2}
.qbm .levels{display:flex;gap:7px;padding:12px 12px 6px}
.qbm .level{flex:1;text-align:center;padding:12px 4px;border-radius:10px;
    background:var(--wash);color:var(--pine);font-weight:600;font-size:15px;
    cursor:pointer;border:1px solid transparent}
.qbm .level.chosen{background:#fffefa;border-color:var(--warm);
    color:var(--warm)}
.qbm .gap{height:7px}
.qbm .level-note{font-size:13px;color:var(--sub);padding:4px 14px 14px}
.qbm .made{border-top:1px solid var(--edge);padding:12px 12px 13px}
.qbm .made-name{font-size:14px;font-weight:600;color:var(--pine);
    padding:0 3px 9px}
.qbm .made-row{display:flex;gap:7px;margin-bottom:7px}
.qbm .made-row:last-child{margin-bottom:0}
.qbm .small{flex:1;text-align:center;padding:11px 3px;border-radius:9px;
    border:1px solid #aabeb3;color:var(--pine);font-weight:600;
    font-size:14px;cursor:pointer}
.qbm .small:active{background:var(--wash)}
.qbm .ink{color:var(--warm);border-color:#dcb9ab}
.qbm .ink-switch{color:var(--warm);border:1px dashed #dcb9ab;font-weight:400}
.qbm .failed{font-size:13px;color:var(--warm);padding:0 14px 14px}
""" + export_choice.CSS + """
.qbm .format{margin:0 0 12px}
"""

JS = """
ekTouch.buttons('data-menu',function(node){
    ekSend('menu',{command:node.getAttribute('data-menu')});
});
"""


# ---- Pieces ------------------------------------------------------------

def button(command, name, style):
    return ('<div class="%s" data-menu="%s" role="button">%s</div>'
            % (style, command, escape(name)))


def choice(command, name, note, style=""):
    return ('<div class="go %s" data-menu="%s" role="button">'
            '<div class="go-words"><div class="go-name">%s</div>'
            '<div class="go-note">%s</div></div>'
            '<span class="arrow">›</span></div>'
            % (style, command, escape(name), escape(note)))


def hero(row):
    info = ""
    if row["stages"] is not None:
        info = "%d stages · %d questions" % (row["stages"], row["questions"])
    info = library_page.tier_marks(row["tier"]) + info
    return ('<div class="hero"><div class="hero-art" style="background:%s">'
            '%s</div><div><h1>%s</h1><div class="subtle">%s</div></div></div>'
            % (covers.PAPERS.get(row["area"], "#edf3e9"),
               covers.illustration(row["key"], row["title"]),
               escape(row["title"]), info))


def notebook_rows(look):
    """Sending the worksheet to GoodNotes. look is what the two switches say
    now."""
    paper, titles = look
    return ('<div class="made-row">%s%s</div><div class="made-row">%s%s</div>'
            % (button("notebook", "✎ Worksheet", "small ink"),
               button("notebook-answers", "✎ Answers", "small ink"),
               button("look:squared", paper, "small ink-switch"),
               button("look:highlight", titles, "small ink-switch")))


def made_panel(made, look=None):
    """The worksheet made last, ready to open again or send. With a look it is
    for GoodNotes, and otherwise a PDF."""
    if look:
        return ('<div class="made"><div class="made-name">%s</div>%s</div>'
                % (escape(made["name"]), notebook_rows(look)))
    return ('<div class="made"><div class="made-name">%s</div>'
            '<div class="made-row">%s%s</div><div class="made-row">%s%s</div>'
            '</div>' % (
                escape(made["name"]),
                button("open", "Open again", "small"),
                button("answers", "Answers", "small"),
                button("share", "Share", "small"),
                button("share-answers", "Share answers", "small")))


def parts_of(row):
    """What the Ladder button can open: only a ladder with both tiers has a
    choice."""
    plan = progression.placed(row["key"], row["version"])
    return progression.available(plan) if plan else ("full",)


def part_note(row, part):
    """The stages a part covers, such as 'Stages 19–25'."""
    plan = progression.placed(row["key"], row["version"])
    if plan is None:
        return "Teach it step by step"
    first, last = plan.bounds(part)
    note = "Stages %d–%d" % (first + 1, last)
    if part == "foundation" and plan.higher_early:
        early = [str(stage) for stage in plan.higher_early]
        note += ", with %s marked Higher" % (
            "stage " + early[0] if len(early) == 1 else
            "stages %s and %s" % (", ".join(early[:-1]), early[-1]))
    return note


def choices(kind, options, chosen):
    """A row of buttons, one of them chosen. options are (value, name)."""
    return '<div class="levels">%s</div>' % "".join(
        button("%s:%s" % (kind, value), name,
               "level chosen" if value == chosen else "level")
        for value, name in options)


# ---- Menu --------------------------------------------------------------

def facts_panel(busy, failed, pages=0, format=""):
    """The facts card and its recall page. pages counts what follows it."""
    note = ("The key facts, then %d illustrated pages" % pages if pages
            else "The key facts on one page")
    parts = ['<div class="choice">',
             choice("facts", "Facts card", busy or note),
             '<div class="made"><div class="made-row">%s%s</div></div>'
             % (button("recall", "Recall version", "small"),
                button("facts-share", "✎ GoodNotes", "small ink")
                if format == "goodnotes" else
                button("facts-share", "Share", "small"))]
    if failed:
        parts.append('<div class="failed">%s</div>' % escape(failed))
    return "".join(parts + ["</div>"])


def build(row, level, part="full", busy="", made=None, failed="",
          planned=True, facts=False, facts_busy="", facts_failed="",
          look=None, facts_pages=0, format=""):
    """part is the ladder part chosen. busy is a progress message, made the last worksheet, failed an error.
    planned is False for a ladder that has no worksheet plan yet. facts is
    True for a ladder with a facts card, with its own progress and error.
    look is for notebook_rows, when format is "goodnotes". format is what the
    switch says, or "" for no switch."""
    names = {key: name for key, name, _ in LEVELS}
    notes = {key: note for key, _, note in LEVELS}
    offered = parts_of(row)
    parts = ['<div class="qbl qbm">', button("close", "‹ Library", "back"),
             hero(row), '<div class="choice">',
             choice("ladder", "Ladder", part_note(row, part))]
    if len(offered) > 1:
        order = [name for name in PART_NAMES if name in offered]
        parts.append(choices("part", [(name, PART_NAMES[name])
                                      for name in order], part)
                     + '<div class="gap"></div>')
    parts.append("</div>")
    if format and (facts or planned):
        parts.append(export_choice.switch("menu", "format:", format))
    if facts:
        parts.append(facts_panel(facts_busy, facts_failed, facts_pages, format))
    if not planned:
        parts.append('<div class="subtle">Worksheets have not been planned '
                     'for this ladder yet.</div></div>')
        return "".join(parts)

    parts.extend([
        '<div class="choice">',
        choice("worksheet", "Worksheet",
               busy or "Make a new %s homework sheet" % names[level].lower(),
               "solid"),
        choices("level", [(key, name) for key, name, _ in LEVELS], level),
        '<div class="level-note">%s</div>' % escape(notes[level])])
    if failed:
        parts.append('<div class="failed">%s</div>' % escape(failed))
    if made:
        parts.append(made_panel(made, look))
    parts.append("</div></div>")
    return "".join(parts)
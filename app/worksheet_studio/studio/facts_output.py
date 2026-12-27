"""Makes the facts card PDFs, and says where they are kept.

Role: store · Part of: worksheet_studio/facts

    prepare([row], recall=False)     one card, as a PDF
    prepare(rows, name="Algebra")    several cards in one PDF
    prepare([row], by_hand=True)     plain, ready to be written out as ink
    prepare([row], pages=...)        the card, then these illustrated pages,
                                     from questionbank/reference_pages.py

rows are Library rows: each needs its key, title and tier. PDFs stay in
local/facts. A PDF is made again only when its card or the design has
changed, so an edited card is never shown out of date.
"""

import hashlib

from questionbank import facts

from . import apply_paper, facts_paper, library, output, page_picture

HOME = library.HOME / "facts"


def card_name(rows, recall=False, name=""):
    title = name or rows[0]["title"]
    return "%s - %s" % (title, "Recall" if recall else "Facts")


def prepare(rows, recall=False, name="", home=HOME, by_hand=False, pages=()):
    source = facts_paper.book(
        [(facts.CARDS[row["key"]], row["title"], row["tier"])
         for row in rows], recall, by_hand)
    if pages:
        from . import reference_drawings     # only a few ladders need the pen
        source += "\n" + page_picture.source(reference_drawings.pictures(pages))
    path = home / (card_name(rows, recall, name) + ".pdf")
    return cached_pdf(path, source)


def prepare_apply(row, number, answers=False, home=HOME):
    source = apply_paper.source(row, number, answers)
    name = "%s - Apply %s%s.pdf" % (
        row["title"], "A" if number == 1 else "B",
        " explanations" if answers else "")
    return cached_pdf(home / "apply" / row["key"] / name, source)


def cached_pdf(path, source):
    mark = path.with_suffix(".txt")      # which source the PDF came from
    digest = hashlib.sha256(source.encode("utf-8")).hexdigest()
    if (path.is_file() and mark.is_file()
            and mark.read_text(encoding="utf-8") == digest):
        return str(path)

    with output.LOCK:                    # one Typst engine for the whole app
        data = output.kits.typst().compile(source)
        if not data.startswith(b"%PDF"):
            raise ValueError("Typst did not produce a PDF")
        path.parent.mkdir(parents=True, exist_ok=True)
        output.write(path, data)
        output.write(mark, digest.encode("utf-8"))
    return str(path)
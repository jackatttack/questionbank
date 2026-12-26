"""A whole ladder or worksheet as a handwritten GoodNotes document.

Role: clean, store · Part of: worksheet_studio/ink

    path = make(pdf_path, squared=False, highlight=True, vectors=False)

The PDF the Studio already makes is written out again by goodink, page for
page, as ink that can be lassoed, recoloured and written over. The layout,
wording and drawings stay those of the PDF.

Documents go in local/goodnotes. GoodNotes keeps its own copy of anything it
opens, so only the newest few stay here.
"""

import os
import time
from pathlib import Path

from goodink import my_hand, write_document
from goodink.whole_page import write_pages

from . import library

# ---- Settings (editable) ---------------------------------------------

HOME = library.HOME / "goodnotes"
KEEP = 6                 # how many documents to keep


def tidy(home, keep=KEEP):
    """Delete all but the newest documents."""
    made = sorted(home.glob("*.goodnotes"), key=lambda p: p.stat().st_mtime,
                  reverse=True)
    for old in made[keep:]:
        try:
            old.unlink()
        except OSError:
            pass                         # another app may still be reading it


def make(pdf_path, squared=False, highlight=True, vectors=False,
         progress=None, home=HOME):
    """(path, characters that could not be written), or None if stopped.

    vectors is True for a ladder that prints its vectors bold. progress(done,
    total) is called after each page, and stops the work by returning False.
    """
    pdf_path = Path(pdf_path)
    result = write_pages(
        pdf_path.read_bytes(), my_hand(), progress=progress,
        paper="squared" if squared else "answers", highlight=highlight,
        underline_bold=vectors)
    if result is None:
        return None
    path = home / (pdf_path.stem + ".goodnotes")
    # Written beside its real name first, so a half-made one is never sent.
    unfinished = home / ("%d.part" % time.time_ns())
    try:
        write_document(str(unfinished), pdf_path.stem, result.pages)
        os.replace(str(unfinished), str(path))
    finally:
        if unfinished.exists():
            unfinished.unlink()
    tidy(home)
    return str(path), sorted(result.missing)

"""A whole ladder or worksheet as a handwritten GoodNotes document.

Role: clean, store · Part of: worksheet_studio/ink

    path = make(pdf_path, squared=False, highlight=True, vectors=False)
    path = pack("Number", paths)         several documents as one folder

The PDF the Studio already makes is written out again by goodink, page for
page, as ink that can be lassoed, recoloured and written over. The layout,
wording and drawings stay those of the PDF. A front page is the exception: it
is the paper of its own page, printed, so that it reads well on the shelf.

Documents go in local/goodnotes. GoodNotes keeps its own copy of anything it
opens, so only the newest few stay here.
"""

import io
import json
import os
import time
import zipfile
from pathlib import Path

from goodink import Page, my_hand, write_document
from goodink.whole_page import write_pages

from touchmaths import render

from . import library, output

# ---- Settings (editable) ---------------------------------------------

HOME = library.HOME / "goodnotes"
KEEP = 6                 # how many documents to keep
KEEP_FOLDERS = 2         # how many folders of documents
THUMBNAIL = 499          # its height in pixels, as GoodNotes writes them


def tidy(home, keep=KEEP, kind="*.goodnotes"):
    """Delete all but the newest documents."""
    made = sorted(home.glob(kind), key=lambda p: p.stat().st_mtime,
                  reverse=True)
    for old in made[keep:]:
        try:
            old.unlink()
        except OSError:
            pass                         # another app may still be reading it


def front_sheet(source):
    """(page, its thumbnail or None) for the Typst of a front page."""
    with output.LOCK:
        pdf = output.kits.typst().compile(source)
        try:
            from PIL import Image
            picture = Image.open(render.card_pictures(source)[0]).convert("RGB")
        except Exception as error:       # only the shelf picture is lost
            print("No thumbnail for the front page:", error)
            return Page(pdf), None
    wide = round(picture.width * THUMBNAIL / picture.height)
    out = io.BytesIO()
    picture.resize((wide, THUMBNAIL)).save(out, "JPEG", quality=85)
    return Page(pdf), out.getvalue()


def make(pdf_path, squared=False, highlight=True, vectors=False, front="",
         progress=None, home=HOME, keep=KEEP):
    """(path, characters that could not be written), or None if stopped.

    pdf_path is the ladder without its front page; front is that page's
    Typst, or nothing.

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
    pages, thumbnail = result.pages, None
    if front:
        cover, thumbnail = front_sheet(front)
        pages = [cover] + pages
    path = home / (pdf_path.stem + ".goodnotes")
    # Written beside its real name first, so a half-made one is never sent.
    unfinished = home / ("%d.part" % time.time_ns())
    try:
        write_document(str(unfinished), pdf_path.stem, pages,
                       thumbnail=thumbnail)
        os.replace(str(unfinished), str(path))
    finally:
        if unfinished.exists():
            unfinished.unlink()
    tidy(home, keep)
    return str(path), sorted(result.missing)


# ---- A folder of documents -----------------------------------------------

def folder_list(name):
    """The hidden file that tells GoodNotes which folders a zip holds."""
    folders = [{"color": "blue", "symbol": "none", "path": name}]
    text = json.dumps({"compatibilityVersion": 1, "items": folders},
                      separators=(",", ":"), ensure_ascii=False)
    return text.replace("/", "\\/")


def pack(name, paths, home=HOME):
    """One zip that GoodNotes opens as a folder called name. Its layout is
    that of a GoodNotes backup, so the documents arrive beside what is
    already there."""
    names = [Path(document).name for document in paths]
    if len(set(names)) < len(names):
        raise ValueError("Two documents share a name, so one would be lost")
    home.mkdir(parents=True, exist_ok=True)
    path = home / ("QuestionBank %s.zip" % name)
    unfinished = home / ("%d.part" % time.time_ns())
    try:
        # The documents are zipped already, so they are only stored.
        with zipfile.ZipFile(str(unfinished), "w", zipfile.ZIP_STORED) as archive:
            archive.writestr(".goodnotesmeta", folder_list(name))
            for document, filename in zip(paths, names):
                archive.write(str(document), "%s/%s" % (name, filename))
        os.replace(str(unfinished), str(path))
    finally:
        if unfinished.exists():
            unfinished.unlink()
    tidy(home, KEEP_FOLDERS, "*.zip")
    return str(path)

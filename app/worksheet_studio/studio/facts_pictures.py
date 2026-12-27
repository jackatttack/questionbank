"""Facts cards as pictures: a small one for the wall, a big one to read.

Role: store · Part of: worksheet_studio/facts

    prepare(row, recall=False)
        -> {"key", "recall", "pdf", "small", "big"}, all paths
    prepare(row, pages=...)
        -> the same, with "more": {page key: path} for the illustrated pages

The pictures are drawn from the card's own PDF, so they always match what is
printed and shared. They are kept beside it in local/facts/pictures, and drawn
again only when the card changes. Call it on a background thread: the first
time, each card is typeset.
"""

from PIL import Image

from touchmaths import render

from . import facts_output


# ---- Settings (editable) -----------------------------------------------

SIZES = {"small": 420, "big": 1400}      # pixels wide
QUALITY = {"small": 80, "big": 88}       # JPEG quality


def prepare(row, recall=False, home=facts_output.HOME, pages=()):
    pdf = facts_output.prepare([row], recall, home=home, pages=pages)
    # facts_output writes this mark beside the PDF: it changes with the card.
    digest = (home / (facts_output.card_name([row], recall) + ".txt")
              ).read_text(encoding="utf-8")[:16]
    folder = home / "pictures"
    stem = "%s-%s-" % (row["key"], "recall" if recall else "facts")
    paths = {size: folder / ("%s%s-%s.jpg" % (stem, digest, size))
             for size in SIZES}
    more = {page.key: folder / ("%s%s-%s.jpg" % (stem, digest, page.key))
            for page in pages}
    if not all(path.is_file() for path in (*paths.values(), *more.values())):
        folder.mkdir(parents=True, exist_ok=True)
        for old in folder.glob(stem + "*"):
            if digest not in old.name:
                old.unlink()
        printed = render.sheet_pages(pdf)
        if len(printed) != 1 + len(more):
            raise ValueError("Expected %d pages, found %d" % (
                1 + len(more), len(printed)))
        draw(printed[0]["image"], paths)
        for path, page in zip(more.values(), printed[1:]):
            draw(page["image"], {"big": path})
    made = {"key": row["key"], "recall": recall, "pdf": pdf,
            "small": str(paths["small"]), "big": str(paths["big"])}
    if more:
        made["more"] = {key: str(path) for key, path in more.items()}
    return made


def draw(page, paths):
    """Save the page's picture at each size, never enlarged."""
    with Image.open(page) as opened:
        picture = opened.convert("RGB")
    for size, path in paths.items():
        wide = min(SIZES[size], picture.width)
        tall = round(picture.height * wide / picture.width)
        part = path.with_suffix(".part")
        picture.resize((wide, tall), Image.LANCZOS).save(
            part, "JPEG", quality=QUALITY[size])
        part.replace(path)

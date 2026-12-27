"""Render in a worker. Never overwrite the original ReportLab exports."""

import threading, os, tempfile, json
from pathlib import Path
from touchmaths import kits, render
from questionbank import ladders
from . import paper, library

LOCK = threading.Lock()


def write(path, data):
    with tempfile.NamedTemporaryFile(dir=str(path.parent), delete=False) as temp:
        temp.write(data)
    os.replace(temp.name, str(path))


def tidy(home=library.HOME, keep=30):
    """Delete the oldest rendered PDFs beyond the newest `keep`.

    Each sets/<id>/ folder keeps its sheet.json, so Saved sets is
    untouched; only the render subfolders (one per Typst source) go.
    prepare() rebuilds any deleted PDF on demand. Returns how many went.
    """
    import shutil
    renders = [p for p in (home / "sets").glob("*/*") if p.is_dir()]
    renders.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    with LOCK:
        for old in renders[keep:]:
            shutil.rmtree(str(old), ignore_errors=True)
    return len(renders[keep:])


def prepare(sheet, home=library.HOME, mode="ladder", grades=True,
            stages=None, wanted=None, ending=(), front="", title=None):
    """wanted() is asked when this job's turn comes. False skips the work,
    because the teacher has since opened something else. front is the Typst
    of a page to put before the first; it must not count as page 1.
    title names the file. Without it, ladders on one topic share a name."""
    folder = home / "sets" / sheet["id"]
    with LOCK:
        if wanted is not None and not wanted():
            return None
        folder.mkdir(exist_ok=True, parents=True)
        snapshot = folder / "sheet.json"
        if not snapshot.exists():
            write(snapshot, json.dumps(sheet, ensure_ascii=False).encode())
        if mode == "ladder":
            source = paper.source(sheet, cards=True, stages=stages)
            if ending:
                from . import challenge_paper
                source += "\n#pagebreak()\n" + challenge_paper.cards(ending)
            images = render.card_pictures(source)
            first, last = stages or (1, len(sheet["sections"]))
            if len(images) != last - first + 1 + len(ending):
                raise ValueError("Unexpected number of preview sections")
            return [render.data_uri(p) for p in images]
        key = mode == "key"
        if mode == "worked":
            edition = sheet["ladder"], sheet["version"]

            if edition == ("linear.full", 3):
                from . import linear_solutions
                source = linear_solutions.source(sheet, stages)
            elif edition == ("expanding.full", 2):
                from . import expanding_solutions
                source = expanding_solutions.source(sheet)
            elif ladders.parent(edition[0]) == "fractions.full":
                from . import fraction_solutions
                source = fraction_solutions.source(sheet)
            else:
                raise ValueError(
                    "Worked solutions unavailable for this edition"
                )

            suffix = " Worked solutions"
            if stages and edition == ("linear.full", 3):
                suffix += " stages %d-%d" % stages
        elif mode in ("guided", "lesson"):
            # With its teaching cards inside. A lesson is a finished PDF.
            # Guided leaves empty pages, which notebook.make fills with ink.
            from . import guided_lesson
            source = guided_lesson.source(sheet, grades, stages,
                                          drawn=mode == "lesson")
            suffix = " Guided lesson" + (
                " stages %d-%d" % stages if stages else "")
        else:
            source = paper.source(sheet, key=key, grades=grades,
                                  stages=stages)
            suffix = (" Answers" if key else "") + (
                " stages %d-%d" % stages if stages else "")

        label = str(sheet["seed"] or "A")
        if ending:
            from . import challenge_paper
            source = challenge_paper.append(source, ending, "Set " + label,
                                            key or mode == "worked")
        if front:
            source = front + "\n" + source
        title = title or getattr(ladders.LADDERS.get(sheet["ladder"]), "TITLE",
                                 sheet["topic"])
        name = title.replace(":", "") + " - " + label + suffix + ".pdf"
        dest = folder / ladders.digest(source)[:16] / name
        if not dest.exists():
            dest.parent.mkdir(exist_ok=True)
            data = kits.typst().compile(source)
            if not data.startswith(b"%PDF"):
                raise ValueError("Typst did not produce a PDF")
            write(dest, data)
        return str(dest)
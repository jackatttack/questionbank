"""Makes the worksheet and answer PDFs, and says where they are kept.

Role: store · Part of: worksheet_studio/worksheets

    prepare(bank, request)                 -> path of the worksheet
    prepare(bank, request, answers=True)   -> path of its answers

A request is {"ladder", "title", "level", "number"}. The number is printed
on both PDFs and decides the questions, so the same request always gives
the same worksheet. PDFs stay in local/worksheets until you delete them.
"""

from questionbank import challenges, worksheets

from . import library, output, worksheet_paper

HOME = library.HOME / "worksheets"
PRINT_EDITION = "print-v2"


def sheet_name(request):
    return "%s - %s %d" % (request["title"], request["level"].capitalize(),
                           request["number"])


def prepare(bank, request, answers=False, home=HOME):
    name = sheet_name(request) + (" answers" if answers else "") + ".pdf"
    # A previous build may have cached only the student PDF. Keep the
    # new pair together without deleting or overwriting that old copy.
    folder = home / request["ladder"] / PRINT_EDITION
    extra = challenges.homework(request["ladder"], request["level"], request["number"])
    if extra:
        folder = folder / "hard-ending-v1"
    path = folder / name
    if path.is_file():
        return str(path)

    worksheet = worksheets.build(
        bank, request["ladder"], request["level"], request["number"])
    source = worksheet_paper.source(
        worksheet, title=request["title"], key=answers)
    if extra:
        from . import challenge_paper
        reference = "Hard   ·   Sheet %d" % request["number"]
        source = challenge_paper.append(source, [extra], reference, answers, further=False)
    # One Typst engine serves the whole app, so ladders and worksheets
    # take turns.
    with output.LOCK:
        data = output.kits.typst().compile(source)
        if not data.startswith(b"%PDF"):
            raise ValueError("Typst did not produce a PDF")
        path.parent.mkdir(parents=True, exist_ok=True)
        output.write(path, data)
    return str(path)
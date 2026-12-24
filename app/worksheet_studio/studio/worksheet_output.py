"""Makes the worksheet and answer PDFs, and says where they are kept.

Role: store · Part of: worksheet_studio/worksheets

    prepare(bank, request)                 -> path of the worksheet
    prepare(bank, request, answers=True)   -> path of its answers

A request is {"ladder", "title", "level", "number"}. The number is printed
on both PDFs and decides the questions, so the same request always gives
the same worksheet. PDFs stay in local/worksheets until you delete them.
"""

from questionbank import worksheets

from . import library, output, worksheet_paper

HOME = library.HOME / "worksheets"


def sheet_name(request):
    return "%s - %s %d" % (request["title"], request["level"].capitalize(),
                           request["number"])


def prepare(bank, request, answers=False, home=HOME):
    name = sheet_name(request) + (" answers" if answers else "") + ".pdf"
    path = home / request["ladder"] / name
    if path.is_file():
        return str(path)

    worksheet = worksheets.build(
        bank, request["ladder"], request["level"], request["number"])
    source = worksheet_paper.source(
        worksheet, title=request["title"], key=answers)
    # One Typst engine serves the whole app, so ladders and worksheets
    # take turns.
    with output.LOCK:
        data = output.kits.typst().compile(source)
        if not data.startswith(b"%PDF"):
            raise ValueError("Typst did not produce a PDF")
        path.parent.mkdir(parents=True, exist_ok=True)
        output.write(path, data)
    return str(path)
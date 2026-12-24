"""Finds Typst for touchmaths, in the copy that ships with QuestionBank.

Role: gather · Part of: touchmaths

    typst = kits.typst()        # Foundry's Typst: typst.compile(source)

The full touchmaths also finds algebrakit and numberkit. QuestionBank uses
neither, so this copy goes straight to Foundry, in Documents/foundry.
"""


class MissingKit(RuntimeError):
    """A kit touchmaths needs could not be imported."""


def typst():
    try:
        from foundry import typst as found
    except ImportError as error:
        raise MissingKit("Foundry did not load. Run Update QuestionBank.py, "
                         "then reopen Pythonista. (%s)" % error)
    return found

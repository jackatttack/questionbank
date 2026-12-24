"""Open a PDF in Folio, Anvil's reader, from another Editorkit window.

Role: run · Part of: questionbank/app

Folio belongs to Anvil, and anvil.workstation.open_folio opens or reuses
its window. That function expects Anvil's own run page, so FolioDesk
stands in for it with the three things it reads. If Folio is missing or
fails, iOS Quick Look shows the PDF instead. A missing one is normal: a
teacher testing QuestionBank has no Anvil.
"""

from pathlib import Path
from types import SimpleNamespace

DOCUMENTS = Path(__file__).resolve().parents[3]


class FolioDesk:
    """One Folio reader, owned by one window. Call on the main thread."""

    def __init__(self, window):
        self.window = window
        self.model = SimpleNamespace(project_root=str(DOCUMENTS))
        self._folio_reader = None

    def show(self, path):
        try:
            from anvil import workstation
            relative = str(Path(path).resolve().relative_to(DOCUMENTS))
            reader = workstation.open_folio(self, relative)
            if self.window.place == "console" and (
                    reader.window.can_use_console()):
                reader.window.when_still(lambda window: window.to_console())
        except ImportError:                  # no Anvil on this phone
            import console
            console.quicklook(str(path))
        except Exception as error:
            import console
            print("QuestionBank could not use Folio:", repr(error))
            console.quicklook(str(path))
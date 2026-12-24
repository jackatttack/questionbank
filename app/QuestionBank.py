"""Open QuestionBank. This is the script the wrench menu runs.

Role: run · Part of: questionbank/release · Entry

Installed as Documents/QuestionBank/QuestionBank.py, beside the folders below.
Foundry sits next to it, in Documents/foundry.
"""

from pathlib import Path
import sys

HOME = Path(__file__).resolve().parent

# First in the list is searched first.
FOLDERS = (
    HOME / "questionbank",
    HOME / "worksheet_studio",
    HOME / "shared",
    HOME.parent / "foundry",
)
for folder in reversed(FOLDERS):
    if str(folder) in sys.path:
        sys.path.remove(str(folder))
    sys.path.insert(0, str(folder))

import editorkit as ek


def main():
    from app.application import main as open_application
    return open_application()


if __name__ == "__main__":
    ek.run_tool(main)

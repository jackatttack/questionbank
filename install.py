"""Install or update QuestionBank in Pythonista.

Role: run · Part of: questionbank/release · Entry

Run it once to install, and again at any time to update. It puts three
things in place, and skips any that are already up to date:

    editorkit       the windows          site-packages-3/editorkit
    Foundry         the PDF engine       Documents/foundry
    QuestionBank    the app              Documents/QuestionBank

Then it adds QuestionBank to the wrench menu. Reviews, worksheets and saved
sets live in folders called local, which are never touched. A Foundry folder
this installer did not make is used as it is and never changed.

Each repository has a small file that names its release, read first so that
an update downloads only what changed. Every download is unpacked and checked
before anything already installed is replaced.
"""

import importlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
import urllib.request
import zipfile


# ---- Settings (editable) -----------------------------------------------

OWNER = "jackatttack"
BRANCH = "main"
RAW = "https://raw.githubusercontent.com/%s/%s/%s/%s"
ZIP = "https://github.com/%s/%s/archive/refs/heads/%s.zip"
TIMEOUT = 90                        # seconds without any data

WRENCH_TITLE = "QuestionBank"
WRENCH_ICON = "Primaries_Book"
WRENCH_COLOUR = "#319879"


# ---- Rules (do not tune) -----------------------------------------------

DOCUMENTS = Path(os.path.expanduser("~/Documents"))
SITE_PACKAGES = DOCUMENTS / "site-packages-3"
FOUNDRY = DOCUMENTS / "foundry"
HOME = DOCUMENTS / "QuestionBank"
STAMP = "release.json"


# ---- Reading releases --------------------------------------------------

def read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def fetch(url):
    return urllib.request.urlopen(url, timeout=TIMEOUT)


def latest(repo, name=STAMP):
    """What the repository says its newest release is."""
    with fetch(RAW % (OWNER, repo, BRANCH, name)) as reply:
        return json.loads(reply.read().decode("utf-8"))


def download(repo, folder):
    """Unpack the repository inside folder. Returns its top folder."""
    archive = folder / (repo + ".zip")
    with fetch(ZIP % (OWNER, repo, BRANCH)) as reply, archive.open("wb") as out:
        done = shown = 0
        while True:
            piece = reply.read(262144)
            if not piece:
                break
            out.write(piece)
            done += len(piece)
            if done - shown >= 5000000:
                shown = done
                print("    %d MB" % (done // 1000000))
    unpacked = folder / repo
    with zipfile.ZipFile(archive) as opened:
        opened.extractall(unpacked)     # checks each file as it goes
    archive.unlink()
    tops = [path for path in unpacked.iterdir() if path.is_dir()]
    if len(tops) != 1:
        raise RuntimeError("The %s download was not what was expected" % repo)
    return tops[0]


def replace(source, target):
    """Put source at target. The old copy goes only once the new one is
    beside it, so a failed copy leaves the old one working."""
    fresh = target.with_name(target.name + ".new")
    old = target.with_name(target.name + ".old")
    for leftover in (fresh, old):
        if leftover.is_dir():
            shutil.rmtree(leftover)
        elif leftover.exists():
            leftover.unlink()
    target.parent.mkdir(parents=True, exist_ok=True)
    if source.is_dir():
        shutil.copytree(source, fresh)
    else:
        shutil.copy2(source, fresh)
    if target.exists():
        target.rename(old)
    try:
        fresh.rename(target)
    except OSError:
        if old.exists():
            old.rename(target)
        raise
    if old.is_dir():
        shutil.rmtree(old, ignore_errors=True)
    elif old.exists():
        old.unlink()


def check_release(top, repo):
    """The release's own list of pieces, once every one is known to be there."""
    release = read_json(top / STAMP)
    pieces = release.get("pieces") or []
    absent = [name for name in pieces if not (top / "app" / name).exists()]
    if not pieces or absent:
        raise RuntimeError("The %s download is incomplete. Run this again. %s"
                           % (repo, ", ".join(absent)))
    return release


# ---- The three parts ---------------------------------------------------

def version_parts(text):
    return tuple(int(number) for number in re.findall(r"\d+", text or "")[:3])


def editorkit_version():
    """The installed version, or '' when there is none."""
    try:
        text = (SITE_PACKAGES / "editorkit/__init__.py").read_text(encoding="utf-8")
    except OSError:
        return ""
    found = re.search(r"__version__ = ['\"]([^'\"]+)", text)
    return found.group(1) if found else ""


def install_editorkit(work):
    """The library only. Never replaces a newer one. True if it changed."""
    have, newest = editorkit_version(), latest("editorkit", "manifest.json")["version"]
    if have and version_parts(have) >= version_parts(newest):
        print("  ✓ editorkit %s" % have)
        return False
    print("  … editorkit %s" % newest)
    top = download("editorkit", work)
    if not (top / "editorkit/__init__.py").is_file():
        raise RuntimeError("The editorkit download is incomplete. Run this again.")
    replace(top / "editorkit", SITE_PACKAGES / "editorkit")
    print("  ✓ editorkit %s" % newest)
    return True


def install_release(work, repo, title, home):
    """Foundry or QuestionBank. True if anything changed."""
    have, newest = read_json(home / STAMP), latest(repo)
    if have.get("content") and have["content"] == newest["content"]:
        print("  ✓ %s %s" % (title, have["version"]))
        return False
    print("  … %s %s" % (title, newest["version"]))
    top = download(repo, work)
    release = check_release(top, repo)
    # The stamp goes first and comes back last, so an install that is cut
    # off is never mistaken for a finished one.
    if (home / STAMP).exists():
        (home / STAMP).unlink()
    for name in release["pieces"]:
        replace(top / "app" / name, home / name)
    replace(top / STAMP, home / STAMP)
    print("  ✓ %s %s" % (title, release["version"]))
    return True


def install_foundry(work):
    made_here = (FOUNDRY / ".questionbank_installer").exists()
    if (FOUNDRY / "foundry").is_dir() and not made_here:
        print("  ✓ Foundry (using the one already here)")
        return False
    FOUNDRY.mkdir(parents=True, exist_ok=True)
    (FOUNDRY / ".questionbank_installer").write_text(
        "QuestionBank's installer made this folder and keeps it up to date.\n",
        encoding="utf-8")
    return install_release(work, "foundry", "Foundry", FOUNDRY)


# ---- Finishing ---------------------------------------------------------

def make_importable():
    """A site-packages-3 that was missing when Python first looked is
    remembered as empty. Make it look again."""
    if str(SITE_PACKAGES) not in sys.path:
        sys.path.append(str(SITE_PACKAGES))
    sys.path_importer_cache.pop(str(SITE_PACKAGES), None)
    importlib.invalidate_caches()


def add_to_wrench_menu():
    make_importable()
    from editorkit import wrench
    wrench.add_wrench_action(str(HOME / "QuestionBank.py"), WRENCH_TITLE,
                             icon=WRENCH_ICON, colour=WRENCH_COLOUR)
    print("  ✓ wrench menu")


def in_pythonista():
    try:
        import console, editor, objc_util
    except ImportError:
        return False
    return "Juno.app" not in str(sys.executable)


def main():
    if not in_pythonista():
        print("QuestionBank needs Pythonista 3. Run this script there.")
        return
    print("QuestionBank")
    # Only a copy that is already loaded needs a restart to be replaced.
    running = any(name.split(".")[0] in ("editorkit", "foundry")
                  or name == "app.application" for name in sys.modules)
    work = Path(tempfile.mkdtemp(prefix="questionbank_"))
    try:
        SITE_PACKAGES.mkdir(parents=True, exist_ok=True)
        changed = [install_editorkit(work), install_foundry(work),
                   install_release(work, "questionbank", "QuestionBank", HOME)]
        add_to_wrench_menu()
    except (OSError, ValueError, KeyError, RuntimeError,
            zipfile.BadZipFile) as error:
        print("\nThat did not finish: %s" % error)
        print("Check the internet connection and run this again. "
              "Your reviews and worksheets are safe.")
        return
    finally:
        shutil.rmtree(work, ignore_errors=True)
    if running and any(changed):
        print("\nUpdated. Close Pythonista fully and open it again, "
              "then tap the wrench and QuestionBank.")
    else:
        print("\nReady. Tap the wrench, then QuestionBank.")


if __name__ == "__main__":
    main()

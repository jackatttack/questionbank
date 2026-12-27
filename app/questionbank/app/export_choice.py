"""One choice for everything that is made: a PDF, or GoodNotes ink.

Role: present · Part of: questionbank/app · Pure

    chosen(preferences)              "pdf" or "goodnotes"
    switch(attribute, command, now)  the two buttons, for any page of the app

The Ladder page, a ladder's menu and the Facts cards all show the same
switch, and it is remembered. NotebookDesk.choose_format changes it.
"""

FORMATS = (("pdf", "PDF"), ("goodnotes", "✎ GoodNotes"))
FIRST = "pdf"                # until the teacher picks. Every phone opens one

CSS = """
.format{display:flex;align-items:center;gap:3px;background:#e8f0e6;
    border-radius:11px;padding:3px;margin:10px 3px;
    font:600 15px/1.2 -apple-system,system-ui,sans-serif}
.format i{font-style:normal;font-weight:400;font-size:13px;color:#405952;
    padding:0 9px 0 10px;white-space:nowrap}
.format span{flex:1;text-align:center;padding:11px 4px;border-radius:9px;
    color:#134b3f;cursor:pointer}
.format .on{background:#fffef8;color:#923b22;box-shadow:0 1px 3px #134b3f33}
"""


def chosen(preferences):
    value = preferences.get("export_format", FIRST)
    return value if value in dict(FORMATS) else FIRST


def buttons(attribute, command, now):
    """What is inside the switch, to patch it without drawing the page."""
    return "<i>Make as</i>" + "".join(
        '<span class="%s" data-%s="%s%s" role="button">%s</span>'
        % ("on" if key == now else "", attribute, command, key, name)
        for key, name in FORMATS)


def switch(attribute, command, now):
    return '<div class="format" id="format-choice">%s</div>' % buttons(
        attribute, command, now)

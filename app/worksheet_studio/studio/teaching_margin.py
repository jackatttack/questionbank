"""Teaching margins: stage number, grade guidance and tier.

Role: present · Part of: worksheet_studio/progression · Pure

Grades are approximate teaching judgements.
No student information is collected or stored.
"""

from . import paper


# ---- Visual settings ---------------------------------------------------

MUTED = "#527369"
LIGHT = "#d3e1d8"


def stage_grade(bank, group):
    levels = [
        bank.forms[item["form"]].grades
        for item in group["questions"]
    ]

    lo = min(pair[0] for pair in levels)
    hi = max(pair[1] for pair in levels)

    if lo == hi:
        return "G%d" % lo

    return "G%d–%d" % (lo, hi)


# ---- Production worksheet margins --------------------------------------

def estimates(sheet):
    """Each stage's (grade range, tier) for the margin, or None.

    Resolved now, so saved sets pick up a corrected grade or tier.
    """
    from questionbank import gcse, progression

    bank = gcse.build()
    result = []

    for stage, group in enumerate(sheet["sections"], 1):
        forms = [
            bank.forms.get(item.get("form"))
            for item in group["questions"]
        ]

        if not forms or any(form is None for form in forms):
            result.append(None)
        else:
            result.append((
                stage_grade(bank, group),
                progression.tier(sheet["ladder"], sheet["version"], stage)))

    return result


def marker(stage, estimate=None):
    """Place stage guidance outside the worksheet's working area.

    estimate is one entry of estimates(), or None for the number alone.
    """
    if type(stage) is not int or stage < 1:
        raise ValueError("Expected a positive stage number")

    parts = [
        "#place(top + left, dx:-37pt, dy:0pt)[",
        "#block(width:30pt,height:59pt,",
        'stroke:(right:0.65pt+rgb("%s")),' % LIGHT,
        "inset:(right:5pt))[",
        "#align(center)[",
        '#text(12pt,fill:forest,weight:"bold")[%02d]' % stage,
    ]

    if estimate:
        grades, tier = estimate
        parts.extend(["#v(6pt)", grade_label(grades, 9)])
        if tier:
            parts.extend(["#v(5pt)", tier_mark(tier)])

    parts.extend([
        "]]]",
    ])

    return "".join(parts)


def tier_mark(tier):
    """A small F in outline or a solid H: Foundation or Higher."""
    higher = tier == "higher"
    return (
        '#box(%s,radius:2pt,inset:(x:4pt,y:2pt))'
        '[#text(8pt,fill:%s,weight:"bold")[%s]]'
        % ("fill:rust" if higher else "stroke:0.6pt+forest",
           "white" if higher else "forest", "H" if higher else "F")
    )


def practice_style(show_grades=True):
    """Use the physical left margin while retaining 180 mm of content."""
    return (
        "#set page(margin:("
        "left:20mm,right:10mm,top:16mm,bottom:17mm))"
    )


def grade_note():
    return (
        '#text(8pt,fill:rgb("%s"))[Approximate grade guidance]'
        % MUTED
    )
def txt(value):
    return paper.text(str(value))


def grade_label(value, size=10):
    return (
        '#text(size:%dpt, fill:rgb("%s"), weight:"medium")[%s]'
        % (size, MUTED, txt(value))
    )
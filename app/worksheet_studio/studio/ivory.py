"""A4 student and teacher pages for the first ladder."""

from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor as C
from reportlab.pdfbase.pdfmetrics import stringWidth as sw

W, H = A4
green = "#174E42"
rust = "#AB492D"
ink = "#202E2B"
muted = "#526962"
rule = "#CBD8CE"
cream = "#FFFEF8"


def render(sheet, path, key=False):
    if sheet["ladder"] != "expanding.full" or sheet["version"] != 1:
        raise ValueError("Missing page design for this ladder")
    groups = sheet["sections"]
    if len(groups) != 10 or any(len(g["questions"]) != 4 for g in groups):
        raise ValueError("Unexpected section size")
    label = "A" if sheet["seed"] == 0 else str(sheet["seed"])
    items = [q for group in groups for q in group["questions"]]
    c = Canvas(str(path), pagesize=A4)
    c.setTitle(sheet["topic"] + " | " + ("Key " if key else "Set ") + label)

    def txt(x, y, t, s=11, f="Helvetica", col=ink, align="left"):
        if align == "left" and x + sw(t, f, s) > W - 28:
            raise ValueError("Text too wide " + t)
        c.setFillColor(C(col))
        c.setFont(f, s)
        getattr(
            c,
            {
                "left": "drawString",
                "right": "drawRightString",
                "mid": "drawCentredString",
            }[align],
        )(x, H - y, t)

    def math(x, y, t, s=16, mid=False):
        parts = [
            (a, "Times-Italic" if a in "xyabkn" else "Times-Roman")
            for a in t.replace("-", "−")
        ]
        if mid:
            x -= sum(sw(a, f, s) for a, f in parts) / 2
        for a, f in parts:
            txt(x, y, a, s, f)
            x += sw(a, f, s)
        if x > W - 24:
            raise ValueError("Maths too wide " + t)

    def line(x, y, u, v, color=rule, w=0.65):
        c.setStrokeColor(C(color))
        c.setLineWidth(w)
        c.line(x, H - y, u, H - v)

    def dots(x, y, w, h):
        c.setFillColor(C("#D8DFD6"))
        for i in range(x, x + w, 14):
            for j in range(y, y + h, 14):
                c.circle(i, H - j, 0.56, fill=1, stroke=0)

    def head(i, title, desc, key=False):
        c.setFillColor(C(cream))
        c.rect(0, 0, W, H, fill=1, stroke=0)
        txt(40, 39, "QUESTIONBANK     /     GCSE ALGEBRA", 9, "Helvetica-Bold", green)
        txt(
            W - 40,
            39,
            ("ANSWER KEY" if key else "PRACTICE") + "     /     SET " + label,
            9,
            "Helvetica-Bold",
            rust,
            "right",
        )
        line(40, 51, W - 40, 51, green, 1)
        txt(40, 87, title, 28, "Times-Bold", green)
        txt(40, 109, desc, 11, "Helvetica", muted)
        line(40, 795, W - 40, 795)
        txt(40, 814, "Expanding brackets    /    " + label, 9, "Helvetica", muted)
        txt(
            W - 40,
            814,
            "%02d    /    %02d" % (i, 2 if key else 4),
            9,
            "Helvetica-Bold",
            green,
            "right",
        )

    def num(x, y, n):
        txt(x, y, str(n), 11, "Helvetica-Bold", rust)

    def section(y, t):
        txt(40, y, t, 14, "Times-Bold", green)
        line(40, y + 8, W - 40, y + 8)

    def rect(x, y, w, h, top, side):
        c.setStrokeColor(C(green))
        c.setLineWidth(1.2)
        c.setFillColor(C("#EFF4EC"))
        c.rect(x, H - y - h, w, h, fill=1, stroke=1)
        math(x + w / 2, y - 7, top, 13, True)
        math(x + w + 31, y + h / 2 + 4, side, 13, True)

    if key:
        ans = [q["result"] for q in items[:32]]
        head(
            1,
            "Expanding brackets",
            "Questions 1–32     /     Equivalent forms with terms in a different order are also correct.",
            True,
        )
        for i, a in enumerate(ans):
            x = 40 + 268 * (i // 16)
            y = 154 + 38 * (i % 16) + 8 * ((i % 16) // 4)
            if i % 4 == 0:
                line(x, y - 21, x + 244, y - 21)
            num(x, y, i + 1)
            math(x + 31, y, a, 15)
        c.showPage()
        head(
            2,
            "Reasoning and applications",
            "Questions 33–40     /     One possible approach to each problem is shown.",
            True,
        )
        for i, q in enumerate(items[32:]):
            a, b = q["solution"]
            y = 156 + 81 * i
            line(40, y - 24, 555, y - 24)
            num(40, y, 33 + i)
            math(70, y, a, 15)
            txt(70, y + 23, b, 10.7)
        c.showPage()
        c.save()
        return
    qs = [q["display"] for q in items[:32]]
    for i in range(2):
        head(
            i + 1,
            ["Expanding brackets", "Combining brackets"][i],
            ["Expand each expression.", "Expand and simplify each expression."][i],
        )
        for j, group in enumerate(groups[4 * i : 4 * i + 4]):
            name = group["title"]
            y = 143 + 163 * j
            section(y, name)
            for k in range(4):
                n = 16 * i + 4 * j + k
                x = 40 + (k % 2) * 268
                v = y + 35 + 64 * (k // 2)
                num(x, v, n + 1)
                math(x + 28, v, qs[n])
                dots(x, v + 16, 247, 29)
        c.showPage()
    head(
        3,
        "Work backwards",
        "Give a reason for each answer. Show enough working to convince someone else.",
    )
    for j, item in enumerate(items[32:36]):
        p, q, r = item["prompt"]
        y = 147 + 164 * j
        num(40, y, 33 + j)
        txt(70, y, p)
        math(70, y + 30, q, 18)
        txt(70, y + 56, r)
        dots(70, y + 76, 485, 70)
    c.showPage()

    a, b, d, e = items[36:]
    head(
        4,
        groups[9]["title"],
        "All lengths are in centimetres. Take x > %d. The diagrams are not drawn to scale."
        % a["domain"]["greater_than"],
    )
    num(40, 146, 37)
    for i, t in enumerate(a["prompt"]):
        txt(70, 146 + 18 * i, t)
    rect(394, 152, 100, 50, *a["figure"]["sides"])
    dots(70, 191, 296, 71)
    num(40, 295, 38)
    txt(70, 295, b["prompt"][0].replace("the rectangle", "the same rectangle"))
    txt(70, 313, b["prompt"][1])
    dots(70, 337, 485, 85)
    line(40, 437, W - 40, 437)
    num(40, 462, 39)
    for y, t in zip((462, 480, 503), d["prompt"]):
        txt(70, y, t)
    fig = d["figure"]
    rect(408, 472, 81, 81, fig["outer"], fig["outer"])
    c.setFillColor(C(cream))
    c.rect(408, H - 553, 27, 27, stroke=1, fill=1)
    math(421, 571, str(fig["inner"]), 12, True)
    math(397, 544, str(fig["inner"]), 12, True)
    dots(70, 523, 296, 71)
    line(40, 610, W - 40, 610)
    num(40, 635, 40)
    for i, t in enumerate(e["prompt"]):
        txt(70, 635 + i * 20, t)
    dots(70, 700, 485, 82)
    c.showPage()
    c.save()
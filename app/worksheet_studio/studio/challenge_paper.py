"""Print optional end problems using the existing geometry and paper styles.

Role: present · Part of: worksheet_studio/challenges · Pure
"""
from math import sqrt

from . import geometry_scene, geometry_typst


def drawing(figure, guides, width=250):
    kind, *args = figure
    scene = geometry_scene.Scene(kind)
    if kind == "rectangle":
        # Offsets from B have squares 2 and 2. The other gaps square to 23 and 98.
        k = 170 / (sqrt(98) + sqrt(2))
        w = k * (sqrt(23) + sqrt(2))
        x = 180 - w/2
        p = (x+k*sqrt(23), 30+k*sqrt(2))
        corners = [(x,30), (x+w,30), (x+w,200), (x,200)]
        for i, (u, v) in enumerate(corners):
            name = "ABCD"[i]
            scene.line("edge"+name, (u,v), corners[(i+1)%4])
            scene.label(name, (u+(-15 if u == x else 15),v), name)
            scene.line("ray"+name, (u,v), p, "construction")
        scene.dot("robot", p)
        scene.label("P", (p[0]-13,p[1]+10), "P", size=16)
        if guides:
            scene.line("horizontal", (x,p[1]), (x+w,p[1]), "guide")
            scene.line("vertical", (p[0],30), (p[0],200), "guide")
    elif kind == "wheels":
        a,b = args
        k = 88/b
        gap = 2*sqrt(a*b)*k
        left = 180 - (gap+(b-a)*k)/2
        right = left+gap
        low, high = (left,205-a*k), (right,205-b*k)
        scene.line("ground", (18,205), (342,205))
        for name, centre, radius in (("L",low,a),("R",high,b)):
            scene.circle(name, centre, k*radius)
            scene.dot("hub"+name, centre)
            scene.dot("foot"+name, (centre[0],205))
            if guides:
                scene.line("radius"+name, centre, (centre[0],205), "guide")
        if guides:
            scene.line("join",low,high,"construction")
            scene.line("level",low,(right,low[1]),"construction")
    elif kind == "tilted":
        a,b = args
        corners = [(82,17),(278,17),(278,213),(82,213)]
        marks = []
        for i,(x,y) in enumerate(corners):
            u,v = corners[(i+1)%4]
            scene.line("edge%d"%i,(x,y),(u,v))
            marks.append((x+(u-x)*a/(a+b),y+(v-y)*a/(a+b)))
        scene.polygon(marks, list("ABCD"))
        for i,mark in enumerate(marks):
            scene.dot("point%d"%i,mark)
    elif kind == "chord":
        a,b,r = args
        k = min(96/r,166/(a+r))
        for name,x in (("A",180-a*k),("B",180+a*k)):
            scene.circle(name,(x,115),r*k)
            scene.dot("centre"+name,(x,115))
        top, bottom = (180,115-b*k),(180,115+b*k)
        scene.dot("top",top)
        scene.dot("bottom",bottom)
        if guides:
            scene.line("chord",top,bottom,"highlight")
            scene.line("axis",(180-a*k,115),(180+a*k,115),"guide")
            scene.line("radius",(180-a*k,115),top,"construction")
    elif kind == "triangle":
        a,b = args
        h = 280*a/b
        scene.polygon([(40,200),(320,200),(40,200-h)],list("ABC"))
        scene.line("angle1",(40,186),(54,186))
        scene.line("angle2",(54,186),(54,200))
        if guides:
            scene.label("a",(24,200-h/2),"a")
            scene.label("b",(180,215),"b")
            scene.label("c",(180,180-h/2),"c")
    else:
        raise ValueError("Unknown challenge figure")
    return geometry_typst.single(scene.result(), width)


def block(title, problem, label, answers=False, card=False, further=True):
    """Only the teacher copy supplies construction lines and working."""
    parts = []
    if not card:
        parts.extend([
            '#text(10pt,weight:"bold",fill:rust)[%s]' % label,
            '#v(5pt)#text(17pt,fill:forest,weight:"bold")[%s]' % title,
            '#v(8pt)',
        ])
    parts.append(problem.ask)
    if problem.figure:
        parts.append('#v(7pt)#align(center)[%s]' % drawing(problem.figure, answers, 210 if further and not card else 250))
    if answers:
        parts.extend('#v(6pt)' + step for step in problem.steps)
    if further:
        parts.append('#v(8pt)#text(fill:rust,weight:"bold")[Further]  ' + problem.further)
        if answers:
            parts.extend('#v(5pt)' + step for step in problem.proof)
    if not card and not answers:
        parts.append('#v(10pt)#work(%d)' % (7 if further else 22))
    return "\n".join(parts)


def cards(items):
    """Append one natural-height preview per problem, matching the stage width."""
    pages = []
    for title, problem in items:
        pages.append('#set page(width:286pt,height:auto,margin:9pt,fill:cream,footer:none)\n'
                     '#set text(size:13pt)\n' + block(title, problem, "", card=True))
    return "\n#pagebreak()\n".join(pages)


def append(source, items, reference, answers=False, further=True):
    """Pair short problems on paper. Give full worked diagrams room to breathe."""
    if not items:
        return source
    groups = []
    for i, (title, problem) in enumerate(items, 1):
        label = "CHALLENGE %d" % i if len(items) > 1 else "CHALLENGE"
        body = block(title, problem, label, answers, further=further)
        if not groups or len(groups[-1]) == 2 or (answers and problem.figure):
            groups.append([])
        groups[-1].append(body)
    pages = [source]
    for group in groups:
        heading = "Worked solutions" if answers else "Show your reasoning"
        pages.append(
            '#set page(paper:"a4",margin:16mm,fill:cream,header:none,footer:none)\n'
            '#set text(size:12pt,fill:rgb("#202e2b"))\n'
            '#set par(leading:4pt,spacing:0pt)\n'
            '#text(10pt,fill:forest)[%s]#h(1fr)#text(10pt,fill:forest)[%s]\n'
            '#v(9pt)#line(length:100%%,stroke:0.7pt+pale)#v(10pt)\n'
            % (heading, reference)
            + '\n#v(13pt)#line(length:100%,stroke:0.7pt+pale)#v(12pt)\n'.join(group))
    return "\n#pagebreak()\n".join(pages)

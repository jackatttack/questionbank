"""Probability trees drawn in native Typst for cards, papers and keys.

Role: present · Part of: worksheet_studio/probability · Pure
Labels sit on a paper-coloured backing. A missing fork still reserves the
same space as a complete one, so pupils can finish it by hand.
"""
import re

from questionbank import probability_trees as plan

from . import probability_paper, stage_paper


# You lose a game. You do not miss it. The questions were saved with an M, so
# it becomes an L as it is printed, on the trees and in the answers.
ROUTE = re.compile(r"\b(?=[WM]*M)[WM]{1,2}\b")


def lettered(text):
    return re.sub(r"\bmiss\b", "lose", re.sub(r"\bMiss\b", "Lose", ROUTE.sub(
        lambda found: found[0].replace("M", "L"), text)))


def prose(value, size=11, colour=None):
    value = str(value)
    return probability_paper.prose(
        value if "one miss" in value else lettered(value), size, colour)


def drawing(fig, width, height, tones=None):
    """tones gives each route its own colour, such as {"WM": "#007257"}."""
    if fig["kind"] == "probability":
        return probability_paper.drawing(fig, width, height)
    if "M" in fig["branches"]:
        fig = dict(fig, routes=[lettered(route) for route in fig["routes"]],
                   branches={lettered(path): chance for path, chance
                             in fig["branches"].items()})
    branches = fig["branches"]
    routes = fig["routes"]
    contents = fig["counters"]
    depth = max(2, max(map(len, branches), default=0))
    stops = "FF" in branches and "SS" not in branches
    if tones:
        # Working and failing also have an FF. Only a tree that ends at the
        # first success has nothing after it.
        stops = stops and all(path[0] == "F" for path in branches
                              if len(path) > 1)
    strip = 18 if contents else 0
    h = min(height, 142 if depth == 3 else 113) if branches else 0
    inset = (width-24)*0.06 if depth == 2 else 0
    dx = (width-24-2*inset)/depth
    parts = []

    def at(x, y, content):
        parts.append(f"#place(top+left,dx:{x:.2f}pt,dy:{y:.2f}pt)[{content}]")

    def badge(x, y, value, colour, coin=False):
        if coin:
            fill = "#fae2c8" if value in ("H", "R") else "#dceee8"
            if value == "B":
                fill = "#dae8fc"
            content = f'#circle(radius:6.8pt,fill:rgb("{fill}"))[#text(8pt,weight:"bold")[{value}]]'
            at(x-6.8, y-6.8, content)
        else:
            content = f'#text(9pt,fill:rgb("{colour}"),weight:"bold")[{value}]'
            at(x-13, y-6, '#box(width:26pt,height:12pt,fill:cream)[#align(center+horizon)[' + content + ']]')

    if contents:
        red, blue = contents
        for i in range(red+blue):
            badge(width/2 + 15*(i-(red+blue-1)/2), 8, "R" if i < red else "B", "", True)

    points = {"": (4+inset, strip + (h/2 if not stops else h*0.28))}
    labels = []
    for path in sorted(branches, key=len):
        prefix = path[:-1]
        x, y = points[prefix]
        upper = path[-1] in "HRWS"
        if stops:
            row = len(path)-1 if upper else len(path)
            end_y = strip + 8 + (h-16)*row/3
        elif depth == 2:
            # Keep the inside branches straight, even on an unfinished tree.
            top_half = path[0] in "HRWS"
            row = 1 if top_half else 2
            if prefix and upper == top_half:
                row = 0 if top_half else 3
            end_y = strip + 8 + (h-16)*row/3
        else:
            end_y = y + (-1 if upper else 1)*(h-12)/(2**(len(path)+1))
        end_x = x+dx
        points[path] = (end_x, end_y)
        active = any(route.startswith(path) for route in routes)
        colour = "#185c4c" if active or not routes else "#92a6a0"
        if tones:
            colour = next((tones[route] for route in tones
                           if route.startswith(path)), colour)
        weight = 1.9 if active else 0.85
        at(x, y, f'#line(end:({dx:.2f}pt,{end_y-y:.2f}pt),stroke:{weight}pt+rgb("{colour}"))')
        labels.append((end_x, end_y, path[-1], colour, path[-1] in "HTRB"))
        along = 0.58 if depth == 2 and prefix else 0.5
        labels.append((x+dx*along, y+(end_y-y)*along, branches[path], "#243c37", False))
    for args in labels:
        badge(*args)
    return f'#box(width:{width}pt,height:{h+strip}pt)[' + ''.join(parts) + ']'


RENDERER = stage_paper.StagePaper(
    plan, plan.TOPIC, drawing, {"tree9": 12, "tree5": 3, "tree21": 8},
    shared_size=(220, 140), cell_size=(215, 143), card_size=(246, 155),
    key_size=(215, 142), default_lines=4, own_page=True,
    steps=stage_paper.teaching_steps, prose=prose)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)

"""Bars cut into shares, one under another on one scale.

Role: present · Part of: worksheet_studio/number · Pure

For a share of a share: the second bar sits under the part it comes from. The
look is that of the change bars in percentages_scene. The figure contract is
in questionbank/mixed_problems.py.
"""

from .geometry_scene import Scene
from .percentages_scene import GREEN, MINT, PAPER, PEACH, box, finished, frame


# ---- Settings (editable) ---------------------------------------------

WIDTH, HEIGHT, STEP = 330, 32, 46
LEFT = 78                    # room for the names
TONES = {"mint": MINT, "green": GREEN, "peach": PEACH, "none": PAPER}
LETTER = 8.5                 # width of one character of a label


def build(figure):
    scene = Scene("share_bars")
    rows = figure["rows"]
    longest = max(row["start"] + sum(part[0] for part in row["parts"])
                  for row in rows)
    scale = (WIDTH - LEFT - 6) / longest
    for r, row in enumerate(rows):
        x, y = LEFT + row["start"] * scale, 4 + r * STEP
        scene.label("name_%d" % r, (LEFT - 9, y + HEIGHT / 2), row["name"],
                    anchor="end", size=14)
        for p, (size, text, tone) in enumerate(row["parts"]):
            name, long = "%d_%d" % (r, p), size * scale
            box(scene, "part_" + name, x, y, long, HEIGHT, TONES[tone])
            frame(scene, "edge_" + name, x, y, long, HEIGHT,
                  "level" if tone == "none" else "construction")
            if text and long >= LETTER * len(text):
                scene.label("text_" + name, (x + long / 2, y + HEIGHT / 2),
                            text, size=15)
            x += long
    return finished(scene, WIDTH, 8 + (len(rows) - 1) * STEP + HEIGHT)

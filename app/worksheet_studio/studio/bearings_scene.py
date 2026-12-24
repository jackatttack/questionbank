"""Bearings drawings: journeys, north lines and clockwise turns.

Role: present · Part of: worksheet_studio/bearings · Pure

Builds geometry_scene drawings from a question's public bearings figure
("bearing_map" or "bearing_compass"). The drawing pieces are the ones the
teacher approved in bearings_gallery_lab.py: B2 directed routes with a
north line, a terracotta sweep and a clockwise arrowhead; C1 full turns
for reflex bearings. The gallery stays as the design record.

Figure coordinates are km with north as +y; the drawing has north up the
page (screen y decreasing), at one uniform scale so angles are true.
"""

import math

from .geometry_scene import Scene, WIDTH, HEIGHT


# ---- Settings (editable) ---------------------------------------------

MARGIN = 30          # drawing units kept clear round a map
GRID_MARGIN = 12     # a grid can come closer to the edge
NORTH_HEIGHT = 56    # length of a north line
NORTH_CLEAR = 22     # room above a north arrow for its N
NAME_GAP = 17        # from a place to its name
TURN_RADIUS = 28
MAX_SCALE = 46       # drawing units per km at most
NAME_SIZE = 19
LENGTH_SIZE = 16
ANGLE_SIZE = 17


# ---- Approved drawing pieces (from bearings_gallery_lab) -----------------

def heading(origin, bearing, distance):
    """The drawing point distance away from origin on a bearing."""
    angle = math.radians(bearing)
    return (origin[0] + distance * math.sin(angle),
            origin[1] - distance * math.cos(angle))


def screen_bearing(a, b):
    return math.degrees(math.atan2(b[0] - a[0], -(b[1] - a[1]))) % 360


def arrow(scene, name, tip, bearing, role="boundary", size=7):
    for i, offset in enumerate((-25, 25)):
        tail = heading(tip, bearing + 180 + offset, size)
        scene.line(name + str(i), tail, tip, role)


def north(scene, name, origin, quiet=False):
    tip = heading(origin, 0, NORTH_HEIGHT)
    scene.line(name + "_stem", origin, tip, "guide" if quiet else "construction")
    arrow(scene, name + "_head", tip, 0, "construction", 7)
    scene.label(name + "_N", (tip[0], tip[1] - 13), "N", size=15)


def route(scene, name, a, b, directed=True, role="boundary"):
    scene.line(name, a, b, role)
    if directed:
        tip = (a[0] + (b[0] - a[0]) * 0.64, a[1] + (b[1] - a[1]) * 0.64)
        arrow(scene, name + "_arrow", tip, screen_bearing(a, b), role, 9)


def turn(scene, name, origin, angle, radius=TURN_RADIUS, label=None,
         directed=True):
    if round(angle, 6) % 360 == 0:
        return       # a zero bearing lies along north: nothing to sweep
    scene.arc(name, origin, radius, -90, angle, "angle")
    if directed:
        tip = heading(origin, angle, radius)
        arrow(scene, name + "_arrow", tip, angle + 90, "angle", 6)
    if label:
        scene.label(name + "_label", heading(origin, angle / 2, radius + 21),
                    label, role="angle_label", size=ANGLE_SIZE)


# ---- Fitting a map into the drawing --------------------------------------

class Frame:
    """One uniform scale from km (north +y) to drawing units (north up)."""

    def __init__(self, xs, ys, margin, top=0.0):
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        span_x, span_y = max(x1 - x0, 1e-9), max(y1 - y0, 1e-9)
        self.scale = min((WIDTH - 2 * margin) / span_x,
                         (HEIGHT - 2 * margin - top) / span_y, MAX_SCALE)
        self.ox = WIDTH / 2 - self.scale * (x0 + x1) / 2
        self.oy = (HEIGHT + top) / 2 + self.scale * (y0 + y1) / 2

    def at(self, x, y):
        return (round(self.ox + x * self.scale, 3),
                round(self.oy - y * self.scale, 3))


def fit(xs, ys, margin, north_points):
    """A frame that leaves room above every north arrow."""
    top = 0.0
    frame = Frame(xs, ys, margin, top)
    for _ in range(4):
        tops = [frame.at(x, y)[1] - NORTH_HEIGHT - NORTH_CLEAR
                for x, y in north_points]
        highest = min(tops) if tops else margin
        if highest >= 4:
            break
        top += 4 - highest
        frame = Frame(xs, ys, margin, top)
    return frame


def name_spot(point, centre, north_here):
    """Push a place name away from the middle of the drawing."""
    dx, dy = point[0] - centre[0], point[1] - centre[1]
    length = math.hypot(dx, dy)
    if length < 1e-6:
        dx, dy, length = -1.0, 1.0, math.sqrt(2)
    dx, dy = dx / length, dy / length
    if north_here and dy < 0.35 and abs(dx) < 0.8:
        # The north line rises from here: keep the name beside or below it.
        dx, dy = (-1.0 if dx <= 0 else 1.0), 0.6
        length = math.hypot(dx, dy)
        dx, dy = dx / length, dy / length
    return (point[0] + dx * NAME_GAP, point[1] + dy * NAME_GAP)


def length_spot(a, b, centre):
    """Beside the middle of a route, on the side away from the other places."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = math.hypot(dx, dy) or 1.0
    px, py = -dy / length, dx / length
    side = (centre[0] - mx) * px + (centre[1] - my) * py
    if abs(side) < 1:
        side = -(px + py)            # a lone route: label below and right
    if side > 0:
        px, py = -px, -py
    return (mx + px * 16, my + py * 16)


def displacement(scene, name, frame, a, b, quiet):
    """The east movement then the north movement from a to b (km)."""
    corner = (b[0], a[1])
    pa, pc, pb = frame.at(*a), frame.at(*corner), frame.at(*b)
    role = "guide" if quiet else "boundary"
    scene.line(name + "_across", pa, pc, role)
    scene.line(name + "_up", pc, pb, role)
    if quiet:
        return
    arrow(scene, name + "_across_tip", pc, 90 if b[0] > a[0] else 270)
    arrow(scene, name + "_up_tip", pb, 0 if b[1] > a[1] else 180)
    scene.label(name + "_across_text", ((pa[0] + pc[0]) / 2, pc[1] + 17),
                "%g km" % abs(b[0] - a[0]), size=LENGTH_SIZE)
    side = 26 if b[0] >= a[0] else -26
    scene.label(name + "_up_text", (pc[0] + side, (pc[1] + pb[1]) / 2),
                "%g km" % abs(b[1] - a[1]), size=LENGTH_SIZE)


# ---- Scenes ----------------------------------------------------------------

def map_scene(fig):
    scene = Scene("bearing_map")
    spots = {p["name"]: (p["x"], p["y"]) for p in fig["places"]}
    quiet = {p["name"] for p in fig["places"] if p.get("quiet")}
    xs = [x for x, _ in spots.values()]
    ys = [y for _, y in spots.values()]
    circle = fig.get("circle")
    if circle:
        cx, cy = spots[circle["at"]]
        radius = circle["radius"]
        xs += [cx - radius, cx + radius]
        ys += [cy - radius, cy + radius]
    grid = fig.get("grid")
    if grid:
        gx0, gx1 = math.floor(min(xs)) - 1, math.ceil(max(xs)) + 1
        gy0, gy1 = math.floor(min(ys)) - 1, math.ceil(max(ys)) + 1
        xs, ys = [gx0, gx1], [gy0, gy1]
    norths = fig.get("norths", ())
    frame = fit(xs, ys, GRID_MARGIN if grid else MARGIN,
                [spots[n["at"]] for n in norths])

    def at(name):
        return frame.at(*spots[name])

    if grid:
        for i in range(gx0, gx1 + 1):
            scene.line("gx%d" % (i - gx0), frame.at(i, gy0), frame.at(i, gy1), "grid")
        for i in range(gy0, gy1 + 1):
            scene.line("gy%d" % (i - gy0), frame.at(gx0, i), frame.at(gx1, i), "grid")
    if circle:
        scene.circle("reach", frame.at(cx, cy), radius * frame.scale, "guide")

    screen = [at(name) for name in spots]
    centre = (sum(p[0] for p in screen) / len(screen),
              sum(p[1] for p in screen) / len(screen))

    for i, row in enumerate(fig.get("steps", ())):
        displacement(scene, "step_%d" % i, frame, spots[row["from"]],
                     spots[row["to"]], row.get("quiet"))
    for i, row in enumerate(fig.get("legs", ())):
        a, b = at(row["from"]), at(row["to"])
        style = row.get("style", "directed")
        route(scene, "leg_%d" % i, a, b, style == "directed",
              "guide" if style == "guide" else "boundary")
        if row.get("label"):
            scene.label("leg_%d_length" % i, length_spot(a, b, centre),
                        row["label"], size=LENGTH_SIZE)
    for i, row in enumerate(norths):
        north(scene, "north_%d" % i, at(row["at"]), row.get("quiet"))
    for i, row in enumerate(fig.get("souths", ())):
        origin = at(row["at"])
        scene.line("south_%d" % i, origin, heading(origin, 180, NORTH_HEIGHT),
                   "guide")
    for i, row in enumerate(fig.get("turns", ())):
        origin = at(row["at"])
        bearing = screen_bearing(origin, at(row["to"]))
        if row.get("style") == "anticlockwise":
            scene.arc("turn_%d" % i, origin, TURN_RADIUS, -90,
                      -(360 - bearing), "angle")
        else:
            turn(scene, "turn_%d" % i, origin, bearing, TURN_RADIUS,
                 row.get("label"), row.get("directed", True))
    for i, row in enumerate(fig.get("arcs", ())):
        origin = at(row["at"])
        start = row["from"]
        target = screen_bearing(origin, at(row["to"]))
        sweep = ((target - start + 180) % 360) - 180
        if abs(sweep) < 1e-6:
            continue
        radius = TURN_RADIUS + 6
        scene.arc("arc_%d" % i, origin, radius, start - 90, sweep, "angle")
        if row.get("label"):
            scene.label("arc_%d_label" % i,
                        heading(origin, start + sweep / 2, radius + 20),
                        row["label"], role="angle_label", size=ANGLE_SIZE)

    north_places = {row["at"] for row in norths}
    for name in spots:
        if name in quiet:
            continue
        point = at(name)
        scene.dot("point_" + name, point)
        scene.label("name_" + name, name_spot(point, centre, name in north_places),
                    name, size=NAME_SIZE)
    return scene.result()


def compass_scene(fig):
    scene = Scene("bearing_compass")
    centre, reach = (WIDTH / 2, 122), 74
    for name, bearing in (("N", 0), ("E", 90), ("S", 180), ("W", 270)):
        scene.line("main_" + name, centre, heading(centre, bearing, reach),
                   "construction" if name == "N" else "guide")
        scene.label("main_%s_name" % name, heading(centre, bearing, reach + 15),
                    name, size=15)
    arrow(scene, "north_head", heading(centre, 0, reach), 0, "construction", 7)
    rays = fig.get("rays", ())
    for i, row in enumerate(rays):
        end = heading(centre, row["bearing"], reach * 0.92)
        route(scene, "ray_%d" % i, centre, end, True)
        if row.get("label"):
            scene.label("ray_%d_name" % i,
                        heading(centre, row["bearing"], reach * 0.92 + 18),
                        row["label"], size=15)
    small = fig.get("small")
    if small and rays:
        start = small["from"]
        sweep = ((rays[0]["bearing"] - start + 180) % 360) - 180
        if abs(sweep) > 1e-6:
            scene.arc("small", centre, 34, start - 90, sweep, "angle")
            if small.get("label"):
                scene.label("small_label", heading(centre, start + sweep / 2, 54),
                            small["label"], role="angle_label", size=ANGLE_SIZE)
    if fig.get("turn") is not None:
        turn(scene, "turn", centre, fig["turn"], 24, fig.get("turn_label"))
    scene.dot("centre", centre)
    return scene.result()


# Public compatibility imports for existing worksheets and galleries.
from .geometry_layout import TRIM_PAD, bounds as _bounds, trim


def build(fig):
    """The drawing for one public bearings figure, trimmed to its content."""
    if fig["kind"] == "bearing_map":
        return trim(map_scene(fig))
    if fig["kind"] == "bearing_compass":
        return trim(compass_scene(fig))
    raise ValueError("Unsupported bearings figure: " + str(fig["kind"]))
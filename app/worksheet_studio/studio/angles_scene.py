"""Angles drawings: turns, rays, crossings and side-by-side pairs.

Role: present · Part of: worksheet_studio/angles · Pure

Builds geometry_scene drawings from QuestionBank's public angle figures
("angle_rays" and "angle_pair") using the visual language approved in
angles_gallery_lab.py (green/peach fills, pine/rust accents). Every drawing
is trimmed to its content via geometry_layout.trim.

Figure angles are mathematical degrees (0 = east, 90 = north, positive sweep
anticlockwise). Screen coordinates have y increasing downward, so screen
angle = -math_angle and screen sweep = -math_sweep.
"""

import math

from .geometry_scene import Scene, point
from . import geometry_marks as marks
from .geometry_layout import fit_vertices, trim


# ---- Settings (editable) ---------------------------------------------

GREEN = "#d7eade"
PEACH = "#f7dfcf"
SHADES = {"green": GREEN, "peach": PEACH}

ARM_SINGLE = 92.0
ARM_MEASURE = 128.0
ARM_PAIR = 62.0
ARC_RADIUS = 28.0
ARC_PAIR_RADIUS = 20.0
RIGHT_SIZE = 14.0
LABEL_SIZE = 16
TITLE_SIZE = 16


# ---- Drawing primitives -----------------------------------------------

_arrow = marks.arrow
_sector = marks.sector
_right_mark = marks.right_mark


def _draw_rays(scene, prefix, centre, fig, arm_base, arc_base):
    rays = fig["rays"]
    lengths = fig.get("arm_lengths") or [1.0] * len(rays)

    # 1. Sector fills underneath rays
    for i, a in enumerate(fig.get("arcs", ())):
        shade_key = a.get("shade")
        if shade_key in SHADES:
            s_start = -a["start"]
            s_sweep = -a["sweep"]
            r = a.get("radius") or (arc_base + 7)
            _sector(scene, "%s_fill_%d" % (prefix, i), centre,
                    s_start, s_sweep, r, SHADES[shade_key])

    # 2. Rays and pivot dot
    for i, (deg, mult) in enumerate(zip(rays, lengths)):
        tip = point(centre, arm_base * mult, -deg)
        scene.line("%s_ray_%d" % (prefix, i), centre, tip, "boundary")
    scene.dot(prefix + "_pivot", centre)

    # 3. Ray endpoint labels (e.g. N, E, S, W, start)
    for i, rl in enumerate(fig.get("ray_labels", ())):
        pos = point(centre, arm_base + 15, -rl["angle"])
        scene.label("%s_rlabel_%d" % (prefix, i), pos, rl["text"],
                    role="label", size=14)

    # 4. Angle arcs, right marks, arrowheads and labels
    for i, a in enumerate(fig.get("arcs", ())):
        s_start = -a["start"]
        s_sweep = -a["sweep"]
        accent = a.get("accent", True)
        role = "angle" if accent else "construction"
        r = a.get("radius") or arc_base
        if a.get("right"):
            _right_mark(scene, "%s_rt_%d" % (prefix, i), centre,
                        s_start, s_sweep, RIGHT_SIZE)
        else:
            sweep_draw = s_sweep if abs(s_sweep) < 360 else (
                359.5 if s_sweep > 0 else -359.5)
            scene.arc("%s_arc_%d" % (prefix, i), centre, r,
                      s_start, sweep_draw, role)
            if a.get("directed"):
                end = s_start + sweep_draw
                tip = point(centre, r, end)
                tangent = end + (90 if sweep_draw > 0 else -90)
                _arrow(scene, "%s_arr_%d" % (prefix, i), tip, tangent, role)
        lbl = a.get("label")
        if lbl:
            mid = s_start + s_sweep / 2.0
            dist = r + (22 if abs(s_sweep) < 55 else 19)
            pos = point(centre, dist, mid)
            scene.label("%s_alabel_%d" % (prefix, i), pos, lbl,
                        role="angle_label" if accent else "label",
                        size=LABEL_SIZE)

    # 5. Optional figure title (e.g. "A", "B" in side-by-side pairs)
    title = fig.get("title")
    if title:
        scene.label(prefix + "_title", (centre[0], centre[1] + arm_base + 20),
                    title, role="label", size=TITLE_SIZE)


# ---- Parallel lines, multi-transversal and quadrilaterals -------------

def _rot_pt(pt, centre, deg, flip=False):
    x, y = pt[0] - centre[0], pt[1] - centre[1]
    if flip:
        x = -x
    if deg:
        rad = math.radians(deg)
        c, s = math.cos(rad), math.sin(rad)
        x, y = x * c - y * s, x * s + y * c
    return (round(centre[0] + x, 4), round(centre[1] + y, 4))


_parallel_mark_vec = marks.parallel_mark


def _sector_angles(acute):
    """Screen-space (start, sweep) for sectors 1..4 at a rising transversal."""
    # Rising transversal goes up-right: screen angle = -acute.
    # Sector 1: above-right (-acute, +acute); 2: below-right (0, 180-acute);
    # 3: below-left (180-acute, +acute); 4: above-left (180, 180-acute).
    obt = 180 - acute
    return ((-acute, acute), (0, obt), (obt, acute), (180, obt))


def _draw_parallel_lines(fig):
    scene = Scene("parallel_lines")
    acute = fig["acute"]
    # Preserve the mathematical opening. The scene is trimmed after drawing.
    vis_acute = acute
    parallels = fig.get("parallels", 2)
    rot = fig.get("rotate", 0)
    flip = fig.get("flip", False)
    centre = (180.0, 115.0)

    def T(pt):
        return _rot_pt(pt, centre, rot, flip)

    ys = (67.0, 163.0) if parallels == 2 else (45.0, 115.0, 185.0)
    if vis_acute == 90:
        centres = [(180.0, y) for y in ys]
        # Preserve the same lower-to-upper endpoint convention used
        # by oblique transversals, including sector identities.
        trans_a, trans_b = (180.0, 210.0), (180.0, 20.0)
    else:
        slope = math.tan(math.radians(vis_acute))
        centres = [(180.0 - (y - 115.0) / slope, y) for y in ys]
        trans_a = (180.0 - 100.0 / slope, 215.0)
        trans_b = (180.0 + 100.0 / slope, 15.0)

    rows = ("U", "L") if parallels == 2 else ("U", "M", "L")
    labels = fig.get("labels", {})
    non_par = fig.get("non_parallel", False)
    lower_acute = fig.get("lower_acute")
    if non_par and lower_acute is None:
        # Compatibility with saved figures from the original edition.
        old_label = labels.get("L4", "")
        if old_label.endswith("°") and old_label[:-1].isdigit():
            lower_acute = 180 - int(old_label[:-1])
        else:
            lower_acute = acute + 7 if acute <= 80 else acute - 7

    def row_tilt(row):
        if non_par and row == "L":
            if not 0 < lower_acute < 90 or lower_acute == acute:
                raise ValueError("Invalid non-parallel lower opening")
            return lower_acute - acute
        return 0.0

    def row_sectors(row):
        # The transversal remains at screen direction -acute.
        # Rotate the local crossing sectors with the lower line.
        tilt = row_tilt(row)
        return tuple((start + tilt, sweep)
                     for start, sweep in _sector_angles(acute + tilt))
    shaded = set(fig.get("shaded", ()))
    hl = fig.get("highlight")

    # 1. Shaded sectors (screen-rotated if needed by sampling polygon)
    for r_idx, (r_name, c_pt) in enumerate(zip(rows, centres)):
        for s_idx, (s_start, s_sweep) in enumerate(row_sectors(r_name), 1):
            key = "%s%d" % (r_name, s_idx)
            if key in shaded:
                pts = [T(c_pt)]
                steps = 20
                for k in range(steps + 1):
                    p = point(c_pt, 27.0, s_start + s_sweep * k / steps)
                    pts.append(T(p))
                cmds = [["M", *pts[0]]] + [["L", *p] for p in pts[1:]] + [["Z"]]
                colour = GREEN if s_idx in (1, 3) else PEACH
                scene.add("sh_%s" % key, "area", "fill",
                          commands=cmds, colour=colour)

    # 2. Each baseline passes through its actual crossing.
    line_names = fig.get("line_names") or ()
    for i, y in enumerate(ys):
        cx, cy = centres[i]
        tilt = row_tilt(rows[i])
        gradient = math.tan(math.radians(tilt))
        left = min(32.0, cx - 48.0)
        right = max(328.0, cx + 48.0)
        a = T((left, cy + (left - cx) * gradient))
        b = T((right, cy + (right - cx) * gradient))
        role = "angle" if hl == "structure" else "boundary"
        scene.line("par_%d" % i, a, b, role)
        if fig.get("marks", True) and not non_par:
            m_pt = T((56.0, y))
            m_dir = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
            _parallel_mark_vec(scene, "pm_%d" % i, m_pt, m_dir)
        if i < len(line_names):
            label_x = right + 12.0
            label_y = cy + (label_x - cx) * gradient
            scene.label("ln_%d" % i, T((label_x, label_y)),
                        line_names[i], size=14)

    # 3. Transversal
    ta, tb = T(trans_a), T(trans_b)
    tr_role = "highlight" if hl == "structure" else "boundary"
    scene.line("transversal", ta, tb, tr_role)
    if fig.get("transversal_name"):
        scene.label("tr_name", T((trans_b[0] + 12, trans_b[1] + 2)),
                    fig["transversal_name"], size=14)

    # 4. Highlighted F / Z / C guides
    if hl in ("F", "Z", "C") and parallels == 2:
        u_pt, l_pt = centres[0], centres[1]
        scene.line("hl_spine", T(u_pt), T(l_pt), "highlight")
        if hl == "F":
            ext = point(u_pt, 42.0, -vis_acute)
            scene.line("hl_ext", T(u_pt), T(ext), "highlight")
            scene.line("hl_u", T(u_pt), T((308.0, ys[0])), "highlight")
            scene.line("hl_l", T(l_pt), T((308.0, ys[1])), "highlight")
        elif hl == "Z":
            scene.line("hl_u", T(u_pt), T((72.0, ys[0])), "highlight")
            scene.line("hl_l", T(l_pt), T((308.0, ys[1])), "highlight")
        elif hl == "C":
            scene.line("hl_u", T(u_pt), T((308.0, ys[0])), "highlight")
            scene.line("hl_l", T(l_pt), T((308.0, ys[1])), "highlight")

    # 5. Crossing dots and names
    c_names = fig.get("crossing_names") or ()
    for i, c_pt in enumerate(centres):
        scene.dot("c_dot_%d" % i, T(c_pt))
        if i < len(c_names):
            scene.label("c_lbl_%d" % i, T((c_pt[0] - 14, c_pt[1] - 12)),
                        c_names[i], size=14)

    # 6. Angle arcs and labels
    for r_name, c_pt in zip(rows, centres):
        tc = T(c_pt)
        for s_idx, (s_start, s_sweep) in enumerate(row_sectors(r_name), 1):
            key = "%s%d" % (r_name, s_idx)
            if key not in labels:
                continue
            lbl = labels[key]
            # Transform arc endpoints to find screen start/sweep
            p_start = T(point(c_pt, 24.0, s_start))
            p_end = T(point(c_pt, 24.0, s_start + s_sweep))
            p_mid = T(point(c_pt, 46.0, s_start + s_sweep / 2.0))
            ang_a = math.degrees(math.atan2(p_start[1] - tc[1],
                                            p_start[0] - tc[0]))
            ang_b = math.degrees(math.atan2(p_end[1] - tc[1],
                                            p_end[0] - tc[0]))
            sw = (ang_b - ang_a) % 360
            if flip:
                ang_a, sw = ang_b, (ang_a - ang_b) % 360
            if abs(s_sweep - 90) < 1e-8 and lbl == "90°":
                _right_mark(scene, "rt_%s" % key, tc, ang_a, 90, 12.0)
            else:
                accent = (lbl in ("x", "a", "b") or "x" in lbl
                          or s_idx in (2, 4))
                scene.arc("arc_%s" % key, tc, 23.0, ang_a, sw,
                          "angle" if accent else "construction")
                scene.label("lbl_%s" % key, p_mid, lbl,
                            role="angle_label" if accent else "label",
                            size=15)

    return trim(scene.result())


def _draw_parallel_multi(fig):
    scene = Scene("parallel_multi")
    a1, a2 = fig["acute1"], fig["acute2"]
    labels = fig.get("labels", {})
    y_top, y_bot = 62.0, 168.0

    for i, y in enumerate((y_top, y_bot)):
        scene.line("par_%d" % i, (26.0, y), (334.0, y), "boundary")
        _parallel_mark_vec(scene, "pm_%d" % i, (44.0, y), 0.0)

    if fig.get("meet_between"):
        # Two transversals meeting at apex between the parallels
        apex = (180.0, 102.0)
        b1 = (apex[0] - (y_bot - apex[1]) / math.tan(math.radians(a1)), y_bot)
        b2 = (apex[0] + (y_bot - apex[1]) / math.tan(math.radians(a2)), y_bot)
        # Extend both true transversals beyond the upper parallel.
        # Derive the endpoints from their existing directions.
        end_y = y_top - 18.0
        factor = (apex[1] - end_y) / (y_bot - apex[1])
        for name, base in (("t1", b1), ("t2", b2)):
            end = (apex[0] + (apex[0] - base[0]) * factor, end_y)
            scene.line(name, base, end, "boundary")
        scene.arc("arc_b1", b1, 22.0, -a1, a1, "angle")
        if "B1" in labels:
            scene.label("lbl_b1", point(b1, 42.0, -a1 / 2.0), labels["B1"],
                        role="angle_label", size=15)
        scene.arc("arc_b2", b2, 22.0, 180.0, a2, "angle")
        if "B2" in labels:
            scene.label("lbl_b2", point(b2, 42.0, 180.0 + a2 / 2.0),
                        labels["B2"], role="angle_label", size=15)
        return trim(scene.result())

    # Two separate transversals
    s1 = math.tan(math.radians(a1))
    s2 = math.tan(math.radians(a2))
    for idx, (cx, sl, ang, tag) in enumerate(
            ((115.0, s1, a1, "T1"), (248.0, s2, a2, "T2"))):
        u = (cx + 53.0 / sl, y_top)
        l = (cx - 53.0 / sl, y_bot)
        scene.line("tr_%d" % idx, (cx - 88.0 / sl, 203.0),
                   (cx + 88.0 / sl, 27.0), "boundary")
        key = tag + "_U1"
        if key in labels:
            scene.arc("arc_%s" % key, u, 21.0, -ang, ang, "angle")
            scene.label("lbl_%s" % key, point(u, 41.0, -ang / 2.0),
                        labels[key], role="angle_label", size=15)
    return trim(scene.result())
def _draw_angle_triangle(fig):
    scene = Scene("angle_triangle")
    a_deg, b_deg, c_deg = fig["angles"]
    labels = fig["labels"]
    rot = fig.get("rotate", 0)
    flip = fig.get("flip", False)

    # Place B at bottom-left, C at bottom-right, A above from law of sines
    b_raw = (0.0, 0.0)
    c_raw = (1.0, 0.0)
    b_rad, c_rad = math.radians(b_deg), math.radians(c_deg)
    a_rad = math.radians(a_deg)
    # Clamp visual side ratios slightly for extreme angles while keeping topology
    ab = math.sin(c_rad) / math.sin(a_rad)
    a_raw = (ab * math.cos(b_rad), -ab * math.sin(b_rad))

    raw_pts = (a_raw, b_raw, c_raw)
    xs = [p[0] for p in raw_pts]
    ys = [p[1] for p in raw_pts]
    w = max(xs) - min(xs) or 1.0
    h = max(ys) - min(ys) or 1.0
    scale = min(195.0 / w, 135.0 / h)
    cx, cy = (max(xs) + min(xs)) / 2.0, (max(ys) + min(ys)) / 2.0
    centre = (180.0, 120.0)

    def T(p):
        mapped = (centre[0] + (p[0] - cx) * scale,
                  centre[1] + (p[1] - cy) * scale)
        return _rot_pt(mapped, centre, rot, flip)

    pts = [T(p) for p in raw_pts]
    pa, pb, pc = pts

    # 1. Optional shaded halves for reflection/symmetry stages
    if fig.get("shade_halves") and fig.get("symmetry_line"):
        mid_bc = ((pb[0] + pc[0]) / 2.0, (pb[1] + pc[1]) / 2.0)
        scene.add("half_l", "area", "fill",
                  commands=[["M", *pa], ["L", *pb], ["L", *mid_bc], ["Z"]],
                  colour=GREEN)
        scene.add("half_r", "area", "fill",
                  commands=[["M", *pa], ["L", *mid_bc], ["L", *pc], ["Z"]],
                  colour=PEACH)

    # 2. Triangle edges (0: AB, 1: BC, 2: CA)
    edges = ((pa, pb), (pb, pc), (pc, pa))
    for i, (u, v) in enumerate(edges):
        scene.line("edge_%d" % i, u, v, "boundary")

    # 3. Optional parallel line through apex A parallel to BC (Stage 2)
    if fig.get("parallel_apex"):
        bc_dir = math.degrees(math.atan2(pc[1] - pb[1], pc[0] - pb[0]))
        p_left = point(pa, 95.0, bc_dir + 180.0)
        p_right = point(pa, 95.0, bc_dir)
        scene.line("par_apex", p_left, p_right, "construction")
        _parallel_mark_vec(scene, "pm_apex", point(pa, 68.0, bc_dir + 180.0),
                           bc_dir, 1)
        _parallel_mark_vec(scene, "pm_base",
                           ((pb[0] + pc[0]) / 2.0, (pb[1] + pc[1]) / 2.0),
                           bc_dir, 1)

    # 4. Optional symmetry line from A to midpoint D of BC
    if fig.get("symmetry_line"):
        mid_bc = ((pb[0] + pc[0]) / 2.0, (pb[1] + pc[1]) / 2.0)
        scene.line("sym_line", pa, mid_bc, "guide")
        scene.label("sym_D", (mid_bc[0], mid_bc[1] + 15.0), "D", size=14)
        # Right angle mark at D
        d_to_a = math.degrees(math.atan2(pa[1] - mid_bc[1], pa[0] - mid_bc[0]))
        d_to_b = math.degrees(math.atan2(pb[1] - mid_bc[1], pb[0] - mid_bc[0]))
        sw = (d_to_b - d_to_a) % 360
        if sw > 180:
            sw = -(360 - sw)
        _right_mark(scene, "rt_D", mid_bc, d_to_a, sw, 10.0)

    # 5. Optional equal-side ticks (0: AB, 1: BC, 2: CA)
    for idx in fig.get("ticks", ()):
        u, v = edges[idx]
        mid = ((u[0] + v[0]) / 2.0, (u[1] + v[1]) / 2.0)
        perp = math.degrees(math.atan2(v[1] - u[1], v[0] - u[0])) + 90.0
        scene.line("tick_%d" % idx, point(mid, 6.0, perp),
                   point(mid, 6.0, perp + 180.0), "boundary")

    # 6. Optional extended side BC beyond C for exterior angle
    ext = fig.get("extend_c")
    if ext is not None:
        bc_dir = math.degrees(math.atan2(pc[1] - pb[1], pc[0] - pb[0]))
        ext_end = point(pc, 68.0, bc_dir)
        scene.line("ext_bc", pc, ext_end, "boundary")
        ca_dir = math.degrees(math.atan2(pa[1] - pc[1], pa[0] - pc[0]))
        sw = (bc_dir - ca_dir) % 360
        start = ca_dir
        if sw > 180:
            start = bc_dir
            sw = 360 - sw
        scene.arc("ext_arc", pc, 22.0, start, sw, "angle")
        if ext.get("label"):
            scene.label("ext_lbl", point(pc, 39.0, start + sw / 2.0),
                        ext["label"], role="angle_label", size=15)

    # 7. Interior angle arcs, right-angle mark, and labels
    right_idx = fig.get("right")
    for i, (p, lbl) in enumerate(zip(pts, labels)):
        prev_p = pts[(i - 1) % 3]
        next_p = pts[(i + 1) % 3]
        a_prev = math.degrees(math.atan2(prev_p[1] - p[1], prev_p[0] - p[0]))
        a_next = math.degrees(math.atan2(next_p[1] - p[1], next_p[0] - p[0]))
        sw = (a_next - a_prev) % 360
        start = a_prev
        if sw > 180:
            start = a_next
            sw = 360 - sw
        if right_idx == i:
            _right_mark(scene, "rt_%d" % i, p, start, sw, 11.0)
        elif lbl:
            accent = ("x" in lbl or lbl in ("A", "B", "C", "y", "?"))
            scene.arc("tarc_%d" % i, p, 20.0, start, sw,
                      "angle" if accent else "construction")
            scene.label("tlbl_%d" % i, point(p, 37.0, start + sw / 2.0), lbl,
                        role="angle_label" if accent else "label", size=14)

    # 8. Optional vertex names (A, B, C) placed outside centroid
    vnames = fig.get("vertex_names") or ()
    if vnames:
        gx = sum(p[0] for p in pts) / 3.0
        gy = sum(p[1] for p in pts) / 3.0
        for i, (p, name) in enumerate(zip(pts, vnames)):
            out_dir = math.degrees(math.atan2(p[1] - gy, p[0] - gx))
            scene.label("v_%d" % i, point(p, 15.0, out_dir), name, size=14)

    return trim(scene.result())


def _fit_geometry(vertices):
    """Preserve the approved 242 by 154 drawing frame."""
    return fit_vertices(vertices, mx=59, my=38)


def _draw_parallel_quad(fig):
    scene = Scene("parallel_quad")
    shape = fig["shape"]
    angs = fig["angles"]
    labels = fig["labels"]
    # Bottom-left A, bottom-right B, top-right C, top-left D
    y_bot, y_top = 178.0, 68.0
    h = y_bot - y_top
    from questionbank import geometry_constructions as geo

    if shape == "parallelogram":
        dx = h / math.tan(math.radians(angs[0]))
        a, b = (68.0, y_bot), (242.0, y_bot)
        d, c = (a[0] + dx, y_top), (b[0] + dx, y_top)
    elif shape == "rhombus":
        dx = h / math.tan(math.radians(angs[0]))
        side = math.hypot(dx, h)
        a, b = (84.0, y_bot), (84.0 + side, y_bot)
        d, c = (a[0] + dx, y_top), (b[0] + dx, y_top)
    elif shape == "isosceles_trapezium":
        dx = h / math.tan(math.radians(angs[0]))
        a, b = (56.0, y_bot), (304.0, y_bot)
        d, c = (a[0] + dx, y_top), (b[0] - dx, y_top)
    elif shape == "kite":
        a, b, c, d = _fit_geometry(geo.kite(angs[0], angs[2]))
    elif shape == "rectangle_diag":
        given = fig.get("diag_labels", {}).get("BAC")
        if not given:
            raise ValueError("Rectangle diagonal requires angle BAC")
        bac = float(str(given).rstrip("°"))
        a, b, c, d = _fit_geometry(geo.rectangle_diagonal(bac))
    elif shape == "convex":
        a, b, c, d = _fit_geometry(geo.convex_polygon(angs))
    elif shape == "trapezium":
        dx1 = h / math.tan(math.radians(angs[0]))
        dx2 = h / math.tan(math.radians(angs[1]))
        a, b = (54.0, y_bot), (306.0, y_bot)
        d, c = (a[0] + dx1, y_top), (b[0] - dx2, y_top)
    else:
        raise ValueError("Unknown quadrilateral shape: " + str(shape))

    pts = (a, b, c, d)
    scene.polygon(pts, ("ab", "bc", "cd", "da"))
    if shape in ("parallelogram", "trapezium", "isosceles_trapezium", "rhombus"):
        _parallel_mark_vec(scene, "pm_bot", ((a[0] + b[0]) / 2, y_bot), 0.0, 1)
        _parallel_mark_vec(scene, "pm_top", ((d[0] + c[0]) / 2, y_top), 0.0, 1)
    if shape in ("parallelogram", "rhombus"):
        l_mid = ((a[0] + d[0]) / 2, (a[1] + d[1]) / 2)
        r_mid = ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2)
        side_dir = math.degrees(math.atan2(d[1] - a[1], d[0] - a[0]))
        _parallel_mark_vec(scene, "pm_l", l_mid, side_dir, 2)
        _parallel_mark_vec(scene, "pm_r", r_mid, side_dir, 2)
    if fig.get("diagonal"):
        if shape == "rhombus" and labels[1]:
            scene.line("diag_bd", b, d, "guide")
        else:
            scene.line("diag_ac", a, c, "guide")
        dlabels = fig.get("diag_labels") or {}
        if "BAC" in dlabels:
            ab_dir = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
            ac_dir = math.degrees(math.atan2(c[1] - a[1], c[0] - a[0]))
            sw = (ab_dir - ac_dir) % 360
            scene.arc("darc_bac", a, 28.0, ac_dir, sw, "angle")
            scene.label("dlbl_bac", point(a, 50.0, ac_dir + sw / 2.0),
                        dlabels["BAC"], role="angle_label", size=14)

    for i, (p, lbl) in enumerate(zip(pts, labels)):
        if not lbl:
            continue
        prev_p = pts[(i - 1) % 4]
        next_p = pts[(i + 1) % 4]
        a_prev = math.degrees(math.atan2(prev_p[1] - p[1], prev_p[0] - p[0]))
        a_next = math.degrees(math.atan2(next_p[1] - p[1], next_p[0] - p[0]))
        sw = (a_next - a_prev) % 360
        start = a_prev
        if sw > 180:
            start = a_next
            sw = 360 - sw
        accent = lbl in ("a", "b", "c", "x", "y", "B", "D") or "x" in lbl
        scene.arc("qarc_%d" % i, p, 22.0, start, sw,
                  "angle" if accent else "construction")
        scene.label("qlbl_%d" % i, point(p, 39.0, start + sw / 2.0), lbl,
                    role="angle_label" if accent else "label", size=14)

    vnames = fig.get("vertex_names") or ()
    if vnames:
        gx = sum(p[0] for p in pts) / 4.0
        gy = sum(p[1] for p in pts) / 4.0
        for i, (p, name) in enumerate(zip(pts, vnames)):
            out_dir = math.degrees(math.atan2(p[1] - gy, p[0] - gx))
            scene.label("qv_%d" % i, point(p, 15.0, out_dir), name, size=14)

    return trim(scene.result())


def _poly_vertices(n, radius=82.0, centre=(180.0, 115.0)):
    return [point(centre, radius, -90.0 + i * 360.0 / n) for i in range(n)]


def _draw_polygon_fan(fig):
    scene = Scene("polygon_fan")
    n = fig["sides"]
    verts = _poly_vertices(n)

    if fig.get("show_diagonals"):
        for i in range(1, n - 1):
            tri = (verts[0], verts[i], verts[i + 1])
            scene.add("slice_%d" % i, "area", "fill",
                      commands=[["M", *tri[0]], ["L", *tri[1]], ["L", *tri[2]],
                                ["Z"]],
                      colour=GREEN if i % 2 else PEACH)
            if fig.get("numbered"):
                gx = sum(p[0] for p in tri) / 3.0
                gy = sum(p[1] for p in tri) / 3.0
                scene.label("num_%d" % i, (gx, gy), str(i), size=14)

    for i in range(n):
        scene.line("edge_%d" % i, verts[i], verts[(i + 1) % n], "boundary")

    if fig.get("show_diagonals"):
        for i in range(2, n - 1):
            scene.line("diag_%d" % i, verts[0], verts[i], "construction")

    if fig.get("show_origin"):
        scene.dot("origin", verts[0])

    return trim(scene.result())


def _draw_polygon_exterior(fig):
    scene = Scene("polygon_exterior")
    n = fig["sides"]
    mode = fig.get("mode", "single")
    centre = (170.0, 115.0)
    if fig.get("interior_angles"):
        from questionbank import geometry_constructions as geo
        angles = fig["interior_angles"]
        if len(angles) != n:
            raise ValueError("Polygon angle count does not match its sides")
        # Screen y increases downwards. Reverse the mathematical orientation
        # so the walking arrows continue clockwise around the boundary.
        verts = list(reversed(_fit_geometry(geo.convex_polygon(angles))))
    else:
        verts = _poly_vertices(n, 70.0 if mode == "walk" else 74.0, centre)

    for i in range(n):
        scene.line("edge_%d" % i, verts[i], verts[(i + 1) % n], "boundary")

    chosen = range(n) if mode == "walk" else (1,)

    for i in chosen:
        p = verts[i]
        prev = verts[(i - 1) % n]
        following = verts[(i + 1) % n]
        start = math.degrees(math.atan2(p[1] - prev[1], p[0] - prev[0]))
        end = math.degrees(math.atan2(following[1] - p[1],
                                     following[0] - p[0]))
        ext_deg = (end - start) % 360
        if not 0 < ext_deg < 180:
            raise ValueError("Expected a clockwise convex polygon")
        length = 30.0 if mode == "walk" else 62.0
        scene.line("ext_%d" % i, p, point(p, length, start), "guide")

        radius = 16.0 if mode == "walk" else 26.0
        scene.arc("outer_%d" % i, p, radius, start, ext_deg, "angle")
        tip = point(p, radius, start + ext_deg)
        _arrow(scene, "turn_%d" % i, tip, start + ext_deg + 90.0, "angle", 5.0)

        if mode != "walk" and fig.get("ext_label"):
            scene.label("elbl_%d" % i,
                        point(p, radius + 19.0, start + ext_deg / 2.0),
                        fig["ext_label"], role="angle_label", size=14)

        if mode != "walk" and fig.get("int_label"):
            int_deg = 180.0 - ext_deg
            scene.arc("inner_%d" % i, p, 22.0, start + ext_deg, int_deg,
                      "construction")
            scene.label("ilbl_%d" % i,
                        point(p, 41.0, start + ext_deg + int_deg / 2.0),
                        fig["int_label"], size=14)

    # The total turn is for the student to discover.
    return trim(scene.result())


def _draw_polygon_fit(fig):
    scene = Scene("polygon_fit")
    polys = fig["polygons"]
    origin = (180.0, 120.0)
    side_len = 58.0
    cur_dir = -150.0
    colours = (GREEN, PEACH, GREEN)

    for idx, n in enumerate(polys):
        int_deg = 180.0 - 360.0 / n
        ext_deg = 360.0 / n
        pts = [origin]
        heading = cur_dir
        for _ in range(n - 1):
            nxt = point(pts[-1], side_len, heading)
            pts.append(nxt)
            heading += ext_deg
        cmds = [["M", *pts[0]]] + [["L", *p] for p in pts[1:]] + [["Z"]]
        scene.add("pfill_%d" % idx, "area", "fill", commands=cmds,
                  colour=colours[idx % len(colours)])
        for i in range(n):
            scene.line("pe_%d_%d" % (idx, i), pts[i], pts[(i + 1) % n],
                       "boundary")
        cur_dir += int_deg

    gap = 360.0 - sum(180.0 - 360.0 / n for n in polys)
    if gap > 1.0 and fig.get("gap_label"):
        scene.arc("gap_arc", origin, 22.0, cur_dir, gap, "angle")
        scene.label("gap_lbl", point(origin, 40.0, cur_dir + gap / 2.0),
                    fig["gap_label"], role="angle_label", size=15)

    scene.dot("vertex", origin)
    return trim(scene.result())
def build(fig):
    """Build and trim a geometry_scene drawing for one public angle figure."""
    kind = fig["kind"]
    if kind == "composite_geometry":
        from . import composite_scene
        return composite_scene.layout(fig)
    if kind == "angle_rays":
        scene = Scene("angle_rays")
        arm = ARM_MEASURE if fig.get("measure") else ARM_SINGLE
        _draw_rays(scene, "r", (180.0, 115.0), fig, arm, ARC_RADIUS)
        return trim(scene.result())
    if kind == "angle_pair":
        scene = Scene("angle_pair")
        _draw_rays(scene, "left", (95.0, 115.0), fig["left"],
                   ARM_PAIR, ARC_PAIR_RADIUS)
        _draw_rays(scene, "right", (265.0, 115.0), fig["right"],
                   ARM_PAIR, ARC_PAIR_RADIUS)
        return trim(scene.result())
    if kind == "parallel_lines":
        return _draw_parallel_lines(fig)
    if kind == "parallel_multi":
        return _draw_parallel_multi(fig)
    if kind == "parallel_quad":
        return _draw_parallel_quad(fig)
    if kind == "angle_triangle":
        return _draw_angle_triangle(fig)
    if kind == "polygon_fan":
        return _draw_polygon_fan(fig)
    if kind == "polygon_exterior":
        return _draw_polygon_exterior(fig)
    if kind == "polygon_fit":
        return _draw_polygon_fit(fig)
    raise ValueError("Unsupported angles figure: " + str(kind))
"""Render public QuestionBank triangle figures and linked comparisons.

Role: present · Part of: worksheet_studio/triangles · Pure

Uses the geometric drawing primitives established in the triangle
visual studies. Teaching focus is declared by the public figure.
Label positioning is calculated for the intended output width.

layout() returns a standard Studio scene.
inspect_layout() additionally returns clearance diagnostics.
comparison() returns scenes sharing one mathematical frame.

No dependency on gallery applications or private question answers.
"""

from questionbank import triangle_figure as contract

from . import triangle_study_scene as drawing
from . import geometry_label_layout as labels
from .geometry_svg import FILL


# ---- Settings (editable) ---------------------------------------------

STANDARD_WIDTH = 204


# ---- Public figure interpretation ------------------------------------

def checked_figure(figure):
    if (figure.get("kind") != contract.KIND or
            figure.get("version") != contract.VERSION):
        raise ValueError("Unsupported general triangle figure")

    focus = figure["focus"]
    if focus is not None:
        focus = (focus["mode"], focus["vertex"])

    return contract.triangle_figure(
        figure["points"],
        names=figure["vertices"],
        sides=figure["sides"],
        angles=figure["angles"],
        arcs=figure["arcs"],
        rights=figure["rights"],
        focus=focus,
        show_names=figure["show_names"],
        show_fill=figure["show_fill"],
    )


def emphasis(figure):
    focus = figure["focus"]
    if focus is None:
        return (), None

    names = figure["vertices"]
    vertex = focus["vertex"]
    mode = focus["mode"]

    if mode == "opposite":
        return (contract.opposite(names, vertex),), vertex

    if mode == "arms":
        return contract.arms(names, vertex), vertex

    if mode in ("included", "angle"):
        return (), vertex

    if mode in ("side", "unknown"):
        return (contract.opposite(names, vertex),), None

    raise ValueError("Unknown triangle emphasis")


def raw_scene(figure, frame=None):
    figure = checked_figure(figure)
    hot_edges, hot_angle = emphasis(figure)

    angles = {}
    for vertex in figure["arcs"]:
        selected = vertex == hot_angle
        angles[vertex] = {
            "label": figure["angles"].get(vertex),
            "strong": selected,
            "wash": drawing.PEACH if selected else None,
        }

    visible_sides = {
        n: figure["sides"][n]
        for n in figure["vertices"]
        if n in figure["sides"]
    }

    d = drawing.triangle(
        figure["points"],
        vertices=figure["vertices"],
        frame=frame,
        labels=visible_sides,
        angles=angles,
        emphasis=hot_edges,
        names=figure["show_names"],
        fill=FILL if figure["show_fill"] else None,
        rights=figure["rights"],
    )

    scene = d.result()
    scene["shape"] = contract.KIND
    return scene


def inspect_layout(figure, width=STANDARD_WIDTH, frame=None):
    """Return adjusted scene and unresolved positioning diagnostics."""
    scene = raw_scene(figure, frame)
    return labels.solve(scene, width)


def layout(figure, width=STANDARD_WIDTH, frame=None):
    """Build one illustration solely from public mathematical content."""
    return inspect_layout(figure, width, frame)["scene"]


def inspect_comparison(group, width=STANDARD_WIDTH):
    """Fit the union of all linked constructions once."""
    if (group.get("kind") != "triangle_comparison" or
            group.get("version") != contract.VERSION or
            group.get("shared_frame") is not True):
        raise ValueError("Expected a shared-frame comparison")

    figures = [checked_figure(f) for f in group["figures"]]
    if len(figures) < 2:
        raise ValueError("A comparison needs at least two figures")

    frame = drawing.shared_frame([f["points"] for f in figures])

    return [
        inspect_layout(f, width, frame)
        for f in figures
    ]


def comparison(group, width=STANDARD_WIDTH):
    """Return separate same-scale scenes for the intended cell width."""
    return [
        result["scene"]
        for result in inspect_comparison(group, width)
    ]
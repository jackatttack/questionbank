"""Compatibility route for the shared geometry label solver.

Role: present · Part of: worksheet_studio/triangles · Pure

Existing triangle consumers retain their established imports.
New mathematical scenes should import geometry_label_layout.
"""

from .geometry_label_layout import (
    NORMAL_STEPS,
    ANGLE_STEPS,
    SIDE_SHIFTS,
    VERTEX_STEPS,
    MAX_SIDE_FRACTION,
    PADDING,
    move,
    cross,
    difference,
    inside_triangle,
    candidates,
    fits,
    sector_contains_box,
    solve,
)
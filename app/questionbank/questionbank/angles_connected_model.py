"""Connected Angles access to the shared composite geometry library.

Role: contracts · Part of: questionbank/angles · Pure

The mathematical implementations live in geometry_composite.
Existing Connected Angles consumers retain their original imports.
"""

from .geometry_composite import (
    EPSILON,
    require,
    acute,
    interpolate,
    transform,
    intersection,
    extension,
    nested_triangle,
    apex_parallel,
    hourglass,
    diagonal_trapezium,
    missing_parallel,
    shared_baseline,
    regular_polygon,
    crossed_rectangle,
    inscribed_triangle,
)
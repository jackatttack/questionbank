"""Right-angled triangle geometry and reference-angle relationships.

Role: model · Part of: questionbank/trigonometry · Pure

The geometry has a persistent identity. Changing the reference angle
changes the interpretation of the legs without moving the triangle.

Vertices are indexed 0, 1, 2. Vertex 0 is the right angle.
A side is identified by the vertex opposite it.

The drawing contains only public information. Mathematical roles,
unrevealed lengths and solutions belong to the question model.
"""

from math import atan2, cos, degrees, hypot, isfinite, radians, sin


RIGHT = 0
ACUTE = (1, 2)
SIDES = (0, 1, 2)
ENDPOINTS = ((1, 2), (0, 2), (0, 1))

ROLES = ("O", "A", "H")
NAMES = {
    "O": "opposite",
    "A": "adjacent",
    "H": "hypotenuse",
}
RATIOS = {
    "sin": ("O", "H"),
    "cos": ("A", "H"),
    "tan": ("O", "A"),
}
MNEMONICS = {
    "sin": "SOH",
    "cos": "CAH",
    "tan": "TOA",
}


def positive(value):
    value = float(value)
    if not isfinite(value) or value <= 0:
        raise ValueError("Expected a positive finite length")
    return value


def reference(value):
    if type(value) is not int or value not in ACUTE:
        raise ValueError("Choose one of the two acute angles")
    return value


def other(ref):
    return 3 - reference(ref)


def roles(ref):
    """Side index to role, relative to the chosen acute angle."""
    ref = reference(ref)
    return {RIGHT: "H", ref: "O", other(ref): "A"}


def sides(ref):
    """Role to side index."""
    return {role: side for side, role in roles(ref).items()}


def ratio_for(first, second):
    """Choose the trig ratio using the two relevant side roles."""
    if first not in ROLES or second not in ROLES or first == second:
        raise ValueError("Choose two different side roles")
    wanted = {first, second}
    for name, pair in RATIOS.items():
        if set(pair) == wanted:
            return name
    raise ValueError("Unknown side pair")


def triangle(first, second):
    """Construct from lengths 0-1 and 0-2, respectively."""
    first = positive(first)
    second = positive(second)
    return {
        "legs": [first, second],
        "lengths": [positive(hypot(first, second)), second, first],
    }


def angle(model, ref):
    lookup = sides(ref)
    lengths = model["lengths"]
    return degrees(atan2(lengths[lookup["O"]],
                         lengths[lookup["A"]]))


def ratio_value(model, ref, name):
    top, bottom = RATIOS[name]
    lookup = sides(ref)
    lengths = model["lengths"]
    return lengths[lookup[top]] / lengths[lookup[bottom]]


def vertices(model, rotation=0, reflected=False):
    """Drawing coordinates with y increasing downwards.

    Normalise the longest leg to one. No absolute measurements appear
    in the returned coordinates.
    """
    first, second = model["legs"]
    extent = max(first, second)
    first, second = first / extent, second / extent
    rotation = float(rotation)
    if not isfinite(rotation):
        raise ValueError("Expected a finite rotation")
    theta = radians(rotation % 360)
    c, s = cos(theta), sin(theta)

    def transform(x, y):
        if reflected:
            x = -x
        return [round(x*c-y*s, 12), round(x*s+y*c, 12)]

    return [
        transform(0, 0),
        transform(first, 0),
        transform(0, -second),
    ]


def drawing(model, ref, labels, rotation=0, reflected=False,
            angle_label=None):
    """Build a JSON-safe diagram with explicitly supplied labels."""
    ref = reference(ref)
    if any(type(i) is not int or i not in SIDES for i in labels):
        raise ValueError("Unknown triangle side")
    if any(not isinstance(v, str) or not v.strip()
           for v in labels.values()):
        raise ValueError("Expected non-empty side labels")

    return {
        "kind": "right_triangle",
        "vertices": vertices(model, rotation, reflected),
        "right": RIGHT,
        "reference": ref,
        "sides": [
            {"ends": list(ENDPOINTS[i]), "label": labels.get(i)}
            for i in SIDES
        ],
        "angle_label": angle_label,
    }


def identification(model, ref, marked, rotation=0, reflected=False):
    """Exactly two sides to classify. No numerical information."""
    marked = tuple(marked)
    if len(marked) != 2 or len(set(marked)) != 2:
        raise ValueError("Mark exactly two different sides")
    if any(type(i) is not int or i not in SIDES for i in marked):
        raise ValueError("Unknown marked side")

    labels = dict(zip(marked, ("P", "Q")))
    figure = drawing(model, ref, labels, rotation, reflected)
    lookup = roles(ref)
    answer = {labels[i]: lookup[i] for i in marked}
    return figure, answer


def selection(model, ref, pair, rotation=0, reflected=False):
    """Reveal two side roles and ask which ratio connects them."""
    first, second = pair
    name = ratio_for(first, second)
    lookup = sides(ref)
    labels = {lookup[first]: first, lookup[second]: second}
    figure = drawing(model, ref, labels, rotation, reflected)
    return figure, name
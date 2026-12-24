"""Lightweight teaching catalogue built from registered ladder metadata.

Role: gather, clean · Part of: questionbank/app · Pure

Opening the application should not require generating every worksheet.
The catalogue reads curriculum ownership and registered ladder modules.
Stage details can be requested separately when a ladder is opened.
"""

from collections import defaultdict

from questionbank import ladders, progression


# ---- Display names -----------------------------------------------------

TITLES = {
    "angles.foundations": "Angle foundations",
    "angles.parallel": "Parallel lines",
    "angles.triangles": "Triangles and quadrilaterals",
    "angles.polygons": "Polygon angles",
    "angles.connected": "Connected angles",
    "circle.theorems": "Circle theorems",
    "circle.tangents": "Tangent theorems",
    "circle.connected": "Connected circle theorems",
    "factorising.full": "Factorising",
    "quadratics.factorising": "Factorising quadratics",
    "quadratics.solving": "Solving quadratic equations",
    "simultaneous.linear": "Linear simultaneous equations",
}

AREA_ORDER = (
    "Number",
    "Algebra",
    "Ratio",
    "Geometry",
    "Probability",
    "Statistics",
)


# ---- Catalogue ---------------------------------------------------------

def area_order(area):
    """Keep familiar curriculum families in a stable order."""
    try:
        return AREA_ORDER.index(area), area
    except ValueError:
        return len(AREA_ORDER), area


def build_catalogue(bank):
    """Return lightweight ladder records without calling sections()."""
    homes = defaultdict(set)
    for skill in bank.skills.values():
        homes[skill.topic].add(skill.area)

    topic_counts = defaultdict(int)
    for module in ladders.LADDERS.values():
        topic_counts[module.TOPIC] += 1

    rows = []
    for key, module in ladders.LADDERS.items():
        topic = module.TOPIC
        areas = homes.get(topic, set())
        area = getattr(module, "AREA", None)

        if area is None:
            if len(areas) != 1:
                raise ValueError(
                    "Expected one curriculum area for %s, found %r"
                    % (key, sorted(areas))
                )
            area = next(iter(areas))

        if area not in areas:
            raise ValueError(
                "Unknown curriculum home for %s: %s / %s"
                % (key, area, topic)
            )

        title = TITLES.get(key)
        if title is None:
            title = topic
            if topic_counts[topic] > 1:
                suffix = key.split(".")[-1].replace("_", " ").capitalize()
                title = "%s · %s" % (topic, suffix)

        rows.append({
            "key": key,
            "area": area,
            "topic": topic,
            "title": title,
            "version": getattr(module, "VERSION", None),
            "tier": progression.label(key, module.VERSION),
        })

    return sorted(
        rows,
        key=lambda row: (
            area_order(row["area"]),
            row["title"].casefold(),
        ),
    )


def collections(rows):
    """Group catalogue rows without changing their order."""
    grouped = {}
    for row in rows:
        grouped.setdefault(row["area"], []).append(row)
    return grouped


def find_ladders(rows, query):
    """Match every search word against the ladder's public metadata."""
    words = query.casefold().split()
    if not words:
        return list(rows)

    matches = []
    for row in rows:
        text = " ".join(
            (row["title"], row["topic"], row["area"],
             row["key"].replace("_", " ").replace(".", " "))
        ).casefold()
        if all(word in text for word in words):
            matches.append(row)
    return matches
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
    "trigonometry.right": "Right-angled trigonometry",
    "trigonometry.connected": "Connected right triangles",
    "trigonometry.area": "Area of any triangle",
    "trigonometry.cosine": "Cosine rule",
    "trigonometry.sine": "Sine rule",
    "area.circles": "Circles and sectors",
    "ratio.full": "Ratio, in one ladder",
    "ratio.sharing": "Ratio and sharing",
    "proportion.full": "Proportion and rates",
    "ratio.problems": "Ratio problems",
    "number.mixed": "Fractions, percentages and ratio",
    "standard_form.full": "Standard form, in one ladder",
    "standard_form.writing": "Writing standard form",
    "standard_form.calculating": "Calculating in standard form",
    "standard_form.problems": "Using standard form",
    "fractions.full": "Fractions, in one ladder",
    "fractions.understanding": "Understanding fractions",
    "fractions.calculating": "Calculating with fractions",
    "fractions.problems": "Fraction problems",
    "straight_lines.full": "Straight lines, in one ladder",
    "straight_lines.equations": "Equations of straight lines",
    "straight_lines.perpendicular": "Perpendicular lines and midpoints",
    "similarity.full": "Similarity, in one ladder",
    "similarity.lengths": "Similar shapes: lengths",
    "similarity.volumes": "Similar shapes: areas and volumes",
}

# The shelf for ladders that newer ones replace. A module joins it with
# OLDER = True. Its saved sets and reviews still open.
OLDER = "Older ladders"

AREA_ORDER = (
    "Number",
    "Algebra",
    "Ratio",
    "Geometry",
    "Probability",
    "Statistics",
)


# How a teacher would look for a ladder in a long collection, in order. One
# that is new and not listed yet comes at the end, so it is never lost.
FAMILIES = {
    "Number": (
        ("Factors, powers and roots", (
            "factors.full", "indices.full", "surds.full")),
        ("Fractions and percentages", (
            "fractions.understanding", "fractions.calculating",
            "fractions.problems", "percentages.full", "number.mixed")),
        ("Standard form", (
            "standard_form.writing", "standard_form.calculating",
            "standard_form.problems")),
    ),
    "Algebra": (
        ("Expressions", (
            "simplifying.full", "substitution.full", "expanding.full",
            "factorising.full", "algebraic_fractions.full")),
        ("Equations and formulae", (
            "linear.full", "simultaneous.linear", "inequalities.full",
            "formulae.full")),
        ("Quadratics", (
            "quadratics.factorising", "quadratics.solving", "quadratics.graphs",
            "quadratics.formula", "quadratics.square", "quadratics.connected")),
        ("Lines and sequences", (
            "straight_lines.equations", "straight_lines.perpendicular",
            "sequences.full")),
    ),
    "Geometry": (
        ("Angles and bearings", (
            "angles.foundations", "angles.parallel", "angles.triangles",
            "angles.polygons", "angles.connected", "bearings.full")),
        ("Circles", (
            "circle.theorems", "circle.tangents", "circle.connected",
            "area.circles")),
        ("Lengths, areas and similarity", (
            "perimeter.linear", "similarity.lengths", "similarity.volumes")),
        ("Pythagoras and trigonometry", (
            "pythagoras.full", "trigonometry.right", "trigonometry.connected",
            "trigonometry.exact", "trigonometry.sine", "trigonometry.cosine",
            "trigonometry.area")),
        ("Transformations and vectors", (
            "transformation.moves", "transformation.turn", "transformation.scale",
            "transformation.combine", "vector.full")),
    ),
    "Statistics": (
        ("Collecting and showing data", (
            "statistics.sampling", "statistics.displays", "statistics.tables",
            "statistics.pie", "statistics.scatter")),
        ("Averages and spread", (
            "averages.full", "statistics.cumulative", "statistics.box",
            "statistics.histogram")),
    ),
}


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
            "older": getattr(module, "OLDER", False),
        })

    return sorted(
        rows,
        key=lambda row: (
            row["older"],
            area_order(row["area"]),
            row["title"].casefold(),
        ),
    )


def collections(rows):
    """Group rows by area, in their order. Older ladders have one shelf."""
    grouped = {}
    for row in rows:
        shelf = OLDER if row.get("older") else row["area"]
        grouped.setdefault(shelf, []).append(row)
    return grouped


def families(area, rows):
    """[(name, rows)] for one collection. A short one has a single group with
    no name."""
    wanted = {row["key"]: row for row in rows}
    out = []
    for name, keys in FAMILIES.get(area, ()):
        found = [wanted.pop(key) for key in keys if key in wanted]
        if found:
            out.append((name, found))
    if wanted:
        out.append(("More" if out else "", list(wanted.values())))
    return out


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
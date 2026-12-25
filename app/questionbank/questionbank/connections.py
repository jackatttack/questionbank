"""Shared teaching connections and multidimensional mathematical demand.

Role: contracts, check · Part of: questionbank/connections · Pure

A connection describes eligible mathematical relationships.
A ladder explicitly authorises the forms it intends to borrow.
A question can describe its demands independently of its placement.

Existing single-topic questions require no additional fields.
"""

from dataclasses import dataclass
from typing import Tuple


# ---- Connection contracts ---------------------------------------------


@dataclass(frozen=True)
class Connection:
    """A named mathematical relationship shared by multiple topics."""

    key: str                         # Stable connection identifier.
    title: str                       # Teacher-facing title.
    topics: Tuple[str, ...]          # Participating topic names.
    forms: Tuple[str, ...]           # Eligible authored question forms.
    dimensions: Tuple[str, ...]      # Independent teaching progressions.


@dataclass(frozen=True)
class Placement:
    """Explicit permission for a form to appear in a receiving ladder."""

    connection: str                  # Registered relationship.
    form: str                        # Exact authorised question form.
    topic: str                       # Receiving teaching topic.


# ---- Authored connections ---------------------------------------------


PERIMETER = Connection(
    key="linear.perimeter",
    title="Linear equations and perimeter",
    topics=("Linear equations", "Perimeter"),
    forms=(
        "algebra.linear_model.perimeter",
        "algebra.linear_model.equal_perimeters",
        "geometry.perimeter_algebra.radius",
        "geometry.perimeter_algebra.diameter",
        "geometry.perimeter_algebra.algebraic_radius",
        "geometry.perimeter_algebra.algebraic_diameter",
        "geometry.perimeter_algebra.exact_pi",
        "geometry.perimeter_algebra.decimal_pi",
        "geometry.perimeter_algebra.supplied_pi",
        "geometry.perimeter_algebra.semicircle",
        "geometry.perimeter_algebra.arc",
        "geometry.perimeter_algebra.sector",
        "geometry.perimeter_algebra.major_sector",
        "geometry.perimeter_algebra.single_cap",
        "geometry.perimeter_algebra.stadium",
        "geometry.perimeter_algebra.boundary_error",
    ),
    dimensions=("geometry", "algebra"),
)

ANGLES = Connection(
    key="linear.angles",
    title="Linear equations and angles",
    topics=("Linear equations", "Angles"),
    forms=(
        "algebra.linear_model.straight_line",
        "algebra.linear_model.triangle",
        "algebra.linear_model.quadrilateral",
    ),
    dimensions=("geometry", "algebra"),
)

FRACTIONS_DECIMALS = Connection(
    key="fractions.recurring",
    title="Fractions and recurring decimals",
    topics=("Fractions", "Recurring decimals"),
    forms=(
        "number.recurring.arithmetic",
    ),
    dimensions=("fractions", "decimals"),
)

EXPANDING_SURDS = Connection(
    key="expanding.surds",
    title="Expanding brackets with surds",
    topics=("Expanding brackets", "Surds and exact values"),
    forms=(
        "number.surd_expand.single",
        "number.surd_expand.double",
        "number.surd_expand.square",
        "number.surd_expand.collect",
        "number.surd_expand.conjugate",
        "number.surd_application.proof",
    ),
    dimensions=("expanding", "surds"),
)


RATIO_FRACTIONS = Connection(
    key="ratio.fractions",
    title="Ratio and fractions",
    topics=("Ratio", "Fractions and ratio"),
    forms=(
        "number.ratio_fraction.part_whole",
        "number.ratio_fraction.part_part",
        "number.ratio_fraction.from_fraction",
        "number.ratio_fraction.three_parts",
        "number.ratio_fraction.combine_parts",
        "number.ratio_fraction.missing_share",
        "number.ratio_fraction.two_fractions",
        "number.ratio_fraction.successive",
        "number.ratio_fraction.transfer",
        "number.ratio_fraction.compare",
        "number.ratio_fraction.prove",
    ),
    dimensions=("ratio", "fractions"),
)


QUADRATIC_SIMULTANEOUS = Connection(
    key="quadratics.simultaneous",
    title="Linear and quadratic simultaneous equations",
    topics=("Connected quadratics", "Simultaneous equations"),
    forms=(
        "algebra.quadratic_connections.read_meeting",
        "algebra.quadratic_connections.explain_meeting",
        "algebra.quadratic_connections.solve_meeting",
        "algebra.quadratic_connections.coordinates",
        "algebra.quadratic_connections.intersect",
        "algebra.quadratic_connections.count_meeting",
        "algebra.quadratic_connections.find_k",
        "algebra.quadratic_connections.circle_level",
        "algebra.quadratic_connections.circle_line",
        "algebra.quadratic_connections.both_squared",
        "algebra.quadratic_connections.explain_circle",
    ),
    dimensions=("quadratics", "simultaneous"),
)


CONNECTIONS = {
    connection.key: connection
    for connection in (
        PERIMETER, ANGLES, FRACTIONS_DECIMALS,
        EXPANDING_SURDS, RATIO_FRACTIONS,
        QUADRATIC_SIMULTANEOUS,
    )
}


# ---- Relationship discovery -------------------------------------------


def for_topic(topic):
    """Return eligible connections without assigning ladder placements."""
    return tuple(
        connection for connection in CONNECTIONS.values()
        if topic in connection.topics
    )


def for_form(form_id):
    """Find relationships in which a question form can participate."""
    return tuple(
        connection for connection in CONNECTIONS.values()
        if form_id in connection.forms
    )


def validate_registry(bank):
    """Validate known forms while permitting future participating topics."""
    for key, connection in CONNECTIONS.items():
        if key != connection.key:
            raise ValueError("Connection key mismatch: " + key)
        if not connection.title.strip():
            raise ValueError("Missing connection title: " + key)
        if len(set(connection.topics)) < 2:
            raise ValueError("A connection needs two topics: " + key)
        if len(set(connection.topics)) != len(connection.topics):
            raise ValueError("Repeated topic: " + key)
        if not connection.forms:
            raise ValueError("No eligible forms: " + key)
        if len(set(connection.forms)) != len(connection.forms):
            raise ValueError("Repeated form: " + key)
        if not connection.dimensions:
            raise ValueError("Missing difficulty dimensions: " + key)
        if len(set(connection.dimensions)) != len(connection.dimensions):
            raise ValueError("Repeated difficulty dimension: " + key)

        for form_id in connection.forms:
            if form_id not in bank.forms:
                raise ValueError("Unknown connected form: " + form_id)
            form = bank.forms[form_id]
            owner = bank.skills[form.skill].topic
            if owner not in connection.topics:
                raise ValueError("Form owner outside connection: " + form_id)

    return True


# ---- Individual question demand ---------------------------------------


def demand(connection_key, levels, capabilities, intention,
           scaffolding="independent", reasoning="direct",
           requested="x", strategies=()):
    """Describe the teaching demands of one mathematical instance.

    Levels are local progression positions within each contributing
    topic. They are independent of GCSE grade estimates.

    Capabilities identify the actual mathematical operations required.
    Intention records the teaching opportunity for future applications.
    """
    connection = CONNECTIONS.get(connection_key)
    if connection is None:
        raise ValueError("Unknown connection: " + str(connection_key))

    if set(levels) != set(connection.dimensions):
        raise ValueError(
            "Supply exactly these dimensions: %s"
            % (connection.dimensions,)
        )

    for name, level in levels.items():
        if type(level) is not int or level < 1:
            raise ValueError("Invalid progression level for " + name)

    if scaffolding not in ("guided", "prompted", "independent"):
        raise ValueError("Unknown scaffolding: " + scaffolding)

    if reasoning not in (
        "direct", "deduction", "comparison", "justification",
        "construction", "invariant",
    ):
        raise ValueError("Unknown reasoning demand: " + reasoning)

    if not isinstance(intention, str) or not intention.strip():
        raise ValueError("A teaching intention is required")
    if not isinstance(requested, str) or not requested.strip():
        raise ValueError("A requested quantity is required")

    if isinstance(capabilities, str) or not capabilities:
        raise ValueError("Supply mathematical capabilities as a sequence")
    if isinstance(strategies, str):
        raise ValueError("Supply strategies as a sequence")

    for value in tuple(capabilities) + tuple(strategies):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Empty mathematical capability or strategy")

    return {
        "connection": connection_key,
        "levels": dict(levels),
        "capabilities": list(capabilities),
        "intention": intention,
        "scaffolding": scaffolding,
        "reasoning": reasoning,
        "requested": requested,
        "strategies": list(strategies),
    }


def check_demand(item):
    """Validate optional connection metadata without modifying a question."""
    if "demand" not in item:
        return None

    data = item["demand"]
    if not isinstance(data, dict):
        raise ValueError("Question demand must be a dictionary")

    expected = {
        "connection", "levels", "capabilities", "intention",
        "scaffolding", "reasoning", "requested", "strategies",
    }
    if set(data) != expected:
        raise ValueError("Incomplete question demand: " + item["form"])

    checked = demand(
        data["connection"],
        data["levels"],
        data["capabilities"],
        data["intention"],
        data["scaffolding"],
        data["reasoning"],
        data["requested"],
        data["strategies"],
    )

    connection = CONNECTIONS[checked["connection"]]
    if item["form"] not in connection.forms:
        raise ValueError(
            "Form is not eligible for %s: %s"
            % (connection.key, item["form"])
        )

    return connection


# ---- Authored placement ------------------------------------------------


def check_placement(bank, topic, item, placements=()):
    """Accept native forms and explicitly authorised cross-topic forms."""
    form = bank.forms[item["form"]]
    owner = bank.skills[form.skill].topic
    connection = check_demand(item)

    if owner == topic:
        return True

    if connection is None:
        raise ValueError(
            "Cross-topic form requires a connection: " + form.id
        )

    if owner not in connection.topics or topic not in connection.topics:
        raise ValueError(
            "Topic outside connection %s: %s" % (connection.key, topic)
        )

    permission = Placement(connection.key, form.id, topic)
    if permission not in placements:
        raise ValueError(
            "No authored placement for %s in %s" % (form.id, topic)
        )

    return True
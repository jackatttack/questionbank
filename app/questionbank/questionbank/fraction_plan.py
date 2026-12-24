"""The proposed Fractions teaching progression.

Role: settings, contracts · Part of: questionbank/fractions · Pure

Each stage has four deliberately placed mathematical forms.
The plan describes curriculum coverage, not implemented generators.

Local abbreviations expand to existing GCSE catalogue identifiers.
The final extension uses provisional placements pending review of
the exact reasoning and enrichment questions.
"""

from .progression import Progression
from .connections import Placement


# ---- Teaching settings (editable) ------------------------------------

TOPIC = "Fractions"
KEY = "fractions.full"
VERSION = 1

FOUNDATION_STAGES = 39
MAIN_STAGES = 44

PLACEMENTS = (
    Placement(
        "fractions.recurring",
        "number.recurring.arithmetic",
        TOPIC,
    ),
)

SKILLS = {
    "meaning": "fraction_meaning",
    "equiv": "fraction_equivalent",
    "simplify": "fraction_simplify",
    "compare": "fraction_compare",
    "mixed": "mixed_numbers",
    "add": "fraction_add",
    "sub": "fraction_subtract",
    "mul": "fraction_multiply",
    "div": "fraction_divide",
    "ops": "fraction_operations",
    "amount": "fraction_amount",
    "recurring": "recurring",
}


# ---- Part A: understanding ------------------------------------------

UNDERSTANDING = (
    (
        "Reading and shading fractions",
        "meaning.shaded meaning.shade meaning.bar meaning.circle",
    ),
    (
        "Different representations",
        "meaning.bar meaning.circle meaning.shaded equiv.visual",
    ),
    (
        "Equal parts and the whole",
        "meaning.unequal_parts meaning.whole meaning.unequal_parts meaning.whole",
    ),
    (
        "Equivalent fractions",
        "equiv.visual equiv.numerator equiv.numerator equiv.denominator",
    ),
    (
        "Missing values and equivalence chains",
        "equiv.numerator equiv.denominator equiv.several equiv.explain",
    ),
    (
        "Simplifying fractions",
        "simplify.basic simplify.basic simplify.large simplify.improper",
    ),
    (
        "Factors and cancellation",
        "simplify.large simplify.improper simplify.prime simplify.error",
    ),
    (
        "Improper fractions and mixed numbers",
        "mixed.visual mixed.to_improper mixed.to_mixed mixed.to_improper",
    ),
    (
        "Fractions on a number line",
        "meaning.line meaning.line mixed.visual compare.negative",
    ),
    (
        "Comparing fractions",
        "compare.same_denominator compare.same_numerator compare.same_numerator compare.different",
    ),
    (
        "Ordering and common denominators",
        "equiv.common equiv.common compare.different compare.negative",
    ),
    (
        "Fractions between fractions",
        "compare.between compare.between compare.different compare.between",
    ),
)


# ---- Part B: fractions as operators ----------------------------------

QUANTITIES = (
    (
        "Unit fractions of amounts",
        "amount.unit amount.unit amount.unit amount.non_unit",
    ),
    (
        "Non-unit fractions of amounts",
        "amount.non_unit amount.non_unit amount.non_unit mul.integer",
    ),
    (
        "Finding what remains",
        "amount.remaining amount.remaining amount.non_unit amount.remaining",
    ),
    (
        "Finding the original amount",
        "amount.reverse amount.reverse amount.remaining amount.reverse",
    ),
    (
        "Comparing fractional quantities",
        "amount.compare amount.compare amount.reverse amount.compare",
    ),
)


# ---- Part C: additive arithmetic -------------------------------------

ADDITIVE = (
    (
        "Equal denominators",
        "add.same sub.same add.same sub.same",
    ),
    (
        "Related denominators",
        "add.visual add.related sub.visual sub.related",
    ),
    (
        "Different denominators",
        "add.different sub.different add.different sub.different",
    ),
    (
        "Efficient common denominators",
        "add.different add.different sub.different sub.different",
    ),
    (
        "Three fractions and missing terms",
        "add.three sub.three add.missing sub.missing",
    ),
    (
        "Adding mixed numbers",
        "add.mixed add.mixed add.mixed add.missing",
    ),
    (
        "Subtracting mixed numbers",
        "sub.mixed sub.mixed sub.exchange sub.exchange",
    ),
    (
        "Exchanging and crossing zero",
        "sub.exchange sub.signed add.signed sub.signed",
    ),
)


# ---- Part D: multiplicative arithmetic -------------------------------

MULTIPLICATIVE = (
    (
        "Multiplying fractions",
        "mul.integer mul.proper mul.fraction_of_fraction mul.proper",
    ),
    (
        "Cancellation before multiplication",
        "mul.cancel mul.cancel mul.cancel mul.area",
    ),
    (
        "Mixed numbers and signed products",
        "mul.mixed mul.mixed mul.signed mul.signed",
    ),
    (
        "Understanding division and reciprocals",
        "div.capacity div.reciprocal div.reciprocal div.why",
    ),
    (
        "Dividing integers and fractions",
        "div.by_integer div.into_integer div.by_integer div.into_integer",
    ),
    (
        "Dividing fractions",
        "div.proper div.proper div.capacity div.proper",
    ),
    (
        "Mixed numbers and signed division",
        "div.mixed div.mixed div.signed div.signed",
    ),
    (
        "Choosing an operation",
        "add.different sub.different mul.proper div.proper",
    ),
)


# ---- Part E: independent mathematics ---------------------------------

CONSOLIDATION = (
    (
        "Order of operations",
        "ops.brackets ops.brackets ops.mixed ops.mixed",
    ),
    (
        "Fractions in context",
        "sub.remainder mul.area div.capacity amount.compare",
    ),
    (
        "Successive fractions",
        "mul.fraction_of_fraction amount.successive amount.successive amount.successive",
    ),
    (
        "Mixed practice",
        "simplify.improper add.mixed div.mixed ops.brackets",
    ),
    (
        "Find and correct the mistake",
        "simplify.error ops.mistake ops.mistake ops.mistake",
    ),
    (
        "Mixed problem solving",
        "amount.reverse sub.remainder amount.successive ops.proof",
    ),
)


# ---- Part F: deeper mathematical thinking ----------------------------

EXTENSION = (
    (
        "Close fractions and inequalities",
        "compare.close compare.close compare.between compare.close",
    ),
    (
        "Complex fractional expressions",
        "ops.complex ops.complex ops.mixed ops.complex",
    ),
    (
        "Working backwards through changes",
        "amount.reverse_successive amount.reverse_successive amount.compare amount.reverse_successive",
    ),
    (
        "Exact calculations with decimals",
        "div.mixed recurring.arithmetic recurring.arithmetic recurring.arithmetic",
    ),
    (
        "Exact reasoning and proof",
        "ops.proof equiv.explain ops.mixed ops.proof",
    ),
    (
        "Mathematical challenge",
        "compare.between amount.reverse_successive ops.complex ops.proof",
    ),
)


PARTS = (
    ("Understanding", UNDERSTANDING),
    ("Quantities", QUANTITIES),
    ("Addition and subtraction", ADDITIVE),
    ("Multiplication and division", MULTIPLICATIVE),
    ("Independent mathematics", CONSOLIDATION),
    ("Extension", EXTENSION),
)

STAGES = tuple(stage for _, group in PARTS for stage in group)

PROGRESSION = Progression(FOUNDATION_STAGES, len(STAGES))


# ---- Curriculum contracts --------------------------------------------

def form_id(short):
    """Expand a local teaching reference to its catalogue identifier."""
    skill, form = short.split(".")
    return "number." + SKILLS[skill] + "." + form


def stages():
    """Yield stage title and four planned catalogue identifiers."""
    for title, codes in STAGES:
        yield title, tuple(form_id(code) for code in codes.split())


def planned_groups():
    """Provide the minimum contract required for curriculum validation."""
    return [
        (title, [{"form": identity} for identity in identities])
        for title, identities in stages()
    ]


def expected_form(stage, position):
    """Return a planned form using one-based teaching positions."""
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Fractions teaching stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Fractions teaching position")

    codes = STAGES[stage - 1][1].split()
    return form_id(codes[position - 1])
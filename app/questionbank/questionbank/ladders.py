"""QuestionBank owns teaching sequences and their exact snapshots.

Role: plan, check · Part of: questionbank/ladders · Pure
"""

from collections.abc import MutableMapping
import hashlib
import importlib
import json
from . import connections, wording
from .spacing import hint
from .catalogue import REASONING, CONNECTED

# Key -> module name in this package, or (module_name,) for a module that
# exposes a LADDERS tuple of objects with .KEY attributes.
_LADDER_SPECS = {
    "expanding.full": "expanding_v2",
    "factorising.full": "factorising_v3",
    "linear.full": "linear_ladder",
    "perimeter.linear": "perimeter_full",
    "fractions.full": "fraction_ladder",
    "ratio.full": "ratio_ladder",
    "ratio.sharing": ("ratio_family",),
    "proportion.full": ("ratio_family",),
    "ratio.problems": ("ratio_family",),
    "trigonometry.right": ("shorter_ladders",),
    "simplifying.full": ("shorter_ladders",),
    "simultaneous.linear": ("shorter_ladders",),
    "standard_form.writing": ("shorter_ladders",),
    "standard_form.calculating": ("shorter_ladders",),
    "standard_form.problems": ("shorter_ladders",),
    "fractions.understanding": ("shorter_ladders",),
    "fractions.calculating": ("shorter_ladders",),
    "fractions.problems": ("shorter_ladders",),
    "straight_lines.equations": ("shorter_ladders",),
    "straight_lines.perpendicular": ("shorter_ladders",),
    "similarity.lengths": ("shorter_ladders",),
    "similarity.volumes": ("shorter_ladders",),
    "substitution.full": "substitution_v2",
    "formulae.full": "formulae_v2",
    "algebraic_fractions.full": "algebraic_fractions_v2",
    "surds.full": "surds_v2",
    "trigonometry.exact": "exact_trig",
    "straight_lines.full": "straight_lines_v2",
    "indices.full": "indices",
    "bearings.full": "bearings",
    "pythagoras.full": "pythagoras",
    "angles.foundations": "angles_foundations",
    "angles.parallel": "angles_parallel",
    "angles.triangles": "angles_triangles",
    "angles.polygons": "angles_polygons",
    "angles.connected": "angles_connected",
    "trigonometry.connected": "trig_connected",
    "trigonometry.area": "trig_area",
    "trigonometry.cosine": "trig_cosine",
    "trigonometry.sine": "trig_sine",
    "area.circles": "circle_area",
    "number.mixed": "mixed_problems",
    "averages.full": "averages",
    "factors.full": "factors",
    "quadratics.factorising": "quadratics_factorising",
    "quadratics.solving": "quadratics_solving",
    "quadratics.graphs": "quadratics_graphs",
    "quadratics.formula": "quadratics_formula",
    "quadratics.square": "quadratics_square",
    "quadratics.connected": "quadratics_connected",
    "circle.theorems": "circle_theorems",
    "circle.tangents": "circle_tangents",
    "circle.connected": "circle_connected",
    "probability.foundations": "probability_foundations",
    "probability.trees": "probability_trees",
    "standard_form.full": "standard_form",
    "percentages.full": "percentages",
    "sequences.full": "sequences",
    "inequalities.full": "inequalities",
    "statistics.displays": "displays",
    "statistics.tables": "tables",
    "statistics.pie": "pie",
    "statistics.sampling": "sampling",
    "statistics.scatter": "scatter",
    "statistics.histogram": "histogram",
    "statistics.cumulative": "cumulative",
    "statistics.box": "box",
    "similarity.full": "similarity",
    "transformation.moves": "moves",
    "transformation.turn": "turn",
    "transformation.scale": "scale",
    "transformation.combine": "combine",
    "vector.full": "vectors",
}


class _LazyLadders(MutableMapping):
    """Load each ladder module on first access while preserving dict semantics."""

    def __init__(self, specs):
        self._specs = dict(specs)
        self._cache = {}

    def __getitem__(self, key):
        if key in self._cache:
            return self._cache[key]
        if key not in self._specs:
            raise KeyError(key)
        spec = self._specs[key]
        if isinstance(spec, tuple):
            mod = importlib.import_module("." + spec[0], __package__)
            for ladder in mod.LADDERS:
                self._cache.setdefault(ladder.KEY, ladder)
            return self._cache[key]
        mod = importlib.import_module("." + spec, __package__)
        self._cache[key] = mod
        return mod

    def __setitem__(self, key, value):
        self._specs.setdefault(key, None)
        self._cache[key] = value

    def __delitem__(self, key):
        if key not in self._specs:
            raise KeyError(key)
        self._specs.pop(key, None)
        self._cache.pop(key, None)

    def __iter__(self):
        return iter(self._specs)

    def __len__(self):
        return len(self._specs)

    def __contains__(self, key):
        return key in self._specs


LADDERS = _LazyLadders(_LADDER_SPECS)

def extend(bank):
    add = bank.form
    add(
        "algebra.expand",
        "reversed",
        "Expand a constant minus a variable term",
        "A4",
        (2, 4),
        1,
        requires="number.signed",
        model="expression",
    )
    add(
        "algebra.expand",
        "sign_error",
        "Diagnose a sign error when distributing",
        "A4",
        (3, 5),
        2,
        requires="number.signed",
        model="expression",
        ao=REASONING,
    )
    add(
        "algebra.expand_double",
        "cutout",
        "Subtract a corner square from an algebraic area",
        ("A4", "G17"),
        (4, 6),
        3,
        ao=CONNECTED,
        render="rectangle",
        model=("area_partition", "expression"),
    )
    return bank


WRITER = json.JSONEncoder(sort_keys=True, separators=(",", ":"))


def written(data):
    """The exact text that every ID is made from. Changing it changes them all."""
    return WRITER.encode(data)


def fingerprint(text):
    return hashlib.sha256(text.encode()).hexdigest()


def digest(data):
    return fingerprint(written(data))


def joined(parts):
    """written(), for a dict whose values are written already. Its names are
    plain words, such as teaching_steps."""
    return "{%s}" % ",".join(
        '"%s":%s' % (name, parts[name]) for name in sorted(parts))


def parent(key):
    """The long ladder that this one's questions come from, or itself."""
    return getattr(LADDERS.get(key), "PARENT", key)


def homework(bank, key, seed):
    """The sheet that homework draws from. worksheet_plans.py names the
    stages of the long ladder when this one was made shorter."""
    plan = LADDERS[key]
    return build(bank, parent(key), seed, getattr(plan, "LONG", plan))


def build(bank, key, seed, plan=None):
    """plan is an earlier edition of the ladder, or None for today's.

    An ID is the digest of everything in a question or sheet. Writing it all out
    is slow, so each part is written once, and joined to make the larger ones."""
    plan = plan or LADDERS[key]
    groups, texts = [], []
    seen = set()
    for name, items in plan.sections(seed):
        if not items:
            raise ValueError("Empty section " + name)
        questions = []
        for item in items:
            connections.check_placement(
                bank, plan.TOPIC, item, getattr(plan, "PLACEMENTS", ())
            )
            visible = item.get("prompt", item.get("display", item["expression"]))
            parts = {name: written(value) for name, value in item.items()}
            signature = written(visible), parts.get("figure", "null")
            if signature in seen:
                raise ValueError("Duplicate prompt " + str(visible))
            seen.add(signature)
            item["layout"] = hint(item)
            parts["layout"] = written(item["layout"])
            item["id"] = fingerprint(joined(parts))
            parts["id"] = written(item["id"])
            questions.append(joined(parts))
        groups.append(dict(title=name, questions=items))
        texts.append(joined({"title": written(name),
                             "questions": "[%s]" % ",".join(questions)}))
    sheet = dict(
        topic=plan.TOPIC, ladder=key, version=plan.VERSION, seed=seed, sections=groups
    )
    parts = {name: written(value) for name, value in sheet.items()
             if name != "sections"}
    parts["sections"] = "[%s]" % ",".join(texts)
    sheet["id"] = fingerprint(joined(parts))
    return sheet


def questions(sheet):
    return [q for group in sheet["sections"] for q in group["questions"]]


def student(sheet):
    """Only visible givens reach the student renderer."""
    clean = []
    for group in sheet["sections"]:
        items = []
        for q in group["questions"]:
            if "prompt" in q:
                item = {"prompt": [
                    wording.plainer(sheet["ladder"], sheet["version"], line)
                    for line in q["prompt"]]}
            else:
                item = {"display": q.get("display", q["expression"])}
            for key in ("figure", "domain", "shapes"):
                if key in q:
                    item[key] = json.loads(json.dumps(q[key]))
            items.append(item)
        clean.append(dict(title=group["title"], questions=items))
    return dict(
        topic=sheet["topic"],
        seed=sheet["seed"],
        sections=clean,
        id=sheet["id"],
        ladder=sheet["ladder"],
        version=sheet["version"],
    )
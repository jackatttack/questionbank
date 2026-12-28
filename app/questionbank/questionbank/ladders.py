"""QuestionBank owns teaching sequences and their exact snapshots.

Role: plan, check · Part of: questionbank/ladders · Pure
"""

import hashlib
import json
from . import linear_ladder, connections
from .spacing import hint
from . import perimeter_full, factorising_v3
from . import fraction_ladder, ratio_ladder, ratio_family
from . import expanding_v2
from . import substitution_v2, algebraic_fractions_v2
from . import formulae_v2, surds_v2
from . import straight_lines_v2
from . import exact_trig
from . import indices
from . import bearings
from . import pythagoras
from . import angles_foundations
from . import angles_parallel
from . import angles_triangles
from . import angles_polygons
from . import angles_connected
from . import trig_connected
from . import trig_area
from . import trig_cosine
from . import trig_sine
from . import circle_area
from . import mixed_problems
from . import shorter_ladders
from . import averages
from . import factors
from . import quadratics_factorising
from . import quadratics_solving
from . import quadratics_graphs
from . import quadratics_formula
from . import quadratics_square
from . import quadratics_connected
from . import circle_theorems
from . import circle_tangents
from . import circle_connected
from . import probability_foundations
from . import probability_trees
from . import standard_form
from . import percentages
from . import sequences
from . import inequalities
from . import displays
from . import tables
from . import pie
from . import sampling
from . import scatter
from . import histogram
from . import cumulative
from . import box
from . import similarity
from . import moves
from . import turn
from . import scale
from . import combine
from . import vectors
from .catalogue import REASONING, CONNECTED

LADDERS = {
    "expanding.full": expanding_v2,
    "factorising.full": factorising_v3,
    "linear.full": linear_ladder,
    perimeter_full.KEY: perimeter_full,
    fraction_ladder.KEY: fraction_ladder,
    ratio_ladder.KEY: ratio_ladder,
    **{ladder.KEY: ladder for ladder in ratio_family.LADDERS},
    **{ladder.KEY: ladder for ladder in shorter_ladders.LADDERS},
    substitution_v2.KEY: substitution_v2,
    formulae_v2.KEY: formulae_v2,
    algebraic_fractions_v2.KEY: algebraic_fractions_v2,
    surds_v2.KEY: surds_v2,
    exact_trig.KEY: exact_trig,
    straight_lines_v2.KEY: straight_lines_v2,
    indices.KEY: indices,
    bearings.KEY: bearings,
    pythagoras.KEY: pythagoras,
    angles_foundations.KEY: angles_foundations,
    angles_parallel.KEY: angles_parallel,
    angles_triangles.KEY: angles_triangles,
    angles_polygons.KEY: angles_polygons,
    angles_connected.KEY: angles_connected,
    trig_connected.KEY: trig_connected,
    trig_area.KEY: trig_area,
    trig_cosine.KEY: trig_cosine,
    trig_sine.KEY: trig_sine,
    circle_area.KEY: circle_area,
    mixed_problems.KEY: mixed_problems,
    averages.KEY: averages,
    factors.KEY: factors,
    quadratics_factorising.KEY: quadratics_factorising,
    quadratics_solving.KEY: quadratics_solving,
    quadratics_graphs.KEY: quadratics_graphs,
    quadratics_formula.KEY: quadratics_formula,
    quadratics_square.KEY: quadratics_square,
    quadratics_connected.KEY: quadratics_connected,
    circle_theorems.KEY: circle_theorems,
    circle_tangents.KEY: circle_tangents,
    circle_connected.KEY: circle_connected,
    probability_foundations.KEY: probability_foundations,
    probability_trees.KEY: probability_trees,
    standard_form.KEY: standard_form,
    percentages.KEY: percentages,
    sequences.KEY: sequences,
    inequalities.KEY: inequalities,
    displays.KEY: displays,
    tables.KEY: tables,
    pie.KEY: pie,
    sampling.KEY: sampling,
    scatter.KEY: scatter,
    histogram.KEY: histogram,
    cumulative.KEY: cumulative,
    box.KEY: box,
    similarity.KEY: similarity,
    moves.KEY: moves,
    turn.KEY: turn,
    scale.KEY: scale,
    combine.KEY: combine,
    vectors.KEY: vectors,
}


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
                item = {"prompt": list(q["prompt"])}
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
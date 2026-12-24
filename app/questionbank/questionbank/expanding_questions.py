"""Shared authoring contracts for Expanding brackets v2.

Role: generate · Part of: questionbank/expanding · Pure
"""

from copy import deepcopy

from . import expanding_model as model
from .expanding_plan import form_id


def maths(value):
    return {"kind": "math", "value": str(value)}


def words(value):
    return {"kind": "text", "value": str(value)}


def item(code, expression, result, record, steps,
         prompt=None, display=None, figure=None,
         explanation=None, domain=None):

    if not steps:
        raise ValueError("A teaching question needs reasoning")

    q = {
        "form": form_id(code),
        "version": 2,
        "expression": str(expression),
        "result": str(result),
        "expansion_model": deepcopy(record),
        "teaching_steps": deepcopy(steps),
    }

    if prompt is not None:
        q["prompt"] = list(prompt)

    if display is not None:
        q["display"] = str(display)

    if figure is not None:
        q["figure"] = deepcopy(figure)

    if explanation is not None:
        q["explanation_figure"] = deepcopy(explanation)

    if domain is not None:
        q["domain"] = deepcopy(domain)

    return q


def illustration(drawing, role="supporting", teaching=True):
    if role not in ("essential", "supporting"):
        raise ValueError("Unknown illustration role")

    return {
        "kind": "expanding",
        "role": role,
        "teaching": bool(teaching),
        "drawing": deepcopy(drawing),
    }


def product_text(a, b):
    left = model.written([a])
    right = model.written([b])

    if model.coefficient(a) < 0:
        left = "(" + left + ")"

    if model.coefficient(b) < 0:
        right = "(" + right + ")"

    return left + " × " + right


def distribute(code, outside, inside, area=False):
    record = model.product([outside], inside)
    record["task"] = "distribution"

    source = model.multiplier(outside) + model.factor(inside)
    answer = record["expanded"]
    steps = []

    c = model.coefficient(outside)

    if c == -1 and not outside["powers"]:
        steps.append(words(
            "A minus sign before a bracket means multiply every term by -1."
        ))
    elif c < 0:
        steps.append(words(
            "Multiply every term by the negative multiplier."
        ))
    elif c.denominator > 1:
        steps.append(words(
            "Multiply each coefficient by the fraction. Cancel where possible."
        ))
    elif outside["powers"]:
        steps.append(words(
            "Multiply the coefficients and add powers of matching variables."
        ))
    else:
        steps.append(words(
            "Multiply every term inside the bracket by the outside factor."
        ))

    for inside_term, result_term in zip(inside, record["products"]):
        steps.append(maths(
            product_text(outside, inside_term)
            + " = " + model.written([result_term])
        ))

    if record["uncollected"] != answer:
        steps.append(maths(record["uncollected"]))
        steps.append(words("Collect like terms."))

    steps.append(maths(answer))

    figure = None
    explanation = None
    prompt = None
    domain = None

    if area:
        figure = illustration(
            model.area_partition(record), "essential"
        )
        explanation = model.area_partition(record, True)
        prompt = [
            "Find the area of each part of the rectangle.",
            "Write the total area as an expanded expression.",
        ]
        domain = {"variable": "x", "greater_than": 0}

        steps.insert(0, words(
            "Each smaller rectangle has the same height."
        ))

    return item(
        code, source, answer, record, steps,
        prompt=prompt,
        figure=figure,
        explanation=explanation,
        domain=domain,
    )


def diagnose(code, outside, inside, error):
    record = model.product([outside], inside)
    record["task"] = "diagnose_distribution"

    source = model.multiplier(outside) + model.factor(inside)
    correct = record["expanded"]

    if error == "incomplete":
        wrong_terms = [
            record["products"][0],
            *inside[1:],
        ]
        reason = (
            "The outside factor was applied only to the first term."
        )
    elif error == "sign":
        wrong_terms = [
            record["products"][0],
            model.negate(record["products"][1]),
        ]
        reason = (
            "The second product has the wrong sign. "
            "Multiplying two negative numbers gives a positive result."
        )
    else:
        raise ValueError("Unknown misconception")

    wrong = model.written(wrong_terms)

    if wrong == correct:
        raise ValueError("The proposed error is accidentally correct")

    record["incorrect"] = wrong
    record["error"] = error

    steps = [words(reason)]

    for t, product in zip(inside, record["products"]):
        steps.append(maths(
            product_text(outside, t)
            + " = " + model.written([product])
        ))

    steps.append(maths(source + " = " + correct))

    return item(
        code,
        source,
        correct,
        record,
        steps,
        prompt=[
            "A student writes",
            source + " = " + wrong,
            "Explain the mistake and give the correct expansion.",
        ],
    )


def signature(q):
    import json

    visible = q.get("prompt", q.get("display", q["expression"]))

    return json.dumps(
        [visible, q.get("figure")],
        sort_keys=True,
        separators=(",", ":"),
    )
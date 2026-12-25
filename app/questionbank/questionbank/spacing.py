"""Preferred paper width and working room for each generated task.

Role: settings · Part of: questionbank/ladders · Pure
"""


# Lines for single forms that need far more room than their ladder's others.
ROOM = {
    "number.index_equations.both_powers": 9,
    "number.index_equations.express": 8,
    "number.index_equations.quadratic": 12,
    "number.index_equations.collapse": 15,
    "algebra.fraction_operations.collapse": 15,
}


def hint(item):
    if item["form"] in ROOM:
        return dict(columns=1, working_lines=ROOM[item["form"]], diagram=False)
    if "expansion_model" in item and item.get("version") == 2:
        model = item["expansion_model"]
        task = model["task"]
        diagram = "figure" in item

        lines = {
            "distribution": 9,
            "diagnose_distribution": 8,
            "collect": 10,
            "missing_multiplier": 9,
            "missing_inside": 9,
            "perimeter": 7,
            "cost": 9,
            "grid": 7,
            "double": 11,
            "square_error": 9,
            "rectangle": 7,
            "cutout": 7,
            "conjugate_area": 7,
            "nested": 11,
            "two_variables": 11,
            "quadratic_linear": 11,
            "triple": 12,
            "surd_single": 10,
            "surd_double": 10,
            "surd_collect": 11,
            "surd_conjugate": 10,
            "surd_cube_proof": 13,
            "volume": 7,
            "missing_coefficient": 10,
            "cubic_parameter": 11,
            "equivalence": 10,
            "compare_areas": 7,
            "reconstruct": 13,
        }.get(task, 9)

        if diagram and task in ("distribution", "quadratic_linear"):
            lines = 7

        return dict(
            columns=2,
            working_lines=lines,
            diagram=diagram,
        )

    if item["form"].startswith("algebra.factor_connected."):
        family = item["form"].split(".")[-1]
        lines = {
            "subject": 4,
            "fraction": 5,
            "rational_subject": 5,
            "two_methods": 6,
        }.get(family, 6)
        return dict(columns=1, working_lines=lines, diagram=False)
    if "figure" in item:
        return dict(columns=1, working_lines=4, diagram=True)
    if "shapes" in item:
        return dict(columns=1, working_lines=4, diagram=False)
    if item["form"].startswith("algebra.linear_"):
        family = item["form"].split(".")[1]
        if item.get("context"):
            return dict(columns=1, working_lines=7, diagram=False)
        if family == "linear_rational":
            return dict(
                columns=1 if "prompt" in item else 2,
                working_lines=6,
                diagram=False,
            )
        if family == "linear_reason":
            return dict(columns=1, working_lines=5, diagram=False)
        if "prompt" in item:
            return dict(columns=1, working_lines=3, diagram=False)
        lines = {
            "linear_one_step": 2,
            "linear_two_step": 3,
            "linear_balance": 4,
            "linear_brackets": 5,
            "linear_fractions": 5,
        }.get(family, 4)
        if item["form"].endswith((".nested", ".three_terms", ".mixed")):
            lines = 6
        return dict(columns=2, working_lines=lines, diagram=False)
    if "prompt" in item:
        return dict(columns=1, working_lines=4, diagram=False)
    if item["form"].startswith((
        "algebra.factor_monic.",
        "algebra.factor_non_monic.",
        "algebra.difference_squares.",
    )):
        harder = item["form"].endswith((
            ".repeated", ".common_first", ".two_variables"
        ))
        return dict(columns=2, working_lines=4 if harder else 3, diagram=False)
    extra = item["form"].startswith(
        ("algebra.expand_double.", "algebra.expand_collect.")
    )
    return dict(columns=2, working_lines=3 if extra else 2, diagram=False)
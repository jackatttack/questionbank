"""Geometry classifications for connected perimeter applications.

Role: settings · Part of: questionbank/perimeter · Pure
"""

from .catalogue import APPLIED, REASONING, CALC


def build(bank):
    primary = bank.skill(
        "geometry.perimeter_algebra",
        "Form and solve equations from curved boundaries",
        "Geometry",
        "Perimeter",
        ("algebra.linear_two_step",),
    )

    def add(key, title, grade, marks, code="G17", **options):
        options.setdefault("ao", APPLIED)
        options.setdefault("render", "curved_boundary")
        options.setdefault("model", ("curved_boundary", "equation"))
        bank.form(
            primary, key, title,
            ("A17", "A21", code),
            grade, marks, **options
        )

    add("radius", "Use a radius to form a circumference equation",
        (3, 5), 2)
    add("diameter", "Use a diameter to form a circumference equation",
        (3, 5), 2)
    add("algebraic_radius", "Solve with an algebraic radius",
        (4, 6), 3)
    add("algebraic_diameter", "Solve with an algebraic diameter",
        (4, 6), 3)
    add("exact_pi", "Give the unknown exactly in terms of pi",
        (5, 7), 3)
    add("decimal_pi", "Use calculator pi and round the final answer",
        (4, 6), 3, calc=CALC)
    add("supplied_pi", "Use a specified decimal approximation for pi",
        (4, 6), 3)
    add("semicircle", "Include the diameter of a semicircle",
        (4, 6), 3)
    add("arc", "Form an equation from an arc length",
        (4, 6), 3, code="G18")
    add("sector", "Include the radial sides of a sector",
        (5, 7), 4, code="G18")
    add("major_sector", "Use a reflex sector angle",
        (5, 7), 4, code="G18")
    add("single_cap", "Combine three straight edges and a semicircle",
        (5, 7), 4)
    add("stadium", "Combine straight edges and two semicircular ends",
        (5, 7), 4)
    bank.form(
        primary,
        "boundary_error",
        "Diagnose an incorrect perimeter calculation",
        ("A17", "A21", "G17", "G18"),
        (4, 7),
        (3, 4),
        ao=REASONING,
        render=("labelled_polygon", "curved_boundary"),
        model=("polygon", "curved_boundary", "equation"),
    )

    return bank
"""Curriculum forms added for the Quadratics family.

Role: settings · Part of: questionbank/quadratics · Pure

algebra_core already classifies complete monic, non-monic, common-factor
and difference-of-squares factorisations. These forms cover the search
itself: the pieces, partial checks, attempts and exhausted possibilities.
Equations and graphs each have a topic of their own.
"""

from .catalogue import (BOTH, HIGHER, TECHNIQUE, REASONING, PROBLEM, CALC,
                        EITHER, NON_CALC)


SEARCH = "algebra.factor_search"

# Each table: (key, title, grades, marks, tier, objective)
SEARCH_FORMS = (
    ("products", "Find products in a bracket expansion", (3, 4), 1, BOTH, TECHNIQUE),
    ("middle", "Find only the middle coefficient of a monic product",
     (4, 5), 1, BOTH, TECHNIQUE),
    ("constant", "Find only the constant of a product", (3, 4), 1, BOTH, TECHNIQUE),
    ("signs", "Predict the signs inside two brackets", (4, 5), 1, BOTH, REASONING),
    ("pairs", "List or choose factor pairs for a search", (3, 4), 1, BOTH, TECHNIQUE),
    ("explain", "Explain part of a monic factor search", (4, 5), 2, BOTH, REASONING),
    ("attempt", "Improve an unsuccessful monic arrangement",
     (4, 5), 2, BOTH, REASONING),
    ("fully", "Take out a common factor, then factorise a monic quadratic",
     (4, 5), 2, BOTH, TECHNIQUE),
    ("leading", "List the available pieces of a non-monic quadratic",
     (6, 7), 1, HIGHER, TECHNIQUE),
    ("cross", "Combine weighted cross-products", (6, 7), 1, HIGHER, TECHNIQUE),
    ("arrangements", "Compare every arrangement of the available pieces",
     (6, 7), 2, HIGHER, REASONING),
    ("repair", "Diagnose or improve a non-monic arrangement",
     (6, 7), 2, HIGHER, REASONING),
    ("every_value", "Find every coefficient that allows factorisation",
     (7, 8), 3, HIGHER, REASONING),
    ("sides", "Find side lengths by factorising a non-monic area",
     (6, 7), 2, HIGHER, PROBLEM),
    ("exhaust", "Interpret an exhausted integer factor search",
     (7, 8), 2, HIGHER, REASONING),
)

EQUATIONS = "algebra.quadratic_equation"
EQUATION_TOPIC = "Quadratic equations"

EQUATION_FORMS = (
    ("squares", "Square positive and negative inputs", (2, 3), 1, BOTH, TECHNIQUE),
    ("explain_square", "Explain how many inputs give a square",
     (3, 5), 1, BOTH, REASONING),
    ("square", "Solve x squared equal to a square number", (4, 5), 1, BOTH, TECHNIQUE),
    ("isolate", "Isolate a square, then solve", (4, 5), 2, BOTH, TECHNIQUE),
    ("bracket_square", "Solve a squared monic bracket", (4, 5), 2, BOTH, TECHNIQUE),
    ("zero_number", "Find factors of a zero product", (2, 3), 1, BOTH, TECHNIQUE),
    ("zero_letters", "Decide what a product tells you about its factors",
     (3, 4), 1, BOTH, REASONING),
    ("explain_zero", "Explain the zero-product property", (3, 5), 2, BOTH, REASONING),
    ("zero_linear", "Find the input that makes a bracket zero",
     (3, 4), 1, BOTH, TECHNIQUE),
    ("split", "Split a zero product into two linear equations",
     (4, 5), 1, BOTH, TECHNIQUE),
    ("brackets", "Solve a quadratic from supplied brackets", (4, 5), 2, BOTH, TECHNIQUE),
    ("check", "Check a proposed solution", (4, 5), 1, BOTH, REASONING),
    ("error", "Diagnose a mistake when solving a quadratic",
     (4, 5), 2, BOTH, REASONING),
    ("factorise", "Factorise before solving a related equation",
     (4, 5), 2, BOTH, TECHNIQUE),
    ("monic", "Solve a monic quadratic by factorising", (5, 5), 3, BOTH, TECHNIQUE),
    ("rearrange", "Rearrange a quadratic equation to equal zero",
     (4, 5), 1, BOTH, TECHNIQUE),
    ("rearranged", "Rearrange, then solve a monic quadratic", (5, 5), 3, BOTH, TECHNIQUE),
    ("common", "Solve a quadratic with a common factor of x",
     (4, 5), 2, BOTH, TECHNIQUE),
    ("rational_brackets", "Solve from brackets with fractional solutions",
     (5, 6), 2, HIGHER, TECHNIQUE),
    ("non_monic", "Solve a non-monic quadratic by factorising",
     (6, 7), 3, HIGHER, TECHNIQUE),
    ("nonzero_product", "Solve a product that does not equal zero",
     (6, 7), 3, HIGHER, REASONING),
    ("nonzero_error", "Diagnose misuse of the zero-product property",
     (6, 7), 3, HIGHER, REASONING),
    ("two_methods", "Solve a quadratic in two different ways",
     (6, 7), 3, HIGHER, REASONING),
    ("bracket_root", "Solve a squared bracket by taking square roots",
     (6, 7), 2, HIGHER, TECHNIQUE),
    ("hard_rearranged", "Simplify and rearrange before solving",
     (6, 7), 4, HIGHER, TECHNIQUE),
    ("form", "Form a quadratic equation from a context", (6, 7), 1, HIGHER, PROBLEM),
    ("context", "Solve a quadratic and interpret its solutions",
     (6, 7), 3, HIGHER, PROBLEM),
    ("exhaust", "Interpret an exhausted search when solving",
     (6, 8), 2, HIGHER, REASONING),
)

GRAPHS = "algebra.quadratic_graph"
GRAPH_TOPIC = "Quadratic graphs"

# The graph table adds its specification: A11 features, A12 graphs, A18 solving.
GRAPH_FORMS = (
    ("output", "Find an output of a quadratic rule", (3, 4), 1, BOTH, TECHNIQUE, "A12"),
    ("table", "Complete a table of quadratic values", (3, 4), 2, BOTH, TECHNIQUE, "A12"),
    ("changes", "Compare changes in outputs", (4, 5), 2, BOTH, TECHNIQUE, "A12"),
    ("explain", "Explain a feature of quadratic outputs",
     (4, 5), 2, BOTH, REASONING, "A12"),
    ("plot_first", "Build the graph of y = x squared",
     (4, 5), 1, BOTH, TECHNIQUE, "A12"),
    ("judge", "Judge a drawn quadratic graph", (4, 5), 2, BOTH, REASONING, "A12"),
    ("plot_table", "Plot a quadratic graph from a table",
     (4, 5), 2, BOTH, TECHNIQUE, "A12"),
    ("complete_plot", "Complete a table and draw the graph",
     (4, 5), 4, BOTH, TECHNIQUE, "A12"),
    ("check_graph", "Find or explain an error in a table or graph",
     (4, 5), 2, BOTH, REASONING, "A12"),
    ("intercepts", "Read intercepts from a quadratic graph",
     (4, 5), 2, BOTH, TECHNIQUE, "A11"),
    ("turning", "Read or interpret a turning point", (4, 5), 2, BOTH, TECHNIQUE, "A11"),
    ("symmetry", "Use the symmetry of a quadratic graph",
     (4, 5), 2, BOTH, REASONING, "A11"),
    ("midpoint", "Find an axis of symmetry from two roots",
     (4, 5), 2, BOTH, REASONING, "A11"),
    ("root_count", "Decide how many real roots a graph shows",
     (4, 5), 2, BOTH, REASONING, "A11"),
    ("read_graph", "Read inputs and outputs from a quadratic graph",
     (4, 5), 1, BOTH, TECHNIQUE, "A12"),
    ("estimate", "Estimate solutions from a quadratic graph",
     (4, 5), 2, BOTH, TECHNIQUE, "A18"),
    ("solve_graph", "Solve a quadratic equation from its graph",
     (4, 5), 2, BOTH, TECHNIQUE, "A18"),
    ("opening", "Predict which way a quadratic graph opens",
     (5, 6), 1, HIGHER, REASONING, "A12"),
    ("y_intercept", "Find a y-intercept from a rule", (5, 6), 1, HIGHER, TECHNIQUE, "A11"),
    ("x_intercepts", "Find x-intercepts from factorised form",
     (5, 6), 2, HIGHER, TECHNIQUE, "A11"),
    ("sketch", "Sketch a quadratic graph from its rule",
     (6, 7), 3, HIGHER, TECHNIQUE, "A12"),
    ("turn_algebra", "Find a turning point from the roots",
     (6, 7), 3, HIGHER, TECHNIQUE, "A11"),
    ("inequality", "Read where a quadratic output is negative",
     (6, 7), 2, HIGHER, REASONING, "A12"),
    ("intersections", "Interpret where a quadratic meets a line",
     (6, 7), 2, HIGHER, REASONING, "A12"),
    ("find_all", "Deduce features from limited information",
     (6, 8), 4, HIGHER, PROBLEM, "A11"),
    ("no_solution", "Use a minimum to rule out solutions",
     (6, 7), 2, HIGHER, REASONING, "A11"),
    ("unresolved", "Use a graph when factorising fails",
     (6, 8), 3, HIGHER, REASONING, "A18"),
)

FORMULA = "algebra.quadratic_formula"
FORMULA_TOPIC = "The quadratic formula"

# Higher throughout. The formula table adds whether a calculator is needed.
FORMULA_FORMS = (
    ("coefficients", "Identify a, b and c", (5, 6), 1, TECHNIQUE, EITHER),
    ("coefficient_error", "Correct wrongly identified coefficients",
     (5, 6), 2, REASONING, EITHER),
    ("calculator", "Square negative numbers on a calculator", (4, 5), 1, TECHNIQUE, CALC),
    ("calculator_error", "Explain a missing bracket", (4, 6), 2, REASONING, CALC),
    ("substitute", "Substitute into the quadratic formula", (6, 6), 1, TECHNIQUE, EITHER),
    ("entry", "Write a complete calculator entry", (6, 6), 1, TECHNIQUE, CALC),
    ("branch", "Work out one version of the formula", (6, 6), 1, TECHNIQUE, CALC),
    ("explain_branch", "Explain the plus or minus symbol", (6, 6), 1, REASONING, EITHER),
    ("agree", "Use the formula where factorising also works",
     (6, 6), 3, TECHNIQUE, EITHER),
    ("agree_both", "Compare factorising with the formula", (6, 7), 4, REASONING, EITHER),
    ("decimals", "Solve a monic quadratic with the formula", (6, 7), 3, TECHNIQUE, CALC),
    ("decimals_general", "Solve a non-monic quadratic with the formula",
     (6, 7), 3, TECHNIQUE, CALC),
    ("entry_error", "Diagnose a calculator entry", (6, 7), 2, REASONING, EITHER),
    ("incomplete", "Complete an unfinished solution", (6, 7), 2, REASONING, CALC),
    ("standard", "Rewrite an equation to find a, b and c", (5, 6), 2, TECHNIQUE, EITHER),
    ("rearranged", "Rearrange, then use the formula", (6, 7), 4, TECHNIQUE, CALC),
    ("negative", "Solve with a negative leading coefficient", (6, 7), 3, TECHNIQUE, CALC),
    ("equivalent", "Compare equivalent quadratic equations", (6, 7), 4, REASONING, CALC),
    ("choose", "Choose a method for a quadratic equation", (6, 7), 3, REASONING, EITHER),
    ("exact", "Give exact solutions from the formula", (7, 8), 4, TECHNIQUE, EITHER),
    ("exact_error", "Diagnose a mistake when simplifying a solution",
     (7, 8), 2, REASONING, EITHER),
    ("discriminant", "Use the discriminant to count solutions",
     (7, 8), 2, REASONING, EITHER),
    ("explain_discriminant", "Explain a discriminant of zero",
     (7, 8), 1, REASONING, EITHER),
    ("interpret", "Interpret a discriminant", (7, 8), 3, REASONING, EITHER),
)

SQUARE = "algebra.complete_square"
SQUARE_TOPIC = "Completing the square"

# Higher throughout: A4 algebra, A11 turning points, A18 equations.
SQUARE_FORMS = (
    ("expand", "Expand a squared bracket", (4, 5), 1, TECHNIQUE, "A4"),
    ("expand_error", "Explain a missing middle term", (4, 5), 2, REASONING, "A4"),
    ("middle", "Find the middle coefficient of a squared bracket",
     (4, 5), 1, TECHNIQUE, "A4"),
    ("half", "Find a bracket from its middle term", (5, 6), 1, TECHNIQUE, "A4"),
    ("constant", "Find the constant a squared bracket makes",
     (4, 5), 1, TECHNIQUE, "A4"),
    ("constant_error", "Explain the sign of a squared number",
     (4, 5), 2, REASONING, "A4"),
    ("goal", "Find an adjustment to reach a goal number", (4, 5), 1, TECHNIQUE, "A4"),
    ("adjust", "Adjust a squared bracket to match an expression",
     (5, 6), 1, TECHNIQUE, "A4"),
    ("bracket", "Choose a squared bracket", (5, 6), 1, TECHNIQUE, "A4"),
    ("monic", "Complete the square for a monic quadratic", (6, 7), 2, TECHNIQUE, "A4"),
    ("monic_error", "Correct a wrong adjustment", (6, 7), 2, REASONING, "A4"),
    ("multiplier", "Take the leading coefficient out of two terms",
     (6, 7), 1, TECHNIQUE, "A4"),
    ("scaled", "Find the constant a multiplied square makes",
     (6, 7), 1, TECHNIQUE, "A4"),
    ("candidate", "Choose a multiplied squared bracket", (6, 7), 1, TECHNIQUE, "A4"),
    ("adjustment", "Compare the constant made with the goal",
     (6, 7), 2, TECHNIQUE, "A4"),
    ("verify", "Check a completed square by expanding", (6, 7), 2, REASONING, "A4"),
    ("general", "Complete the square for a non-monic quadratic",
     (7, 8), 3, TECHNIQUE, "A4"),
    ("general_error", "Diagnose a forgotten multiplier", (7, 8), 2, REASONING, "A4"),
    ("fraction", "Complete the square with a fractional bracket",
     (7, 8), 3, TECHNIQUE, "A4"),
    ("smallest", "Find the smallest value of a square", (5, 6), 1, REASONING, "A11"),
    ("smallest_error", "Explain why a square is never negative",
     (5, 6), 2, REASONING, "A11"),
    ("output", "Find outputs from completed-square form", (5, 6), 1, TECHNIQUE, "A11"),
    ("input", "Choose the input that makes a bracket zero",
     (5, 6), 1, TECHNIQUE, "A11"),
    ("explain_minimum", "Explain a minimum value", (6, 7), 2, REASONING, "A11"),
    ("extreme", "Read a minimum or maximum value", (6, 7), 2, TECHNIQUE, "A11"),
    ("extreme_error", "Correct a wrong minimum value", (6, 7), 2, REASONING, "A11"),
    ("compare", "Compare a minimum with a maximum", (6, 7), 2, REASONING, "A11"),
    ("optimise", "Complete the square to find a minimum or maximum",
     (7, 8), 4, TECHNIQUE, "A11"),
    ("turning", "Read a turning point from completed-square form",
     (6, 7), 3, TECHNIQUE, "A11"),
    ("roots", "Factorise to find roots", (5, 6), 2, TECHNIQUE, "A11"),
    ("axis", "Find an axis of symmetry from the roots", (5, 6), 1, TECHNIQUE, "A11"),
    ("sketch", "Sketch a quadratic with its turning point",
     (7, 8), 4, TECHNIQUE, "A11"),
    ("root_count", "Count roots from completed-square form",
     (7, 8), 2, REASONING, "A11"),
    ("undo", "Solve an equation in completed-square form", (6, 7), 2, TECHNIQUE, "A18"),
    ("rewrite", "Rewrite an equation with a completed square",
     (6, 7), 1, TECHNIQUE, "A18"),
    ("isolate", "Isolate a squared bracket", (6, 7), 2, TECHNIQUE, "A18"),
    ("finish", "Find both exact solutions", (6, 7), 1, TECHNIQUE, "A18"),
    ("solve", "Solve a monic quadratic by completing the square",
     (7, 8), 4, TECHNIQUE, "A18"),
    ("solve_general", "Solve a non-monic quadratic by completing the square",
     (8, 9), 5, TECHNIQUE, "A18"),
    ("solve_fraction", "Solve by completing the square with fractions",
     (8, 9), 5, TECHNIQUE, "A18"),
    ("no_solution", "Show that an equation has no real solutions",
     (7, 8), 3, REASONING, "A18"),
    ("unfinished", "Find a missing solution", (7, 8), 3, REASONING, "A18"),
    ("find_all", "Work out the features of a graph from its rule",
     (7, 8), 4, PROBLEM, "A11"),
    ("create", "Write a rule with a given turning point", (7, 8), 2, PROBLEM, "A11"),
    ("prove", "Use a completed square to prove a claim", (8, 9), 4, REASONING, "A11"),
)

CONNECTED = "algebra.quadratic_connections"
CONNECTED_TOPIC = "Connected quadratics"

# Higher throughout. A19 meeting points, A16 circles, A21 forming equations.
CONNECTED_FORMS = (
    ("compare_forms", "Show that three forms are equal", (6, 7), 3, REASONING, "A11"),
    ("read_form", "Choose the form that shows a feature", (6, 7), 2, REASONING, "A11"),
    ("explore", "Work out every feature of a quadratic", (7, 8), 5, PROBLEM, "A11"),
    ("choose", "Choose a method and solve", (6, 8), 3, REASONING, "A18"),
    ("exhaust", "Conclude that no integer brackets work", (6, 7), 2, REASONING, "A18"),
    ("exact", "Solve exactly when factorising fails", (7, 8), 3, TECHNIQUE, "A18"),
    ("quicker", "Compare methods for an equation", (6, 7), 2, REASONING, "A18"),
    ("form_area", "Form a quadratic from an area", (6, 7), 2, PROBLEM, "A21"),
    ("solve_area", "Solve a quadratic from an area", (6, 7), 2, TECHNIQUE, "A18"),
    ("interpret_area", "Interpret solutions as lengths", (6, 7), 2, PROBLEM, "A21"),
    ("area", "Solve an area problem with a quadratic", (7, 8), 4, PROBLEM, "A21"),
    ("border_sides", "Write lengths around a border", (6, 7), 2, PROBLEM, "A21"),
    ("form_border", "Form an equation from a border", (7, 8), 2, PROBLEM, "A21"),
    ("solve_border", "Simplify and solve a border equation", (7, 8), 4, TECHNIQUE, "A18"),
    ("interpret_border", "Find the width and area of a border",
     (7, 8), 2, PROBLEM, "A21"),
    ("form_triangle", "Form an equation from a right-angled triangle",
     (7, 8), 2, PROBLEM, "A21"),
    ("solve_triangle", "Solve a quadratic from a triangle", (7, 8), 4, TECHNIQUE, "A18"),
    ("interpret_triangle", "Interpret solutions as triangle sides",
     (7, 8), 2, PROBLEM, "A21"),
    ("triangle", "Find three sides using a quadratic", (8, 9), 5, PROBLEM, "A21"),
    ("side_expression", "Write a side from a perimeter", (6, 7), 1, PROBLEM, "A21"),
    ("area_expression", "Show an expression for an area", (6, 7), 2, REASONING, "A21"),
    ("area_square", "Complete the square for an area", (7, 8), 3, TECHNIQUE, "A11"),
    ("greatest", "Find the greatest possible area", (8, 9), 3, PROBLEM, "A11"),
    ("read_meeting", "Read solutions of simultaneous equations from a graph",
     (5, 6), 2, TECHNIQUE, "A19"),
    ("explain_meeting", "Explain solutions of simultaneous equations",
     (6, 7), 1, REASONING, "A19"),
    ("solve_meeting", "Eliminate y from linear and quadratic simultaneous equations",
     (6, 7), 3, TECHNIQUE, "A19"),
    ("coordinates", "Complete both values in simultaneous equations",
     (6, 7), 2, TECHNIQUE, "A19"),
    ("intersect", "Solve linear and quadratic simultaneous equations",
     (7, 8), 5, TECHNIQUE, "A19"),
    ("count_meeting", "Count solutions of simultaneous equations",
     (8, 9), 3, REASONING, "A19"),
    ("find_k", "Find when simultaneous equations have one solution",
     (8, 9), 4, PROBLEM, "A19"),
    ("on_circle", "Test a point in a circle equation", (6, 7), 2, TECHNIQUE, "A16"),
    ("circle_level", "Solve simultaneous equations with a level line",
     (7, 8), 3, TECHNIQUE, "A16"),
    ("circle_line", "Solve simultaneous equations for a line and a circle",
     (8, 9), 5, TECHNIQUE, "A19"),
    ("explain_circle", "Explain simultaneous equations with one solution", (7, 8), 2, REASONING, "A16"),
    ("rebuild", "Write a quadratic from its roots", (6, 7), 2, TECHNIQUE, "A11"),
    ("not_unique", "Explain why roots do not fix a rule", (7, 8), 2, REASONING, "A11"),
    ("rebuild_roots", "Find a rule from roots and a point", (7, 8), 3, PROBLEM, "A11"),
    ("rebuild_turn", "Find a rule from a turning point and a point",
     (8, 9), 4, PROBLEM, "A11"),
    ("claim", "Test a claim about quadratics", (7, 9), 2, REASONING, "A11"),
    ("maximum", "Find a maximum value", (7, 8), 4, TECHNIQUE, "A11"),
    ("find_range", "Find values that give no real roots", (8, 9), 4, PROBLEM, "A11"),
    ("derive_divide", "Start to derive the quadratic formula",
     (8, 9), 2, REASONING, "A18"),
    ("derive_square", "Complete the square with letters", (9, 9), 4, REASONING, "A18"),
    ("derive_finish", "Finish deriving the quadratic formula",
     (9, 9), 4, REASONING, "A18"),
    ("derive", "Derive and explain the quadratic formula", (9, 9), 6, REASONING, "A18"),
    ("both_squared", "Solve simultaneous equations with both letters squared",
     (8, 9), 5, TECHNIQUE, "A19"),
    ("circle_gradient", "Use symmetry of a circle to find a line",
     (9, 9), 5, PROBLEM, ("A16", "A9")),
)


def build(bank):
    home = bank.skills["algebra.factor_monic"]
    bank.skill(SEARCH, "Search for a quadratic factorisation",
               home.area, home.topic, home.prerequisites)
    for key, title, grades, marks, tier, objective in SEARCH_FORMS:
        bank.form(SEARCH, key, title, "A4", grades, marks, tier=tier,
                  calc=NON_CALC, ao=objective, model="expression",
                  state="implemented")

    bank.skill(EQUATIONS, "Solve quadratic equations", home.area, EQUATION_TOPIC,
               (home.id, SEARCH))
    for key, title, grades, marks, tier, objective in EQUATION_FORMS:
        bank.form(EQUATIONS, key, title, "A18", grades, marks, tier=tier,
                  calc=NON_CALC, ao=objective, model="equation",
                  state="implemented")

    bank.skill(GRAPHS, "Draw and read quadratic graphs", home.area, GRAPH_TOPIC,
               home.prerequisites)
    for key, title, grades, marks, tier, objective, spec in GRAPH_FORMS:
        bank.form(GRAPHS, key, title, spec, grades, marks, tier=tier, ao=objective,
                  model="function", state="implemented")

    bank.skill(FORMULA, "Use the quadratic formula", home.area, FORMULA_TOPIC,
               (EQUATIONS,))
    for key, title, grades, marks, objective, calculator in FORMULA_FORMS:
        bank.form(FORMULA, key, title, "A18", grades, marks, tier=HIGHER,
                  calc=calculator, ao=objective, model="equation",
                  state="implemented")

    bank.skill(SQUARE, "Complete the square", home.area, SQUARE_TOPIC, (EQUATIONS,))
    for key, title, grades, marks, objective, spec in SQUARE_FORMS:
        bank.form(SQUARE, key, title, spec, grades, marks, tier=HIGHER,
                  calc=NON_CALC, ao=objective, model="expression",
                  state="implemented")

    bank.skill(CONNECTED, "Connect quadratic methods", home.area, CONNECTED_TOPIC,
               (EQUATIONS, GRAPHS, FORMULA, SQUARE))
    for key, title, grades, marks, objective, spec in CONNECTED_FORMS:
        bank.form(CONNECTED, key, title, spec, grades, marks, tier=HIGHER,
                  ao=objective, model="equation", state="implemented")
    return bank

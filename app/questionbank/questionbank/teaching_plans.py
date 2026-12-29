"""Which teaching card belongs with which stage of a ladder.

Role: plan, check · Part of: questionbank/teaching_cards · Pure

    plan_for(sheet)           the Plan for exactly this edition, or None
    runs(plan, first, last)   the lesson in order:
                              ("cards", ((key, face), ...)) or
                              ("stages", first, last)

A ladder never knows about its plan. Practice sheets, question numbers, IDs,
reviews and homework are made without looking here. To change a lesson, move
a line. Why it works this way: docs/TEACHING_SEQUENCES_DESIGN.txt.

Card numbers must never be in Set A, and hardly ever in another set: see
clashes(). A new edition of a ladder needs its own plan, read and placed by a
person. How to do a ladder, step by step: docs/CARD_WORKFLOW.txt.
"""

from functools import lru_cache
import re
from typing import NamedTuple

from . import teaching_cards
from .diagram_givens import givens


class Place(NamedTuple):
    card: str            # a key from teaching_cards.py
    side: str            # "before" or "after" the stage, or "revision": with the
    #                      facts cards in the lesson folder, not in the ladder
    stage: int           # counted from 1, in the plan's own edition
    form: str            # a kind of question that stage must hold
    show: str = "pair"   # "pair", or only its "front" or "back"


class Plan(NamedTuple):
    ladder: str
    version: int
    places: tuple        # those that share a gap print in this order


SIDES = ("before", "after", "revision")
SHOWS = {"pair": slice(None), "front": slice(1), "back": slice(1, None)}


def shown(place):
    """The pages a place prints. A card with a second method has three."""
    return teaching_cards.faces(place.card)[SHOWS[place.show]]


# ---- The plans (editable) ----------------------------------------------

LINEAR = Plan("linear.full", 3, (
    Place("two_moves", "before", 4, "algebra.linear_two_step.add"),
    Place("whole_term", "before", 5,
          "algebra.linear_two_step.reversed_difference"),
    Place("bar_covers", "before", 6, "algebra.linear_two_step.grouped_division"),
    Place("both_sides", "before", 8, "algebra.linear_balance.one_constant"),
    Place("minus_bracket", "before", 13, "algebra.linear_brackets.subtract"),
    Place("both_bottoms", "before", 15, "algebra.linear_fractions.both_sides"),
    Place("two_fractions", "before", 16,
          "algebra.linear_fractions.different_denominators"),
    Place("call_it_x", "before", 18, "algebra.linear_model.sum"),
    Place("x_goes", "before", 22, "algebra.linear_reason.identity"),
    Place("x_below", "before", 24, "algebra.linear_rational.shift"),
))

FACTORS = Plan("factors.full", 1, (
    Place("primes", "before", 8, "number.primes.test"),
    Place("hcf", "before", 19, "number.hcf.venn"),
    Place("pick_powers", "before", 24, "number.hcf.given_factors"),
))

FRACTIONS_CALCULATING = Plan("fractions.calculating", 1, (
    Place("add_fractions", "before", 3, "number.fraction_add.different"),
    Place("add_mixed", "before", 6, "number.fraction_add.mixed"),
    Place("multiply", "before", 9, "number.fraction_multiply.proper"),
    Place("divide", "before", 14, "number.fraction_divide.proper"),
))

PERCENTAGES = Plan("percentages.full", 1, (
    Place("build", "before", 8, "number.percent_amount.build"),
    Place("one_factor", "before", 15, "number.percentage_change.multiplier"),
    Place("sale_pair", "before", 16, "number.percentage_change.read_multiplier"),
    Place("price_return", "before", 21, "number.percentage_change.percent_change"),
    Place("reverse", "before", 24, "number.percentage_change.before_change"),
    Place("change", "before", 26, "number.percentage_change.up_and_down"),
    Place("interest", "before", 28, "number.percentage_repeated.compound_balance"),
))

SURDS = Plan("surds.full", 2, (
    Place("surds", "before", 2, "number.surds.simplify"),
    Place("root_groups", "before", 7, "number.surds.collect"),
    Place("hidden_root", "before", 8, "number.surds.simplify_collect"),
    Place("root_square", "after", 10, "number.surds.multiply"),
    Place("root_pair", "before", 16, "number.surd_expand.conjugate"),
    Place("rationalise", "before", 17, "number.rationalise.single"),
))

FORMULAE = Plan("formulae.full", 2, (
    Place("change_subject", "before", 7, "algebra.subject.two_step"),
    Place("subject_bracket", "before", 11, "algebra.subject.bracket"),
    Place("subject_below", "before", 13, "algebra.subject.denominator"),
    Place("subject_twice", "before", 19, "algebra.subject_repeated.both_sides"),
    Place("top_and_bottom", "before", 25,
          "algebra.subject_repeated.denominator"),
))

INEQUALITIES = Plan("inequalities.full", 2, (
    Place("open_closed", "before", 6, "inequality.line.read_ray"),
    Place("negative_x", "before", 15, "inequality.solve.negative_step"),
    Place("both_ends", "before", 24, "inequality.double.double"),
    Place("below_zero", "before", 30, "inequality.quadratic.quadratic"),
))

EXPANDING = Plan("expanding.full", 2, (
    Place("minus_outside", "before", 4, "algebra.expand.negative"),
    Place("letter_outside", "before", 5, "algebra.expand.monomial"),
    Place("take_bracket", "before", 9, "algebra.expand_collect.subtract_bracket"),
    Place("two_brackets", "before", 13, "algebra.expand_double.grid"),
    Place("square_bracket", "before", 16, "algebra.expand_double.square"),
    Place("six_boxes", "before", 20, "algebra.expand_polynomial.quadratic_linear"),
))

FACTORISING = Plan("factorising.full", 3, (
    Place("take_out", "before", 3, "algebra.factor_common.numeric"),
    Place("take_out_x", "before", 5, "algebra.factor_common.combined"),
    Place("two_numbers", "before", 9, "algebra.factor_monic.positive"),
    Place("no_middle", "before", 11, "algebra.difference_squares.monic"),
    Place("split_middle", "before", 15, "algebra.factor_non_monic.positive"),
))

SIMULTANEOUS = Plan("simultaneous.linear", 2, (
    Place("eliminate", "before", 7, "algebra.simultaneous.first_value"),
    Place("make_match", "before", 14, "algebra.simultaneous.solve_one"),
    Place("scale_pair", "before", 17, "algebra.simultaneous.solve_two"),
    Place("shared_point", "before", 27, "algebra.simultaneous.read_graph"),
    Place("swap_expression", "before", 30, "algebra.simultaneous.substitute"),
))

# All of these come after the questions that let the student find the idea.
AREA_CIRCLES = Plan("area.circles", 1, (
    Place("sector", "before", 8, "geometry.circle_area.arc"),
    Place("arc_backwards", "before", 11, "geometry.circle_area.find_angle"),
    Place("segment", "before", 19, "geometry.circle_area.segment"),
))

# After stage 6, so that both triangles have been read before it sums them up.
# After stage 8 for the same reason: by then 45° has been worked out. Its last
# step makes the bottom whole, which stage 19 still lets the student find.
# exact_length repeats more than most, and the teacher said yes: see APPROVED.
TRIGONOMETRY_EXACT = Plan("trigonometry.exact", 1, (
    Place("exact", "after", 6, "geometry.exact_values.swap_mistake"),
    Place("half_square", "after", 8, "geometry.exact_values.write_value"),
    Place("turning_radius", "after", 12,
          "geometry.exact_unit_radius.tan_undefined"),
    Place("exact_length", "before", 22, "geometry.exact_lengths.exact_length"),
))

# Stages 1 to 3 count the triangles and find the formula. Stage 4 uses it.
ANGLES_POLYGONS = Plan("angles.polygons", 2, (
    Place("hexagon", "before", 4, "geometry.angles.poly_irregular"),
    Place("regular_turn", "before", 9, "geometry.angles.poly_reg_int"),
    Place("sides_from_inside", "before", 11, "geometry.angles.poly_sides_int"),
    Place("shared_side", "before", 19, "geometry.angles.poly_gap"),
))

# Transformations. Each ladder draws the arrows and rays at first and then takes
# them away, so a card comes as they go, or once the questions have found it.
MOVED, MIRROR = "geometry.translation.", "geometry.reflection."
ROTATED, CENTRE = "geometry.rotation.", "geometry.rotation_centre."
ENLARGED, COMBINED = "geometry.enlargement.", "geometry.combined_"
TRANSFORM_MOVES = Plan("transformation.moves", 1, (
    Place("slide", "before", 7, MOVED + "translate_shape"),
    Place("hinge", "after", 11, MIRROR + "on_mirror"),
    Place("fold", "before", 15, MIRROR + "reflect_shape"),
    Place("hidden_fold", "after", 20, MIRROR + "find_mirror"),
))

TRANSFORM_TURN = Plan("transformation.turn", 1, (
    Place("trace_arrow", "after", 3, "geometry.turning.trace_shape"),
    Place("turn_pin", "before", 8, ROTATED + "turn_point"),
    Place("two_joins", "after", 16, CENTRE + "corner_fits"),
    Place("half_pin", "before", 19, CENTRE + "half_centre"),
))

# One triangle three times, and only the scale factor changes. The last two are
# Higher.
TRANSFORM_SCALE = Plan("transformation.scale", 1, (
    Place("twice", "before", 4, ENLARGED + "enlarge_point"),
    Place("extend", "after", 12, "geometry.enlargement_centre.rays_meet"),
    Place("reverse_ray", "before", 21, "geometry.negative_enlargement.negative_point"),
    Place("reverse_half", "after", 24, "geometry.negative_enlargement.negative_shape"),
))

# Stages 13 and 14 are between last_first and pass_on. Practice begins at 15.
TRANSFORM_COMBINE = Plan("transformation.combine", 1, (
    Place("order", "after", 1, COMBINED + "order.order_matters"),
    Place("mirror_gap", "after", 5, COMBINED + "mirrors.mirror_pair"),
    Place("mirrors_meet", "after", 6, COMBINED + "mirrors.mirror_pair"),
    Place("last_first", "after", 10, COMBINED + "undo.undo_point"),
    Place("pass_on", "before", 15, COMBINED + "single.draw_two"),
))

# Fractions and Mixed number skills. The bars are the ladders' own, redrawn so
# that the same length is divided again.
PARTS, SKILLS = "number.fraction_", "number.mixed."
FRACTIONS_UNDERSTANDING = Plan("fractions.understanding", 1, (
    Place("equal_units", "after", 3, PARTS + "meaning.unequal_parts"),
    Place("whole_groups", "before", 8, "number.mixed_numbers.to_mixed"),
    Place("more_marks", "after", 12, PARTS + "compare.between"),
    Place("gap", "after", 16, PARTS + "amount.reverse"),
))

# pages and book_back are one book. The second is Higher, and starts at its end.
FRACTIONS_PROBLEMS = Plan("fractions.problems", 1, (
    Place("pages", "after", 2, PARTS + "amount.successive"),
    Place("close", "before", 6, PARTS + "compare.close"),
    Place("book_back", "before", 8, PARTS + "amount.reverse_successive"),
))

MIXED_SKILLS = Plan("number.mixed", 1, (
    Place("nested", "after", 3, SKILLS + "nested"),
    Place("whole_only", "after", 6, SKILLS + "rounding"),
    Place("seconds", "before", 8, SKILLS + "units"),
    Place("split_pay", "before", 10, SKILLS + "pay"),
    Place("no_total", "before", 17, SKILLS + "no_total"),
))

# Indices and Standard form. The laws are found from numbers first, and a card
# comes once the questions have been past the idea it gathers.
INDEX, SHIFT = "number.indices.", "number.ten_shift."
STANDARD, WORKED = "number.standard_form.", "number.standard_calculation."
USED = "number.standard_application."
INDICES = Plan("indices.full", 2, (
    Place("groups", "after", 10, INDEX + "power"),
    Place("cover", "before", 12, INDEX + "which_law"),
    Place("down", "after", 14, INDEX + "negative"),
    Place("fraction_turn", "after", 17, INDEX + "negative_fraction_base"),
    Place("read_flip", "before", 23, "number.fractional_indices.negative"),
    Place("same_base", "before", 30, "number.index_equations.linear_exponents"),
))

STANDARD_WRITING = Plan("standard_form.writing", 1, (
    Place("columns", "after", 6, SHIFT + "shift_rule"),
    Place("whole_count", "before", 14, STANDARD + "internal_zeros"),
    Place("zero_count", "before", 19, STANDARD + "internal_zeros"),
    Place("trade", "after", 25, STANDARD + "missing_power"),
    Place("zoom", "after", 31, STANDARD + "compare"),
))

# ordinary and match_power ask the same sum. Stages 15 and 16 find the second
# way between them.
STANDARD_CALCULATING = Plan("standard_form.calculating", 1, (
    Place("ordinary", "after", 3, WORKED + "add"),
    Place("regroup", "before", 6, WORKED + "renormalise"),
    Place("whole_index", "after", 12, WORKED + "divide"),
    Place("match_power", "before", 17, WORKED + "add"),
))

# The signal and the microscope are whole stories, so their cards wait for the
# last question.
STANDARD_PROBLEMS = Plan("standard_form.problems", 1, (
    Place("pulse", "after", 1, USED + "distance"),
    Place("same_unit", "after", 2, USED + "scale_model"),
    Place("edge", "after", 5, USED + "volume"),
    Place("interval", "before", 12, USED + "bound_perimeter"),
))

# Angles and Bearings. The questions find each relationship, and its card then
# gives one picture to carry into the stages that use it with no help.
ANGLE, BEARING = "geometry.angles.", "geometry.bearings."
ANGLES_FOUNDATIONS = Plan("angles.foundations", 1, (
    Place("one_total", "before", 10, ANGLE + "line_multi"),
    Place("across", "before", 15, ANGLE + "crossing_find"),
))

# inside is the drawing from families, asked again. Stage 13 asks whether every
# acute angle is equal, so two_tracks waits until it is over.
ANGLES_PARALLEL = Plan("angles.parallel", 1, (
    Place("families", "before", 6, ANGLE + "parallel_find"),
    Place("inside", "before", 10, ANGLE + "parallel_name"),
    Place("two_tracks", "after", 13, ANGLE + "multi_transversal"),
    Place("sum_first", "before", 17, ANGLE + "parallel_solve"),
))

ANGLES_TRIANGLES = Plan("angles.triangles", 1, (
    Place("share_base", "before", 8, ANGLE + "iso_apex"),
    Place("outside", "before", 13, ANGLE + "ext_apply"),
))

# Stage 9 has the student decide to add a line, and stage 12 finds the equal
# halves, so those two cards come after them.
ANGLES_CONNECTED = Plan("angles.connected", 1, (
    Place("top_line", "before", 6, ANGLE + "connect_between"),
    Place("bend", "after", 9, ANGLE + "connect_route"),
    Place("half_diagonals", "after", 12, ANGLE + "connect_diagonal"),
    Place("equate", "before", 15, ANGLE + "parallel_solve"),
))

BEARINGS = Plan("bearings.full", 1, (
    Place("stand_here", "before", 5, BEARING + "north_line"),
    Place("long_turn", "before", 12, BEARING + "reflex"),
    Place("return_trip", "before", 17, BEARING + "reverse"),
    Place("journey_corner", "before", 22, BEARING + "interior"),
    Place("components", "before", 27, BEARING + "components"),
))

# Stages 1 to 6 meet the squares and write the equation. Stage 7 solves it.
PYTHAGORAS = Plan("pythagoras.full", 2, (
    Place("squares", "before", 7, "geometry.pythagoras.hypotenuse_find"),
    Place("missing_side", "before", 9, "geometry.pythagoras.leg_find"),
    Place("half_isosceles", "before", 16, "geometry.pythagoras.hidden_use"),
    Place("sketch_distance", "before", 18, "geometry.pythagoras.distance"),
    Place("across_cuboid", "before", 25, "geometry.pythagoras.solid_exact"),
))

# join and turn_b end Foundation. The rest come once their idea has been met,
# and crossing after the first crossing that is worked through in steps.
VECTOR = "geometry.vector_"
VECTOR_FULL = Plan("vector.full", 1, (
    Place("join", "before", 4, VECTOR + "columns.add_columns"),
    Place("turn_b", "before", 6, VECTOR + "columns.subtract_columns"),
    Place("via_o", "after", 13, VECTOR + "routes.write_route"),
    Place("part", "before", 20, VECTOR + "division.divided_route"),
    Place("past", "before", 21, VECTOR + "division.past_the_end"),
    Place("multiple", "after", 23, VECTOR + "proof.prove_parallel"),
    Place("shared", "after", 25, VECTOR + "proof.prove_collinear"),
    Place("crossing", "after", 28, VECTOR + "proof.compare_routes"),
))

# semi and joined have the same half circle. Only joined is Higher.
AROUND, CURVED = "algebra.linear_model.", "geometry.perimeter_algebra."
PERIMETER_LINEAR = Plan("perimeter.linear", 1, (
    Place("actual_width", "before", 3, AROUND + "perimeter"),
    Place("whole_bracket", "before", 5, AROUND + "perimeter"),
    Place("notch", "before", 6, AROUND + "perimeter"),
    Place("equal_edges", "before", 7, AROUND + "equal_perimeters"),
    Place("semi", "before", 10, CURVED + "semicircle"),
    Place("joined", "before", 11, CURVED + "single_cap"),
))

# whole starts at A for both triangles. leftover is the same picture, and takes
# the top piece away.
MATCHED = "geometry.similar_triangles."
SIMILARITY_LENGTHS = Plan("similarity.lengths", 1, (
    Place("there_back", "before", 6, "geometry.similar_lengths.scale_down"),
    Place("angle_pair", "before", 11, MATCHED + "triangle_side"),
    Place("whole", "before", 15, MATCHED + "triangle_side"),
    Place("leftover", "before", 16, MATCHED + "leftover_side"),
    Place("cross", "before", 17, MATCHED + "triangle_side"),
))

# Tiles give k² at stage 2, and cubes give k³ at stage 8. Stage 9 needs both.
SIMILARITY_VOLUMES = Plan("similarity.volumes", 1, (
    Place("top_triangle", "after", 5, "geometry.similar_areas.area_parts"),
    Place("scale", "before", 9, "geometry.similar_volumes.volume_scale"),
    Place("back_to_length", "after", 10,
          "geometry.similar_volumes.length_from_volume"),
    Place("square_units", "before", 17, "geometry.cubic_units.convert_area"),
))

# Stages 5 to 7 find the rule and stage 8 doubles. centre opens the halving.
# Each of the others comes after the stage that lets a student find the idea.
ROUND = "geometry.circles."
CIRCLE_THEOREMS = Plan("circle.theorems", 1, (
    Place("centre", "before", 9, ROUND + "circle_centre"),
    Place("diameter_turn", "before", 14, ROUND + "circle_semicircle"),
    Place("same_chord", "before", 17, ROUND + "circle_segment"),
    Place("across_chord", "before", 20, ROUND + "circle_opposite"),
    Place("split_chord", "before", 24, ROUND + "circle_chord_length"),
))

CIRCLE_TANGENTS = Plan("circle.tangents", 1, (
    Place("touch", "before", 3, ROUND + "tangent_right"),
    Place("two_tangents", "before", 8, ROUND + "tangent_length"),
    Place("tangent_base", "after", 9, ROUND + "tangent_isosceles"),
    Place("choose_vertex", "after", 15, ROUND + "tangent_applies"),
    Place("follow_ab", "before", 18, ROUND + "tangent_alternate"),
    Place("other_ray", "before", 20, ROUND + "tangent_other"),
))

CIRCLE_CONNECTED = Plan("circle.connected", 1, (
    Place("radii_chain", "before", 3, ROUND + "connected_radii"),
    Place("two_alternates", "after", 12, ROUND + "connected_alternate"),
    Place("hidden_diameter", "after", 14, ROUND + "connected_pythagoras"),
))

# Each of these comes after its ladder has let the student find the idea, and
# before the first stage that uses it with no help.
SEQUENCES = Plan("sequences.full", 1, (
    Place("line_up", "before", 16, "sequence.linear.nth_term"),
    Place("falling", "before", 17, "sequence.linear.nth_falling"),
    Place("is_term", "before", 19, "sequence.linear.is_term"),
    Place("second_difference", "before", 28,
          "sequence.quadratic.quadratic_rule"),
))

LINES = "algebra.straight_lines."
STRAIGHT_LINES = Plan("straight_lines.equations", 1, (
    Place("how_steep", "before", 11, LINES + "grad_tri_unit"),
    Place("gradient", "before", 14, LINES + "grad_frac_unit"),
    Place("read_line", "before", 20, LINES + "graph_eq_supported"),
    Place("two_points", "before", 25, LINES + "two_pt_eq"),
    Place("make_y", "before", 26, LINES + "rearrange_div"),
    Place("parallel", "before", 28, LINES + "parallel_point"),
))

PERPENDICULAR = Plan("straight_lines.perpendicular", 1, (
    Place("quarter_turn", "before", 2, LINES + "perp_m_frac"),
    Place("bisector", "before", 7, LINES + "bisector_std"),
    Place("meet", "before", 9, LINES + "intersection_algebra"),
    Place("axes", "before", 10, LINES + "axis_intercepts_implicit"),
))

ALGEBRAIC_FRACTIONS = Plan("algebraic_fractions.full", 3, (
    Place("cancel_factor", "before", 9, "algebra.algebraic_fraction.linear"),
    Place("cancel_quadratic", "before", 12, "algebra.algebraic_fraction.quadratic"),
    Place("opposite", "before", 15, "algebra.algebraic_fraction.opposite"),
    Place("common_bottom", "before", 23, "algebra.fraction_operations.linear"),
    Place("take_away", "before", 25, "algebra.fraction_operations.subtract"),
))

SIMPLIFYING = Plan("simplifying.full", 3, (
    Place("like_terms", "before", 6, "algebra.collect.two_variables"),
    Place("powers", "before", 9, "algebra.collect.powers"),
    Place("add_or_times", "before", 16, "algebra.products.squared"),
    Place("divide_terms", "before", 19, "algebra.products.quotient"),
    Place("power_covers", "before", 21, "algebra.products.powers"),
))

SUBSTITUTION = Plan("substitution.full", 2, (
    Place("hidden_times", "before", 2, "algebra.substitute.single"),
    Place("two_negatives", "before", 10, "algebra.substitute.negative"),
    Place("negative_in", "before", 11, "algebra.substitute.subtract_negative"),
    Place("square_first", "before", 17, "algebra.evaluate.negative_square"),
))

QUADRATICS_FACTORISING = Plan("quadratics.factorising", 1, (
    Place("two_numbers", "before", 7, "algebra.factor_monic.positive"),
    Place("opposite_signs", "before", 10,
          "algebra.factor_monic.negative_constant"),
    Place("arrangements", "before", 21, "algebra.factor_non_monic.positive"),
))

# Stage 4 asks what a squared bracket could be, so its card comes after.
QUADRATICS_SOLVING = Plan("quadratics.solving", 1, (
    Place("two_roots", "after", 4, "algebra.quadratic_equation.bracket_square"),
    Place("zero_product", "before", 10, "algebra.quadratic_equation.brackets"),
    Place("zero_first", "before", 14, "algebra.quadratic_equation.rearranged"),
    Place("lost_zero", "after", 15, "algebra.quadratic_equation.common"),
))

# Stages 1 to 6 build the square in pieces, so the picture waits for stage 7.
# Stage 22 asks how many solutions there could be, before two_steps finds them.
SQUARED = "algebra.complete_square."
QUADRATICS_SQUARE = Plan("quadratics.square", 1, (
    Place("corner_gap", "before", 7, SQUARED + "monic"),
    Place("signed_corner", "before", 8, SQUARED + "monic"),
    Place("two_corners", "before", 13, SQUARED + "general"),
    Place("lowest_value", "before", 17, SQUARED + "extreme"),
    Place("two_steps", "before", 23, SQUARED + "undo"),
))

# Foundation ends at stage 18. Stage 5 asks what is wrong with a curve, so
# smooth_plot comes after it. Stages 19 to 21 find what three_anchors uses.
CURVE = "algebra.quadratic_graph."
QUADRATICS_GRAPHS = Plan("quadratics.graphs", 1, (
    Place("smooth_plot", "after", 5, CURVE + "judge"),
    Place("read_across", "before", 17, CURVE + "solve_graph"),
    Place("three_anchors", "before", 22, CURVE + "sketch"),
    Place("halfway_roots", "before", 23, CURVE + "turn_algebra"),
))

# Stages 14 and 15 ask what a number inside the root means, and what an error
# on a calculator means. count_crossings sums them up, so it comes after both.
BY_FORMULA = "algebra.quadratic_formula."
QUADRATICS_FORMULA = Plan("quadratics.formula", 1, (
    Place("sign_slots", "before", 4, BY_FORMULA + "substitute"),
    Place("two_entries", "before", 6, BY_FORMULA + "agree"),
    Place("zero_then_read", "before", 10, BY_FORMULA + "rearranged"),
    Place("keep_root", "before", 13, BY_FORMULA + "exact"),
    Place("count_crossings", "after", 15, BY_FORMULA + "discriminant"),
))

# Stages 1 to 4 let the student choose a method, so they have no card. Three
# cards come after the student has built the same model a step at a time.
LINKED = "algebra.quadratic_connections."
QUADRATICS_CONNECTED = Plan("quadratics.connected", 2, (
    Place("photo_frame", "after", 6, LINKED + "interpret_border"),
    Place("largest_area", "after", 8, LINKED + "greatest"),
    Place("both_coordinates", "before", 10, LINKED + "intersect"),
    Place("pin_the_curve", "after", 13, LINKED + "rebuild_roots"),
))

# Stages 1 and 2 ask what is possible and what counts. Stage 16 starts from a
# coin, and stage 22 asks which result is better evidence, so those cards wait.
PROBABILITY = Plan("probability.foundations", 1, (
    Place("one_counter", "before", 3, "probability.foundations.fraction_boxes"),
    Place("fair_spinner", "before", 17, "probability.foundations.expect"),
    Place("testing_coin", "after", 22,
          "probability.foundations.compare_evidence"),
))

# One pair of games, asked about twice. Stage 13 comes between, so that the
# second question is a new one. three_tosses follows two tosses on a tree.
PROBABILITY_TREES = Plan("probability.trees", 1, (
    Place("three_tosses", "after", 5, "probability.trees.tree5"),
    Place("exactly_one", "before", 12, "probability.trees.tree12"),
    Place("at_least_one", "before", 14, "probability.trees.tree14"),
    Place("two_draws", "before", 18, "probability.trees.tree18"),
))

# Race Day, then Sports Day, then Book Club. Each card comes after its ladder
# has let the student find the idea, and before they use it alone.
HISTOGRAM = Plan("statistics.histogram", 1, (
    Place("equal_area", "before", 4, "histogram.area.bar_frequency"),
    Place("draw_bar", "before", 5, "histogram.drawing.densities"),
    Place("missing_scale", "before", 8, "histogram.scale.other_frequencies"),
    Place("part_bar", "before", 10, "histogram.estimates.part_bar"),
))

CUMULATIVE = Plan("statistics.cumulative", 1, (
    Place("keep_earlier", "before", 3, "cumulative.totals.add_classes"),
    Place("upper_end", "before", 5, "cumulative.drawing.upper_limit"),
    Place("both_ways", "before", 7, "cumulative.reading.read_time"),
    # After the stage: it asks which totals to use, and the card shows them.
    Place("quarters", "after", 9, "cumulative.spread.three_quartiles"),
))

BOX = Plan("statistics.box", 1, (
    Place("five_values", "before", 4, "box.drawing.draw_box"),
    Place("four_sections", "after", 6, "box.reading.quarter_count"),
    Place("two_races", "before", 8, "box.comparing.faster_median"),
))

DISPLAYS = Plan("statistics.displays", 1, (
    Place("symbol_key", "after", 3, "displays.lists.part_symbol"),
    Place("cut_axis", "after", 10, "displays.judge.misleading"),
))

PIE = Plan("statistics.pie", 1, (
    Place("share_turn", "before", 4, "pie.angles.angle_from_count"),
    Place("reverse_sector", "before", 7, "pie.reading.count_from_angle"),
    Place("share_or_count", "after", 10, "pie.comparing.compare_count"),
))

SCATTER = Plan("statistics.scatter", 1, (
    Place("how_close", "after", 5, "scatter.patterns.steep_strong"),
    Place("which_line", "after", 7, "scatter.lines.best_line"),
    Place("too_far", "after", 10, "scatter.limits.reject_prediction"),
))

AVERAGES = Plan("averages.full", 1, (
    Place("two_middle", "before", 6, "statistics.averages.median_even"),
    Place("share_out", "after", 8, "statistics.averages.redistribute"),
    Place("rebuild_total", "before", 14, "statistics.averages.total"),
    Place("one_missing", "before", 16, "statistics.averages.missing"),
    Place("two_groups", "after", 19, "statistics.averages.combine"),
    Place("table_mean", "before", 21, "statistics.averages.table_mean"),
))

TABLES = Plan("statistics.tables", 1, (
    Place("pupils_or_books", "before", 3, "tables.counts.total_products"),
    Place("middle_places", "before", 4, "tables.counts.median_table"),
    Place("which_whole", "before", 6, "tables.two_way.share_of_row"),
    Place("use_middles", "after", 9, "tables.groups.grouped_mean"),
))

SAMPLING = Plan("statistics.sampling", 1, (
    Place("never_asked", "after", 3, "sampling.ideas.missed_group"),
    Place("same_gap", "before", 6, "sampling.choosing.step_size"),
    Place("same_fraction", "before", 7, "sampling.choosing.allocation"),
))

# Trigonometry. A card sums up what its ladder has just let the student find,
# or opens the first stage that needs it. None comes before its own discovery:
# opposite_pairs waits for stage 3, which finds the rule, two_arms for stage 6,
# which asks where the letters go, and across_angle for stage 16, which asks
# what a negative cosine means.
TRIG = "geometry.trig_"
TRIGONOMETRY_RIGHT = Plan("trigonometry.right", 2, (
    Place("swap_sides", "after", 2, TRIG + "right.identify"),
    Place("pick_ratio", "before", 4, TRIG + "right.choose"),
    Place("length_top", "before", 8, TRIG + "right.trig_top"),
    Place("length_under", "before", 10, TRIG + "right.trig_bottom"),
    Place("inverse_tan", "before", 13, TRIG + "right.inverse_decimal"),
))

TRIGONOMETRY_SINE = Plan("trigonometry.sine", 2, (
    Place("opposite_pairs", "after", 3, TRIG + "sine.why"),
    Place("sine_side", "before", 7, TRIG + "sine.side"),
    Place("sine_angle", "before", 10, TRIG + "sine.angle"),
    Place("two_places", "after", 13, TRIG + "sine.how_many"),
))

TRIGONOMETRY_COSINE = Plan("trigonometry.cosine", 1, (
    Place("two_arms", "after", 6, TRIG + "cosine.formula"),
    Place("across_side", "before", 10, TRIG + "cosine.exact"),
    Place("across_angle", "before", 17, TRIG + "cosine.angle"),
))

TRIGONOMETRY_AREA = Plan("trigonometry.area", 1, (
    Place("vee_height", "after", 3, TRIG + "area.build"),
    Place("twin_heights", "after", 11, TRIG + "area.opening"),
    Place("keep_half", "before", 13, TRIG + "area.length"),
))

TRIGONOMETRY_CONNECTED = Plan("trigonometry.connected", 1, (
    Place("pass_height", "before", 9, TRIG + "connected.combine"),
    Place("halve_apex", "before", 10, TRIG + "connected.isosceles"),
    Place("floor_angle", "before", 15, TRIG + "connected.solid"),
))

# Ratio. Counters, then piles, then one pile called k. The three changes that
# start from the same counters are for revision: three in a row would stop the
# practice, and add_green has already shown the idea.
SHARE, CHANGE, BY_ALGEBRA = ("ratio." + name for name in (
    "share.", "change.", "algebraic."))
RATIO_SHARING = Plan("ratio.sharing", 1, (
    Place("counters_whole", "before", 4, "number.ratio_fraction.part_whole"),
    Place("same_groups", "before", 9, "ratio.simplify.integers"),
    Place("no_bottoms", "before", 13, "ratio.simplify.fractions"),
    Place("share_total", "before", 18, SHARE + "total"),
    Place("share_one", "before", 20, SHARE + "other_share"),
    Place("share_extra", "before", 22, SHARE + "difference"),
    Place("pile_k", "before", 25, SHARE + "pile_k"),
    Place("match_blues", "before", 29, CHANGE + "combine_scale"),
    Place("add_green", "before", 30, CHANGE + "add_known"),
    Place("green_in", "revision", 30, CHANGE + "add_known"),
    Place("orange_out", "revision", 30, CHANGE + "add_known"),
    Place("orange_flip", "revision", 30, CHANGE + "add_known"),
))

# The first two questions of stage 2 end with equal numbers, as level_jars
# does. The last two do not, so one_jar follows once they have been met.
RATIO_PROBLEMS = Plan("ratio.problems", 1, (
    Place("level_jars", "before", 2, CHANGE + "original_from_change"),
    Place("one_jar", "after", 2, CHANGE + "original_from_change"),
    Place("move_beads", "before", 4, CHANGE + "transfer_amount"),
    Place("mix_paint", "before", 5, CHANGE + "mixtures"),
    Place("keep_bracket", "before", 9, BY_ALGEBRA + "linear_parts"),
    Place("build_fraction", "before", 11, BY_ALGEBRA + "evaluate_fraction"),
    Place("letters_apart", "before", 12, BY_ALGEBRA + "hidden_ratio"),
    Place("area_to_length", "before", 13, BY_ALGEBRA + "nonlinear"),
    Place("all_pairs", "before", 14, BY_ALGEBRA + "all_solutions"),
))

# Proportion and rates. All 23 cards are in the ladder: the teacher chose that
# over keeping seven of them for revision (27 December 2026). Each is before the
# stage it opens, and the two maps, the first two rules and the four rules with
# powers are read as sets. Only the two tanks wait until after their stage.
SCALING, RATE, RULE = ("ratio." + name for name in (
    "scaling.", "rates.", "proportion."))
PROPORTION = Plan("proportion.full", 1, (
    Place("one_minute", "before", 2, SCALING + "find_one"),
    Place("scale_recipe", "before", 4, SCALING + "fractional_multiplier"),
    Place("runs_out", "before", 5, SCALING + "limiting"),
    Place("same_multiplier", "before", 6, SCALING + "exchange"),
    Place("same_amount", "before", 7, SCALING + "best_buy"),
    Place("complete_group", "before", 8, SCALING + "offer"),
    Place("map_to_ground", "before", 9, SCALING + "map_scale"),
    Place("ground_to_map", "before", 9, SCALING + "map_scale"),
    Place("per_hour", "before", 13, RATE + "speed"),
    Place("whole_hour", "before", 14, RATE + "speed_units"),
    Place("one_cube", "before", 15, RATE + "density"),
    Place("half_area", "before", 16, RATE + "pressure"),
    Place("double_flow", "before", 18, RATE + "inverse"),
    Place("starts_at_zero", "after", 19, RATE + "direct_graph"),
    Place("two_taps", "before", 22, RATE + "together"),
    Place("direct_rule", "before", 25, RULE + "direct_equation"),
    Place("inverse_rule", "before", 25, RULE + "inverse_equation"),
    Place("square_rule", "before", 26, RULE + "direct_power"),
    Place("inverse_square", "before", 26, RULE + "inverse_power"),
    Place("root_rule", "before", 26, RULE + "direct_power"),
    Place("inverse_root", "before", 26, RULE + "inverse_power"),
    Place("whole_square", "before", 27, RULE + "back_to_x"),
    Place("quarter_more", "before", 28, RULE + "scaled_change"),
))

PLANS = {(plan.ladder, plan.version): plan for plan in (
    LINEAR, FACTORS, FRACTIONS_CALCULATING, PERCENTAGES, SURDS, FORMULAE,
    INEQUALITIES, EXPANDING, FACTORISING, SIMULTANEOUS, CIRCLE_THEOREMS,
    AREA_CIRCLES, TRIGONOMETRY_EXACT, ANGLES_POLYGONS, PYTHAGORAS,
    ANGLES_FOUNDATIONS, ANGLES_PARALLEL, ANGLES_TRIANGLES, ANGLES_CONNECTED,
    BEARINGS, INDICES, STANDARD_WRITING, STANDARD_CALCULATING,
    STANDARD_PROBLEMS, TRANSFORM_MOVES, TRANSFORM_TURN, TRANSFORM_SCALE,
    TRANSFORM_COMBINE, FRACTIONS_UNDERSTANDING, FRACTIONS_PROBLEMS,
    MIXED_SKILLS, CIRCLE_TANGENTS, CIRCLE_CONNECTED,
    VECTOR_FULL, PERIMETER_LINEAR, SIMILARITY_LENGTHS, SIMILARITY_VOLUMES, SEQUENCES, STRAIGHT_LINES, PERPENDICULAR,
    ALGEBRAIC_FRACTIONS, SIMPLIFYING, SUBSTITUTION, QUADRATICS_FACTORISING,
    QUADRATICS_SOLVING, QUADRATICS_SQUARE, QUADRATICS_GRAPHS,
    QUADRATICS_FORMULA, QUADRATICS_CONNECTED, PROBABILITY, PROBABILITY_TREES, HISTOGRAM, CUMULATIVE,
    BOX, DISPLAYS, PIE, SCATTER, AVERAGES, TABLES, SAMPLING,
    TRIGONOMETRY_RIGHT, TRIGONOMETRY_SINE, TRIGONOMETRY_COSINE,
    TRIGONOMETRY_AREA, TRIGONOMETRY_CONNECTED, RATIO_SHARING,
    RATIO_PROBLEMS, PROPORTION)}


# ---- What may repeat ---------------------------------------------------

MOST = 0.05          # of other sets may ask what a card works out


class Approved(NamedTuple):
    most: float      # its own limit. Past this it needs asking about again
    run: str         # the Anvil run where the teacher said yes
    why: str


# The only cards that may pass MOST, and only in these ladders. Add one when
# the teacher has said yes to it by name. The count is always printed.
APPROVED = {
    ("inequalities.full", "open_closed"): Approved(
        0.07, "20261227_160344", "Every small whole number is already used by "
        "another set, so any other choice repeats as often."),
    ("quadratics.factorising", "two_numbers"): Approved(
        0.10, "20261227_165207", "It is the card from Factorising, shown again "
        "so that both ladders start from the same picture."),
    ("trigonometry.exact", "exact_length"): Approved(
        0.21, "20261227_190447", "14 halves to 7, which keeps the last step "
        "easy. Counting equilateral triangles with sides of 14 it is 19%, and "
        "he chose to keep it knowing that."),
}


def limit(plan, key):
    """How many of a hundred, as a fraction, may repeat this card."""
    allowed = APPROVED.get((plan.ladder, key))
    return allowed.most if allowed else MOST


# ---- Reading a plan ----------------------------------------------------

def plan_for(sheet):
    return PLANS.get((sheet["ladder"], sheet["version"]))


def cards(plan):
    """The keys of a plan's cards, once each, in teaching order."""
    return tuple(dict.fromkeys(place.card for place in plan.places))


def inside(plan):
    """The cards that print inside the ladder. The rest are for revision."""
    return tuple(dict.fromkeys(
        place.card for place in plan.places if place.side != "revision"))


def problems(plan, sheet):
    """What is wrong with a plan, in words. Empty when it is sound."""
    if (plan.ladder, plan.version) != (sheet["ladder"], sheet["version"]):
        return ["It is for %s version %d, not %s version %d" % (
            plan.ladder, plan.version, sheet["ladder"], sheet["version"])]
    found, explained = [], set()
    for place in plan.places:
        name = "%s, %s stage %d: " % (place.card, place.side, place.stage)
        if place.card not in teaching_cards.BY_KEY:
            found.append(name + "there is no such card")
        if place.side not in SIDES or place.show not in SHOWS:
            found.append(name + "check its side and what it shows")
            continue
        if not 1 <= place.stage <= len(sheet["sections"]):
            found.append(name + "there is no such stage")
            continue
        forms = [q["form"] for q in
                 sheet["sections"][place.stage - 1]["questions"]]
        if place.form not in forms:
            found.append(name + "that stage does not hold " + place.form)
        if "back" in shown(place):
            if place.card in explained:
                found.append(name + "it is explained twice")
            explained.add(place.card)
    return found


def runs(plan, first, last):
    """The lesson for these stages. A card travels with its stage.

    A back whose front was left out is given its front again.
    """
    order, asked, start = [], set(), first

    def faces(side, stage):
        found = []
        for place in plan.places:
            if (place.side, place.stage) != (side, stage):
                continue
            pages = shown(place)
            if "front" not in pages and place.card not in asked:
                pages = teaching_cards.faces(place.card)
            if "front" in pages:
                asked.add(place.card)
            found.extend((place.card, face) for face in pages)
        return tuple(found)

    for stage in range(first, last + 1):
        for side in ("before", "after"):
            cards = faces(side, stage)
            if not cards:
                continue
            end = stage if side == "after" else stage - 1
            if start <= end:
                order.append(("stages", start, end))
                start = end + 1
            if order and order[-1][0] == "cards":
                order[-1] = ("cards", order[-1][1] + cards)
            else:
                order.append(("cards", cards))
    if start <= last:
        order.append(("stages", start, last))
    return order


# ---- Card numbers ------------------------------------------------------

@lru_cache(maxsize=1024)
def looked_for(works_out):
    """(the parts that must be there, the pattern that decides)."""
    parts = works_out.replace("−", "-").split(" … ")
    return parts, re.compile(
        r"(?<![\w.(])(?<![+\-−×÷] )" + ".*".join(map(re.escape, parts))
        + r"(?![\w(])(?!\.\d)(?! [+\-×÷])")


def lines_of(question):
    """Each line of a question by itself, and all of them together."""
    prompt = [str(line) for line in question.get("prompt", ())]
    lines = [str(question.get("expression", "")), " ".join(prompt)] + prompt
    return [line.replace("−", "-") for line in lines]


def asks(question, works_out, lines=None):
    """Whether a question contains what a card works out, as a whole. Part of
    a longer sum or number does not count. "…" stands for any words."""
    parts, pattern = looked_for(works_out)
    return any(all(part in line for part in parts) and pattern.search(line)
               for line in (lines_of(question) if lines is None else lines))


def marked(question, mark, given=None):
    """Whether a question gives everything in a mark, and uses its method."""
    return ((not mark.forms or question.get("form") in mark.forms)
            and set(mark.facts) <= (givens(question) if given is None
                                    else given))


def repeats(question, card, given=None, lines=None):
    given = givens(question) if given is None and card.marks else given
    lines = lines_of(question) if lines is None else lines
    return (any(asks(question, words, lines) for words in card.shows)
            or any(marked(question, mark, given) for mark in card.marks))


class Seen(NamedTuple):
    """What a count of a ladder's sets found out about one card."""
    first: list              # [(stage, question number)] in Set A
    others: int              # how many other sets ask it
    backwards: int           # sets with the kind named in card.backwards
    answered: int            # sets with a kind named in card.answered
    latest: int              # the last stage that one of those was in
    reused: dict             # {fact: (places in Set A, how many sets)} where a
    #                          different question gives a number the card uses


def reads_givens(cards, near):
    """Whether a question of this form needs its givens read for these cards.

    Reading them is slow. They only decide anything for a mark that names the
    question's form, or names none, and for the numbers a card lists as near."""
    marks = [mark for card in cards for mark in card.marks]
    every = (any(not mark.forms for mark in marks)
             or near and any(card.near for card in cards))
    forms = {form for mark in marks for form in mark.forms}
    return lambda form: every or form in forms


def survey(module, cards, sets, near=True):
    """{card key: Seen}. One walk through the sets, however many cards.

    With near=False nothing is reused, which is quicker. The rest is the same."""
    needed = reads_givens(cards, near)
    wanted = None if near else {
        fact[0] for card in cards for mark in card.marks for fact in mark.facts}
    first = {card.key: [] for card in cards}
    others, turned, answered = ({card.key: set() for card in cards}
                                for _ in range(3))
    latest = dict.fromkeys(first, 0)
    reused_ = {card.key: {} for card in cards}
    for seed, question, place in every_question(module, sets):
        form = question.get("form")
        given = givens(question, wanted) if needed(form) else set()
        lines = lines_of(question)
        for card in cards:
            key = card.key
            if not repeats(question, card, given, lines):
                for fact in given & set(card.near) if near else ():
                    places, seeds = reused_[key].setdefault(fact, ([], set()))
                    seeds.add(seed)
                    if seed == 0:
                        places.append(place)
                continue
            if card.answered and form in card.answered[0]:
                answered[key].add(seed)
                latest[key] = max(latest[key], place[0])
            elif seed == 0:
                first[key].append(place)
            elif form in card.backwards[:1]:
                turned[key].add(seed)
            else:
                others[key].add(seed)
    return {key: Seen(
        first[key], len(others[key]), len(turned[key]), len(answered[key]),
        latest[key], {fact: (places, len(seeds)) for fact, (places, seeds)
                      in sorted(reused_[key].items(), key=str)})
            for key in first}


def last_answered(plan, card):
    """The last stage that is over when this card comes."""
    place = next(place for place in plan.places if place.card == card.key)
    return place.stage - (place.side == "before")


def clashes(module, card, sets):
    """([(stage, question number) in Set A], how many other sets ask it).

    A kind named in card.backwards is left out of the second number, and
    never out of the first. backwards() counts it."""
    seen = survey(module, [card], sets)[card.key]
    return seen.first, seen.others


def backwards(module, card, sets):
    """How many other sets hold the kind named in card.backwards."""
    return survey(module, [card], sets)[card.key].backwards


def reused(module, card, sets):
    """{fact: (places in Set A, how many sets)} where a different question
    gives a number that a card uses. Allowed, and worth knowing."""
    return survey(module, [card], sets)[card.key].reused


def every_question(module, sets):
    """(seed, question, (stage, question number)) for every one in the sets.

    A stage can share one diagram among questions that have none of their own.
    Those get it as stage_figure, in a copy: the question is never changed."""
    for seed in range(sets):
        try:
            groups = list(module.sections(seed))
        except ValueError:
            continue                     # this ladder has no such set
        number = 0
        for stage, (_, rows) in enumerate(groups, 1):
            shared = next((row["figure"] for row in rows
                           if (row.get("figure") or {}).get("shared")), None)
            for question in rows:
                number += 1
                if shared and not question.get("figure"):
                    question = dict(question, stage_figure=shared)
                yield seed, question, (stage, number)

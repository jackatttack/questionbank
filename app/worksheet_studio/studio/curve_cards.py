"""Quadratic graph cards: plot it, read it, sketch it, find its turning point.

Role: present · Part of: worksheet_studio/teaching_cards

smooth_plot and read_across are Foundation. A guide is dashed and rust, so that
it is never taken for part of the graph.
"""
from questionbank import quadratic_cards as numbers

from .card_ink import GOLD, INK, PAPER
from .card_kit import (
    CHALK, FOREST, MINT, PEACH, RULE, RUST, Moves, moving, result, staying)
from .curve_kit import Window, minus, steps_apart


def smooth_plot(canvas):
    """The table and the graph share one scale across, so a value sits straight
    above its point."""
    c = Moves(canvas)
    a, b, constant = numbers.PLOTTED
    w = Window(canvas, 126, 232, (-3, 3), (-11, 1), (62, 25.5), every=(1, 2))
    outputs = {x: a*x*x + b*x + constant for x in range(-3, 4)}
    for x, y in outputs.items():
        lit = abs(x) == 2
        canvas.box(w.x(x) - 28, 128, 56, 76, PEACH if lit else MINT)
        canvas.text(w.x(x), 147, minus(x), 19, INK, 46)
        canvas.text(w.x(x), 183, minus(y), 21, RUST if lit else FOREST, 50, True)
    canvas.text(76, 147, "x", 21, INK, 30, True)
    canvas.text(76, 183, "y", 21, INK, 30, True)
    w.curve(numbers.PLOTTED, FOREST, 3.8)
    for x in (-2, 2):
        w.drop(x, 1, to=outputs[x] + .35)
    for x, y in outputs.items():
        w.dot(x, y, colour=RUST if abs(x) == 2 else FOREST)
    w.name_axes()
    c.label(300, 586, "One smooth curve. No straight pieces.", 20, 480)
    c.label(300, 616, "− 2 and 2 give the same y", 17, 420)
    result(canvas, "Lowest point (0, − 10)", "x = − 2:   ( − 2 )² − 10 = 4 − 10 = − 6",
           "Square first, then take away 10.")


GRAPH = dict(xs=(-1, 9), ys=(-7, 11), unit=(44, 19))


def read_across_front(canvas):
    w = Window(canvas, 84, 212, ink=PAPER, rule="3f6d62", **GRAPH)
    w.curve(numbers.LEVEL[0], GOLD, 4)
    w.name_axes()


def read_across(canvas):
    rule, level = numbers.LEVEL
    w = Window(canvas, 84, 144, **GRAPH)
    canvas.box(w.x(0), w.y(level) - 4, w.x(9) - w.x(0), 8, PEACH)
    w.curve(rule, FOREST, 3.8)
    canvas.line(w.x(0), w.y(level), w.x(9), w.y(level), RUST, 2.4)
    for x in (1, 7):
        w.drop(x, level)
        w.dot(x, level)
        canvas.box(w.x(x) - 13, w.y(0) + 6, 26, 26, PEACH)
        canvas.text(w.x(x), w.y(0) + 19, str(x), 19, RUST, 30, True)
    canvas.text(w.x(9) + 27, w.y(level) - 17, "y = 3", 17, RUST, 60, True)
    w.name_axes()
    c = Moves(canvas)
    c.label(300, 548, "Start at 3 on the y-axis and go across.", 21, 500)
    c.label(300, 582, "It hits the curve twice. Go down from each one.", 21, 500)
    canvas.text(300, 620, "Crossing the x-axis is y = 0. That is another question.",
                16, INK, 500)
    result(canvas, "x = 1   or   x = 7", "1 − 8 + 10 = 3        49 − 56 + 10 = 3",
           "Across to the curve, then down to x.")


def three_anchors(canvas):
    c = Moves(canvas)
    c.row(154, ["y", "=", moving("−"), staying("( x + 4 )"), staying("( x − 3 )")],
          size=30, gap=.24)
    w = Window(canvas, 88, 216, (-6, 6), (-5, 14), (35, 13.5), every=None,
               grid=None)
    w.curve(numbers.DOWNWARD, FOREST, 4)
    w.name_axes()
    w.dot(-4, 0, "− 4", (-27, -17), FOREST, 21)
    w.dot(3, 0, "3", (20, -17), FOREST, 21)
    w.dot(0, 12, "12", (25, -14), CHALK, 21)
    canvas.text(w.x(-4.7) - 34, w.y(-3), "arms", 16, RUST, 80)
    canvas.text(w.x(-4.7) - 34, w.y(-3) + 20, "down", 16, RUST, 80)
    canvas.line(52, 500, 548, 500, RULE, 2)
    for x, line, words, ink in (
            (118, "y = 0", ("x = − 4 or 3",), FOREST),
            (300, "x = 0", ("− 4 × ( − 3 ) = 12",), CHALK),
            (480, "− in front", ("opens downwards",), RUST)):
        canvas.text(x, 536, line, 23, ink, 170, True)
        for i, word in enumerate(words):
            canvas.text(x, 576 + 26 * i, word, 18, ink, 150)
    canvas.line(210, 518, 210, 600, RULE, 2)
    canvas.line(390, 518, 390, 600, RULE, 2)
    result(canvas, "( − 4, 0 )   ( 3, 0 )   ( 0, 12 )",
           "At x = 0 the curve is above the axis, between its roots.",
           "Three points and a direction are enough for a sketch.")


def halfway_roots(canvas):
    c = Moves(canvas)
    c.row(150, ["y", "=", staying("( x + 7 )"), staying("( x + 3 )")], size=30,
          gap=.24)
    w = Window(canvas, 96, 212, (-9, -1), (-6, 6), (54, 21), every=None)
    w.curve(numbers.SHARED, FOREST, 4)
    canvas.text(w.right + 14, w.y(0), "x", 15, INK)
    w.drop(-5, -4)
    steps_apart(canvas, w.x(-7) + 4, w.x(-5) - 4, w.y(0) - 17)
    steps_apart(canvas, w.x(-5) + 4, w.x(-3) - 4, w.y(0) - 17)
    for x in (-6, -4):
        canvas.text(w.x(x), w.y(0) - 34, "2", 19, RUST, 40, True)
    w.dot(-7, 0, "− 7", (-22, 18), FOREST, 20)
    w.dot(-3, 0, "− 3", (24, 18), FOREST, 20)
    w.dot(-5, -4, "( − 5, − 4 )", (0, 22), RUST, 18)
    canvas.text(300, 504, "Halfway between − 7 and − 3 is − 5.", 22, CHALK, 500)
    canvas.text(300, 546, "Put x = − 5 in:", 19, INK, 300)
    c.row(596, ["y", "=", "( − 5 + 7 )( − 5 + 3 )", "=", "2 × ( − 2 )", "=",
                moving("− 4")], size=22, gap=.35)
    result(canvas, "Turning point ( − 5, − 4 )",
           "Each root is 2 steps from the middle.", "Roots − 7 and − 3")


FRONTS = {
    "smooth_plot": (("y", "=", "x²", "− 10"),),
    "three_anchors": (("y", "=", "− ( x + 4 )( x − 3 )"),),
    "halfway_roots": (("y", "=", "( x + 7 )( x + 3 )"),),
}
GIVEN = {"read_across": read_across_front}
BACKS = {
    "smooth_plot": ("Straight down from the table", smooth_plot),
    "read_across": ("Across, then down", read_across),
    "three_anchors": ("Three points and a direction", three_anchors),
    "halfway_roots": ("Halfway between the roots", halfway_roots),
}

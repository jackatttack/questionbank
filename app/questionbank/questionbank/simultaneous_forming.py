"""Linear simultaneous equations, stages 27-31 (blocks F and G).

Role: generate · Part of: questionbank/simultaneous · Pure

Organising equations that arrive in the wrong order, finding two equations
in a situation, and the Foundation review. The student always sees the
original arrangement. Contexts are built back from sensible answers.
"""

from . import simultaneous_model as model
from .simultaneous_model import Equation, expression, number
from .simultaneous_opening import collections
from .simultaneous_work import (
    chosen, matched, maths, need, note, question, rows, scaled_both,
    scaled_once, solve_pair, values, words, working)


# ---- Contexts (editable) ---------------------------------------------

# Two things to buy, with the letters for their prices.
SHOPPING = (
    ("exercise book", "pen", "b", "p"),
    ("sandwich", "drink", "s", "d"),
    ("muffin", "tea", "m", "t"),
    ("mug", "plate", "m", "p"),
)
PLACES = ("A cinema", "A museum", "A theatre", "A zoo")
FRUIT = (("apples", "pears", "a", "p"), ("bananas", "grapes", "b", "g"),
         ("carrots", "mushrooms", "c", "m"))
COUNTS = "zero one two three four five six seven eight nine".split()
RECTANGLE = {"kind": "rectangle_area", "labels": {}}


def several(count, name):
    word = COUNTS[count]
    ending = "" if count == 1 else "es" if name.endswith("ch") else "s"
    return "%s %s%s" % (word, name, ending)


# ---- Block F: organising the equations -------------------------------

def reordered(e):
    """3y + 2x = 18"""
    return "%s = %d" % (expression((e.b, "y"), (e.a, "x")), e.c)


def backwards(e):
    """17 = 5x - 2y"""
    return "%d = %s" % (e.c, expression((e.a, "x"), (e.b, "y")))


def moved(e):
    """2x = 17 - 3y"""
    return "%s = %s" % (model.term(e.a, "x"), expression((e.c, ""), (-e.b, "y")))


def subject(e):
    """y = 3x - 8, from 3x - y = 8"""
    return "y = %s" % expression((e.a, "x"), (-e.c, ""))


def s27_columns(rng):
    a = chosen(rng, Equation(2, 3, 18), lambda r: _single(r, 1))
    b = chosen(rng, Equation(5, -2, 17), lambda r: _single(r, -1))
    c = chosen(rng, Equation(3, 2, 14), lambda r: _single(r, 1))
    d = chosen(rng, Equation(4, -1, 7),
               lambda r: Equation(r.randint(2, 7), -1, r.choice((-1, 1)) * r.randint(1, 9)))
    turned = d.scaled(-1)
    return [
        question("organise", [reordered(a)], a.text()),
        question("organise", [backwards(b)], b.text(),
                 [words("Turning the equation round does not change any signs.")]),
        question("organise", [moved(c)], c.text(),
                 [words("Add %s to both sides." % model.term(c.b, "y"))]),
        question("organise", [subject(d)], d.text(),
                 [words("%s is also correct." % turned.text())]),
    ]


def _single(r, sign):
    a, b = r.randint(2, 7), r.randint(2, 7)
    x, y = r.randint(1, 6), r.randint(1, 6)
    need(a != b and a * x + sign * b * y > 1)
    return Equation.through(a, sign * b, x, y)


def organised(code, first, second, unknown, shown, extra=(), **options):
    """Solve a pair after putting it into columns."""
    ready = [words("Put the equations into columns:"), maths(first.text()),
             maths(second.text())]
    item = solve_pair(code, first, second, unknown, prompt=list(shown), before=ready,
                      **options)
    item["teaching_steps"] += list(extra)
    return item


def s28_solve(rng):
    a = chosen(rng, (Equation(3, 1, 14), Equation(2, 1, 10)),
               matched(sizes=(1, 1), kept=(2, 7), gap=lambda n: n == 1))
    b = chosen(rng, (Equation(3, 2, 19), Equation(2, 2, 14)), matched(gap=lambda n: n > 0))
    c = chosen(rng, (Equation(2, 3, 17), Equation(5, 3, 29)),
               matched(gap=lambda n: n < -1))
    d = chosen(rng, (Equation(3, -1, 8), Equation(2, 1, 12)),
               matched(signs=(-1, 1), sizes=(1, 1), kept=(2, 6)))
    return [
        organised("organise_solve", *a, "y", (reordered(a[0]), a[1].text()), into=1),
        organised("organise_solve", *b, "y", (backwards(b[0]), b[1].text()), into=1),
        organised("organise_solve", *c, "y", (moved(c[0]), c[1].text())),
        organised("organise_solve", *d, "y", (subject(d[0]), d[1].text()), into=1,
                  extra=[words("Substituting for y also works.")]),
    ]


# ---- Block G: where is the other equation? ---------------------------

def _two_prices(r):
    x, y = r.randint(2, 6), r.randint(1, 5)
    a, b, c, d = (r.randint(1, 3) for _ in range(4))
    need(x != y and a * d != b * c and (a, b) != (1, 1) != (c, d))
    return Equation.through(a, b, x, y), Equation.through(c, d, x, y)


def _tickets(r):
    adults, children = r.randint(3, 15), r.randint(3, 15)
    dear, cheap = r.randint(6, 12), r.randint(3, 8)
    need(dear > cheap and adults != children)
    return adults, children, dear, cheap


def _sides(r):
    width, gap = r.randint(3, 12), r.randint(2, 9)
    return width + gap, width


def _two_numbers(r):
    small, gap = r.randint(6, 25), r.randint(3, 15)
    return small + gap, small


def s29_model(rng):
    shop = chosen(rng, (Equation(2, 1, 7), Equation(1, 3, 6)), _two_prices)
    adults, children, dear, cheap = chosen(rng, (6, 6, 8, 5), _tickets)
    big, small = chosen(rng, (19, 12), _two_numbers)
    length, width = chosen(rng, (12, 7), _sides)
    people, takings = adults + children, dear * adults + cheap * children

    def items(e):
        text = "%s and %s cost £%d" % (several(e.a, "notebook"), several(e.b, "pencil"), e.c)
        return text[0].upper() + text[1:]

    return [
        question("model", ["A notebook costs x pounds. A pencil costs y pounds.",
                           "%s. %s." % (items(shop[0]), items(shop[1]))],
                 "%s and %s" % (shop[0].text(), shop[1].text()), (),
                 collections("shop", *[("x" * e.a + "y" * e.b, "£%d" % e.c)
                                       for e in shop])),
        question("model", ["Adult tickets cost £%d and child tickets cost £%d. A group buys "
                           "%d tickets and pays £%d." % (dear, cheap, people, takings),
                           "Let a be the number of adult tickets and c the number of child "
                           "tickets."],
                 "a + c = %d and %da + %dc = %d" % (people, dear, cheap, takings),
                 [words("One equation counts tickets. The other counts money.")]),
        question("model", ["Two numbers have a total of %d. The larger number is %d more "
                           "than the smaller." % (big + small, big - small),
                           "Let x be the larger number and y the smaller."],
                 "x + y = %d and x - y = %d" % (big + small, big - small),
                 [words("x = y + %d is also correct." % (big - small))]),
        question("model", ["A rectangle has a perimeter of %d cm. Its length is %d cm more "
                           "than its width." % (2 * (length + width), length - width),
                           "Choose letters for the length and the width."],
                 "Let l be the length and w the width, in cm. 2l + 2w = %d and l - w = %d"
                 % (2 * (length + width), length - width),
                 [words("l + w = %d is also correct." % (length + width))],
                 dict(RECTANGLE)),
    ]


def _purchase(r):
    x, y, a, b, c = (r.randint(2, 7), r.randint(1, 6), r.randint(2, 5), r.randint(1, 4),
                     r.randint(1, 3))
    need(a > c and x != y and b != a and b != c)
    return Equation.through(a, b, x, y), Equation.through(c, b, x, y), r.choice(SHOPPING)


def _box_office(r):
    adults, children, dear, cheap = _tickets(r)
    return adults, children, dear, cheap, r.choice(PLACES)


def s30_form(rng, link):
    first, second, (thing, item, p, q) = chosen(
        rng, (Equation(3, 2, 13), Equation(1, 2, 7), SHOPPING[0]), _purchase)
    adults, children, dear, cheap, place = chosen(
        rng, (12, 8, 9, 6, PLACES[0]), _box_office)
    length, width = chosen(rng, (16, 9), _sides)
    fruit = link["fruit"]
    kind = chosen(rng, FRUIT[0], lambda r: r.choice(FRUIT))
    target = chosen(rng, (4, 1), lambda r: _new_target(r, fruit))

    def buys(e):
        text = "%s and %s cost £%d" % (several(e.a, thing), several(e.b, item), e.c)
        return text[0].upper() + text[1:]

    x, y = (int(n) for n in model.solve(first, second))
    counts = Equation(1, 1, adults + children)
    money = Equation(dear, cheap, dear * adults + cheap * children)
    half, gap = length + width, length - width
    a, b = (int(n) for n in model.solve(*fruit[:2]))
    cost = target[0] * a + target[1] * b

    def weighs(e):
        return "%d kg of %s and %d kg of %s cost £%d." % (e.a, kind[0], e.b, kind[1], e.c)

    sides = solve_pair("model_target", Equation(1, 1, half), Equation(1, -1, gap), "y",
                       names=("l", "w"),
                       before=[words("Half the perimeter is one length and one width:"),
                               maths("l + w = %d" % half), maths("l - w = %d" % gap)],
                       prompt=["A rectangle has a perimeter of %d cm. Its length is %d cm "
                               "more than its width." % (2 * half, gap), "Find its area."],
                       result="%d cm²" % (length * width), figure=dict(RECTANGLE))
    area = "%d × %d = %d" % (length, width, length * width)
    sides["teaching_steps"].append(maths(area))
    sides["explanation_figure"]["lines"] += [{"note": "Area: " + area}]

    weights = solve_pair("model_target", *fruit[:2], "x", scale=fruit[2],
                         names=kind[2:],
                         prompt=["%s %s" % (weighs(fruit[0]), weighs(fruit[1])),
                                 "Find the cost of %d kg of %s and %d kg of %s."
                                 % (target[0], kind[0], target[1], kind[1])],
                         result="£%d" % cost)
    total = "%d × %d + %d × %d = %d" % (target[0], a, target[1], b, cost)
    weights["teaching_steps"].append(maths(total))
    weights["explanation_figure"]["lines"] += [{"note": "Cost: " + total}]
    return [
        solve_pair("model_solve", first, second, "y", into=1, names=(p, q),
                   prompt=["%s. %s." % (buys(first), buys(second)),
                           "Find the price of each item."],
                   result="%s £%d, %s £%d" % (thing.capitalize(), x, item, y)),
        solve_pair("model_solve", counts, money, "y", scale=(cheap, 1), swap=True,
                   names=("a", "c"),
                   prompt=["%s sells %d tickets. Adult tickets cost £%d and child tickets "
                           "cost £%d. The tickets cost £%d altogether."
                           % (place, adults + children, dear, cheap, money.c),
                           "How many adult tickets and how many child tickets were sold?"],
                   result="%d adult tickets and %d child tickets" % (adults, children)),
        sides, weights,
    ]


def _new_target(r, pair):
    """Not on the bill already, and not an easy multiple of it."""
    target = r.randint(1, 5), r.randint(1, 5)
    need(all(target[0] * e.b != target[1] * e.a for e in pair[:2]))
    return target


def s31_review(rng):
    a = chosen(rng, (Equation(4, 3, 26), Equation(4, -2, 16)),
               matched("x", kept_signs=(1, -1), xs=(3, 7)))
    b = chosen(rng, (Equation(3, 2, 8), Equation(2, -1, 3), (1, 2)),
               scaled_once("y", 1, signs=(1, -1), test=lambda p, q, x, y: q.b == -1))
    c = chosen(rng, (Equation(3, 2, 2), Equation(5, -3, -22), (3, 2)),
               scaled_both("y", signs=(1, -1), xs=(-5, -1), ys=(2, 6), totals=(1, -1)))
    small, large, few, many = chosen(rng, (7, 8, 4, 7), _boxes)
    boxes = Equation(1, 1, small + large)
    inside = Equation(few, many, few * small + many * large)
    return [
        solve_pair("solve", *a, "x"),
        organised("organise_solve", *b[:2], "y", (b[0].text(), subject(b[1])),
                  scale=b[2], extra=[words("Substituting for y also works.")]),
        solve_pair("solve_two", *c[:2], "y", scale=c[2]),
        solve_pair("model_solve", boxes, inside, "x", scale=(few, 1), swap=True,
                   names=("s", "l"),
                   prompt=["A small box holds %d chocolates. A large box holds %d "
                           "chocolates." % (few, many),
                           "There are %d boxes and %d chocolates altogether. How many boxes "
                           "of each size are there?" % (boxes.c, inside.c)],
                   result="%d small boxes and %d large boxes" % (small, large)),
    ]


def _boxes(r):
    small, large = r.randint(3, 12), r.randint(3, 12)
    few = r.randint(3, 6)
    many = few + r.randint(2, 5)
    need(small != large)
    return small, large, few, many


BUILDERS = s27_columns, s28_solve, s29_model, s30_form, s31_review
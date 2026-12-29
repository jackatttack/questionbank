"""Teaching cards in a theme: the frame, and the backs drawn for it.

Role: present · Part of: worksheet_studio/theme

    render(card, colours, topic)     a ThemedCanvas for each page of a card
    pictures(key, colours, topic)    the same pages as SVG, kept for next time

The words, the numbers and the pictures are those of the ordinary card. A back
in REDRAWN has a layout of its own, made with the same kits: a board for the
working, one sentence under it, and the answer in the band. Every other back is
carried over: its own drawing, placed on the board, in the theme's colours.
"""
from fractions import Fraction
from functools import lru_cache
import re

from goodink import my_hand
from questionbank import geometry_circle, statistics_stories, teaching_cards

from . import race_day_cards, sports_day_cards, teaching_output, trig_cards, vector_kit
from .card_kit import Moves, givens
from .chance_kit import product, tree
from .circle_kit import Circle
from .geometry_cards import CENTRE_ANGLE, RIM_ANGLE
from .probability_cards import GAMES, games_tree
from .theme import PAPER
from .themed_canvas import ThemedCanvas

# ---- Settings (editable) -----------------------------------------------

BAND = 649                           # where the picture ends
KIND = "Teaching card"
TITLED = 87, 27                      # where every title is, and its size
# The question on a front, on its strip of paper.
ASKED, ASKED_SMALL = 40, 33          # its size, and when to share it out again
ASKED_ROOM, ASKED_TALL = 520, 118    # the room for it, across and down
ASKED_LINE = 1.4                     # from one line to the next
ASKED_VECTOR = 30
SPACE = .3                           # a gap between words

VECTORS = (vector_kit.A, vector_kit.B, "\u20d7")

# A question about a red counter keeps its red.
NAMED = re.compile(r"\b(red|blue|green|orange)\b", re.I)
ALL_THREE = ("red", "green", "blue")
KEEPS = {"one_counter": ALL_THREE, "two_draws": ALL_THREE,      # shown, not said
         "fair_spinner": ALL_THREE, "mix_paint": ("blue",)}
# What an older back calls red is orange here.
REWORDED = {"shared_side": (("The red sides", "The orange sides"),),
            "two_tracks": (("the red one", "the orange one"),)}


# ---- The frame ---------------------------------------------------------

def tab_width(words, header):
    """Wide enough for the words, in print and in ink."""
    return 30 + len(words) * header.letter * .56


def label(area, topic):
    return "%s   /   %s" % (area.upper(), topic)


def frame(c, topic, title, at, size):
    """The strip and tab, what this page is, and its title on its own line."""
    header = c.colours.theme.header
    words = label(c.colours.area, topic)
    wide = tab_width(words, header)
    middle = header.top + header.high / 2
    c.text(header.left + wide / 2, middle, words, header.letter + 1,
           c.on("ink", header.left + 9, middle), wide - 26, True)
    c.text(490, middle, KIND, 13, c.on("area", 490, middle), 150, True)
    c.text(300, at, title, size, c.on("area", 300, at), 536, True)


def divide(c, y):
    """The quiet line between a picture and what is said about it."""
    c.line(40, y, 560, y, c.on("faint", 300, y), 1.5)


def front(c, card, artist, topic):
    """What is given is the card's own drawing. Only the frame is shared."""
    frame(c, topic, card.title, *TITLED)
    if card.key in WHOLE:
        WHOLE[card.key](c, False)
    elif card.key in HELD:
        HELD[card.key](c)
    elif hasattr(artist, "card_given"):
        artist.card_given(c, card)
    else:
        givens(c, artist.FRONTS[card.key])
    ask(c, card.question.splitlines())


def splits(words, count):
    """Every way to share words between this many lines, never leaving a
    number without its unit or cutting a pair of coordinates."""
    if count == 1:
        yield [" ".join(words)]
        return
    for i in range(1, len(words) - count + 2):
        left, nxt = " ".join(words[:i]), words[i]
        if (left[-1].isdigit() or left.count("(") > left.count(")")
                or len(nxt.strip(".,?")) < 2):
            continue
        for rest in splits(words[i:], count - 1):
            yield [left] + rest


def asked_size(widths, largest):
    """The size at which lines this wide, at the largest size, all fit."""
    return min(largest, largest * (ASKED_ROOM - 10) / max(widths),
               ASKED_TALL / len(widths))


def set_out(c, lines, largest):
    """(lines, size). A question keeps its own lines unless they would be
    small. Then its words are shared out again, and a line that ends with a
    sentence is worth a little."""
    size = asked_size([c.measure(line, largest) for line in lines], largest)
    if size >= ASKED_SMALL:
        return lines, size
    words = " ".join(lines).split()
    wide = {word: c.measure(word, largest) for word in words}
    best, most = (lines, size), size
    for count in range(2, 5):
        for found in splits(words, count):
            now = asked_size([sum(wide[word] + largest * SPACE
                                  for word in line.split()) for line in found],
                             largest)
            ends = [line[-1] in ".?" for line in found[:-1]]
            across = [c.measure(line, largest) for line in found[:-1]]
            stubs = sum(not end and width < max(across) * .5
                        for end, width in zip(ends, across))
            worth = now + sum(ends) * 1.5 - stubs * 3
            if worth > most + .5:
                best, most = (found, now), worth
    return best


def ask(c, lines):
    """What to do, on a strip of paper along the foot, so that it is the first
    thing read after the picture."""
    wide, high = c.size
    c.lay(0, BAND, wide, high - BAND, PAPER)
    middle = (BAND + high) / 2
    ink = c.on("ink", 300, middle)
    # Bold a and b are vectors, which the pen writes underlined.
    vectors = any(letter in line for letter in VECTORS for line in lines)
    lines, size = (lines, ASKED_VECTOR) if vectors else set_out(c, lines, ASKED)
    for i, words in enumerate(lines):
        y = middle + (i - (len(lines) - 1) / 2) * size * ASKED_LINE
        if vectors:
            vector_kit.phrase(c, 300, y, words, size, ink, (ink, ink), True,
                              ASKED_ROOM)
        else:
            c.text(300, y, words, size, ink, ASKED_ROOM, True)


def below(c, words, y=618):
    """The one sentence under the board."""
    c.text(300, y, words, 20, c.on("area", 300, y), 530, True)


def answer(c, parts, y=728):
    """(words or a Fraction, role, x, size) for each part of the answer."""
    for value, role, x, size in parts:
        colour = c.on(role, x, y)
        if isinstance(value, tuple):
            c.fraction(x, y, *value, size, colour, size * 2.1)
        else:
            c.text(x, y, value, size, colour, 536, True)


def check(c, words, y=796):
    c.text(300, y, words, 19, c.on("ink", 300, y), 536, True)


# ---- Equations ---------------------------------------------------------

class Coloured(Moves):
    """Moves, for parts written as (words, role) with no tile behind them."""

    def tint(self, role, x, y):
        return self.canvas.on(role, x, y)

    def room(self, part, size):
        return super().room(part[0] if type(part) is tuple else part, size)

    def put(self, x, y, part, size, room):
        words, role = part if type(part) is tuple else (part, "ink")
        self.ink = self.tint(role, x, y)
        return super().put(x, y, words, size, room)

    def sign_ink(self):
        return self.ink


def two_moves(c):
    """ax + b = c, from the card's own equation. b is orange until it has
    moved, and a is green until it is under the total."""
    a, b, total = map(int, re.fullmatch(
        r"(\d+)x \+ (\d+) = (\d+)",
        teaching_cards.BY_KEY["two_moves"].shows[0]).groups())
    left = total - b
    x = Fraction(left, a)
    m, middle, right = Coloured(c), 328, 398

    def equation(y, before, after):
        """after starts at the same place on every line."""
        spots = m.row(y, before + ["="], 31, eq=middle, gap=.62)
        for i, part in enumerate(after):
            spots.append(m.put(right + 86 * i, y, part, 31, m.room(part, 31)))
        return spots
    one = equation(222, ["%dx" % a, ("+ %d" % b, "orange")], ["%d" % total])
    two = equation(342, ["%dx" % a],
                   ["%d" % total, ("− %d" % b, "orange")])
    orange, green = (c.on(role, 300, 300) for role in ("orange", "green"))
    (x1, y1), (x2, y2) = one[1].below, two[3].above
    m.bend((x1, y1), (x1 + 54, y2), (x2 - 4, y2 - 2), orange)
    m.label(137, 289, "Change the sign", 17, 190, orange)
    c.line(58, 390, 542, 390, c.on("quiet", 300, 390), 1)

    three = m.row(438, [("%d" % a, "green"), "x", "="], 31, eq=middle - 6, gap=.14)
    m.put(right, 438, "%d" % left, 31, 60)
    m.row(516, ["x", "="], 31, eq=middle, gap=.62)
    c.text(right, 494, "%d" % left, 25, c.on("ink", right, 494), bold=True)
    c.line(right - 31, 516, right + 31, 516, c.on("ink", right, 516), 3)
    c.text(right, 542, "%d" % a, 25, green, bold=True)
    start, stop = three[0], right - 27
    m.bend(start.below, (start.x - 74, 590), (stop, 544), green)
    m.label(112, 514, "Move below", 17, 140, green)
    below(c, "Move the %d across as a division." % a)
    answer(c, [("x = %s" % x, "sky", 300, 42)])
    check(c, "Check:   %d × %s + %d = %d" % (a, x, b, total))


# ---- Circles -----------------------------------------------------------

def centre(c, solved=True):
    """The approved reveal. Both sides are this one drawing: turning the card
    adds the colours, the arc that both angles stand on, and the size found."""
    a, b = 270 - RIM_ANGLE, 270 + RIM_ANGLE
    ink = c.on("ink", 300, 392)
    orange, green, sky = (c.on(role, 300, 392) if solved else ink
                          for role in ("orange", "green", "sky"))
    s = Circle(c, False, {"A": a, "B": b, "C": 90}, 186, (300, 392))
    heavy = 5 if solved else 2.6
    if solved:
        s.rim("A", "B", sky, 5)
    s.path("ACB", ink, 2.6)
    s.add("O", 0, 0)
    s.path("AOB", ink, 2.6)
    s.angle("ACB", RIM_ANGLE, "%d°" % RIM_ANGLE if solved else "?", green, 64,
            32, 27, pen=heavy)
    s.angle("AOB", CENTRE_ANGLE, "%d°" % CENTRE_ANGLE, orange, 50, 31, 27,
            pen=heavy)
    c.circle(*s.at, 4, ink, ink)
    s.say((s.at[0], s.at[1] - 21), "O", 18, ink)
    if not solved:
        return
    start, sweep = geometry_circle.intercepted(a, 90, b)
    if sweep != CENTRE_ANGLE:
        raise ValueError("The arc must be the one that both angles stand on")
    below(c, "Both angles stand on the blue arc.", 613)
    answer(c, [("%d°" % CENTRE_ANGLE, "orange", 178, 42),
               ("÷ 2 =", "ink", 306, 34), ("%d°" % RIM_ANGLE, "green", 438, 42)],
           714)
    check(c, "The angle at C is half the angle at O.", 784)


# ---- Trees -------------------------------------------------------------

ROUTES = (("WL", "green"), ("LW", "orange"))


def exactly_one(c):
    """Each way of winning once has a colour, along its branches, in its
    product and in the sum."""
    figure = games_tree([route for route, _ in ROUTES])
    tones = {route: c.on(role, 300, 370) for route, role in ROUTES}
    c.text(156, 194, "W = win      L = lose", 16, c.on("ink", 156, 194), 200,
           True)
    place = tree(c, figure, 62, 384, 330, 290, products=False, tones=tones)
    for route in (name for name in place if len(name) == 2):
        x, y = place[route]
        c.text(x + 88, y, route, 21, tones.get(route, c.on("faint", x, y)),
               bold=route in tones)
    whole, sums = 1, []
    for (route, role), x in zip(ROUTES, (160, 440)):
        chances, total = product(figure, route)
        size, y = 15, 620
        c.text(x - 92, y, route, 18, c.on(role, x, y), bold=True)
        for far, chance in zip((-34, 26), chances):
            c.fraction(x + far, y, chance.numerator, chance.denominator, size,
                       c.on(role, x, y), 26)
        c.text(x - 4, y, "×", 17, c.on(role, x, y), bold=True)
        whole = chances[0].denominator * chances[1].denominator
        sums.append(((total * whole).numerator, role))
    last = sum(top for top, _ in sums)
    if Fraction(last, whole) != sum(1 * product(figure, r)[1] for r, _ in ROUTES):
        raise ValueError("The sum in the band is wrong")
    answer(c, [((sums[0][0], whole), sums[0][1], 151, 23), ("+", "ink", 224, 24),
               ((sums[1][0], whole), sums[1][1], 297, 23), ("=", "ink", 372, 24),
               ((last, whole), "sky", 449, 23)], 724)
    check(c, "Multiply along each path. Add the two paths.", 806)


REDRAWN = {"two_moves": two_moves, "centre": centre, "exactly_one": exactly_one,
           "equal_area": lambda c: three_groups(c)}
# One drawing for both sides, called with solved=False for the front. Its front's
# title stays when it is turned.
WHOLE = {"centre": centre}


def three_groups(c, solved=True):
    """Tiles that are equally easy to see. Turning the card colours them."""
    ink = c.on("ink", 300, 400)
    tones = [c.on(role, 300, 400) if solved else ink
             for role in ("green", "orange", "sky")]
    middles = race_day_cards.groups(c, 500, tones)
    if not solved:
        for x, name in zip(middles, "ABC"):
            c.text(x, 545, name, 24, ink, bold=True)
        return
    sizes = statistics_stories.TILES
    for x, (wide, high), tone in zip(middles, sizes, tones):
        c.text(x, 545, "%d × %d" % (wide, high), 20, ink)
        c.text(x, 598, str(wide * high), 25, tone, bold=True)
    race_day_cards.result(
        c, "Frequency = width × density",
        "A shorter bar can hold just as many runners.",
        "Each group has %d runners." % (sizes[0][0] * sizes[0][1]))


# A front whose picture its kit draws elsewhere, drawn where the back has it.
HELD = {
    "equal_area": lambda c: three_groups(c, False),
    "missing_scale": lambda c: race_day_cards.race_histogram(
        c, 190, 510, True, False),
    "part_bar": lambda c: race_day_cards.race_histogram(c, 190, 510, True),
    "both_ways": lambda c: race_day_cards.race_curve(c, 180, 500, True),
    "quarters": lambda c: race_day_cards.race_curve(c, 180, 500, True),
    "how_close": lambda c: sports_day_cards.two_patterns(c, 180, 450, True),
    "which_line": lambda c: sports_day_cards.three_lines(c, 190, 420, True),
    "too_far": lambda c: sports_day_cards.throws(c, 176, 528, True),
    "twin_heights": lambda c: trig_cards.twins(c, 231, 18, 157, True),
}


# Only a detail is the same on both sides, so the front keeps its own place.
STAYS = {"scale_pair", "shared_point", "swap_expression",
         "root_groups", "hidden_root", "root_square", "root_pair",
         "one_factor", "sale_pair", "price_return",
         "fraction_turn", "power_covers", "fair_spinner", "take_out",
         "take_out_x", "square_bracket"}


def names_colours(card):
    if card.key in KEEPS:
        return KEEPS[card.key]
    return tuple(sorted({word.lower() for word in NAMED.findall(
        " ".join((card.title, card.question, *card.shows)))}))


# ---- Whole cards -------------------------------------------------------

def render(card, colours, topic, hand=None):
    """A ThemedCanvas for each page of a card, in reading order."""
    hand = hand or my_hand()
    artist = next(row[2] for row in teaching_output.FAMILIES if card in row[0])
    pages = []
    for face in teaching_cards.faces(card.key):
        c = ThemedCanvas(hand, colours, face == "front", names_colours(card),
                         reworded=REWORDED.get(card.key, ()))
        c.page.teaching_face = (card.key, face)
        pages.append(c)
        if face == "front":
            front(c, card, artist, topic)
            continue
        # Turning a card keeps its title. The working says what was found.
        _, draw = (artist.BACKS if face == "back" else artist.SECOND)[card.key]
        redrawn = REDRAWN.get(card.key) if face == "back" else None
        frame(c, topic, card.title, *TITLED)
        divide(c, BAND)
        if redrawn:
            redrawn(c)
        else:
            draw(c)
    if len(pages) > 1 and card.key not in {*WHOLE, *HELD, *STAYS}:
        steady(*pages[:2])
    return pages


@lru_cache(maxsize=64)
def pictures(key, colours, topic):
    """Everything that changes how a page looks is part of what it is kept
    under, so a second theme never gets the first one's pages."""
    return tuple(c.svg() for c in
                 render(teaching_cards.BY_KEY[key], colours, topic))


# ---- Holding the picture still -----------------------------------------

LARGE = 40                           # a line this long is part of a picture
CLOSE = 3                            # points apart that still count as the same
SHARED = .6                          # how much of a front its back must have
STRETCH = 1.16                       # the most a picture's shape may change
HIGHEST = 106                        # nothing goes over the title


def boxes(c):
    """(left, top, width, height) of each long line in a picture."""
    found = []
    for stroke in c.page.strokes:
        across, down = zip(*stroke.points)
        left, top = min(across), min(down)
        wide, high = max(across) - left, max(down) - top
        if top > 110 and top + high < BAND - 1 and max(wide, high) > LARGE:
            found.append((left, top, wide, high))
    return found


def scales(one, two):
    """How much wider and taller two is than one. A level line says nothing
    about height, so it takes the same for both."""
    wide, high = (b / a if a > LARGE else None for a, b in zip(one[2:], two[2:]))
    return wide or high or 0, high or wide or 0


def match(front, back):
    """(scale across, scale down, right, down) that puts a front's picture where
    its back draws the same one, or None when the back has a different one."""
    given, solved = boxes(front), boxes(back)
    best, most = None, 0
    for one in given:
        for two in solved:
            across, up = scales(one, two)
            # across and up are nothing when neither is long the same way.
            if not (.55 < across < 1.2 and .55 < up < 1.2
                    and 1 / STRETCH < across / up < STRETCH) or any(
                        abs(a * scale - b) > CLOSE for a, b, scale in
                        zip(one[2:], two[2:], (across, up))):
                continue
            right, down = two[0] - one[0] * across, two[1] - one[1] * up
            same = sum(any(all(abs(p - q) < CLOSE for p, q in zip((
                x * across + right, y * up + down, w * across, h * up), other))
                for other in solved) for x, y, w, h in given)
            if same > most:
                best, most = (across, up, right, down), same
    enough = most >= 2 or (most and max(max(box[2:]) for box in given) > 150)
    return best if enough and most >= SHARED * len(given) else None


def steady(front, back):
    """Give a front its picture exactly where its back has it, so that turning
    the card adds to the picture and moves nothing."""
    found = match(front, back)
    if found is None:
        return
    picture, before = boxes(front), (list(front.page.strokes), list(front.flats))
    moved = front.move(*found, 110, BAND - 1)
    # Words that were over the picture go under it if there is no room now.
    lowest = max((y + high) * found[1] + found[3] for _, y, _, high in picture)
    if not front.lower(moved, HIGHEST, lowest + 34, BAND - 14):
        front.page.strokes[:], front.flats = before
        front.settle()

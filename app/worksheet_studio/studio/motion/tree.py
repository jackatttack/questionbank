"""Tree diagrams that can grow, with people who really walk along the branches.

Role: present · Part of: worksheet_studio/motion · Pure

Every result is a word on a tile, and every chance stands beside its branch,
never on top of it. A route is named by its letters, so WL is under W. Routes
that aren't wanted stay dark enough to read. Only the wanted ones change colour.
"""
from math import hypot

from studio.card_ink import FOREST, GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import Bar, Box, Dot, Piece, Stroke

# ---- Settings (editable) ---------------------------------------------
WIDE, HIGH = 58, 28     # One result tile
CHANCE = 18             # Figures of a chance beside its branch
WORD = 19
AWAY = 33               # From a branch to the middle of its chance, square to it
DOT, STEP = 9, 11       # One person, and the space for one person


class Tree:
    """words maps a letter to its result. chances maps each route to a string, as 3/5.

    xs are the places of the start and of each column of results. ys are the
    heights of the last results, from the top. The rest is worked out from them.
    """

    def __init__(self, words, chances, xs, ys, root=8):
        self.words, self.chances, self.root = words, chances, root
        deep = max(map(len, chances))
        ends = [route for route in chances if len(route) == deep]
        high = dict(zip(ends, ys))
        self.place = {}
        for route in ["", *chances]:
            below = [high[e] for e in ends if e.startswith(route)]
            self.place[route] = xs[len(route)], sum(below)/len(below)

    def branch(self, route, lit=False):
        (x, y), (p, q) = self.place[route[:-1]], self.place[route]
        start = x + (self.root if len(route) == 1 else WIDE/2)
        return {"b."+route: Stroke(start, y, p-WIDE/2, q, RUST if lit else FOREST,
                                   5 if lit else 3)}

    def chance(self, route, lit=False):
        """The chance of one branch, on the outside of its fork."""
        (x, y), (p, q) = self.place[route[:-1]], self.place[route]
        left = x + (self.root if len(route) == 1 else WIDE/2)
        right = p-WIDE/2
        far = hypot(right-left, q-y)
        way = AWAY/far*(1 if q > y else -1)
        middle, height = (left+right)/2 - way*(q-y), (y+q)/2 + way*(right-left)
        top, bottom = self.chances[route].split("/")
        ink = RUST if lit else FOREST
        return {"c."+route+"t": Piece(top, middle, height-14, CHANCE, ink),
                "c."+route+"l": Bar(middle, height, 11),
                "c."+route+"b": Piece(bottom, middle, height+14, CHANCE, ink)}

    def tile(self, route, lit=False):
        x, y = self.place[route]
        return {"t."+route: Box(x, y, WIDE, HIGH, PEACH if lit else MINT),
                "t."+route+"_": Piece(self.words[route[-1]], x, y, WORD)}

    def fork(self, *routes, lit=()):
        """Everything that follows these routes: the branches, chances and results."""
        row = {}
        for route in self.chances:
            if route[:-1] in routes:
                wanted = any(end.startswith(route) for end in lit)
                row.update({**self.branch(route, wanted), **self.chance(route, wanted),
                            **self.tile(route, wanted)})
        return row

    def whole(self, lit=()):
        """The finished tree. lit are the complete routes that are wanted."""
        return self.fork(*{route[:-1] for route in self.chances}, lit=lit)


def crowd(names, x, y, across, colour=GREEN):
    """People in rows about a middle, so that they can be counted."""
    rows = -(-len(names)//across)
    return {name: Dot(x+STEP*(i % across-(min(across, len(names))-1)/2),
                      y+STEP*(i//across-(rows-1)/2), colour, DOT, DOT)
            for i, name in enumerate(names)}

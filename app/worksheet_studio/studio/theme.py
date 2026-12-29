"""How a themed lesson looks. Every colour and size it shares is set here.

Role: present · Part of: worksheet_studio/theme · Pure

    CHALK                              the agreed look
    CHALK.having(paper="#ffffff")      the same look with one thing changed
    Colours(theme, "Algebra")          the theme as one area of the Library uses it

Change a value in CHALK and the cards, practice pages, answers, PDF and ink all
follow. Nothing here is read by the ordinary exports, and a theme is never
altered while it is in use: pass a different one.

A drawing asks for a role, such as sky, and gets the shade that suits what is
under it: a light one on the board, a dark one on paper. The older drawings
name a colour instead (card_ink.py), so MEANS says what each of those is for.
That is how one kit draws both looks.
"""
from colorsys import hls_to_rgb, rgb_to_hls
from typing import NamedTuple


PAPER, BOARD, COLOURED = "paper", "board", "coloured"      # what is underneath


# ---- What a theme holds ------------------------------------------------

class Areas(NamedTuple):
    Number: str
    Algebra: str
    Ratio: str
    Geometry: str
    Probability: str
    Statistics: str


class Shades(NamedTuple):
    """Three quantities that can appear together, and the quiet lines."""
    green: str
    orange: str
    sky: str
    ink: str                 # writing and exact lines
    quiet: str               # rules and construction lines
    faint: str               # a part that is not wanted


class Named(NamedTuple):
    """Colours that a question names, such as a red counter."""
    red: str
    green: str
    blue: str


class Header(NamedTuple):
    rule: float              # the coloured strip along the top
    left: float              # the tab, from the left and the top
    top: float
    high: float
    letter: float            # its writing


class Pen(NamedTuple):
    """The chalky drift of a line that measures nothing."""
    on: bool
    drift: float             # the most it wanders, in points
    across: float            # on a page this wide
    shortest: float          # a shorter line stays exact


class Theme(NamedTuple):
    name: str
    areas: Areas
    paper: str
    board: str
    emphasis: str            # an answer
    on_paper: Shades
    on_dark: Shades          # the board, a front and the answer band
    named: Named             # on the board
    tint: float              # how much of a colour a pale panel keeps there
    header: Header
    pen: Pen
    writing_gap: float       # between the lines for writing on
    print_font: str          # headings and questions in a PDF
    pale: Areas              # a panel on paper, such as a question's tile
    cards: str               # what both sides of a card are drawn on
    given: str               # what a front gives, before anything is revealed

    def having(self, **changes):
        """This theme with some things changed. It stays as it was itself."""
        return self._replace(**changes)


# ---- Settings (editable) -----------------------------------------------

CHALK = Theme(
    name="chalk",
    areas=Areas(Number="#30476a", Algebra="#174e42", Ratio="#803f2b",
                Geometry="#4f3969", Probability="#753550",
                Statistics="#1d5960"),
    paper="#fffef8",
    board="#0b211d",
    emphasis="#ffd79c",
    on_paper=Shades(green="#007257", orange="#b34b08", sky="#146da2",
                    ink="#193c41", quiet="#b9c9bf", faint="#879599"),
    on_dark=Shades(green="#84efc3", orange="#ffbd85", sky="#91d8ff",
                   ink="#fffef8", quiet="#446159", faint="#99b0a8"),
    named=Named(red="#ff9a86", green="#84efc3", blue="#91d8ff"),
    tint=0.2,
    header=Header(rule=8, left=32, top=22, high=39, letter=11),
    pen=Pen(on=True, drift=1.2, across=600, shortest=32),
    writing_gap=22,
    print_font="Fira Sans",
    pale=Areas(Number="#e6ebf3", Algebra="#e4efe7", Ratio="#f6eae4",
               Geometry="#ece8f3", Probability="#f5e7ec",
               Statistics="#e2eff0"),
    cards=COLOURED,          # or BOARD. A card never changes when it is turned
    given="#fffef8",
)


# ---- What the older colours are for ------------------------------------

# On the left, a colour that a kit or a ladder's own diagram names.
MEANS = {
    "23566f": "area", "174e42": "area",
    "126958": "green", "185c4c": "green", "8aead5": "green",
    "8aeac3": "green",
    "a3462c": "orange", "a54930": "orange", "ab4e32": "orange",
    "ce752b": "orange",
    "193c41": "ink", "193b34": "ink", "202e2b": "ink", "243c37": "ink",
    "cbd8ce": "quiet", "b4c8c4": "quiet", "8cb2bf": "quiet", "ffac62": "quiet",
    "879599": "faint", "92a6a0": "faint", "527369": "area",
    "fffef8": "paper", "fffdf7": "paper",
    "ffd79c": "emphasis",
}
NAMES = {"a3462c": "red", "126958": "green", "23566f": "blue"}

class Tone(str):
    """A colour that has been chosen for its place, so it is left alone."""


def parts(colour):
    return [int(colour.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def code(rgb):
    return "%02x%02x%02x" % tuple(round(255 * max(0, min(1, p))) for p in rgb)


def mix(under, over, share):
    """share of over, laid on under."""
    return code([a + (b - a) * share for a, b in zip(parts(under), parts(over))])


def lightness(colour):
    return rgb_to_hls(*parts(colour))[1]


def lifted(colour):
    """The same hue, as light on a dark board as it was dark on paper."""
    hue, light, much = rgb_to_hls(*parts(colour))
    return code(hls_to_rgb(hue, 1 - light * .7, much)) if light < .6 else code(
        parts(colour))


class Colours(NamedTuple):
    """A theme in one area. It can be compared and used as a key."""
    theme: Theme
    area: str

    @property
    def main(self):
        return getattr(self.theme.areas, self.area)

    @property
    def pale(self):
        """A panel on paper: a question's tile, or a note."""
        return getattr(self.theme.pale, self.area)

    def under(self, surface):
        return {PAPER: self.theme.paper, BOARD: self.theme.board,
                COLOURED: self.main}[surface]

    def role(self, name, surface):
        """The Tone of green, orange, sky, ink, quiet, faint, area, emphasis
        or paper, where surface is what it goes on."""
        theme = self.theme
        if name == "paper":              # paper-coloured, so nothing shows
            found = theme.paper if surface == COLOURED else self.under(surface)
        elif name == "area":
            found = self.main if surface == PAPER else theme.on_dark.ink
        elif name == "emphasis":
            found = theme.emphasis if surface != PAPER else theme.on_paper.orange
        else:
            shades = theme.on_paper if surface == PAPER else theme.on_dark
            found = getattr(shades, name)
        return Tone(found.lstrip("#").lower())

    def tone(self, colour, surface, named=(), panel=False):
        """What an older drawing's colour becomes here. named has the colours
        that a question says, such as red, which stay as they are. panel is for a pale shape behind writing."""
        if isinstance(colour, Tone):
            return colour
        colour = colour.lstrip("#").lower()
        if NAMES.get(colour) in named:
            return Tone(colour if surface == PAPER else getattr(
                self.theme.named, NAMES[colour]).lstrip("#"))
        if colour in MEANS:
            return self.role(MEANS[colour], surface)
        if surface == PAPER:
            return Tone(colour)
        if panel or lightness(colour) > .8:
            return Tone(mix(self.under(surface), colour, self.theme.tint))
        return Tone(lifted(colour))

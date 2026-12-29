"""Draw the signs that the handwriting lacks, such as "5 + 2√13" or "AB⃗ = − 3𝐚 + 2𝐛".

Role: present · Part of: worksheet_studio/motion · Pure

The pen has no root sign, and a decimal point is only a speck once it is a
picture. Vectors need a line under a letter or an arrow over two of them.
This draws them all, in the shapes the cards use. The result is one sprite,
so it travels as one piece.
"""
from functools import lru_cache
import re

from PIL import Image, ImageDraw

# ---- Settings (editable) ---------------------------------------------
SPACE, TIGHT = .36, .08     # Gaps beside a root, as a share of the text size.
ABOVE = 6                   # Extra room for the line on top
SIGN = (-.85, 0), (-.67, -.08), (-.42, .6), (-.1, -.82)     # As in card_ink.radical
POINT, FOOT = .085, .38     # Radius of a decimal point, and how far it is below centre
VECTORS = {"𝐚": "a", "𝐛": "b"}     # Written with a line underneath
ARROW = "\u20d7"           # After two capitals, this puts an arrow over both


def with_signs(plain):
    """Take the board's lettering and return one that understands these signs."""
    # A root such as √13 or √(4 × 13), a decimal point, or a run of anything else.
    point = r"(?<=\d)\.(?=\d)"
    vector = "[%s]|[A-Z]{2}%s" % ("".join(VECTORS), ARROW)
    pieces = re.compile(r"√(?:\w+|\([^)]*\))|%s|%s|(?:(?!%s|%s)[^√])+" % (point, vector, point,
                                                                       vector))

    @lru_cache(maxsize=96)
    def sprite(text, size, colour):
        words = pieces.findall(text)
        if len(words) == 1 and text[0] != "√" and not re.fullmatch(vector, text):
            return plain(text, size, colour)
        parts, x = [], 0
        for word in words:
            if word == ".":
                parts.append((x, 0, None, "point"))
                x += 3*POINT*size
                continue
            if re.fullmatch(vector, word):
                glyph = plain(VECTORS.get(word, word.strip(ARROW)), size, colour)
                x += TIGHT*size if parts else 0
                parts.append((x, glyph.width-6, glyph, "over" if ARROW in word else "under"))
                x += glyph.width - 6
                continue
            glyph = plain(word.strip(" √()") if word[0] == "√" else word.strip(), size, colour)
            wide, rooted = glyph.width - 6, word[0] == "√"
            x += (SPACE if word[0] == " " else TIGHT if parts else 0) * size
            x += .85*size if rooted else 0
            parts.append((x, wide, glyph, "root" if rooted else ""))
            x += wide + ((SPACE if word[-1] == " " else 0) + .1*rooted) * size
        rooted = any(sign in ("root", "over") for *_, sign in parts)
        above = ABOVE if rooted else 0
        image = Image.new("RGBA", (round(x+6)*3, (size+16+2*above)*3))
        pen, middle = ImageDraw.Draw(image), size/2 + 8 + above
        for left, wide, _, sign in parts:
            if sign == "root":
                corners = [(left + 3 + f*size, middle + g*size) for f, g in SIGN]
                corners.append((left + 3 + wide + .1*size, middle - .82*size))
                pen.line([(3*u, 3*v) for u, v in corners], "#"+colour,
                         max(4, round(.24*size)), joint="curve")
            elif sign == "under":
                low = middle + .52*size
                pen.line((3*(left+2), 3*low, 3*(left+wide+4), 3*low), "#"+colour,
                         max(4, round(.2*size)))
            elif sign == "over":
                high, end, tip = middle - .68*size, left+wide+5, .17*size
                pen.line((3*(left+1), 3*high, 3*end, 3*high), "#"+colour, max(4, round(.2*size)))
                pen.line([(3*u, 3*v) for u, v in ((end-tip, high-tip), (end, high),
                                                  (end-tip, high+tip))],
                         "#"+colour, max(4, round(.2*size)), joint="curve")
            elif sign == "point":
                r = POINT*size
                u, v = left + 3 + 1.5*r + .02*size, middle + FOOT*size
                pen.ellipse([3*(u-r), 3*(v-r), 3*(u+r), 3*(v+r)], "#"+colour)
        image = image.resize((image.width//3, image.height//3), Image.LANCZOS)
        for left, _, glyph, _ in parts:
            if glyph:
                image.alpha_composite(glyph, (round(left), (image.height-glyph.height)//2))
        return image
    return sprite

"""Small reusable actions for a single line of working.

Role: present · Part of: worksheet_studio/motion · Pure

A row maps names to (text, x) or (text, x, y). Positions are in points on
a 600 by 300 board. A slash in a term draws a stacked fraction. Authors
supply the maths and name the pieces involved in each change.
"""
from functools import lru_cache
from io import BytesIO
from math import sin, pi

from PIL import Image, ImageDraw
from studio.card_ink import Canvas, PAPER, FOREST, GREEN
from studio.card_kit import RUST, PEACH
from .timeline import smooth

# ---- Settings (editable) ---------------------------------------------
STEPS = 12  # Samples per movement, excluding the two holds.
TICK = 80   # Milliseconds between samples.
LINE = 162  # Common baseline centre.
DOT = .22   # Radius of a full stop or a colon, as a share of the text size, times 3.


def position(piece):
    return piece[1], piece[2] if len(piece) == 3 else LINE


def palette():
    # One palette for the entire clip keeps stationary handwriting stable.
    colours = []
    for paper in (PAPER, PEACH):
        for pen in (FOREST, RUST, GREEN):
            for i in range(32):
                for j in (0, 2, 4):
                    a, b = int(paper[j:j+2], 16), int(pen[j:j+2], 16)
                    colours.append(round(a + (b-a)*i/31))
    table = Image.new("P", (1, 1))
    table.putpalette(colours)
    return table


def lettering(hand):
    # Keep the seed and shape of each glyph fixed as it travels.
    @lru_cache(maxsize=96)
    def sprite(text, size, colour):
        c = Canvas(hand)
        c.text(300, 150, text, size, colour, 560, True)
        strokes = c.page.strokes
        radius = max(abs(x-300) for s in strokes for x, _ in s.points)
        width = round(radius+6)*2
        # A tall letter with an index, or a large bracket, needs more room.
        reach = max(abs(y-150) for s in strokes for _, y in s.points)
        height = max(size+16, round(reach+3)*2)
        image = Image.new("RGBA", (width*3, height*3))
        draw = ImageDraw.Draw(image)
        for stroke in strokes:
            points = [((x-300+width/2)*3, (y-150+height/2)*3) for x,y in stroke.points]
            draw.line(points, "#"+colour, round(3*stroke.width), joint="curve")
            across, down = (max(v)-min(v) for v in zip(*points))
            if max(across, down) < 9:
                # A dot is a very short stroke, which a line can hardly show.
                u, v, r = *points[0], max(4, DOT*size)
                draw.ellipse((u-r, v-r, u+r, v+r), "#"+colour)
        return image.resize((width, height), Image.LANCZOS)
    return sprite


class Working:
    def __init__(self, hand, row):
        self.sprite = lettering(hand)
        self.palette = palette()
        self.frames = []
        self.durations = []
        self.row = row

    def draw(self, caption, row, active=(), shrink=None, bar=None, footer=""):
        image = Image.new("RGB", (600,300), "#"+PAPER)
        pen = ImageDraw.Draw(image)

        def put(text, x, y, size, colour, tile=False, scale=1):
            glyph = self.sprite(text, size, colour)
            if scale != 1:
                glyph = glyph.resize((max(1,round(glyph.width*scale)),
                                      max(1,round(glyph.height*scale))), Image.LANCZOS)
            left, top = round(x-glyph.width/2), round(y-glyph.height/2)
            if tile:
                pen.rounded_rectangle((left-5,top-3,left+glyph.width+5,
                                       top+glyph.height+3),6,fill="#"+PEACH)
            image.paste(glyph, (left,top), glyph)

        put(caption,300,34,21,GREEN)
        if footer:
            put(footer,300,266,17,RUST)
        if bar:
            x, half = bar
            pen.line((x-half,LINE,x+half,LINE),"#"+FOREST,3)
        for key, piece in row.items():
            x,y = position(piece)
            text = piece[0]
            hot = key in active
            colour = RUST if hot else FOREST
            if "/" in text:
                top,bottom = text.split("/")
                put(top,x,y-26,27,colour)
                put(bottom,x,y+26,27,colour)
                pen.line((x-31,y,x+31,y),"#"+colour,3)
            else:
                put(text,x,y,32,colour,hot,(shrink or {}).get(key,1))
        return image

    def add(self, image, ms):
        if len(self.frames) >= 150:
            raise ValueError("Split long working into another clip")
        self.frames.append(image.quantize(palette=self.palette,dither=0))
        self.durations.append(ms)

    def hold(self, caption, ms=1500, active=(), footer="", bar=None):
        self.add(self.draw(caption,self.row,active,bar=bar,footer=footer),ms)

    def cross(self, key, after, caption):
        """Move a signed term on an arc. Switch sign at the equals sign."""
        start, finish = self.row[key], after[key]
        eq = self.row["eq"][1]
        if (start[1]-eq)*(finish[1]-eq) >= 0 or self.row["eq"] != after["eq"]:
            raise ValueError("A crossing must pass a stationary equals sign")
        self.hold(caption,1250,[key])
        for i in range(1,STEPS):
            t = smooth(i/STEPS)
            x = start[1]+(finish[1]-start[1])*t
            text = finish[0] if (x-eq)*(finish[1]-eq)>=0 else start[0]
            row = dict(self.row if t < .5 else after)
            row[key] = (text,x,LINE-76*sin(pi*t))
            self.add(self.draw(caption,row,[key]),TICK)
        self.row = after
        self.hold(caption,1400,[key])

    def combine(self, keys, after, result, caption):
        """Bring two terms to their result. Leave the other side untouched."""
        target = position(after[result])
        self.hold(caption,1050,keys)
        for i in range(1,STEPS):
            t = .84*i/STEPS
            row = dict(self.row)
            for key in keys:
                x,y = position(row[key])
                row[key] = (row[key][0],x+(target[0]-x)*t,y+(target[1]-y)*t)
            scale = {key: max(.58,1-.62*t) for key in keys}
            self.add(self.draw(caption,row,keys,scale),TICK)
        self.row = after
        self.hold(caption,1850,[result])

    def divide(self, coefficient, number, answer):
        """Split the coefficient from x, move it under the total, then simplify."""
        if not coefficient or coefficient*answer != number:
            raise ValueError("Check the exact division")
        caption = "Move %s over as a division" % coefficient
        self.row = dict(factor=(str(coefficient),151), x=("x",205),
                        eq=("=",300), total=(str(number),430))
        self.hold(caption,1350,["factor"])
        for i in range(1,STEPS+1):
            t = smooth(i/STEPS)
            row = dict(self.row)
            row["factor"] = (str(coefficient),151+279*t**2,LINE+42*t+65*sin(pi*t))
            row["total"] = (str(number),430,LINE-40*t)
            self.add(self.draw(caption,row,["factor"],bar=(430,47*t)),TICK)
        self.row = row
        self.hold("Simplify the fraction",1800,["factor"],bar=(430,47))
        for i in range(1,STEPS):
            t = i/STEPS
            row = dict(self.row)
            row["factor"] = (str(coefficient),430,LINE+42-72*t)
            self.add(self.draw("Simplify the fraction",row,["factor"],
                     {"factor":1-.52*t},(430,47*(1-t))),TICK)
        self.row = dict(x=("x",205),eq=("=",300),answer=(str(answer),430))
        for i in range(1,7):
            self.row["answer"] = (str(answer),430,LINE-40+40*smooth(i/6))
            self.add(self.draw("Simplify the fraction",self.row,["answer"]),TICK)
        self.hold("Read the answer",3600,["answer"],
                  "%s ÷ %s = %s" % (number,coefficient,answer))

    def encode(self):
        out = BytesIO()
        self.frames[0].save(out,"GIF",save_all=True,append_images=self.frames[1:],
                            duration=self.durations,loop=0,optimize=False,
                            palette=self.palette.getpalette())
        return out.getvalue()

"""Time a drawing in seconds and choose its still illustration.

Role: present · Part of: questionbank/motionink · Pure

Each draw function receives progress from zero to one and returns a fresh
Pillow image. Keep one scene in memory at a time on the phone.
"""
from io import BytesIO
from math import cos, pi
from PIL import Image


def smooth(t):
    return (1 - cos(pi * t)) / 2


class Scene:
    def __init__(self, draw, poster=1):
        if not 0 <= poster <= 1:
            raise ValueError("Poster progress must be between 0 and 1")
        self.draw = draw
        self.poster = poster
        self.keys = []  # (progress, duration in GIF centiseconds)

    def hold(self, progress, seconds):
        if not 0 <= progress <= 1 or not .02 <= seconds <= 600:
            raise ValueError("Check progress and hold duration")
        self.keys.append((progress, round(100 * seconds)))
        return self

    def move(self, start, end, seconds, fps=12, ease=smooth):
        if not 1 <= fps <= 25 or not .1 <= seconds <= 30:
            raise ValueError("Use 1 to 25 fps and 0.1 to 30 seconds")
        count = max(1, round(seconds * fps))
        for i in range(1, count + 1):
            ticks = round(seconds * 100 * i / count) - round(seconds * 100 * (i-1) / count)
            self.hold(start + (end-start) * ease(i/count), ticks / 100)
        return self

    def still(self):
        return self.draw(self.poster).convert("RGB")

    def encode(self):
        if not 2 <= len(self.keys) <= 120:
            raise ValueError("Use 2 to 120 samples per clip")
        frames = []
        for progress, ticks in self.keys:
            image = self.draw(progress).convert("RGB")
            if frames and image.size != frames[0].size:
                raise ValueError("Keep the drawing size fixed")
            if image.width * image.height * len(self.keys) > 24000000:
                raise ValueError("Reduce frame size or sample count for the phone")
            frames.append(image.quantize(64))
        stream = BytesIO()
        frames[0].save(stream, "GIF", save_all=True, append_images=frames[1:],
                       duration=[10*t for _, t in self.keys], loop=0, optimize=False)
        data = stream.getvalue()
        with Image.open(BytesIO(data)) as check:
            if not check.is_animated:
                raise ValueError("The animation needs two distinct pictures")
        return data

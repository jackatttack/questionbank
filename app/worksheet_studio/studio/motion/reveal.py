"""Replay groups of strokes on an ordinary teaching back in authored order.

Role: present · Part of: worksheet_studio/motion · Pure

Cuts are lower edges of teaching steps in original card points. Independent
columns can be staged separately. No changing mathematical values by tween.
"""
from io import BytesIO
from PIL import Image, ImageDraw
from studio.card_ink import PAPER


def replay(canvas, groups):
    """Each group is (left, top, right, bottom, pause in milliseconds).

    Place entire strokes by their midpoint. A checked final still must
    contain every stroke. Render from scratch to preserve occlusion order.
    """
    width, height = canvas.size
    board, band = canvas.flat
    strokes = canvas.page.strokes
    batches = [[] for _ in groups]
    for index, stroke in enumerate(strokes):
        xs, ys = zip(*stroke.points)
        x, y = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2
        for batch, (left,top,right,bottom,_) in zip(batches, groups):
            if left <= x < right and top <= y < bottom:
                batch.append(index)
                break
        else:
            raise ValueError("Unassigned ink at %d, %d" % (x,y))

    def render(visible):
        image = Image.new("RGB",(width*2,height*2),"#"+PAPER)
        pen = ImageDraw.Draw(image)
        pen.rectangle((0,band*2,width*2,height*2),"#"+board)
        for index in sorted(visible):
            stroke = strokes[index]
            colour = tuple(round(255*v) for v in stroke.colour)
            points = [(round(x*2),round(y*2)) for x,y in stroke.points]
            size = max(1,round(stroke.width*2))
            pen.line(points,colour,size,joint="curve")
            for x,y in (points[0],points[-1]):
                r = size/2
                pen.ellipse((x-r,y-r,x+r,y+r),colour)
        return image.resize((width,height),Image.LANCZOS)

    palette = render(range(len(strokes))).quantize(128)
    frames, durations, visible = [], [], []
    for batch, group in zip(batches,groups):
        if not batch:
            raise ValueError("Empty reveal group %r" % (group,))
        count = min(3,len(batch))
        for step in range(count):
            visible.extend(batch[step*len(batch)//count:(step+1)*len(batch)//count])
            frames.append(render(visible).quantize(palette=palette,dither=0))
            durations.append(group[-1] if step == count-1 else 130)
    out = BytesIO()
    frames[0].save(out,"GIF",save_all=True,append_images=frames[1:],
                   duration=durations,loop=0,optimize=False,palette=palette.getpalette())
    return out.getvalue()


def rows(edges, split=False):
    """Reveal complete rows or follow each column down before comparing."""
    groups = [(0,0,600,119,750)]
    for left,right in ([(0,300),(300,600)] if split else [(0,600)]):
        top = 119
        for bottom in edges:
            groups.append((left,top,right,bottom,1550))
            top = bottom
    groups.append((0,650,600,840,4300))
    return groups

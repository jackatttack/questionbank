"""Prepare one clip at a time and insert it only between a paired front and back.

Role: store · Part of: worksheet_studio/motion

Cached data is disposable. A damaged file is regenerated. Rendering failure
leaves both static pages in place and is reported to the caller.
"""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import os
import tempfile

from goodink import my_hand, write_document
from questionbank import teaching_cards
from .. import library
from ..card_ink import Canvas, GOLD, PAPER
from . import registry

CACHE = library.HOME / "motion"          # Local to this installation
ENGINE = 2                              # Bump for shared rendering changes


def render(key, hand):
    spec = registry.STORIES[key]
    if spec.edges:
        from .. import teaching_output
        from .reveal import replay, rows
        back = teaching_output.render([teaching_cards.BY_KEY[key]],hand)[1]
        return replay(back,rows(spec.edges,spec.split))
    from . import authored
    if key in authored.STORIES:
        return authored.story(hand,key,spec.example).encode()
    from .linear_stories import story
    return story(hand,key,spec.example[0]).encode()


def clip(key, hand, cache=CACHE, review=False):
    """Return (GIF bytes, cache hit). Never reuse a different example."""
    if not registry.available(key,review):
        raise ValueError("Unreviewed or changed teaching example: "+key)
    identity = (ENGINE,key,registry.STORIES[key],teaching_cards.BY_KEY[key],
                hand.messiness,hand.shapes)
    signature = sha256(repr(identity).encode()).digest()
    path = Path(cache)/(key+".clip")
    try:
        raw = path.read_bytes()
        if raw[:32] == sha256(signature+raw[32:]).digest():
            return raw[32:], True
    except OSError:
        pass
    data = render(key,hand)
    from PIL import Image
    with Image.open(BytesIO(data)) as gif:
        if gif.format != "GIF" or not gif.is_animated or gif.info.get("loop") != 0:
            raise ValueError("Expected a looping GIF for "+key)
        gif.seek(gif.n_frames-1)
        gif.load()
    try:
        path.parent.mkdir(parents=True,exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=str(path.parent),delete=False) as temp:
            temp.write(sha256(signature+data).digest()+data)
        os.replace(temp.name,str(path))
    except OSError as error:
        print("Could not cache",key,error)
    return data, False


def insert(key, hand):
    spec = registry.STORIES[key]
    if spec.edges:
        return Canvas(hand,band=None).page, (0,0,600,840)
    from .authored import STORIES
    from .board import Drawing
    # The three original Moves stories use the defaults and quote their question.
    page = STORIES.get(key) or Drawing(spec.example,None,quote=spec.example[0])
    c = Canvas(hand,board=page.board,band=655)
    c.text(300,53,page.heading,14,page.board)
    c.text(300,126,page.title,32,page.board,bold=True)
    if page.quote:
        c.text(300,205,page.quote,27,page.board)
    c.text(300,715,spec.prompt,23,GOLD,520,True)
    c.text(300,779,"Predict the answer before the next move.",18,PAPER)
    top = 280 if page.quote else 218
    return c.page, (20,top,560,round(560*page.height/600))


def prepare(pages, cache=CACHE, review=False):
    hand = my_hand()
    made, slots, failed = [], [], []
    previous = None
    for page in pages:
        key,face = getattr(page,"teaching_face",(None,None))
        if (face == "back" and previous == (key,"front")
                and registry.available(key,review)):
            try:
                data,_ = clip(key,hand,cache,review)
                extra,box = insert(key,hand)
            except Exception as error:
                print("Using static card",key,error)
                failed.append(key)
            else:
                made.append(extra)
                slots.append([(box,data)])
        made.append(page)
        slots.append([])
        previous = key,face
    return made,slots,failed


def write(path, title, pages, thumbnail=None, motion=False):
    if motion:
        made,slots,failed = prepare(pages)
        if failed:
            print("Static cards retained:",", ".join(failed))
        if any(slots):
            return write_document(path,title,made,thumbnail=thumbnail,placements=slots)
    return write_document(path,title,pages,thumbnail=thumbnail)

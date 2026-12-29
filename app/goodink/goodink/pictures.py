"""Encode animated attachments for newly created notebooks.

Role: store · Part of: goodink/pictures

Coordinates use PDF points. The format is undocumented. Version 27 image
records and schema 35 match the notebook tested on 29 December 2026.
"""
from io import BytesIO
from PIL import Image
from . import ink
from .codec import field_bytes as blob, field_int as integer, record
from . import codec


def pair(x, y):
    return codec.field_float(1, x * ink.UNITS) + codec.field_float(2, y * ink.UNITS)


def picture(maker, asset, box):
    # Two parts as in an exported animated element. The second box uses
    # its centre instead of the top left. Both share the same size.
    x, y, w, h = box
    size = blob(2, pair(w, h))
    element = blob(1, maker.new_id())
    clock = maker.clock(6)
    maker.elements += 1
    label = (element + blob(2, clock) + blob(4, asset) +
             integer(8, maker.device) + integer(9, maker.elements) +
             integer(14, ink.ELEMENT_TAG) + integer(16, 27))
    body = (element + blob(2, blob(1, pair(x, y)) + size) +
            blob(3, blob(1, pair(x+w/2, y+h/2)) + size) +
            blob(4, asset) + blob(5, blob(1, maker.clock(0))) +
            integer(6, 5) + blob(15, clock) + integer(18, 27))
    return record(label) + record(blob(1, body))


def encode(page, items, maker, assets):
    records = []
    for box, data in items:
        x, y, w, h = box
        if not (0 <= x < x+w <= page.size[0] and 0 <= y < y+h <= page.size[1]):
            raise ValueError("Picture outside page")
        with Image.open(BytesIO(data)) as image:
            if image.format != "GIF" or not image.is_animated:
                raise ValueError("Supply an animated GIF")
        asset = maker.new_id()
        assets[asset] = data
        records.append(picture(maker, asset, box))
    return b"".join(records)

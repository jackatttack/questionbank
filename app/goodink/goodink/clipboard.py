"""Save everything on the iOS clipboard, and put it back.

Role: gather, store · Part of: goodink/clipboard

Pythonista only. iOS may ask you to allow the paste.

    copy_strokes(strokes)        ready to paste into any GoodNotes page
    save_clipboard(folder)       writes each format, report.txt and formats.json
    restore_clipboard(folder)    puts exactly those bytes back
"""
import io
import json
import os

from objc_util import ObjCClass, ns, nsdata_to_bytes

from . import ink, paper
from .clipboard_report import describe_data

# ---- Rules (do not tune) -------------------------------------------------
# What GoodNotes itself puts on the clipboard (seen on a phone, 2026-12-25).

INK_FORMAT = 'com.goodnotesapp.goodnotes5.notes'
TURN_FORMAT = 'com.goodnotesapp.goodnotes6.sourcePageRotation'
NO_TURN = b'CLOCKWISE_0'


def read_clipboard():
    """[{format name: bytes}, ...], one dict for each copied item."""
    board = ObjCClass('UIPasteboard').generalPasteboard()
    data_class, items = ObjCClass('NSData'), []
    for index in range(int(board.numberOfItems())):
        only = ObjCClass('NSIndexSet').indexSetWithIndex_(index)
        formats = board.pasteboardTypesForItemSet_(only)
        item = {}
        for name in (formats[0] if formats and len(formats) else []):
            found = board.dataForPasteboardType_inItemSet_(name, only)
            # iOS lists some formats without having their data ready.
            if found and len(found) and found[0].isKindOfClass_(data_class):
                item[str(name)] = nsdata_to_bytes(found[0])
        items.append(item)
    return items


def copy_strokes(strokes, size):
    """Put strokes on the clipboard as GoodNotes ink, with a picture for
    apps that cannot read ink. size is the picture's (width, height) in
    points. Raises RuntimeError if iOS did not take them."""
    if not strokes:
        raise ValueError('there is nothing to copy')
    item = {INK_FORMAT: ink.clipboard_ink(strokes, ink.Maker()), TURN_FORMAT: NO_TURN}
    picture = paper.render_page(ink.Page('plain', size, strokes), round(size[1] * 2))
    if picture is not None:
        out = io.BytesIO()
        picture.save(out, 'PNG')
        item['public.png'] = out.getvalue()
    board = ObjCClass('UIPasteboard').generalPasteboard()
    before = board.changeCount()
    write_clipboard([item])
    if board.changeCount() == before:
        raise RuntimeError('the clipboard did not take the ink')


def save_clipboard(folder):
    """Returns the report text."""
    items = read_clipboard()
    os.makedirs(folder, exist_ok=True)
    saved, report = [], ['%d copied item(s)' % len(items)]
    for number, item in enumerate(items, 1):
        names = {}
        for position, (name, data) in enumerate(sorted(item.items()), 1):
            filename = 'item%d_format%d.bin' % (number, position)
            with open(os.path.join(folder, filename), 'wb') as file:
                file.write(data)
            names[name] = filename
            report += ['', 'Item %d: %s' % (number, name)]
            report += ['  ' + line for line in describe_data(data)]
        saved.append(names)
    with open(os.path.join(folder, 'formats.json'), 'w', encoding='utf-8') as file:
        json.dump(saved, file, indent=1)
    text = '\n'.join(report)
    with open(os.path.join(folder, 'report.txt'), 'w', encoding='utf-8') as file:
        file.write(text)
    return text


def write_clipboard(items):
    """items is the shape read_clipboard returns."""
    converted = ObjCClass('NSMutableArray').array()
    for item in items:
        row = ObjCClass('NSMutableDictionary').dictionary()
        for name, data in item.items():
            block = ObjCClass('NSData').dataWithBytes_length_(data, len(data))
            row.setObject_forKey_(block, ns(name))
        converted.addObject_(row)
    ObjCClass('UIPasteboard').generalPasteboard().setItems_(converted)


def restore_clipboard(folder):
    """Put a saved copy back. Returns the format names."""
    with open(os.path.join(folder, 'formats.json'), encoding='utf-8') as file:
        saved = json.load(file)
    items = []
    for names in saved:
        item = {}
        for name, filename in names.items():
            with open(os.path.join(folder, filename), 'rb') as file:
                item[name] = file.read()
        items.append(item)
    write_clipboard(items)
    return [name for item in items for name in item]
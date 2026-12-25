"""Explain what a copied GoodNotes selection contains.

Role: clean · Part of: goodink/clipboard · Pure

GoodNotes' clipboard format is not written down anywhere, so this looks for
the parts already known from its files. describe_data gives plain sentences;
the raw bytes are saved separately by clipboard.py.
"""
import plistlib

from . import codec, ink

KNOWN_STARTS = [(b'\x89PNG', 'a PNG picture'), (b'\xff\xd8', 'a JPEG picture'),
                (b'%PDF', 'a PDF'), (b'PK\x03\x04', 'a zip, perhaps a whole document'),
                (b'bplist00', 'an Apple property list'), (b'{', 'perhaps JSON')]
MAX_DEPTH = 8


def find_ink(data, depth=0):
    """Every stroke anywhere inside nested protobuf data."""
    found = []
    if depth > MAX_DEPTH or b'bv4' not in data:
        return found
    try:
        parts = [codec.parse_message(data)]
    except ValueError:
        try:
            parts = [codec.parse_message(part) for part in codec.split_records(data)]
        except ValueError:
            return found
    for fields in parts:
        if isinstance(fields.get(2, [None])[0], bytes) and fields[2][0][:3] == b'bv4':
            try:
                stroke = ink.stroke_from_message(fields)
            except (ValueError, KeyError):
                stroke = None
            if stroke:
                found.append(stroke)
            continue
        for values in fields.values():
            for value in values:
                if isinstance(value, bytes):
                    found += find_ink(value, depth + 1)
    return found


def outline(data, depth=0):
    """The numbered fields inside protobuf data, as indented lines."""
    try:
        fields, listed = codec.parse_message(data), False
    except ValueError:
        try:
            rows = [codec.parse_message(part) for part in codec.split_records(data)]
        except ValueError:
            return ['  ' * depth + '%d bytes, starts %s' % (len(data), data[:12].hex())]
        fields, listed = rows, True
    if listed:
        lines = ['  ' * depth + 'a list of %d records' % len(fields)]
        for row in fields[:4]:
            lines += _outline_fields(row, depth + 1) + ['  ' * depth + '  --']
        return lines
    return _outline_fields(fields, depth)


def _outline_fields(fields, depth):
    lines = []
    for number, values in fields.items():
        value = values[0]
        times = ' (x%d)' % len(values) if len(values) > 1 else ''
        head = '  ' * depth + '#%d%s ' % (number, times)
        if not isinstance(value, bytes):
            lines.append(head + '%s %.6g' % (type(value).__name__, value))
        elif value[:3] == b'bv4':
            lines.append(head + 'INK SHAPE, %d bytes' % len(value))
        elif not value:
            lines.append(head + 'empty')
        elif all(31 < byte < 127 for byte in value) and len(value) > 3:
            # Text can be something you wrote, so only its length is shown.
            lines.append(head + 'text, %d characters' % len(value))
        elif depth < 6:
            lines += [head + 'message:'] + outline(value, depth + 1)
        else:
            lines.append(head + '%d bytes' % len(value))
    return lines


def describe_data(data):
    """Plain sentences about one clipboard format."""
    kind = next((name for start, name in KNOWN_STARTS if data.startswith(start)), None)
    lines = ['%d bytes%s' % (len(data), ', looks like ' + kind if kind else '')]
    layers = [data]
    if data.startswith(b'bplist00'):
        try:
            layers = list(_plist_blobs(plistlib.loads(data)))
            lines.append('holds %d blocks of data' % len(layers))
        except Exception as error:      # plistlib raises many kinds
            lines.append('could not open the property list: %s' % error)
    for layer in layers:
        strokes = find_ink(layer)
        if strokes:
            lines.append('FOUND EDITABLE INK: %d strokes, %d points' % (
                len(strokes), sum(len(s.points) for s in strokes)))
        elif b'bv4' in layer:
            lines.append('has GoodNotes-style compressed blocks, in a new wrapping')
        if strokes or (kind is None or len(layers) > 1):
            lines += outline(layer, 1)[:60]
    return lines


def _plist_blobs(value):
    if isinstance(value, bytes):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _plist_blobs(item)
    elif isinstance(value, (list, tuple)):
        for item in value:
            yield from _plist_blobs(item)
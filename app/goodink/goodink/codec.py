"""The three encodings inside GoodNotes ink: protobuf, Apple LZ4 and TPL.

Role: clean · Part of: goodink/codec · Pure

One pen stroke is wrapped three times. From the outside in:

    protobuf   numbered fields          field_bytes, parse_message
    Apple LZ4  compression ("bv41")     compress_lz4, decompress_lz4
    TPL        a packed C structure     pack_tpl, unpack_tpl

Every reader raises ValueError on damaged data; nothing here touches files.
"""
import struct

# ---- Protobuf: writing ---------------------------------------------------


def varint(number):
    out = bytearray()
    while number > 127:
        out.append(number & 127 | 128)
        number >>= 7
    out.append(number)
    return bytes(out)


def field_int(field, number):
    return varint(field << 3) + varint(number)


def field_bytes(field, value):
    """A text, raw bytes or nested message field."""
    if isinstance(value, str):
        value = value.encode('utf-8')
    return varint(field << 3 | 2) + varint(len(value)) + value


def field_float(field, number):
    return varint(field << 3 | 5) + struct.pack('<f', number)


def field_double(field, number):
    return varint(field << 3 | 1) + struct.pack('<d', number)


def record(message):
    """A message with its length in front, as GoodNotes' lists store them."""
    return varint(len(message)) + message


# ---- Protobuf: reading ---------------------------------------------------


def read_varint(data, position):
    result = shift = 0
    while True:
        if position >= len(data) or shift > 63:
            raise ValueError('damaged protobuf number')
        byte = data[position]
        position += 1
        result |= (byte & 127) << shift
        if byte < 128:
            return result, position
        shift += 7


def parse_message(data):
    """Return {field number: [values]}. Nested messages stay as bytes."""
    fields, position = {}, 0
    while position < len(data):
        key, position = read_varint(data, position)
        field, kind = key >> 3, key & 7
        if kind == 0:
            value, position = read_varint(data, position)
        else:
            if kind == 2:
                size, position = read_varint(data, position)
            elif kind in (1, 5):
                size = 8 if kind == 1 else 4
            else:
                raise ValueError('unknown protobuf wire type %d' % kind)
            value = data[position:position + size]
            position += size
            if len(value) != size or field == 0:
                raise ValueError('protobuf field runs past the end')
            if kind == 5:
                value = struct.unpack('<f', value)[0]
            elif kind == 1:
                value = struct.unpack('<d', value)[0]
        fields.setdefault(field, []).append(value)
    return fields


def split_records(data):
    """Cut a list of length-prefixed messages into separate messages."""
    messages, position = [], 0
    while position < len(data):
        size, position = read_varint(data, position)
        if position + size > len(data):
            raise ValueError('record runs past the end')
        messages.append(data[position:position + size])
        position += size
    return messages


# ---- Apple LZ4 -----------------------------------------------------------

BLOCK_SIZE = 32768   # GoodNotes splits long strokes here


def _lz4_length(number):
    return b'\xff' * (number // 255) + bytes([number % 255])


def compress_lz4(data):
    """Wrap data as Apple LZ4 without shrinking it.

    Every block is "all literal": valid LZ4, simple, and strokes are tiny.
    """
    out = b''
    for start in range(0, len(data), BLOCK_SIZE):
        raw = data[start:start + BLOCK_SIZE]
        if len(raw) < 15:
            block = bytes([len(raw) << 4]) + raw
        else:
            block = b'\xf0' + _lz4_length(len(raw) - 15) + raw
        out += b'bv41' + struct.pack('<II', len(raw), len(block)) + block
    return out + b'bv4$'


def _decompress_block(block, out):
    """Decode one LZ4 block onto the end of out (a bytearray)."""
    def long_length(length, position):
        if length == 15:
            while True:
                extra = block[position]
                position += 1
                length += extra
                if extra != 255:
                    break
        return length, position

    position = 0
    while position < len(block):
        token = block[position]
        size, position = long_length(token >> 4, position + 1)
        out += block[position:position + size]
        position += size
        if position >= len(block):
            return
        offset = block[position] | block[position + 1] << 8
        size, position = long_length(token & 15, position + 2)
        start = len(out) - offset
        if offset == 0 or start < 0:
            raise ValueError('LZ4 points outside the data')
        for index in range(start, start + size + 4):
            out.append(out[index])


def decompress_lz4(data):
    out, position = bytearray(), 0
    try:
        while True:
            magic = data[position:position + 4]
            if magic == b'bv4$':
                return bytes(out)
            size, = struct.unpack_from('<I', data, position + 4)
            before = len(out)
            if magic == b'bv4-':
                out += data[position + 8:position + 8 + size]
                position += 8 + size
            elif magic == b'bv41':
                packed, = struct.unpack_from('<I', data, position + 8)
                _decompress_block(data[position + 12:position + 12 + packed], out)
                position += 12 + packed
            else:
                raise ValueError('not Apple LZ4 data')
            if len(out) - before != size:
                raise ValueError('LZ4 block has the wrong size')
    except (IndexError, struct.error):
        raise ValueError('LZ4 data is cut short')


# ---- TPL -----------------------------------------------------------------
# A TPL image starts with its own layout, such as "vuA(S(uu))":
#     v  a 2-byte number        u  4 bytes (GoodNotes keeps floats in these)
#     f  an 8-byte float        A(...)  a counted list      S(...)  a group

TPL_CODES = {'v': 'H', 'u': 'f', 'f': 'd'}


def _tpl_parts(layout):
    """'vA(S(uu))' -> [(False, 'H'), (True, 'ff')]: (is a list, contents)."""
    parts, position = [], 0
    while position < len(layout):
        if layout[position] == 'A':
            depth, end = 0, position + 1
            while True:
                depth += {'(': 1, ')': -1}.get(layout[end], 0)
                end += 1
                if depth == 0:
                    break
            inner = layout[position + 2:end - 1]
            if inner.startswith('S('):
                inner = inner[2:-1]
            parts.append((True, ''.join(TPL_CODES[c] for c in inner)))
            position = end
        else:
            parts.append((False, TPL_CODES[layout[position]]))
            position += 1
    return parts


def pack_tpl(layout, values):
    """Pack values. A list item is a flat list of numbers for its groups."""
    body = b''
    for (is_list, codes), value in zip(_tpl_parts(layout), values):
        if is_list:
            count = len(value) // len(codes)
            body += struct.pack('<I', count)
            body += struct.pack('<' + codes * count, *value)
        else:
            body += struct.pack('<' + codes, value)
    head = layout.encode('ascii') + b'\0'
    return b'tpl\0' + struct.pack('<I', 8 + len(head) + len(body)) + head + body


def unpack_tpl(data):
    """Return (layout, values), the shape pack_tpl takes."""
    if data[:4] != b'tpl\0' or struct.unpack_from('<I', data, 4)[0] != len(data):
        raise ValueError('not a TPL image')
    end = data.index(b'\0', 8)
    layout, position, values = data[8:end].decode('ascii'), end + 1, []
    try:
        for is_list, codes in _tpl_parts(layout):
            count = 1
            if is_list:
                count, = struct.unpack_from('<I', data, position)
                position += 4
                if count * struct.calcsize('<' + codes) > len(data) - position:
                    raise ValueError('TPL list runs past the end')
            row = struct.unpack_from('<' + codes * count, data, position)
            position += struct.calcsize('<' + codes * count)
            values.append(list(row) if is_list else row[0])
    except (KeyError, IndexError, struct.error):
        raise ValueError('unknown TPL layout %r' % layout)
    return layout, values
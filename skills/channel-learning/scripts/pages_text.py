#!/usr/bin/env python3
"""Print the text of an Apple Pages file (no Apple software needed). Usage: pages_text.py FILE.pages"""
import sys
import zipfile


def uv(b, i):
    s = r = 0
    while True:
        c = b[i]
        i += 1
        r |= (c & 127) << s
        s += 7
        if c < 128:
            return r, i


def snappy(b):
    _, i = uv(b, 0)
    o = bytearray()
    while i < len(b):
        t = b[i]
        i += 1
        k = t & 3
        if k == 0:
            n = t >> 2
            if n >= 60:
                e = n - 59
                n = int.from_bytes(b[i:i + e], "little")
                i += e
            n += 1
            o += b[i:i + n]
            i += n
            continue
        if k == 1:
            n = ((t >> 2) & 7) + 4
            off = ((t >> 5) << 8) | b[i]
            i += 1
        elif k == 2:
            n = (t >> 2) + 1
            off = int.from_bytes(b[i:i + 2], "little")
            i += 2
        else:
            n = (t >> 2) + 1
            off = int.from_bytes(b[i:i + 4], "little")
            i += 4
        for _ in range(n):
            o.append(o[-off])
    return bytes(o)


def fields(b):
    i = 0
    while i < len(b):
        key, i = uv(b, i)
        wire, field = key & 7, key >> 3
        if wire == 0:
            v, i = uv(b, i)
        elif wire == 1:
            v, i = b[i:i + 8], i + 8
        elif wire == 5:
            v, i = b[i:i + 4], i + 4
        elif wire == 2:
            n, i = uv(b, i)
            v, i = b[i:i + n], i + n
        else:
            raise ValueError("unsupported Pages data")
        yield field, wire, v


def text(path):
    out = []
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if not name.endswith(".iwa") or "Document" not in name:
                continue
            data, i, buf = z.read(name), 0, bytearray()
            while i < len(data):
                n = int.from_bytes(data[i + 1:i + 4], "little")
                buf += snappy(data[i + 4:i + 4 + n])
                i += 4 + n
            i = 0
            while i < len(buf):
                n, i = uv(buf, i)
                info = bytes(buf[i:i + n])
                i += n
                for f, w, v in fields(info):
                    if f == 2 and w == 2:
                        meta = {a: c for a, _, c in fields(v)}
                        length = meta.get(3, 0)
                        body = bytes(buf[i:i + length])
                        i += length
                        if meta.get(1) in (2001, 2005):
                            out += [c.decode("utf-8", "replace") for a, ww, c in fields(body) if a == 3 and ww == 2]
    return "\n".join(out).replace(" ", "\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: pages_text.py FILE.pages")
    print(text(sys.argv[1]))

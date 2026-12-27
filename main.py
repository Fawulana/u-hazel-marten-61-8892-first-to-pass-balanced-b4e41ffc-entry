"""Balanced brackets checker.

Reads the single file /input/<id>.in and writes /output/<id>.out with one
line per input line: b"true\n" if the line's brackets ()[]{} are balanced
and properly nested, otherwise b"false\n".  Every other byte is ignored.

Lines end at LF (0x0A) and nowhere else, so the scan works on raw bytes:
no decoding, no splitlines(), and bytes of multi-byte UTF-8 characters
(BOM, emoji, look-alike brackets, U+2028, ...) can never equal one of the
six ASCII bracket bytes or LF, so they are ignored automatically.
"""

import os

# Bytes that matter: the six brackets plus LF.  Everything else is deleted
# by bytes.translate at C speed before the Python-level scan, so a 12 MB
# file of mostly prose shrinks to just its brackets and line breaks.
_KEEP = b"()[]{}\n"
_DELETE = bytes(b for b in range(256) if b not in _KEEP)

# _CLOSER[b] is the matching closer byte for an opener b, else 0.
_CLOSER = [0] * 256
_CLOSER[ord("(")] = ord(")")
_CLOSER[ord("[")] = ord("]")
_CLOSER[ord("{")] = ord("}")

_TRUE = b"true\n"
_FALSE = b"false\n"
_LF = 10


def solve(data):
    """Return the output bytes for the whole input file content."""
    filtered = data.translate(None, _DELETE)
    closer = _CLOSER
    out = []
    append = out.append
    # Stack of the closer bytes expected, innermost last.  A bytearray
    # keeps arbitrarily deep nesting (10,800+) iterative and cheap.
    stack = bytearray()
    bad = False
    for c in filtered:
        if c == _LF:
            append(_FALSE if (bad or stack) else _TRUE)
            if stack:
                del stack[:]
            bad = False
        elif bad:
            # Line already unbalanced; only its LF still matters.
            continue
        else:
            want = closer[c]
            if want:
                stack.append(want)
            elif stack and stack[-1] == c:
                stack.pop()
            else:
                bad = True
    if data and data[-1] != _LF:
        # Defensive: the brief promises a trailing LF, but if the last
        # line has none it is still a line and still gets a verdict.
        append(_FALSE if (bad or stack) else _TRUE)
    return b"".join(out)


def main():
    try:
        names = sorted(os.listdir("/input"))
    except OSError:
        return
    name = None
    for candidate in names:
        if candidate.endswith(".in"):
            name = candidate
            break
    if name is None:
        if not names:
            return
        name = names[0]
    stem = name[:-3] if name.endswith(".in") else name.rsplit(".", 1)[0]
    try:
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
    except OSError:
        return
    result = solve(data)
    try:
        with open(os.path.join("/output", stem + ".out"), "wb") as fh:
            fh.write(result)
    except OSError:
        # Read-only output filesystem: exit 0 regardless.
        pass


if __name__ == "__main__":
    main()

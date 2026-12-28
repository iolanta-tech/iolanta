"""Render binary files as colored bytes."""

from itertools import batched
from pathlib import Path

_BYTES_PER_LINE = 16
_MAX_BYTE = 255
_MAX_HUE = 300


def _byte_span(byte: int) -> str:
    """Render one byte with a hue that depends on its value."""
    hue = int(byte / _MAX_BYTE * _MAX_HUE)
    return f'<span style="color:hsl({hue}deg,70%,72%)">{byte:02x}</span>'


def colored_bytes(path: Path) -> str:
    """Render binary file bytes as colored HTML spans, one color per byte value."""
    spans = [_byte_span(byte) for byte in path.read_bytes()]
    lines = [" ".join(line) for line in batched(spans, _BYTES_PER_LINE)]
    body = "\n".join(lines)
    return f'<pre style="line-height:1.8;font-size:0.85em;overflow-x:auto">{body}</pre>'

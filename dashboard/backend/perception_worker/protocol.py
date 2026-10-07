"""Framing between the dashboard backend and its perception worker process.

One message = a 4-byte big-endian length, a UTF-8 JSON header of that length,
then the binary blobs the header lists (``"blobs": [len, ...]``) back to back.
Frames go to the worker this way; results (with JPEGs) come back the same way.
Pure standard library: the backend imports this module, never the worker's
image stack.
"""

from __future__ import annotations

import json
import struct
from typing import Any, BinaryIO, Callable, Optional

HEADER = struct.Struct(">I")
# A header larger than this is a broken stream, not a message.
MAX_HEADER = 4 * 1024 * 1024


class ProtocolError(RuntimeError):
    """The stream broke (peer gone, or bytes that are not a message)."""


def encode(header: dict[str, Any], blobs: tuple[bytes, ...] | list[bytes] = ()) -> bytes:
    head = json.dumps({**header, "blobs": [len(b) for b in blobs]}, separators=(",", ":")).encode()
    return HEADER.pack(len(head)) + head + b"".join(blobs)


def write_message(out: BinaryIO, header: dict[str, Any], blobs: tuple[bytes, ...] | list[bytes] = ()) -> None:
    out.write(encode(header, blobs))
    out.flush()


def read_message(read: Callable[[int], bytes]) -> tuple[dict[str, Any], list[bytes]]:
    """One message; ``read(n)`` returns exactly n bytes or raises ProtocolError."""
    (size,) = HEADER.unpack(read(HEADER.size))
    if size > MAX_HEADER:
        raise ProtocolError(f"message header of {size} bytes")
    try:
        header = json.loads(read(size))
    except ValueError as exc:
        raise ProtocolError(f"message header is not JSON: {exc}") from exc
    if not isinstance(header, dict):
        raise ProtocolError("message header is not an object")
    blobs = [read(int(n)) for n in header.pop("blobs", [])]
    return header, blobs


def stream_reader(stream: BinaryIO) -> Callable[[int], bytes]:
    """``read(n)`` over a blocking binary stream."""

    def read(n: int) -> bytes:
        chunks: list[bytes] = []
        left = n
        while left:
            chunk: Optional[bytes] = stream.read(left)
            if not chunk:
                raise ProtocolError("stream closed")
            chunks.append(chunk)
            left -= len(chunk)
        return b"".join(chunks)

    return read

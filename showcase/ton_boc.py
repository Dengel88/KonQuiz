"""Zero-dependency TVM Bag-of-Cells (BoC) text comment serializer with CRC-32C.

Encodes a UTF-8 memo into a canonical single-cell TVM `serialized_boc#b5ee9c72`
payload accepted by TON Connect 2.0 (`tonConnectUI.sendTransaction`) without
pulling `@ton/core` or `pytoniq`.
"""

from __future__ import annotations

import base64


def _crc32c(data: bytes) -> bytes:
    crc = 0xFFFFFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = (crc >> 1) ^ 0x82F63B78 if (crc & 1) else (crc >> 1)
    return (crc ^ 0xFFFFFFFF).to_bytes(4, "little")


def encode_comment_boc(comment: str) -> str:
    """Pack a UTF-8 text comment (up to 118 bytes) into a base64 TVM BoC."""
    if not comment:
        # Canonical empty cell vector from TON docs
        cell = b"\x00\x00"
    else:
        payload = b"\x00\x00\x00\x00" + comment.encode("utf-8")[:118]
        cell = bytes([0x00, len(payload) * 2]) + payload
    raw = bytes([0xB5, 0xEE, 0x9C, 0x72, 0x41, 0x01, 0x01, 0x01, 0x00, len(cell), 0x00]) + cell
    return base64.b64encode(raw + _crc32c(raw)).decode("ascii")


if __name__ == "__main__":
    assert encode_comment_boc("") == "te6cckEBAQEAAgAAAEysuc0="
    sample = encode_comment_boc("kq:buy:777:grail:demo01")
    print("Empty cell vector OK: te6cckEBAQEAAgAAAEysuc0=")
    print("Sample TON Connect payload:", sample)

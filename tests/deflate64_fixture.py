"""Create independent method-9 fixtures with the LGPL inflate64 encoder."""
from pathlib import Path
import binascii
import struct

from inflate64 import Deflater


def write_archive(path: Path, entries: dict[str, bytes]) -> Path:
    local = bytearray()
    central = bytearray()
    for name, data in entries.items():
        filename = name.encode("ascii")
        compressor = Deflater()
        compressed = compressor.deflate(data) + compressor.flush()
        crc = binascii.crc32(data) & 0xFFFFFFFF
        offset = len(local)
        local += struct.pack("<IHHHHHIIIHH", 0x04034B50, 21, 0, 9, 0, 0, crc, len(compressed), len(data), len(filename), 0)
        local += filename + compressed
        central += struct.pack("<IHHHHHHIIIHHHHHII", 0x02014B50, 21, 21, 0, 9, 0, 0, crc, len(compressed), len(data), len(filename), 0, 0, 0, 0, 0, offset)
        central += filename
    trailer = struct.pack("<IHHHHIIH", 0x06054B50, 0, 0, len(entries), len(entries), len(central), len(local), 0)
    path.write_bytes(local + central + trailer)
    return path

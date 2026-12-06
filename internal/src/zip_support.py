from __future__ import annotations

import zipfile


class _Deflate64Reader:
    """Adapt the licensed inflate64 decoder to ZipExtFile's reader interface."""

    def __init__(self) -> None:
        from inflate64 import Inflater
        self._inflater = Inflater()

    @property
    def eof(self) -> bool:
        return self._inflater.eof

    def decompress(self, data: bytes) -> bytes:
        return self._inflater.inflate(data)


def enable_extended_zip_support() -> None:
    """Read method-9 ZIP entries without changing other compression methods.

    This adapter was independently implemented for Image Drop from Python's
    ZipExtFile interface and inflate64's documented API. No zipfile64 code is used.
    Image Drop extracts archives; it does not offer Deflate64 archive creation.
    """
    if getattr(zipfile, "_image_drop_deflate64_reader", False):
        return
    from inflate64 import Inflater  # noqa: F401 - fail clearly if support is missing

    original = zipfile._get_decompressor

    def get_decompressor(compress_type: int):
        if compress_type == 9:
            return _Deflate64Reader()
        return original(compress_type)

    zipfile._get_decompressor = get_decompressor
    zipfile._image_drop_deflate64_reader = True

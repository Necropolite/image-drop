from pathlib import Path
import random
import tempfile
import unittest
import zipfile

from zip_support import enable_extended_zip_support
from tests.deflate64_fixture import write_archive


class Deflate64CompatibilityTests(unittest.TestCase):
    def test_streaming_read_and_seek_preserve_bytes(self) -> None:
        data = random.Random(42).randbytes(300000) + b"compressible content" * 50000
        enable_extended_zip_support()
        with tempfile.TemporaryDirectory() as temp:
            path = write_archive(Path(temp)/"archive.zip", {"picture.bin": data})
            with zipfile.ZipFile(path) as archive:
                with archive.open("picture.bin") as member:
                    self.assertEqual(member.read(13), data[:13])
                    self.assertEqual(member.read(70000), data[13:70013])
                    member.seek(7)
                    self.assertEqual(member.read(), data[7:])

    def test_standard_zip_methods_still_work_after_repeated_setup(self) -> None:
        enable_extended_zip_support()
        enable_extended_zip_support()
        with tempfile.TemporaryDirectory() as temp:
            for method in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED, zipfile.ZIP_BZIP2, zipfile.ZIP_LZMA):
                path = Path(temp)/f"archive-{method}.zip"
                with zipfile.ZipFile(path, "w", compression=method) as archive:
                    archive.writestr("picture.bin", b"unchanged bytes" * 1000)
                with zipfile.ZipFile(path) as archive:
                    self.assertEqual(archive.read("picture.bin"), b"unchanged bytes" * 1000)

    def test_crc_mismatch_is_rejected(self) -> None:
        enable_extended_zip_support()
        with tempfile.TemporaryDirectory() as temp:
            path = write_archive(Path(temp)/"archive.zip", {"picture.bin": b"picture data"})
            data = bytearray(path.read_bytes())
            start = data.index(b"PK\x01\x02")
            data[start+16:start+20] = b"\0\0\0\0"
            path.write_bytes(data)
            with zipfile.ZipFile(path) as archive:
                with self.assertRaises(zipfile.BadZipFile):
                    archive.read("picture.bin")

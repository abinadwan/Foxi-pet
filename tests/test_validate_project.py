import struct
import tempfile
import unittest
import zipfile
import zlib
from pathlib import Path

from scripts.validate_project import PNG_SIGNATURE, archive_entries, validate_png


def chunk(kind, payload):
    return (struct.pack(">I", len(payload)) + kind + payload
            + struct.pack(">I", zlib.crc32(kind + payload)))


def sprite(alpha=(0, 255), filter_mode=0):
    # Two pixels; for Sub filter the second pixel's alpha is relative to the first.
    row = bytes([filter_mode, 0, 0, 0, alpha[0], 0, 0, 0, alpha[1]])
    return (PNG_SIGNATURE + chunk(b"IHDR", struct.pack(">IIBBBBB", 2, 1, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(row)) + chunk(b"IEND", b""))


class ValidationTests(unittest.TestCase):
    def test_valid_sprite(self):
        validate_png(sprite(), (2, 1))

    def test_sub_filtered_sprite(self):
        validate_png(sprite(filter_mode=1), (2, 1))

    def test_wrong_dimensions(self):
        with self.assertRaisesRegex(ValueError, "dimensions"):
            validate_png(sprite(), (3, 1))

    def test_fully_opaque(self):
        with self.assertRaisesRegex(ValueError, "transparent"):
            validate_png(sprite((255, 255)), (2, 1))

    def test_corrupt_crc(self):
        data = bytearray(sprite())
        data[-1] ^= 1
        with self.assertRaisesRegex(ValueError, "CRC"):
            validate_png(bytes(data), (2, 1))

    def test_unsafe_archive(self):
        with tempfile.TemporaryDirectory() as temp:
            archive = Path(temp) / "test.zip"
            with zipfile.ZipFile(archive, "w") as z:
                z.writestr("../escape", b"bad")
            with self.assertRaisesRegex(ValueError, "Unsafe"):
                archive_entries(archive)

    def test_archive_matches_extracted(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            archive = root / "test.zip"
            with zipfile.ZipFile(archive, "w") as z:
                z.writestr("asset.txt", b"abc")
            target = root / "extracted" / "test" / "asset.txt"
            target.parent.mkdir(parents=True)
            target.write_bytes(b"abc")
            self.assertEqual(archive_entries(archive), (3, 1))
            target.write_bytes(b"xyz")
            with self.assertRaisesRegex(ValueError, "content mismatch"):
                archive_entries(archive)


if __name__ == "__main__":
    unittest.main()

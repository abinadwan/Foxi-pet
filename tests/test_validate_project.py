import struct
import tempfile
import unittest
import hashlib
import json
import zlib
from pathlib import Path

from scripts.validate_project import PNG_SIGNATURE, validate_sources, validate_png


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

    def test_source_inventory(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            target = root / "extracted/test/asset.txt"
            target.parent.mkdir(parents=True)
            target.write_bytes(b"abc")
            (root / "docs").mkdir()
            inventory = {"format": "git-blob-sha1", "files": [{
                "path": "extracted/test/asset.txt", "size": 3,
                "sha": hashlib.sha1(b"blob 3" + bytes([0]) + b"abc").hexdigest()}]}
            (root / "docs/source-inventory.json").write_text(json.dumps(inventory))
            validate_sources(root)
            target.write_bytes(b"xyz")
            with self.assertRaisesRegex(ValueError, "content mismatch"):
                validate_sources(root)
            target.unlink()
            with self.assertRaisesRegex(ValueError, "Missing source"):
                validate_sources(root)

    def test_unsafe_source(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "docs").mkdir()
            inventory = {"format": "git-blob-sha1", "files": [
                {"path": "extracted/../escape", "size": 0, "sha": ""}]}
            (root / "docs/source-inventory.json").write_text(json.dumps(inventory))
            with self.assertRaisesRegex(ValueError, "Unsafe"):
                validate_sources(root)


if __name__ == "__main__":
    unittest.main()

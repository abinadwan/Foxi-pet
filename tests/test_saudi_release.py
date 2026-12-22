"""Pin the separately published Saudi v2.0.0 asset without changing the classic edition."""
import hashlib
import json
import unittest
from pathlib import Path

from scripts.validate_project import validate_png


class SaudiReleaseTests(unittest.TestCase):
    def test_saudi_release_identity(self):
        root = Path(__file__).resolve().parents[1] / "editions/saudi-v2.0.0"
        name = "foxi-saudi-v2.0.0.png"
        data = (root / name).read_bytes()
        expected = "da71275db2e4a49d36fde42a7f0b6a3d2b42bf245b2fd6fa70d8f14227893e70"
        self.assertEqual(len(data), 2098113)
        self.assertEqual(hashlib.sha256(data).hexdigest(), expected)
        self.assertEqual((root / "SHA256SUMS.txt").read_text().split(), [expected, name])
        validate_png(data)
        quality = json.loads((root / "QUALITY.json").read_text())
        self.assertTrue(quality["ok"])
        self.assertEqual(quality["sha256"], expected)
        self.assertEqual(quality["encoded_bytes"], len(data))
        self.assertEqual(quality["errors"], [])
        pets = json.loads((root / "PETS-VALIDATION.json").read_text())
        self.assertTrue(pets["valid"])
        self.assertEqual(pets["file_size_bytes"], len(data))
        self.assertEqual((pets["width"], pets["height"], pets["sprite_version"]), (1536, 2288, 2))
        self.assertEqual(pets["frames_per_row"], [6, 8, 8, 4, 5, 8, 6, 6, 6, 8, 8])
        self.assertEqual(pets["errors"], [])

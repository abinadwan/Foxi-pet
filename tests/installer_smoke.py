"""Local-source installer tests; no app or network."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPRITE = ROOT / "mudaqqiq-v2.png"
SHA256 = "88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee"

def install(home, source):
    env = dict(os.environ, CODEX_HOME=str(home))
    if sys.platform == "win32":
        # The CI parent shell is PowerShell 7. Let Windows PowerShell 5.1
        # construct its own module search path instead of inheriting it.
        env.pop("PSModulePath", None)
        command = ["powershell.exe", "-NoProfile", "-NonInteractive", "-File",
                   str(ROOT / "scripts/install-windows.ps1"), "-SpritePath", str(source)]
    else:
        command = ["bash", str(ROOT / "scripts/install-macos.sh"), str(source)]
    return subprocess.run(command, env=env, capture_output=True, text=True, timeout=60)

class InstallerSmoke(unittest.TestCase):
    def test_install_and_refuse_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory) / "codex home"
            result = install(home, SPRITE)
            self.assertEqual(result.returncode, 0, result.stderr)
            pet = home / "pets/mudaqqiq"
            sprite = pet / "spritesheet.png"
            manifest = pet / "pet.json"
            self.assertEqual(hashlib.sha256(sprite.read_bytes()).hexdigest(), SHA256)
            self.assertEqual(json.loads(manifest.read_text(encoding="ascii")), {
                "id": "mudaqqiq", "displayName": "Foxi",
                "description": "Curious little fox companion for ChatGPT Work by ABINADWAN",
                "spriteVersionNumber": 2, "spritesheetPath": "spritesheet.png"})
            manifest.write_text("preserve existing manifest", encoding="ascii")
            repeated = install(home, SPRITE)
            self.assertNotEqual(repeated.returncode, 0)
            self.assertIn("Already exists:", repeated.stderr)
            self.assertEqual(manifest.read_text(encoding="ascii"), "preserve existing manifest")
            self.assertEqual(hashlib.sha256(sprite.read_bytes()).hexdigest(), SHA256)

    def test_bad_checksum(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory) / "codex"
            bad = Path(directory) / "bad.png"
            bad.write_bytes(b"not the approved sprite")
            rejected = install(home, bad)
            self.assertNotEqual(rejected.returncode, 0)
            self.assertIn("Sprite checksum mismatch", rejected.stderr)
            self.assertFalse((home / "pets/mudaqqiq").exists())

if __name__ == "__main__":
    unittest.main()

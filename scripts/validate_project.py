"""Read-only checks for the published V2 sprite and archived project materials."""
import hashlib
import json
import struct
import sys
import zlib
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1536, 2288)
EXPECTED_HASH = "88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee"
MANIFEST = "extracted/mudaqqiq-project-06/work/pets/mudaqqiq/qa/extended-manifest.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def paeth(a, b, c):
    p = a + b - c
    pa, pb, pc = abs(p-a), abs(p-b), abs(p-c)
    return a if pa <= pb and pa <= pc else b if pb <= pc else c


def validate_png(data, expected_size=EXPECTED_SIZE):
    require(data.startswith(PNG_SIGNATURE), "Not a PNG")
    pos = len(PNG_SIGNATURE)
    header = None
    compressed = bytearray()
    ended = False
    while pos < len(data):
        require(pos + 12 <= len(data), "Truncated PNG chunk")
        length, kind = struct.unpack_from(">I4s", data, pos)
        end = pos + 12 + length
        require(end <= len(data), "Truncated PNG data")
        payload = data[pos+8:pos+8+length]
        crc, = struct.unpack_from(">I", data, pos+8+length)
        require(zlib.crc32(kind + payload) == crc, "PNG chunk CRC mismatch")
        if header is None:
            require(kind == b"IHDR" and length == 13, "Missing PNG header")
            header = struct.unpack(">IIBBBBB", payload)
            require(header[:2] == expected_size, "Incorrect sprite dimensions")
            require(header[2:] == (8, 6, 0, 0, 0),
                    "Expected non-interlaced 8-bit RGBA PNG")
        elif kind == b"IHDR":
            raise ValueError("Duplicate PNG header")
        elif kind == b"IDAT":
            compressed.extend(payload)
        elif kind == b"IEND":
            require(length == 0 and end == len(data), "Invalid PNG end")
            ended = True
            break
        pos = end
    require(ended and compressed and header, "Incomplete PNG")
    width, height = header[:2]
    stride = width * 4 + 1
    decoder = zlib.decompressobj()
    raw = decoder.decompress(compressed, stride * height + 1)
    require(len(raw) == stride * height and decoder.eof and not decoder.unused_data
            and not decoder.unconsumed_tail, "Invalid PNG pixel stream")
    # PNG predictors operate on corresponding channels. Reconstruct the alpha
    # channel only, using the previous row and previous pixel's alpha.
    previous = bytearray(width)
    transparent = opaque = False
    for y in range(height):
        row = raw[y*stride:(y+1)*stride]
        mode = row[0]
        require(mode <= 4, "Invalid PNG filter")
        current = bytearray(width)
        for x, value in enumerate(row[4::4]):
            a = current[x-1] if x else 0
            b = previous[x]
            c = previous[x-1] if x else 0
            predictor = (0, a, b, (a+b)//2, paeth(a,b,c))[mode]
            alpha = (value + predictor) & 255
            current[x] = alpha
            transparent |= alpha == 0
            opaque |= alpha == 255
        previous = current
    require(transparent and opaque, "Expected transparent and opaque pixels")


def validate_sprite(root):
    data = (root / "foxi-v2.png").read_bytes()
    require(len(data) <= 20 * 1024 * 1024, "Sprite exceeds documented upload limit")
    validate_png(data)
    digest = hashlib.sha256(data).hexdigest()
    report = json.loads((root / "mudaqqiq-quality.json").read_text(encoding="utf-8"))
    require(digest == EXPECTED_HASH == report["sha256"], "Sprite checksum mismatch")
    require(report["encoded_bytes"] == len(data), "Report size mismatch")
    require(report["ok"] is True and report["errors"] == [], "Quality report records failure")
    require(report["atlas"] == "foxi-v2.png", "Report must use portable asset path")
    print(f"V2 sprite: {len(data)} bytes, SHA-256 {digest}")
    print(f"Historical visual QA warnings: {len(report['warnings'])}")


def validate_manifest(root):
    m = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    layout = m["spritesheetLayout"]
    for key, value in {"columns": 8, "rows": 11, "cellWidth": 192,
                       "cellHeight": 208, "lookDirectionCount": 16}.items():
        require(layout[key] == value, f"Incorrect manifest {key}")
    require(layout["neutralLookFrame"] == {"rowIndex": 0, "columnIndex": 0},
            "Incorrect neutral look frame")
    require((layout["columns"] * layout["cellWidth"],
             layout["rows"] * layout["cellHeight"]) == EXPECTED_SIZE, "Layout size mismatch")
    expected = [(i * 22.5, 9 + i//8, i % 8) for i in range(16)]
    observed = [(x["degrees"], x["rowIndex"], x["columnIndex"]) for x in m["lookDirections"]]
    require(observed == expected, "Incorrect direction mapping")


def validate_sources(root):
    manifest = json.loads((root / "docs/source-inventory.json").read_text(encoding="utf-8"))
    require(manifest["format"] == "git-blob-sha1", "Invalid inventory format")
    expected = set()
    for entry in manifest["files"]:
        name = entry["path"]
        parts = PurePosixPath(name).parts
        require(parts and parts[0] == "extracted" and len(parts) > 1
                and not PurePosixPath(name).is_absolute()
                and all(p not in ("..", ".git") and ":" not in p and chr(92) not in p for p in parts),
                "Unsafe source path")
        require(name not in expected, "Duplicate source path")
        expected.add(name)
        path = root.joinpath(*parts)
        require(path.is_file() and not path.is_symlink(), f"Missing source: {name}")
        data = path.read_bytes()
        require(len(data) == entry["size"], f"Source size mismatch: {name}")
        digest = hashlib.sha1(f"blob {len(data)}".encode("ascii") + bytes([0]) + data).hexdigest()
        require(digest == entry["sha"], f"Source content mismatch: {name}")
    actual = {p.relative_to(root).as_posix() for p in (root / "extracted").rglob("*") if p.is_file() or p.is_symlink()}
    require(actual == expected, "Unexpected source files")
    print(f"Preserved source files verified: {len(expected)}")


def main():
    validate_sprite(ROOT)
    validate_manifest(ROOT)
    validate_sources(ROOT)
    print("Structural validation passed; live client and visual acceptance are separate.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, struct.error, zlib.error) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        sys.exit(1)

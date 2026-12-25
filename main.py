"""Proud of the crime scene — write the one-image entry to ``entry.png``.

A proud cat, an obvious crime scene, and not a single word: that is
the whole entry for a make.fun bounty. The PNG is stored
base64-encoded in ``image.b64`` next to this script so the repo stays
text-friendly; :func:`main` decodes it, checks the PNG signature,
dimensions and file size, and only then writes the entry out.

Output goes to ``/output/entry.png`` when that directory is writable
(the location the bounty runner expects). If ``/output`` is unavailable
— for example when running locally — it falls back to
``./output/entry.png`` relative to the current working directory.
"""

import base64
import binascii
import struct
import sys
from pathlib import Path

TITLE = "Proud of the crime scene"
MAX_DIMENSION = 1024
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
ENTRY_FILENAME = "entry.png"
SOURCE_FILENAME = "image.b64"

__all__ = ["TITLE", "MAX_DIMENSION", "MAX_BYTES", "main"]


def _load_image() -> bytes:
    """Decode ``image.b64`` beside this script and return the PNG bytes."""
    source = Path(__file__).resolve().parent / SOURCE_FILENAME
    try:
        encoded = source.read_text(encoding="ascii").strip()
    except OSError as exc:
        raise ValueError(f"cannot read {SOURCE_FILENAME}: {exc}") from exc
    try:
        return base64.b64decode(encoded, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError(f"{SOURCE_FILENAME} is not valid base64: {exc}") from exc


def _validate(data: bytes) -> tuple[int, int]:
    """Check PNG signature, IHDR dimensions and size; return (width, height)."""
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("decoded data does not start with the PNG signature")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry must be at most {MAX_BYTES} bytes, got {len(data)}")
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("PNG is missing its IHDR chunk")
    if not data.endswith(b"IEND\xaeB`\x82"):
        raise ValueError("PNG is truncated (missing its IEND chunk)")
    width, height = struct.unpack(">II", data[16:24])
    if not (1 <= width <= MAX_DIMENSION and 1 <= height <= MAX_DIMENSION):
        raise ValueError(
            f"entry must fit within {MAX_DIMENSION}x{MAX_DIMENSION}, got {width}x{height}"
        )
    return width, height


def _write_entry(data: bytes, output_dir: Path) -> Path:
    """Create *output_dir* if needed, write the entry there, return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    entry_path.write_bytes(data)
    return entry_path


def main() -> int:
    """Decode, validate and write the entry; return a process exit code."""
    try:
        data = _load_image()
        width, height = _validate(data)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        entry_path = _write_entry(data, Path("/output"))
    except OSError:
        # /output is unavailable or not writable; fall back to ./output.
        entry_path = _write_entry(data, Path.cwd() / "output")
    print(f"{TITLE}: wrote {entry_path} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

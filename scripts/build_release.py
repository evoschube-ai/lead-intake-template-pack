#!/usr/bin/env python3
"""Build a deterministic ZIP for the free Lead Intake Starter release."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "sample"
OUTPUT = ROOT / "dist" / "lead-intake-starter-v1.0.0.zip"
FILES = ("README.md", "lead-intake-board.csv", "first-reply-templates.md", "SETUP.md")


def main() -> int:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(OUTPUT, "w", ZIP_DEFLATED) as archive:
        for name in FILES:
            source = SAMPLE / name
            info = ZipInfo(f"lead-intake-starter/{name}", date_time=(2026, 7, 13, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, source.read_bytes())
    print(OUTPUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

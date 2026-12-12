#!/usr/bin/env python3
"""Build reproducible installable ZIP files for the BrightClean WordPress theme and plugin."""

from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
CONVERSION = ROOT / "wordpress-conversion"
DIST = CONVERSION / "dist"
SOURCES = (
    CONVERSION / "brightclean-wp-theme",
    CONVERSION / "brightclean-backend-console",
)
FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def package_directory(source: Path) -> Path:
    if not source.is_dir():
        raise FileNotFoundError(f"Missing WordPress package source: {source}")

    DIST.mkdir(parents=True, exist_ok=True)
    destination = DIST / f"{source.name}.zip"
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(item for item in source.rglob("*") if item.is_file()):
            relative = path.relative_to(source.parent).as_posix()
            info = zipfile.ZipInfo(relative, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())

    with zipfile.ZipFile(destination) as archive:
        invalid = archive.testzip()
        if invalid is not None:
            raise RuntimeError(f"Corrupt member in {destination}: {invalid}")
    return destination


def main() -> None:
    for source in SOURCES:
        print(package_directory(source))


if __name__ == "__main__":
    main()

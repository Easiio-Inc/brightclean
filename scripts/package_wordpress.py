#!/usr/bin/env python3
"""Build installable BrightClean WordPress theme and plugin ZIP files."""

from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
WP_ROOT = ROOT / "wordpress-conversion"
DIST = WP_ROOT / "dist"
PACKAGES = (
    (WP_ROOT / "brightclean-wp-theme", DIST / "brightclean-wp-theme.zip"),
    (WP_ROOT / "brightclean-backend-console", DIST / "brightclean-backend-console.zip"),
)


def package(source: Path, destination: Path) -> None:
    if not source.is_dir():
        raise SystemExit(f"Missing package source: {source}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(source.rglob("*")):
            if path.is_file():
                name = path.relative_to(source.parent).as_posix()
                info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.create_system = 3
                info.external_attr = (0o644 & 0xFFFF) << 16
                archive.writestr(info, path.read_bytes())
    with zipfile.ZipFile(destination) as archive:
        broken = archive.testzip()
        if broken:
            raise SystemExit(f"Corrupt ZIP member in {destination}: {broken}")
        if not archive.namelist():
            raise SystemExit(f"Package is empty: {destination}")
    print(f"Built {destination.relative_to(ROOT)}")


if __name__ == "__main__":
    for package_source, package_destination in PACKAGES:
        package(package_source, package_destination)

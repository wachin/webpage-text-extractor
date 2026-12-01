#!/usr/bin/env python3
"""
make_icons.py — Generate the raster icons used by the portable packages.

The source of truth is ``icons/webpage-text-extractor.svg``. This script reads
it with Qt (no external tool needed) and writes:

* ``icons/png/webpage-text-extractor_{16,24,32,48,64,128,256,512}.png``
  used by the AppImage (``.DirIcon``, hicolor icon themes).
* ``icons/ico/webpage-text-extractor.ico``
  a multi-resolution Windows icon used by Nuitka (``--windows-icon-from-ico``).

Run it from the repository root::

    python tools/make_icons.py

Requires PyQt6 (already a dependency of the GUI). The generated files are
committed, so end users and the AppImage build do not need to run this script.
"""

from __future__ import annotations

import sys
from pathlib import Path

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QGuiApplication, QImage, QPainter
from PyQt6.QtSvg import QSvgRenderer

REPO_ROOT = Path(__file__).resolve().parent.parent
SVG_PATH = REPO_ROOT / "icons" / "webpage-text-extractor.svg"
PNG_DIR = REPO_ROOT / "icons" / "png"
ICO_PATH = REPO_ROOT / "icons" / "ico" / "webpage-text-extractor.ico"

PNG_SIZES = (16, 24, 32, 48, 64, 128, 256, 512)
ICO_SIZES = (16, 24, 32, 48, 64, 128, 256)


def render(size: int, image_format: QImage.Format) -> QImage:
    """Render the SVG at `size` pixels into a square QImage."""
    renderer = QSvgRenderer(str(SVG_PATH))
    if not renderer.isValid():
        raise SystemExit(f"Cannot read the SVG icon: {SVG_PATH}")

    image = QImage(QSize(size, size), image_format)
    image.fill(Qt.GlobalColor.transparent)
    painter = QPainter(image)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    renderer.render(painter)
    painter.end()
    return image


def write_pngs() -> None:
    PNG_DIR.mkdir(parents=True, exist_ok=True)
    for size in PNG_SIZES:
        image = render(size, QImage.Format.Format_ARGB32)
        target = PNG_DIR / f"webpage-text-extractor_{size}.png"
        if not image.save(str(target), "PNG"):
            raise SystemExit(f"Cannot write {target}")
        print(f"wrote {target.relative_to(REPO_ROOT)}")


def write_ico() -> None:
    """Write a multi-resolution .ico file.

    QImage.save(..., "ICO") only stores one resolution, so the PNG images are
    packed manually: the ICO directory is written by hand and the payload of
    every entry is a PNG stream (supported by Windows Vista and newer, and
    accepted by Nuitka).
    """
    ICO_PATH.parent.mkdir(parents=True, exist_ok=True)

    payloads: list[tuple[int, bytes]] = []
    for size in ICO_SIZES:
        image = render(size, QImage.Format.Format_ARGB32)
        png_path = PNG_DIR / f"_tmp_{size}.png"
        if not image.save(str(png_path), "PNG"):
            raise SystemExit(f"Cannot render the {size}px icon")
        payloads.append((size, png_path.read_bytes()))
        png_path.unlink(missing_ok=True)

    header = bytearray()
    header += (0).to_bytes(2, "little")  # reserved
    header += (1).to_bytes(2, "little")  # 1 = icon
    header += len(payloads).to_bytes(2, "little")  # image count

    offset = 6 + 16 * len(payloads)
    directory = bytearray()
    for size, png in payloads:
        directory += bytes([size % 256, size % 256, 0, 0])
        directory += (1).to_bytes(2, "little")  # color planes
        directory += (32).to_bytes(2, "little")  # bits per pixel
        directory += len(png).to_bytes(4, "little")
        directory += offset.to_bytes(4, "little")
        offset += len(png)

    ICO_PATH.write_bytes(bytes(header + directory) + b"".join(
        png for _size, png in payloads
    ))
    print(f"wrote {ICO_PATH.relative_to(REPO_ROOT)}")


def main() -> int:
    # A QGuiApplication is required before painting any QImage.
    app = QGuiApplication([])
    write_pngs()
    write_ico()
    print("Done.")
    return 0 if app is not None else 0


if __name__ == "__main__":
    sys.exit(main())

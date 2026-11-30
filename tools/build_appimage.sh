#!/usr/bin/env bash
#
# build_appimage.sh — Build the portable AppImage that wraps extract_text_gui.py.
#
# Only the GUI is packaged. extract_text.py and extract_text_simple.py are
# meant to be run from a terminal (`python extract_text.py ...`) and use just
# the standard library, so they are not part of any bundle.
#
# The AppImage is a single file that runs on any modern Linux without
# installing Python: it carries its own Python runtime, PyQt6, the icon and
# the interface translations. The user copies it to any folder, makes it
# executable and runs it from there.
#
# The program writes its configuration file (webpage-text-extractor.ini)
# next to the .AppImage file, in the folder where the user put it, so the
# preferences travel with the file.
#
# Usage (from the repository root):
#   bash tools/build_appimage.sh
#
# Requirements (on the build machine):
#   - Python 3.8+ with PyQt6
#   - Nuitka:        pip install -r requirements-build.txt
#   - appimagetool:  https://github.com/AppImage/AppImageKit/releases
#   - desktop-file-utils (optional, to validate the .desktop file)
#
# The result is written to dist/.

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

PYTHON="${PYTHON:-python3}"
DIST_DIR="$REPO_ROOT/dist"
BUILD_DIR="$REPO_ROOT/build/appimage"
NUITKA_DIR="$BUILD_DIR/nuitka"
APPDIR="$BUILD_DIR/AppDir"
APP_NAME="webpage-text-extractor"
ICON_256="$REPO_ROOT/icons/png/webpage-text-extractor_256.png"
APPIMAGETOOL_FILE="$DIST_DIR/$APP_NAME-x86_64.AppImage"

command -v "$PYTHON" >/dev/null 2>&1 || {
    echo "Error: $PYTHON not found." >&2
    exit 1
}
command -v appimagetool >/dev/null 2>&1 || {
    echo "Error: appimagetool not found." >&2
    echo "Download it from https://github.com/AppImage/AppImageKit/releases" >&2
    exit 1
}

echo "==> Checking the icon files"
if [ ! -f "$ICON_256" ]; then
    echo "    Generating them with tools/make_icons.py ..."
    "$PYTHON" tools/make_icons.py
fi

echo "==> Preparing the build directories"
rm -rf "$BUILD_DIR"
mkdir -p "$APPDIR/usr/bin" \
         "$APPDIR/usr/share/applications" \
         "$APPDIR/usr/share/icons/hicolor/256x256/apps" \
         "$APPDIR/usr/share/icons/hicolor/scalable/apps" \
         "$DIST_DIR"
# Never let an AppImage from an earlier run be uploaded by the CI.
rm -f "$APPIMAGETOOL_FILE"

echo "==> Compiling the GUI with Nuitka (this takes a few minutes)"
# --remove-output deletes the .build/ folder but keeps .dist/, which is
# what we copy into the AppDir below.
"$PYTHON" -m nuitka \
    --standalone \
    --assume-yes-for-downloads \
    --enable-plugin=pyqt6 \
    --include-data-file="$ICON_256=icons/png/webpage-text-extractor_256.png" \
    --include-data-dir="$REPO_ROOT/translations=translations" \
    --output-dir="$NUITKA_DIR" \
    --output-filename="$APP_NAME" \
    --remove-output \
    extract_text_gui.py

echo "==> Filling the AppDir"
if [ ! -d "$NUITKA_DIR/extract_text_gui.dist" ]; then
    echo "Error: Nuitka produced no extract_text_gui.dist folder." >&2
    exit 1
fi
cp -a "$NUITKA_DIR/extract_text_gui.dist/." "$APPDIR/usr/bin/"
chmod +x "$APPDIR/usr/bin/$APP_NAME"

cp "$REPO_ROOT/packaging/appimage/AppRun" "$APPDIR/AppRun"
chmod +x "$APPDIR/AppRun"

cp "$REPO_ROOT/packaging/appimage/$APP_NAME.desktop" \
   "$APPDIR/usr/share/applications/$APP_NAME.desktop"
cp "$REPO_ROOT/packaging/appimage/$APP_NAME.desktop" "$APPDIR/$APP_NAME.desktop"

cp "$ICON_256" "$APPDIR/usr/share/icons/hicolor/256x256/apps/$APP_NAME.png"
cp "$REPO_ROOT/icons/webpage-text-extractor.svg" \
   "$APPDIR/usr/share/icons/hicolor/scalable/apps/$APP_NAME.svg"
cp "$ICON_256" "$APPDIR/$APP_NAME.png"
cp "$ICON_256" "$APPDIR/.DirIcon"

if command -v desktop-file-validate >/dev/null 2>&1; then
    echo "==> Validating the desktop file"
    desktop-file-validate "$APPDIR/usr/share/applications/$APP_NAME.desktop" \
        || echo "    (warnings above are not fatal)"
fi

echo "==> Building the AppImage"
# APPIMAGE_EXTRACT_AND_RUN lets appimagetool work without FUSE (CI, Docker).
APPIMAGE_EXTRACT_AND_RUN=1 appimagetool --no-appstream "$APPDIR" "$APPIMAGETOOL_FILE"
chmod +x "$APPIMAGETOOL_FILE"

echo
echo "Done: $APPIMAGETOOL_FILE"
echo "Copy it anywhere, make it executable (chmod +x) and run it."
echo "It creates webpage-text-extractor.ini next to itself."

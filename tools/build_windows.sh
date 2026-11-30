#!/usr/bin/env bash
#
# build_windows.sh — Build the portable single-file .exe with Nuitka.
#
# Only extract_text_gui.py is packaged. extract_text.py and
# extract_text_simple.py are meant to be run from PowerShell or cmd
# (`python extract_text.py ...`) and use just the standard library, so they
# are not part of any bundle.
#
# Nuitka compiles the Python code to C and links it with the C runtime, so
# the resulting executable is a real native program: unlike a PyInstaller
# bundle (which extracts a ZIP and runs Python code from it) it does not
# look like a self-extracting archive, and it is much less likely to be
# flagged as a false positive by antivirus engines such as VirusTotal.
#
# The .exe is fully portable: it embeds the icon and the translations, and
# it creates its configuration file (webpage-text-extractor.ini) next to
# itself, in the folder where the user puts it.
#
# Usage (from the repository root, in Git Bash or PowerShell):
#   bash tools/build_windows.sh
#
# Requirements:
#   - Python 3.8+ with PyQt6 and Nuitka:
#       pip install -r requirements-build.txt
#   - A C compiler. Nuitka downloads MinGW-w64 automatically on Windows
#     (it asks for permission the first time); Visual Studio Build Tools
#     work too and are faster.
#
# The result is written to dist/.

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

PYTHON="${PYTHON:-python}"
DIST_DIR="$REPO_ROOT/dist"
BUILD_DIR="$REPO_ROOT/build/windows"
APP_NAME="Webpage Text Extractor"
ICON_ICO="$REPO_ROOT/icons/ico/webpage-text-extractor.ico"
ICON_PNG="$REPO_ROOT/icons/png/webpage-text-extractor_256.png"

echo "==> Checking the icon files"
if [ ! -f "$ICON_ICO" ] || [ ! -f "$ICON_PNG" ]; then
    echo "    Generating them with tools/make_icons.py ..."
    "$PYTHON" tools/make_icons.py
fi

echo "==> Preparing the build directories"
rm -rf "$BUILD_DIR"
mkdir -p "$DIST_DIR" "$BUILD_DIR"
# Remove any .exe left by an earlier run, so a failed build can never be
# mistaken for a good one (the CI uploads whatever is in dist/).
rm -f "$DIST_DIR/webpage-text-extractor.exe"

echo "==> Compiling the GUI with Nuitka (this takes a few minutes)"
"$PYTHON" -m nuitka \
    --standalone \
    --onefile \
    --assume-yes-for-downloads \
    --enable-plugin=pyqt6 \
    --windows-console-mode=disable \
    --windows-icon-from-ico="$ICON_ICO" \
    --include-data-file="$ICON_PNG=icons/png/webpage-text-extractor_256.png" \
    --include-data-dir="$REPO_ROOT/translations=translations" \
    --output-dir="$BUILD_DIR" \
    --output-filename=webpage-text-extractor.exe \
    --company-name="Washington Indacochea Delgado" \
    --product-name="$APP_NAME" \
    --file-description="$APP_NAME" \
    --file-version=1.0.0 \
    --product-version=1.0.0 \
    --remove-output \
    extract_text_gui.py

echo "==> Copying the executable to dist/"
cp "$BUILD_DIR/webpage-text-extractor.exe" "$DIST_DIR/webpage-text-extractor.exe"

echo
echo "Done: $DIST_DIR/webpage-text-extractor.exe"
echo "Copy it anywhere: it creates webpage-text-extractor.ini next to itself."

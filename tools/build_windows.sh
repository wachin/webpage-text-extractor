#!/usr/bin/env bash
#
# build_windows.sh — Build the portable Windows bundle with Nuitka.
#
# Only extract_text_gui.py is packaged. extract_text.py and
# extract_text_simple.py are meant to be run from PowerShell or cmd
# (`python extract_text.py ...`) and use just the standard library, so they
# are not part of any bundle.
#
# The result is dist/webpage-text-extractor-portable.zip: unpack it anywhere
# and run the webpage-text-extractor.exe inside. It is portable in the sense
# that matters -- it keeps its configuration file next to itself, in the
# folder where the user puts it.
#
# ---------------------------------------------------------------------------
# Why the portable form is a ZIP and not a single self-extracting .exe
# ---------------------------------------------------------------------------
#
# The first version of this script used Nuitka's `--onefile` mode, which
# packs the whole application (the Python runtime, Qt, the plugins, the
# translations and the icon) into a single .exe that unpacks itself into
# %TEMP% when it runs. VirusTotal reported that file as malicious on 4 of
# the 65 engines that scanned it:
#
#     Blav Pro        W32.Malware.F318630D
#     Microsoft       Program:Win32/Wacapec.Cml
#     Elastic         Malicious (high confidence)
#     Symantec        ML.Attribute.HighConfidence
#
# These are heuristic false positives -- the program is a GUI that extracts
# text from text files -- but they are the kind of verdict that makes users
# hesitate to run something they just downloaded.
#
# The research in `8vo/pyqt6-packaging-research/` measured the alternatives
# on two other PyQt6 applications, same source, same PE metadata, unsigned,
# UPX disabled:
#
#     Nuitka --standalone payload in a portable ZIP   0 / 65
#     Nuitka --standalone (TBO)                       0 / 71
#     PyInstaller onedir                              3 / 73
#     PyInstaller onefile                             3 / 73
#     this project's --onefile build                  4 / 65
#
# A ZIP is never scored as an executable, so the portable download itself
# carries no verdict at all, and the program inside is an ordinary directory
# of native DLLs next to a native .exe -- the shape of most published
# Windows software.
#
# The properties borrowed from the clean builds in that research:
#
#   * `--standalone`, never `--onefile`        (the self-extracting shape)
#   * `--msvc=latest` on the runner            (the toolchain the clean
#                                               builds used)
#   * full PE version resource                 (company, product,
#                                               description, both versions,
#                                               copyright)
#   * no UPX                                   (Nuitka never uses it here)
#
# What this does NOT do: it is not packing, obfuscation or binary mutation,
# and none of those should be added. A code-signing certificate remains the
# durable answer for an unsigned binary.
#
# ---------------------------------------------------------------------------
#
# Usage (from the repository root, in Git Bash or PowerShell):
#   bash tools/build_windows.sh
#
# Requirements:
#   - Python 3.8+ with PyQt6 and Nuitka:
#       pip install -r requirements-build.txt
#   - A C compiler. Visual Studio Build Tools are used when available
#     (`--msvc=latest`); otherwise Nuitka downloads MinGW-w64 automatically
#     on Windows (it asks for permission the first time).
#
# The result is written to dist/.

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

PYTHON="${PYTHON:-python}"
DIST_DIR="$REPO_ROOT/dist"
BUILD_DIR="$REPO_ROOT/build/windows"
APP_DIR_NAME="webpage-text-extractor"
APP_NAME="Webpage Text Extractor"
VERSION="$(cat "$REPO_ROOT/VERSION" 2>/dev/null || echo 1.0.0)"
VERSION="${VERSION%%[[:space:]]*}"
# Nuitka requires a four-part numeric version for the version resource.
# "1.0.0" becomes "1.0.0.0"; a suffix such as "1.0.0.dev0" is dropped.
VERSION_NUMERIC="$(printf '%s' "$VERSION" | sed -E 's/^([0-9]+(\.[0-9]+)*).*/\1/')"
case "$VERSION_NUMERIC" in
    *.*.*.*) WINDOWS_VERSION="$VERSION_NUMERIC" ;;
    *.*.*)   WINDOWS_VERSION="$VERSION_NUMERIC.0" ;;
    *.*)     WINDOWS_VERSION="$VERSION_NUMERIC.0.0" ;;
    *)       WINDOWS_VERSION="$VERSION_NUMERIC.0.0.0" ;;
esac

ICON_ICO="$REPO_ROOT/icons/ico/webpage-text-extractor.ico"
ICON_PNG="$REPO_ROOT/icons/png/webpage-text-extractor_256.png"

echo "==> Checking the icon files"
if [ ! -f "$ICON_ICO" ] || [ ! -f "$ICON_PNG" ]; then
    echo "    Generating them with tools/make_icons.py ..."
    "$PYTHON" tools/make_icons.py
fi

echo "==> Preparing the build directories"
mkdir -p "$DIST_DIR" "$BUILD_DIR"
# Remove any artifact left by an earlier run, so a failed build can never be
# mistaken for a good one (the CI uploads whatever is in dist/).
rm -f "$DIST_DIR/webpage-text-extractor.exe" \
      "$DIST_DIR/webpage-text-extractor-portable.zip"

# MSVC is what the clean builds in the research used, and it is already on
# the GitHub Actions Windows runner. On a machine without it Nuitka falls
# back to MinGW-w64, which it downloads on demand.
NUITKA_CC=""
if command -v cl.exe >/dev/null 2>&1 || [ -n "${VISUALSTUDIOINSTALLDIR:-}" ]; then
    NUITKA_CC="--msvc=latest"
    echo "    Using the MSVC toolchain"
else
    echo "    Using the MinGW-w64 toolchain (Nuitka will download it if needed)"
fi

echo "==> Compiling the GUI with Nuitka (this takes a few minutes)"
# --standalone, NOT --onefile: a self-extracting single .exe is the shape
# that the antivirus engines flag. See the header of this script.
# shellcheck disable=SC2086
"$PYTHON" -m nuitka \
    --standalone \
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
    --file-version="$WINDOWS_VERSION" \
    --product-version="$WINDOWS_VERSION" \
    --copyright="Copyright (c) 2026 Washington Indacochea Delgado" \
    $NUITKA_CC \
    --remove-output \
    extract_text_gui.py

# Nuitka writes the standalone program to <output-dir>/extract_text_gui.dist/
PAYLOAD_DIR="$BUILD_DIR/extract_text_gui.dist"
if [ ! -f "$PAYLOAD_DIR/webpage-text-extractor.exe" ]; then
    echo "ERROR: Nuitka did not produce the expected executable." >&2
    exit 1
fi

echo "==> Staging the portable folder"
STAGE_DIR="$BUILD_DIR/$APP_DIR_NAME"
# Only this script's own staging folder is removed; the Nuitka output above
# it is left alone.
rm -rf "$STAGE_DIR"
mkdir -p "$STAGE_DIR"
cp -a "$PAYLOAD_DIR/." "$STAGE_DIR/"
# The licence and the readme travel with the program, so an unpacked folder
# looks like a real distribution and not like a loose binary.
for extra in LICENSE README.md; do
    [ -f "$REPO_ROOT/$extra" ] && cp "$REPO_ROOT/$extra" "$STAGE_DIR/" || true
done
cp "$ICON_ICO" "$STAGE_DIR/" 2>/dev/null || true

echo "==> Building the portable ZIP"
PORTABLE_ZIP="$DIST_DIR/webpage-text-extractor-portable.zip"
rm -f "$PORTABLE_ZIP"
if command -v zip >/dev/null 2>&1; then
    (cd "$BUILD_DIR" && zip -q -r -9 "$PORTABLE_ZIP" "$APP_DIR_NAME")
else
    "$PYTHON" - "$STAGE_DIR" "$PORTABLE_ZIP" "$APP_DIR_NAME" <<'PYEOF'
import os
import sys
import zipfile

source, target, folder = sys.argv[1], sys.argv[2], sys.argv[3]
with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
    for current, _dirs, files in os.walk(source):
        for name in files:
            full = os.path.join(current, name)
            zf.write(full, os.path.join(folder, os.path.relpath(full, source)))
PYEOF
fi

echo
echo "Done: $PORTABLE_ZIP"
echo
echo "Unpack it anywhere and run webpage-text-extractor.exe inside."
echo "It creates webpage-text-extractor.ini next to itself, in the folder"
echo "where you unpacked it."

#!/usr/bin/env python3
"""
extract_text_gui.py — Graphical user interface (PyQt6) for
repo2txt.

Extracts the content of every text file inside a folder (for example a web
page saved with "Ctrl + S" in Chrome) and concatenates it into a single .txt
report ready to send to an AI agent.

Features
--------
* Tab "Extraction": selectors for the input folder, the output folder and the
  output file name, plus a progress bar and the execution log.
* Tab "Exclusions": 18 selectors to exclude directories or files; they can
  be filled in bulk with "Add multiple folders..." and hidden entries
  (.git, .venv, ...) can be revealed with "Show hidden files and folders".
* Tab "Extension filter": rules by extension or exact file name, with three
  actions (extract, mention only, ignore).
* Tab "Development files": folders and files that belong to a repository's
  tooling (.git, .venv, node_modules, LICENSE, ...) are skipped by name,
  wherever they appear. The list is editable and can be switched off.
* Help > About: developer information dialog; program icon on the left,
  text on the right, with clickable e-mail and website links.
* Light and dark themes (menu View > Theme).
* The interface is written in English and every user-visible string uses
  tr(), so the program can be translated with Qt Linguist.
* Multi-platform: Windows, Linux and macOS.
* Self-contained: a single file with no dependency on extract_text.py, so
  it can be copied to any folder or repository and run from there.
* 16 interface languages: en_US, es_ES, de_DE, fr_FR, fr_CA, id_ID,
  ja_JP, ko, pt_BR, pt_PT, th_TH, tr_TR, ru_RU, zh_CN, zh_TW, zh_HK.
* Quick setup: when launched from a new location (the file copied to
  another repository), a small dialog offers to pick the input folder
  from the folders of that location; the output file gets the
  <folder>_src.txt name and the output folder is the location itself.
* Portable settings: launched from its own repository folder, the
  configuration is stored in the operating system user folder
  (%APPDATA% on Windows, ~/.config on Linux, ~/Library on macOS); copied
  anywhere else, an .ini file is created next to the script instead.
* Source and destination tree: four Input folder selectors with their
  Browse... button; the contents of those folders are written at the
  beginning of the output file like the tree command — names only — and
  the files inside those folders are not extracted (only their names
  appear in the listing).

Requirements
------------
* Python 3.8 or higher and PyQt6::

    pip install PyQt6

* On Linux, install Qt's translations so that the standard dialogs
  (Open file / Save file, ...) automatically appear in the system language::

    sudo apt install qt6-translations-l10n

Run
---
    python extract_text_gui.py

Copyright: (c) 2026 Washington Indacochea Delgado <linuxfrontier@proton.me>
License: GPL-3.0
"""

from __future__ import annotations

import codecs
import locale
import os
import shutil
import sys
import time
from pathlib import Path
from typing import Optional

from PyQt6.QtCore import (
    QDir,
    QLibraryInfo,
    QLocale,
    QSettings,
    QStandardPaths,
    QThread,
    QTranslator,
    Qt,
    pyqtSignal,
)
from PyQt6.QtGui import (
    QAction,
    QActionGroup,
    QCloseEvent,
    QColor,
    QIcon,
    QKeySequence,
    QPalette,
    QPixmap,
)
try:  # QFileSystemModel moved between Qt modules across Qt 6 versions.
    from PyQt6.QtGui import QFileSystemModel
except ImportError:  # pragma: no cover - fallback for older bindings
    from PyQt6.QtWidgets import QFileSystemModel
from PyQt6.QtWidgets import (
    QAbstractItemView,
    QApplication,
    QCheckBox,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QFrame,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMenu,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QProgressBar,
    QScrollArea,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QTreeView,
    QVBoxLayout,
    QWidget,
)

APP_NAME = "repo2txt"
APP_VERSION = "1.0.0"
ORG_NAME = "wachin"
APP_ID = "repo2txt"
NUM_EXCLUSION_SELECTORS = 18
NUM_TREE_SELECTORS = 4

BASE_DIR = Path(__file__).resolve().parent
# Markers that identify the original repository folder. When any of them is
# present next to the script, the program runs "installed" in its own folder
# and the settings are stored in the operating system configuration
# directory. When the script is copied somewhere else (portable use), no
# marker is found and the settings file is created next to the launch folder.
HOME_MARKERS = ("extract_text.py", "README.md", "translations", "LICENSE")
ICON_PATH = BASE_DIR / "icons" / "repo2txt.svg"
TRANSLATIONS_DIR = BASE_DIR / "translations"
SETTINGS_FILE_NAME = f"{APP_ID}.ini"
# The project used to be called webpage-text-extractor. Keep the old name
# only to migrate existing settings once; nothing new is written with it.
LEGACY_APP_ID = "webpage-text-extractor"
LEGACY_SETTINGS_FILE_NAME = f"{LEGACY_APP_ID}.ini"

# Extensions that are usually binary: no point in reading them as text.
BINARY_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".svg", ".bmp",
    ".mp4", ".webm", ".mp3", ".wav", ".ogg", ".m4a",
    ".woff", ".woff2", ".ttf", ".otf", ".eot",
    ".zip", ".gz", ".br", ".rar", ".7z", ".pdf", ".exe", ".dll", ".so",
}

# Extension filter modes.
FILTER_EXTRACT = "extract"
FILTER_MENTION = "mention"
FILTER_IGNORE = "ignore"

# Useful defaults for saved web pages and source repositories. The files are
# still listed (with their path) but their content is not added to the report.
DEFAULT_EXTENSION_RULES = (
    (".svg", FILTER_MENTION),
    (".map", FILTER_MENTION),
    (".min.js", FILTER_MENTION),
    (".min.css", FILTER_MENTION),
    (".lock", FILTER_MENTION),
    (".lockb", FILTER_MENTION),
    (".lockfile", FILTER_MENTION),
    (".snap", FILTER_MENTION),
    ("package-lock.json", FILTER_MENTION),
    ("npm-shrinkwrap.json", FILTER_MENTION),
    ("pnpm-lock.yaml", FILTER_MENTION),
    ("go.sum", FILTER_MENTION),
    # Qt translation sources. Their content is long XML that says nothing
    # about the application, so the path is enough.
    (".ts", FILTER_MENTION),
)

# ---------------------------------------------------------------------------
# Development files
# ---------------------------------------------------------------------------
# Names that belong to the tooling of a source repository rather than to the
# project itself: virtual environments, package caches, build output and the
# VCS metadata. They are matched by name (a folder called `.git` is skipped
# wherever it appears), not by absolute path, so no folder has to be selected
# by hand.
#
# `LICENSE` deserves a note: it is a legal text of tens of kilobytes that is
# identical across repositories, so it is listed but not extracted. The same
# goes for `COPYING` and `NOTICE`, its two usual equivalents. Entries may also
# be relative paths such as `debian/copyright`: that file is Debian packaging
# metadata, not part of the project's own source.
DEFAULT_DEVELOPMENT_NAMES = (
    # Test suites: usually noise in a report meant for an AI chat. Uncheck
    # "Skip development files and folders" when the tests are the spec.
    ("tests", "dir"),
    ("tests_py", "dir"),
    # Version control
    (".git", "dir"),
    (".svn", "dir"),
    (".hg", "dir"),
    # Python environments and caches
    (".venv", "dir"),
    ("venv", "dir"),
    ("env", "dir"),
    ("__pycache__", "dir"),
    (".mypy_cache", "dir"),
    (".pytest_cache", "dir"),
    (".ruff_cache", "dir"),
    (".tox", "dir"),
    (".nox", "dir"),
    # JavaScript / TypeScript
    ("node_modules", "dir"),
    (".next", "dir"),
    ("dist", "dir"),
    ("build", "dir"),
    (".parcel-cache", "dir"),
    (".turbo", "dir"),
    # Other tooling
    (".idea", "dir"),
    (".vscode", "dir"),
    (".DS_Store", "file"),
    ("Thumbs.db", "file"),
    # Legal texts that are identical everywhere
    ("LICENSE", "file"),
    ("LICENSE.txt", "file"),
    ("LICENSE.md", "file"),
    ("COPYING", "file"),
    ("COPYING.txt", "file"),
    ("NOTICE", "file"),
    ("NOTICE.txt", "file"),
    # Debian packaging metadata
    ("debian/copyright", "file"),
)


# Control characters that are normal in text files.
ALLOWED_CONTROLS = "\t\n\r\f\b"

# ---------------------------------------------------------------------------
# Report format
# ---------------------------------------------------------------------------
# The report separators are data, not interface: they are never translated, so
# the GUI and extract_text.py produce exactly the same file and any tool that
# parses the report always finds the same strings.
HEADER_TEXT = "--- Text file content: {path} ---"
HEADER_MENTION = "--- Mention only: {path} ---"
HEADER_NON_TEXT = "--- Non-text file: {path} ---"
HEADER_ERROR = "--- Error reading {path}: {error} ---"
HEADER_TREE = "--- Directory tree: {path} ---"
HEADER_SKIPPED_FOLDER = "[skipped, not a folder: {path}]"


def header_text(path: str) -> str:
    """Separator of an extracted text file."""
    return HEADER_TEXT.format(path=path)


def header_mention(path: str) -> str:
    """Separator of a file listed without extracting its content."""
    return HEADER_MENTION.format(path=path)


def header_non_text(path: str) -> str:
    """Separator of a binary file (name only)."""
    return HEADER_NON_TEXT.format(path=path)


def header_error(path: str, error: object) -> str:
    """Separator that records a read error without stopping the extraction."""
    return HEADER_ERROR.format(path=path, error=error)


def header_tree(path: str) -> str:
    """Separator of a `tree`-like directory listing."""
    return HEADER_TREE.format(path=path)


def header_skipped_folder(path: str) -> str:
    """Separator of a tree path that is not a folder."""
    return HEADER_SKIPPED_FOLDER.format(path=path)


try:  # Share the exact report format with the command-line version.
    from extract_text import (  # type: ignore[import-not-found]
        header_error as _cli_header_error,
        header_mention as _cli_header_mention,
        header_non_text as _cli_header_non_text,
        header_skipped_folder as _cli_header_skipped_folder,
        header_text as _cli_header_text,
        header_tree as _cli_header_tree,
    )
except ImportError:  # Standalone copy: keep the local definitions above.
    pass
else:
    header_text = _cli_header_text
    header_mention = _cli_header_mention
    header_non_text = _cli_header_non_text
    header_error = _cli_header_error
    header_tree = _cli_header_tree
    header_skipped_folder = _cli_header_skipped_folder


# ---------------------------------------------------------------------------
# Settings location
# ---------------------------------------------------------------------------

def app_dir() -> Path:
    """Folder that contains the program (the launch folder).

    With a frozen executable (Nuitka, PyInstaller, ...) it is the folder of
    the .exe; with a plain Python script it is the folder of this file.

    Nuitka's onefile build unpacks itself into a temporary folder and sets
    sys.executable to that folder's copy, so sys.executable must NOT be
    used: sys.argv[0] keeps the path of the .exe the user actually ran.
    An AppImage mounts itself in /tmp as well, so the .AppImage file the
    user launched is preferred there.
    """
    launcher = appimage_path()
    if launcher is not None:
        return launcher.parent
    if is_frozen():
        candidates = [
            getattr(sys, "argv", [""])[0] if getattr(sys, "argv", None) else "",
            os.environ.get("ARGV0", ""),
            getattr(sys, "executable", "") or "",
        ]
        for raw in candidates:
            if not raw:
                continue
            path = Path(raw).resolve()
            if path.is_file():
                return path.parent
        # Last resort: any candidate, even when it does not exist yet.
        for raw in candidates:
            if raw:
                return Path(raw).resolve().parent
    return Path(__file__).resolve().parent


def resource_path(relative: str) -> Optional[Path]:
    """Locate a data file, also when the program is compiled.

    Nuitka embeds the files listed with `--include-data-files` and exposes
    them through `__file__`; PyInstaller through `sys._MEIPASS`. When the
    file cannot be found, None is returned and the caller falls back to
    drawing the icon in memory.
    """
    candidates = []
    if getattr(sys, "frozen", False):
        meipass = getattr(sys, "_MEIPASS", None)
        if meipass:
            candidates.append(Path(meipass) / relative)
    candidates.append(BASE_DIR / relative)
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def app_icon() -> QIcon:
    """The application icon, from disk or generated in memory.

    The compiled binaries embed ``icons/png/repo2txt_256.png``
    (Nuitka) so the window and the task bar show the icon even when the
    program is a single file with no folder around it.
    """
    if QApplication.instance() is None:
        # QPixmap needs a GUI application; without it there is nothing to
        # draw the icon on.
        return QIcon()
    for relative in (
        "icons/png/repo2txt_256.png",
        "icons/repo2txt.svg",
    ):
        path = resource_path(relative)
        if path is None:
            continue
        if path.suffix.lower() == ".svg":
            pixmap = QPixmap(str(path))
            if not pixmap.isNull():
                return QIcon(pixmap)
        else:
            icon = QIcon(str(path))
            if not icon.isNull():
                return icon
    return QIcon()


def is_frozen() -> bool:
    """True when the program runs as a compiled binary (.exe, AppImage...).

    PyInstaller sets sys.frozen; Nuitka sets the __compiled__ module
    attribute instead and leaves sys.frozen untouched, so both are checked.
    """
    if getattr(sys, "frozen", False):
        return True
    return "__compiled__" in globals()


def is_appimage() -> bool:
    """True when the program runs from inside an AppImage.

    The AppImage mounts itself in /tmp and runs the program from there, so
    the settings must be written next to the .AppImage file the user
    double-clicked, not inside the temporary mount.
    """
    if not is_frozen():
        return False
    if os.environ.get("APPIMAGE"):
        return True
    argv = getattr(sys, "argv", None) or [""]
    return "appimage" in str(argv[0]).lower()


def appimage_path() -> Optional[Path]:
    """Path of the .AppImage file the user launched, if any."""
    raw = os.environ.get("APPIMAGE")
    if raw:
        return Path(raw).resolve()
    return None


def is_home_install(directory: Optional[Path] = None) -> bool:
    """True when the program runs from its own repository folder.

    Compiled binaries (Nuitka .exe, AppImage) are always portable: they are
    meant to be copied to any folder, so their settings always travel next
    to them.
    """
    if is_frozen():
        return False
    folder = directory or app_dir()
    return any((folder / marker).exists() for marker in HOME_MARKERS)


def settings_path(directory: Optional[Path] = None) -> Path:
    """Return the file where the user settings are stored.

    * Running from the original project folder -> operating system
      configuration directory (%APPDATA% on Windows, ~/.config on Linux,
      ~/Library on macOS).
    * Running from any other folder (portable use), and always for the
      compiled binaries -> an .ini file next to the program, so everything
      travels together with it.
    """
    if is_appimage():
        # The AppImage is mounted in a temporary folder: write the settings
        # next to the .AppImage file itself.
        launcher = appimage_path()
        if launcher is not None:
            return launcher.parent / SETTINGS_FILE_NAME

    if is_home_install(directory):
        base = QStandardPaths.writableLocation(
            QStandardPaths.StandardLocation.AppConfigLocation
        ) or QStandardPaths.writableLocation(
            QStandardPaths.StandardLocation.GenericConfigLocation
        )
        path = Path(base) if base else None
        if path is not None:
            # Some platforms return the generic root (Windows: %LOCALAPPDATA%,
            # Linux: ~/.config) instead of the application folder; add the
            # organisation/application sub-folders only in that case.
            generic_roots = {
                os.path.normcase(str(value))
                for value in (
                    os.environ.get("LOCALAPPDATA", ""),
                    os.environ.get("APPDATA", ""),
                    os.environ.get("XDG_CONFIG_HOME", ""),
                    str(Path.home() / ".config"),
                )
                if value
            }
            if os.path.normcase(str(path)) in generic_roots:
                return path / ORG_NAME / APP_ID / SETTINGS_FILE_NAME
            return path / SETTINGS_FILE_NAME
        # Last resort: the usual per-user locations.
        if sys.platform.startswith("win"):
            root = os.environ.get("APPDATA") or str(Path.home())
            return Path(root) / ORG_NAME / APP_ID / SETTINGS_FILE_NAME
        if sys.platform == "darwin":
            return Path.home() / "Library" / "Preferences" / SETTINGS_FILE_NAME
        root = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
        return Path(root) / ORG_NAME / APP_ID / SETTINGS_FILE_NAME

    return (directory or app_dir()) / SETTINGS_FILE_NAME


def _legacy_settings_candidates(directory: Optional[Path] = None) -> list[Path]:
    """Possible locations of the old webpage-text-extractor.ini file.

    Several Qt builds place AppConfigLocation in different folders, so all
    plausible legacy locations are checked instead of trusting the current
    application name (which is now repo2txt).
    """
    candidates: list[Path] = []

    if is_appimage():
        launcher = appimage_path()
        if launcher is not None:
            candidates.append(launcher.parent / LEGACY_SETTINGS_FILE_NAME)

    if is_home_install(directory):
        if sys.platform.startswith("win"):
            for env_name in ("LOCALAPPDATA", "APPDATA"):
                root = os.environ.get(env_name)
                if root:
                    candidates.append(
                        Path(root) / ORG_NAME / LEGACY_APP_ID
                        / LEGACY_SETTINGS_FILE_NAME
                    )
        elif sys.platform == "darwin":
            candidates.append(
                Path.home() / "Library" / "Preferences" / LEGACY_SETTINGS_FILE_NAME
            )
        else:
            root = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
            candidates.append(
                Path(root) / ORG_NAME / LEGACY_APP_ID / LEGACY_SETTINGS_FILE_NAME
            )

        base = QStandardPaths.writableLocation(
            QStandardPaths.StandardLocation.AppConfigLocation
        ) or QStandardPaths.writableLocation(
            QStandardPaths.StandardLocation.GenericConfigLocation
        )
        if base:
            candidates.append(Path(base) / LEGACY_SETTINGS_FILE_NAME)
            candidates.append(
                Path(base) / ORG_NAME / LEGACY_APP_ID / LEGACY_SETTINGS_FILE_NAME
            )

    # Portable use: the old .ini sat next to the script or the executable.
    candidates.append((directory or app_dir()) / LEGACY_SETTINGS_FILE_NAME)

    unique: list[Path] = []
    seen: set[str] = set()
    for path in candidates:
        key = os.path.normcase(str(path))
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def migrate_legacy_settings(directory: Optional[Path] = None) -> bool:
    """Copy an old webpage-text-extractor.ini to the new repo2txt.ini once.

    The copy is deliberately non-destructive: the old file is left in place
    and an existing new file is never overwritten.
    """
    new_path = settings_path(directory)
    if new_path.exists():
        return False
    for old_path in _legacy_settings_candidates(directory):
        if not old_path.is_file():
            continue
        try:
            new_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(old_path, new_path)
        except OSError:
            return False
        return True
    return False


def create_settings(directory: Optional[Path] = None) -> QSettings:
    """Build the QSettings object pointing to `settings_path()`."""
    path = settings_path(directory)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        # Read-only locations: QSettings will simply fail to persist and
        # the program keeps working with in-memory values.
        pass
    return QSettings(str(path), QSettings.Format.IniFormat)


def _looks_like_text(text: str) -> bool:
    """Reject binary content that happened to decode without errors."""
    if "\x00" in text:
        return False
    sample = text[:8192]
    if not sample:
        return True
    controls = sum(
        1
        for character in sample
        if (ord(character) < 32 or ord(character) == 127)
        and character not in ALLOWED_CONTROLS
    )
    return controls / len(sample) <= 0.02


def _decode_text(data: bytes) -> Optional[str]:
    """Decode `data`, honouring BOMs and falling back to the ANSI codepage.

    The fallback keeps files saved as ANSI/Windows-1252 from being silently
    skipped, which is common on Windows. A NUL byte or a high proportion of
    control characters still classifies a file as binary.
    """
    if not data:
        return ""

    if data.startswith((codecs.BOM_UTF32_LE, codecs.BOM_UTF32_BE)):
        candidates = ("utf-32",)
    elif data.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
        candidates = ("utf-16",)
    elif data.startswith(codecs.BOM_UTF8):
        candidates = ("utf-8-sig",)
    else:
        # A NUL in a file without a BOM is a reliable binary signal.
        if b"\x00" in data[:8192]:
            return None
        candidates = []
        preferred = locale.getpreferredencoding(False)
        for encoding in ("utf-8", preferred, "cp1252"):
            if encoding and encoding.lower() not in (
                candidate.lower() for candidate in candidates
            ):
                candidates.append(encoding)

    for encoding in candidates:
        try:
            text = data.decode(encoding)
        except (UnicodeDecodeError, LookupError):
            continue
        return text if _looks_like_text(text) else None
    return None


def read_text_file(path: str, force: bool = False) -> Optional[str]:
    """Read the file once and return its text, or None for binary files.

    `force` lets an explicit "Extract content" rule read a file whose
    extension is normally treated as binary (for example an SVG icon).
    """
    extension = os.path.splitext(path)[1].lower()
    if not force and extension in BINARY_EXTENSIONS:
        return None
    try:
        with open(path, "rb") as handle:
            data = handle.read()
    except OSError:
        return None
    return _decode_text(data)


def is_text_file(path: str) -> bool:
    """Return True when the file can be read as text.

    Same detection rule used by extract_text.py, kept here so that this
    file has no dependencies beyond PyQt6 and can be copied to any folder
    or repository.
    """
    return read_text_file(path) is not None


def is_path_within(path: str, directory: str) -> bool:
    """Return True when `path` is inside `directory`."""
    try:
        normalized_path = os.path.normcase(
            os.path.realpath(os.path.abspath(path))
        )
        normalized_directory = os.path.normcase(
            os.path.realpath(os.path.abspath(directory))
        )
        return (
            os.path.commonpath([normalized_path, normalized_directory])
            == normalized_directory
        )
    except ValueError:  # Paths on different drives (e.g. C: and D:).
        return False


def normalize_filter_token(token: str) -> str:
    """Normalize one extension/filename rule.

    Entries starting with a dot are suffix rules (``.svg``, ``.min.js``);
    anything else is an exact, case-insensitive file name
    (``package-lock.json``). A leading ``*.`` is accepted too.
    """
    token = str(token).strip().lower()
    if token.startswith("*."):
        token = token[1:]
    return token


def extension_action(path: str, rules: list) -> str:
    """Return what to do with `path` according to the extension filter.

    Exact file-name rules win over suffix rules, and the longest matching
    suffix wins (so ``.min.js`` overrides ``.js``). Without a matching rule,
    the built-in binary extension list means "mention only" and everything
    else is extracted.
    """
    name = os.path.basename(path).lower()
    exact_action = None
    suffix_match = None

    for token, action in rules:
        token = normalize_filter_token(token)
        if not token:
            continue
        if action not in (FILTER_EXTRACT, FILTER_MENTION, FILTER_IGNORE):
            action = FILTER_MENTION
        if token.startswith("."):
            if name.endswith(token) and (
                suffix_match is None or len(token) >= len(suffix_match[0])
            ):
                suffix_match = (token, action)
        elif name == token:
            exact_action = action

    if exact_action is not None:
        return exact_action
    if suffix_match is not None:
        return suffix_match[1]
    if os.path.splitext(name)[1] in BINARY_EXTENSIONS:
        return FILTER_MENTION
    return FILTER_EXTRACT


def is_development_entry(
    name: str, is_directory: bool, names: Optional[list] = None
) -> bool:
    """Return True when `name` is a development folder or file.

    `names` is a list of (name, kind) pairs — the ones shown in the
    "Development files" tab. When it is omitted,
    `DEFAULT_DEVELOPMENT_NAMES` is used.

    `name` may be a bare name or a path relative to the input folder.
    Matching is case-insensitive: a bare token such as `.git` matches that
    base name wherever it appears in the tree, while a token containing a
    slash, such as `debian/copyright`, matches that relative path (also when
    the folder is nested). The kind is taken into account: `dist` and `build`
    are dropped only as folders, so a file called `build` is still read.
    """
    if names is None:
        names = DEFAULT_DEVELOPMENT_NAMES

    def normalize_token(value: str) -> str:
        result = str(value).strip().lower().replace("\\", "/")
        while result.startswith("./"):
            result = result[2:]
        return result.strip("/")

    relative = normalize_token(name)
    base_name = relative.rsplit("/", 1)[-1]
    for token, kind in names:
        token = normalize_token(token)
        if not token:
            continue
        if kind == "dir" and not is_directory:
            continue
        if kind == "file" and is_directory:
            continue
        if "/" in token:
            if relative == token or relative.endswith("/" + token):
                return True
        elif base_name == token:
            return True
    return False

# ---------------------------------------------------------------------------
# Themes (light / dark)
# ---------------------------------------------------------------------------

def build_palette(dark: bool) -> QPalette:
    """Build the QPalette used by the whole application (Fusion style).

    The palette is applied at application level, so every widget — including
    the Qt dialogs (Open file / Save file, ...) — follows the chosen theme.
    """
    if dark:
        colors = {
            QPalette.ColorRole.Window: "#24272c",
            QPalette.ColorRole.WindowText: "#e8eaed",
            QPalette.ColorRole.Base: "#1b1d21",
            QPalette.ColorRole.AlternateBase: "#272a2f",
            QPalette.ColorRole.ToolTipBase: "#31353c",
            QPalette.ColorRole.ToolTipText: "#e8eaed",
            QPalette.ColorRole.Text: "#e8eaed",
            QPalette.ColorRole.Button: "#2e3238",
            QPalette.ColorRole.ButtonText: "#e8eaed",
            QPalette.ColorRole.BrightText: "#ff7b72",
            QPalette.ColorRole.Link: "#6aa8ff",
            QPalette.ColorRole.LinkVisited: "#b39dff",
            QPalette.ColorRole.Highlight: "#3b82f6",
            QPalette.ColorRole.HighlightedText: "#ffffff",
            QPalette.ColorRole.PlaceholderText: "#9aa1ab",
            QPalette.ColorRole.Light: "#3d424a",
            QPalette.ColorRole.Midlight: "#2b2f35",
            QPalette.ColorRole.Mid: "#4a4f57",
            QPalette.ColorRole.Dark: "#191b1f",
            QPalette.ColorRole.Shadow: "#0d0e10",
        }
        disabled = {
            QPalette.ColorRole.Window: "#1f2226",
            QPalette.ColorRole.WindowText: "#7d838c",
            QPalette.ColorRole.Base: "#16181b",
            QPalette.ColorRole.Text: "#7d838c",
            QPalette.ColorRole.Button: "#26292f",
            QPalette.ColorRole.ButtonText: "#7d838c",
            QPalette.ColorRole.PlaceholderText: "#6d737b",
            QPalette.ColorRole.Highlight: "#2b3d5c",
            QPalette.ColorRole.HighlightedText: "#9aa1ab",
        }
    else:
        colors = {
            QPalette.ColorRole.Window: "#eef1f5",
            QPalette.ColorRole.WindowText: "#1c1f23",
            QPalette.ColorRole.Base: "#ffffff",
            QPalette.ColorRole.AlternateBase: "#f4f6f9",
            QPalette.ColorRole.ToolTipBase: "#ffffdc",
            QPalette.ColorRole.ToolTipText: "#1c1f23",
            QPalette.ColorRole.Text: "#1c1f23",
            QPalette.ColorRole.Button: "#ffffff",
            QPalette.ColorRole.ButtonText: "#1c1f23",
            QPalette.ColorRole.BrightText: "#c62828",
            QPalette.ColorRole.Link: "#1558c0",
            QPalette.ColorRole.LinkVisited: "#7048a8",
            QPalette.ColorRole.Highlight: "#2f6fed",
            QPalette.ColorRole.HighlightedText: "#ffffff",
            QPalette.ColorRole.PlaceholderText: "#8b929c",
            QPalette.ColorRole.Light: "#ffffff",
            QPalette.ColorRole.Midlight: "#e9ecf1",
            QPalette.ColorRole.Mid: "#b9bec6",
            QPalette.ColorRole.Dark: "#8b919a",
            QPalette.ColorRole.Shadow: "#6f757e",
        }
        disabled = {
            QPalette.ColorRole.Window: "#e9ecf1",
            QPalette.ColorRole.WindowText: "#9aa0a8",
            QPalette.ColorRole.Base: "#eceff3",
            QPalette.ColorRole.Text: "#9aa0a8",
            QPalette.ColorRole.Button: "#e2e5ea",
            QPalette.ColorRole.ButtonText: "#9aa0a8",
            QPalette.ColorRole.PlaceholderText: "#a6abb4",
            QPalette.ColorRole.Highlight: "#c8d5ea",
            QPalette.ColorRole.HighlightedText: "#8b919a",
        }

    palette = QPalette()
    for group in (QPalette.ColorGroup.Active, QPalette.ColorGroup.Inactive):
        for role, value in colors.items():
            palette.setColor(group, role, QColor(value))
    for role, value in disabled.items():
        palette.setColor(QPalette.ColorGroup.Disabled, role, QColor(value))
    return palette

# ---------------------------------------------------------------------------
# About / developer information
# ---------------------------------------------------------------------------

def enable_text_selection(widget: QWidget) -> None:
    """Make the text in every QLabel selectable and copyable.

    QLabel ignores mouse drags by default, so none of the explanatory text
    in the tabs can be copied. Rich-text labels with external links keep
    those links clickable by using the browser interaction flags.
    """
    for label in widget.findChildren(QLabel):
        if label.pixmap() is not None and not label.text():
            continue  # icon-only label
        if (
            label.textFormat() == Qt.TextFormat.RichText
            and label.openExternalLinks()
        ):
            label.setTextInteractionFlags(
                Qt.TextInteractionFlag.TextBrowserInteraction
            )
        else:
            label.setTextInteractionFlags(
                Qt.TextInteractionFlag.TextSelectableByMouse
                | Qt.TextInteractionFlag.TextSelectableByKeyboard
            )
            label.setCursor(Qt.CursorShape.IBeamCursor)


class CopyableTableWidget(QTableWidget):
    """A table whose selected cells can be copied with Ctrl+C."""

    def keyPressEvent(self, event) -> None:
        if event.matches(QKeySequence.StandardKey.Copy):
            self._copy_selection()
            return
        super().keyPressEvent(event)

    def _copy_selection(self) -> None:
        indexes = self.selectedIndexes()
        if not indexes:
            return
        cells: dict = {}
        for index in indexes:
            item = self.item(index.row(), index.column())
            cells.setdefault(index.row(), {})[index.column()] = (
                item.text() if item else ""
            )
        first = min(column for row in cells.values() for column in row)
        last = max(column for row in cells.values() for column in row)
        lines = [
            "\t".join(cells[row].get(column, "") for column in range(first, last + 1))
            for row in sorted(cells)
        ]
        QApplication.clipboard().setText("\n".join(lines))


class AboutWidget(QWidget):
    """Developer information: program icon on the left, text on the right.

    The e-mail and website links are clickable and open with the operating
    system's default mail client / web browser.
    """

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(24)

        # Left: the program icon, centered and large.
        icon_label = QLabel()
        pixmap = app_icon().pixmap(192, 192)
        if not pixmap.isNull():
            icon_label.setPixmap(
                pixmap.scaled(
                    192,
                    192,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(icon_label, 0, Qt.AlignmentFlag.AlignVCenter)

        # Right: the text.
        info = QLabel()
        info.setTextFormat(Qt.TextFormat.RichText)
        info.setOpenExternalLinks(True)
        info.setWordWrap(True)
        info.setContentsMargins(0, 8, 0, 0)
        info.setText(self._build_html())
        layout.addWidget(info, 1, Qt.AlignmentFlag.AlignTop)
        enable_text_selection(self)

    def _build_html(self) -> str:
        link = "#2f6fed"
        return (
            f"<h2>{APP_NAME} <span style='color:#8b929c;'>{APP_VERSION}</span></h2>"
            "<p>"
            + self.tr(
                "Turns a GitHub repository — or a web page saved with "
                "Ctrl + S in Chrome — into a single clean .txt report for "
                "an AI agent. It walks the folder recursively, extracts "
                "text files, lists binaries by name only, and lets you "
                "exclude folders or filter by extension, exact file name "
                "and development files."
            )
            + "</p>"
            "<table cellpadding='4'>"
            "<tr><td><b>" + self.tr("Copyright:") + "</b></td>"
            "<td>© 2026 Washington Indacochea Delgado</td></tr>"
            "<tr><td><b>" + self.tr("Email:") + "</b></td>"
            f"<td><a href='mailto:linuxfrontier@proton.me' style='color:{link};'>"
            "linuxfrontier@proton.me</a></td></tr>"
            "<tr><td><b>" + self.tr("License:") + "</b></td>"
            "<td>GPL3</td></tr>"
            "<tr><td><b>" + self.tr("Website:") + "</b></td>"
            "<td><a href='https://github.com/wachin/repo2txt' "
            f"style='color:{link};'>https://github.com/wachin/repo2txt</a></td></tr>"
            "<tr><td><b>" + self.tr("Technologies used:") + "</b></td>"
            "<td>Python 3 · PyQt6 · Qt 6</td></tr>"
            "</table>"
        )


# ---------------------------------------------------------------------------
# Quick setup (first run in a new location)
# ---------------------------------------------------------------------------

class QuickSetupDialog(QDialog):
    """Small dialog shown when the program starts in a new location.

    It displays the folder where the program file lives and lets the user
    choose the input folder among the folders of that location.
    """

    def __init__(self, launch_dir: str, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._launch_dir = launch_dir
        self.setWindowTitle(self.tr("Quick setup"))

        layout = QVBoxLayout(self)
        layout.setSpacing(10)

        info = QLabel(
            self.tr("The program was opened from a new location:")
        )
        info.setWordWrap(True)
        layout.addWidget(info)

        root_edit = QLineEdit(launch_dir)
        root_edit.setReadOnly(True)
        layout.addWidget(root_edit)

        hint = QLabel(
            self.tr(
                "Select the input folder among the folders of this "
                "location. The output file will be named <folder>_src.txt "
                "and the output folder will be this location itself."
            )
        )
        hint.setWordWrap(True)
        layout.addWidget(hint)

        row = QHBoxLayout()
        self.input_edit = QLineEdit()
        self.input_edit.setReadOnly(True)
        self.input_edit.setPlaceholderText(self.tr("Input folder: not selected"))
        button = QPushButton(self.tr("Select input folder…"))
        button.clicked.connect(self._select_input_folder)
        row.addWidget(self.input_edit, 1)
        row.addWidget(button)
        layout.addLayout(row)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.button(QDialogButtonBox.StandardButton.Ok).setText(
            self.tr("Apply")
        )
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setText(
            self.tr("Cancel")
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        enable_text_selection(self)
        self.resize(520, 260)

    def selected_input_folder(self) -> str:
        """Return the chosen input folder (empty when none)."""
        return self.input_edit.text().strip()

    def _select_input_folder(self) -> None:
        path = QFileDialog.getExistingDirectory(
            self, self.tr("Select input folder"), self._launch_dir
        )
        if path:
            self.input_edit.setText(path)

    def accept(self) -> None:  # noqa: N802 (Qt API)
        if not self.selected_input_folder():
            QMessageBox.information(
                self,
                self.tr("Quick setup"),
                self.tr(
                    "Select the input folder first, or cancel the setup."
                ),
            )
            return
        super().accept()


# ---------------------------------------------------------------------------
# Background extraction worker
# ---------------------------------------------------------------------------

class ExtractionWorker(QThread):
    """Scans the input folder and writes the report in a background thread
    so that the graphical interface stays responsive.

    Signals
    -------
    log_message:      one line for the log pane.
    progress_changed: progress percentage (0-100).
    cancelled:        emitted when the user cancels the extraction.
    result_ready:     (success, message) when the extraction finishes.
    """

    log_message = pyqtSignal(str)
    progress_changed = pyqtSignal(int)
    cancelled = pyqtSignal(str)
    result_ready = pyqtSignal(bool, str)

    def __init__(
        self,
        input_dir: str,
        output_file: str,
        exclusions: list,
        tree_folders: Optional[list] = None,
        extension_rules: Optional[list] = None,
        skip_development: bool = False,
        development_names: Optional[list] = None,
        parent: Optional[QWidget] = None,
    ) -> None:
        super().__init__(parent)
        self.input_dir = input_dir
        self.output_file = output_file
        # List of (path, is_directory).
        self.exclusions = exclusions
        # Folders whose tree-style listing goes into the report.
        self.tree_folders = tree_folders or []
        # List of (extension or file name, action).
        self.extension_rules = [
            (normalize_filter_token(token), action)
            for token, action in (extension_rules or [])
            if normalize_filter_token(token)
        ]
        # Development folders and files (.git, .venv, LICENSE, ...).
        self.skip_development = skip_development
        names = development_names if development_names is not None else DEFAULT_DEVELOPMENT_NAMES
        self.development_names = [
            (str(token).strip().lower(), kind)
            for token, kind in names
            if str(token).strip()
        ]

    # -- helpers -----------------------------------------------------------

    def _is_development(self, path: str, is_directory: bool) -> bool:
        """True when `path` is a development entry and skipping is enabled."""
        if not self.skip_development:
            return False
        # Pass the relative path so entries such as `debian/copyright` can
        # be matched by path, while bare names keep matching by base name.
        try:
            relative = os.path.relpath(path, self.input_dir)
        except ValueError:
            relative = path
        return is_development_entry(
            relative, is_directory, self.development_names
        )

    @staticmethod
    def _normalize(path: str) -> str:
        return os.path.normcase(os.path.normpath(os.path.abspath(path)))

    def _compile_exclusions(self) -> tuple:
        excluded_dirs = []
        excluded_files = set()
        for path, is_directory in self.exclusions:
            if is_directory:
                excluded_dirs.append(self._normalize(path))
            else:
                excluded_files.add(self._normalize(path))
        # The report itself must never be read back while we write it.
        excluded_files.add(self._normalize(self.output_file))
        return excluded_dirs, excluded_files

    @staticmethod
    def _is_excluded(path: str, excluded_dirs: list, excluded_files: set) -> bool:
        normalized = os.path.normcase(os.path.normpath(os.path.abspath(path)))
        if normalized in excluded_files:
            return True
        return any(
            normalized == directory or normalized.startswith(directory + os.sep)
            for directory in excluded_dirs
        )

    def _count_files(self, excluded_dirs: list, excluded_files: set) -> int:
        """Quick pre-scan used to report a meaningful progress percentage."""
        total = 0
        for root, subdirs, names in os.walk(self.input_dir):
            subdirs[:] = [
                name
                for name in subdirs
                if not self._is_excluded(
                    os.path.join(root, name), excluded_dirs, excluded_files
                )
                and not self._is_development(os.path.join(root, name), True)
            ]
            total += sum(
                1
                for name in names
                if not self._is_excluded(
                    os.path.join(root, name), excluded_dirs, excluded_files
                )
                and not self._is_development(os.path.join(root, name), False)
            )
        return total

    def _tree_lines(self, root: str) -> list:
        """Return the contents of `root` as tree-style lines (names only)."""
        lines: list = []
        truncated = False

        def walk(directory: str, prefix: str, depth: int) -> None:
            nonlocal truncated
            if depth > 8 or truncated:
                return
            try:
                with os.scandir(directory) as scan:
                    entries = sorted(
                        scan,
                        key=lambda entry: (
                            not entry.is_dir(follow_symlinks=False),
                            entry.name.lower(),
                        ),
                    )
            except OSError:
                lines.append(prefix + self.tr("[cannot read this folder]"))
                return
            total = len(entries)
            for position, entry in enumerate(entries):
                if len(lines) > 10000:
                    truncated = True
                    return
                last = position == total - 1
                is_directory = entry.is_dir(follow_symlinks=False)
                lines.append(
                    prefix
                    + ("└── " if last else "├── ")
                    + entry.name
                    + ("/" if is_directory else "")
                )
                if is_directory:
                    walk(
                        entry.path,
                        prefix + ("    " if last else "│   "),
                        depth + 1,
                    )

        walk(root, "", 0)
        if truncated:
            lines.append(self.tr("… (listing truncated)"))
        return lines

    # -- main work ---------------------------------------------------------

    def run(self) -> None:
        try:
            self._extract()
        except Exception as error:  # Surface any error to the interface.
            self.result_ready.emit(
                False,
                self.tr("Extraction failed: {error}").format(error=error),
            )

    def _extract(self) -> None:
        if not os.path.isdir(self.input_dir):
            self.result_ready.emit(
                False,
                self.tr("The input folder does not exist: {path}").format(
                    path=self.input_dir
                ),
            )
            return

        output_dir = os.path.dirname(self.output_file)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)

        excluded_dirs, excluded_files = self._compile_exclusions()
        # Folders chosen for the "Source and destination tree" contribute
        # only their tree listing: their file contents are never extracted.
        for folder in self.tree_folders:
            normalized = self._normalize(folder)
            if normalized not in excluded_dirs:
                excluded_dirs.append(normalized)
        tree_dirs = {self._normalize(folder) for folder in self.tree_folders}
        total = self._count_files(excluded_dirs, excluded_files)

        processed = 0
        text_count = 0
        binary_count = 0
        excluded_count = 0
        cancelled = False

        with open(self.output_file, "w", encoding="utf-8") as report:
            # The directory trees come first (like the tree command,
            # names only — never the code of the files).
            for folder in self.tree_folders:
                if os.path.isdir(folder):
                    report.write(header_tree(folder) + "\n")
                    report.write("\n".join(self._tree_lines(folder)) + "\n")
                else:
                    report.write(header_skipped_folder(folder) + "\n")

            for root, subdirs, names in os.walk(self.input_dir):
                if cancelled:
                    break

                # Prune excluded directories (keeping a stable order).
                kept_dirs = []
                for name in sorted(subdirs):
                    full_path = os.path.join(root, name)
                    if self._is_excluded(full_path, excluded_dirs, excluded_files):
                        excluded_count += 1
                        if self._normalize(full_path) in tree_dirs:
                            self.log_message.emit(
                                self.tr(
                                    "[tree folder — contents not extracted] {path}"
                                ).format(path=full_path)
                            )
                        else:
                            self.log_message.emit(
                                self.tr("[excluded directory] {path}").format(
                                    path=full_path
                                )
                            )
                    elif self._is_development(full_path, True):
                        excluded_count += 1
                        self.log_message.emit(
                            self.tr(
                                "[skipped, development folder] {path}"
                            ).format(path=full_path)
                        )
                    else:
                        kept_dirs.append(name)
                subdirs[:] = kept_dirs

                for name in sorted(names):
                    if self.isInterruptionRequested():
                        cancelled = True
                        break

                    path = os.path.join(root, name)
                    processed += 1

                    if self._is_excluded(path, excluded_dirs, excluded_files):
                        excluded_count += 1
                        self.log_message.emit(
                            self.tr("[excluded] {path}").format(path=path)
                        )
                    elif self._is_development(path, False):
                        excluded_count += 1
                        self.log_message.emit(
                            self.tr(
                                "[skipped, development file] {path}"
                            ).format(path=path)
                        )
                    else:
                        action = extension_action(path, self.extension_rules)
                        if action == FILTER_IGNORE:
                            excluded_count += 1
                            self.log_message.emit(
                                self.tr(
                                    "[ignored by extension filter] {path}"
                                ).format(path=path)
                            )
                        elif action == FILTER_MENTION:
                            report.write("\n" + header_mention(path) + "\n")
                            binary_count += 1
                            self.log_message.emit(
                                self.tr("[mentioned only] {path}").format(
                                    path=path
                                )
                            )
                        else:
                            content = read_text_file(path, force=True)
                            if content is not None:
                                try:
                                    report.write("\n" + header_text(path) + "\n")
                                    report.write(content)
                                    report.write("\n")
                                    text_count += 1
                                    self.log_message.emit(
                                        self.tr("[text] {path}").format(path=path)
                                    )
                                except Exception as error:  # Keep going.
                                    report.write(
                                        "\n"
                                        + header_error(path, error)
                                        + "\n"
                                    )
                                    self.log_message.emit(
                                        self.tr(
                                            "[error] {path}: {error}"
                                        ).format(path=path, error=error)
                                    )
                            else:
                                report.write("\n" + header_non_text(path) + "\n")
                                binary_count += 1
                                self.log_message.emit(
                                    self.tr(
                                        "[skipped, not text] {path}"
                                    ).format(path=path)
                                )

                    if total > 0:
                        self.progress_changed.emit(
                            min(100, int(processed * 100 / total))
                        )

        if cancelled:
            self.cancelled.emit(
                self.tr(
                    "Extraction cancelled. The partial report was kept at {path}"
                ).format(path=self.output_file)
            )
            return

        self.progress_changed.emit(100)
        self.result_ready.emit(
            True,
            self.tr(
                "Extraction completed: {text} text files, {binary} "
                "non-text/skipped, {excluded} excluded. Report saved to {path}"
            ).format(
                text=text_count,
                binary=binary_count,
                excluded=excluded_count,
                path=self.output_file,
            ),
        )


# ---------------------------------------------------------------------------
# Main window
# ---------------------------------------------------------------------------


class MenuOptionButton(QPushButton):
    """A push button with a menu, used instead of a row combo box.

    This matches the Exclusions tab: the button reacts visually to a click
    and opens the full list of options below it. A plain button cannot be
    changed by the mouse wheel, so scrolling over a rule never edits it.
    """

    def __init__(
        self,
        options: list,
        current,
        tooltip: str = "",
        parent: Optional[QWidget] = None,
    ) -> None:
        super().__init__(parent)
        self._options = list(options)
        self._data = current
        self._actions: dict = {}

        menu = QMenu(self)
        for label, data in self._options:
            action = menu.addAction(label)
            action.setCheckable(True)
            action.setChecked(data == current)
            action.setData(data)
            action.triggered.connect(
                lambda checked=False, action=action: self._choose(action)
            )
            self._actions[data] = action
        self.setMenu(menu)
        if tooltip:
            self.setToolTip(tooltip)
        self._update_text()

    def _choose(self, action) -> None:
        self._data = action.data()
        for candidate in self._actions.values():
            candidate.setChecked(candidate is action)
        self._update_text()

    def _update_text(self) -> None:
        for label, data in self._options:
            if data == self._data:
                self.setText(label)
                return
        self.setText("")

    def currentData(self):
        """Return the selected value, mirroring the old combo box API."""
        return self._data


class MainWindow(QMainWindow):
    """Main window with three tabs: Extraction, Exclusions and Extension filter."""

    def __init__(self) -> None:
        super().__init__()

        # Qt translations first, so that the standard dialogs (Open/Save
        # file, ...) appear in the system language.
        self.translator: Optional[QTranslator] = None
        self.app_translator: Optional[QTranslator] = None
        self._install_translators()

        migrate_legacy_settings()
        self.settings = create_settings()
        self._settings_path = settings_path()
        self.worker: Optional[ExtractionWorker] = None
        self._restoring = False
        self._output_name_custom = False
        self._excl_kinds: list = [None] * NUM_EXCLUSION_SELECTORS

        self.setWindowTitle(APP_NAME)
        self.setWindowIcon(app_icon())
        self.resize(920, 720)

        # Apply the saved theme before building the widgets.
        self._apply_theme(self.settings.value("theme/dark", False, type=bool))

        self._build_ui()
        self._build_menus()
        self._restore_settings()
        enable_text_selection(self)
        # Create the file now: the portable .ini must exist from the very
        # first run, even if the process is killed without closing.
        self.remember_launch_dir()

    # -- translations ------------------------------------------------------

    def _install_translators(self) -> None:
        """Load the Qt translations for the system language.

        This makes the standard Qt dialogs (Open file / Save file, ...) appear
        automatically in the system language.

        On Linux the package `qt6-translations-l10n` must be installed::

            sudo apt install qt6-translations-l10n
        """
        self.translator = QTranslator()
        translations_path = QLibraryInfo.path(
            QLibraryInfo.LibraryPath.TranslationsPath
        )
        locale_name = QLocale.system().name()
        locale_short = locale_name.split("_")[0]

        for name in [f"qtbase_{locale_name}", f"qtbase_{locale_short}"]:
            if self.translator.load(name, translations_path):
                QApplication.installTranslator(self.translator)
                break

        # Application's own translation (produced with Qt Linguist).
        self.app_translator = QTranslator()
        loaded = False
        for name in [f"{APP_ID}_{locale_name}", f"{APP_ID}_{locale_short}"]:
            if self.app_translator.load(name, str(TRANSLATIONS_DIR)):
                loaded = True
                break
        if not loaded and TRANSLATIONS_DIR.is_dir():
            # Fall back to any regional variant of the same language
            # (for example es_EC -> es_ES, fr_BE -> fr_FR, pt_AO -> pt_PT).
            matches = sorted(
                TRANSLATIONS_DIR.glob(f"{APP_ID}_{locale_short}_*.qm")
            )
            if matches:
                loaded = self.app_translator.load(str(matches[0]))
        if not loaded and is_frozen():
            # Compiled binaries embed the .qm files one by one (Nuitka) or
            # keep them in a folder (PyInstaller): look for them there.
            for name in [f"{APP_ID}_{locale_name}", f"{APP_ID}_{locale_short}"]:
                path = resource_path(f"translations/{name}.qm")
                if path is not None and self.app_translator.load(str(path)):
                    loaded = True
                    break
        if loaded:
            QApplication.installTranslator(self.app_translator)

    # -- user interface ----------------------------------------------------

    def _build_ui(self) -> None:
        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)
        self.tabs.addTab(self._build_extraction_tab(), self.tr("Extraction"))
        self.tabs.addTab(self._build_exclusions_tab(), self.tr("Exclusions"))
        self.tabs.addTab(
            self._build_filter_tab(), self.tr("Extension filter")
        )
        self.tabs.addTab(
            self._build_development_tab(), self.tr("Development files")
        )
        self.setCentralWidget(self.tabs)
        self.statusBar().showMessage(self.tr("Ready"))

    def _build_extraction_tab(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)

        group = QGroupBox(self.tr("Source and destination"))
        grid = QGridLayout()
        grid.setColumnStretch(1, 1)
        grid.setHorizontalSpacing(8)
        grid.setVerticalSpacing(8)

        # Input folder.
        self.input_edit = QLineEdit()
        self.input_edit.setReadOnly(True)
        self.input_edit.setPlaceholderText(self.tr("Folder to analyze"))
        label_input = QLabel(self.tr("&Input folder:"))
        label_input.setBuddy(self.input_edit)
        self.button_input = QPushButton(self.tr("Browse…"))
        self.button_input.clicked.connect(self._browse_input_folder)
        grid.addWidget(label_input, 0, 0)
        grid.addWidget(self.input_edit, 0, 1)
        grid.addWidget(self.button_input, 0, 2)

        # Output folder.
        self.output_edit = QLineEdit()
        self.output_edit.setReadOnly(True)
        self.output_edit.setPlaceholderText(self.tr("Folder for the report"))
        label_output = QLabel(self.tr("&Output folder:"))
        label_output.setBuddy(self.output_edit)
        self.button_output = QPushButton(self.tr("Browse…"))
        self.button_output.clicked.connect(self._browse_output_folder)
        grid.addWidget(label_output, 1, 0)
        grid.addWidget(self.output_edit, 1, 1)
        grid.addWidget(self.button_output, 1, 2)

        # Output file.
        self.output_name_edit = QLineEdit()
        self.output_name_edit.setPlaceholderText(
            self.tr("Report file name, e.g. page_src.txt")
        )
        label_name = QLabel(self.tr("Output &file:"))
        label_name.setBuddy(self.output_name_edit)
        self.button_name = QPushButton(self.tr("Browse…"))
        self.button_name.clicked.connect(self._browse_output_file)
        grid.addWidget(label_name, 2, 0)
        grid.addWidget(self.output_name_edit, 2, 1)
        grid.addWidget(self.button_name, 2, 2)

        group.setLayout(grid)
        layout.addWidget(group)

        # Source and destination tree (a listing like the tree command).
        tree_group = QGroupBox(self.tr("Source and destination tree"))
        tree_layout = QVBoxLayout()
        tree_hint = QLabel(
            self.tr(
                "The contents of these folders are written at the beginning "
                "of the output file, like the tree command (names only), "
                "and the files inside them are not extracted."
            )
        )
        tree_hint.setWordWrap(True)
        tree_layout.addWidget(tree_hint)
        tree_grid = QGridLayout()
        tree_grid.setColumnStretch(1, 1)
        tree_grid.setHorizontalSpacing(8)
        tree_grid.setVerticalSpacing(6)
        self.tree_edits: list = []
        for row in range(NUM_TREE_SELECTORS):
            label = QLabel(self.tr("Input folder {n}:").format(n=row + 1))
            edit = QLineEdit()
            edit.setReadOnly(True)
            edit.setPlaceholderText(self.tr("Folder to list"))
            label.setBuddy(edit)
            button = QPushButton(self.tr("Browse…"))
            button.clicked.connect(
                lambda checked=False, index=row: self._browse_tree_folder(index)
            )
            tree_grid.addWidget(label, row, 0)
            tree_grid.addWidget(edit, row, 1)
            tree_grid.addWidget(button, row, 2)
            self.tree_edits.append(edit)
        tree_layout.addLayout(tree_grid)
        tree_group.setLayout(tree_layout)
        layout.addWidget(tree_group)

        # Run controls.
        run_row = QHBoxLayout()
        self.run_button = QPushButton(self.tr("Extract text"))
        self.run_button.clicked.connect(self._start_extraction)
        self.cancel_button = QPushButton(self.tr("Cancel"))
        self.cancel_button.setEnabled(False)
        self.cancel_button.clicked.connect(self._cancel_extraction)
        self.progress = QProgressBar()
        self.progress.setRange(0, 100)
        self.progress.setValue(0)
        run_row.addWidget(self.run_button)
        run_row.addWidget(self.cancel_button)
        run_row.addWidget(self.progress, 1)
        layout.addLayout(run_row)

        # Log.
        log_header = QHBoxLayout()
        log_header.addWidget(QLabel(self.tr("Log:")))
        log_header.addStretch(1)
        button_clear_log = QPushButton(self.tr("Clear log"))
        button_clear_log.clicked.connect(lambda: self.log_view.clear())
        log_header.addWidget(button_clear_log)
        layout.addLayout(log_header)
        self.log_view = QPlainTextEdit()
        self.log_view.setReadOnly(True)
        self.log_view.setMaximumBlockCount(5000)
        self.log_view.setPlaceholderText(
            self.tr("The execution log will be shown here.")
        )
        layout.addWidget(self.log_view, 1)

        # Keep the default report name in sync with the input folder.
        self.input_edit.textChanged.connect(self._on_input_changed)
        self.output_name_edit.textEdited.connect(
            lambda: setattr(self, "_output_name_custom", True)
        )
        return page

    def _build_filter_tab(self) -> QWidget:
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)

        content = QWidget()
        layout = QVBoxLayout(content)

        intro = QLabel(
            self.tr(
                "Decide what happens to files by extension or by exact file "
                "name. These rules apply to the whole input folder."
            )
        )
        intro.setWordWrap(True)
        layout.addWidget(intro)

        # Extension filter: extract, mention only or ignore matching files.
        filter_group = QGroupBox(self.tr("File extension filter"))
        filter_layout = QVBoxLayout()

        filter_hint = QLabel(
            self.tr(
                "Rules are matched by extension or by exact file name. "
                "“Mention only” writes the path without extracting the code "
                "(useful for .svg icons, source maps or lock files); "
                "“Ignore completely” leaves the file out of the report. "
                "These rules override the built-in binary detection."
            )
        )
        filter_hint.setWordWrap(True)
        filter_layout.addWidget(filter_hint)

        filter_examples = QLabel(
            self.tr(
                "Examples: .svg → Mention only · .map → Ignore completely · "
                "package-lock.json → Mention only"
            )
        )
        filter_examples.setWordWrap(True)
        filter_layout.addWidget(filter_examples)

        self.filter_table = CopyableTableWidget(0, 2)
        self.filter_table.setHorizontalHeaderLabels(
            [self.tr("Extension or file"), self.tr("Action")]
        )
        self.filter_table.verticalHeader().setVisible(False)
        self.filter_table.setAlternatingRowColors(True)
        self.filter_table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )
        self.filter_table.setSelectionMode(
            QAbstractItemView.SelectionMode.ExtendedSelection
        )
        self.filter_table.setEditTriggers(
            QAbstractItemView.EditTrigger.DoubleClicked
            | QAbstractItemView.EditTrigger.EditKeyPressed
            | QAbstractItemView.EditTrigger.SelectedClicked
        )
        filter_header = self.filter_table.horizontalHeader()
        filter_header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        filter_header.setSectionResizeMode(
            1, QHeaderView.ResizeMode.ResizeToContents
        )
        self.filter_table.setMinimumHeight(220)
        filter_layout.addWidget(self.filter_table, 1)

        filter_buttons = QHBoxLayout()
        self.add_filter_button = QPushButton(self.tr("Add rule"))
        self.add_filter_button.setToolTip(
            self.tr("Add an empty rule and type an extension or file name")
        )
        self.add_filter_button.clicked.connect(self._add_empty_filter_rule)
        filter_buttons.addWidget(self.add_filter_button)

        self.add_common_filter_button = QPushButton(
            self.tr("Add common rules")
        )
        self.add_common_filter_button.setToolTip(
            self.tr(
                "Add common web and repository rules without changing the "
                "rules that are already listed"
            )
        )
        self.add_common_filter_button.clicked.connect(
            self._add_common_filter_rules
        )
        filter_buttons.addWidget(self.add_common_filter_button)

        self.remove_filter_button = QPushButton(self.tr("Remove selected"))
        self.remove_filter_button.clicked.connect(
            self._remove_selected_filter_rules
        )
        filter_buttons.addWidget(self.remove_filter_button)

        self.clear_filter_button = QPushButton(self.tr("Clear all rules"))
        self.clear_filter_button.clicked.connect(self._clear_filter_rules)
        filter_buttons.addWidget(self.clear_filter_button)
        filter_buttons.addStretch(1)
        filter_layout.addLayout(filter_buttons)

        filter_group.setLayout(filter_layout)
        layout.addWidget(filter_group, 1)

        self._add_filter_rules(DEFAULT_EXTENSION_RULES)

        scroll.setWidget(content)
        return scroll

    def _build_exclusions_tab(self) -> QWidget:
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)

        content = QWidget()
        layout = QVBoxLayout(content)

        intro = QLabel(
            self.tr(
                "Select up to {count} files or directories to exclude from "
                "the extraction. When a directory is excluded, everything "
                "inside it is skipped. Empty selectors are ignored."
            ).format(count=NUM_EXCLUSION_SELECTORS)
        )
        intro.setWordWrap(True)
        layout.addWidget(intro)

        # Option: reveal hidden entries (.git, .cache, ...) in the dialogs.
        options_row = QHBoxLayout()
        self.show_hidden_check = QCheckBox(
            self.tr("Show hidden files and folders")
        )
        self.show_hidden_check.setToolTip(
            self.tr("Reveal entries such as .git so they can be excluded")
        )
        self.show_hidden_check.setChecked(
            self.settings.value("exclusions/show_hidden", False, type=bool)
        )
        self.show_hidden_check.toggled.connect(
            lambda checked: self.settings.setValue(
                "exclusions/show_hidden", checked
            )
        )
        options_row.addWidget(self.show_hidden_check)
        self.add_multi_button = QPushButton(self.tr("Add multiple folders…"))
        self.add_multi_button.setToolTip(
            self.tr(
                "Select several folders at once and fill the exclusion "
                "selectors automatically"
            )
        )
        self.add_multi_button.clicked.connect(self._add_multiple_folders)
        options_row.addWidget(self.add_multi_button)
        options_row.addStretch(1)
        layout.addLayout(options_row)

        group = QGroupBox(self.tr("Files and directories to exclude"))
        grid = QGridLayout()
        grid.setHorizontalSpacing(8)
        grid.setVerticalSpacing(6)

        self.excl_edits: list = []
        self.excl_clear_buttons: list = []
        for index in range(NUM_EXCLUSION_SELECTORS):
            number = QLabel(str(index + 1))
            number.setAlignment(Qt.AlignmentFlag.AlignCenter)

            edit = QLineEdit()
            edit.setReadOnly(True)
            edit.setPlaceholderText(self.tr("Not selected"))
            edit.setToolTip(self.tr("Path that will be skipped in the extraction"))

            button = QPushButton(self.tr("Browse…"))
            menu = QMenu(button)
            action_dir = menu.addAction(self.tr("Exclude a directory…"))
            action_file = menu.addAction(self.tr("Exclude a file…"))
            action_dir.triggered.connect(
                lambda checked=False, row=index: self._select_exclusion(row, True)
            )
            action_file.triggered.connect(
                lambda checked=False, row=index: self._select_exclusion(row, False)
            )
            button.setMenu(menu)

            clear = QPushButton(self.tr("Clear"))
            clear.setEnabled(False)
            clear.clicked.connect(
                lambda checked=False, row=index: self._clear_exclusion(row)
            )

            # Row 0 is the header; the selectors start at row 1.
            grid.addWidget(number, index + 1, 0)
            grid.addWidget(edit, index + 1, 1)
            grid.addWidget(button, index + 1, 2)
            grid.addWidget(clear, index + 1, 3)
            self.excl_edits.append(edit)
            self.excl_clear_buttons.append(clear)

        grid.setColumnStretch(1, 1)

        # "Clear All" above the column of the Clear buttons (header row).
        self.header_clear_all_button = QPushButton(self.tr("Clear All"))
        self.header_clear_all_button.setToolTip(
            self.tr("Clear all selectors at once")
        )
        self.header_clear_all_button.clicked.connect(self._clear_all_exclusions)
        grid.addWidget(
            self.header_clear_all_button, 0, 3, Qt.AlignmentFlag.AlignRight
        )

        bottom = QHBoxLayout()
        bottom.addStretch(1)
        self.excl_status = QLabel()
        bottom.addWidget(self.excl_status)
        grid.addLayout(bottom, NUM_EXCLUSION_SELECTORS + 1, 0, 1, 4)

        group.setLayout(grid)
        layout.addWidget(group)
        layout.addStretch(1)

        scroll.setWidget(content)
        self._update_exclusion_status()
        return scroll

    # -- extension filter helpers ------------------------------------------

    def _add_filter_row(self, token: str, action: str) -> int:
        """Append one rule row and return its index."""
        row = self.filter_table.rowCount()
        self.filter_table.insertRow(row)

        item = QTableWidgetItem(token)
        item.setToolTip(
            self.tr(
                "Extension starting with a dot (.svg) or exact file name "
                "(package-lock.json)"
            )
        )
        self.filter_table.setItem(row, 0, item)

        # Literal strings keep the three options visible to pylupdate6.
        button = MenuOptionButton(
            [
                (self.tr("Extract content"), FILTER_EXTRACT),
                (self.tr("Mention only (path)"), FILTER_MENTION),
                (self.tr("Ignore completely"), FILTER_IGNORE),
            ],
            action if action in (FILTER_EXTRACT, FILTER_MENTION, FILTER_IGNORE)
            else FILTER_MENTION,
            self.tr("What to do with matching files"),
        )
        self.filter_table.setCellWidget(row, 1, button)
        return row

    def _add_filter_rules(self, rules: list) -> None:
        """Add the rules that are not already present (keeping user choices)."""
        existing = {
            normalize_filter_token(token)
            for token, _action in self._collect_extension_rules()
        }
        for token, action in rules:
            normalized = normalize_filter_token(token)
            if not normalized or normalized in existing:
                continue
            self._add_filter_row(normalized, action)
            existing.add(normalized)

    def _add_empty_filter_rule(self) -> None:
        row = self._add_filter_row("", FILTER_MENTION)
        self.filter_table.setCurrentCell(row, 0)
        item = self.filter_table.item(row, 0)
        if item is not None:
            self.filter_table.editItem(item)

    def _add_common_filter_rules(self) -> None:
        self._add_filter_rules(DEFAULT_EXTENSION_RULES)

    def _remove_selected_filter_rules(self) -> None:
        rows = sorted(
            {index.row() for index in self.filter_table.selectedIndexes()},
            reverse=True,
        )
        if not rows and self.filter_table.currentRow() >= 0:
            rows = [self.filter_table.currentRow()]
        for row in rows:
            self.filter_table.removeRow(row)

    def _clear_filter_rules(self) -> None:
        self.filter_table.setRowCount(0)

    def _collect_extension_rules(self) -> list:
        """Return the table as a list of (token, action) pairs."""
        rules = {}
        for row in range(self.filter_table.rowCount()):
            item = self.filter_table.item(row, 0)
            token = normalize_filter_token(item.text() if item else "")
            if not token:
                continue
            widget = self.filter_table.cellWidget(row, 1)
            action = (
                widget.currentData()
                if isinstance(widget, MenuOptionButton)
                else None
            )
            if action not in (FILTER_EXTRACT, FILTER_MENTION, FILTER_IGNORE):
                action = FILTER_MENTION
            rules[token] = action
        return list(rules.items())

    def _build_development_tab(self) -> QWidget:
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)

        content = QWidget()
        layout = QVBoxLayout(content)

        intro = QLabel(
            self.tr(
                "Folders and files that belong to a repository's tooling "
                "rather than to the project itself. They are matched by name, "
                "so nothing has to be selected by hand, and they are skipped "
                "wherever they appear in the tree."
            )
        )
        intro.setWordWrap(True)
        layout.addWidget(intro)

        self.skip_development_check = QCheckBox(
            self.tr("Skip development files and folders")
        )
        self.skip_development_check.setToolTip(
            self.tr(
                "When checked, the names below are left out of the report. "
                "Uncheck it to extract everything again."
            )
        )
        self.skip_development_check.setChecked(
            self.settings.value("development/enabled", True, type=bool)
        )
        self.skip_development_check.toggled.connect(
            lambda checked: self.settings.setValue("development/enabled", checked)
        )
        layout.addWidget(self.skip_development_check)

        group = QGroupBox(self.tr("Folders and files to skip"))
        group_layout = QVBoxLayout()

        hint = QLabel(
            self.tr(
                "Each entry is skipped together with everything inside it. "
                "The directory tree of the report is still written; only the "
                "content of these entries is left out."
            )
        )
        hint.setWordWrap(True)
        group_layout.addWidget(hint)

        test_note = QLabel(
            self.tr(
                "Tests are excluded by default. Uncheck the option above "
                "only when you want the AI to see expected behaviour, a "
                "failing test, or the project's test conventions."
            )
        )
        test_note.setWordWrap(True)
        group_layout.addWidget(test_note)

        self.dev_table = CopyableTableWidget(0, 2)
        self.dev_table.setHorizontalHeaderLabels(
            [self.tr("Name"), self.tr("Kind")]
        )
        self.dev_table.verticalHeader().setVisible(False)
        self.dev_table.setAlternatingRowColors(True)
        self.dev_table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )
        self.dev_table.setSelectionMode(
            QAbstractItemView.SelectionMode.ExtendedSelection
        )
        self.dev_table.setEditTriggers(
            QAbstractItemView.EditTrigger.DoubleClicked
            | QAbstractItemView.EditTrigger.EditKeyPressed
            | QAbstractItemView.EditTrigger.SelectedClicked
        )
        dev_header = self.dev_table.horizontalHeader()
        dev_header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        dev_header.setSectionResizeMode(
            1, QHeaderView.ResizeMode.ResizeToContents
        )
        self.dev_table.setMinimumHeight(240)
        group_layout.addWidget(self.dev_table, 1)

        dev_buttons = QHBoxLayout()
        self.add_dev_button = QPushButton(self.tr("Add entry"))
        self.add_dev_button.setToolTip(
            self.tr("Add an empty entry and type a folder or file name")
        )
        self.add_dev_button.clicked.connect(self._add_empty_development_rule)
        dev_buttons.addWidget(self.add_dev_button)

        self.restore_dev_button = QPushButton(
            self.tr("Restore default list")
        )
        self.restore_dev_button.setToolTip(
            self.tr(
                "Replace the list with the default development entries"
            )
        )
        self.restore_dev_button.clicked.connect(
            self._restore_development_defaults
        )
        dev_buttons.addWidget(self.restore_dev_button)

        self.remove_dev_button = QPushButton(self.tr("Remove selected"))
        self.remove_dev_button.clicked.connect(
            self._remove_selected_development
        )
        dev_buttons.addWidget(self.remove_dev_button)

        self.clear_dev_button = QPushButton(self.tr("Clear all"))
        self.clear_dev_button.clicked.connect(self._clear_development_rules)
        dev_buttons.addWidget(self.clear_dev_button)
        dev_buttons.addStretch(1)
        group_layout.addLayout(dev_buttons)

        group.setLayout(group_layout)
        layout.addWidget(group, 1)
        layout.addStretch(0)

        self._add_development_rules(DEFAULT_DEVELOPMENT_NAMES)

        scroll.setWidget(content)
        return scroll

    # -- development filter helpers ----------------------------------------

    def _add_development_row(
        self, token: str, kind: str, row: Optional[int] = None
    ) -> int:
        """Insert one development row and return its index.

        Without `row` the entry goes to the end of the table.
        """
        if row is None:
            row = self.dev_table.rowCount()
        self.dev_table.insertRow(row)

        item = QTableWidgetItem(token)
        item.setToolTip(
            self.tr(
                "Folder or file name, matched where it appears in the tree "
                "(.git, .venv, LICENSE, debian/copyright)"
            )
        )
        self.dev_table.setItem(row, 0, item)

        button = MenuOptionButton(
            [
                (self.tr("Folder"), "dir"),
                (self.tr("File"), "file"),
            ],
            kind if kind in ("dir", "file") else "dir",
            self.tr("Whether the name is a folder or a file"),
        )
        self.dev_table.setCellWidget(row, 1, button)
        return row

    def _add_development_rules(
        self, rules: list, prepend: bool = False
    ) -> None:
        """Add the development names that are not already listed.

        `prepend` is used when a new default arrives in a later version:
        saved entries keep their order, but new defaults such as `tests`
        appear at the top of the table.
        """
        existing = {
            (token.lower(), kind) for token, kind in self._collect_development_names()
        }
        new_rows = []
        for token, kind in rules:
            key = (str(token).strip().lower(), kind)
            if not key[0] or key in existing:
                continue
            new_rows.append((token, kind))
            existing.add(key)
        if prepend:
            for token, kind in reversed(new_rows):
                self._add_development_row(token, kind, 0)
        else:
            for token, kind in new_rows:
                self._add_development_row(token, kind)

    def _add_empty_development_rule(self) -> None:
        row = self._add_development_row("", "dir")
        self.dev_table.setCurrentCell(row, 0)
        item = self.dev_table.item(row, 0)
        if item is not None:
            self.dev_table.editItem(item)

    def _remove_selected_development(self) -> None:
        rows = sorted(
            {index.row() for index in self.dev_table.selectedIndexes()},
            reverse=True,
        )
        if not rows and self.dev_table.currentRow() >= 0:
            rows = [self.dev_table.currentRow()]
        for row in rows:
            self.dev_table.removeRow(row)

    def _clear_development_rules(self) -> None:
        self.dev_table.setRowCount(0)

    def _restore_development_defaults(self) -> None:
        self._clear_development_rules()
        self._add_development_rules(DEFAULT_DEVELOPMENT_NAMES)

    def _collect_development_names(self) -> list:
        """Return the table as a list of (name, kind) pairs."""
        names = {}
        for row in range(self.dev_table.rowCount()):
            item = self.dev_table.item(row, 0)
            token = item.text().strip() if item else ""
            if not token:
                continue
            widget = self.dev_table.cellWidget(row, 1)
            kind = (
                widget.currentData()
                if isinstance(widget, MenuOptionButton)
                else "dir"
            )
            if kind not in ("dir", "file"):
                kind = "dir"
            names[(token.lower(), kind)] = (token, kind)
        return list(names.values())

    # -- exclusions helpers ------------------------------------------------

    @staticmethod
    def _start_directory(path: str) -> str:
        """Return a directory usable as start path for the file dialogs.

        On Windows, portable use (a compiled .exe or a script copied out of
        the repository) opens the dialog in the folder that contains the
        program instead of Quick Access / the user profile. Linux and macOS
        already behave as expected, so they keep using the home folder.
        """
        if path and os.path.isdir(path):
            return path
        if path:
            parent = os.path.dirname(path)
            if parent and os.path.isdir(parent):
                return parent
        if sys.platform.startswith("win") and (
            is_frozen() or not is_home_install()
        ):
            folder = app_dir()
            if folder.is_dir():
                return str(folder)
        return str(Path.home())

    def _create_exclusion_dialog(self, is_directory: bool, start: str) -> QFileDialog:
        """Build the browse dialog used by the exclusion selectors.

        When "Show hidden files and folders" is enabled, the Qt widget dialog
        is forced (the native dialogs offer no public API to reveal hidden
        entries on every platform) and QDir.Hidden is added to its internal
        file system model, so entries like .git become selectable on
        Windows, Linux and macOS alike.
        """
        if is_directory:
            dialog = QFileDialog(self, self.tr("Select directory to exclude"), start)
            dialog.setFileMode(QFileDialog.FileMode.Directory)
            dialog.setOption(QFileDialog.Option.ShowDirsOnly, True)
        else:
            dialog = QFileDialog(self, self.tr("Select file to exclude"), start)
            dialog.setFileMode(QFileDialog.FileMode.ExistingFile)
            dialog.setNameFilter(self.tr("All files (*)"))

        if self.show_hidden_check.isChecked():
            dialog.setOption(QFileDialog.Option.DontUseNativeDialog, True)
            for model in dialog.findChildren(QFileSystemModel):
                model.setFilter(
                    model.filter() | QDir.Filter.Hidden | QDir.Filter.System
                )
        return dialog

    def _create_multi_folder_dialog(self, start: str) -> QFileDialog:
        """Build the picker used by "Add multiple folders…".

        The Qt widget dialog is always used (the native dialogs cannot
        select more than one directory), its list allows extended selection
        (Ctrl+Click / Shift+Click) and, when "Show hidden files and
        folders" is enabled, hidden folders like .git are visible too.
        """
        dialog = QFileDialog(self, self.tr("Select folders to exclude"), start)
        dialog.setFileMode(QFileDialog.FileMode.Directory)
        dialog.setOption(QFileDialog.Option.ShowDirsOnly, True)
        dialog.setOption(QFileDialog.Option.DontUseNativeDialog, True)
        if self.show_hidden_check.isChecked():
            for model in dialog.findChildren(QFileSystemModel):
                model.setFilter(
                    model.filter() | QDir.Filter.Hidden | QDir.Filter.System
                )
        for view in dialog.findChildren(QTreeView):
            view.setSelectionMode(
                QAbstractItemView.SelectionMode.ExtendedSelection
            )
        return dialog

    def _select_exclusion(self, row: int, is_directory: bool) -> None:
        current = self.excl_edits[row].text()
        start = self._start_directory(current or self.input_edit.text())

        dialog = self._create_exclusion_dialog(is_directory, start)
        if not dialog.exec():
            return
        selected = dialog.selectedFiles()
        if not selected:
            return
        path = selected[0]
        kind = "dir" if is_directory else "file"

        self.excl_edits[row].setText(path)
        self._excl_kinds[row] = kind
        self.excl_clear_buttons[row].setEnabled(True)
        self._update_exclusion_status()

    def _add_multiple_folders(self) -> None:
        """Open the multi-folder picker and fill empty selectors with it."""
        start = self._start_directory(self.input_edit.text())
        dialog = self._create_multi_folder_dialog(start)
        if not dialog.exec():
            return
        paths = dialog.selectedFiles()
        if not paths:
            return
        self._add_exclusion_paths(paths, "dir")

    def _add_exclusion_paths(self, paths: list, kind: str) -> None:
        """Put `paths` into the first empty selectors (duplicates skipped)."""
        existing = {
            os.path.normpath(edit.text().strip())
            for edit in self.excl_edits
            if edit.text().strip()
        }
        missing = 0
        for path in paths:
            normalized = os.path.normpath(path)
            if normalized in existing:
                continue
            row = next(
                (
                    index
                    for index, edit in enumerate(self.excl_edits)
                    if not edit.text().strip()
                ),
                None,
            )
            if row is None:
                missing += 1
                continue
            self.excl_edits[row].setText(path)
            self._excl_kinds[row] = kind
            self.excl_clear_buttons[row].setEnabled(True)
            existing.add(normalized)
        self._update_exclusion_status()
        if missing:
            QMessageBox.information(
                self,
                self.tr("Selectors full"),
                self.tr(
                    "{missing} of the {selected} selected folders could not "
                    "be added: all {total} selectors are in use."
                ).format(
                    missing=missing,
                    selected=len(paths),
                    total=NUM_EXCLUSION_SELECTORS,
                ),
            )

    def _clear_exclusion(self, row: int) -> None:
        self.excl_edits[row].clear()
        self._excl_kinds[row] = None
        self.excl_clear_buttons[row].setEnabled(False)
        self._update_exclusion_status()

    def _clear_all_exclusions(self) -> None:
        for row in range(NUM_EXCLUSION_SELECTORS):
            self._clear_exclusion(row)

    def _update_exclusion_status(self) -> None:
        used = sum(1 for edit in self.excl_edits if edit.text().strip())
        self.excl_status.setText(
            self.tr("{used} of {total} selectors in use").format(
                used=used, total=NUM_EXCLUSION_SELECTORS
            )
        )

    def _collect_exclusions(self) -> list:
        entries = []
        for row, edit in enumerate(self.excl_edits):
            path = edit.text().strip()
            if not path:
                continue
            is_directory = self._excl_kinds[row] != "file"
            entries.append((path, is_directory))
        return entries

    # -- menus and themes --------------------------------------------------

    def _build_menus(self) -> None:
        file_menu = self.menuBar().addMenu(self.tr("&File"))
        quit_action = QAction(self.tr("&Quit"), self)
        quit_action.setShortcut(QKeySequence.StandardKey.Quit)
        quit_action.setMenuRole(QAction.MenuRole.QuitRole)
        quit_action.triggered.connect(self.close)
        file_menu.addAction(quit_action)

        view_menu = self.menuBar().addMenu(self.tr("&View"))
        theme_menu = view_menu.addMenu(self.tr("&Theme"))
        self.theme_group = QActionGroup(self)
        self.light_action = QAction(self.tr("&Light"), self)
        self.dark_action = QAction(self.tr("&Dark"), self)
        for action in (self.light_action, self.dark_action):
            action.setCheckable(True)
            self.theme_group.addAction(action)
            theme_menu.addAction(action)

        dark = self.settings.value("theme/dark", False, type=bool)
        (self.dark_action if dark else self.light_action).setChecked(True)
        self.light_action.triggered.connect(lambda: self._apply_theme(False))
        self.dark_action.triggered.connect(lambda: self._apply_theme(True))

        help_menu = self.menuBar().addMenu(self.tr("&Help"))
        about_action = QAction(
            self.tr("&About {name}…").format(name=APP_NAME), self
        )
        about_action.setMenuRole(QAction.MenuRole.AboutRole)
        about_action.triggered.connect(self._show_about)
        help_menu.addAction(about_action)

    def _apply_theme(self, dark: bool) -> None:
        """Switch between the light and dark themes."""
        app = QApplication.instance()
        if app is not None:
            app.setPalette(build_palette(dark))
        self.settings.setValue("theme/dark", dark)
        # The menu actions only exist after _build_menus() has run.
        if getattr(self, "dark_action", None) is not None:
            action = self.dark_action if dark else self.light_action
            if not action.isChecked():
                action.setChecked(True)

    def _show_about(self) -> None:
        dialog = QDialog(self)
        dialog.setWindowTitle(self.tr("About {name}").format(name=APP_NAME))
        layout = QVBoxLayout(dialog)
        layout.addWidget(AboutWidget(dialog))
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        buttons.rejected.connect(dialog.reject)
        buttons.accepted.connect(dialog.accept)
        layout.addWidget(buttons)
        dialog.resize(760, 360)
        dialog.exec()

    # -- folder / file selectors -------------------------------------------

    def _browse_input_folder(self) -> None:
        start = self._start_directory(self.input_edit.text())
        path = QFileDialog.getExistingDirectory(
            self, self.tr("Select input folder"), start
        )
        if path:
            self.input_edit.setText(path)

    def _browse_output_folder(self) -> None:
        start = self._start_directory(self.output_edit.text())
        path = QFileDialog.getExistingDirectory(
            self, self.tr("Select output folder"), start
        )
        if path:
            self.output_edit.setText(path)

    def _browse_output_file(self) -> None:
        start_dir = self._start_directory(self.output_edit.text())
        suggested = self.output_name_edit.text().strip() or f"{APP_ID}_src.txt"
        path, _selected = QFileDialog.getSaveFileName(
            self,
            self.tr("Select output file"),
            os.path.join(start_dir, suggested),
            self.tr("Text files (*.txt);;All files (*)"),
        )
        if not path:
            return
        folder, name = os.path.split(path)
        self.output_name_edit.setText(name)
        self._output_name_custom = True
        if folder:
            self.output_edit.setText(folder)

    def _on_input_changed(self, text: str) -> None:
        """Suggest the output folder and the report name for a new input."""
        if self._restoring or not text.strip():
            return
        if not self.output_edit.text().strip():
            parent = os.path.dirname(os.path.normpath(text))
            if parent:
                self.output_edit.setText(parent)
        if not self._output_name_custom:
            base = os.path.basename(os.path.normpath(text))
            if base:
                self.output_name_edit.setText(f"{base}_src.txt")

    # -- tree preview (Source and destination tree) --------------------------

    def _browse_tree_folder(self, index: int) -> None:
        """Open the folder picker of one of the tree selectors."""
        start = self._start_directory(
            self.tree_edits[index].text() or self.input_edit.text()
        )
        path = QFileDialog.getExistingDirectory(
            self, self.tr("Select folder to list"), start
        )
        if path:
            self.tree_edits[index].setText(path)

    # -- quick setup (new location) -----------------------------------------

    def remember_launch_dir(self) -> bool:
        """Store the launch folder and flush the settings file.

        Writing the file right away means the portable .ini exists as soon
        as the program starts, even if the process is killed later (no
        closeEvent, no aboutToQuit) or the run crashes.

        Returns True when this is a different folder from the last run.
        """
        current = str(app_dir())
        last = self.settings.value("app/launch_dir", "", type=str)
        self.settings.setValue("app/launch_dir", current)
        self.settings.sync()
        return os.path.normcase(os.path.normpath(last)) != os.path.normcase(
            os.path.normpath(current)
        )

    def quick_setup_if_needed(self) -> None:
        """Offer a quick setup when the program runs from a new location.

        Every time extract_text_gui.py is launched from a directory other
        than the last known one (for example after copying the file into
        a new repository), a small dialog lets the user choose the input
        folder among the folders of that location; the output file is
        named <folder>_src.txt and the output folder becomes the new
        location itself.
        """
        current = str(app_dir())
        # Remember the location whether the setup is applied or skipped,
        # so the dialog appears only when the location really changes.
        if not self.remember_launch_dir():
            return

        dialog = QuickSetupDialog(current, self)
        if not dialog.exec():
            return
        input_path = dialog.selected_input_folder()
        if not input_path:
            return
        self.input_edit.setText(input_path)
        self.output_edit.setText(current)
        base = os.path.basename(os.path.normpath(input_path))
        if base:
            self.output_name_edit.setText(f"{base}_src.txt")
            self._output_name_custom = False
        self.statusBar().showMessage(
            self.tr("Quick setup applied: input folder {folder}").format(
                folder=input_path
            )
        )

    # -- extraction control ------------------------------------------------

    def _append_log(self, message: str) -> None:
        self.log_view.appendPlainText(f"[{time.strftime('%H:%M:%S')}] {message}")

    def _set_running(self, running: bool) -> None:
        self.run_button.setEnabled(not running)
        self.cancel_button.setEnabled(running)
        self.button_input.setEnabled(not running)
        self.button_output.setEnabled(not running)
        self.button_name.setEnabled(not running)
        if running:
            self.progress.setValue(0)

    def _start_extraction(self) -> None:
        if self.worker is not None and self.worker.isRunning():
            return

        input_dir = self.input_edit.text().strip()
        if not input_dir or not os.path.isdir(input_dir):
            QMessageBox.warning(
                self,
                self.tr("Invalid input folder"),
                self.tr("The input folder does not exist:\n{path}").format(
                    path=input_dir or "—"
                ),
            )
            return

        output_dir = self.output_edit.text().strip()
        if not output_dir:
            QMessageBox.warning(
                self,
                self.tr("Missing output folder"),
                self.tr("Please choose an output folder for the report."),
            )
            return

        file_name = self.output_name_edit.text().strip()
        if not file_name:
            QMessageBox.warning(
                self,
                self.tr("Missing output file"),
                self.tr("Please enter an output file name."),
            )
            return

        output_file = (
            file_name
            if os.path.isabs(file_name)
            else os.path.join(output_dir, file_name)
        )

        if is_path_within(output_file, input_dir):
            QMessageBox.warning(
                self,
                self.tr("Output inside the input folder"),
                self.tr(
                    "The report cannot be saved inside the input folder:\n"
                    "{path}\n\n"
                    "Choose an output folder outside the input folder so that "
                    "the files being analyzed are never overwritten."
                ).format(path=output_file),
            )
            return

        self._append_log(
            self.tr("Extraction started: {source} → {target}").format(
                source=input_dir, target=output_file
            )
        )
        self.statusBar().showMessage(self.tr("Extracting…"))
        self._set_running(True)

        tree_folders = [
            edit.text().strip()
            for edit in self.tree_edits
            if edit.text().strip()
        ]
        self.worker = ExtractionWorker(
            input_dir,
            output_file,
            self._collect_exclusions(),
            tree_folders,
            self._collect_extension_rules(),
            self.skip_development_check.isChecked(),
            self._collect_development_names(),
        )
        self.worker.log_message.connect(self._append_log)
        self.worker.progress_changed.connect(self.progress.setValue)
        self.worker.cancelled.connect(self._on_worker_cancelled)
        self.worker.result_ready.connect(self._on_worker_result)
        self.worker.start()

    def _cancel_extraction(self) -> None:
        if self.worker is not None and self.worker.isRunning():
            self.cancel_button.setEnabled(False)
            self.worker.requestInterruption()
            self.statusBar().showMessage(self.tr("Cancelling…"))

    def _on_worker_result(self, success: bool, message: str) -> None:
        self._append_log(message)
        self._set_running(False)
        self.statusBar().showMessage(message)
        if not success:
            QMessageBox.warning(self, APP_NAME, message)

    def _on_worker_cancelled(self, message: str) -> None:
        self._append_log(message)
        self._set_running(False)
        self.statusBar().showMessage(message)

    # -- settings ----------------------------------------------------------

    @staticmethod
    def _read_list(settings: QSettings, key: str) -> list:
        value = settings.value(key, [])
        if value is None:
            return []
        if isinstance(value, str):
            return [value]
        return list(value)

    def _restore_settings(self) -> None:
        self._restoring = True
        try:
            geometry = self.settings.value("window/geometry")
            if geometry is not None:
                self.restoreGeometry(geometry)

            self.input_edit.setText(self.settings.value("paths/input", "", type=str))
            self.output_edit.setText(
                self.settings.value("paths/output", "", type=str)
            )
            self.output_name_edit.setText(
                self.settings.value("paths/output_name", "", type=str)
            )
            self._output_name_custom = self.settings.value(
                "paths/output_name_custom", False, type=bool
            )

            paths = self._read_list(self.settings, "exclusions/paths")
            kinds = self._read_list(self.settings, "exclusions/kinds")
            for row, path in enumerate(paths[:NUM_EXCLUSION_SELECTORS]):
                if not path:
                    continue
                self.excl_edits[row].setText(path)
                kind = kinds[row] if row < len(kinds) else None
                self._excl_kinds[row] = kind if kind in ("dir", "file") else "dir"
                self.excl_clear_buttons[row].setEnabled(True)

            if self.settings.value("filters/configured", False, type=bool):
                self._clear_filter_rules()
                tokens = self._read_list(self.settings, "filters/extensions")
                actions = self._read_list(self.settings, "filters/actions")
                for row, token in enumerate(tokens):
                    action = (
                        actions[row]
                        if row < len(actions)
                        else FILTER_MENTION
                    )
                    if normalize_filter_token(token):
                        self._add_filter_row(token, action)
                # Rules added in a later version (for example .ts) are
                # appended to the saved ones: the user's own choices are
                # kept, but the new defaults are not lost.
                self._add_filter_rules(DEFAULT_EXTENSION_RULES)

            if self.settings.value("development/configured", False, type=bool):
                self._clear_development_rules()
                dev_names = self._read_list(self.settings, "development/names")
                dev_kinds = self._read_list(self.settings, "development/kinds")
                for row, token in enumerate(dev_names):
                    kind = (
                        dev_kinds[row] if row < len(dev_kinds) else "dir"
                    )
                    if str(token).strip():
                        self._add_development_row(token, kind)
                # Entries added in a later version go to the top; the user's
                # own list is kept in the order they saved it.
                self._add_development_rules(
                    DEFAULT_DEVELOPMENT_NAMES, prepend=True
                )
                self.skip_development_check.setChecked(
                    self.settings.value("development/enabled", True, type=bool)
                )
        finally:
            self._restoring = False
        self._update_exclusion_status()

    def _save_settings(self) -> None:
        self.settings.setValue("window/geometry", self.saveGeometry())
        self.settings.setValue("paths/input", self.input_edit.text())
        self.settings.setValue("paths/output", self.output_edit.text())
        self.settings.setValue("paths/output_name", self.output_name_edit.text())
        self.settings.setValue("paths/output_name_custom", self._output_name_custom)
        self.settings.setValue(
            "exclusions/paths",
            [edit.text().strip() for edit in self.excl_edits if edit.text().strip()],
        )
        self.settings.setValue(
            "exclusions/kinds",
            [
                self._excl_kinds[row]
                for row, edit in enumerate(self.excl_edits)
                if edit.text().strip()
            ],
        )
        filter_rules = self._collect_extension_rules()
        self.settings.setValue(
            "filters/extensions", [token for token, _action in filter_rules]
        )
        self.settings.setValue(
            "filters/actions", [action for _token, action in filter_rules]
        )
        self.settings.setValue("filters/configured", True)
        development = self._collect_development_names()
        self.settings.setValue(
            "development/names", [token for token, _kind in development]
        )
        self.settings.setValue(
            "development/kinds", [kind for _token, kind in development]
        )
        self.settings.setValue("development/configured", True)
        # Write the file right away instead of waiting for the process to
        # end, so the portable .ini appears as soon as settings are saved.
        self.settings.sync()

    def closeEvent(self, event: QCloseEvent) -> None:  # noqa: N802 (Qt naming)
        # Stop the background thread before closing.
        if self.worker is not None and self.worker.isRunning():
            self.worker.requestInterruption()
            self.worker.wait(5000)

        # Remove the translators before they are destroyed with the window.
        app = QApplication.instance()
        if app is not None:
            if self.translator is not None:
                app.removeTranslator(self.translator)
            if self.app_translator is not None:
                app.removeTranslator(self.app_translator)

        self.save_settings_once()
        event.accept()

    def save_settings_once(self) -> None:
        """Save the preferences, at most once per session.

        Called both from closeEvent() and from QApplication.aboutToQuit, so
        the portable .ini is written even when the window is closed by the
        system (session end, shutdown) and closeEvent never runs.
        """
        if getattr(self, "_settings_saved", False):
            return
        self._settings_saved = True
        try:
            self._save_settings()
        except (OSError, RuntimeError):
            # A read-only location must never prevent the program from
            # closing; QSettings already keeps the values in memory.
            pass


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setApplicationVersion(APP_VERSION)
    app.setOrganizationName(ORG_NAME)
    # Used by QStandardPaths to build the per-user configuration folder.
    app.setOrganizationDomain(f"{ORG_NAME}.local")
    # Fusion gives the same look (and working themes) on Windows, Linux
    # and macOS.
    app.setStyle("Fusion")

    # Set WTE_DEBUG=1 to see where the settings file is written. Useful to
    # check a portable .exe or AppImage without opening the About dialog.
    debug = bool(os.environ.get("WTE_DEBUG"))
    if debug:
        print(f"frozen={is_frozen()} app_dir={app_dir()}", flush=True)
        print(f"settings={settings_path()}", flush=True)

    window = MainWindow()
    window.show()
    if debug:
        print(f"settings_exists={window._settings_path.is_file()}", flush=True)
    # Save the preferences even when the application quits without a
    # closeEvent() (session end, shutdown, qApp.quit()).
    app.aboutToQuit.connect(window.save_settings_once)
    # Offer the quick setup when the program runs from a new location.
    window.quick_setup_if_needed()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())



#!/usr/bin/env python3
"""Tests for text detection, encoding fallbacks and output-path safety."""

import codecs
import inspect
import os
import subprocess
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import extract_text  # noqa: E402
import extract_text_gui  # noqa: E402


def _both_readers(path: Path):
    """Return the CLI and GUI readings of the same file."""
    return (
        extract_text.leer_archivo_texto(str(path)),
        extract_text_gui.read_text_file(str(path)),
    )


def test_utf8_bom_is_removed(tmp_path: Path) -> None:
    path = tmp_path / "page.html"
    path.write_bytes(codecs.BOM_UTF8 + "<p>café</p>".encode("utf-8"))

    cli_text, gui_text = _both_readers(path)
    assert cli_text == "<p>café</p>"
    assert gui_text == "<p>café</p>"


def test_windows_1252_fallback(tmp_path: Path) -> None:
    path = tmp_path / "notas.txt"
    path.write_bytes("Informe: café, niño, acción".encode("cp1252"))

    cli_text, gui_text = _both_readers(path)
    assert cli_text == "Informe: café, niño, acción"
    assert gui_text == "Informe: café, niño, acción"


def test_utf16_bom_is_supported(tmp_path: Path) -> None:
    path = tmp_path / "unicode.txt"
    path.write_bytes("Hola, ñandú".encode("utf-16"))

    cli_text, gui_text = _both_readers(path)
    assert cli_text == "Hola, ñandú"
    assert gui_text == "Hola, ñandú"


def test_binary_with_nul_is_skipped(tmp_path: Path) -> None:
    path = tmp_path / "image.bin"
    path.write_bytes(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")

    assert _both_readers(path) == (None, None)


def test_binary_control_bytes_are_skipped(tmp_path: Path) -> None:
    path = tmp_path / "data.bin"
    path.write_bytes(b"\x01\x02\x03\x04\x05" * 100)

    assert _both_readers(path) == (None, None)


def test_plain_text_with_tabs_and_newlines_is_readable(tmp_path: Path) -> None:
    path = tmp_path / "code.py"
    path.write_bytes(b"def main():\n\treturn 1\n")

    cli_text, gui_text = _both_readers(path)
    assert cli_text == "def main():\n\treturn 1\n"
    assert gui_text == "def main():\n\treturn 1\n"


def test_output_inside_input_is_rejected(tmp_path: Path) -> None:
    input_dir = tmp_path / "page"
    input_dir.mkdir()
    (input_dir / "index.html").write_text("<html>Hello</html>", encoding="utf-8")
    output = input_dir / "report.txt"

    result = subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "extract_text.py"),
            str(input_dir),
            "-o",
            str(output),
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    assert result.returncode == 1
    assert "cannot be inside" in result.stderr
    assert not output.exists()


def test_output_cannot_overwrite_a_source_file(tmp_path: Path) -> None:
    input_dir = tmp_path / "page"
    input_dir.mkdir()
    source = input_dir / "index.html"
    original = "<html>Do not overwrite me</html>"
    source.write_text(original, encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "extract_text.py"),
            str(input_dir),
            "-o",
            str(source),
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    assert result.returncode == 1
    assert source.read_text(encoding="utf-8") == original


def test_cli_extracts_ansi_file_outside_input(tmp_path: Path) -> None:
    input_dir = tmp_path / "page"
    input_dir.mkdir()
    (input_dir / "index.html").write_text(
        "<html>Hola</html>", encoding="utf-8"
    )
    (input_dir / "notas.txt").write_bytes("café".encode("cp1252"))
    output = tmp_path / "report.txt"

    result = subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "extract_text.py"),
            str(input_dir),
            "-o",
            str(output),
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    assert result.returncode == 0, result.stderr
    report = output.read_text(encoding="utf-8")
    assert "Hola" in report
    assert "café" in report
    assert "\ufeff" not in report


def test_gui_path_containment_helper(tmp_path: Path) -> None:
    input_dir = tmp_path / "page"
    input_dir.mkdir()
    nested = input_dir / "sub" / "report.txt"
    sibling = tmp_path / "report.txt"

    assert extract_text_gui.is_path_within(str(nested), str(input_dir))
    assert not extract_text_gui.is_path_within(str(sibling), str(input_dir))
    assert extract_text.esta_dentro_de(str(nested), str(input_dir))
    assert not extract_text.esta_dentro_de(str(sibling), str(input_dir))


# ---------------------------------------------------------------------------
# Extension filter
# ---------------------------------------------------------------------------


def _action(path: str, rules) -> str:
    return extract_text_gui.extension_action(path, list(rules))


def test_extension_filter_normalizes_tokens() -> None:
    normalize = extract_text_gui.normalize_filter_token

    assert normalize("  .SVG  ") == ".svg"
    assert normalize("*.Min.JS") == ".min.js"
    assert normalize("PACKAGE-LOCK.JSON") == "package-lock.json"


def test_default_rules_mention_svg_and_lock_files() -> None:
    rules = extract_text_gui.DEFAULT_EXTENSION_RULES

    assert _action("site/assets/diseno.svg", rules) == (
        extract_text_gui.FILTER_MENTION
    )
    assert _action("package-lock.json", rules) == extract_text_gui.FILTER_MENTION
    assert _action("assets/app.min.js", rules) == extract_text_gui.FILTER_MENTION
    assert _action("page.html", rules) == extract_text_gui.FILTER_EXTRACT


def test_exact_file_name_beats_suffix_rule() -> None:
    rules = [
        (".json", extract_text_gui.FILTER_IGNORE),
        ("package-lock.json", extract_text_gui.FILTER_MENTION),
    ]

    assert _action("package-lock.json", rules) == extract_text_gui.FILTER_MENTION
    assert _action("data.json", rules) == extract_text_gui.FILTER_IGNORE


def test_longest_suffix_wins() -> None:
    rules = [
        (".js", extract_text_gui.FILTER_IGNORE),
        (".min.js", extract_text_gui.FILTER_MENTION),
    ]

    assert _action("app.min.js", rules) == extract_text_gui.FILTER_MENTION
    assert _action("app.js", rules) == extract_text_gui.FILTER_IGNORE


def test_later_duplicate_rule_overrides_earlier_one() -> None:
    rules = [
        (".map", extract_text_gui.FILTER_MENTION),
        (".map", extract_text_gui.FILTER_IGNORE),
    ]

    assert _action("app.js.map", rules) == extract_text_gui.FILTER_IGNORE


def test_binary_extension_defaults_to_mention_only() -> None:
    assert _action("photo.png", []) == extract_text_gui.FILTER_MENTION


def test_explicit_extract_rule_overrides_binary_default(tmp_path: Path) -> None:
    path = tmp_path / "icon.svg"
    path.write_text("<svg><path d='M0 0'/></svg>", encoding="utf-8")
    rules = [(".svg", extract_text_gui.FILTER_EXTRACT)]

    assert _action(str(path), rules) == extract_text_gui.FILTER_EXTRACT
    assert extract_text_gui.read_text_file(str(path), force=True) == (
        "<svg><path d='M0 0'/></svg>"
    )


def test_worker_mentions_and_ignores_filtered_files(tmp_path: Path) -> None:
    from PyQt6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication([])

    input_dir = tmp_path / "page"
    input_dir.mkdir()
    (input_dir / "index.html").write_text("<html>Hola</html>", encoding="utf-8")
    (input_dir / "icon.svg").write_text(
        "<svg><path d='M0 0'/></svg>", encoding="utf-8"
    )
    (input_dir / "app.js.map").write_text('{"version": 3}', encoding="utf-8")
    (input_dir / "app.min.js").write_text("minified()", encoding="utf-8")
    output = tmp_path / "report.txt"

    rules = list(extract_text_gui.DEFAULT_EXTENSION_RULES) + [
        (".map", extract_text_gui.FILTER_IGNORE)
    ]
    worker = extract_text_gui.ExtractionWorker(
        str(input_dir), str(output), [], [], rules
    )
    logs = []
    results = {}
    worker.log_message.connect(logs.append)
    worker.result_ready.connect(
        lambda ok, message: results.update(ok=ok, message=message)
    )
    worker.run()

    report = output.read_text(encoding="utf-8")
    assert results["ok"] is True
    assert "<html>Hola</html>" in report
    assert "icon.svg" in report
    assert "<path d=" not in report
    assert "app.js.map" not in report
    assert "minified()" not in report
    assert any("[ignored by extension filter]" in line for line in logs)
    assert any("[mentioned only]" in line for line in logs)
    assert app is not None


# ---------------------------------------------------------------------------
# Development files
# ---------------------------------------------------------------------------


def test_ts_translation_sources_are_mentioned_only() -> None:
    """Qt .ts files are long XML: the path is enough."""
    rules = extract_text_gui.DEFAULT_EXTENSION_RULES

    assert _action("translations/es_ES.ts", rules) == (
        extract_text_gui.FILTER_MENTION
    )
    assert _action("translations/en_US.ts", rules) == (
        extract_text_gui.FILTER_MENTION
    )


def test_development_names_match_by_base_name() -> None:
    is_dev = extract_text_gui.is_development_entry

    assert is_dev(".git", True)
    assert is_dev(".venv", True)
    assert is_dev("node_modules", True)
    assert is_dev("__pycache__", True)
    assert is_dev("LICENSE", False)
    assert is_dev("license.txt", False)  # case-insensitive


def test_development_entries_are_case_insensitive() -> None:
    is_dev = extract_text_gui.is_development_entry

    assert is_dev(".GIT", True)
    assert is_dev("Node_Modules", True)
    assert is_dev("License", False)


def test_development_folders_do_not_match_files() -> None:
    """`build` and `dist` are dropped as folders, so a file may keep them."""
    is_dev = extract_text_gui.is_development_entry

    assert is_dev("build", True) is True
    assert is_dev("dist", True) is True
    assert is_dev("build", False) is False
    assert is_dev("dist", False) is False


def test_development_files_do_not_match_folders() -> None:
    is_dev = extract_text_gui.is_development_entry

    assert is_dev("LICENSE", False) is True
    assert is_dev("LICENSE", True) is False


def test_development_matching_needs_the_exact_name() -> None:
    """A file whose name merely starts like LICENSE is still extracted."""
    is_dev = extract_text_gui.is_development_entry

    assert is_dev("LICENSE_COPIA", False) is False
    assert is_dev("LICENSE-MIT", False) is False
    assert is_dev("main.py", False) is False


def test_debian_copyright_is_a_default_development_entry() -> None:
    """Packaging metadata from Debian repos must be skipped out of the box."""
    assert ("debian/copyright", "file") in (
        extract_text_gui.DEFAULT_DEVELOPMENT_NAMES
    )


def test_development_path_entries_match_only_that_relative_path() -> None:
    """A path entry is narrower than a bare file name."""
    is_dev = extract_text_gui.is_development_entry

    assert is_dev("debian/copyright", False) is True
    assert is_dev("Debian/COPYRIGHT", False) is True  # case-insensitive
    assert is_dev("pkg/debian/copyright", False) is True  # nested folder
    assert is_dev("copyright", False) is False
    assert is_dev("docs/copyright", False) is False
    assert is_dev("debian/changelog", False) is False
    assert is_dev("debian/copyright", True) is False  # kind is respected


def test_test_folders_are_the_first_development_defaults() -> None:
    """Test suites are the first entries shown in the tab."""
    assert extract_text_gui.DEFAULT_DEVELOPMENT_NAMES[:2] == (
        ("tests", "dir"),
        ("tests_py", "dir"),
    )
    is_dev = extract_text_gui.is_development_entry
    assert is_dev("tests", True) is True
    assert is_dev("tests_py", True) is True


def test_new_defaults_go_to_top_of_saved_development_list(
    tmp_path: Path, monkeypatch
) -> None:
    """A saved list keeps its order, but new defaults appear first."""
    from PyQt6.QtCore import QSettings
    from PyQt6.QtWidgets import QApplication

    settings_file = tmp_path / extract_text_gui.SETTINGS_FILE_NAME
    settings = QSettings(str(settings_file), QSettings.Format.IniFormat)
    settings.setValue("development/configured", True)
    settings.setValue("development/names", ["custom"])
    settings.setValue("development/kinds", ["dir"])
    settings.sync()
    monkeypatch.setattr(
        extract_text_gui,
        "settings_path",
        lambda directory=None: settings_file,
    )

    app = QApplication.instance() or QApplication([])
    window = extract_text_gui.MainWindow()
    try:
        tokens = [
            window.dev_table.item(row, 0).text()
            for row in range(window.dev_table.rowCount())
        ]
        assert tokens[:2] == ["tests", "tests_py"]
        assert "custom" in tokens
    finally:
        window.close()
    assert app is not None


def test_development_note_and_labels_can_be_copied(
    tmp_path: Path, monkeypatch
) -> None:
    """No text in the GUI should be trapped inside a non-selectable label."""
    from PyQt6.QtCore import QCoreApplication, Qt
    from PyQt6.QtWidgets import QApplication, QLabel

    monkeypatch.setattr(
        extract_text_gui,
        "settings_path",
        lambda directory=None: tmp_path / extract_text_gui.SETTINGS_FILE_NAME,
    )
    app = QApplication.instance() or QApplication([])
    window = extract_text_gui.MainWindow()
    try:
        labels = [
            label
            for label in window.findChildren(QLabel)
            if label.text() and label.pixmap().isNull()
        ]
        assert labels
        assert all(
            label.textInteractionFlags()
            & Qt.TextInteractionFlag.TextSelectableByMouse
            for label in labels
        )
        note_source = (
            "Tests are excluded by default. Uncheck the option above "
            "only when you want the AI to see expected behaviour, a "
            "failing test, or the project's test conventions."
        )
        note_text = QCoreApplication.translate("MainWindow", note_source)
        assert any(note_text in label.text() for label in labels)
    finally:
        window.close()

    about = extract_text_gui.AboutWidget()
    about_labels = [
        label for label in about.findChildren(QLabel) if label.text()
    ]
    assert about_labels
    assert all(
        label.textInteractionFlags()
        & Qt.TextInteractionFlag.TextSelectableByMouse
        for label in about_labels
    )

    setup = extract_text_gui.QuickSetupDialog(str(tmp_path))
    setup_labels = [
        label for label in setup.findChildren(QLabel) if label.text()
    ]
    assert setup_labels
    assert all(
        label.textInteractionFlags()
        & Qt.TextInteractionFlag.TextSelectableByMouse
        for label in setup_labels
    )
    assert app is not None


def test_rule_tables_copy_selected_cells_with_ctrl_c(
    tmp_path: Path, monkeypatch
) -> None:
    """The two rule tables must not trap their text either."""
    from PyQt6.QtCore import QEvent, Qt
    from PyQt6.QtGui import QKeyEvent
    from PyQt6.QtWidgets import QApplication

    monkeypatch.setattr(
        extract_text_gui,
        "settings_path",
        lambda directory=None: tmp_path / extract_text_gui.SETTINGS_FILE_NAME,
    )
    app = QApplication.instance() or QApplication([])
    window = extract_text_gui.MainWindow()
    def copy_first_row(table) -> str:
        table.selectRow(0)
        app.clipboard().clear()
        table.keyPressEvent(
            QKeyEvent(
                QEvent.Type.KeyPress,
                Qt.Key.Key_C,
                Qt.KeyboardModifier.ControlModifier,
            )
        )
        return app.clipboard().text()

    try:
        assert copy_first_row(window.dev_table).startswith("tests")
        assert copy_first_row(window.filter_table)
    finally:
        window.close()
    assert app is not None


def test_development_entries_are_enabled_by_default(tmp_path: Path, monkeypatch) -> None:
    """The "Development files" tab starts checked."""
    from PyQt6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication([])
    monkeypatch.setattr(
        extract_text_gui,
        "settings_path",
        lambda directory=None: tmp_path / extract_text_gui.SETTINGS_FILE_NAME,
    )
    window = extract_text_gui.MainWindow()
    try:
        assert window.skip_development_check.isChecked() is True
        assert window.dev_table.rowCount() > 0
        tokens = [
            window.dev_table.item(row, 0).text()
            for row in range(window.dev_table.rowCount())
        ]
        assert tokens[:2] == ["tests", "tests_py"]
        assert "debian/copyright" in tokens
    finally:
        window.close()
    assert app is not None


def test_worker_skips_development_folders_and_files(tmp_path: Path) -> None:
    from PyQt6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication([])

    input_dir = tmp_path / "repo"
    input_dir.mkdir()
    (input_dir / "main.py").write_text("print(1)", encoding="utf-8")
    (input_dir / "LICENSE").write_text("MIT License text", encoding="utf-8")
    packaging = input_dir / "debian"
    packaging.mkdir()
    (packaging / "copyright").write_text(
        "Debian packaging metadata", encoding="utf-8"
    )
    docs = input_dir / "docs"
    docs.mkdir()
    (docs / "copyright").write_text("Project copyright text", encoding="utf-8")
    for folder, name in (
        (".git", "config"),
        (".venv", "site.py"),
        ("node_modules", "index.js"),
        ("__pycache__", "main.pyc"),
    ):
        target = input_dir / folder
        target.mkdir()
        (target / name).write_text("secret content", encoding="utf-8")
    output = tmp_path / "report.txt"

    worker = extract_text_gui.ExtractionWorker(
        str(input_dir),
        str(output),
        [],
        [],
        list(extract_text_gui.DEFAULT_EXTENSION_RULES),
        True,
        list(extract_text_gui.DEFAULT_DEVELOPMENT_NAMES),
    )
    logs = []
    worker.log_message.connect(logs.append)
    worker.run()

    report = output.read_text(encoding="utf-8")
    assert "print(1)" in report
    assert "secret content" not in report
    assert "LICENSE" not in report
    assert "Debian packaging metadata" not in report
    assert "Project copyright text" in report
    assert any("[skipped, development folder]" in line for line in logs)
    assert any("[skipped, development file]" in line for line in logs)
    assert app is not None


def test_worker_extracts_development_files_when_disabled(
    tmp_path: Path,
) -> None:
    """Unchecking the option brings every file back."""
    from PyQt6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication([])

    input_dir = tmp_path / "repo"
    input_dir.mkdir()
    (input_dir / "main.py").write_text("print(1)", encoding="utf-8")
    (input_dir / "LICENSE").write_text("MIT License text", encoding="utf-8")
    git_dir = input_dir / ".git"
    git_dir.mkdir()
    (git_dir / "config").write_text("[core]", encoding="utf-8")
    output = tmp_path / "report.txt"

    worker = extract_text_gui.ExtractionWorker(
        str(input_dir),
        str(output),
        [],
        [],
        list(extract_text_gui.DEFAULT_EXTENSION_RULES),
        False,
        list(extract_text_gui.DEFAULT_DEVELOPMENT_NAMES),
    )
    logs = []
    worker.log_message.connect(logs.append)
    worker.run()

    report = output.read_text(encoding="utf-8")
    assert "MIT License text" in report
    assert "[core]" in report
    assert not any("development" in line for line in logs)
    assert app is not None


def test_development_list_can_be_customised(tmp_path: Path) -> None:
    """The tab's list is what is used, not only the built-in one."""
    from PyQt6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication([])

    input_dir = tmp_path / "repo"
    input_dir.mkdir()
    (input_dir / "main.py").write_text("print(1)", encoding="utf-8")
    (input_dir / "notes.txt").write_text("draft notes", encoding="utf-8")
    output = tmp_path / "report.txt"

    # The list in the tab is by exact name, so a custom entry works too.
    worker = extract_text_gui.ExtractionWorker(
        str(input_dir), str(output), [], [], [], True, [("notes.txt", "file")]
    )
    worker.run()

    report = output.read_text(encoding="utf-8")
    assert "print(1)" in report
    assert "draft notes" not in report
    assert app is not None


def test_saved_rules_keep_the_user_choices_and_gain_the_new_defaults(
    tmp_path: Path, monkeypatch
) -> None:
    """A rule added in a later version reaches an already configured user.

    The user's own rules and their actions are kept; the new defaults are
    simply appended.
    """
    from PyQt6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication([])

    # The settings must not touch the real configuration file.
    monkeypatch.setattr(
        extract_text_gui,
        "settings_path",
        lambda directory=None: tmp_path / extract_text_gui.SETTINGS_FILE_NAME,
    )

    window = extract_text_gui.MainWindow()
    try:
        # Simulate a configuration saved before .ts existed, with a rule
        # the user had changed by hand.
        window._clear_filter_rules()
        window._add_filter_row(".svg", extract_text_gui.FILTER_IGNORE)
        window._save_settings()

        other = extract_text_gui.MainWindow()
        try:
            tokens = [
                other.filter_table.item(row, 0).text()
                for row in range(other.filter_table.rowCount())
                if other.filter_table.item(row, 0)
            ]
            actions = {}
            for row in range(other.filter_table.rowCount()):
                item = other.filter_table.item(row, 0)
                combo = other.filter_table.cellWidget(row, 1)
                if item and combo is not None:
                    actions[item.text()] = combo.currentData()

            assert ".svg" in tokens
            assert actions[".svg"] == extract_text_gui.FILTER_IGNORE
            assert ".ts" in tokens
        finally:
            other.close()
    finally:
        window.close()
    assert app is not None


# ---------------------------------------------------------------------------
# Report format (CLI and GUI must agree)
# ---------------------------------------------------------------------------

def test_report_headers_are_not_translated(tmp_path: Path) -> None:
    """The report separators are data: same strings in any UI language."""
    from PyQt6.QtWidgets import QApplication

    QApplication.instance() or QApplication([])
    path = tmp_path / "page.html"

    assert extract_text_gui.header_text(str(path)) == (
        f"--- Text file content: {path} ---"
    )
    assert extract_text_gui.header_non_text(str(path)) == (
        f"--- Non-text file: {path} ---"
    )
    assert extract_text_gui.header_mention(str(path)) == (
        f"--- Mention only: {path} ---"
    )


def test_cli_and_gui_write_the_same_report(tmp_path: Path) -> None:
    """Both tools share the header strings and the byte layout."""
    from PyQt6.QtWidgets import QApplication

    QApplication.instance() or QApplication([])

    input_dir = tmp_path / "page"
    input_dir.mkdir()
    (input_dir / "index.html").write_text("<html>Hola</html>", encoding="utf-8")
    # A binary file without a default filter rule, so the GUI writes it with
    # the same "Non-text file" separator the CLI uses.
    (input_dir / "data.bin").write_bytes(b"\x00\x01\x02\x00")
    cli_report = tmp_path / "cli.txt"
    gui_report = tmp_path / "gui.txt"

    extract_text.analizar_directorio(str(input_dir), str(cli_report))
    worker = extract_text_gui.ExtractionWorker(
        str(input_dir), str(gui_report), [], [], []
    )
    worker.run()

    assert cli_report.read_text(encoding="utf-8") == gui_report.read_text(
        encoding="utf-8"
    )


def test_gui_mention_header_matches_cli_header() -> None:
    from PyQt6.QtWidgets import QApplication

    QApplication.instance() or QApplication([])

    path = "site/assets/design.svg"
    assert extract_text_gui.header_mention(path) == extract_text.header_mention(
        path
    )
    assert extract_text_gui.header_text(path) == extract_text.header_text(path)
    assert extract_text_gui.header_non_text(path) == extract_text.header_non_text(
        path
    )


def test_cli_walks_files_in_sorted_order(tmp_path: Path) -> None:
    input_dir = tmp_path / "page"
    input_dir.mkdir()
    for name in ("c.txt", "a.txt", "b.txt"):
        (input_dir / name).write_text(name, encoding="utf-8")
    output = tmp_path / "report.txt"

    extract_text.analizar_directorio(str(input_dir), str(output))
    report = output.read_text(encoding="utf-8")

    assert report.index("a.txt") < report.index("b.txt") < report.index("c.txt")


# ---------------------------------------------------------------------------
# Simple version
# ---------------------------------------------------------------------------


def test_simple_script_reads_ansi_files(tmp_path: Path) -> None:
    """The simple version must reuse the robust decoding of extract_text.py."""
    work = tmp_path / "simple"
    work.mkdir()
    for name in ("extract_text.py", "extract_text_simple.py"):
        source = REPO_ROOT / name
        (work / name).write_text(
            source.read_text(encoding="utf-8"), encoding="utf-8"
        )
    page = work / "Promts"
    page.mkdir()
    (page / "notas.html").write_bytes("<p>café</p>".encode("cp1252"))

    result = subprocess.run(
        [sys.executable, str(work / "extract_text_simple.py")],
        cwd=str(work),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    assert result.returncode == 0, result.stderr
    report = (work / "Promts_src.txt").read_text(encoding="utf-8")
    assert "café" in report
    assert "--- Text file content:" in report


# ---------------------------------------------------------------------------
# Settings location (OS folder vs portable .ini)
# ---------------------------------------------------------------------------


def _make_home(folder: Path) -> None:
    (folder / "extract_text.py").write_text("", encoding="utf-8")


def test_home_install_detection(tmp_path: Path) -> None:
    home = tmp_path / "repo2txt"
    home.mkdir()
    portable = tmp_path / "usb"
    portable.mkdir()

    assert not extract_text_gui.is_home_install(home)
    _make_home(home)
    assert extract_text_gui.is_home_install(home)
    assert not extract_text_gui.is_home_install(portable)

    # Any single marker is enough.
    for marker in extract_text_gui.HOME_MARKERS:
        folder = tmp_path / f"m-{marker.replace('.', '_')}"
        folder.mkdir()
        (folder / marker).write_text("", encoding="utf-8")
        assert extract_text_gui.is_home_install(folder)


def test_portable_settings_live_next_to_the_script(tmp_path: Path) -> None:
    path = extract_text_gui.settings_path(tmp_path)

    assert path == tmp_path / extract_text_gui.SETTINGS_FILE_NAME
    assert path.name == "repo2txt.ini"


def test_home_install_settings_leave_the_project_folder(tmp_path: Path) -> None:
    home = tmp_path / "repo2txt"
    home.mkdir()
    _make_home(home)

    path = extract_text_gui.settings_path(home)

    assert path.name == extract_text_gui.SETTINGS_FILE_NAME
    assert home not in path.parents


def test_create_settings_writes_the_portable_ini(tmp_path: Path) -> None:
    settings = extract_text_gui.create_settings(tmp_path)
    settings.setValue("ui/test", "ok")
    settings.sync()

    ini = tmp_path / extract_text_gui.SETTINGS_FILE_NAME
    assert ini.is_file()
    content = ini.read_text(encoding="utf-8")
    assert "[ui]" in content
    assert "test=ok" in content


def test_create_settings_builds_missing_folders(tmp_path: Path) -> None:
    target = tmp_path / "new" / "nested"
    settings = extract_text_gui.create_settings(target)
    settings.setValue("a", 1)
    settings.sync()

    assert (target / extract_text_gui.SETTINGS_FILE_NAME).is_file()


def test_legacy_portable_ini_is_copied_once(
    tmp_path: Path, monkeypatch
) -> None:
    """An existing portable .ini must survive the rename."""
    monkeypatch.delenv("APPIMAGE", raising=False)
    old = tmp_path / "webpage-text-extractor.ini"
    old.write_text("[ui]\ntheme/dark=true\n", encoding="utf-8")
    new = tmp_path / "repo2txt.ini"

    assert extract_text_gui.migrate_legacy_settings(tmp_path)
    assert new.is_file()
    assert new.read_text(encoding="utf-8") == old.read_text(encoding="utf-8")
    assert old.is_file()  # non-destructive

    # A second run must not overwrite settings the user changed meanwhile.
    new.write_text("[ui]\ntest=keep me\n", encoding="utf-8")
    assert not extract_text_gui.migrate_legacy_settings(tmp_path)
    assert "test=keep me" in new.read_text(encoding="utf-8")


def test_legacy_home_ini_is_copied_to_the_new_config_folder(
    tmp_path: Path, monkeypatch
) -> None:
    """The OS-config case must migrate too, not just portable installs."""
    home = tmp_path / "repo2txt"
    home.mkdir()
    _make_home(home)
    config = tmp_path / "config"
    old_dir = config / "wachin" / "webpage-text-extractor"
    new_dir = config / "wachin" / "repo2txt"
    old_dir.mkdir(parents=True)
    old = old_dir / "webpage-text-extractor.ini"
    old.write_text("[ui]\ntheme/dark=true\n", encoding="utf-8")

    # Force the Windows-style layout on every platform so the test is
    # deterministic and does not depend on what Qt returns for this app.
    monkeypatch.setattr(extract_text_gui.sys, "platform", "win32", raising=False)
    monkeypatch.setenv("LOCALAPPDATA", str(config))
    monkeypatch.setenv("APPDATA", str(config))
    monkeypatch.delenv("APPIMAGE", raising=False)
    monkeypatch.setattr(
        extract_text_gui.QStandardPaths,
        "writableLocation",
        lambda *args, **kwargs: str(config),
    )

    assert extract_text_gui.settings_path(home) == new_dir / "repo2txt.ini"
    assert extract_text_gui.migrate_legacy_settings(home)
    assert (new_dir / "repo2txt.ini").read_text(
        encoding="utf-8"
    ) == old.read_text(encoding="utf-8")


def test_portable_dialog_starts_in_the_program_folder(
    tmp_path: Path, monkeypatch
) -> None:
    """An empty selector must not open Quick Access on portable Windows."""
    monkeypatch.setattr(
        extract_text_gui.sys, "platform", "win32", raising=False
    )
    monkeypatch.setattr(extract_text_gui, "is_frozen", lambda: True)
    monkeypatch.setattr(extract_text_gui, "app_dir", lambda: tmp_path)

    assert extract_text_gui.MainWindow._start_directory("") == str(tmp_path)
    assert extract_text_gui.MainWindow._start_directory(
        str(tmp_path / "missing" / "file.txt")
    ) == str(tmp_path)

    chosen = tmp_path / "repo-to-analyze"
    chosen.mkdir()
    assert extract_text_gui.MainWindow._start_directory(
        str(chosen)
    ) == str(chosen)


def test_portable_dialog_on_linux_keeps_the_home_folder(
    tmp_path: Path, monkeypatch
) -> None:
    """Linux already behaves correctly; do not force the AppImage folder."""
    program = tmp_path / "portable"
    home = tmp_path / "home"
    program.mkdir()
    home.mkdir()
    monkeypatch.setattr(
        extract_text_gui.sys, "platform", "linux", raising=False
    )
    monkeypatch.setattr(extract_text_gui, "is_frozen", lambda: True)
    monkeypatch.setattr(extract_text_gui, "app_dir", lambda: program)
    monkeypatch.setattr(
        extract_text_gui.Path,
        "home",
        classmethod(lambda cls: home),
    )

    assert extract_text_gui.MainWindow._start_directory("") == str(home)


def test_installed_dialog_still_starts_in_the_home_folder(
    tmp_path: Path, monkeypatch
) -> None:
    """The old behaviour is kept when running from the repository itself."""
    monkeypatch.setattr(extract_text_gui, "is_frozen", lambda: False)
    monkeypatch.setattr(
        extract_text_gui, "is_home_install", lambda directory=None: True
    )
    monkeypatch.setattr(
        extract_text_gui.Path,
        "home",
        classmethod(lambda cls: tmp_path),
    )

    assert extract_text_gui.MainWindow._start_directory("") == str(tmp_path)


# ---------------------------------------------------------------------------
# Compiled binaries (Nuitka .exe, AppImage) are always portable
# ---------------------------------------------------------------------------


def test_frozen_binary_is_always_portable(tmp_path: Path) -> None:
    """A compiled .exe copied anywhere stores its settings next to itself."""
    home = tmp_path / "repo2txt"
    home.mkdir()
    _make_home(home)

    original_frozen = getattr(extract_text_gui.sys, "frozen", False)
    original_argv = list(extract_text_gui.sys.argv)
    try:
        extract_text_gui.sys.frozen = True
        extract_text_gui.sys.argv = [str(tmp_path / "repo2txt.exe")]
        assert not extract_text_gui.is_home_install(home)
        assert extract_text_gui.settings_path(home).parent == home
    finally:
        if original_frozen:
            extract_text_gui.sys.frozen = True
        else:
            extract_text_gui.sys.frozen = False
        extract_text_gui.sys.argv = original_argv


def test_appimage_settings_land_next_to_the_appimage(tmp_path: Path) -> None:
    """The AppImage is mounted in /tmp: the .ini goes next to the .AppImage."""
    launcher = tmp_path / "repo2txt-x86_64.AppImage"
    launcher.write_bytes(b"#!/bin/sh\n")

    original_frozen = getattr(extract_text_gui.sys, "frozen", False)
    original_argv = list(extract_text_gui.sys.argv)
    original_env = extract_text_gui.os.environ.get("APPIMAGE")
    try:
        extract_text_gui.sys.frozen = True
        extract_text_gui.sys.argv = ["/tmp/.mount_xyz/usr/bin/repo2txt"]
        extract_text_gui.os.environ["APPIMAGE"] = str(launcher)
        assert extract_text_gui.is_appimage()
        path = extract_text_gui.settings_path()
        assert path == tmp_path / extract_text_gui.SETTINGS_FILE_NAME
    finally:
        if original_frozen:
            extract_text_gui.sys.frozen = True
        else:
            extract_text_gui.sys.frozen = False
        extract_text_gui.sys.argv = original_argv
        if original_env is None:
            extract_text_gui.os.environ.pop("APPIMAGE", None)
        else:
            extract_text_gui.os.environ["APPIMAGE"] = original_env


def test_settings_file_exists_right_after_startup(
    tmp_path: Path, monkeypatch
) -> None:
    """The portable .ini is written at startup, not only when closing.

    The program must remember the folder it was launched from even when the
    process is killed afterwards (no closeEvent, no aboutToQuit), which is
    what happens with a portable .exe or AppImage closed unexpectedly.
    """
    from PyQt6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication([])  # noqa: F841
    monkeypatch.setattr(extract_text_gui, "app_dir", lambda: tmp_path)
    monkeypatch.setattr(extract_text_gui, "is_home_install", lambda *a, **k: False)
    monkeypatch.setattr(extract_text_gui, "is_appimage", lambda: False)

    window = extract_text_gui.MainWindow()
    try:
        ini = tmp_path / extract_text_gui.SETTINGS_FILE_NAME
        assert ini.is_file(), "the .ini must exist before the window is closed"
        assert "launch_dir" in ini.read_text(encoding="utf-8")
    finally:
        window.settings = None  # avoid the destructor rewriting the file
        window.deleteLater()


def test_nuitka_build_is_detected_as_frozen(monkeypatch) -> None:
    """Nuitka sets __compiled__ instead of sys.frozen; both must count.

    Without this, the compiled .exe believed it was a plain script, saw
    the project markers and wrote its .ini into %LOCALAPPDATA% instead of
    next to itself.
    """
    monkeypatch.setattr(extract_text_gui.sys, "frozen", False, raising=False)
    monkeypatch.setitem(extract_text_gui.__dict__, "__compiled__", object())
    assert extract_text_gui.is_frozen()


def test_nuitka_build_stores_settings_next_to_the_exe(
    tmp_path: Path, monkeypatch
) -> None:
    """sys.executable points into the temp unpack dir; argv[0] does not."""
    exe = tmp_path / "repo2txt.exe"
    exe.write_bytes(b"MZ")
    unpacked = tmp_path / "onefile_123_tmp" / "repo2txt.exe"
    unpacked.parent.mkdir()
    unpacked.write_bytes(b"MZ")

    monkeypatch.setitem(extract_text_gui.__dict__, "__compiled__", object())
    monkeypatch.setattr(
        extract_text_gui.sys, "argv", [str(exe)], raising=False
    )
    monkeypatch.setattr(
        extract_text_gui.sys, "executable", str(unpacked), raising=False
    )
    monkeypatch.delenv("APPIMAGE", raising=False)

    assert extract_text_gui.app_dir() == tmp_path
    assert extract_text_gui.settings_path() == tmp_path / extract_text_gui.SETTINGS_FILE_NAME


def test_appimage_launch_folder_is_the_appimage_folder(
    tmp_path: Path, monkeypatch
) -> None:
    """app_dir() must report the folder of the .AppImage, not the mount."""
    launcher = tmp_path / "repo2txt-x86_64.AppImage"
    launcher.write_bytes(b"#!/bin/sh\n")
    mount = tmp_path / ".mount_abc" / "usr" / "bin"
    mount.mkdir(parents=True)
    monkeypatch.setitem(extract_text_gui.__dict__, "__compiled__", object())
    monkeypatch.setenv("APPIMAGE", str(launcher))
    monkeypatch.setattr(
        extract_text_gui.sys, "argv", [str(mount / "repo2txt")]
    )

    assert extract_text_gui.app_dir() == tmp_path


def test_app_icon_is_found_in_the_repository() -> None:
    """The icon must be available both from the folder and when compiled."""
    from PyQt6.QtGui import QImage
    from PyQt6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication([])
    assert app is not None

    path = extract_text_gui.resource_path(
        "icons/png/repo2txt_256.png"
    )
    assert path is not None and path.is_file()

    # Read the PNG straight from disk: a QApplication that was created and
    # destroyed by a previous test leaves Qt unable to load images through
    # the regular plugin path.
    image = QImage(str(path))
    assert not image.isNull()
    assert image.width() == 256
    assert image.height() == 256

    # The SVG used by the About dialog must be there as well.
    svg = extract_text_gui.resource_path("icons/repo2txt.svg")
    assert svg is not None and svg.is_file()


def test_resource_path_finds_the_translations() -> None:
    path = extract_text_gui.resource_path(
        "translations/repo2txt_es_ES.qm"
    )
    assert path is not None
    assert path.is_file()


def test_rule_buttons_use_menus_and_ignore_mouse_wheel() -> None:
    """Row options open a menu like Exclusions and never react to the wheel."""
    from PyQt6.QtCore import QPoint, QPointF, Qt
    from PyQt6.QtGui import QWheelEvent
    from PyQt6.QtWidgets import QApplication

    app = QApplication.instance() or QApplication([])
    assert app is not None

    button = extract_text_gui.MenuOptionButton(
        [
            ("Extract", "extract"),
            ("Mention", "mention"),
            ("Ignore", "ignore"),
        ],
        "mention",
        "Choose an action",
    )
    assert button.text() == "Mention"
    assert button.currentData() == "mention"
    assert button.menu() is not None
    actions = button.menu().actions()
    assert [action.text() for action in actions] == [
        "Extract", "Mention", "Ignore"
    ]
    assert actions[1].isChecked()

    actions[2].trigger()
    assert button.currentData() == "ignore"
    assert button.text() == "Ignore"
    assert actions[2].isChecked()
    assert not actions[1].isChecked()

    event = QWheelEvent(
        QPointF(0, 0),
        QPointF(0, 0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False,
    )
    button.wheelEvent(event)
    assert not event.isAccepted()
    assert button.currentData() == "ignore"

    for row_builder in (
        extract_text_gui.MainWindow._add_filter_row,
        extract_text_gui.MainWindow._add_development_row,
    ):
        assert "MenuOptionButton(" in inspect.getsource(row_builder)




# ---------------------------------------------------------------------------
# Packaging decisions
#
# These tests exist because of a measured antivirus result, not because of
# taste. The first Windows build used Nuitka's --onefile mode and was
# reported by 4 of the 65 VirusTotal engines that scanned it. The
# measurements kept in 8vo/pyqt6-packaging-research/ show that a
# --standalone payload shipped in a ZIP measures 0/65, and that the same
# payload in a minimal NSIS installer measures 1/70 while a full one
# measures 0/67.
#
# So the build must not regress to --onefile, and the installer script must
# not be "simplified" either.
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parent.parent


def _nuitka_arguments(script: str) -> str:
    """Return only the Nuitka command line of a build script.

    The scripts document why --onefile is not used, so the whole file
    cannot be searched: the option has to be absent from the command that
    is actually run, not from the prose around it.
    """
    lines = []
    for line in script.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        lines.append(stripped)
    return "\n".join(lines)


def test_windows_build_does_not_use_onefile() -> None:
    """A self-extracting single .exe is the shape the engines flagged."""
    script = (REPO_ROOT / "tools" / "build_windows.sh").read_text(encoding="utf-8")
    arguments = _nuitka_arguments(script)
    assert "--onefile" not in arguments, (
        "The Windows build must not use --onefile: that shape was reported "
        "by 4 of the 65 VirusTotal engines that scanned the first build."
    )
    assert "--standalone" in arguments


def test_appimage_build_does_not_use_onefile() -> None:
    script = (REPO_ROOT / "tools" / "build_appimage.sh").read_text(encoding="utf-8")
    arguments = _nuitka_arguments(script)
    assert "--onefile" not in arguments
    assert "--standalone" in arguments


def test_windows_build_produces_a_portable_zip() -> None:
    """The portable form is a ZIP: a ZIP is not scored as an executable."""
    script = (REPO_ROOT / "tools" / "build_windows.sh").read_text(encoding="utf-8")
    assert "repo2txt-portable.zip" in script


def test_version_file_matches_the_application_version() -> None:
    """The VERSION file is the single source of the version string."""
    version = (REPO_ROOT / "VERSION").read_text(encoding="utf-8").strip()
    assert version
    assert version == extract_text_gui.APP_VERSION, (
        "VERSION and extract_text_gui.APP_VERSION must agree."
    )


def test_windows_build_sets_the_full_pe_version_resource() -> None:
    """The clean builds in the research carried a complete version resource.

    It is not a signature and it is not a guarantee, but a binary whose
    Properties dialog says nothing about itself is a rarer shape than one
    that names its company, product and versions.
    """
    script = (REPO_ROOT / "tools" / "build_windows.sh").read_text(encoding="utf-8")
    for flag in (
        "--company-name=",
        "--product-name=",
        "--file-description=",
        "--file-version=",
        "--product-version=",
        "--copyright=",
    ):
        assert flag in script, f"The build is missing {flag}"


def test_windows_build_converts_the_version_to_four_parts() -> None:
    """Nuitka rejects a non-numeric version in the version resource."""
    script = (REPO_ROOT / "tools" / "build_windows.sh").read_text(encoding="utf-8")
    assert "WINDOWS_VERSION" in script
    assert "--file-version=\"$WINDOWS_VERSION\"" in script


def test_ci_builds_the_portable_zip_and_records_the_checksums() -> None:
    """The workflow must publish what the build produces, and the hashes.

    A VirusTotal result without the SHA-256 of the file cannot be checked
    again later, because VirusTotal identifies files by digest. Each build
    job still prints its own hash in the log for that reason, but only the
    release job writes a checksum file.
    """
    workflow = (REPO_ROOT / ".github" / "workflows" / "build.yml").read_text(
        encoding="utf-8"
    )
    assert "repo2txt-portable.zip" in workflow
    assert "repo2txt-x86_64.AppImage" in workflow
    assert "SHA256SUMS.txt" in workflow
    assert "sha256sum" in workflow
    # The artifact is tested, not just built.
    assert "Test the portable copy" in workflow
    assert "Test the AppImage" in workflow


def test_ci_publishes_a_single_flat_checksum_file() -> None:
    """The release checksums must be usable with `sha256sum -c`.

    VectorCraft downloads all release artifacts into one flat folder, runs
    `sha256sum -- *` there and uploads everything from that folder. That
    keeps bare file names in SHA256SUMS.txt, so a user who downloads the
    ZIP, the AppImage and the checksum file into one directory can verify
    them without renaming anything. Per-platform checksum files would
    collide on download and add path prefixes.
    """
    workflow = (REPO_ROOT / ".github" / "workflows" / "build.yml").read_text(
        encoding="utf-8"
    )

    # The release job flattens the artifacts instead of keeping a folder
    # per platform.
    assert "merge-multiple: true" in workflow

    # The VectorCraft hashing command, run from the flat artifacts folder.
    assert "working-directory: artifacts" in workflow
    assert "sha256sum -- * | tee SHA256SUMS.txt" in workflow

    # No second checksum file can reach the flat folder or the release.
    assert "dist/SHA256SUMS.txt" not in workflow
    assert "print0 | xargs -0 sha256sum" not in workflow

    # The three published assets all come from that same folder.
    assert "files: artifacts/*" in workflow


def test_ci_uses_the_runner_the_clean_builds_used() -> None:
    """The research's clean builds ran on windows-2025 with MSVC."""
    workflow = (REPO_ROOT / ".github" / "workflows" / "build.yml").read_text(
        encoding="utf-8"
    )
    assert "windows-2025" in workflow

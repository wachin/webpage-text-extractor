> **🇪🇸 Spanish version available:** [README_ES.md](README_ES.md) — Versión en español para público de habla hispana.

# webpage-text-extractor

**Extract all text from a folder — like a web page saved with `Ctrl + S` in Chrome or from a git repo — and concatenate it into a single `.txt` file ready to send to an AI agent.**

[![Python](https://img.shields.io/badge/Python-3.6%2B-blue.svg)](https://www.python.org/)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue.svg)](LICENSE)
[![No dependencies](https://img.shields.io/badge/dependencies-none-orange.svg)](#requirements)

---

## Why this script exists?

When you ask an AI agent (ChatGPT, Claude, a local assistant, etc.) to analyze a web page, the most practical approach is often not to pass the URL but **the actual content of the page**: its HTML, styles, and structure.

The workflow is:

1. Open the page in Google Chrome.
2. Press `Ctrl + S` (on macOS `⌘ + S`) and choose **"Webpage, Complete"**.
3. Chrome creates a folder with the page's HTML **and** all its resources (CSS, JS, images).
4. Run this script on that folder.
5. Get **a single `.txt` file** with the readable content of all text files, clearly separated by headers.

That `.txt` file is much easier to handle: you attach it to your AI agent, paste it in a chat, or process it as you wish, without having to send dozens of loose files.

## Features

- **Recursive**: traverses all subdirectories with `os.walk`.
- **Text detection**: reads UTF-8 (with or without BOM), UTF-16/UTF-32 with a BOM, and falls back to ANSI/Windows-1252; binary files (images, fonts, videos) are listed by name without cluttering output.
- **Clear separators**: each text file is preceded by a header with its full path:
  ```
  --- Text file content: Blog-example/page.html ---
  ```
- **Zero dependencies**: only Python standard library. No `pip install` needed.
- **Two versions + a GUI**:
  - `extract_text.py` — version with command-line arguments (recommended).
  - `extract_text_simple.py` — original minimal version, edit two variables and run.
  - `extract_text_gui.py` — graphical interface with PyQt6 (see [Graphical user interface](#graphical-user-interface-pyqt6)).

## Requirements

- Python **3.6 or higher** (works on Windows, macOS, and Linux).
- No external dependencies.

Check your version with:

```bash
python3 --version
```

## Installation

```bash
git clone https://github.com/wachin/webpage-text-extractor.git
cd webpage-text-extractor
```

Nothing else to install.

## Windows 10 quick start

These steps were tested on **Windows 10** with **Python 3.12** installed and
added to the system `PATH`.

1. Open **PowerShell** in the project folder:

   ```powershell
   cd "C:\path\to\webpage-text-extractor"
   ```

2. Check that Python is available:

   ```powershell
   python --version
   ```

   If `python` is not recognized, use `py --version` instead (or the full
   path to `python.exe`).

3. Install the GUI dependency (only `extract_text_gui.py` needs it):

   ```powershell
   python -m pip install --upgrade PyQt6
   ```

4. Start the graphical interface:

   ```powershell
   python extract_text_gui.py
   ```

   On first launch a **Quick setup** dialog appears: select the input folder,
   click **Apply**, then click **Extract text**.

   To start the GUI without a console window, use `pythonw`:

   ```powershell
   pythonw extract_text_gui.py
   ```

5. Run the command-line version (no PyQt6 required):

   ```powershell
   python extract_text.py "C:\path\to\saved-page" -o "C:\path\to\report.txt" -v
   ```

   Keep the output file **outside** the input folder. Both the GUI and the
   command-line version refuse to save the report inside the folder being
   analyzed, so they can never overwrite a source file.

### Optional: desktop shortcut

1. Right-click the desktop and choose **New → Shortcut**.
2. Enter the path to `pythonw.exe` followed by the script path, for example:

   ```text
   C:\Users\<you>\AppData\Local\Programs\Python\Python312\pythonw.exe "C:\path\to\webpage-text-extractor\extract_text_gui.py"
   ```

3. Set **Start in** to the project folder and name the shortcut
   **Webpage Text Extractor**.

### Troubleshooting

- `ModuleNotFoundError: No module named 'PyQt6'` — install it with
  `python -m pip install --upgrade PyQt6`.
- `'python' is not recognized` — use `py` instead of `python`, or call
  `python.exe` by its full path. Reinstalling Python with **Add Python to
  PATH** checked also fixes this.

## Graphical user interface (PyQt6)

The project also includes a multi-platform GUI (Windows, Linux and macOS): [`extract_text_gui.py`](extract_text_gui.py). It is a **single self-contained file** — it does not depend on `extract_text.py` — so you can copy it to any other repository or folder and run it there (the `icons/` folder is optional: it only provides the program icon).

### Requirements

- Python **3.8 or higher**.
- PyQt6:

  ```bash
  pip install PyQt6
  ```

- On **Linux**, install Qt's translations so that the standard dialogs (*Open file / Save file*, etc.) automatically appear in your system language:

  ```bash
  sudo apt install qt6-translations-l10n
  ```

### Run the GUI

```bash
python extract_text_gui.py
```

### Run the interface in another language

The GUI automatically loads the translation that matches the system language.
To run it in English without changing the system settings, set `LANG` for that
terminal session only:

**PowerShell (Windows):**

```powershell
$env:LANG='en_US.UTF-8'; python .\extract_text_gui.py
```

**cmd.exe (Windows):**

```bat
set LANG=en_US.UTF-8 && python extract_text_gui.py
```

**Linux/macOS:**

```bash
LANG=en_US.UTF-8 python extract_text_gui.py
```

Only the current terminal session is affected. In PowerShell, run
`Remove-Item Env:LANG` to restore the previous language. The same approach works
with any available locale, for example `es_ES.UTF-8` for Spanish.

![](images/01-webpage-text-extractor.png)


### Features

- **Extraction tab**: selectors for the input folder, the output folder and the output file, with a progress bar and an execution log.
- **Exclusions tab**: 18 selectors to exclude directories or files from the extraction (each one can point to a directory or to a file). **Add multiple folders…** selects several folders at once and fills the selectors automatically, and ticking **Show hidden files and folders** reveals entries such as `.git` that the system hides by default (they are extracted too, so you will usually want to exclude them).
- **Extension filter tab**: rules matched by extension (`.svg`, `.min.js`) or by exact file name (`package-lock.json`) with three actions:
  - **Extract content** — the normal text extraction.
  - **Mention only (path)** — the path is written to the report but the file is not read, for example `/path/to/file/design.svg`.
  - **Ignore completely** — the file does not appear in the report at all.

  Exact file-name rules win over suffix rules, and the longest suffix wins (`.min.js` over `.js`); a later rule overrides an earlier rule with the same pattern. Rules are stored between sessions. The default rules keep `.svg`, `.map`, `.min.js`, `.min.css`, lock files, `package-lock.json`, `npm-shrinkwrap.json`, `pnpm-lock.yaml`, `go.sum` and Qt translation sources (`.ts`) as *Mention only*; **Add common rules** restores them and **Clear all rules** removes them. Choosing *Extract content* also overrides the built-in binary detection, so you can include an SVG's code if you really need it.

  ![Extension filter tab of the graphical interface](images/03-Extension-filter.png)

- **Development files tab**: by default the report leaves out the folders and
  files that belong to a repository's tooling rather than to the project:
  `.git`, `.svn`, `.hg`, `.venv`, `venv`, `env`, `__pycache__`, the Python and
  JavaScript caches, `node_modules`, `.next`, `dist`, `build`, `.idea`,
  `.vscode`, `.DS_Store`, `Thumbs.db`, and the usual legal files (`LICENSE`,
  `COPYING`, `NOTICE`). They are matched **by name**, so a `.git` folder is
  skipped wherever it appears, and no folder has to be selected by hand.
  Skipped entries are noted in the execution log but do not appear in the
  report. The list is editable (names can be added or removed and each entry
  is marked as *Folder* or *File*), **Restore default list** brings the
  defaults back, and **Skip development files and folders** turns the whole
  behaviour off — untick it to extract everything again. The list and the
  checkbox are saved between sessions.

- **Help → About**: developer information dialog — program icon on the left, text on the right — with a clickable email link (opens your default email client) and website link (opens your default browser).
- **Light and dark themes**: _View → Theme_.
- **Multiplatform**: runs on Windows, Linux and macOS; the `Fusion` style guarantees the same look and working themes everywhere.
- **Internationalization**: the interface is written in English and every string uses `tr()`, ready to be translated with [Qt Linguist](https://doc.qt.io/qt-6/linguist-index.html). Translations are available for 16 languages: `en_US` (source), `es_ES`, `de_DE`, `fr_FR`, `fr_CA`, `id_ID`, `ja_JP`, `ko`, `pt_BR`, `pt_PT`, `th_TH`, `tr_TR`, `ru_RU`, `zh_CN`, `zh_TW` and `zh_HK` (see [Translating the interface](#translating-the-interface)).
- **Quick setup**: when the program is launched from a new location (for example after copying `extract_text_gui.py` into another repository), a small dialog offers to pick the input folder from the folders of that location; the output file is named `<folder>_src.txt` and the output folder becomes the location itself.
- **Settings that follow the script**: run from its own repository folder, the GUI saves its configuration in the operating system's per-user folder; copied to any other folder, it creates a portable `.ini` file next to the script (see [Where the settings are stored](#where-the-settings-are-stored)).
- **Source and destination tree**: below *Source and destination*, four *Input folder* selectors with their *Browse…* button; the contents of those folders are written at the **beginning of the output `.txt`** like the `tree` command (names only), and the files inside those folders are **not extracted** — only their names appear in the listing.

The program icon is [`icons/webpage-text-extractor.svg`](icons/webpage-text-extractor.svg), a plain SVG (no filters or raster effects) that you can edit with [Inkscape](https://inkscape.org/).

### Screenshot

**Exclusions tab** — 18 selectors, *Show hidden files and folders* to reveal entries such as `.git`, and *Add multiple folders…* to fill several selectors at once:

![Exclusions tab of the graphical interface](images/02-exclusions.png)

### Where the settings are stored

The GUI remembers the window size and position, the last folders, the
exclusions, the extension-filter rules and the development-files list.
**Where it stores them depends on where the script is run from:**

| How the program is run | Settings file |
|---|---|
| `python extract_text_gui.py` from its own repository folder | Operating system configuration folder |
| `python extract_text_gui.py` copied to any other folder (portable use) | `webpage-text-extractor.ini` **next to the script** |
| Portable `.exe` built with Nuitka | `webpage-text-extractor.ini` **next to the .exe** |
| Portable AppImage | `webpage-text-extractor.ini` **next to the .AppImage** |

The operating system folder is:

| System | Path |
|---|---|
| Windows | `%LOCALAPPDATA%\wachin\webpage-text-extractor\webpage-text-extractor.ini` |
| Linux | `~/.config/wachin/webpage-text-extractor/webpage-text-extractor.ini` |
| macOS | `~/Library/Preferences/webpage-text-extractor.ini` |

For a plain `extract_text_gui.py`, the folder is treated as the original
repository when one of these markers is found next to the script:
`extract_text.py`, `README.md`, `translations/` or `LICENSE`. In every other
case the program assumes a portable copy and keeps everything together with
the script.

**Compiled binaries are always portable.** A Nuitka `.exe` or an AppImage
stores its `.ini` next to itself no matter where you put it — that is what
"portable" means for them. The file is created at startup and refreshed when
you close the window, so it also exists after a crash or a forced kill. An
AppImage mounts itself in a temporary folder,
so the program uses the `APPIMAGE` environment variable to find the real
`.AppImage` file and writes the `.ini` in its folder.

Delete the `.ini` file to reset the settings.

### Portable builds (Windows ZIP and Linux AppImage)

Only the GUI is packaged. `extract_text.py` and `extract_text_simple.py` are
command-line tools that need nothing but Python and are never bundled.

**Windows — portable folder shipped as a ZIP (Nuitka)**

[Nuitka](https://nuitka.net/) compiles the Python code to C and links it with
the C runtime. The result is a real native program, not a self-extracting
archive.

```bash
pip install -r requirements-build.txt
bash tools/build_windows.sh
```

The script produces `dist/webpage-text-extractor-portable.zip`. Unpack it
anywhere and run `webpage-text-extractor.exe` inside; it creates its `.ini`
next to itself, in the folder where you unpacked it.

**Linux — single AppImage**

```bash
pip install -r requirements-build.txt
# appimagetool from https://github.com/AppImage/appimagetool/releases
bash tools/build_appimage.sh
```

The result is `dist/webpage-text-extractor-x86_64.AppImage`: one file that
carries Python, PyQt6, the icon and the translations. Copy it to any folder,
`chmod +x` it and run it. It creates its `.ini` next to itself.

#### Why a ZIP instead of a single `.exe`

The first Windows build used Nuitka's `--onefile` mode, which packs the whole
application into one `.exe` that unpacks itself into `%TEMP%` when it runs.
That file was reported by 4 of the 65 VirusTotal engines that scanned it:

```text
Blav Pro      W32.Malware.F318630D
Microsoft     Program:Win32/Wacapec.Cml
Elastic       Malicious (high confidence)
Symantec      ML.Attribute.HighConfidence
```

Those are heuristic false positives — the program extracts text from text
files — but they are enough to make a user hesitate before running a program
they just downloaded.

The measurements kept in `8vo/pyqt6-packaging-research/` point the other way,
and they are the reason for the current layout:

| Build | Result |
|---|---|
| Nuitka `--standalone` payload in a portable ZIP | **0 / 65** |
| Nuitka `--standalone` (TBO) | **0 / 71** |
| PyInstaller `onedir` | 3 / 73 |
| PyInstaller `onefile` | 3 / 73 |
| Nuitka `--onefile` single `.exe` (this project's first build) | 4 / 65 |

The measurements were taken with the same source, the same PE metadata,
unsigned and with UPX disabled, so the freezer and the layout are the only
variables.

The pattern is consistent: the machine-learning engines behind most of those
verdicts score a binary by how common its *shape* is among published
software. A directory of native DLLs next to a native `.exe` is an ordinary
shape. A self-extracting `.exe` that carries an embedded Python runtime is a
rare one.

What this build borrows from the clean builds in that research:

- **`--standalone`, never `--onefile`.** The portable download is the ZIP,
  which is never scored as an executable.
- **`windows-2025` with MSVC** (`--msvc=latest`), the runner and toolchain the
  clean builds used.
- **A complete PE version resource** — company, product, description, both
  versions and copyright — so the binary's Properties dialog says what it is.
- **No UPX**, which Nuitka never uses here.

**What this does not fix.** These are false positives, and the durable answer
is still a code-signing certificate: an unsigned binary always starts with no
reputation. The measurements above are also *n = 1 application* with
self-reported numbers, and antivirus verdicts drift over time — re-scan
before relying on them. Nothing here involves packing, obfuscation or binary
mutation, and none of that should be added.

**Building with GitHub Actions (no local toolchain needed)**

The recommended way to get the binaries is to let GitHub build them. Go to
the **Actions** tab, pick **build** in the left column and press **Run
workflow**. The two jobs run in parallel on GitHub's own machines and, when
they finish, the files are available under **Artifacts** of that run:

| Artifact | Files inside |
|---|---|
| `webpage-text-extractor-windows` | `webpage-text-extractor-portable.zip`, `SHA256SUMS.txt` |
| `webpage-text-extractor-linux` | `webpage-text-extractor-x86_64.AppImage`, `SHA256SUMS.txt` |

The workflow does not just build — it **tests the artifacts**: the ZIP is
unpacked in a clean folder and the program is started from there to confirm
it creates its `.ini` next to itself, and the AppImage is run the same way. A
build that produces a broken bundle fails the job instead of being published.

`SHA256SUMS.txt` is written next to the files it describes. VirusTotal
identifies a file by its digest, so a scan result without the hash cannot be
checked again later.

The workflow also runs automatically when you push a tag that starts with
`v` (for example `git tag v1.0.0 && git push origin v1.0.0`). In that case it
additionally creates a GitHub release with the files attached.

To publish a release from the web interface instead, fill in the **tag**
field when you run the workflow (e.g. `v1.0.0`) and leave it empty when you
only want the artifacts.

Both builds always keep their preferences beside themselves: the `.ini`
is created in the folder you run them from, so copying the program to another
folder gives you an independent set of settings. The file is written at
startup, so it survives a crash or a forced kill. To see exactly which
file is in use, run the program with `WTE_DEBUG=1`:

```bash
WTE_DEBUG=1 ./webpage-text-extractor-x86_64.AppImage
```

```powershell
$env:WTE_DEBUG = "1"; .\webpage-text-extractor.exe
```

It prints `frozen`, `app_dir` and the settings path, then keeps running
normally.

**Icons**

The SVG in `icons/` is the source of truth. The PNG set and the multi-size
`.ico` used by the builds are generated from it (and committed):

```bash
python tools/make_icons.py
```


### Translating the interface

Interface strings are extracted from `extract_text_gui.py` into the base
`translations/webpage-text-extractor.ts` and translated for the 16 supported
locales:

`en_US` (source language), `es_ES`, `de_DE`, `fr_FR`, `fr_CA`, `id_ID`,
`ja_JP`, `ko`, `pt_BR`, `pt_PT`, `th_TH`, `tr_TR`, `ru_RU`, `zh_CN`,
`zh_TW`, `zh_HK`.

Per-locale `.ts` files live under `translations/<locale>/` and are generated
(and optionally compiled to `.qm` with `lrelease`) with:

```bash
python3 translations/generate_translations.py            # write the .ts files
python3 translations/generate_translations.py --compile  # write .ts + compile .qm
```

### Updating the `.ts` files on Windows 10/11

`lrelease.exe` belongs to Qt Linguist. It is **not** included in PyQt6, Qt
Creator is **not** required, and it is often not on `PATH`. Install the tools
with:

```bat
py -m pip install -r requirements-build.txt
py -m pip install pyqt6-tools
```

Afterwards `lrelease.exe` can normally be found in one of these folders
(replace `Python311` with your Python version):

```text
%LOCALAPPDATA%\Programs\Python\Python311\Lib\site-packages\qt6_applications\Qt\bin\lrelease.exe
%LOCALAPPDATA%\Programs\Python\Python311\Lib\site-packages\PySide6\lrelease.exe
%APPDATA%\Python\Python311\site-packages\qt6_applications\Qt\bin\lrelease.exe
```

To see the exact paths for your installation:

```bat
py -c "import sysconfig, pathlib; p = pathlib.Path(sysconfig.get_paths()['purelib']); print(p / 'qt6_applications' / 'Qt' / 'bin' / 'lrelease.exe'); print(p / 'PySide6' / 'lrelease.exe')"
```

`where lrelease` returning nothing is fine: `generate_translations.py` looks
in those folders automatically. Add the folder containing `lrelease.exe` to
`PATH` only if you want to run the Qt tool by hand.

The whole process, from the repository root in **PowerShell or cmd**:

```bat
py -m pip install -r requirements-build.txt
py -m pip install pyqt6-tools

REM 1. Refresh the base .ts with the strings currently used by the GUI.
REM    pylupdate6 is an executable in Scripts\; "py -m pylupdate6" does not work.
pylupdate6 --no-obsolete extract_text_gui.py --ts translations\webpage-text-extractor.ts

REM 2. Add the translations. Edit TRANSLATIONS in translations\generate_translations.py.
REM    Do not edit translations\<locale>\webpage-text-extractor.ts by hand:
REM    the generator overwrites those files from the base .ts on every run.

REM 3. Regenerate every locale .ts and compile the .qm files with lrelease.
py translations\generate_translations.py --compile
```

Use the **same interpreter** for all four commands — the one where you
installed the dependencies. If several Pythons are installed, select it
explicitly, for example `py -3.11 translations\generate_translations.py --compile`
(or call its full path). Otherwise `py` may pick another
installation that cannot see `pyqt6-tools`.

On Linux/macOS the same steps use `python3` and `pylupdate6` without the
`.exe`, and `lrelease` may come from the system Qt package instead of
`pyqt6-tools`.

Place (or regenerate) the resulting `webpage-text-extractor_<locale>.qm`
file (for example `webpage-text-extractor_es.qm`) in the `translations/`
folder and the program will load it automatically at startup. The loader also
falls back to the language-only variant (for example `es` matches `es_EC`)
and to any regional variant of the same language.

## Usage

### Command-line arguments version (recommended)

```bash
python extract_text.py <DIRECTORY> [-o OUTPUT_FILE] [-v] [--version]
```

| Argument | Description | Default |
|---|---|---|
| `directory` | Folder containing files to analyze | `Promts` |
| `-o`, `--output` | Output file name | `<directory>_src.txt` |
| `-v`, `--verbose` | Show each processed file in console | disabled |
| `--version` | Print the version and exit | — |

The output file must be **outside** the input folder. The program stops with an
error if it is inside, so it can never overwrite the files being analyzed.

Files are processed in alphabetical order (folders and files), so running the
same command twice gives byte-identical reports — handy for diffs and for
committing the output.

### Simple version

Edit the two variables at the end of `extract_text_simple.py`:

```python
directorio_a_analizar = "Promts"
archivo_de_salida = "Promts_src.txt"
```

And run:

```bash
python extract_text_simple.py
```

The simple version reuses `extract_text.py`, so it must sit in the same folder;
in exchange it produces exactly the same report (same encoding detection, same
headers) as the command-line version.

### Report format

All three tools write the same separators. They are **never translated**, even
when the GUI runs in Spanish, Japanese, etc., so the report is always parseable
with the same strings:

```text
--- Text file content: <path> ---
--- Mention only: <path> ---
--- Non-text file: <path> ---
--- Error reading <path>: <error> ---
--- Directory tree: <path> ---
```

The strings live in `extract_text.py` (`header_text()`, `header_mention()`, …)
and the GUI imports them when the file is available.

## Usage Examples

### Example 1 — Analyze a web page saved with `Ctrl + S`

You saved `https://www.digitalocean.com/resources/articles/ai-blogs` with `Ctrl + S`. Chrome created this:

```
Downloads/
└── 12 AI Blogs for Keeping Up With AI Trends in 2026 _ DigitalOcean.html
└── 12 AI Blogs for Keeping Up With AI Trends in 2026 _ DigitalOcean_files/
    ├── 6994b812b10824a2.css
    ├── main-app-9d77c18dd5f52d72.js
    ├── images(6)
    └── ...
```

Run:

```bash
python extract_text.py "Downloads/12 AI Blogs for Keeping Up With AI Trends in 2026 _ DigitalOcean" -o blog_ai.txt -v
```

Console output:

```
  [text]   Downloads/.../12 AI Blogs ....html
  [text]   Downloads/..._files/6994b812b10824a2.css
  [skipped, not text] Downloads/..._files/images(6)
  ...
Analysis completed: 22 text files, 3 binary/skipped.
Report saved to blog_ai.txt.
```

And `blog_ai.txt` will have this format:

```
--- Text file content: Downloads/.../12 AI Blogs ....html ---
<!DOCTYPE html>
<html lang="en" ...>
...

--- Text file content: Downloads/..._files/6994b812b10824a2.css ---
...

--- Non-text file: Downloads/..._files/images(6) ---
```

Now you attach **a single file** to your AI agent and ask what you need:

> "This .txt contains the complete page of a tech blog (HTML + CSS). Create a prompt to build a page with this same style."

### Example 2 — Use default folder name

If your folder is named `Promts` (like in the original script), no arguments needed:

```bash
python extract_text.py
```

Generates `Promts_src.txt`.

### Example 3 — Extract text from local documentation

You have a folder with documentation in Markdown, HTML, or source code and want to summarize it with AI:

```bash
python extract_text.py ./my-project/docs -o documentation.txt
python extract_text.py ./my-project/src  -o source_code.txt -v
```

### Example 4 — Automate full workflow for multiple pages

```bash
#!/bin/bash
for folder in saved_pages/*/; do
  name=$(basename "$folder")
  python extract_text.py "$folder" -o "outputs/${name}_src.txt"
done
```

## Which files are recognized as text?

The script attempts to read **everything** as text. It first tries UTF-8 (with or without BOM), then UTF-16/UTF-32 when they have a BOM, and finally the system's preferred encoding (the ANSI codepage on Windows) and Windows-1252. Additionally, it directly skips typically binary extensions to save time:

```
.png .jpg .jpeg .gif .webp .ico .svg .bmp
.mp4 .webm .mp3 .wav .ogg .m4a
.woff .woff2 .ttf .otf .eot
.zip .gz .br .rar .7z .pdf .exe .dll .so
```

Any other file that cannot be decoded as text, or that looks binary (NUL bytes or too many control characters), is marked as `--- Non-text file: ... ---` in the output, only with its name.

In the graphical interface the **File extension filter** lets you refine this per extension or file name. With the default rules, an SVG file is written to the report like this, without its code:

```text
--- Mention only: /path/to/file/design.svg ---
```

## Tips

- **`.js` and `.css` files are also extracted**: this is intentional. To replicate a page's design (colors, typography, layout), CSS is exactly what your AI agent needs.
- **Large outputs**: a complete site saved with `Ctrl + S` can generate several MB of text. If your agent has context limits, process the main `.html` first or split the output.
- **Encoding**: UTF-8, UTF-8 with BOM, UTF-16/UTF-32 with BOM, ANSI/Windows-1252 and the system codepage are detected automatically. If a file uses another legacy encoding, convert it first.
- **File order**: `os.walk` traverses in filesystem order. If you need a specific order, sort the `files` list inside the script.

## Limitations

- Does not interpret HTML: extracts the **source code as-is**, not the rendered visible text. This is an advantage for analysis and design replication tasks, but if you only want visible text, you'll need something like `BeautifulSoup` or `html2text`.
- Very large files are loaded entirely into memory (normal for this use case).

## Contributing

Contributions are welcome:

1. Fork the repository.
2. Create a branch for your improvement: `git checkout -b my-improvement`.
3. Commit: `git commit -m "Description of improvement"`.
4. Push to the branch: `git push origin my-improvement`.
5. Open a Pull Request.

Improvement ideas: visible HTML text extraction only, per-file output mode.

## License

This project is under the GPL 3 License — see the [LICENSE](LICENSE) file for details.

---

**If you find this useful, give the repository a star. Thanks!**
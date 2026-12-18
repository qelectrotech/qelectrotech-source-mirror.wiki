# Command Line Interface (CLI) Reference

Use QElectroTech from the command line for scripting, automation, and batch operations.

---

## Quick Start

### Launch QElectroTech

**Basic launch:**
```bash
qelectrotech
```

**Open a project:**
```bash
qelectrotech /path/to/project.qet
```

**Open multiple projects:**
```bash
qelectrotech project1.qet project2.qet project3.qet
```

---

## Overview

QElectroTech is primarily a **GUI application**, but can be launched and controlled from the command line for:

- Opening projects in batch
- Exporting diagrams to various formats
- Integrating with scripts and automation
- Headless processing (limited support)

**Note:** Full headless/non-interactive CLI is limited. For complex automation, see **[API Reference](api_reference)** for scripting options.

---

## Installation & Access

### Windows

**After installation, launch from:**

```bash
# Standard command
qelectrotech

# Or full path
"C:\Program Files\QElectroTech\qelectrotech.exe"
```

**Add to PATH** for easier access:
1. Find installation directory (usually `C:\Program Files\QElectroTech\`)
2. Add to Windows PATH via Environment Variables
3. Then use `qelectrotech` from any command prompt

### macOS

**After installation, launch from:**

```bash
# Via Homebrew
qelectrotech

# Or direct path
/Applications/QElectroTech.app/Contents/MacOS/QElectroTech
```

**Create alias** for easier access:
```bash
alias qet="/Applications/QElectroTech.app/Contents/MacOS/QElectroTech"
qet
```

### Linux

**After installation:**

```bash
# Package manager installations
qelectrotech

# AppImage
./QElectroTech-*.AppImage

# Flatpak
flatpak run org.qelectrotech.QElectroTech
```

---

## Basic Usage

### Open a Single File

```bash
qelectrotech myproject.qet
```

**Result:** Opens QET with the project loaded in the GUI

### Open Multiple Files

```bash
qelectrotech project1.qet project2.qet project3.qet
```

**Result:** Opens all projects in separate windows/tabs

### Open File from Different Directory

```bash
qelectrotech /home/user/projects/myschematic.qet
qelectrotech ~/Documents/diagram.qet
qelectrotech ./relative/path/project.qet
```

### Get Version Information

```bash
qelectrotech --version
qelectrotech -v
```

**Output:** Shows QElectroTech version number

### Get Help

```bash
qelectrotech --help
qelectrotech -h
```

**Output:** Lists available options and usage

---

## Command Line Options

### File Operations

| Option | Usage | Description |
|--------|-------|-------------|
| `--help` | `qelectrotech --help` | Show help message |
| `--version`, `-v` | `qelectrotech -v` | Show version number |
| `--license` | `qelectrotech --license` | Show the licence |
| `--lang-dir=DIR` | `qelectrotech --lang-dir=/opt/qet/lang` | Directory holding the translation files |

Four more options point QElectroTech at other folders:

| Option | Folder |
|---|---|
| `--common-elements-dir=DIR` | the shipped symbol collection |
| `--common-tbt-dir=DIR` | the shipped title block templates |
| `--config-dir=DIR` | your configuration files |
| `--data-dir=DIR` | your own symbols, title blocks and logs |

They are in every standard build (a packager can switch each one off at compile
time; run `--help` to see what yours has). The Windows portable archive's
launcher uses all four — see **[Installing on Windows without admin
rights](windows_without_admin)**.

- **A folder given on the command line wins** over the collection folder saved
  in the preferences, for that run.
- **They also apply to the headless runs**: the exports below, `--info`,
  `--resave` and `--run`, and they can go anywhere among the other arguments:

  ```bash
  qelectrotech --export-pdf --common-elements-dir=/srv/qet/elements project.qet out.pdf
  qelectrotech --run add_motor.js project.qet --common-elements-dir=/srv/qet/elements
  ```

  In builds before
  [PR #1262](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1262)
  (merged 2 October 2026) the headless runs ignored them, and an export took the
  option for the project file (*Project not found*).

**Note the two different syntaxes.** These options take their value with an
`=` sign. The export flags in the next section take theirs *positionally*.
A project file is given as a plain positional argument — there is no `-o` or
`--open` option.

### Project File

```bash
# Open specific project
qelectrotech myproject.qet

# Multiple projects open in separate windows
qelectrotech project1.qet project2.qet
```

---

## Export & Batch Operations

QET has a **headless export mode**: pass one of the flags below and it opens the
project, does the work and exits without showing a window.

```bash
qelectrotech --export-pdf myproject.qet out.pdf
```

Arguments are **positional**, not `--flag=value`. The shape is always
`qelectrotech <flag> <project.qet> <output>`. The project can be a `.qet` or a `.qetz`.

| Flag | Output |
|---|---|
| `--export-pdf` | one PDF, all sheets; add `--embed-project` to attach the project to it, `--bookmarks` for one bookmark per folio, `--mark-jump-targets` for a blinking red frame around the target of a cross-reference jump, `--link-report-arrows` to make the arrow of a linked folio report a link too (the label is one anyway) — the same as the four boxes of *Export to PDF*, see **[Printing and exporting](printing_and_export#the-project-file-inside-the-pdf)**. A PDF made with `--embed-project` can be turned back into the project with the **[PDF import](pdf_import)** |
| `--export-png` / `--export-svg` | a directory, one image per sheet; add `--svg-small-pictures` to `--export-svg` to store each picture at four times the size it is shown instead of its full resolution, the same as **SVG: smaller pictures** in the export dialog — see **[Printing and exporting](printing_and_export)** |
| `--export-dxf` | a directory, one DXF per sheet; add `--dxf-blocks` to write symbols as DXF blocks, `--dxf-attributes` to also make their texts block attributes — see **[DXF import & export](dxf)** |
| `--export-bom` | CSV (or `.xlsx` workbook) bill of materials (parts list); add `--no-slaves` to leave contact blocks and other slave symbols out, `--no-junctions` to leave junctions out — see **[Building a nomenclature query](nomenclature_query)** |
| `--export-wiring` | CSV (or `.xlsx`) from-to wiring list, from the project database (columns below) |
| `--export-cables` | CSV (or `.xlsx`) wiring list, built from the document XML; the same file as **Project → Export the wiring diagram**, with the wire's **Cable** as its last column — see **[Conductors](conductors)** |
| `--export-wires` | CSV (or `.xlsx`) conductor numbers |
| `--export-labels` | CSV (or `.xlsx`) one label per line for a label printer: `<project> <output> devices\|terminals\|cables\|wires [--full-designation]` — see **[Reports and lists](reports_and_lists)** |
| `--export-nets` | JSON electrical nets |
| `--export-links` | CSV cross-references |
| `--info` | JSON structural dump (stdout if no output path) |
| `--resave` | rewritten project: a `.qetz` when the output name ends in `.qetz`, a `.qetdb` when it ends in `.qetdb`, a `.qet` otherwise — see **[Project files](project_files)**. Refuses to write over a project another session has open unless `--ignore-lock` is given — see **[Saving safely](saving_safely#3-two-people-one-project)** |
| `--set-titleblock` | the project with title-block fields stamped; `.qetz` or `.qet` by the output name |
| `--check-elements` | validates `.elmt` files or a directory of them; add `--grid` to also warn about symbols off the grid (below) |
| `--run` | run a JavaScript macro against a project — see **[JavaScript Scripting](scripting)** |
| `--recover` | `<damaged.qetz> <output.qet>`: what can be read from a damaged `.qetz` — see **[Saving safely](saving_safely#6-from-the-command-line)** |
| `--from-database` | `<working-copy.sqlite> <output.qet>`: a project from the working copy a session that did not close normally left — see **[Saving safely](saving_safely#6-from-the-command-line)** |
| `--history`, `--history-on`, `--history-off`, `--history-keep`, `--history-diff`, `--last-change` | the history of saves a `.qetdb` keeps — see **[The one-file project](qetdb_project_file#the-history)** |
| `--revision`, `--export-delivery` | a `.qetdb` as it was at one save, or without its history — see **[The one-file project](qetdb_project_file#copies-an-old-revision-or-one-for-a-client)** |
| `--qetdb-repair` | `<damaged.qetdb> <repaired.qetdb> [--back-to-save]`: a repaired copy of a damaged `.qetdb` — see **[The one-file project](qetdb_project_file#repair)** |

Plus `--show-terminals`, which paints terminal markers into PDF/PNG/SVG/DXF
output.

**One folio group only** (`--export-pdf`, `--export-png`, `--export-svg`, `--export-dxf`):

| Flag | Does |
|---|---|
| `--folio-group G` | exports only the folios of the folio group `G`, including those of its levels below (`"Packing line"` picks `"Packing line / Cabinet CP1"` too). A folio's group is its own, else its plant |
| `--folio-subgroup S` | with `--folio-group`, only the folios of that sub-group (its own, else its location) |

```bash
qelectrotech --export-pdf --folio-group "Packing line / Cabinet CP1" project.qet cp1.pdf
qelectrotech --export-png --folio-group "Packing line / Cabinet CP1" --folio-subgroup Power project.qet out_dir
```

A name that matches no folio exits with `2` and lists the project's groups, as flags you can copy. `--folio-subgroup` without `--folio-group`, either flag without a name or given twice, and either flag on another export exit with `2`. Image files keep the folio's number in the whole project, so a folio has the same file name with or without the flag. See **[Folio groups](folio_groups#5-printing-or-exporting-one-group)**.

### Excel workbooks from the list exports

`--export-bom`, `--export-wiring`, `--export-cables`, `--export-wires` and
`--export-labels` write an Excel workbook instead of a CSV file when the output
name ends in `.xlsx` (any case); any other name gives the CSV as before.

```bash
qelectrotech --export-bom project.qet parts.xlsx
qelectrotech --export-labels project.qet labels.xlsx terminals
```

Every cell is text, so labels such as `-K1`, `1-2`, `01` or `1E3` open in Excel as
written; the exception is the numeric columns of the parts list (quantity,
prices, times), which are numbers. The workbook has one sheet, named after the
file. The same choice, **Excel workbooks (*.xlsx)**, is in the save dialogs of
the GUI list exports ([Building a nomenclature query](nomenclature_query#saving-as-an-excel-workbook)).

Not covered: `--export-links` writes its CSV text, and `--export-nets` its JSON (it is JSON whatever the name), into
whatever name you give, so an `.xlsx` name gets a file with the wrong
ending, which Excel will not open as a workbook (checked on build `7e82f9b88`; reported as [#2220](https://github.com/qelectrotech/qelectrotech-source-mirror/issues/2220)). The device-type and library exports and the
panel wire list are CSV only too.

**`--export-wiring` columns**, one row per wire, sorted by sheet then wire
number:

| Column | |
|---|---|
| `wire_number` | the wire's number |
| `from_element_label`, `from_terminal` | the symbol and terminal name at one end |
| `to_element_label`, `to_terminal` | the same at the other end |
| `diagram_position` | the sheet's place in the project |
| `conductor_uuid` | the wire's id in the project file |
| `from_terminal_index`, `to_terminal_index` | the terminal's number within its symbol, counted from 0, top to bottom then left to right — the number a **[script](scripting)**'s `addConductor()` takes. Empty when two terminals of one symbol sit at the same point |
| `from_terminal_uuid`, `to_terminal_uuid` | the terminal's id in the symbol |

Most shipped symbols leave their terminals unnamed, so `from_terminal` and
`to_terminal` are often empty; the index and uuid columns still say which
terminal each end is on. They were added as the last four columns
([PR #1248](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1248),
2 October 2026), so a reader of the older columns is not disturbed.

The four PDF switches (`--embed-project`, `--bookmarks`, `--mark-jump-targets`, `--link-report-arrows`)
are switches, not positional arguments: they may stand anywhere on the command line. On
any export other than `--export-pdf` they are reported on stderr and ignored.

**A repeatable PDF:** with the `SOURCE_DATE_EPOCH` environment variable set,
`--export-pdf` gives the same file, byte for byte, for the same project — see
*Environment Variables* below.

Exit codes: `0` success, `1` the work failed, `2` called wrongly — so these are
safe to chain in a script with `set -e`.

**`--check-elements --grid`:** without `--grid` the check is unchanged. With it,
a symbol that passes the other checks still gets a `WARN` when:

- its insertion point is on no connection point and off the outline of its
  frame (a corner or a T-junction has it where its lines meet);
- its frame (hotspot, width, height) is off the grid of 10;
- one of its connection points is off that grid.

```bash
qelectrotech --check-elements my_elements/ --grid
```

```
WARN  …/01coming_arrow.elmt  (grid: insertion point on no connection point and off the outline of the frame; frame off the grid (hotspot 6,10, size 30x20); 1 of 1 connection points off the grid)
```

Added in #1897.

**Reading projects with SQL:** `--query "SELECT …" file…` runs one read-only
`SELECT` on the project database of each file, in any format, and prints CSV or
(with `--json`) JSON. The views and columns are listed in
**[The one-file project](qetdb_project_file#5-reading-many-projects-with---query)**.

`QT_QPA_PLATFORM=offscreen` is enough; no Xvfb is needed. Always set a timeout
in automated runs.

Full detail, including the `--set-titleblock` assignment syntax:
**[Automating QElectroTech](api_reference)**.

---

## Common Workflows

### Workflow 1: Open Project for Editing

```bash
# Open project
qelectrotech myschematic.qet

# User edits in GUI, saves manually
```

### Workflow 2: Batch Open Multiple Projects

```bash
# Open all QET files in current directory
qelectrotech *.qet

# Open all in a specific folder
qelectrotech /projects/2024/*.qet
```

### Workflow 3: Integration with Scripts

```bash
#!/bin/bash
# Script to open latest project

latest=$(ls -t *.qet | head -1)
qelectrotech "$latest"
```

### Workflow 4: Project with Parameters

```bash
# Open and pass parameters (if supported)
qelectrotech --project myproject.qet
```

---

## Scripting & Automation

### Launching QET from Scripts

**Bash:**
```bash
#!/bin/bash
qelectrotech /path/to/project.qet &
```

**Python:**
```python
import subprocess

subprocess.Popen(['qelectrotech', '/path/to/project.qet'])
```

**PowerShell (Windows):**
```powershell
& "C:\Program Files\QElectroTech\qelectrotech.exe" "project.qet"
```

### Batch Processing Multiple Files

**Bash script to open all projects:**
```bash
#!/bin/bash
for file in *.qet; do
    echo "Opening $file..."
    qelectrotech "$file" &
done
wait
```

### Advanced Automation

For complex automation:
1. Use the export flags above — they cover PDF, images, BOM, wiring lists,
   nets, cross-references and title-block stamping
2. For loops, conditionals, or reading the model to decide what to export,
   use JavaScript scripting: `--run script.js project.qet`, or "Run
   Script..." in the GUI. See **[JavaScript Scripting](scripting)**.
3. For anything neither covers, write a program of your own that reads and
   writes the `.qet` / `.elmt` XML directly — see
   **[Automating QElectroTech](api_reference)**

QET still has no plugin system: nothing runs automatically, and no project
file can carry or trigger a script. Every script run is explicit.

---

## Environment Variables

### Setting QET Location in Scripts

**Linux/macOS:**
```bash
export QET_PATH="/usr/bin/qelectrotech"
$QET_PATH myproject.qet
```

**Windows (PowerShell):**
```powershell
$env:QET_PATH = "C:\Program Files\QElectroTech\qelectrotech.exe"
& $env:QET_PATH "project.qet"
```

### `SOURCE_DATE_EPOCH`: the same PDF every time

`--export-pdf` reads one environment variable. With `SOURCE_DATE_EPOCH` set
to a number of seconds since 1 January 1970 UTC (the
[reproducible-builds.org](https://reproducible-builds.org/docs/source-date-epoch/)
convention), the PDF's dates are that time and its document id comes from the
pages, so two exports of the same project are identical:

```bash
SOURCE_DATE_EPOCH=$(git log -1 --format=%ct) qelectrotech --export-pdf project.qet project.pdf
```

Without it, the PDF carries the time of the export. A value that is not a whole
number of seconds is reported on stderr and ignored. The print window's PDF
does not read it. More in **[Printing and exporting](printing_and_export)**.

### Custom Configuration

QET's organisation and application name are both literally `"QElectroTech"`
(checked in `main.cpp`), which is what Qt's `QSettings` uses to place the
settings:

| System | Settings are kept in |
|---|---|
| Windows | the registry, `HKEY_CURRENT_USER\Software\QElectroTech\QElectroTech` |
| Linux | `~/.config/QElectroTech/QElectroTech.conf` — capitalised, not a lowercase `qelectrotech/` folder |
| macOS | the system preferences, a `.plist` file under `~/Library/Preferences` |

**`QET_SETTINGS_DIR`** moves them. Set to a folder, QElectroTech keeps its
settings in an ini file in that folder instead, `<folder>/QElectroTech/QElectroTech.ini`,
on every system. A script or tool that runs QElectroTech headlessly can give
each run its own settings this way, without touching the user's:

```bash
QET_SETTINGS_DIR=/tmp/qet-run1 qelectrotech --export-pdf project.qet out.pdf
```

### `QET_EAGER_FOLIOS`: build every folio on open

Since lazy folios (PRs #1468 and #1472), a project opens with only the folios
you look at built. **`QET_EAGER_FOLIOS=1`** builds every folio when the project
opens, as before. See **[Project files](project_files)**.

```bash
QET_EAGER_FOLIOS=1 qelectrotech big-project.qetz
```

There is no `QET_CONFIG_DIR` variable. `--config-dir=DIR` (table above) is a
different thing: the folder for QElectroTech's own configuration files, such
as saved text patterns and summary queries, not the settings.

To copy your settings to another computer, or keep several sets of them, use
**Settings → Save settings as...** and **Load settings...** —
see **[Saving and loading settings](settings_file)**.

---

## Exit Codes

QElectroTech typically returns:

| Code | Meaning |
|------|---------|
| `0` | Success - program ran without errors |
| `1` | Error - general error occurred |
| `2` | Error - invalid command line arguments |

**Example - Check for errors:**
```bash
qelectrotech myproject.qet
if [ $? -ne 0 ]; then
    echo "QET failed to launch"
fi
```

---

## Troubleshooting

### "Command not found: qelectrotech"

**Problem:** QET not in PATH

**Solutions:**
1. **Add to PATH:**
   - Windows: System Properties → Environment Variables
   - Linux/macOS: Add to `~/.bashrc` or `~/.zshrc`:
     ```bash
     export PATH="/usr/local/bin:$PATH"
     ```

2. **Use full path:**
   ```bash
   /usr/bin/qelectrotech project.qet
   # or
   "C:\Program Files\QElectroTech\qelectrotech.exe" project.qet
   ```

3. **Check installation:**
   ```bash
   which qelectrotech  # Linux/macOS
   where qelectrotech  # Windows
   ```

### "Permission denied"

**Problem:** Executable doesn't have permission

**Solution:**
```bash
# Linux/macOS
chmod +x /path/to/qelectrotech
ls -l /path/to/qelectrotech  # Should show x permission
```

### "File not found" on project

**Problem:** Path to `.qet` file is incorrect

**Solutions:**
```bash
# Use absolute path
qelectrotech /home/user/projects/myproject.qet

# Use relative path from current directory
cd /home/user/projects
qelectrotech myproject.qet

# Check file exists first
ls -la myproject.qet
qelectrotech myproject.qet
```

### "Library not found" or "Missing dependencies"

**Problem:** Qt libraries not installed

**Solutions** (Qt 6 — current QET builds against Qt 6, not Qt 5):
- **Ubuntu/Debian:** `sudo apt install libqt6gui6 libqt6svg6`
- **Fedora:** `sudo dnf install qt6-qtbase qt6-qtsvg`
- **macOS:** `brew install qt6`

---

## Advanced Usage

### Running QET in Background

**Linux/macOS:**
```bash
qelectrotech myproject.qet &
```

**Windows (PowerShell):**
```powershell
Start-Process qelectrotech -ArgumentList "project.qet"
```

### Capturing Output

```bash
# Redirect to log file
qelectrotech myproject.qet > qet.log 2>&1

# Run silently
qelectrotech myproject.qet >/dev/null 2>&1
```

### Running Multiple Instances

```bash
# Open different projects simultaneously
qelectrotech project1.qet &
qelectrotech project2.qet &
qelectrotech project3.qet &
wait  # Wait for all to finish
```

### Cron/Scheduled Tasks

**Linux/macOS - Schedule daily backup:**
```bash
# In crontab -e
0 2 * * * /usr/bin/qelectrotech ~/projects/*.qet > ~/logs/qet_backup.log 2>&1
```

---

## Limitations & Workarounds

| Limitation | Workaround |
|-----------|-----------|
| No CLI option to create or edit a diagram *from a flag* | Use JavaScript scripting (`--run`) for edits with real undo, or the `.qet` XML directly for anything scripting doesn't cover — see **[JavaScript Scripting](scripting)** and **[Automating QElectroTech](api_reference)** |
| One project per invocation | Loop in the shell; each run is independent |

> **Corrected September 2026.** This section previously claimed QET had no
> headless export and no CLI PDF export, and pointed readers at Python
> scripting and plugins that do not exist. Headless export has shipped for some
> time — see the export flags above.

---

## Best Practices

### Script Development

✅ **Do:**
- Use absolute paths for reliability
- Check file existence before opening
- Capture exit codes
- Log output for debugging
- Test with sample projects first

⚠️ **Don't:**
- Assume `qelectrotech` is in PATH
- Use relative paths without `cd` first
- Ignore error messages
- Try to automate complex tasks via CLI (use scripting instead)

### Error Handling

```bash
#!/bin/bash
# Good error handling

QET="qelectrotech"
PROJECT="myproject.qet"

# Check if file exists
if [ ! -f "$PROJECT" ]; then
    echo "Error: File not found: $PROJECT"
    exit 1
fi

# Run with error checking
if ! $QET "$PROJECT"; then
    echo "Error: QET failed to launch"
    exit 1
fi

echo "QET launched successfully"
```

---

## Integration Examples

### With Git

```bash
#!/bin/bash
# Open project modified in last commit

latest=$(git diff --name-only HEAD~1 HEAD | grep '\.qet$' | head -1)
if [ -n "$latest" ]; then
    qelectrotech "$latest"
fi
```

### With File Managers

**Create desktop launcher (Linux):**
```ini
[Desktop Entry]
Name=QElectroTech
Type=Application
Exec=qelectrotech %F
Categories=Graphics;Engineering;
```

### With IDEs/Editors

Some editors can open files with external apps:
- **VS Code:** Configure via `launch.json`
- **Vim:** Use `:!qelectrotech file.qet`
- **Emacs:** Use `(shell-command "qelectrotech file.qet")`

---

## Comparison: GUI vs CLI

| Task | GUI | CLI | Scripting |
|------|-----|-----|-----------|
| Open project | ✅ Easy | ✅ Easy | ✅ Possible |
| Manual editing | ✅ Best | ❌ N/A | ❌ N/A |
| Export single file | ✅ Easy | ⚠️ Limited | ✅ Possible |
| Batch export | ⚠️ Manual | ⚠️ Limited | ✅ Good |
| Automation | ❌ No | ⚠️ Limited | ✅ Best |
| Data extraction | ❌ No | ⚠️ Manual | ✅ Best |

---

## Getting Help

### Check Version & Help

```bash
# See QET version
qelectrotech --version

# See available options
qelectrotech --help

# Check if installed correctly
which qelectrotech
qelectrotech --version
```

### Community Support

- **[Forum](https://forum.qelectrotech.org/)** — Ask about CLI usage
- **[Code Forum](https://qelectrotech.org/forum/viewforum.php?id=17)** — Technical questions
- **[API Reference](api_reference)** — For scripting solutions

### Bug Reports

If CLI doesn't work as expected:
- **[GitHub Issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Report bugs
- Include: QET version, OS, exact command, error output

---

## Next Steps

- **[API Reference](api_reference)** — For advanced automation with Python/XML
- **[User Manual](user_manual)** — Understand QET features
- **[Scripts Forum](https://qelectrotech.org/forum/viewforum.php?id=14)** — Community scripts and examples
- **[Development Roadmap](development_roadmap)** — Planned CLI improvements

---

## Quick Reference

```bash
# Basics
qelectrotech                           # Launch QET
qelectrotech myproject.qet             # Open project
qelectrotech --version                 # Show version
qelectrotech --help                    # Show help

# Multiple projects
qelectrotech *.qet                     # Open all QET files
qelectrotech project1.qet project2.qet # Open specific files

# Background operation
qelectrotech myproject.qet &           # Launch in background

# With logging
qelectrotech myproject.qet > output.log 2>&1
```

---

**Ready to automate?** See **[API Reference](api_reference)** for scripting, or ask on **[Forum](https://qelectrotech.org/forum/)** for CLI help!
> Checked against build `7e82f9b88` on 2026-12-19 (Excel workbooks from the list exports: `--export-bom`, `--export-wiring`, `--export-cables`, `--export-wires`, `--export-labels devices` and `--export-links` to `.xlsx` run by hand with that build's binary, the first five read back as zip files with the sheet XML inspected; `--export-links` came out as plain text; `--export-nets` read from source only; `--export-labels` row added to the table from `cli_export.cpp`). Earlier: checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: by hand, `--export-png` with `--folio-group` and `--folio-subgroup` on a project with groups (4 folios exported, the file numbers are those of the whole project), the exit-2 cases (unknown group with its list, `--folio-subgroup` alone, `--folio-group` on `--export-bom`); `--link-report-arrows` read from `cli_export.cpp` only.
> Earlier: checked against upstream master `98d04e2a9` on 2026-12-14 (build-fast of that tree: `--export-pdf` run with and without `--embed-project --bookmarks --mark-jump-targets` on `examples/schema_indus.qet`; flag names read from `cli_export.cpp`).
> Earlier: checked against build `7d5728e20` on 2026-12-05 (by hand: the flags added on 2026-12-05, run on that build; see the pages each row links to). Earlier sections: checked against build `b49ce16c4` on 2026-11-27 (read from source).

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
| `--help` or `-h` | `qelectrotech --help` | Show help message |
| `--version` or `-v` | `qelectrotech --version` | Show version number |
| `--open` or `-o` | `qelectrotech -o project.qet` | Open project file (same as positional) |

### Project File

```bash
# Open specific project
qelectrotech myproject.qet

# Multiple projects open in separate windows
qelectrotech project1.qet project2.qet
```

---

## Export & Batch Operations

**Note:** Current CLI export support is limited. For batch export, use:
1. **GUI export** (File → Export)
2. **Python scripting** via **[API Reference](api_reference)**
3. **Script plugins** (Terminal Block Generator, custom scripts)

### Future CLI Features (QET 2.0)

Planned improvements include:
- `--export` or `-e` — Export to format (PDF, PNG, SVG, DXF)
- `--batch` — Process multiple files
- `--output` — Specify output directory
- Headless mode for automated workflows

See **[Development Roadmap](development_roadmap)** for timeline.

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
1. Use **Python scripting** to manipulate XML files
2. Use **plugins** for custom functionality
3. See **[API Reference](api_reference)** for details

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

### Custom Configuration

QET reads configuration from:
- **Linux/macOS:** `~/.config/qelectrotech/`
- **Windows:** `%APPDATA%\QElectroTech\`

Environment variables for configuration (if supported):
```bash
QET_CONFIG_DIR=/custom/config qelectrotech
```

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

**Solutions:**
- **Ubuntu/Debian:** `sudo apt install libqt5gui5 libqt5svg5`
- **Fedora:** `sudo dnf install qt5-qtbase qt5-qtsvg`
- **macOS:** `brew install qt5`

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

### Current Limitations

| Limitation | Workaround |
|-----------|-----------|
| No headless/batch export | Use Python scripting to process XML |
| No PDF export via CLI | Use GUI export or scripting |
| No diagram generation via CLI | Use XML manipulation or plugins |
| Limited CLI options | Use API/scripting for complex tasks |

### Recommended Alternatives

**For automation:** Use **[Python scripting](api_reference#scripting)** to:
- Parse project XML
- Extract data
- Generate reports
- Batch process files

**For complex workflows:** Use **[Plugins](api_reference#plugins)**:
- Terminal Block Generator (example)
- Custom automation plugins
- Integration with other tools

---

## Future CLI Enhancements

### Planned for QET 2.0

Potential improvements:
- `--export` — Batch export to various formats
- `--headless` — Run without GUI
- `--batch` — Process multiple files
- `--script` — Run automation scripts
- `--convert` — Convert between formats
- Better exit codes and logging

See **[Development Roadmap](development_roadmap)** for details.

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
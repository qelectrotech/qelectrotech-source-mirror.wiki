# Frequently Asked Questions

Quick answers to common questions about QElectroTech. Can't find your answer? See **[Getting Help](#getting-help)** below.

## Installation & Setup

### Q: Where do I download QElectroTech?

**A:** Visit **[qelectrotech.org/downloads](https://qelectrotech.org/downloads/)** for:
- Windows installer (.exe, .msi)
- macOS package (.dmg)
- Linux AppImage, Flatpak, Snap packages
- Source code for building from source

**Or install via package manager:**
- **Ubuntu/Debian:** `sudo apt install qelectrotech`
- **Fedora:** `sudo dnf install qelectrotech`
- **Arch:** `sudo pacman -S qelectrotech`

### Q: What are the system requirements?

**A:** Minimum requirements:
- **Windows:** Windows 7 or later (32-bit or 64-bit)
- **macOS:** macOS 10.12 or later
- **Linux:** Qt5-compatible distribution (Ubuntu 18.04+, Fedora 25+, etc.)
- **RAM:** 512 MB (1 GB recommended)
- **Disk:** 100 MB for installation

**Note:** Exact requirements vary by version. Check releases page for details.

### Q: How do I uninstall QElectroTech?

**A:**
- **Windows:** Control Panel → Programs → Uninstall (or Windows Installer if portable)
- **macOS:** Drag QElectroTech from Applications to Trash, empty Trash
- **Linux (apt):** `sudo apt remove qelectrotech`
- **Linux (Flatpak):** `flatpak uninstall org.qelectrotech.QElectroTech`
- **AppImage:** Delete the downloaded .AppImage file

### Q: Is QElectroTech free?

**A:** Yes! Completely free and open-source:
- **License:** GNU GPL v3 (free software license)
- **Source code:** Publicly available on GitHub
- **No cost:** No licensing fees, subscription, or restrictions
- **Legal:** Can be used for personal, educational, and commercial projects

See **[License](license)** for details.

---

## Getting Started

### Q: I just installed QET. How do I create my first diagram?

**A:** Follow the **[Quick Start Guide](quick_start_guide)** for a step-by-step tutorial. You'll:
1. Create a new project
2. Add elements from the library
3. Connect them with wires
4. Add labels
5. Save your work

Takes about 10 minutes!

### Q: How do I add elements to my diagram?

**A:**
1. Find the **Elements panel** on the right side
2. **Search:** Type in the search box (e.g., "switch", "relay")
3. **Browse:** Expand categories (Control, Electrical, etc.)
4. **Drag:** Click and drag element onto canvas
5. **Place:** Release to place; drag again for another copy

**Tips:**
- Browse by category if you don't know the name
- Double-click category name to expand it
- **Double-click** an element to place it (it follows the pointer until you
  click), or drag it onto the sheet. Press **Space** to rotate a selected
  element

### Q: How do I connect elements with wires?

**A:**
There is no wire tool. Wires are drawn straight from a terminal:

1. **Press the mouse button on a terminal** (a connection point on the
   element's edge)
2. **Drag** to the next element's terminal, keeping the button down
3. **Release** on it — the wire is drawn and routed automatically

**Important:** Release on a terminal. Released anywhere else, no wire is
created.

### Q: How do I add labels to wires and elements?

**A:**
1. **Double-click** on the wire or element
2. **Type your label:**
   - Wire: "L1", "Signal_A", "24V"
   - Element: "S1", "R1", "M1"
3. Press **Enter**

Label now appears on the object.

### Q: Can I undo mistakes?

**A:** Yes! 
- **Ctrl+Z** (Windows/Linux) or **Cmd+Z** (macOS) — undo
- **Ctrl+Y** or **Ctrl+Shift+Z** (macOS) — redo
- You can undo many steps by pressing multiple times

---

## Creating & Saving Diagrams

### Q: What file format does QElectroTech use?

**A:** 
- **Projects:** `.qetz` files by default — a zip holding the folios as XML
  files, the symbols, title blocks and pictures, and the engineering data in
  an SQLite database. Projects can also be saved as `.qet`, a single XML file,
  and older `.qet` files still open
- **Elements:** `.elmt` files (XML format for custom symbols)

See **[Project files](project_files)**, **[Project XML Structure](project_XML)** and **[Elements XML Structure](elements_XML)** for technical details.

### Q: Can I open QET files in other software?

**A:** Partially:
- `.qet` and `.elmt` are XML, so text editors can view/edit them
- a `.qetz` is a zip: any unzip tool opens it, and any SQLite tool reads the
  `project.sqlite` inside (see **[Project files](project_files)**)
- For electrical design software: Export to DXF or SVG for compatibility
- For documentation: Export to PDF or PNG

See **[User Manual → Export & Printing](user_manual#export--printing)** for export options.

### Q: How do I export my diagram?

**A:**
1. **File → Export** (or right-click project/sheet)
2. Choose format:
   - **PDF** — Best for sharing/printing
   - **PNG** — Image format for web/documents
   - **SVG** — Vector format, editable
   - **[DXF](dxf)** — CAD format (see the page for fidelity limits)
3. Choose location and filename
4. Click Export

### Q: How do I print my diagram?

**A:**
1. **File → Print** (Ctrl+P)
2. **Configure:**
   - Color or black & white
   - Page size and orientation
   - Scaling (fit to page, actual size, etc.)
3. Print to printer or PDF
4. For multi-page: Set up sheet (page) layout first

### Q: How do I save my project?

**A:**
- **File → Save** (Ctrl+S) — Save current changes
- **File → Save As** — Save with new name
- **Autosave:** off by default. Set an interval in minutes for *Automatic backup of projects* in **Settings → Configure QElectroTech →
  General**, tab **Projects**; it applies from the next start. Crash-recovery
  copies are separate and always on — see "QET crashed" below
- Projects save as `.qetz`, a zipped project. **File → Save as** offers
  `.qet` too, and **File → Save a copy for an older QElectroTech** writes a
  `.qet` copy for versions that cannot open a `.qetz`. See **[Project files](project_files)**

### Q: I saved my `.qet` and now there is a `.qetz` beside it

**A:** That is expected. Saving a project opened from `name.qet` writes
`name.qetz` beside it, in the zipped format, and leaves `name.qet` as it was;
from then on the project is the `.qetz`. A message says so the first time. To
keep working in `.qet`, use **File → Save as** with the file type
**Project QElectroTech (*.qet)**. See **[Project files](project_files)** §1.

---

## Projects & Organization

### Q: How do I create multiple diagrams in one project?

**A:**
1. **Right-click in Project panel** (left side)
2. **New Sheet** (a sheet = one page/diagram)
3. Choose sheet type (Single-line, Multiline, etc.)
4. Enter title
5. New diagram ready to edit

**Organize:**
- Drag sheets to reorder them
- Right-click sheet for rename/properties

### Q: How do I organize a large project?

**A:** Best practices:
- **Group by function:** Power, Control, Safety, etc.
- **Name clearly:** "Main Power", "Control Logic", "Outputs", etc.
- **Use multiple sheets:** One per major section
- **Consistent labeling:** Use reference designators (S1, R1, etc.)

See **[Tips & Tricks](tips_and_tricks)** for advanced organization strategies.

### Q: Can I share projects with other QET users?

**A:** Yes!
- **Email project files** — Portable, self-contained. Someone on
  QElectroTech 0.200.0 or older needs a `.qet`: **File → Save a copy for an
  older QElectroTech**
- **Cloud storage:** Dropbox, Google Drive, etc.
- **Version control:** Push to Git repo, collaborate
- **Network drive:** Share on company network

**Note:** Both users need QET installed to edit. Others can view via PDF export.

---

## Elements & Libraries

### Q: Where are all the available elements?

**A:** In the **Elements panel** (right side):
- **Built-in library:** 8,000+ symbols included
- **Search:** Type component name or number
- **Browse:** Expand categories for different types
- **Community:** Additional elements on [qelectrotech.org/elements](https://qelectrotech.org/)

### Q: Can I create custom elements?

**A:** Yes! See **[Creating Elements](elements_XML)** for detailed instructions to:
- Design element graphics
- Define connection terminals
- Create metadata
- Package for sharing

---

## Wires & Connections

### Q: My wires aren't connecting properly

**A:** Common issues:
1. **Not clicking on terminal** — Click directly on the small dot (terminal), not near it
2. **Broken connection** — Delete wire, reconnect to correct terminal
3. **Crossing wires without connecting** — Crossing wires don't join; must connect at terminal
4. **Element has no terminals** — Check element type; not all symbols can connect

**Solution:**
- Select wire with Selection tool
- Right-click → Delete
- Redraw, clicking precisely on terminals

### Q: Can I edit wire paths?

**A:** Yes!
1. **Select the wire** (click on it)
2. **Drag the handles** on its segments to change the route
3. **Edit → Reset conductors** (Ctrl+K) throws the changes
   away and lets QElectroTech route the selected wires again

### Q: What does a crossed wire mean in QET?

**A:** By default, crossing wires **do NOT connect**. They're just visual crosses for complex diagrams. Explicit terminal connections are required.

---

## Performance & Issues

### Q: QET is running slowly with my large project

**A:** Tips to improve performance:
1. **Reduce zoom level** if viewing entire diagram
2. **Hide the grid** (Display → Display the grid)
3. **Close unused panels** (View → Panels)
4. **Split into multiple sheets** if diagram is very large (100+ elements)
5. **Turn off selection handles** when not editing

For very large projects (1000+ elements), performance may be limited.

**Opening is slow?** A project saved by a recent version opens without
building every sheet: each is built when you first open its tab. An older
file builds them all, and the log says *Project opened with every folio
built*; saving it once with a recent version fixes that. Printing, exporting
and Search and replace still build every sheet. See **[Project files](project_files)** §6.

### Q: My file won't open

**A:** Try:
1. **Check file location** — Ensure .qet file exists and is readable
2. **Verify permissions** — File should be readable/writable
3. **Version compatibility** — Try opening in different QET version
4. **Repair corrupted file** — Open in text editor, check for XML errors
5. **Restore backup** — If file is corrupted

See **[Issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** for bug reports.

### Q: QET crashed — how do I get my work back?

Every 20 minutes QElectroTech writes a crash-recovery copy of each open project
that changed since the last copy. If nothing changed, no copy is written, so a
big project that sits unchanged no longer freezes for a moment every 20
minutes ([PR #1013](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1013)).

It keeps **the last three copies** of each project, written in turn
([PR #1167](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1167), merged 2026-09-29). If a project was already damaged when
a copy was taken, that copy only replaces the oldest of the three, not your
only one.

At the next start after a crash, a window titled **Recovery files** lists each project with a drop-down of its copies. The
newest, marked *(newest)* (*most recent*), is selected; pick an older
one if the newest is the broken one. The copies you did not pick are deleted.

![The Recovery files window: one project listed, with a drop-down set to its newest copy, marked (newest), and Cancel and OK buttons](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/faq-recovery-files.png)

A copy that cannot be read gives a warning instead of crashing QElectroTech
again ([PR #1031](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1031)).

This is separate from **autosave**, which saves the project itself on a timer
and is off unless you set an interval for *Automatic backup of projects* (*Autosave projects*) in **Configure QElectroTech > General**.

### Q: What does a crash report contain?

After a crash, QElectroTech shows a report to send with your bug report. On
Windows it now says what went wrong and where ([PR #1181](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1181), merged
2026-09-30):

- the error by name, such as *access violation* or *stack overflow*, and for a
  bad memory access the address used;
- where it happened, and the chain of calls that led there, one line per step
  as `module+offset`;
- crashes from a failed check (`abort()`) or a fatal Qt error, which used to
  leave no report at all.

Include the whole report when you report the crash: a developer with the same
build can turn each `module+offset` line into a function and line in the
source. Reports from Linux are unchanged.

### Q: QET won't start

**A:** Try:
1. **Reinstall:** Remove and reinstall QElectroTech
2. **Check logs:** Look for error messages on startup
3. **Try a clean profile:** Start from a fresh configuration to rule out a bad setting
4. **Clear cache:** Remove ~/.qelectrotech/ (Linux) or AppData (Windows)
5. **Update Qt:** Ensure Qt libraries are current

---

## File Compatibility

### Q: Can I open QET files from older versions?

**A:** Yes! QET maintains backward compatibility:
- Older .qet files open in newer versions
- Since October 2026 projects are saved as `.qetz`, which QElectroTech 0.200.0
  and older cannot open; give them a copy from **File → Save a copy for an
  older QElectroTech**
- A `.qetz` saved by a later version that this one may read opens
  read-only, with a message; **Save as** keeps a copy in this version's format
- Some formatting may change with UI updates
- Features added in newer versions won't be present in older files

**Best practice:** Keep files in current QET format.

### Q: What about files from different QET versions?

**A:** Generally compatible, but:
- Files made in v0.100 should open in v0.100+
- Files from v0.9 work in v0.100
- Very old files (v0.6 and earlier) may have compatibility issues

If having trouble, see **[Issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)**.

---

## Advanced Topics

### Q: How do I create element libraries?

**A:** 
1. Create custom elements (see **[Creating Elements](elements_XML)**)
2. Organize in folders
3. Distribute `.elmt` files to users
4. Users copy to element collection directory

Or publish on **[Community Elements](https://github.com/qelectrotech/qelectrotech-elements)** repository.

### Q: Can I use QET in scripts or automation?

**A:** Limited support:
- Python terminal block generator available
- Some command-line support in development
- See **[Contributing](contributing)** for scripting roadmap

### Q: How do I contribute to QElectroTech?

**A:** Multiple ways:
1. **Report bugs** — [GitHub Issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)
2. **Create elements** — Share symbols and components
3. **Translate** — Help internationalization efforts
4. **Write code** — See **[Contributing](contributing)** for guidelines

### Q: Where can I find example projects?

**A:** Examples available:
- **PDF schemas:** [qelectrotech.org/schemas_pdf](https://download.qelectrotech.org/qet/schemas_pdf)
- **Forum gallery:** [qelectrotech.org/forum](https://qelectrotech.org/forum/)
- **Your own projects:** Once experienced, create reference diagrams

---

## Platform-Specific Questions

### Q: How do I launch QET on Linux?

**A:** 
- **Application menu** — Search for QElectroTech
- **Command line:** `qelectrotech`
- **Desktop shortcut:** Create launcher for quick access

### Q: How do I launch QET on macOS?

**A:**
- **Applications folder** → Double-click QElectroTech
- **Launchpad** → Click QElectroTech
- **Dock** → Drag application to Dock for quick access

### Q: How do I launch QET on Windows?

**A:**
- **Start menu** → Search "QElectroTech" and click
- **Desktop shortcut** → Double-click (if created during install)
- **Command line:** `qelectrotech` (if in PATH)

---

## Didn't Find Your Answer?

**Resources:**
- **[Quick Start Guide](quick_start_guide)** — Get started in 10 minutes
- **[User Manual](user_manual)** — Complete feature documentation  
- **[Tips & Tricks](tips_and_tricks)** — Advanced workflows
- **[Forum](https://forum.qelectrotech.org/)** — Ask the community (very responsive!)
- **[GitHub Issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Report bugs and request features
- **[Community](community)** — Find help and connect with users

---

## Still Stuck?

Post on the **[QElectroTech Forum](https://forum.qelectrotech.org/)** with:
1. Description of your problem
2. QET version you're using
3. Steps to reproduce
4. Screenshots if helpful
5. Your operating system

Community members are very helpful and responsive!

# Preferences reference

*Settings → Configure QElectroTech*, in the **Settings** menu of every
window, opens these pages, listed down the left:

| Page | What it sets | § |
|---|---|---|
| **General** | interface, paths, startup, element and text defaults, grid and keyboard movement | 1 |
| **New project** | the defaults a new project and a new sheet start with | 2 |
| **Export**, **Printing** | export and print defaults | 3 |
| **3D mouse** | only in builds with 3D mouse support | 4b |

Keys, toolbars and gestures are set in another window, *Settings →
Customize...*, with five tabs: **Toolbars**, **Toolbar contents**,
**Shortcut bar**, **Shortcuts** and **Mouse gestures** (§3b, §4, §4c).
Until 4 December 2026 these pages were also in Configure QElectroTech
([PR #2086](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2086));
no setting moved or was reset. They are described in full on
**[Customising QElectroTech](customising)**.
There is no separate "Display" or "Grid" category; those live inside
*General*.

A second, related dialog — **Project Properties** — reuses one of these
pages (New project/New sheet) to edit the *current project's* defaults
instead of the application's. See §2.

Source: `sources/configdialog.cpp` (the dialog shell),
`sources/ui/configpage/` (the pages),
`QETApp::configureQET()` (where they're assembled).

---

## 1. General

The largest page, in several groups:

### Collection and title-block paths

Six folder pickers, letting you relocate every collection the app reads:
common elements, company elements, custom (your own) elements, company
title-block templates, custom title-block templates, and custom macros.

> **This is exactly the setting behind a real bug.** Relocating the common
> collection to a folder path with no trailing slash used to silently break
> IEC 81346 prefix lookups for every element (bugtracker #671) — fixed
> upstream. If prefixes ever stop working after you use this dialog, that
> history is why.

### Interface

- Use system colours
- Use trackpad gestures
- Allow zooming out beyond the sheet edge
- HDPI scaling rounding policy (round up at .5, always ceil, always floor,
  round up at .75, or no rounding) — matters on fractional-scale displays
- Language

Three more options in this group come with the features on
**[Drawing faster](drawing_faster)**:

| Option | Default | Pull request |
|---|---|---|
| *Double-clicking in the collection opens the element editor instead of inserting it* — double-click in Collections opens the editor instead of placing the symbol | off (double-click places) | [PR #1042](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1042) |
| *Show commands near the selection* — a small command bar beside what you just clicked | **on** | [PR #1055](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1055) |
| *Right-button mouse gestures* — right-drag runs a command from a ring | **on** | [PR #1057](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1057) |
| *Show search results as a sorted list* — a Collections search shows one ranked list. Untick it for the filtered tree search of older versions. The Insert picker and the shortcut bar stay ranked either way | **on** | [PR #1083](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1083) |

The wires-per-terminal options — a master switch, the most wires per
terminal, and one wire per folio report — are in this tab too, below
*Show the properties of a selected conductor…*
([PR #1272](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1272));
see **[Wires per terminal](wires_per_terminal)** §1.

### Startup state

- Show the grid by default (takes effect on the *next* launch, not
  immediately)
- Show guides by default (same — next launch)

### Element management

- Highlight elements embedded in the project (vs. referenced from a
  collection)
- A cap on how many primitives the element editor's parts list will render
  before giving up — raising it can slow the editor down or crash it on a
  very complex element

### Scripts and AI assistant

On the *Projects* tab of *General*, both **off by default**:

| Option | Does |
|---|---|
| *Allow running JavaScript scripts (Project > Run a script, and --run)* (*allow running JavaScript scripts*) | lets scripts and script buttons run. A script runs with your rights; only run scripts you trust. See **[JavaScript Scripting](scripting)** |
| *Allow an AI assistant to act on the open project (live mode)* | lets a connected assistant work in the open window. Takes effect at the next start; unticking it cuts the connection at once. See **[Live mode](assistant_live_mode)** |

### Element texts, independent texts, other texts

Default font size and behaviour for each of these three separately — an
element's own dynamic text fields, free-standing text on a sheet, and
everything else, respectively.

### Grid and keyboard movement

- Grid spacing (1–30)
- Keyboard-nudge step (1–30) — how far arrow keys move a selection
- Keyboard-nudge step with **Ctrl** held (1–9) — the fine-movement modifier (Alt before [PR #1395](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1395); the box is still titled *Keyboard movement with the ALT key*)
- *Grid for texts moved with the mouse*: 1:1,
  1:2, 1:5, 1:10 of the sheet grid, or off — see
  **[Mouse modifiers](mouse_modifiers)** §2

### Settings for drawing, selecting and the symbol editor

*General* has the tabs **Appearance**, **Mouse and input**, **Projects**,
**Collections**, **Languages**, **texts**, **Grid + Keyboard** and **Editor**. The
settings below were added in November 2026. Every one that changes behaviour is
**off by default**, so nothing changes until you tick it. Each links to the page
that explains it.

**Appearance → Drawing on the sheet**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Corner radius of the selection frame (0: square)* | 10 | 0 to 10. Rounds the frame drawn round a selected or highlighted symbol. 0 draws it square, showing the symbol's frame as it is | [Drawing aids](drawing_aids) §12 |
| *Outline white and very pale wires in black* | off | draws a thin black line under wires lighter than 85 %, on screen, in print and in exports | [Conductors](conductors) §7 |
| *Copy terminal designation label formatting with Format Painter* | off | Copy text format and Apply text format also carry the style of each terminal's name between symbols; each terminal keeps its own name ([PR #2057](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2057)) | [Drawing aids](drawing_aids) §9 |

**Mouse and input → Zoom and navigation**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Zoom when following a cross reference* | 125 % | a jump along a cross reference or a folio report shows its target in the middle of the view at this zoom at least; a view already closer stays. 0 (shown as *Whole folio*) fits the whole folio as before. Up to 400 % | [Drawing aids](drawing_aids) §13 |

**Mouse and input → Selection**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Selection rectangle selects:* | *Everything it overlaps (as before)* | or *What lies wholly within it*, or *By direction: wholly within to the right, overlapped to the left* | [Mouse modifiers](mouse_modifiers) §5 |
| *Frame selected symbols clearly, in the highlight colour* | off | selected symbols are framed solid, wider, in the palette's highlight colour on a light fill. The thin grey dashes stay for hovering | [Drawing aids](drawing_aids) §12 |

**Mouse and input → Drawing and moving**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Pointer on the grid only while placing* | off | the pointer and the crosshair follow the mouse freely, and keep to the grid only while a tool places something or a press drags an item | [Drawing aids](drawing_aids) §4 |
| *Drag symbol texts without holding Shift* | off | a plain drag moves a symbol's text; Shift+drag moves the symbol | [Symbol texts](symbol_texts) §9 |
| *A new corner or T-junction replaces the one under it* | off | a corner or T-junction placed exactly on another takes its place, its wires going to the new one | [Wiring tools](wiring_tools) §2 |
| *With "auto conductor", a drag places a connection symbol on every wire it crosses* | off | dragging a corner, T-junction or folio report places one on every wire the drag crosses, in a project with *auto conductor* but without automatic connections | [Wiring tools](wiring_tools) §2 |
| *Dragging with Ctrl held copies the selection* | off | a Ctrl drag leaves a copy that follows the mouse and is put down at the release | [Mouse modifiers](mouse_modifiers) §2 |
| *Duplicate: the copy follows the mouse until a click* | off | Ctrl+D hangs the copy on the mouse like a paste, instead of stamping it at the configured spacing | [Keyboard-only control](keyboard_control) |

**Projects**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Reopen the projects of the last session at start* | off | with it ticked, each project also comes back on the folio it showed when you left | [Saving safely](saving_safely) |
| *Ask for the device labels when placing a macro* (group **Folios and macros**) | off | placing a macro opens a **Place the macro** dialog that asks for its labels and texts | [Templates](templates) §8 |

**Collections**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Updating the elements moves a symbol whose insertion point moved* | off | *Update elements from the collections* moves each placed copy back so its wires stay where they are | [Symbols already on the sheet](placed_symbols) §4 |
| *Find and edit a placed element in the collection it was taken from* | off | *Find in the panel* and *Edit the element* go to the collection file, not the project's copy | [Symbols already on the sheet](placed_symbols) §5 |

**Grid + Keyboard → Keyboard movement**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Move by the grid step instead (Display > Grid step)* | off | the arrow keys move by the sheet's grid step, for example 5 on the fine grid, instead of the fixed step. While it is ticked the two fixed-step boxes are disabled | [Keyboard-only control](keyboard_control) |

**Editor**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Symbol editor: draw like the folio, frame on the grid around the insertion point* | off | the symbol editor looks like a sheet, and the frame lies on the grid around the insertion point | [Using the element editor](element_editor) §10 |
| *Remember the last folder a file was picked from* | off | file-opening dialogs start where the last file came from. Pictures and PDFs each keep a folder of their own, and a folder that no longer exists sends the dialog back to the standard one. Saving and exporting are not affected. Off, pictures open in the pictures folder and PDFs in the documents folder | [Pictures on a sheet](pictures) §1 |

Three more switches are in menus, not in this dialog: **Display → Text grid →
Snap the middle of the text** ([Mouse modifiers](mouse_modifiers) §2),
**Display → Show → Drawing aids** ([Drawing aids](drawing_aids) §11) and the
selection filter button in the status bar ([Mouse modifiers](mouse_modifiers) §5).

Added in #1832, #1801, #1869, #1729, #1868, #1726, #1670, #1872, #1870, #1788,
#1817, #1896, #1799, #1779, #1796, #1954.

---

## 2. New project / New sheet

**The same page, two names**, depending on where you open it:

| Opened from | Title | Edits |
|---|---|---|
| *Settings → Configure QElectroTech* | **New project** | the defaults every future new project starts with |
| A project's own *Project properties* dialog | **New sheet** | that one project's defaults |

Five tabs, and this is the page behind everything documented in
**[Project XML](project_XML)**'s `newdiagrams` block:

| Tab | Sets |
|---|---|
| **Sheet** | border (rows/columns/size) and title block template |
| **Conductor** | the default conductor properties every new wire starts with |
| **Sheet reports** | the label formula for `next_report`/`previous_report` elements — see **[Linking wires across pages](folio_links)** §4 |
| **Cross-references** | master/slave label formulas — see **[Linking elements](element_linking)** |
| **Guides** | default alignment guides |

Changing this from *Preferences* (no project open) changes what **new**
projects get; it does not retroactively change any project already open.
Changing it from a project's *Properties* dialog changes only that project.

---

## 3. Export and Print

**These two pages share the same underlying widget** — Print is the export
widget with printing mode turned on, not a separate implementation. Both
expose:

- Output format: PNG, JPG, BMP, SVG or DXF (Print naturally constrains this
  further)
- Export the whole sheet (border + title block + content) or elements only
- Draw grid / draw border / draw title block
- Draw terminals / draw terminal names — off by default, since the
  interactive editor's terminal markers aren't meant to appear in output
- Keep conductor colours
- SVG-only: transparent background

These are the same settings the **File → Export** dialog itself exposes —
this page just sets what a *new* export starts with, the same relationship
New project/New sheet has to a brand-new project.

For the DXF format's own fidelity limits (what does and doesn't survive
export), see **[DXF import & export](dxf)**.

---

## 3b. Shortcut bar

A tab of *Settings → Customize...*. Chooses the commands the **S** shortcut bar shows, and so also the command
bar beside a selection and the gesture ring (unless the gesture ring has been
given a list of its own on **Mouse gestures**). Pick the
situation under *Context* — nothing selected, only wires, or anything else —
then move commands between *Available commands* and *In the bar, in order* with **Add →** / **← Remove**, and order them with **Move up** /
**Move down** or by dragging. **Default values** restores the defaults
for that situation. Stored in your settings, never in a project. See
**[Drawing faster](drawing_faster)**.

---

## 4. Shortcuts

The *Shortcuts* tab of *Settings → Customize...* lists every command that can have a key, grouped by where it
applies, with three columns: **Action** (with its icon), **Menu** (where the
command lives) and **Shortcut** (click it and press the new combination).
Every command of the sheet editor's menus and toolbars is listed.

- *Filter shortcuts…* and *All categories* narrow the list; the
  second filter shows all commands, only those with a key, only those
  without, or **conflicts only** — the fast way to find two commands
  fighting over the same key.
- **Search by key**: press a combination and the
  list shrinks to the command that uses it.
- **Copy list** copies the rows shown, tab-separated, ready to paste
  into a spreadsheet as a cheat sheet.
- **Reset everything** resets every key; the arrow at the end of a row
  resets that one.

A conflict is shown, not silently allowed. Details and a screenshot:
**[Customising QElectroTech](customising)** §1.

---

## 4b. 3D mouse

Only in builds with 3D mouse support: pan and zoom speed, zoom by push/pull or
twist, dead zone, inverting each direction, and binding the device's buttons
to commands. See **[3D mouse](3d_mouse)**.

---

## 4c. Toolbars

The *Toolbars* tab of *Settings → Customize...*: **Icon size** (*Default*, 16, 24, 32 or 48 px), **Buttons**
(*Icon only*, *Text beside the icon*, *Text under the icon*) and
**Lock the toolbars**, for the sheet editor, the element
editor and the title block editor. OK applies them to the windows already
open. Showing and hiding a toolbar stays on a toolbar's right-click menu.

**Toolbar contents** chooses
the buttons on each sheet editor toolbar and adds toolbars of your own;
**Mouse gestures** gives the
gesture ring its own commands and 4 or 8 directions; both are tabs of the
same window. See
**[Customising QElectroTech](customising)**.

---

## 5. What's notably *not* here

- **No per-diagram auto-save interval.** QET writes a periodic
  crash-recovery backup in the background, but its timing isn't a setting
  — see the User Manual's note on this, and
  **[After a crash](faq#q-qet-crashed--how-do-i-get-my-work-back)** in the FAQ
  for the three copies it keeps.
- **No setting for the file type a project is saved as.** Projects are saved
  as zipped `.qetz` files; **File → Save as** offers `.qet` too, and **File →
  Save a copy for an older QElectroTech** writes one. See
  **[Project files](project_files)**.
- **No project-wide "page size" setting** separate from the Sheet tab's
  border configuration above — border rows/columns/size *is* the page
  layout.
- **No dark-mode toggle distinct from "use system colours."** Theme follows
  the OS unless you opt out of that.
- **The sheet background colour is not on any page.** It is the **Sheet background color** button on the **Display**
  (*View*) toolbar: *System color* (follow the system theme, dark on a dark
  desktop), a list of fixed colours, recent choices, or *Other color…*. It
  applies to every open project and, since September 2026, is remembered
  between runs, recent choices included. It is kept in your settings, not in
  the project. See **[Printing and exporting](printing_and_export)** §4 for
  what it does to output.

## 6. Keeping your settings in a file

From the **Configuration** menu, below *Configure QElectroTech*:

| Entry | Does |
|---|---|
| **Save settings as...** | asks which parts to save — toolbars, shortcuts and gestures; defaults for new projects; all other settings; all three ticked to begin with — then saves them to a `.conf` file |
| **Load settings...** | replaces your settings, or only the parts the file holds, with a saved file, then **closes QElectroTech**; start it again to use them. A file holding only the defaults for new projects loads without closing |

![The Settings menu: Display, FullScreen Mode, Configure QElectroTech, Customize…, then Save settings as… and Load settings…](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/preferences-configuration-menu.png)

Use it to keep one set of settings per customer or drawing standard, to move
your settings to another computer, or to keep a copy before trying something.
The file is plain text in ini format, the same on every system.

- **Kept out of the file, and kept when loading:** window and dialog sizes and
  positions, and the recent-files lists. They belong to the computer, not to
  the way you work.
- **Loading replaces, it does not merge,** within each part the file holds. A
  setting of that part the file does not have is removed, so switching from
  one saved configuration to another leaves nothing of the first behind.
  Parts the file does not hold are kept.
- The folders of your collections are saved only in a complete file (all
  three parts ticked).
- Only files saved by QElectroTech are accepted.

Since [PR #1166](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1166) (merged 2026-09-29); saving only some parts since [PR #1410](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1410) (merged 2026-10-09). The full story — what is in the file, what loading does, sharing a setup — is on **[Saving and loading settings](settings_file)**.

### Dialogs remember their size

Resize a dialog — this Preferences window, Search and Replace, Export and the
others — and it reopens at that size and place, also after restarting
QElectroTech. A dialog last left partly off-screen (a monitor unplugged, say)
reopens fully on screen. The recovery prompt and the image crop dialog keep
their fixed size. Since [PR #1165](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1165) (merged 2026-09-29), which also
fixed the PLC input/output table's *Type* column showing as light grey boxes
under a dark system theme.

| Before | After |
|---|---|
| ![PLC input/output table under a dark system theme, Type column drawn as light grey boxes](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/preferences-plc-table-dark-before.png) | ![The same table after the fix, Type column dark like the others](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/preferences-plc-table-dark-after.png) |

---

See also: **[Project XML](project_XML)** · **[Linking elements](element_linking)** ·
**[Linking wires across pages](folio_links)** · **[DXF import & export](dxf)** ·
**[Grid size and element size](grid_and_element_size)** · **[3D mouse](3d_mouse)** ·
**[Symbols already on the sheet](placed_symbols)** · **[Drawing aids](drawing_aids)** ·
**[Mouse modifiers](mouse_modifiers)** · **[Keyboard-only control](keyboard_control)**

> Checked against build `7d5728e20` on 2026-12-05 (by hand): the page list of Configure QElectroTech, §3b, §4 and §4c as tabs of Settings > Customize..., and the *Copy terminal designation label formatting with Format Painter* row (its place on General → Appearance → Drawing on the sheet, unticked by default).
> Earlier sections: those added for #2003, #2014, #2012, #2041, #1972, #1980 and #2017 were read from the source of build `3a06a1c6d` on 2026-12-01, not run; the rest was checked against build `b49ce16c4` on 2026-11-27.

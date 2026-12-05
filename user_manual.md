# User Manual

Complete reference guide for using QElectroTech to create electrical diagrams, schematics, and automation drawings.

## Table of Contents

1. [Basics](#basics)
2. [Interface Overview](#interface-overview)
3. [Projects & Sheets](#projects--sheets)
4. [Working with Elements](#working-with-elements)
5. [Drawing Wires & Conductors](#drawing-wires--conductors)
6. [Text, Labels & Annotations](#text-labels--annotations)
7. [Schema Editing & Formatting](#schema-editing--formatting)
8. [Reports & Documentation](#reports--documentation)
9. [Export & Printing](#export--printing)
10. [Preferences & Settings](#preferences--settings)
11. [Advanced Topics](#advanced-topics)
12. [Troubleshooting](#troubleshooting)

---

## Basics

### Launching QElectroTech

**Linux/macOS/Windows:**
- Double-click the QElectroTech application
- Or launch from terminal: `qelectrotech`

**Platform-Specific:**
- **Linux:** Also available via package manager (`apt install qelectrotech`)
- **macOS:** Drag from Applications to Dock for easy access
- **Windows:** Pin to Start menu or desktop for quick launch

### Quitting the Application

- **File → Quit**
- Close the main window
- Save your projects before quitting

### Getting Help Inside QET

The **Help** menu:

| Command | Key | What it does |
|---|---|---|
| **Save a diagnostic report...** | | shows the latest log entries of this session in a window, with **Save...** to write them to a `.txt` file for a bug report. Read it before attaching it to a public report |
| **What's This?** | Shift+F1 | the pointer turns into a question mark: click a control to read its help, where it has some |
| **Online manual** | F1 | opens the online manual in your browser. It is the manual of version 0.7 (`download.qelectrotech.org/qet/manual_0.7/`), older than this wiki |
| **Connect an AI assistant...** | | the setup that lets an AI assistant use QElectroTech — see [AI assistants](ai_assistants) |
| **Youtube channel** | | opens QElectroTech's YouTube channel |
| **Download a new version (dev)** | | Windows and macOS only: opens the download page of the development builds |
| **Support the project with a donation** | | opens the project's donation page |
| **About Qt** | | the version of the Qt library this build uses |
| **About QElectroTech** | | version, authors, licence |

---

## Interface Overview

### Main Workspace

```
┌─────────────────────────────────────────────────────────┐
│ Menu Bar (File, Edit, View, Insert, Tools, Help)      │
├─────────────────────────────────────────────────────────┤
│  Toolbar (Select, Wire, Text, Shapes, etc.)           │
├─────────┬─────────────────────────────┬─────────────────┤
│ Project │                             │  Elements Panel │
│ Panel   │   DIAGRAM CANVAS            │  (Search & Browse)
│         │   (Your drawing area)       │                 │
│ (Sheets)│                             │  Properties     │
│         │                             │  (Selected item)│
├─────────┴─────────────────────────────┴─────────────────┤
│ Status Bar (Coordinates, Zoom, Current Mode)          │
└─────────────────────────────────────────────────────────┘
```

### Key Panels

**Elements Panel (Right Side)**
- Search box for finding components
- Categories for browsing
- Drag elements onto canvas
- Shows "Master" elements and connections info

**Projects panel (Left Side)**
- Lists every open project with its sheets, and the title-block templates
- Right-click a sheet to insert, copy, delete or move it; F3 to F9 move it
- Double-click a sheet for its properties
- See **[The Projects panel](projects_panel)**

**Toolbar**
- **Selection Tool** — Select and move objects
- **Wire Tool** — Draw electrical connections
- **Text Tool** — Add labels and annotations
- **Shape Tools** — Add rectangles, circles, polygons
- **Zoom Controls** — Magnify/reduce view

**Windows menu**
- Close the current project, tile or cascade project windows
- Next / previous project (Ctrl+Tab), and one entry per open project
- See **[The Projects panel](projects_panel)** §5

### Customizing Your Workspace

- **Display** menu — show or hide the side panels
- Right-click a toolbar to show or hide toolbars
- Drag a panel by its title to move it; double-click the title to float or dock it
- *Settings → Customize...* — toolbar contents, keys, gestures: see **[Customising QElectroTech](customising)**

---

## Projects & Sheets

### Creating a New Project

**File → New Project** creates a blank project immediately — there is no
wizard or settings dialog at this step. The new project starts with one
empty sheet, using whatever border, conductor and title-block defaults the
project inherited (see **[Project properties](project_XML)** to change page
size, margins and other defaults afterward).

### Understanding Sheets

A **sheet** is a single page/diagram within your project. QET does not have
a "sheet type" you choose when creating one — a sheet is a sheet, and what
it ends up showing (single-line, multiline, control logic…) is purely a
matter of what you draw on it.

Earlier versions of QElectroTech called a sheet a **folio**, and so do many
forum posts; it is the same thing. The French interface still says *folio*.

To create a new sheet, right-click in the Project panel → **Add a sheet**.
It's added immediately, using the project's stored default border,
conductor and title-block settings — again, no dialog or type choice.

### Organizing Your Project

- **Rename sheets:** Right-click the sheet → **Sheet properties**, and change its title
- **Reorder sheets:** select the sheet in the Projects panel and press F3 (up) or F4 (down), or use the **Move…** commands of its right-click menu; sheets cannot be dragged
- **Delete sheets:** Right-click → **Delete this sheet** (Del), after a confirmation
- **Sheet properties:** Right-click → **Sheet properties**, or double-click the sheet
- Everything the panel can do: **[The Projects panel](projects_panel)**
  - Title block information — see **[Title block templates](title_blocks)**
  - Author, date and other title-block fields

### Opening & Saving Projects

**Opening:**
- **File → Latest files** — Quick access to recent projects
- **File → Open** — Browse for .qet and .qetz files
- **Ctrl+O** (or Cmd+O) — Keyboard shortcut

**Saving:**
- **File → Save** — Save current project (Ctrl+S)
- **File → Save As** — Save with new name
- Every 20 minutes QET writes a **crash-recovery copy** of each project that
  changed, keeping the last three. If QET closes unexpectedly, the next start
  offers them in a *Recovery files* window — see
  **[FAQ](faq)**, "QET crashed — how do I get my work back?".
- Separately, **autosave** saves the project itself on a timer. It is off
  until you set an interval for *Automatic backup of projects* in
  **Settings → Configure QElectroTech → General**, tab **Projects**.

**File Format:**
- Projects are saved as `.qetz`, a zip holding the folios, symbols, pictures
  and an SQLite database of the engineering data
- **File → Save as** can still write a `.qet` (one XML file, readable in a text
  editor), and **File → Save a copy for an older QElectroTech** writes a `.qet`
  for older versions
- Older `.qet` files still open
- See **[Project files](project_files)**

---

## Working with Elements

### Finding Elements

**Search Method:**
1. Type in the **search box** at top of Elements panel
2. Results appear instantly as you type
3. Click element to select it for placement

**Browse by Category:**
1. Expand categories in Elements panel
2. Categories organized by electrical type (switches, relays, etc.)
3. Sub-categories for specific component families

The shipped collection's top-level categories are named after their
IEC-style numbering — `10_allpole`, `20_logic`, `30_hydraulic`,
`50_pneumatic`, `60_energy` — each holding several levels of
sub-categories. There isn't a fixed short list worth memorizing; browse the
tree or use the search box.

### Placing Elements

**Drag & Drop:**
1. Click and hold an element in Elements panel
2. Drag onto your canvas
3. Release to place
4. Element appears at cursor position

**Multiple Placements:**
- Don't release from Elements panel, just click canvas multiple times
- Convenient for adding many of the same element

**Rotating after placement:**
- Select the element and press **Space** to rotate 90° at a time

### Selecting Elements

**Single Select:**
- Click on element with Selection tool

**Multi-Select:**
- Hold **Ctrl** (or Cmd on Mac) and click elements
- Or drag a selection box around multiple elements

**Select All:**
- **Edit → Selection → Select All**, or **Ctrl+A**

### Moving & Positioning Elements

**Move:**
1. Click element to select
2. Drag to new position — it snaps to the grid
3. Hold **Ctrl** while dragging to place it off the grid (see
   **[Mouse modifiers](mouse_modifiers)**)

**Precise Positioning:**
- Use **arrow keys** to nudge selected elements by one grid step
- Hold **Ctrl** for a 1-pixel step (it was **Alt** before
  [PR #1395](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1395),
  merged 2026-10-08; Alt+arrow now aligns a selected text group)

**Snap to Grid:**
- Elements snap to the grid while you drag; there is no switch to turn that
  off, only Ctrl for one drag
- **Display → Display the grid** only shows or hides
  the dots
- Items already off the grid: **Edit → Align → Align to grid**
  puts them back (see **[Aligning items](aligning_items)**)
- Adjust grid size: **Settings → Configure QElectroTech → General**, tab
  **Grid + Keyboard**

### Duplicating Elements

**Copy & Paste:**
1. Select element(s)
2. **Ctrl+C** to copy
3. **Ctrl+V** to paste (appears offset from original)
4. Drag to final position

**Paste element information** — swap a symbol for another without retyping
its details:
1. Select the old element and press **Ctrl+C** (only one element may be on
   the clipboard)
2. Select the element or elements that should get its details
3. **Edit → Paste element information**, or the same entry in the
   right-click menu of the selection (the right-click menu only lists it
   when it can be used)

Every information field filled in on the copied element (label,
manufacturer, part number, comment, …) overwrites that field on the selected
elements; a field left empty on the copied element leaves the target's own
value alone. The label and its formula travel together, so a copied label
replaces a formula on the target. *Exclude from the bill of materials* is not
copied ([PR #1457](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1457)).
Only the information fields are copied, not text positions or the symbol's
text fields. One **Ctrl+Z** undoes it. The entry is greyed out unless the
clipboard holds exactly one element; contacts linked to a coil and sheet
reports take their information from what they are linked to, so they are
skipped. There is no default key (Ctrl+Shift+V is already *Paste at the
original position*); give it one in the shortcut settings. Since
[PR #1376](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1376)
(merged 2026-10-07).

**Quick Duplicate:**
1. Select element(s)
2. **Ctrl+D**, or **Edit → Duplicate**
3. The first time, a small dialog asks for a spacing in grid steps and a
   direction; the copy lands at that offset. Later presses reuse it without
   asking, each from the copy just made, so tapping Ctrl+D lays out an
   evenly spaced row. **Edit → Configure duplication...** changes the
   spacing or direction

### Rotating

Select the element(s) and press **Space** to rotate 90°, or right-click →
**Rotate**. **Shift+Space** rotates a group selection together rather than
each element individually; **Ctrl+Space** rotates just the labels/text, not
the graphics.

### Mirroring

Select one or more elements, right-click the selection and choose
**Horizontal mirror** (left to right) or **Vertical mirror** (top to bottom).

![A selection's right-click menu with Horizontal mirror (M) and Vertical mirror (F) below Choose texts orientation](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/mirror-context-menu.png)

The menu shows **M** and **F** as their keys, and the shortcut settings list
them (see **[Customising](customising)**). In development builds as of
15 October 2026 those keys do nothing on the sheet: the two commands are not
in the **Edit** menu, and a key only works for a command that is in a menu or
on a toolbar. Use the right-click menu, or put the two commands on a toolbar
(*Settings → Customize... → Toolbar contents*, see
**[Customising](customising)** §3), which also makes M and F work.
The fix, [PR #1486](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1486), puts them in the Edit menu; this paragraph goes once it
merges.

![The same motor circuit breaker QM1 three times: as drawn, after Horizontal mirror (the coil and label on the left, the control knob on the right), and after Vertical mirror (the control box above the contacts)](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/mirror-before-after.png)

- Each element is mirrored where it stands: its centre stays put, and the
  wires stay on their terminals.
- Only elements are mirrored. Other selected items (texts, shapes, pictures,
  wires) are left as they are.
- Left to right means left to right **on the sheet**, also for an element
  turned by 90°.
- Labels, the texts drawn in the symbol and cross-references move to the
  mirrored side but still read normally; they are not shown back to front.
- Mirroring twice the same way puts the element back exactly where it was
  ([PR #1412](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1412)).
  An element on the grid stays on the grid; one off the grid keeps its
  offset.
- **Ctrl+Z** undoes it in one step.
- Mirroring top to bottom swaps the terminals at the top and bottom, so the
  wires attached there cross the element until you redraw them (right-hand
  picture above).

A mirrored element is saved with `mirror="horizontal"`, `"vertical"` or
`"both"` on its `<element>` in the project file. An element never mirrored
saves exactly as before. A QElectroTech older than the feature opens the
project with these elements unmirrored.

Not done yet: several elements are mirrored one by one, each about its own
centre, never as a group about their shared centre; and the I/O table drawn on
a PLC symbol is not mirrored with it.

To change the symbol itself, for every use of it, mirror it in the
**[element editor](element_editor)** instead (M and F there, where they do
work).

Since [PR #1354](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1354)
(merged 2026-10-07).

### Keeping texts horizontal on turned elements

When an element is turned by 90°, the texts drawn inside it (a motor's "M",
markings such as "L1" or "13 14") and the names of its terminals can stay
horizontal and read normally: their box turns with the element, the text does
not. The option is **Project → Project properties → General →
Keep the texts of rotated elements horizontal**.

![The General page of Project properties: Conductor crossings set to No hop, and below it the unticked box Keep the texts of rotated elements horizontal](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/project-upright-texts-option.png)

- It is saved in the project, as `<symbol_texts upright="true"/>`, and only
  when it is on.
- A **new project starts with it on**. A project saved before the option
  existed opens with it off, so it looks the same as it always did.
- Ticking or unticking it redraws the open sheets at once. The DXF export
  follows it too.
- The element's own fields (label, comment, …) are not affected: each keeps
  its own *Maintain visual rotation* setting.
- Two texts stacked one above the other in a symbol end up side by side once
  it is turned, and can overlap when kept horizontal. Untick the option for
  such a project.

Since [PR #1355](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1355)
(merged 2026-10-07).

### Deleting Elements

- Select element(s)
- Press **Delete** key
- Or right-click → **Delete**
- Use **Ctrl+Z** to undo deletion

---

## Drawing Wires & Conductors

### Understanding Conductors

A **conductor** is an electrical connection between elements (the wires/lines).

**Types:**
- **Single-line** — Simplified representation
- **Multiline** — Individual conductor lines shown

### Drawing Wires

**Basic Wire Drawing** (there is no wire tool):
1. Press the mouse button on a **terminal** (connection point on element)
2. Drag to the destination terminal, keeping the button down
3. Release on it: the wire is drawn, automatically routed

**Wire Routing:**
- Automatic routing creates orthogonal (right-angle) paths
- Select a wire and drag the handles on its segments to change its path
- **Edit → Reset conductors** (Ctrl+K) puts the automatic
  route back
- Release away from a terminal and no wire is created

### Editing Wires

**Modify Wire Path:**
1. Select wire (click on it)
2. Drag the handles on its segments to adjust routing

**Delete Wire:**
- Select wire
- Press **Delete**

**Wires only connect at terminals** — two wires crossing on the canvas
don't join unless they actually meet at a terminal. A project can draw a
small hop where wires cross, so a crossing cannot be mistaken for a
connection (**Project → Project properties**, *Conductor crossings*) — see **[Conductors](conductors)** §9.

### Wire Properties

**Double-click a wire** to open its properties dialog: colour, line style,
thickness, function, section, cable, number (label) and the rest — see
**[Conductors](conductors)** §3 for every field. **F2** opens the colour
picker for one selected wire, and the **Conductor color** swatch on the
*Diagram* toolbar colours every selected wire at once.

The **Selection properties** panel can show the
same fields for the selected wire — and edit **several wires at once** —
once you tick the option in **Settings → Configure QElectroTech →
General → Appearance**. See **[Conductors](conductors)** §2.

---

## Text, Labels & Annotations

### Adding Text Labels

**Text Tool Method:**
1. Click **Text Tool** (A icon) in toolbar
2. Click on canvas where you want text
3. Type your text
4. Click elsewhere to finish

**Quick Labels on Elements/Wires:**
1. Double-click the element or wire — checked directly against source
   (`QetGraphicsItem::mouseDoubleClickEvent()` / `Conductor::mouseDoubleClickEvent()`,
   both call `editProperty()`), this opens its **Properties dialog**, not
   an inline text box
2. Find the label field in that dialog and type your text (e.g., "S1")
3. Confirm the dialog

### Labeling Wires

Common wire labels:
- **Signal names:** "L1", "L2", "N", "PE" (ground)
- **Voltage:** "24V AC", "12V DC"
- **Function:** "Enable", "Reset", "Alarm"

To add wire label:
1. Double-click the wire to open its Properties dialog (not an inline edit —
   see the note above)
2. Find and set the label field
3. Confirm the dialog

### Labeling Elements

Common element labels:
- **Reference designator:** "S1" (switch 1), "R1" (relay 1), "M1" (motor 1)
- **Component value:** "100kΩ", "10µF"
- **Description:** "Power Switch", "Start Button"

To add element label:
1. Double-click the element to open its Properties dialog (not an inline
   edit — see the note above)
2. Set the reference (e.g., "Q1") in the label field
3. Confirm the dialog

**Values already used are suggested.** In the Informations tab, each field
(manufacturer, supplier, reference…) offers the values other elements in the
same project already use, as you type: matching ignores case and works
anywhere in the text, so "ard" finds "Arduino". Pick one instead of typing it
again. *Label* gets no suggestions, since a label names one element. Since
[PR #1021](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1021) (bugtracker #217).

### Dynamic Text Fields

A dynamic text field can show a live value instead of fixed text — an
element's label, a sheet number, a manufacturer reference, and more. This
is a whole variable language of its own, with different variables valid in
different places (an element label isn't the same set as a sheet field).
See **[Variables & formulas](variables)** for the full reference — it's
worth reading before guessing at a variable name, since an unrecognized one
is silently left as literal text rather than flagged as an error.

**Resizing a symbol's text box by dragging.** Select a text of a placed
symbol (its label, an information field, a composite text) and two handles
appear at its left and right edges. Drag one to set the text's width; a
rotated text resizes along its own direction. One undo step per drag, and
undo brings back automatic width if that is what it had. The width field in
the selection properties panel follows the drag. Free texts and texts inside
the element editor have no width yet, so no handles. Since
[PR #591](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/591) (discussion
[#577](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions/577)).

![Two views of coil KM1, enlarged: on the left its label KM1 selected, with a green handle at each end of the text; on the right after dragging the right-hand handle outwards, the handle sits further right because the text box is wider](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/text-width-handles.png)

### Text Formatting

**Font & Style:**
1. Select text element
2. Right-click → **Properties**
3. **Configure:**
   - Font family (Arial, Times, etc.)
   - Size (points)
   - Color
   - Orientation (horizontal, vertical, 45°, etc.)

---

## Schema Editing & Formatting

### Selection & Organization

**Select All Objects:**
- **Edit → Selection → Select All** (Ctrl+A)

**Select by Type:**
- **Edit → Selection** also holds *Select none*, *Invert selection*, *Select all conductors* and
  *Select all text fields*

**Multi-Select Tips:**
- Hold **Ctrl** and click to add to or remove from the selection
- Drag box to select all within box

**Groups:** **Edit → Group → Group** ties selected items together so
they select and move as one — see **[Grouping items](grouping_items)**.

### Alignment

**Align Objects:**
1. Select two or more objects
2. **Edit → Align**, or the same submenu in the
   right-click menu
3. Choose: left, centre, right, top, middle, bottom — or **Align to grid** to put items back on the grid

There is no *Distribute* command yet. See **[Aligning items](aligning_items)**.

### Grid & Snap Features

**Grid Settings:**
- Items snap to the grid while dragged; hold **Ctrl** for one free drag
- **Display → Display the grid** shows or hides the dots
- **Display → Text grid** sets a finer snap for dragged texts
- Default grid size is set on the **General** preferences page — see
  **[Preferences reference](preferences)** and
  **[Grid size and element size](grid_and_element_size)**

### Undo & Redo

**Undo:**
- **Ctrl+Z** (or Cmd+Z on Mac)
- **Edit → Undo** from menu
- Undo multiple steps repeatedly

**Redo:**
- **Ctrl+Y** (or Cmd+Shift+Z on Mac)
- **Edit → Redo** from menu
- Redo multiple steps repeatedly

### Zoom & Pan

**Zoom Methods:**
- **Scroll wheel:** Up to zoom in, down to zoom out, around the mouse pointer
- **Ctrl++ / Ctrl+−** (your platform's standard zoom keys): Magnify or reduce
  — the bare + and − keys do nothing
- **Display → Zoom content** (Ctrl+8): fit everything drawn
- **Display → Fit in view** (Ctrl+9): fit the sheet border
- **Display → Reset zoom** (Ctrl+0): back to 100 %

**Pan (Move View):**
- **Middle mouse button:** Click and drag to pan
- **Ctrl+Scroll:** Scroll up and down without zooming
- **Move** (hand icon): the left button pans too, nothing can be
  edited

Arrow keys move the *selection*, not the view. Trackpad settings and the
full list: **[Moving around a zoomed-in sheet](navigating_folios#4-moving-around-a-zoomed-in-sheet)**.

---

## Reports & Documentation

### Generating Reports

There is no separate "Reports" menu — a nomenclature (bill of materials) or
wiring list is produced through **File → Export**, or headlessly via the
command line (`--export-bom`, `--export-wiring`, `--export-nets`,
`--export-links`). See **[Automating QElectroTech](api_reference)** for the
full list and **[The project database](project_database)** for what each
one actually queries.

---

## Export & Printing

### Printing Diagrams

**File → Print** (Ctrl+P) first opens your OS's native print dialog to pick
a printer (paper size, duplex, colour vs. grayscale — whatever your driver
offers; these are not QET settings). Confirming there opens a **print
window with a live preview** — the same window used for File → Export to
PDF, which skips the OS dialog and goes straight here. That window lets you
choose which sheets to include, whether to keep conductor colours, and set
up the page via a separate **Page setup** button (disabled on Windows when
exporting to PDF). There is no separate "Print Preview" menu item and no
manual scale setting — a sheet is fit to the page automatically.

**Wire (conductor) labels are ordinary diagram content, not a separate
print feature.** They print or export as part of the sheet like any other
item — there's no toggle to include or exclude them specifically (unlike
terminal markers, which do have one — see
**[Preferences reference](preferences)** §3).

**QET has no built-in physical wire-marker/ferrule label printer.** For
that, export the wiring list as CSV (*Project* menu, or `--export-wiring`)
and feed it into a label printer's own software — see
**[Automating QElectroTech](api_reference)**, which covers the real-world
workflow (Brady, WAGO, Phoenix Contact) and a known limitation with
duplicate rows on large jobs.

### Exporting Diagrams

**Export Formats:**
- **PDF** — Professional documents, best for sharing
- **PNG** — Raster image, good for web
- **SVG** — Vector format, editable in other software
- **[DXF](dxf)** — CAD format for collaboration (outlines and text only, see limitations)

**Export Process:**
1. Select sheet(s) to export
2. **File → Export**
3. Choose format and location
4. Configure export options
5. Click **Export**

---

## Preferences & Settings

*Settings → Configure QElectroTech* opens **five** pages: **General**, **New project**,
**Export**, **Print** and **Shortcuts**. There is no separate "Display" or
"Grid" category — both live inside General. See **[Preferences reference](preferences)** for what each
page actually controls.

---

## Advanced Topics

### Creating Custom Elements

**[Using the element editor](element_editor)** covers drawing an element in
QET's built-in editor — tools, terminal placement, and the save-time checks.
**[Linking elements](element_linking)** covers making it a master, slave or
terminal. **[Elements XML](elements_XML)** documents the resulting file
format directly, for anyone generating `.elmt` files without the editor.

### Element Collections & Libraries

**[Managing collections](collection_browser)** covers organizing folders,
moving and deleting elements, and which of the three collections
(common/custom/company) you can actually write to.

### Multi-User Workflows

QET has no built-in multi-user or shared-editing feature — a `.qet` file is
edited by one instance at a time, the same way any other document is (see
**[The project database](project_database)** for why: even the in-memory
query cache is per-process, not shared). Two practical options if several
people need to work on the same project:

- **Split by sheet.** Since a project is sheets inside one file, agreeing
  who owns which sheet avoids collisions entirely.
- **Version control (Git or similar) on the `.qet` file.** This works for
  taking turns, but a genuine **merge conflict is a conflict in raw XML**,
  not a structured diagram merge — resolving one means editing the XML by
  hand or picking one side wholesale. Plan for "one person at a time," not
  simultaneous editing. Save the project as `.qet` for this (**File → Save
  as**, type *.qet*): a `.qetz` is a zip and cannot be diffed or merged.

### Scripting & Automation

QET has **no embedded scripting language**. Automation is done from the outside:

- the **headless command line** — `--export-pdf`, `--export-bom`,
  `--export-wiring` and more, with real exit codes for use in scripts
- **direct XML editing** — `.qet` and `.elmt` are plain XML

See **[Automating QElectroTech](api_reference)** and the
**[CLI Reference](cli_reference)**.

---

## Troubleshooting

### Common Issues

**"Element won't connect to wire"**
- Click directly on terminal (small dot)
- Not all points on element are connectable
- Check element properties for terminal definitions

**"Wires crossing without connecting"**
- Wires only connect at terminals
- Crossing lines don't automatically join
- Use explicit connection at terminal points

**"Diagram is slow/laggy"**
- Large projects with many elements slow responsiveness
- Reduce zoom level to improve performance
- Disable grid display if not needed
- Close unnecessary panels

**"File won't open"**
- Corrupted file or compatibility issue
- Try opening in text editor to check XML validity
- Restore from backup if available

---

## Keyboard Shortcuts

| Action | Windows/Linux | macOS |
|--------|---|---|
| New | Ctrl+N | Cmd+N |
| Open | Ctrl+O | Cmd+O |
| Save | Ctrl+S | Cmd+S |
| Print | Ctrl+P | Cmd+P |
| Undo | Ctrl+Z | Cmd+Z |
| Redo | Ctrl+Y | Cmd+Shift+Z |
| Select All | Ctrl+A | Cmd+A |
| Copy | Ctrl+C | Cmd+C |
| Paste | Ctrl+V | Cmd+V |
| Delete | Delete | Delete |
| Rotate selection | Space | Space |
| Rotate group as one | Shift+Space | Shift+Space |
| Zoom In | Ctrl++ | Cmd++ |
| Zoom Out | Ctrl+- | Cmd+- |
| Zoom on content (fit everything drawn) | Ctrl+8 | Cmd+8 |
| Fit to Page | Ctrl+9 | Cmd+9 |
| No zoom (100 %) | Ctrl+0 | Cmd+0 |

---

## More Resources

- **[Quick Start Guide](quick_start_guide)** — Getting started
- **[Tips & Tricks](tips_and_tricks)** — Advanced workflows
- **[FAQ](faq)** — Common questions
- **[Official Manual](https://qelectrotech.github.io/qelectrotech-doc/)** — Full documentation
- **[Forum](https://forum.qelectrotech.org/)** — Community help

---

## Getting Help

- **[FAQ](faq)** — Quick answers
- **[Forum](https://forum.qelectrotech.org/)** — Ask the community (very active!)
- **[Issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Report bugs
- **[Creating Elements](elements_XML)** — Build custom components

> Checked against build `7d5728e20` on 2026-12-05 (by hand): Settings > Customize... holds the Toolbars,
> Toolbar contents, Shortcut bar, Shortcuts and Mouse gestures tabs, and Settings > Configure QElectroTech
> only General, New project, Export and Printing. Only the menu routes were rechecked in this build.
> Also checked by hand on that build on 2026-12-05: the Help and Windows menus, the Projects panel's sheet menu and F3–F9 (Getting Help Inside QET, Key Panels, Organizing Your Project).

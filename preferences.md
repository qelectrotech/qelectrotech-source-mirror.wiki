# Preferences reference

*Settings → Configure QElectroTech*, in the **Settings** menu of every
window, opens these pages, listed down the left:

| Page | What it sets | § |
|---|---|---|
| **General** | eight tabs: appearance, mouse and input, projects, collections, languages, texts, grid and keyboard, the symbol editor | 1 |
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

The largest page, in eight tabs: **Appearance**, **Mouse and input**,
**Projects**, **Collections**, **Languages**, **texts**, **Grid + Keyboard** and
**Editor**. Every control of every tab is listed below with its default (as
a new installation shows it) and what it does. Where a feature has a page of
its own, the last column links to it.

Settings marked *next launch* in their label take effect only after
QElectroTech is restarted.

### Appearance

**Theme**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Use system colors* | on | the windows take the system's colours. Unticked, the colour button beside it sets one background colour for the application | |

**Main window**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Use tabs* / *Use Windows* | tabs | open projects as tabs, or as windows inside the main window that can be tiled and cascaded (next launch). **Display → Display projects** switches at once | [Projects panel and windows](projects_panel) §5 |
| *High pixel density (hdpi) displays scaling method* | off, *No rounding* | how a fractional screen scale (125 %, 150 %…) is rounded: *Rounding up for 0.5 and more*, *Always top rounding*, *Always rounded down*, *Rounding up for 0.75 and more* or *No rounding*. Ticking it first warns that any choice other than *No rounding* can draw a project wrongly, depending on the screen and on other computers' settings (next launch) | |
| *Bars beside the drawing to fold the side panels away* | off | a bar at each side of the drawing folds that side's panels away and back, like LibreOffice's sidebar. The **Display** menu does the same with or without the bars | |
| *Narrow docks: wrap texts and scroll* | off | the side panels can be made as narrow as you like: their texts wrap and what cannot wrap scrolls sideways. Off, a panel keeps the width its texts and fields need (next launch) | |
| *Show commands near the selection* | **on** | a small command bar beside what you just clicked ([PR #1055](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1055)) | [Drawing faster](drawing_faster) |

**Drawing on the sheet**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Corner radius of the selection frame (0: square)* | 10 | 0 to 10. Rounds the frame drawn round a selected or highlighted symbol. 0 draws it square, showing the symbol's frame as it is | [Drawing aids](drawing_aids) §12 |
| *Upright symbol texts read from bottom to top* | off | a symbol's text that would read from top to bottom once its symbol is turned is drawn the other way round, in the same place, so that upright texts all read from bottom to top like the wires' texts. Off, texts turn with their symbol | [Symbol texts](symbol_texts) |
| *Draw a connected terminal in the color of its conductor* | off | off, every terminal is drawn in red. Terminals are never printed or exported either way | |
| *Copy terminal designation label formatting with Format Painter* | off | Copy text format and Apply text format also carry the style of each terminal's name between symbols; each terminal keeps its own name ([PR #2057](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2057)) | [Drawing aids](drawing_aids) §9 |
| *Outline white and very pale wires in black* | off | draws a thin black line under wires lighter than 85 %, on screen, in print and in exports | [Conductors](conductors) §7 |
| *Draw the cores of a cable in their core color* | off | a wire that is a core of a cable is drawn in the colour its cable gives that core (`BK`, `GNYE`, or `sw`, `gnge` of DIN 47100); a core of two colours is striped. Nothing is saved in the project: unticked, every wire is drawn in its own colour again | [Conductors](conductors#drawing-the-cores-of-a-cable-in-their-core-color) |
| *Draw the wires of a terminal strip above it, like its cables below it* | off | in a terminal strip plan, one stub per terminal that has a wire of its own, going up from the strip, with what the wire is made of at its foot and where it lands at its top (`12K1:A1`). Cores of a cable are left out: the cable is drawn below the strip | [Terminal strips](terminal_strips) |
| *Show the destination terminal of each cable core in terminal strip plans* | off | the cable's destination box in a terminal strip plan shows the device and terminal each connected core goes to | [Terminal strips](terminal_strips) |
| *Warn about items outside the sheet* | **on** | printing and exporting ask first when symbols, texts, shapes, pictures or tables lie outside the sheet, since they are cut off or left out; saving says so in the status bar | [Printing and exporting](printing_and_export) |
| *Colour of new structure boxes* | black | the colour a new structure box and its name are drawn in, so it is told apart from wires and shapes. Each box can take another colour in its properties | [Designations and structure boxes](designations_and_structure_boxes) |
| *Ask for the place of a structure box when it is drawn* | off | as soon as a structure box is drawn, its plant, location and prefix are asked for; cancelled, the box stays empty. Off, they are entered afterwards in its properties | [Designations and structure boxes](designations_and_structure_boxes) |

### Mouse and input

**Zoom and navigation**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Zoom step:* | *Factor 1.15 (as before)* | how far the mouse wheel, Ctrl++ / Ctrl+- and the zoom buttons zoom at a time, as a percentage of the zoom shown, in whole fives: with 10 %, 100 % goes to 110 %, 120 %, 130 %, and 400 % to 440 %. Alt with the wheel zooms four steps at a time. The lowest value keeps the old factor of 1.15 | [Navigating folios](navigating_folios) §4 |
| *Zoom when following a cross reference:* | 125 % | a jump along a cross reference or a folio report shows its target in the middle of the view at this zoom at least; a view already closer stays. 0 (shown as *Whole folio*) fits the whole folio as before. Up to 400 % | [Drawing aids](drawing_aids) §13 |
| *Allow unzoom beyond the sheet* | off | zooming out can go past the edge of the sheet | |
| *Use gestures touchpad* | off | for a touchpad: the wheel (two fingers) scrolls the view instead of zooming, Ctrl with it zooms, and a pinch zooms. The symbol editor follows the same setting | [Navigating folios](navigating_folios) §4 |
| *Right-button mouse gestures* | **on** | right-drag runs a command from a ring ([PR #1057](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1057)) | [Drawing faster](drawing_faster) |

**Selection**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Selection rectangle selects:* | *Everything it overlaps (as before)* | or *What lies wholly within it*, or *By direction: wholly within to the right, overlapped to the left* | [Mouse modifiers](mouse_modifiers) §5 |
| *Show the properties of a selected conductor in the Selection properties panel* | off | selecting a wire shows its properties in that panel. The wires-per-terminal options sit in the **Projects** tab | |
| *Frame selected symbols clearly, in the highlight colour* | off | selected symbols are framed solid, wider, in the palette's highlight colour on a light fill. The thin grey dashes stay for hovering | [Drawing aids](drawing_aids) §12 |

**Drawing and moving**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Four-way arrow and handle catching with the crosshair* | off | a four-way arrow over what a drag moves; with the crosshair, the pointer jumps from grid point to grid point and a handle within 12 pixels catches it and the click. Off, the system pointer, and a handle is grabbed only right under the mouse | [Drawing aids](drawing_aids) |
| *Pointer on the grid only while placing* | off | the pointer and the crosshair follow the mouse freely, and keep to the grid only while a tool places something or a press drags an item | [Drawing aids](drawing_aids) §4 |
| *Drag symbol texts without holding Shift* | off | a plain drag moves a symbol's text; Shift+drag moves the symbol | [Symbol texts](symbol_texts) §9 |
| *Help lines from the terminals of a dragged symbol* | **on** | while a symbol is placed or dragged, a shaded line runs from each of its terminals to the terminal in line with it | [Drawing aids](drawing_aids) |
| *A new corner or T-junction replaces the one under it* | off | a corner or T-junction placed exactly on another takes its place, its wires going to the new one | [Wiring tools](wiring_tools) §2 |
| *With "auto conductor", a drag places a connection symbol on every wire it crosses* | off | dragging a corner, T-junction or folio report places one on every wire the drag crosses, in a project with *auto conductor* but without automatic connections | [Wiring tools](wiring_tools) §2 |
| *Dragging with Ctrl held copies the selection* | off | a Ctrl drag leaves a copy that follows the mouse and is put down at the release | [Mouse modifiers](mouse_modifiers) §2 |
| *Duplicate: the copy follows the mouse until a click* | off | Ctrl+D hangs the copy on the mouse like a paste, instead of stamping it at the configured spacing | [Keyboard-only control](keyboard_control) |
| *Keep 2D cabinet footprints in sync with their schematic devices* | off | links the footprints of the cabinet layout to their schematic devices by uuid: labels, article and size follow | [Cabinet layout](cabinet_layout) §4b |
| *After placing a device's head, ask how to place the parts of its device type* | off | after the head is placed: one by one, each following the mouse; all side by side to the right of the head; or not now, which leaves them free in the Device Navigator. Off, placing the head places nothing more | [Device types](device_types) |

### Projects

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Do not store the labels of items in the copy paste* | **on** | a pasted symbol loses its label, its label formula, its comment and its location, so that it is not a second copy of the same device. A folio report in a project with chained reports keeps them. Off, the copy keeps them | |
| *Cut and paste keeps the label and the links of an element* | off | the first paste of something that was cut moves it: a coil, contact or folio report keeps its label and its links, in the same project. A second paste makes a copy | [Linking elements](element_linking) §6b |
| *Use sheet numbers instead of their position in the project* | **on** | the Projects panel, the results of Search and replace and the plain cross references (`folio-cell`) give each sheet its number, the one shown in its title block, instead of its place in the project (1, 2, 3…) | [Projects panel and windows](projects_panel) §2 |
| *Automatically add standard layers to new projects*, *Define standard layers...* | **on** | a project made with File > New starts with the standard layers; the button defines that set | [Layers](layers) §6 |
| *Number the title block columns from 0 (1 otherwise)* | off | the columns along the top of every sheet are numbered from 0 | [Navigating folios](navigating_folios) §1 |
| *Automatic backup of projects* | *Disabled* | a backup of each open project every so many minutes (the box counts in minutes), offered after a crash (next launch) | [Saving safely](saving_safely) §4 |
| *Allow running JavaScript scripts (Project > Run a script, and --run)* | off | lets scripts and script buttons run. A script runs with your rights; only run scripts you trust. Greyed out while the environment variable `QET_ENABLE_SCRIPTING` is set, which wins | [JavaScript Scripting](scripting) |
| *Allow an AI assistant to act on the open project (live mode)* | off | lets a connected assistant work in the open window. Takes effect at the next start; unticking it cuts the connection at once | [Live mode](assistant_live_mode) |
| *Automatically number pasted or duplicated elements that follow a numbering* | **on** | a pasted symbol takes the next number of its numbering instead of the copied symbol's name, and the numbering moves on | [Auto-numbering](autonumbering) §4 |
| *Enable chained folio reports for report elements* | off | folio reports on different sheets with a matching name are chained together. Ticked, a new project starts with chained reports on | [Wiring tools](wiring_tools) §3 |
| *Chain folio report elements by* | *Their label* | or *The function of their conductor*. Greyed out while chained reports are off | [Wiring tools](wiring_tools) §3 |
| *Tell others who has a project open (lock file beside the project)* | **on** | a small hidden file beside the project says who has it open; someone else opening it is told, and can open it read-only. Turn it off if a shared drive does not cope with it | [Saving safely](saving_safely) §3 |
| *Previous versions kept when saving a project* | 5 | before each save the file as it was is copied to a `-backups` folder beside it; only this many are kept. *None* turns it off | [Saving safely](saving_safely) §1 |
| *Reopen the projects of the last session at start* | off | each project also comes back on the folio it showed when you left | [Saving safely](saving_safely) §5 |
| *Offer to restore automatic backups at start* | **on** | unticked, the automatic backups are kept but not offered; the status bar says how many there are | [Saving safely](saving_safely) §4 |
| *After a crash, offer projects as they were after their last edit (experimental)* | off | the working copy kept after every edit is offered at the next start | [Saving safely](saving_safely) §4 |
| *Offer saving a project as one database file, .qetdb (experimental)* | off | *Save As* offers `.qetdb` | [The one-file project](qetdb_project_file) §1 |
| *File type Save As starts on for a new project* | *Zipped project (.qetz)* | the file type selected in *Save As* when a project that has no file yet is saved: *One database file (.qetdb)*, *Zipped project (.qetz)* or *Project (.qet)*. You can still pick another in the dialog. *One database file (.qetdb)* is greyed out while the box above is unticked; the choice is kept, and *Save As* starts on `.qetz` until the box is ticked again. A project opened from a file always starts on `.qetz` | [Project files](project_files) §1 |

**Folios and macros**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *A new folio takes the group and sub-group of the folio before it* | off | only a group or sub-group typed on that folio is taken. Off, a new folio has none and sits under its plant and location | [Projects panel and windows](projects_panel) §2 |
| *List folios by group and sub-group in the Projects panel* | off | the panel nests the folios under their group and sub-group; one with no group of its own is listed under its plant and location. A level is shown only where it splits the folios, so a project without groups stays a flat list | [Projects panel and windows](projects_panel) §2 |
| *Ask for the device labels when placing a macro* | off | placing a macro opens a **Place the macro** dialog that proposes the next free labels, which **Accept All** takes. Off, a macro keeps its saved labels | [Templates](templates) §8 |
| *Ask the label and the part of a symbol when it is placed* | off | one small dialog per symbol placed: its label (the next free one is proposed) and its part number, which brings the device type | [Device types](device_types) |
| *Check the project while drawing* | off | a moment after an edit, a button in the status bar tells what mistake it brought in, such as a label used twice. All folios are then read when a project is opened | [Checks](project_languages_and_checks) §9 |
| *Count the cell of a position from the drawn headers when the row or column header is hidden* | off | cross references and **Navigate to an element** give the column and row drawn around the point. Off, cells are counted from the inside of the border as before: with a header hidden, the last part of each column or row then counts as the next one | [Navigating folios](navigating_folios) §1 |

**Terminal strips and conductors**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *When a symbol put on a numbered wire splits it* | *Both sides keep the number* | what happens to the wire number when a symbol that parts the potential, such as a fuse or a contact, is put on a numbered wire with **Automatic disconnection of conductor(s)** on and an automatic wire numbering active. The choices are *Both sides keep the number*, *Ask each time*, *The top or left side keeps it*, *The bottom or right side keeps it* and *Both sides get new numbers*. A terminal block never changes the number; a side whose number is frozen keeps it | [Conductors](conductors#wire-numbers-when-a-symbol-splits-a-numbered-wire) |
| *Sort the terminal strips by label instead of the plan order* | off | used when the automatic assignment makes a terminal strip and by *Automatic position* in the terminal manager. Off, the order the plan is drawn in, folio by folio then left to right, which keeps N and PE where they are drawn. On, by label: `X1:2` before `X1:10`. A strip already made keeps its order until it is sorted again | [Terminal strips](terminal_strips) |
| *Apply the projects' conductors-per-terminal rules*, *Maximum conductors per terminal:*, *Only one conductor per sheet reference* | on, *No limit*, off | the rules every project follows unless it sets its own ([PR #1272](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1272)) | [Wires per terminal](wires_per_terminal) §1 |

### Collections

**Access the collections**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Common collection directory*, *Company collection directory*, *Company title-block directory*, *User collection directory*, *User title blocks directory*, *User Macro Directory* | *By default* | each list chooses between the standard folder and one you pick, so every collection can live somewhere else, for example on a shared drive. Reload the collections to apply a change | [Collection browser](collection_browser) |
| *Configure prefixes...* (beside the company and user collections) | | the prefix each folder of the collection adds in front of the label of the symbols taken from it | [Designations and structure boxes](designations_and_structure_boxes) |
| *Materials list file* | not set: `qet_material_list.csv` in your Documents folder | the materials list used to fill in a symbol's parts. **Create...** writes the file with its header line; **Manage...** opens the list to view, edit, import and export its parts (the same window as **Project → Manage material list...**) | [Symbols and parts](symbols_and_parts#7-the-materials-list-window) |
| *Cable type list file* | not set: `qet_cable_types.csv` in your Documents folder | the cable types used to define a cable (number of cores, colours, cross-section). **Create...** writes the file with its header line | [Conductors](conductors) |

> **This is the setting behind a real bug.** Relocating the common
> collection to a folder path with no trailing slash used to silently break
> IEC 81346 prefix lookups for every element (bugtracker #671), fixed
> upstream. If prefixes ever stop working after you use this dialog, that
> history is why.

**Elements management**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Highlight freshly integrated elements in the panel* | on | in this version nothing reads this setting: ticking or unticking it changes nothing | |
| *Double-clicking in the collection opens the element editor instead of inserting it* | off | double-click in Collections opens the editor instead of placing the symbol; editing stays in the context menu either way ([PR #1042](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1042)) | [Drawing faster](drawing_faster) |
| *Show search results as a sorted list* | **on** | a Collections search shows one list, best match first. Unticked, the filtered tree of older versions. The Insert picker and the shortcut bar stay ranked either way ([PR #1083](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1083)) | [Collection browser](collection_browser) |
| *Find and edit a placed element in the collection it was taken from* | off | *Find in the panel* and *Edit the element* go to the collection file, not the project's copy; saving it there updates the open projects that use it | [Symbols already on the sheet](placed_symbols) §5 |
| *Updating the elements moves a symbol whose insertion point moved* | off | *Update elements from the collections* moves each placed copy back so its wires stay where they are | [Symbols already on the sheet](placed_symbols) §4 |
| *Element may include information about its authors, license…* (text box) | empty | the text a new symbol's information field starts with in the symbol editor | [Using the element editor](element_editor) |

### Languages

The interface language. Applied at the next launch. See
[Languages](languages).

### texts

| Group | Settings | Default | Effect |
|---|---|---|---|
| **Elements texts** | *Font:*, *Rotation :*, *Length :* | Liberation Sans 9, 0°, -1 | the font, angle and width of a text field added to a symbol in the symbol editor. A length of -1 sets no width, so the text does not wrap |
| **Independent texts** | *Font:*, *Rotation :* | Liberation Sans 9, 0° | a free text added to a sheet |
| **Other texts** | *Font:* | Liberation Sans 9 | the other texts of the sheet |
| **Cable texts** | *Designation:*, *Type:*, *Plant (=):*, *Location (+):*, *Length:*, *Core colors (all of them):*, *Text alignment:* | Liberation Sans 8.1, *Right aligned* | the texts written along a cable's line, each in a font of its own; the arrow beside each sets it back to the font all five share. A cable that has its own font keeps it. See [Conductors](conductors) |

### Grid + Keyboard

**Grid and guides**

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Show the default grid* | **on** | a new view shows the grid (next launch) | |
| *Hide the grid when its dots are closer on screen than* | 7.5 px | zoomed out further, the dots of any grid step are left out; the zoom shown in the status bar tells where. In pixels as the system scales them, so the same value suits a HiDPI screen | [Drawing aids](drawing_aids) |
| *Show default guides* | off | a new view shows the guides (next launch) | |

**Grid: 1 - 30** (*DiagramEditor xGrid*, *DiagramEditor yGrid*: 10 and 10) sets the
grid spacing, across and down. *Grid for texts moved with the mouse* (1:1): 1:1,
1:2, 1:5, 1:10 of the sheet grid, or *Disabled*; see
**[Mouse modifiers](mouse_modifiers)** §2.

**Keyboard movement: 1 - 30** (10 and 10): how far the arrow keys move a selection.

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Move by the grid step instead (Display > Grid step)* | off | the arrow keys move by the sheet's grid step, for example 5 on the fine grid, instead of the fixed step. While it is ticked the two fixed-step boxes are disabled | [Keyboard-only control](keyboard_control) |

**Keyboard movement with the Ctrl key: 1 - 9** (1 and 1): the fine step with
**Ctrl** held (Alt before [PR #1395](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1395)).

**View grid**: *Point-size in diagram-editor: 1 - 5* and *Point-size in
element-editor: 1 - 5*, each a *min:* and a *max:* (1 and 1). The grid dots are
drawn *min* pixels wide when zoomed out and grow towards *max* as you zoom in.

### Editor

| Setting | Default | Effect | Page |
|---|---|---|---|
| *Max. parts in Element Editor List* | 200 | the symbol editor's list of parts stays empty for a symbol with more parts than this; raising it can make a complex symbol slow to edit | [Using the element editor](element_editor) |
| *Symbol editor: draw like the folio, frame on the grid around the insertion point* | off | the symbol editor looks like a sheet, and the frame lies on the grid around the insertion point | [Using the element editor](element_editor) §10 |
| *Symbol editor: show sizes in millimetres* | off | the position and size fields of the symbol editor show and take millimetres instead of pixels: 2 px per mm, or the scale of the symbol's project when that is drawn to scale. Symbols are still saved in pixels | [Using the element editor](element_editor) §12c |
| *Check terminal names when saving* | **on** | saving a symbol refuses two terminals with the same name and reports terminals without a name (IEC 61666) | [Using the element editor](element_editor) |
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

> Checked against build `b5a15bfcc` on 2026-12-25 (upstream master; by hand: what the three settings on cut and paste, the check while drawing and sizes in millimetres do; their rows read from source).
> Earlier: checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: by hand: the **Projects** tab with *File type Save As starts on for a new project* and its three choices, and *Draw the cores of a cable in their core color* on the **Appearance** tab. Read from source, not run: the *When a symbol put on a numbered wire splits it* choices, the **Manage...** button (the code behind it is the one the Project menu entry runs), and the defaults. *Keep the number of columns and rows* (#2163) is in the sheet's border properties, which this page does not describe.
> Checked against build `7d5728e20` on 2026-12-05 (by hand): the page list of Configure QElectroTech, §3b, §4 and §4c as tabs of Settings > Customize..., and the *Copy terminal designation label formatting with Format Painter* row (its place on General → Appearance → Drawing on the sheet, unticked by default); and on 2026-12-05 all of §1: every tab of *General* opened with empty settings, each control and its default read off the dialog, the effects from the tooltips and the source.
> Earlier sections: those added for #2003, #2014, #2012, #2041, #1972, #1980 and #2017 were read from the source of build `3a06a1c6d` on 2026-12-01, not run; the rest was checked against build `b49ce16c4` on 2026-11-27.

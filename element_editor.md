# Using the element editor

**[Linking elements](element_linking)** documents the `.elmt` file that
results from element authoring — master/slave/terminal, contact groups,
information flags. This page documents the other half: actually drawing an
element in QET's built-in editor.

Source: `sources/editor/` (~22,900 lines) — `qetelementeditor.cpp` (the
window), `elementscene.cpp` (the canvas), `graphicspart/` (one class per
drawable primitive), `esevent/` (the interactive placement tools), `ui/` (the
property panels).

---

## 1. Starting an element

*New element* opens a three-step wizard:

1. **Parent category** — where in the collection tree the element will live.
2. **File name** — the `*.elmt` extension is added automatically if you leave
   it off.
3. **Name(s)** — the element's display name, one per language; only your
   current UI language is required, the rest can be filled in later.

The editor opens on an empty canvas. There is no separate "set the element's
size" step — see §3.

You can also open an **existing** element to edit it, or start from
**[a DXF file](dxf)** imported as line art into a new element via *File →
Import a dxf* — a way to trace CAD geometry rather than draw from
scratch.

---

## 2. The drawing tools

One toolbar button per primitive type:

| Tool | Draws |
|---|---|
| Line | a straight segment |
| Rectangle | click-drag a corner-to-corner rectangle |
| Ellipse | click-drag a bounding box |
| Polygon | click each vertex; **double-click to finish**, **right-click to undo the last point** |
| Arc | a circular arc |
| Text | a fixed label, not editable once placed on a diagram |
| Dynamic text field | a text item that **can** be edited per-instance on a diagram — this is what element information and formula variables attach to, see **[Variables & formulas](variables)** |
| Terminal | a connection point |
| Terminal on a circle, connector pin | a terminal together with its drawing, see [below](#terminals-with-their-drawing) |
| Picture | a PNG, JPEG or SVG file kept inside the element, section 12 (**Add a picture**) |

### Placing terminals

A terminal needs an orientation — which side of the body it points out of,
and therefore which direction a wire may approach it from. While placing one,
**press Space to rotate it** through the four cardinal directions before
clicking to commit.

After you place a terminal, the tool immediately starts another one **at the
same orientation** — convenient for a row of same-facing pins. Right-click
ends the tool.

Terminal *type* and *function* (generic, fuse, diode, ground…) are set
afterward in the terminal's own properties, not while placing it — see
**[Linking elements](element_linking)** §4.

Give every terminal a **name** in its properties too, and never the same name
twice in one symbol — see §5, *Terminal names*.

On a *Terminal block* element, each terminal also has a **Potential** field,
below *Type*. It only matters when the element's **Function separation** box
is ticked (**Edit → Edit element properties**, group *Terminal block
element*): terminals with the same value then stay connected to each other and
the rest are kept apart. See **[Conductors](conductors)**, *Potentials through
a terminal block*.

#### Terminals with their drawing

Two buttons under **Add a terminal** place a terminal and its usual drawing in
one click, which is also one undo step:

| Tool | Draws |
|---|---|
| **Add a terminal on a circle** | a circle of 8 px with the terminal on its edge |
| **Add a connector pin** | a filled contact under an arc of 12 px, with the terminal on top of the arc |

Both add a short line where the wire leaves. The drawing turns with the terminal
when you press **Space**, before you click. Afterwards the parts are ordinary
parts that you can move and change one by one.

![The symbol editor with a terminal on a circle at the left and a connector pin at the right, and the two buttons in the toolbar](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/element-editor-terminal-tools.png)

Added by commit [`4779ffec0`](https://github.com/qelectrotech/qelectrotech-source-mirror/commit/4779ffec0).

#### Terminals for pipes and signals (P&ID)

**Medium** in a terminal's properties says what it connects:

| Medium | For | Colour of its line |
|---|---|---|
| **Electrical** | everything until now; the default | red |
| **Pipe (nozzle)** | the nozzle of a vessel, a pump or a valve | teal |
| **Signal** | an instrument | magenta |

*Type* and *Potential* are hidden for the last two: they are electrical.

![The properties of a terminal with Medium set to Pipe (nozzle) and no rows for Type and Potential; beside it a symbol with a teal terminal at the top and a magenta one at the bottom](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/element-terminal-medium.png)

**On the folio** a new conductor takes the medium of the terminal it starts from.
A pipe or a signal line carries no potential and gets no automatic wire number.

* Automatic wiring never joins two media. By hand you can, and QElectroTech tells
  you. To forbid it, tick **Refuse to join terminals of different media** in the
  wiring rules, in *Configure QElectroTech → General → Projects* or for one project in
  *Project properties → General*. It is off by default.
* It is saved as `medium="pipe"` or `medium="signal"`, on the terminal and on the
  conductor, and only when it is not electrical.
* Not there yet: a pipe starts with the wire defaults for its look, *Wire numbers
  by a pattern* still counts it, and its junctions have no dot.

Added in [#2239](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2239) and [#2245](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2245), the first steps of discussion
[#1475](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions/1475).

---

## 3. Width, height and hotspot are computed, not typed

There is no dialog where you enter the element's width, height or hotspot.
**They are derived automatically from whatever you've drawn, recalculated on
every save:**

- The bounding rectangle of every primitive on the canvas is measured.
- Width and height are rounded **up** to the next multiple of 10 — with a
  quirk: if the remainder is more than 6, it rounds up an *extra* ten. A
  drawing 42 px wide becomes 50 (this is the exact case
  **[Elements XML](elements_definition_attribute)** uses as its rounding
  example — now you know where the number comes from).
- The hotspot is placed at the centre of that rounded bounding box.

### The gotcha: drawing away from the scene origin moves your parts

If your drawing doesn't straddle the scene's origin point `(0,0)`, QET
**re-centres every primitive** on save so that it does — parts actually move
on the canvas, not just in the saved coordinates. Draw comfortably near the
crosshair at the canvas centre and this never surprises you; draw far off to
one side and a save can visibly shift everything.

---

## 4. Saving

Three related actions, easy to confuse:

| Action | Destination |
|---|---|
| **Save** | wherever the element was opened from — a collection location if opened from the elements panel, a plain file path if opened by file |
| **Save as** | asks for a **collection** location (category + name), the normal way to save a new element into your custom collection |
| **Save to a file** (Ctrl+Shift+S) | asks for a plain filesystem path, outside any collection |

All three run the same validation first (§5); a failed check blocks the save
and none of them writes anything.

---

## 5. What's checked before saving

QET validates the element and reports problems as either a **warning** (save
proceeds) or an **error** (save is blocked):

| Condition | Severity |
|---|---|
| No terminals at all | **warning** — unless the element is a sheet report, a conductor definition, or a thumbnail, which are allowed to have none |
| A sheet report element has anything other than **exactly one** terminal | **error** |
| A conductor definition element has anything other than **exactly one** terminal | **error** |

An element with zero terminals still saves — you'll just get a dialog telling
you it can't be wired to anything, which is sometimes exactly what you want
(a thumbnail, a text block, a title-block decoration).

### Terminal names

Every terminal of a symbol should have a name, and no two terminals of the
same symbol may share one. The wiring list (what connects to what) names each
end of a wire as *symbol label : terminal name*, so two terminals both called
`N` on `-K1` give two different wires the same address, `-K1:N`, and nobody
wiring the panel can tell them apart. IEC 61666 §4.1 states the rule: *"Each
terminal shall be unambiguously identified with respect to the object
itself."*

| Condition | Severity |
|---|---|
| Two or more terminals share a name | **error** — the save is blocked, and the terminals involved are selected so you can find them |
| One or more terminals have no name | **warning** — the save goes ahead. Sheet reports, conductor definitions and thumbnails are not checked |

![The error dialog when saving a Shelly Pro 2PM with three terminals named N: "Several terminals have the same name: N ×3", with the fix "Give each terminal a unique name, for example N.1 and N.2"](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/element-editor-duplicate-terminal-names.png)

How names are compared:

- Spaces at the start and end are ignored: `PE` and ` PE ` are the same name.
- Case counts: `n` and `N` are different names.
- Unnamed terminals are counted as unnamed, never as duplicates of each other.

**Real devices sometimes print the same marking twice.** Some Shelly relays
have two terminals marked N or two marked L, bridged inside the device. The marking on the device is still not enough
for the drawing: IEC 61666 §4.2 says that when the manufacturer's marking is
insufficient to tell terminals apart, you assign your own designations and
explain them. Give each one a distinct name that keeps the printed marking,
for example `N.1` and `N.2`.

![The warning dialog for a feed-through terminal whose two terminals have no name: "2 terminals without a name"](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/element-editor-unnamed-terminals.png)

#### Turning the check off

*Settings → Configure QElectroTech → General → Editor →*
**Check terminal names when saving**. It is on by default. Unticked, neither the error nor the
warning appears and every symbol saves as before.

![The Editor tab of the configuration dialog, with the "Check terminal names when saving" checkbox ticked](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/settings-check-terminal-names.png)

The setting belongs to your QElectroTech installation, not to the symbol or
the project. The command-line check (`--check-elements`, see
**[Automating QElectroTech](api_reference)**) ignores it and always checks
names.

---

## 6. The panels around the canvas

| Panel | What it gives you |
|---|---|
| **Parts** | every primitive in the element, as a list. Selecting in the list selects on the canvas and the other way round — the reliable way to reach a primitive buried under another one |
| **Depth** | the stacking order. A filled shape drawn last hides what is under it; this is where you push it back |
| Status bar | a live **X / Y readout** of the pointer, in the element's own coordinates |

> **The parts list gives up past 200 primitives.** Above that it shows
> *"Too many primitives, list not generated"* with the count instead of the list,
> because building it for a very complex element is slow. The element is fine
> and still editable — only the list is withheld. The ceiling is the setting
> `elementeditor/max-parts-element-editor-list`, so it can be raised if you
> routinely draw elements that big.

### The background frame

The canvas is an endless grid of dots, which gives nothing to judge how big a
symbol will look on a real sheet. **Display ▸ Show the background frame**, also a button on the view toolbar, draws a
dashed frame centred on the symbol's origin, the size of a default sheet's
drawing area: 1020 × 640.

**Display ▸ Background frame size...** sets
another width and height, for example the size of one cell or of the space a
symbol usually gets. Both settings are remembered between sessions; the frame
is off by default.

![The symbol editor with a solid-state relay symbol in the middle of a large dashed blue frame; the frame toggle is checked on the toolbar](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/element-editor-background-frame.png)

The frame is only drawn on screen. It is not saved in the symbol, and it does
not appear in an SVG export.

Since [PR #1164](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1164) (merged 2026-09-29).

---

## 7. Getting drawings in and out

| Action | What it does |
|---|---|
| **Import an element to resize** | opens another `.elmt` and brings it in scaled by any X and Y factor, using the separate QET_ElementScaler program (asked for if it is not installed) — the way to build a variant of an existing symbol rather than redrawing it. To scale the element you have open and keep its terminals on the grid, see §8 |
| **Import a dxf** | brings DXF geometry in as primitives — see **[DXF import & export](dxf)** |
| **Export as SVG** | writes the element out as an SVG image, for documentation rather than for QElectroTech |
| **Reload** | re-reads the element from disk. If you have unsaved changes it warns first, and says plainly that reloading loses them |

An element opened from a collection you cannot write to opens **read-only**:
the title bar says so, and saving is refused. Use **Save as** to put a copy
somewhere writable — see **[Managing collections](collection_browser)** for
which collections are writable.

---

## 8. Reshaping a primitive

Select a primitive and drag its handles. The modifiers are the same ones the
diagram editor uses, and they are worth knowing here because the element editor
is where you use them most:

| Hold | While dragging |
|---|---|
| **Ctrl** | ignore the grid — fine positioning |
| **Shift** | keep proportions when resizing; snap to 15° when rotating or skewing |
| **Alt** on a corner | turn a rectangle or an ellipse into a polygon, so each corner moves on its own |

The full list is on **[Mouse modifiers](mouse_modifiers)**.

### Scaling the whole element

**Edit → Scale the element...** scales
every part at once by ×0.5 to ×4, offering only the factors that keep the
terminals on the grid. Texts, terminal names and arrows scale with it, and
one undo restores the element. Which factors you get, and why, is on
**[Grid size and element size](grid_and_element_size)** §4.

---

## 9. Beyond the basics

- **PLC master tables.** Setting a master element's type to PLC replaces the
  usual contact-budget controls with an interactive I/O table — see
  **[Linking elements](element_linking)** §5. No element in the shipped
  collection currently uses this.
- **Line style** (weight, colour, dash pattern) is set per-primitive from its
  own properties panel, not the toolbar.
- **Grid and snap** work the same way as the diagram editor.
- **Mirroring here changes the symbol** for every use of it. To mirror only
  one placed element, use M or F on the sheet instead (see
  **[User manual](user_manual)**, *Mirroring*).
- **Right-aligned or centred static texts written by a program.** A static
  text with `anchor="alignment"` in the `.elmt` file is placed by its right
  edge or centre instead of its left edge. The editor keeps the attribute on
  texts that have it, but has no setting to add it — see
  [text](elements_description_child_text).

---

## 10. Insertion point and frame

A symbol is placed on a sheet by its **origin** (the insertion point), which
snaps to the sheet's grid. A click on the placed symbol is caught inside its
**frame** (width, height and hotspot). §3 describes how the editor works both out
by itself when you save: the frame is rounded up to 10 and centred with a margin,
so the hotspot is often 15 or 27 and the frame lies off the grid.

### Set the insertion point

The **Set the insertion point** tool (parts toolbar; no default key, bindable on
the Shortcuts page under *Element editors*) lets you draw first and say afterwards
where the symbol is placed. Click a terminal (it catches within reach) or a grid
point. Every part moves so that the point becomes the origin. One undo step.

Added in #1796.

### Symbol editor: draw like the folio

Tick **Symbol editor: draw like the folio, frame on the grid around the insertion
point** (*Settings → Configure QElectroTech → General*, tab **Editor**; off by
default) and the editor changes:

* **It is drawn like the folio**: the folio's sheet colour, grid dots and ink,
  inverted on a dark palette and tinted on a dark sheet.
* **The frame lies on the grid around the origin**, tight around the drawing
  (terminals count by their connection point), and is shown dashed while you edit.
  The drawing is no longer moved on save when the origin lies outside it, which
  would undo a chosen insertion point.
* **The arrow keys move by the grid step.**

Unticked, nothing about the frame changes, and these still apply:

| Where | What |
|---|---|
| **Edit → Selection frame...** | sets the frame by hand: tick *Set by hand*, then *Left*, *Top*, *Width*, *Height*. The frame is marked in the definition (`<kindInformation name="fixed_frame">`) so it is read back as set by hand, and it moves with the insertion point |
| Status bar | as on the sheet: a button for what a selection picks (*Everything*, *Drawing*, *Texts*, *Terminals*), the grid step (*Grid following the zoom*, or a fixed step), and the zoom with a few fixed steps. The crosses stay on the grid of 10 |
| Selection rectangle | follows the sheet's setting (see [Mouse modifiers](mouse_modifiers) §5) |
| Arrow keys | move **every** selected part. With several parts selected they used to scroll the view |
| Saving | kind informations the editor does not know (for example `corner`, `drawing_aid`) are **kept**; they used to be dropped |

Library symbols mostly have their origin in the middle of the drawing and their
frame off the grid; this change does not touch them. It makes new and edited
symbols easy to get right.

Added in #1796.

### Seeing an edit on the sheet

Saving a symbol redraws every placed copy at once. The commands that bring a
project's copies up to date are on [Symbols already on the sheet](placed_symbols).

---

## 11. The collections in a dock

A new symbol is often a variant of one in a collection: a push button with
another label, a lamp with a second contact. The element editor has a
**Collections** dock for that: the panel of the diagram editor, with its search.

It stays hidden until you show it, from the **Display** menu (the list of docks)
or **Edit → Paste from... → The collections panel**. The collections load the
first time it is shown, and the dock sits in a tab next to the parts list.

| You | Result |
|---|---|
| **Drag** a symbol onto the drawing | its parts are pasted there, with the middle of the parts near the drop. They move by whole steps of 10, the grid of a sheet, so terminals that were on that grid stay on it whatever grid the zoom shows |
| **Double-click** a symbol, or **Enter** | the parts follow the mouse and a click places them, as with **Paste from... → An element**. The clipboard is left alone |

A symbol you cannot write to refuses the drag, and macros are not pasted.

Added in #1776.

---

## 12. Added 1 – 5 December 2026

### Symbol drawn in the colour of its wire

(PR [#2087](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2087))

**Edit → Edit element properties**, tab **Type**, has a check box **Draw this symbol in the color of its conductor**. It is off by default. Hover text: *The lines, fills and texts of this symbol are drawn in the color of the wires connected to it, when they are all drawn in the same color. White stays as the symbol has it, and the terminals are drawn as always. Unchecked, the symbol is drawn with the colors of its definition.*

![Two fuse symbols on one red wire: the upper one has the box ticked and is drawn in red, the lower one does not and stays black](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminals-wires-symbol-wire-colour.png)

Ticked, a symbol placed on a sheet takes the colour of its wires:

| Case | Result |
|---|---|
| every wire connected to the symbol is drawn in the same colour | the symbol's lines, fills and drawn texts take that colour |
| nothing connected yet, or wires of two colours | the symbol keeps the colours of its definition |
| a colour of the definition that is white | stays white: it covers what lies under the symbol rather than inking it |
| a T-junction shown as a dot | its three lines and its dot take the colour |
| the symbol's terminals | not affected: they are drawn by the terminal itself, and the setting under *Settings → Configure QElectroTech → General*, **Draw a connected terminal in the color of its conductor**, keeps working on its own (see [Conductors](conductors#terminal-drawn-in-its-wires-colour)) |
| text fields that show a label, comment or other information (the dynamic texts) | not affected; they keep their own colour. In the picture above the pin numbers `1` and `2` stay black |

The colour is the one the wire is drawn in, including a colour that comes from a project's potential types. The symbol is redrawn when a wire is connected or disconnected, when a wire's properties change, when the potential types change, and when you save the symbol in the element editor, so the sheets follow at once.

The setting is kept in the symbol's definition as the kind information `takes_conductor_color`. A symbol that does not ask for it, and every project file saved before, looks exactly as it did.


---

## 12b. Added 6 – 14 December 2026

### A picture in a symbol

(PR [#2160](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2160), preview cache: commit `d50fa2bf9`) A symbol can hold a **picture** next to its lines, shapes and texts: a manufacturer's logo, or a front view of the device. The picture is stored **inside the element file**, so every project that places the symbol carries it, and it is drawn on the sheet, in the collection preview, on paper and in PDF. (A picture put on a sheet by itself is a different thing, see [Pictures on a sheet](pictures).)

![The element editor with a symbol that holds a logo picture: the picture is selected and its properties are listed under the parts list](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/element-editor-picture.png)

**Adding one.** Click **Add a picture** in the toolbar at the left (the status bar says "Add a PNG, JPEG or SVG picture, saved inside the element") and choose a file (**Pictures**: `*.png *.jpg *.jpeg *.svg`; the folder is remembered). The picture then hangs on the mouse by its top left corner, on the grid; a left click puts it down and selects it, a right click cancels. It arrives at most 100 units on its longest side, with the proportions of the file.

**Two questions about big files.**

| File | What happens |
|---|---|
| a PNG or JPEG longer than **2048 pixels** on its longest side | "Large picture": make it at most 2048 pixels? **Yes** shrinks it (JPEG kept at quality 90), **No** keeps it, **Cancel** adds nothing. SVG files are never shrunk |
| a file (after that) over **1 MB** | a second "Large picture" warning that every project using the symbol grows by as much; the default answer is **No** |
| a file that is no readable PNG, JPEG or SVG | "This file is not a PNG, JPEG or SVG picture that can be read." |

**Editing one.** Select it in the drawing or in the parts list (it is listed as `image`); its properties show the kind, size in pixels and size in kB ("PNG picture, 160 x 100, 2 kB") and:

| Field | Meaning |
|---|---|
| **X**, **Y** | the top left corner of the picture, before it is turned |
| **Width**, **Height** | the size in drawing units; changing one resizes about the centre |
| **Angle** | rotation in degrees |
| **Opacity** | 0 to 100 % |
| **Keep proportions** | on by default: the handles and the size boxes keep the proportions of the file |
| **Mirrored** | flips the picture left to right |
| **Restore proportions** | gives the picture the proportions of its file again |
| **Replace the picture...** | another file in the same box; with **Keep proportions** on, the box takes the new file's proportions, with the same width and centre |

Each change is one undo step, and a picture is moved, copied, deleted and layered like any other part.

**Where it shows.**

| Place | Result |
|---|---|
| the sheet, the collection preview, a printout, a PDF | the picture, drawn in its own colours: the "draw the symbol in the colour of its wire" option of section 12 does not tint it |
| the [DXF export](dxf) | its frame, a closed outline; no picture |
| the project database and the saved element | an `<image>` part with `x`, `y`, `width`, `height`, `rotation`, `format`, `uuid`, and `mirror`, `opacity`, `keep_ratio` only when they are not the defaults; the file itself as base64 text |

**Older versions.** A symbol without a picture is saved exactly as before. A version without this feature draws the symbol without the picture, and drops it when you save the symbol from its own element editor: do not edit a symbol with a picture in an older version.

**The preview cache.** The collection panel keeps a cache of previews that **every QElectroTech installed on the computer shares**, keyed by the symbol's path and uuid. A version that cannot draw pictures would otherwise show a preview without the picture, and this one a stale preview after a picture was added. A symbol that holds a picture is therefore cached under its own key (made from its uuid), both when the collection reads it and when the element editor saves it; a symbol without a picture keeps its key and its cached preview.

---

## 12c. Sizes in millimetres

(PRs [#2221](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2221) and [#2224](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2224))

The symbol editor measures in pixels: a rectangle 36 mm wide is 72 px. Tick
**Symbol editor: show sizes in millimetres** (*Settings → Configure QElectroTech
→ General → Editor*, off by default) to type `36` and leave the sum to the
program.

![The properties of a rectangle in the symbol editor with the setting on: X, Y, Width and Height in mm](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/element-editor-sizes-mm.png)

* **Where.** The position and size fields of the line, rectangle, ellipse, arc,
  picture, terminal and dynamic text. The arrows of a field step 1 mm.
* **The scale** is 2 px per mm, the same as the tape measure of the symbol
  editor. For a symbol of a project [drawn to scale](drawing_to_scale) it is
  the scale of that project.
* **Still in pixels:** the position of static texts and the list of points of a
  polygon.
* **The file does not change.** Symbols are saved in pixels, as always. Opening
  a field and leaving it again never changes a value, also when the size in mm
  has been rounded for display.

---

## 12d. A picture for the cabinet layout

A symbol can carry a picture of the real device, meant for the
[cabinet layout](cabinet_layout). It is not drawn as part of the symbol.

> **Only the first part is built.** The picture is saved in the symbol, but no
> cabinet layout shows it yet. That is the next part of
> [#1400](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1400).

Choose **Edit → Edit element properties**, tab **Informations**. In **Cabinet
layout picture** the button **Choose…** offers:

* **File…**: an SVG, PNG or JPEG file of at most 100 KB. It is stored in the
  symbol.
* **Symbol…**: another symbol of the collection. Only its path is stored, unless
  you tick **Convert to SVG**, which stores its drawing too, so the picture no
  longer depends on the collection. A symbol embedded in a project cannot be
  used.

**Clear** takes the picture away. A symbol without one is saved as before. In the
file it is a [`layoutReference`](elements_XML) tag.

![The Informations tab of the element properties with a Cabinet layout picture: a small picture of a motor, the words Embedded SVG file, and the buttons Choose and Clear](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/element-editor-layout-picture.png)

Added in PR [#2257](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2257).

---

## 13. The menus, command by command

The symbol editor has four menus: **File**, **Edit**, **Display** and
**Help**. The drawing tools are on the toolbar at the left (§2), and Undo,
Redo and the depth commands on the toolbar at the top. Every key below can be
changed in *Settings → Customize... → Shortcuts* of the main window, category
**Element editors**.

![The Edit menu of the symbol editor](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/element-editor-edit-menu.png)

**File**

| Command | Key | What it does |
|---|---|---|
| **New** | Ctrl+N | the new-symbol wizard (§1) |
| **Open** | Ctrl+O | a symbol from the collections |
| **Open from file** | Ctrl+Shift+O | an `.elmt` file from anywhere on disk |
| **Import an element to resize** | | §7 |
| **Import a dxf** | | §7 and [DXF import & export](dxf) |
| **Save** | Ctrl+S | §4 |
| **Save as** | | into a collection, under a name you give (§4) |
| **Save to a file** | Ctrl+Shift+S | an `.elmt` file anywhere on disk (§4) |
| **Export as SVG** | | §7 |
| **Reload** | | re-reads the symbol from disk, warning first about unsaved changes (§7) |
| **Close this editor** | Ctrl+Q (Ctrl+W on macOS) | closes the window, asking first if there are unsaved changes |

**Edit**

| Command | Key | What it does |
|---|---|---|
| **Select All**, **Select none**, **Invert selection** | Ctrl+A, Ctrl+Shift+A, Ctrl+I | |
| **Cut**, **Copy**, **Paste** | Ctrl+X, Ctrl+C, Ctrl+V | parts copied from this symbol are pasted a little offset from the originals. Parts copied from another symbol are placed like **Paste in the area** |
| **Paste in the area** | Ctrl+Shift+V | an outline of the copied parts follows the mouse; a click puts them there |
| **Paste from... → A file** | | copies every part of another `.elmt` file and places them as above |
| **Paste from... → An element** | | the same from a symbol of the collections |
| **Paste from... → The collections panel** | | shows the collections in a dock: double-click a symbol, or drag it, to paste its parts (§11) |
| **Delete** | Del (Backspace on macOS) | removes the selected parts |
| **Edit name and information of the element** | Ctrl+E | **Edit names**: the symbol's name, in as many languages as you like |
| **Edit author information** | Ctrl+Y | a free text kept in the symbol: *the authors of this element, its license, or any other information you may find useful*. A new symbol starts with the text set under *General → Collections* ([Preferences](preferences#collections)) |
| **Edit element properties** | | **Element Property**: the base type (simple, master, slave, terminal block…) with its own settings, *Exclude from the bill of materials*, *Draw this symbol in the color of its conductor* (§12) and the default layer — see [Linking elements](element_linking) |
| **Rotation** | Space | turns the selected parts by 90° |
| **Fine-Rotation** | Ctrl+Space | turns the selected lines, polygons and texts by 5°; other parts stay as they are |
| **Mirror** | M | flips the selection left to right, about its own centre |
| **Flip** | F | flips the selection top to bottom, about its own centre |
| **Scale the element...** | | §8 |
| **Tape measure**, **Clear measurements** | | measure distances and angles between points of the drawing; the measurements are not saved with the symbol |
| **Selection frame...** | | §10 |

Commands that need a selection are greyed out without one.

**Display**

| Command | Key | What it does |
|---|---|---|
| **Zoom In**, **Zoom Out** | Ctrl++, Ctrl+- | |
| **Zoom content** | Ctrl+9 | the whole symbol in the window |
| **Reset zoom** | Ctrl+0 | 100 % |
| **Show the background frame**, **Background frame size...** | | §6 |
| **Display ▸** | | shows or hides each toolbar and panel (Parts, Undo, Informations…) |

**Help**: **Online manual**, **Youtube channel**, **Support the project with a
donation**, **About Qt** and **About QElectroTech**, as in the main window
(see [User manual](user_manual), *Getting Help Inside QET*).

**Right-click on the drawing** gives, of the commands above, those that apply
to what is selected: Undo, Redo, the three selection commands, Delete, Cut,
Copy, Mirror, Flip, Rotation, Paste, Paste in the area, Paste from..., and the
depth commands **Bring to front** (Ctrl+Shift+Home), **Raise** (Ctrl+Shift+Up),
**Lower** (Ctrl+Shift+Down) and **Send backward** (Ctrl+Shift+End). With
measurements on the drawing, **Clear measurements** is added. Greyed-out
commands are left out of this menu.

**The status bar** has three buttons on the right:

| Button | Choices |
|---|---|
| **Select: …** | what a click, a selection rectangle and **Select All** pick: *Everything*, *Drawing*, *Texts* or *Terminals* |
| **Grid …** | the step parts snap to, or *Grid following the zoom*; crosses mark the grid of 10, the folio's |
| **Zoom … %** | fixed zooms, and *Whole symbol* |

---

See also: **[Linking elements](element_linking)** ·
**[Elements XML](elements_XML)** · **[DXF import & export](dxf)** ·
**[Variables & formulas](variables)** · **[Mouse modifiers](mouse_modifiers)** ·
**[Managing collections](collection_browser)** ·
**[Grid size and element size](grid_and_element_size)** ·
**[Generic devices](generic_devices)** — a box symbol without the editor ·
**[Symbols already on the sheet](placed_symbols)** — update placed copies after an edit

> Checked against build `d9e1d3c78` on 2026-12-27 (upstream master with #2283; *Terminals with their drawing* by hand: both tools placed on a symbol; turning them read from source. §12d by hand: a symbol with an SVG picture opened and the group seen; choosing a file or a symbol read from source). Nothing else re-checked.
> Checked against build `5e424a6f0` on 2026-12-25 (upstream master; *Terminals for pipes and signals*, by hand: the three media, their colours and the hidden rows. The rest of that section read from source). Nothing else re-checked.
> Checked against build `b5a15bfcc` on 2026-12-25 (upstream master; §12c by hand: a rectangle of 72 px shown as 36 mm, a step of the arrows, 37 mm typed and saved as 74 px. The other kinds of part in §12c read from source). Nothing else on the page re-checked.
> Earlier: checked against upstream master `98d04e2a9` (build-fast of that tree) on 2026-12-14: section 12b was run by hand: a symbol with a PNG picture was opened in the element editor, the picture selected, and its properties panel read; the labels, the limits (2048 pixels, 1 MB) and the cache key are from `imageeditor.cpp`, `eseventaddimage.cpp` and `elementscollectioncache.cpp`. The placing by click, the two size questions and the DXF frame were not run. Earlier sections: checked against build `7d5728e20` on 2026-12-05 (by hand: a symbol with the setting and one without were placed on the same red wire and compared on that build; the check box, its label and hover text come from the program source, and the Type tab itself was not opened). Earlier sections: checked against build `b49ce16c4` on 2026-11-27.
> §13 checked by hand on build `7d5728e20` on 2026-12-05: the four menus, their keys and greyed-out entries, opened on `relais_niveau.elmt`; the effects of Paste, Rotation, Fine-Rotation, Mirror, Flip, the right-click menu and the status-bar buttons read from source (`qetelementeditor.cpp`, `elementview.cpp`, `editorcommands.cpp`).

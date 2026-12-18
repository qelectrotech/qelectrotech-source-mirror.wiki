# Drawing aids: grid, snap, crosshair, dimensions and dark mode

The things that help you see and place, collected on one page. Most are in the
*Display* menu, in the status bar, or in *Settings → General → Appearance*.

| Aid | Where | Section |
|---|---|---|
| Dark mode | the sheet background colour button's menu | [1](#1-dark-mode) |
| Snap to the grid, and the grid step | status bar, *Grid step* menu | [2](#2-snap-and-grid-step) |
| Grid hidden when crowded | Settings → General → Appearance | [3](#3-the-grid-when-you-zoom-out) |
| Folio-wide crosshair | Display menu | [4](#4-crosshair-and-pointer) |
| Help lines from terminals | Settings → General → Appearance | [5](#5-help-lines-from-terminals) |
| Status bar | bottom of the window | [6](#6-the-status-bar) |
| Side panels that fold away | bars beside the drawing | [7](#7-side-panels) |
| Dimensions on a folio | Edit → Tape measure | [8](#8-dimensions-and-the-tape-measure) |
| Format painter (symbols, shapes, cables, texts, dimensions) | Edit → Texts → Copy text format / Apply text format | [9](#9-format-painter-copying-a-format) |
| Dashed wires, wire colour stroke, upright texts | wire properties, settings | [10](#10-wires-and-texts) |
| Symbols that only steer the drawing | Display → Show → Drawing aids | [11](#11-drawing-aid-symbols) |
| Selection frame: corner radius, clear frame, dark sheets | Settings → General | [12](#12-the-selection-frame) |
| Zoom when following a cross reference | Settings → General | [13](#13-zoom-when-following-a-cross-reference) |
| Small fixes: symbols drawn past their frame, suggestion lists | | [14](#14-small-fixes) |

---

## 1. Dark mode

Open the **Sheet background color** button's menu and tick **Dark mode**: a
black sheet with symbols and texts in yellow, conductors in red, dashed ones in
light blue and dash-dotted ones in yellow, the rest in white. **Printing and
exporting stay black on white.**

On a custom dark sheet colour, lines are drawn light so they stay readable.
Dark mode has a command in the shortcut list (*Diagram editors*), with no key
assigned by default.

---

## 2. Snap and grid step

| Command | Default key | Effect |
|---|---|---|
| **Snap to the grid** (a magnet in the status bar does the same) | Ctrl+Shift+G | On: the pointer and whatever you move or place snap to the grid. Off: they go to the nearest point. |
| **Grid step → Fine (5)** | Ctrl+Alt+1 | Grid of 5 |
| **Grid step → Medium (10)** | Ctrl+Alt+2 | Grid of 10 |
| **Grid step → Coarse (20)** | Ctrl+Alt+3 | Grid of 20 |

The step applies to symbols, conductors and the pointer. The status bar shows
it as **Grid 10**, or **Grid 10 × 5** when the two directions differ.
*Text grid*, for texts moved with the mouse, is separate (a fraction of the
sheet grid; hold Ctrl while moving to place freely).

*Display the grid* shows or hides the dots.

---

## 3. The grid when you zoom out

*Settings → General → Appearance*: **Hide the grid when its dots are closer on
screen than** a distance you set, in pixels as the system scales them. Zoomed
out further than that, the dots of every grid step are left out. The zoom shown
in the status bar tells where that happens.

---

## 4. Crosshair and pointer

*Display → Folio-wide crosshair* shows two lines across the whole folio under
the mouse, so you can see whether parts are in line.

The setting **Four-way arrow and handle catching with the crosshair** (*Settings →
Configure QElectroTech → General*, tab **Mouse and input**, group **Drawing and
moving**) gives the pointer a four-way arrow over anything a drag moves. With the
crosshair on, the pointer jumps from grid point to grid point, and a handle
within 12 pixels catches both the pointer and the click. Unticked: the system
pointer, and handles are grabbed under the mouse only.

**Pointer on the grid only while placing** (*Settings → Configure QElectroTech →
General*, tab **Mouse and input**, group **Drawing and moving**; off by default)
lets the pointer and the crosshair follow the mouse freely, so small items and
handles are easy to grab. They keep to the grid only while a tool places something
or a press drags an item, and what is placed still lands on the grid. Unticked, the
crosshair keeps to the grid as before. The drawn pointer and the handle catching
follow the same rule (#1868).

**Where the crosshair stands while you move a symbol** (crosshair on):

* Moving or placing a symbol, it stands on the symbol's **insertion point**, the
  one point that lands on the grid, wherever you grabbed the symbol. Also with the
  arrow keys.
* A press **beside one of its terminals** (within 12 units of the terminal, about a grid
  step, outside the terminal's own area, where a press draws a wire) makes that terminal the
  reference. The crosshair stands on it while the symbol moves, and the terminal
  gets a small ring while the symbol stays selected. After the click the crosshair
  stays on it until the mouse moves on, so the arrow keys can start from there.
* The terminal help lines across the sheet (§5) are left out while the crosshair
  is shown: it already marks the line.

After an arrow-key move the crosshair stays on one point; see
**[Keyboard-only control](keyboard_control)**. Added in #1779, #1800. The
crosshair is off by default, so nothing changes without it.

---

## 5. Help lines from terminals

While a symbol is placed or dragged, a shaded line runs from each of its
terminals to the terminal in line with it. Ticked by default; untick **Help
lines from the terminals of a dragged symbol** to remove them.

---

## 6. The status bar

* the grid step (see [2](#2-snap-and-grid-step)) and the snap magnet
* **Zoom `<n> %`**: the zoom of the folio on screen. A click offers fixed zooms.
* the name of the item under the mouse
* the **selection filter**, a button that reads **Select: Everything** (or the
  filter in use). It chooses what a click, a rectangle and Select All pick; see
  [Mouse modifiers](mouse_modifiers) §5

---

## 7. Side panels

Tick **Bars beside the drawing to fold the side panels away**. A bar at each
side then folds the panels of that side, as in LibreOffice's sidebar; a second
click shows them again as they were. Unticked by default. The *Display* menu
does the same with or without the bars.

**Narrow docks: wrap texts and scroll** lets the docked panels be made as
narrow as you like: their texts wrap and what cannot wrap scrolls sideways.
Applied the next time the program is launched.

Two fixes concern the narrow docks:

* **A dock with a list in it takes the dock's height.** With *Narrow docks* on, a
  tab widget in a dock is held to the size of its current page, so that a dock of
  short forms does not stretch them over its whole height. The collections tree is
  a page that scrolls, and could not grow with its dock, leaving empty space
  between the search field and the tree. A page that scrolls now takes what the
  dock offers; form pages are held as before (#1717).
* **A crash is fixed.** With *Narrow docks* on, QElectroTech could crash when you
  selected a symbol and opened the Selection properties panel. Nothing changes
  with it off (#1910).

**The Selection properties panel** had two scroll bars for the same rows: the
mouse wheel over a row always went to the panel's bar while the bar beside the rows
stayed dead to it. There is one bar now, and the wheel over a row goes to that
row's own bar. The panel's bar is kept only for an editor that brings none of its
own. Dragging a bar worked before and still does. The Information tab also offered
six rows the program writes itself (PLC type, address, function, comment and two
cross-reference rows). They come from the symbol's own I/O definition and from its
link, so an edit was overwritten by the next load, and they are no longer offered.
Their values stay where they were (#1912).

---

## 8. Dimensions and the tape measure

*Edit → Tape measure* holds two tools for cabinet layouts:

| Tool | Does |
|---|---|
| **Add linear dimension** | Click the first reference point (P1), the second (P2), then move the mouse to choose the offset and the side and click to fix it. The status bar gives the length in mm at each step. |
| **Add chain dimension** | Same, then each further click places the next segment from the previous end point. **Enter** finishes, **Esc** exits. |

A dimension can be edited afterwards: its points move and its offset changes,
each as an undoable step. A dimension's format can be copied and applied to
other dimensions (status bar: *Dimension format copied*, *Dimension format
applied to n dimension(s)*).

The tools in **Edit → Add** and **Edit → Tape measure** no longer show a radio
button in front of each entry (#1873).

In the **symbol editor**, the **Tape measure** tool reports distance, ΔX, ΔY
and angle between two points in the status bar: click P1, click P2. A further
click starts a new measurement, Esc clears the measurements and Esc again
exits. **Clear measurements** removes them all.

---

<a name="9-copying-a-symbols-text-format"></a>
## 9. Format painter: copying a format

The format painter copies the *look* of one item and pastes it onto others,
without touching what they say or where they are. It is two commands in
**Edit → Texts**, and two brush buttons on the default Tools toolbar, after Duplicate (see [Symbol texts](symbol_texts#4-text-format-painter)):

| Command | Key | Status bar message |
|---|---|---|
| **Copy text format** | Ctrl+Alt+C | *Text format of "X" copied* (symbol), *Shape format copied*, *Cable format copied*, *Text format copied*, *Dimension format copied* |
| **Apply text format** | Ctrl+Alt+V | *Text format applied to n element(s)*, *Shape format applied to n shape(s)*, *Cable format applied to n cable(s)*, *Text format applied to n text(s)*, *Dimension format applied to n dimension(s)* |

Select **one** item (several of the same kind also work, see below), copy,
then select the targets and apply. **Apply** is greyed out until something of
the kind you have selected has been copied, and in a read-only project. The
copied format is remembered until you copy another; copying from a new kind of
item **clears the previous copied format**, so only one kind is ever pending.
(Keys are the defaults and can be changed, see
[Customising QElectroTech](customising).)

Apply to several targets of the same kind at once: all of them change in **one
undo step**. The command does not convert one kind into another: a copied
shape format is ignored by selected symbols, and so on.

### What each kind carries

| Item | What is copied | What stays the item's own |
|---|---|---|
| **Symbol** | the styling and layout of its texts (see [Symbol texts](symbol_texts) §4) | the texts themselves; the symbol's terminal names and their display (unless the setting below is on) |
| **Shape** (rectangle, ellipse, line, polygon, and the structure boxes drawn as shapes) | line style, colour and width; the fill (not for a line); the corner radii of a rectangle; whether an ellipse arc is closed | geometry, size, position and the shape type |
| **Cable** | which of the five fields are shown (designation, type, installation, location, length); the font and alignment of each label; the offset of the label and of the cores | the cable's own content: designation, type, installation, location, length, comment |
| **Text** (a free text and a dynamic text of a symbol) | font, colour, alignment, rotation and the width of the text box; for a dynamic text also the box height, frame, "keep the visual rotation" and rotation about the centre | the text's content and position |
| **Dimension** | the dimension's format | its points and measured value |

Copying with several kinds selected takes the first present in this order:
dimension, symbol, cable, shape, text.

(Shapes, cables and texts: PR [#2036](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2036).
A fill is copied from a rectangle or ellipse onto another rectangle or ellipse; a line has no fill.)

### Terminal names (opt-in)

By default the painter does not touch the *names* shown beside a symbol's
terminals (see [Placed symbols](placed_symbols)). Tick **Settings → Configure
QElectroTech → General → Appearance → Copy terminal designation label
formatting with Format Painter** (off by default) and copying and applying
a symbol's format also carries, for each terminal's name: whether it is shown,
its font, colour, rotation, alignment and frame. Its position is copied only
from a terminal of the same orientation. Each target terminal **keeps its own
name**. The whole symbol, terminal names included, is still one undo step.

Terminals are paired like this:

| Source and target | Pairing |
|---|---|
| Copies of the **same symbol definition** with the same number of terminals | terminal 1 to terminal 1, 2 to 2, in the symbol's order |
| **Different** symbols, even with the same number of terminals | by orientation (north, south, east, west): a target terminal takes the format of a source terminal facing the same way, preferring one whose name is shown; if none faces that way, the first shown name, else the first terminal |

(PR [#2057](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2057).)

![The Edit menu, Texts submenu, with Copy text format (Ctrl+Alt+C) and Apply text format (Ctrl+Alt+V)](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/format-painter-menu.png)

![Settings, Configure QElectroTech, General, Appearance: the unticked option Copy terminal designation label formatting with Format Painter](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/format-painter-setting.png)

---

## 10. Wires and texts

* **Custom dash pattern** in the wire properties, with **Dash length** and
  **Gap after dash**, for dashed wires.
* **Stroke with colour and section**: a slanted stroke across the wire, the
  colour above it and the section below. Drag it along the wire to move it.
  With the stroke shown, the wire's own text is hidden, because the stroke
  already gives both.
* **Upright symbol texts read from bottom to top** (Settings → General →
  Appearance): a text that would read top to bottom once its symbol is turned
  is drawn the other way round, in the same place, like the wires' texts.
  Unticked by default; the DXF export follows it.
  See [Symbol texts](symbol_texts) §10 for a fix to it (#1713).
* **Display → Text grid → Snap the middle of the text**: a moved text puts its
  middle on the text grid instead of its top left corner. See
  [Mouse modifiers](mouse_modifiers) §2 (#1871).

---

## 11. Drawing aid symbols

A symbol whose definition sets the kind information `drawing_aid="true"` only
steers the drawing. An example is an interruption point that stops the automatic
connections (see [Wiring tools](wiring_tools)). Such a symbol:

* is drawn **light grey** on screen;
* is **never printed or exported**: printing, PDF, images, SVG and the DXF export
  leave it out;
* can be hidden with **Display → Show → Drawing aids**. Hidden, it still stops the
  automatic connections, which look at every symbol on the sheet;
* has information, label included, that **cannot be edited**;
* is not listed as a terminal in the terminal strip manager.

Symbols without that kind information are not affected. Added in #1866.

---

## 12. The selection frame

The frame drawn round a selected or highlighted symbol has three settings
(*Settings → Configure QElectroTech → General*):

| Setting | Tab, group | Default | Effect |
|---|---|---|---|
| **Corner radius of the selection frame (0: square)** | Appearance, Drawing on the sheet | 10 | 0 to 10. On small symbols the rounded corners hide where the frame, and so the area a click hits, really ends. 0 draws it square, showing the symbol's frame as it is. Applies to the selection frame and to the highlight (#1801) |
| **Frame selected symbols clearly, in the highlight colour** | Mouse and input, Selection | off | selected symbols are framed in the palette's highlight colour, solid and wider, on a light fill. The thin grey dashes stay for hovering (#1869) |

**On a dark sheet the frame stands out.** On a dark palette or a dark custom sheet
the sheet is inverted or its items are tinted after they are drawn, which turned
the grey frame almost into the sheet's colour. The frame is now drawn after the
inversion or tint, in a light colour, so it shows. This needs no setting (#1869).
The corner radius applies to both frames.

---

## 13. Zoom when following a cross reference

A jump along a cross reference or a folio report used to show the target's whole
sheet fitted to the view. On a big sheet the target is small, and the highlight is
the only hint where it is. **Zoom when following a cross reference** (*Settings →
Configure QElectroTech → General*, tab **Mouse and input**, group **Zoom and
navigation**) shows the target in the **middle** of the view at this zoom at least.
A view already closer stays as it is. The default is **125 %**, up to 400 %. The
value 0, shown as **Whole folio**, shows the whole sheet as before. Added in #1832.

---

## 14. Small fixes

* **A symbol drawn beyond its frame is drawn whole at every zoom.** A symbol whose
  drawing reaches past its frame (the `width`, `height` and `hotspot` of its
  definition) was cut off: depending on the zoom, and after scrolling or moving
  something nearby, the part outside the frame was missing. It was seen on a lamp
  whose circle ended 3 px below its frame. Symbols drawn within their frame, nearly
  all of them, are unchanged. Fixed in #1715.
* **A click that closes a list of suggestions reaches the button under it.** A
  field of a symbol's information that offers suggestions (Location, for example)
  opens a list while you type. A click outside closed it, and Qt dropped the click:
  the Apply or OK button clicked to finish the edit did nothing, and a following
  Escape threw the edit away. The click now acts at once. Fixed in #1855.
* **Settings: closing the dialog.** With QElectroTech built with KDE Frameworks,
  closing the settings dialog deleted the colour button with the wrong size, which
  stops AddressSanitizer and may corrupt memory in a normal build. The page now
  uses the colour button the build uses. Fixed in #1831.

---

## See also

* [Grid size and element size](grid_and_element_size)
* [Aligning items](aligning_items)
* [Mouse modifiers](mouse_modifiers)
* [Conductors](conductors)
* [Symbols already on the sheet](placed_symbols)
* [Wiring tools](wiring_tools)
* [Finding your place on a sheet](navigating_folios)

> Checked against build `7e82f9b88` on 2026-12-19 (the toolbar pointer only, the buttons seen on that build's default toolbar by the symbol texts writer). Earlier: checked against build `7d5728e20` on 2026-12-05 (by hand): section 9 (format painter): Edit → Texts opened with a symbol selected (both commands, their keys, Apply greyed out before anything is copied), and the new option on Settings → Configure QElectroTech → General → Appearance, unticked by default. A copy and apply was not run: the item kinds, what each carries, the status messages and the terminal pairing rule are taken from the program source.
> Earlier sections: the labels, menus and defaults added on 2026-11-27 were read from the source of build `b49ce16c4`, not run.

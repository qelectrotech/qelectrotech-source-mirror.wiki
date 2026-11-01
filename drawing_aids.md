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
| Text format painter | Copy text format / Apply text format | [9](#9-copying-a-symbols-text-format) |
| Dashed wires, wire colour stroke, upright texts | wire properties, settings | [10](#10-wires-and-texts) |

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

The setting **Four-way arrow and handle catching with the crosshair** (same
page) gives the pointer a four-way arrow over anything a drag moves. With the
crosshair on, the pointer jumps from grid point to grid point, and a handle
within 12 pixels catches both the pointer and the click. Unticked: the system
pointer, and handles are grabbed under the mouse only.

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

---

## 7. Side panels

Tick **Bars beside the drawing to fold the side panels away**. A bar at each
side then folds the panels of that side, as in LibreOffice's sidebar; a second
click shows them again as they were. Unticked by default. The *Display* menu
does the same with or without the bars.

**Narrow docks: wrap texts and scroll** lets the docked panels be made as
narrow as you like: their texts wrap and what cannot wrap scrolls sideways.
Applied the next time the program is launched.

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

In the **symbol editor**, the **Tape measure** tool reports distance, ΔX, ΔY
and angle between two points in the status bar: click P1, click P2. A further
click starts a new measurement, Esc clears the measurements and Esc again
exits. **Clear measurements** removes them all.

---

## 9. Copying a symbol's text format

Select a symbol and use **Copy text format** (status bar: *Text format of "X"
copied*), then select others and **Apply text format** (*Text format applied to
n element(s)*). Only the styling and layout of the texts are carried over; the
texts themselves are not changed.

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

---

## See also

* [Grid size and element size](grid_and_element_size)
* [Aligning items](aligning_items)
* [Mouse modifiers](mouse_modifiers)
* [Conductors](conductors)
* [Finding your place on a sheet](navigating_folios)

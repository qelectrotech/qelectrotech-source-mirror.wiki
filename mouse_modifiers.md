# Mouse modifiers: Shift, Ctrl and Alt while you drag

Holding a key while you drag changes what the drag does — it constrains a
shape to a square, frees an item from the grid, resizes from the centre,
snaps a rotation to 15°, or moves an element's label instead of the element.

Almost none of this is visible in the interface. Two of them appear in the
status bar while you are already dragging; the rest are not written down
anywhere. This page is the list.

**[Keyboard-only control](keyboard_control)** is the companion page and covers
the opposite problem — driving QElectroTech without a mouse at all.

---

## 1. The rule that explains half the page: Ctrl means "ignore the grid"

Ctrl is not handled separately by each tool. It is built into the grid
function itself, so it works anywhere a position is snapped: placing an
element, drawing a shape, dragging an item, moving a handle.

Held down, positions round to the nearest **pixel** instead of the nearest
grid square. It is fine positioning, not unlimited freedom — you still land on
whole coordinates.

Two things follow that are easy to trip over:

- Ctrl also **toggles selection** when you *click* an item. A Ctrl+click adds
  or removes that item from the selection; Ctrl held during a *drag* frees it
  from the grid. Same key, two jobs, decided by whether you moved.
- **Ctrl+Shift is not available** as a modifier of your own. The sheet view
  reserves that combination for its own mode switch, so a Ctrl+Shift drag does
  not behave like "Ctrl and Shift at once" everywhere.

---

## 2. Moving things

| You drag | Plain | With a modifier |
|---|---|---|
| An element, image or shape | snaps to the grid | **Ctrl** — fine positioning |
| A free text field | snaps to the text grid | **Ctrl** — fine positioning |
| A conductor's text | snaps to the text grid | **Ctrl** — fine positioning |
| **An element's own text** (label, reference, information field) | moves **the whole element** | **Shift** — moves the text alone, snapped to the text grid; release Shift and hold **Ctrl** for fine positioning |
| A group of element texts | snaps to the text grid | **Ctrl** — fine positioning |

**Two settings change this table.** Both are in *Settings → Configure QElectroTech
→ General*, tab **Mouse and input**, group **Drawing and moving**, and both are
off by default:

* **Drag symbol texts without holding Shift** swaps the Shift row: a plain drag
  moves the text and Shift+drag moves the symbol. See [Symbol texts](symbol_texts) §9
  (#1726).
* **Dragging with Ctrl held copies the selection** (#1870): a Ctrl drag leaves a
  copy of the selection that follows the mouse and is put down at the release, as
  in most drawing programs, using the paste tool with the selection as the
  fragment. The original stays, and cable lines are copied with it. A Ctrl click
  **without** a drag still takes an item out of the selection (§1).

A third setting in the same group, **Pointer on the grid only while placing**,
frees the pointer: the pointer and the crosshair then follow the mouse freely, so small items and handles are easy to grab,
and keep to the grid only while a tool places something or a press drags an item.
What is placed still lands on the grid (#1868). See [Drawing aids](drawing_aids) §4.

The Shift row is the one people ask about. Clicking an element's label and
dragging moves the element, because the label hands the event to its parent.
Hold **Shift** as you press, and the label moves on its own.

Hovering over an element's text says so too: the tooltip shows the text,
then *Hold Shift and drag to move this text on its own* in the French
interface, *Hold Shift and drag to move this text on its own* in the English
one. Interfaces in other languages still show the older, shorter
*&lt;Shift&gt; to move*.

While you drag an element's text, the status bar names the text grid in use
and repeats the hint: *release Shift, hold Ctrl to place freely*. Ctrl and
Shift together are reserved by the sheet view (§1).

### The text grid

Texts do not have to snap to the full sheet grid. **Display ▸ Text grid**, the **Textes 1:1** button on the **Display** toolbar, and *Grid for texts moved with the mouse* in *Configure QElectroTech ▸ General ▸
Grid + Keyboard* all set the same choice:

| Choice | A dragged text snaps to |
|---|---|
| **1:1** (default) | the sheet grid, as symbols do |
| **1:2**, **1:5**, **1:10** | a half, a fifth or a tenth of a grid step |
| **Disabled** | the nearest unit, as with Ctrl |

Every step divides the sheet grid exactly, so texts on different symbols still
line up with each other.

**Display ▸ Text grid ▸ Snap the middle of the text** is a switch, off by default.
On, a moved text puts its **middle** on the text grid instead of the top left
corner of its frame, so a short text such as a terminal number stands centred on a
grid line. It applies to free texts, symbol texts, text groups and wire texts, and
*Align* follows the same point. Off, texts snap by their corner, as before. It is
a preference of your installation, like the choice above (#1871). The choice is a preference of your installation, not
of the project: nothing in a saved file changes. The finer grid is not drawn on
the sheet.

Before September 2026 an element's own text did not snap at all, so most labels
in older projects sit off the grid. The first drag of such a label pulls it
onto the text grid, by at most half a step.

---

## 3. Drawing a shape

While dragging out a rectangle or an ellipse:

| Hold | Result |
|---|---|
| *nothing* | corner to corner, snapped to the grid |
| **Shift** | a perfect square or circle — the longer side wins |
| **Ctrl** | drawn **from the centre** outwards, and off the grid |
| **Ctrl+Shift** | a centred square or circle |

Shift has no effect on lines, polygons or paths — only on rectangles and
ellipses.

With the **Arc** tool ([PR #1202](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1202)), **Shift** makes a true half circle and **Ctrl** only takes the
clicks off the grid — there is no centre-anchored arc. See
[Arcs and curved wires](drawing_arcs).

Whether the shape is centre-anchored is decided **at the first click**, not
re-checked while you drag. Letting go of Ctrl halfway through does not snap
the shape back to corner-anchored; that is deliberate, so a tired hand does
not undo a decision you already made.

---

## 4. Reshaping: resize, rotate, skew

Select a shape or an image and drag one of its handles.

| Handle | Hold | Result |
|---|---|---|
| Resize | **Ctrl** | resize symmetrically about the centre instead of the opposite corner |
| Resize | **Shift** | keep the proportions — for an image, its *original* aspect ratio, not a forced square |
| Resize corner (shapes) | **Alt** | detach that corner, turning a rectangle or ellipse into a polygon you can reshape freely. Edge handles ignore Alt |
| Rotate | **Shift** | snap the angle to 15° steps |
| Skew | **Shift** | snap the skew to 15° steps |
| Arc start/end | **Shift** | snap the arc angle to 15° steps |
| Arc middle (half arcs) | **Ctrl** | off the grid; no other modifier. The ends stay put — see [Arcs and curved wires](drawing_arcs) |
| Path node (node-edit mode) | **Alt** | give the node symmetric curve handles |
| Curve handle | **Alt** | break the symmetry, making it a corner instead of mirroring the opposite handle |

Ctrl frees handle dragging from the grid here as well, as everywhere else.

---

## 5. Selecting

| Action | Result |
|---|---|
| **Ctrl**+click an item or conductor | add it to, or remove it from, the selection |
| Drag on empty space | rubber-band select everything inside, including element texts |
| **Tab** / **Shift+Tab** | step to the next / previous item without a mouse |

### What the rectangle selects

A selection rectangle selects every item it overlaps, so drawn around a few
symbols it also catches the wires and the neighbours it crosses. The setting
**Selection rectangle selects:** (*Settings → Configure QElectroTech → General*,
tab **Mouse and input**, group **Selection**) chooses:

| Choice | Selects |
|---|---|
| **Everything it overlaps (as before)** (default) | every item the rectangle touches |
| **What lies wholly within it** | only items fully inside |
| **By direction: wholly within to the right, overlapped to the left** | drag to the right: items wholly inside. Drag to the left: items overlapped, the way many CAD programs do it |

A Ctrl + drag on an empty part of the sheet is not a selection at all: it draws a
free-hand outline that offers **Connect the selected terminals**, see
[Wiring tools](wiring_tools) §5. The symbol editor follows
the same setting. Added in #1729.

### Click the nearest of close symbols

A click takes the topmost symbol, even in an empty corner of its frame. Where
symbols stand close together, that is often the neighbour of the one you aimed
at. Tick **Where symbols overlap, click the one whose lines are nearest**
(*Settings → Configure QElectroTech → General → Mouse and input*, off by default)
to take the symbol whose lines are nearest the mouse.

* The frame shown while hovering, dragging and the right-click menu follow the
  same rule, so the frame shows what a click will take.
* With no other symbol near, a click anywhere inside a symbol still selects it.
* A selection rectangle works as before.
* Where the lines of two symbols lie on top of each other, or under the text of
  another symbol, the topmost is still taken.

### The selection filter

A symbol's texts get in the way when selecting: a rectangle, or a click near a
symbol, catches its label or terminal number by itself. The **selection filter**
chooses what a click, a rectangle and **Select All** pick. It is a button on the
status bar (it reads, for example, **Select: Everything**), also under **Edit → Selection →
Selection filter**:

| Choice | Picks |
|---|---|
| **Everything** (default) | as before |
| **Automatic: symbols with their texts** | everything except the texts of symbols, which belong to their symbol. A click on one picks and moves the symbol, and a double-click opens the symbol's properties. **Shift** still moves the text alone |
| **Symbols**, **Conductors**, **Free texts**, **Symbol texts** | that kind only |

* A click goes through the filter to what lies under it, and the right-click menu
  picks the same way.
* A rectangle and **Select All** select as
  before, and the filter then deselects what it leaves out, including the texts
  of symbols.
* Terminals and handles are not filtered, so drawing a wire from a terminal works
  in every mode.
* No key or modifier changes meaning. The choice is kept in your settings.

Added in #1778. To select every symbol of one kind, see
[Symbols already on the sheet](placed_symbols) §1.

---

## 6. Nudging with the arrow keys

With something selected and no text being edited:

| Keys | Moves by |
|---|---|
| Arrows | the movement grid — 10 units by default |
| **Ctrl**+arrows | the fine grid — 1 unit by default |
| **Alt**+arrows | nothing moves; adjusts the alignment of a selected text group (left, centre, right) |

Before [PR #1395](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1395)
(merged 2026-10-08) the two were the other way round: Alt+arrow was the fine
step and Ctrl+arrow aligned a text group. The swap makes Ctrl+arrow the fine
step in both the sheet editor and the element editor.

Both grids are configurable in **[Preferences → General](preferences)**,
separately from the grid the mouse snaps to.

A few **Ctrl**+arrow presses leave a symbol between grid points, which bends
its wires. **[Aligning items](aligning_items)** describes the command that
puts it back.

---

## 7. View and navigation

| Action | Result |
|---|---|
| mouse wheel | zoom in and out (default mouse mode) |
| **Ctrl**+mouse wheel | scroll up and down (default mouse mode); zoom in and out (trackpad/gesture mode) |
| **Ctrl**+**+** / **Ctrl**+**−** | zoom in and out |
| middle button drag | pan |
| **Ctrl**+wheel over the sheet tabs | switch sheet |

The zoom commands, trackpad mode and the *Centre on cursor* key are in
**[Finding your place on a sheet](navigating_folios)** §4.

---

## 8. Cancelling something you started

Once you have picked a tool — an element, a shape, a template, a paste — a
placement is in progress and follows your pointer until you finish it.

| Key | Result |
|---|---|
| **Left click** | place it |
| **Right click** | cancel. The sheet's own context menu is suppressed while a placement runs, which is why right-click cancels rather than opening a menu |
| **Escape** | cancel, from the moment the placement starts |

The **text** tool has no right-click branch of its own, but **Escape**
cancels it before you click, as it does every other placement.

---

## 9. In the element editor

The element editor follows the same **Ctrl = ignore the grid** rule when
dragging parts, text and handles, and the same **Shift = 15° steps** rule when
rotating. It keeps its own grid settings, separate from the diagram's.

---

## 10. Things that catch people out

- **Ctrl+click versus Ctrl+drag** do different jobs, as above.
- **Ctrl+Shift is reserved** by the sheet view; do not expect it to combine
  freely.
- **Shift on an element's text** is the only way to move a label without its
  element — there is no menu item for it.
- **Alt on a shape's corner is destructive in a useful way**: it converts the
  rectangle or ellipse into a polygon, and that conversion is a real change to
  the item, not a temporary view.

---

## See also

- **[Keyboard-only control](keyboard_control)** — driving QET without a mouse
- **[Preferences reference](preferences)** — the grid and movement settings
- **[Templates](templates)** — which are placed by dragging, and nothing else
- **[Aligning items](aligning_items)** — snap a selection back to the grid
- **[Grouping items](grouping_items)** — select and move several items as one
- **[Symbols already on the sheet](placed_symbols)** — select the same symbols, replace them
- **[Pictures on a sheet](pictures)** — the handles for resizing, rotating and skewing a picture
- **[3D mouse](3d_mouse)** — panning and zooming with a SpaceMouse
- **[Tips & Tricks](tips_and_tricks)** — faster drawing generally

> Checked against build `5e424a6f0` on 2026-12-25 (upstream master; by hand: the box **Where symbols overlap, click the one whose lines are nearest** is there and off by default; ctest `tst_picknearestsymbol` for what a click takes, run on the same files). Nothing else on the page re-checked.
> Earlier: checked against build `b5a15bfcc` on 2026-12-25 (upstream master; the text on close symbols is about an open pull request: tried on a build of that branch). Nothing else on the page re-checked.
> Earlier: checked against build `7d5728e20` on 2026-12-05 (by hand: a Ctrl drag on the sheet draws the outline and offers **Connect the selected terminals**; that it selects nothing is read from source, `diagramview.cpp`). The rest: checked against build `b49ce16c4` on 2026-11-27 (read from source).

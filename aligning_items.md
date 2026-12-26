# Aligning items: the grid, and lining items up

Wires in QElectroTech run straight when the terminals at both ends line up,
and terminals line up when their symbols sit on the grid. A symbol that is
even a few pixels off the grid gives a bent or stepped wire.

Symbols leave the grid more easily than you might think:

- **Ctrl+arrow** moves a selection by 1 pixel (see
  **[Mouse modifiers](mouse_modifiers)**, §6), so a few presses leave it
  between grid points. (Alt+arrow did this before
  [PR #1395](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1395).)
- **Ctrl while dragging** places freely, ignoring the grid.
- Projects made with older versions, or with a different grid setting, may
  already contain symbols off the grid.

In the example projects that ship with QElectroTech, 508 of 3,678 placed
symbols (14 %) are off the grid.

Until now nothing put them back: you had to drag each symbol by eye until it
happened to land on a grid point. This page covers the commands that do it for
you. They were proposed in
[discussion #1069](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions/1069)
and are built one pull request at a time.

| Command | What it does | Pull request |
|---|---|---|
| [Snap to grid](#snap-to-grid) | puts the selected items back on the grid | [#1073](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1073) |
| [Align](#align) left, centre, right, top, middle, bottom | lines the selected items up on one edge or one centre line | [#1087](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1087) |
| [Align to this item](#align-to-this-item) | lines the other selected items up on the one you right-click | [#2226](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2226) |
| [Distribute](#distribute) horizontally, vertically | puts equal spaces between three or more items | [#2227](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2227) |
| [Straighten branches](#straighten-branches-and-spread-them-evenly) | puts what is wired one below the other under its top symbol | [#2230](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2230) |
| [Spread branches evenly](#straighten-branches-and-spread-them-evenly) | puts equal distances between such branches | [#2230](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2230) |

All of them are merged. They are under **Edit ▸ Align**, except *Align to this
item*, which is in the right-click menu. The **Align** toolbar holds the others;
it is shown from the start, on a row of its own.

---

## Snap to grid

### Using it

1. Select the items to fix. **Ctrl+A** selects everything on the sheet,
   which is the quickest way to tidy a whole page.
2. Choose **Edit ▸ Align ▸ Align to grid**. The same command is in the right-click menu of the
   selection, and in command search (**Ctrl+Shift+M**, type "grille").

Each selected item moves to the nearest grid point, and the status bar says
what happened:

| Status bar | Meaning |
|---|---|
| *3 items put back on the grid* | 3 items were off the grid and have been moved |
| *The selection is already on the grid* | nothing needed moving; no undo step is added |
| *(1 locked object left in place)* | added when locked items were in the selection; they were not moved |

**One undo step** (Ctrl+Z) puts every item back where it was.

### Which items move, and to which grid

| Item | Snaps to |
|---|---|
| Symbols | the sheet grid, by the symbol's origin point: exactly where dragging it would have dropped it |
| Pictures | the sheet grid |
| Free texts | the text grid, the finer step set under **Display ▸ Text grid**, so a text you placed on a finer step is not pulled onto the coarser sheet grid |
| Shapes (lines, rectangles, ellipses, polygons) | the sheet grid, by the **top-left corner of the shape as drawn**: a rectangle's corner, the corner of an ellipse's box. The line thickness does not count |
| Locked items | not moved |
| Wires | follow their symbols, as they do when you drag |

Items already on the grid stay exactly where they are.

### Things worth knowing

- **Half a step rounds up.** A symbol exactly half a grid step off (5 px on
  the default 10 px grid) goes to the next grid point, so "back on the grid"
  is not always "back where it was before the nudge".
- **Holding Ctrl makes no difference.** Unlike dragging, where Ctrl means
  "ignore the grid", this command always snaps to the grid, so it still works
  if you give it a shortcut that includes Ctrl.
- **No default shortcut.** You can assign one under **Settings ▸ Customize... ▸ Shortcuts**; the command is listed
  in the *Diagram editors* group.
- **The grid is the sheet's own grid.** If you changed the grid size in the
  preferences, symbols snap to that size.
- **A symbol whose terminals are off the grid inside the symbol itself**
  still gives bent wires after snapping. That is a problem in the symbol, not
  its position; fix it in the **[element editor](element_editor)**.

---

## Align

### Using it

1. Select **two or more** items: symbols, pictures, free texts, shapes or groups.
2. Choose one of the six commands under **Edit ▸ Align**, the same submenu as **Align to grid** (Snap to grid, above). It is also in the right-click
   menu of the selection, and in command search (**Ctrl+Shift+M**, type
   "align" or "centre").

![The Align submenu: Align to grid, then Align left, Centre horizontally, Align right, then Align top, Centre vertically, Align bottom](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/align-submenu.png)

| Command | Lines the items up on |
|---|---|
| **Align left** | the left-most left edge |
| **Centre horizontally** | one vertical line, through the average of their centres |
| **Align right** | the right-most right edge |
| **Align top** | the top-most top edge |
| **Centre vertically** | one horizontal line, through the average of their centres |
| **Align bottom** | the bottom-most bottom edge |

Each of these commands, and *Align to grid*, has its own icon in the
menu, the right-click menu, command search and the shortcut bar
([PR #1153](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1153), merged 2026-09-29).

![Command search for 'align' and 'centre' in light and dark palettes, each Align command with its icon](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/align-icons-command-search.png)

With a single item selected the six commands are greyed out; only Snap to
grid is available. A single group counts as one item, however many things
are in it.

![Left: the steps of a grafcet knocked out of line, with bent wires. Right: the same steps after Centre horizontally, in one straight column with straight wires](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/align-centre-before-after.png)

The status bar says what happened:

| Status bar | Meaning |
|---|---|
| *4 items aligned* | 4 items moved |
| *The selection is already aligned, to the nearest grid step* | nothing needed moving (see "The grid wins" below); no undo step is added |
| *Select at least two unlocked elements, images, texts, shapes or groups* | fewer than two items could move, usually because the others are locked |
| *(1 locked object left in place)* | added when locked items were in the selection; they were not moved |

**One undo step** (Ctrl+Z) puts every item back where it was.

### What counts as an item's edges and centre

| Item | Edges | Centre |
|---|---|---|
| Symbol | its outline, **without** its texts (label, reference, information fields) | its **origin point**: the point it snaps to the grid by, which is where its wires usually leave. Centring symbols of different sizes therefore puts their wires on one straight line, not the middles of their drawings |
| Picture | the picture itself, without its caption | the middle of the picture |
| Free text | the text's box | the middle of the box |
| Group ([Grouping items](grouping_items)) | the box around all its members | the middle of that box |
| Shape (line, rectangle, ellipse, polygon) | the shape as drawn, without the line thickness | the middle of that box |
| Locked items | not moved | — |
| Wires | follow their symbols, as they do when you drag | — |

A **group moves as one piece**: every member moves by the same amount, so
the group keeps its shape.

### Things worth knowing

- **Items only move across the line.** *Align left* moves items left
  or right, never up or down; *Align top* never moves anything
  sideways.
- **The grid wins.** Every item lands on the grid its drag would have used:
  symbols, pictures and shapes on the sheet grid, free texts on the text grid. So
  aligning never takes a symbol off the grid. The price: two symbols whose
  left edges are at different distances from their origin points cannot
  both sit on the grid *and* on the same left edge, so one can end up as
  much as half a grid step (5 px on the default grid) off the line.
- **Half a step rounds up**, as with Snap to grid.
- **Holding Ctrl makes no difference**, as with Snap to grid.
- **No default shortcuts.** Assign your own under **Settings ▸ Customize... ▸ Shortcuts**, in the *Diagram editors* group.
- **No automatic wiring.** Lining a symbol up with a free terminal does not
  add a wire, unlike dropping it there with the mouse.

---

## Align to this item

The commands above line items up on the edge of the whole selection. Sometimes
one item is already where you want it, and the rest should come to it.

### Using it

1. Select **two or more** items.
2. **Right-click one of the selected items** (the one the others should line
   up on). The menu has an extra submenu, **Align to this item**, just above
   **Align**.
3. Choose **Align left**, **Centre horizontally**, **Align right**,
   **Align top**, **Centre vertically** or **Align bottom**.

![The right-click menu of a selection, with the submenu Align to this item above Align](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/align-to-item-menu.png)

The item you clicked **does not move**. Every other selected item moves, across
the line only, until its edge or centre meets the clicked item's. One undo step
(Ctrl+Z) puts them all back. Unlike the **Edit ▸ Align** commands it shows no
message in the status bar.

### Things worth knowing

- **A wire over a symbol does not get in the way.** If a wire runs across the
  symbol where you click, the symbol is still the one the others line up on. A
  click on one of a symbol's texts counts as a click on the symbol.
- **The submenu only appears when you right-click a selected item** and two or
  more items are selected.
- Edges, centres, groups, locked items and the grid are handled as under
  **[Align](#align)**: a symbol's centre is its origin point, a group moves as one
  piece, locked items stay where they are, and every item lands on the grid.
- **A locked item can be the one you click.** The others line up on it and it
  stays where it is, as locked items always do.
- **An item off the grid** that you click stays exactly where it is, and the
  others meet it exactly instead of snapping to the nearest grid point.
- The submenu is only in the right-click menu, and not in a menu opened from
  the keyboard (Menu key or Shift+F10), which has no click to say which item you mean. **Edit ▸ Align** keeps lining
  up on the edge of the whole selection.

---

## Distribute

### Using it

1. Select **three or more** items: symbols, pictures, free texts, shapes or groups.
2. Choose **Edit ▸ Align ▸ Distribute horizontally** or **Distribute vertically**.
   They are also in the right-click menu of the selection (under **Align**) and
   in command search (**Ctrl+Shift+M**, type "distribute").

The two items farthest apart stay where they are. The ones between them move
until the spaces are equal. With fewer than three items the two commands are
greyed out.

![Four fuses with uneven spaces, above; the same four after Distribute horizontally, below, evenly spaced with the outer two unmoved](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/distribute-before-after.png)

| Selection | The equal spaces are |
|---|---|
| Only symbols | the distances between their **origin points**, in whole grid steps |
| Anything else mixed in (pictures, texts, shapes, groups) | the **gaps between the edges** of the items |

The order you selected them in does not matter: items are spread in the order
they sit on the sheet, left to right, or top to bottom for **Distribute vertically**.

| Status bar | Meaning |
|---|---|
| *4 items spaced evenly* | the items moved |
| *…(the space did not divide evenly on the grid: some gaps are one step wider)* | see below |
| *Select at least three unlocked elements, images, texts, shapes or groups* | fewer than three items could move, usually because the others are locked |
| *The selection is already evenly spaced, or the outer two are too close together* | nothing moved; no undo step is added |
| *(1 locked object left in place)* | added when locked items were in the selection |

**One undo step** (Ctrl+Z) puts every item back.

### Things worth knowing

- **Symbols keep the first one's place on the grid.** On the grid, they stay on it
  (if the left-most symbol is off the grid, the others keep its offset). If the distance between the outer two is not a
  whole number of equal steps (for example 5 steps shared by 3 gaps), the extra
  steps go to the **first gaps**, one each, and the status bar says so. The
  gaps then differ by one grid step.
- **Mixed selections** land on the grid as close to their equal place as it
  allows, so their gaps can also differ by one step.
- **It refuses when there is no room**: if the outer two are closer than the
  items need, nothing moves.
- **Items that overlap** (one reaching past the last) cannot be spaced evenly:
  nothing moves.
- Items only move along the line: **Distribute horizontally** never moves
  anything up or down.
- Locked items stay where they are and are left out of the spacing; a group
  moves as one piece.
- **No default shortcut or icon.** Assign a shortcut under
  **Settings ▸ Customize... ▸ Shortcuts**, in the *Diagram editors* group.

---

## Straighten branches and spread them evenly

A **branch** is what is wired one below the other: a fuse, the contactor under
it and the motor under that. These two commands work on whole branches.
Select the symbols, or press **Ctrl+A** for the whole sheet.

![Four motor circuits: as drawn, with bent wires and uneven distances; after Straighten branches, each contactor and motor under its fuse; after Spread branches evenly, the four at equal distances over the sheet](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/align-branches.png)

### Straighten branches

**Edit ▸ Align ▸ Straighten branches** moves the lower symbols sideways until
they are under the highest one. In the picture the wires from the fuses still
have a step, because the poles of the contactor are wider apart than those of
the fuse.

* Nothing is moved if that would bend a straight wire or cover something. The
  status bar counts what was left as it is.

### Spread branches evenly

Select at least two branches and choose **Edit ▸ Align ▸ Spread branches
evenly…**. The new places are shown pale on the sheet. Then:

| Do this | Result |
|---|---|
| click once, or press **Enter** | spread over the whole sheet |
| hold and drag a horizontal line | spread along that line |
| **Esc** or right-click | nothing changes |

Nothing moves, and the status bar says why, when the branches do not fit, when
they would cover other symbols, texts or wires, or when they are wired to each
other across the sheet.

### Things worth knowing

* A branch with a locked symbol in it is left where it is, as a whole.
* A text, picture or shape in the selection goes along with the nearest branch.
* Each command is **one undo step**, and has no default shortcut. Assign one
  under **Settings ▸ Customize... ▸ Shortcuts**.

Added in PR [#2230](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2230).

---

## See also

- **[Grid size and element size](grid_and_element_size)** — the sheet grid,
  and why symbols are drawn to it
- **[Mouse modifiers](mouse_modifiers)** — what Ctrl, Shift and Alt change
  while you drag or nudge
- **[Grouping items](grouping_items)** — moving several items as one
- **[Drawing faster](drawing_faster)** — command search and other commands at
  the cursor

> Checked against build `d9e1d3c78` on 2026-12-27 (upstream master with #2283; *Straighten branches* and *Spread branches evenly* over the whole sheet, by hand on four motor circuits, and the **Align** toolbar. Spreading along a line, and what is refused, read from source). Nothing else on the page re-checked.
> Checked against build `7d5728e20` on 2026-12-05 (by hand): Settings > Customize... holds the Toolbars,
> Toolbar contents, Shortcut bar, Shortcuts and Mouse gestures tabs, and Settings > Configure QElectroTech
> only General, New project, Export and Printing. Only the menu routes were rechecked in this build.

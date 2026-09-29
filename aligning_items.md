# Aligning items: the grid, and lining items up

Wires in QElectroTech run straight when the terminals at both ends line up,
and terminals line up when their symbols sit on the grid. A symbol that is
even a few pixels off the grid gives a bent or stepped wire.

Symbols leave the grid more easily than you might think:

- **Alt+arrow** moves a selection by 1 pixel (see
  **[Mouse modifiers](mouse_modifiers)**, §6), so a few presses leave it
  between grid points.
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

Menu names are given in French, as QElectroTech shows them until the
translations are updated, with an English gloss in italics.

| Command | What it does | Pull request |
|---|---|---|
| [Snap to grid](#snap-to-grid) | puts the selected items back on the grid | [#1073](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1073) |
| [Align](#align) left, centre, right, top, middle, bottom | lines the selected items up on one edge or one centre line | [#1087](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1087) |
| Distribute, straighten wires | space items evenly, straighten the wires between them | planned in discussion #1069, not built yet |

Snap to grid and Align are both merged. Distribute and straighten wires are
still to come.

---

## Snap to grid

### Using it

1. Select the items to fix. **Ctrl+A** selects everything on the folio,
   which is the quickest way to tidy a whole page.
2. Choose **Édition ▸ Aligner ▸ Aligner sur la grille** (*Edit ▸ Align ▸
   Snap to grid*). The same command is in the right-click menu of the
   selection, and in command search (**Ctrl+Shift+M**, type "grille").

Each selected item moves to the nearest grid point, and the status bar says
what happened:

| Status bar | Meaning |
|---|---|
| *3 objet(s) remis sur la grille* | 3 items were off the grid and have been moved |
| *La sélection est déjà sur la grille* | nothing needed moving; no undo step is added |
| *(1 objet(s) verrouillé(s) laissé(s) en place)* | added when locked items were in the selection; they were not moved |

**One undo step** (Ctrl+Z) puts every item back where it was.

### Which items move, and to which grid

> **Status: pending.** The shape changes in this section describe
> [PR #1152](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1152),
> not yet merged. Until it lands, shapes are left out: a selection of
> shapes only greys the commands out, and a shape outside a group is not
> moved. This notice will come out once it merges.

| Item | Snaps to |
|---|---|
| Symbols | the folio grid, by the symbol's origin point: exactly where dragging it would have dropped it |
| Pictures | the folio grid |
| Free texts | the text grid, the finer step set under **Affichage ▸ Grille des textes** (*View ▸ Text grid*), so a text you placed on a finer step is not pulled onto the coarser folio grid |
| Shapes (lines, rectangles, ellipses, polygons) | the folio grid, by the **top-left corner of the shape as drawn**: a rectangle's corner, the corner of an ellipse's box. The line thickness does not count |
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
- **No default shortcut.** You can assign one under **Configurer
  QElectroTech ▸ Raccourcis** (*Settings ▸ Shortcuts*); the command is listed
  in the *Éditeur de schémas* group.
- **The grid is the folio's own grid.** If you changed the grid size in the
  preferences, symbols snap to that size.
- **A symbol whose terminals are off the grid inside the symbol itself**
  still gives bent wires after snapping. That is a problem in the symbol, not
  its position; fix it in the **[element editor](element_editor)**.

---

## Align

> **Status: pending.** The shape changes in this section, and "a single
> group counts as one item", describe
> [PR #1152](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1152),
> not yet merged. Until it lands, shapes are left out: a selection of
> shapes only greys the commands out, and a shape outside a group is not
> moved. This notice will come out once it merges.

### Using it

1. Select **two or more** items: symbols, pictures, free texts, shapes or groups.
2. Choose one of the six commands under **Édition ▸ Aligner** (*Edit ▸
   Align*), the same submenu as Snap to grid. It is also in the right-click
   menu of the selection, and in command search (**Ctrl+Shift+M**, type
   "aligner" or "centrer").

![The Aligner submenu: Aligner sur la grille, then Aligner à gauche, Centrer horizontalement, Aligner à droite, then Aligner en haut, Centrer verticalement, Aligner en bas](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/align-submenu.png)

| Command | *English* | Lines the items up on |
|---|---|---|
| Aligner à gauche | *Align left* | the left-most left edge |
| Centrer horizontalement | *Centre horizontally* | one vertical line, through the average of their centres |
| Aligner à droite | *Align right* | the right-most right edge |
| Aligner en haut | *Align top* | the top-most top edge |
| Centrer verticalement | *Centre vertically* | one horizontal line, through the average of their centres |
| Aligner en bas | *Align bottom* | the bottom-most bottom edge |

With a single item selected the six commands are greyed out; only Snap to
grid is available. A single group counts as one item, however many things
are in it.

![Left: the steps of a grafcet knocked out of line, with bent wires. Right: the same steps after Centrer horizontalement, in one straight column with straight wires](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/align-centre-before-after.png)

The status bar says what happened:

| Status bar | Meaning |
|---|---|
| *4 objet(s) aligné(s)* | 4 items moved |
| *La sélection est déjà alignée, à la grille près* | nothing needed moving (see "The grid wins" below); no undo step is added |
| *Sélectionnez au moins deux éléments, images, textes, formes ou groupes non verrouillés* | fewer than two items could move, usually because the others are locked |
| *(1 objet(s) verrouillé(s) laissé(s) en place)* | added when locked items were in the selection; they were not moved |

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

- **Items only move across the line.** *Aligner à gauche* moves items left
  or right, never up or down; *Aligner en haut* never moves anything
  sideways.
- **The grid wins.** Every item lands on the grid its drag would have used:
  symbols, pictures and shapes on the folio grid, free texts on the text grid. So
  aligning never takes a symbol off the grid. The price: two symbols whose
  left edges are at different distances from their origin points cannot
  both sit on the grid *and* on the same left edge, so one can end up as
  much as half a grid step (5 px on the default grid) off the line.
- **Half a step rounds up**, as with Snap to grid.
- **Holding Ctrl makes no difference**, as with Snap to grid.
- **No default shortcuts.** Assign your own under **Configurer
  QElectroTech ▸ Raccourcis** (*Settings ▸ Shortcuts*), in the *Éditeur de
  schémas* group.
- **No automatic wiring.** Lining a symbol up with a free terminal does not
  add a wire, unlike dropping it there with the mouse.

---

## See also

- **[Grid size and element size](grid_and_element_size)** — the folio grid,
  and why symbols are drawn to it
- **[Mouse modifiers](mouse_modifiers)** — what Ctrl, Shift and Alt change
  while you drag or nudge
- **[Grouping items](grouping_items)** — moving several items as one
- **[Drawing faster](drawing_faster)** — command search and other commands at
  the cursor

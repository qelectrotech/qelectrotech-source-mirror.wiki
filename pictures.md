# Pictures on a sheet

A sheet can carry pictures alongside the drawing: a photo of the cabinet, a
supplier's logo, a screenshot of an HMI page. QElectroTech copies the picture
**into the project file**, so the project stays complete when it is moved or
sent on; nothing points back to the file you picked.

This page covers inserting a picture (from a dialog or by dropping files), the
handles, cropping on the sheet, the properties panel, the picture's own
right-click menu, and what it costs in the saved file.

---

## 1. Inserting a picture

1. Click **Add a picture** on the **Add**
   toolbar. The same command is in **Edit ▸ Add** and
   in the **Add** submenu of the sheet's right-click menu.
2. Pick a file: PNG, JPEG, BMP or SVG.
3. Click on the sheet where the picture should go.

A picture is an ordinary sheet item: it moves, copies, pastes, snaps to the
sheet grid and undoes like everything else.

### Starting where the last picture came from

**Add a picture**, **Add a PDF** and **Replace the image...** open in the
pictures folder (or the documents folder, for a PDF) every time, so adding a
second file means navigating back to where the first one was. Tick **Remember the
last folder a file was picked from** (*Settings → Configure QElectroTech →
General*, tab **Editor**; off by default) and each dialog starts where its last
file came from. Pictures and PDFs keep a folder of their own, so neither starts
in the other's. A folder that no longer exists sends the dialog back to the
standard one. Saving and exporting are not affected, and nothing is written to
the project file. Added in #1954.

### Dropping picture files from the file manager

Picture files (`.png`, `.jpg`, `.jpeg`, `.bmp`, `.svg`) dragged from the file
manager onto a sheet are added there, with no dialog:

| You drop | It lands |
|---|---|
| **One picture** | centred on the point where you let go, and kept inside the sheet's frame. A picture too large for the sheet is scaled down, keeping its proportions, until it leaves 20 % of the drawing area free on every side |
| **Several pictures** | side by side in a roughly square grid over that same area: 2 in a row, 4 as 2 × 2, 5 or 6 in rows of 3. Each is shrunk into its cell with its proportions kept; a small picture is never enlarged |

- **One Ctrl+Z removes every picture of a drop.** The undo entry is *Add an
  image*, or *Add 3 images* for a drop of three.
- **Files that cannot be used are listed once**, in an *Images not added*
  message, after the others have been placed: *not a file*, *the file is
  larger than 10 MB*, *the image has too many pixels*, or *unable to read the
  image*.
- **Other files are left alone.** A `.qet` project dropped on a sheet still
  opens as a project; a drop with no picture file in it adds nothing.
- **A read-only project refuses the drop.**

Until [PR #1416](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1416)
(merged 9 October 2026), a file dropped on a sheet had its path inserted as a
text.

### Size limits

Since the picture is copied into the project, a file is refused when it is
**larger than 10 MB**, or when its header announces **more than 64 megapixels**
(checked before any of it is loaded). The limits are the same for **Add a
picture**, a drop, and a script's `qet.addImage()`; before #1416 the **Add a
picture** dialog had none.

---

## 2. Resizing, rotating and skewing with the handles

A selected picture shows handles, in one of two modes. **Click the selected
picture** to switch between them; the tooltip names the mode the next click
gives.

| Mode | Drag | Modifier |
|---|---|---|
| **Resize** | a corner or an edge | **Shift** keeps the proportions, **Ctrl** resizes from the centre |
| **Rotate / skew** | a corner to rotate, an edge to skew | **Shift** snaps to 15° steps |
| **Rotate / skew** | the red dot | moves the centre of rotation |

While the pointer is over a selected picture, the status bar lists the same
gestures for the current mode.

**Escape cancels a handle drag.** Press Escape while still holding the mouse
button on a handle (resize, rotate, skew or the red dot): the picture goes back
to how it was when you pressed, stays selected, and no undo step is recorded.
A plain Escape with no drag going on still clears the selection, as anywhere
else on the sheet.

**Space turns a picture**, alone or with the rest of a selection, like any
other item (**Edit ▸ Rotate**). The angle is saved with the project; until
[PR #1413](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1413)
(merged 9 October 2026) a picture turned with Space came back unrotated when
the project was reopened. Turned together with other items, a picture swings
around the selection's centre by its centre of rotation (the red dot).

---

## 3. Cropping on the sheet

**Double-click a picture**, or right-click it and pick **Crop on the folio**, to
crop it where it stands:

![A picture in crop mode: the whole original is shown, dimmed outside the kept region, with L-shaped bars at the corners and short bars in the middle of each side](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/pictures-crop-on-folio.png)

- The **whole original** is shown, dimmed outside the region that will be kept.
- **Crop bars** move the edges: an L at each corner moves two edges, a short
  bar in the middle of a side moves that side.
- **Dragging inside the frame** moves the crop window over the original,
  keeping its size.
- **Enter, a double-click, or a click elsewhere** applies the crop. The kept
  region stays exactly where it was on the sheet, and the whole crop is one
  undo step.
- **Escape** drops the crop and leaves the picture as it was, with no undo
  step.
- A rotated, scaled or skewed picture is cropped along its own sides.

The status bar spells the keys out while cropping: *Crop: drag the handles or
the frame -- Enter, double-click or click elsewhere: apply; Escape: cancel*.

A crop is never final: the original stays in the project (see
[§6](#6-in-the-project-file)). Cropping again starts from the current crop
with the whole original around it, and **Reset crop** in the right-click menu
shows the whole picture again. The **Crop...** dialog is still there for
typing a crop in numbers.

Deleting or cutting a picture while it is being cropped applies the crop
first, as its own undo step; an undo or redo that changes or removes that
picture ends the crop without applying it.

> **Double-click no longer opens the properties.** Until
> [PR #1432](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1432)
> (merged 11 October 2026) double-clicking a picture opened its properties
> dialog. That is now **Properties...** at the bottom of the picture's
> right-click menu; the **Selection properties** panel shows the same fields
> without any click.

---

## 4. The properties panel

Select a picture and the **Selection properties** panel shows:

| Field | Does |
|---|---|
| **Width** / **Height** | size as a percentage of the source image. The lock between them keeps the proportions; click it to size each on its own |
| **Restore proportions** | makes the height percentage match the width again, undoing a stretch |
| **Angle** | rotation, in degrees |
| **X skew** / **Y skew** | skew, in degrees |
| **Label** | a caption under the picture — see below |
| **Lock Position** | stops the picture from being moved |
| **Adapt the picture to the dark theme** | off by default — see below |

### The label

Text typed in **Label** is drawn centred under the picture. It belongs to
the picture: it moves, copies, rotates and prints with it, and clicking the
label selects the picture. It stays at normal sheet text size however large or
small the picture is scaled, using the font set for sheet texts in the
preferences. Leave the field empty to remove the label.

Before the label existed, the only way to caption a picture was a separate free
text, which had to be selected together with the picture every time either was
moved.

There is no per-label font, colour or position.

### Pictures in the dark theme

When the sheets are drawn dark, QElectroTech inverts the lightness of the
drawing so black lines become light. **Pictures are left out of that by
default**: a photo or a logo keeps its own colours on a dark sheet, exactly as
on a light one. This holds for pictures in projects made before the option
existed too.

Tick **Adapt the picture to the dark theme** for a picture that should follow
the drawing instead, such as a black-on-white scan of a schematic. It only
changes what the screen shows: the stored picture, exports and printouts are
the same either way. It is saved with the picture
(`adapt_to_dark_theme="true"`) and can be undone like any other property
change.

Until [PR #1349](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1349)
(merged 7 October 2026), every picture was inverted along with the drawing.

---

## 5. The right-click menu

Right-click a picture for its own commands, above the usual sheet ones:

![The picture's own right-click commands, from Replace the image... to Properties...; Reset crop is greyed out because the picture is not cropped](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/pictures-context-menu.png)

| Command | Does |
|---|---|
| **Replace the image...** | swaps in another file, keeping position, scale and rotation; any crop or transparent colours are cleared |
| **Save image as...** | writes the picture as it looks on the sheet, crop and transparency applied, to PNG, JPEG, BMP or SVG |
| **Save original image as...** | writes the picture as it was inserted, before any crop or transparency |
| **Transparent color...** | picks one or more colours to make see-through, each with a tolerance — for a logo on a white background, say |
| **Crop on the folio** | crops on the sheet with the mouse — see [§3](#3-cropping-on-the-sheet) |
| **Crop...** | keeps only a rectangle of the picture, typed in a dialog |
| **Reset crop** | shows the whole original again; greyed out when the picture is not cropped |
| **Horizontal mirror** / **Vertical mirror** | flips the picture |
| **Restore proportions** | as in the properties panel |
| **Properties...** | the picture's properties in a dialog (what double-click used to do) |

Crop and transparency do not destroy the original: it stays in the project, so
either can be changed again later, and **Save original image as...**
gets it back. JPEG and BMP cannot hold transparency; QElectroTech warns before
saving a see-through picture to one of them.

---

## 6. In the project file

Each picture is an `<image>` element in its sheet's `<images>` block (see
**[Project XML](project_diagram_child_images)**):

| Part | Holds |
|---|---|
| text content | the picture as displayed, PNG, base64-encoded |
| `x`, `y`, `z` | position and stacking order |
| `rotation`, `size` | angle and scale, as older versions read them |
| `is_movable` | `0` when the position is locked |
| `uuid` | the picture's permanent id |
| `label` | the label, only when one is set |
| `adapt_to_dark_theme` | `true` when the picture follows the dark theme, absent otherwise |
| `<transform>` | separate X/Y scale, skew and rotation centre, only when needed |
| `<crop>`, `<transparent_colors>` | the crop rectangle and keyed colours, only when used |
| `<image_base>` | the untouched original, only when the picture is cropped or keyed |

Things that follow from this:

- **Pictures are always stored as PNG.** A JPEG photo becomes a PNG inside the
  project, which is often several times larger than the JPEG was. Scale a large
  photo down before inserting it if file size matters.
- **In a `.qetz`, each picture is a separate image file** (`images/<sha256>.png`),
  stored once even if it is placed several times, instead of base64 text, so
  projects with large pictures open about 3× faster (PR #1470). The pictures of
  one sheet are decoded in parallel (PR #1477). See **[Project files](project_files)**.
- **A cropped or keyed picture is stored twice**, displayed and original.
- **Older versions open these projects.** They read the picture, position,
  rotation and scale, and ignore the label, the uuid and the rest; saving from
  an older version drops them.
- **Saving is quick even with many pictures.** Each picture's PNG is encoded
  once and reused on every later save until the picture changes.

A picture also appears in the project database's `image` table and in
`drawing_item_view` — see **[The project database](project_database)**.

---

## 7. Limitations

| Limitation | Detail |
|---|---|
| DXF export | pictures become outline boxes: see **[DXF import & export](dxf)** |
| Label styling | the label uses the sheet text font; no per-label font, colour or position |
| Large photos in SVG | an SVG export stores every picture at full resolution unless **SVG: smaller pictures** is ticked — see **[Printing and exporting](printing_and_export)** |
| Pictures inside symbols | a picture drawn in the symbol editor is part of the symbol, not of the sheet: see **[Using the element editor](element_editor)** section 12b |
| No link to the source file | changing the file on disk does not update the project; use **Replace the image...** |

---

## See also

- **[Using the element editor](element_editor)** — a picture inside a symbol (section 12b)
- **[Mouse modifiers](mouse_modifiers)** — Shift, Ctrl and Alt while dragging
- **[Aligning items](aligning_items)** — putting pictures back on the grid
- **[Grouping items](grouping_items)** — keeping a picture with the symbols or
  texts it belongs to
- **[Showing and hiding kinds of items](showing_and_hiding_items)** — hiding
  every picture for a while (*Display ▸ Display ▸ Pictures*)
- **[Printing and exporting](printing_and_export)** — what reaches paper and PDF
- **[The project database](project_database)** — the `image` table

> Checked against build `b49ce16c4` on 2026-11-27 (read from source: the labels, menus and defaults in the sections added on 2026-11-27, checked against that build's source; not run).

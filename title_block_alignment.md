# Title block alignment: inside, outside, left, centred or right

A title block template can say where the title block sits against the edge of the
sheet. By default it is drawn along the bottom edge, **outside** the drawing area,
with its top edge on that boundary. The alignment setting of a template moves it
inside the drawing area and, for a narrower title block, to the left, the centre
or the right. Nothing changes for existing templates and projects.

The template format is on [Title block templates](title_blocks).

---

## 1. Setting the alignment

In the **title block template editor**, open the dialog that sets the template's
total width: right-click the preview and choose **Change this preview width**, or
double-click the **Total width: ...px** cell at the top of the preview. The dialog
(**Change the width**) has the **Width:** box and an **Alignment:** list:

| Alignment | Meaning |
|---|---|
| **Top** (default) | the template's top edge is on the edge of the drawing area: the title block is drawn below the sheet, outside it |
| **Top Left**, **Top Center**, **Top Right** | the same, and a template narrower than the sheet is placed at the left, in the centre or at the right |
| **Bottom** | the template's bottom edge is on the bottom edge of the sheet: the title block is drawn **inside** the drawing area |
| **Bottom Left**, **Bottom Center**, **Bottom Right** | the same, placed at the left, the centre or the right |

![The Change the width dialog with the Alignment list set to Bottom Right](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/title-block-alignment-dialog.png)

Hover the list for its tip: *Indicate which side of the title border template
should be aligned with the edge of the workspace.* The change is an undo step in
the editor.

**The horizontal part (left, centre, right) only matters when the columns have
absolute widths.** With relative widths the title block takes all the available
space, so there is nothing to place.

The alignment is saved in the template file, as an `align` attribute on its
`<grid>` element, for example `align="bottom|left"`. Nothing is written for the
default, **Top**.

Same sheet, same template, narrower than the sheet. With the default alignment the title block sits below the sheet, at the left:

![A folio with the title block below the sheet at the left (alignment Top)](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/title-block-alignment-top-left.png)

With **Bottom Right** it is drawn inside the drawing area, in the bottom right corner:

![The same folio with the title block inside the sheet at the bottom right (alignment Bottom Right)](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/title-block-alignment-bottom-right.png)

Added in #1740.

---

## 2. The sheet size follows the alignment

When you choose a sheet format, the size of the drawing area used to count the
title block in every case: the sheet height was reduced by the height of the title
block. For a title block aligned to the bottom edge, which is drawn inside the
drawing area, that made the sheet smaller than the chosen format and lost its
original aspect ratio.

The size now accounts for the alignment: **the sheet size is no longer reduced when
the title block is drawn within the drawing area.** Projects and templates with the
default alignment are unchanged; the difference shows only with a title block
aligned to the bottom.

Added in #1793.

---

## See also

* [Title block templates](title_blocks)
* [Printing and exporting](printing_and_export)
* [Symbol texts](symbol_texts) §5 for formatting a template's cells in bulk

> Checked against build `b49ce16c4` on 2026-11-27 (by hand: the screenshots and menu paths in the sections added on 2026-11-27 were taken on that build; the other details of those sections read from source).

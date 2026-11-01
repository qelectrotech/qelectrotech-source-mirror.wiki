# Symbol texts: placing, sizing and formatting

How to control where the texts of a symbol (its label, notes and other dynamic
texts) sit, how big their boxes are, and how to format texts in bulk.

| Task | Section |
|---|---|
| Put a symbol's label and notes in one block at one of nine points | [1](#1-place-symbol-texts) |
| The same from a script | [2](#2-from-a-script) |
| Give a text a fixed width or height | [3](#3-width-and-height-fixed-or-free) |
| Copy one symbol's text styling onto others | [4](#4-text-format-painter) |
| Format the cells of a title block in bulk | [5](#5-title-block-cells-in-bulk) |
| Use a Russian GOST ESKD title block | [6](#6-gost-eskd-title-blocks) |
| Show the target folio's title in a folio report | [7](#7-the-target-folios-title-t) |

---

## 1. Place symbol texts

*Edit → Place symbol texts* takes the selected symbols and places the **label
and the notes as one block beside each symbol**, at one of nine points around
its drawing: top-left, top, top-right, left, centre, right, bottom-left,
bottom, bottom-right. The command's icon shows the point currently chosen; the
button's drop-down offers the nine points as a small grid. The whole
placement is **one undo step**.

Alignment inside the block follows the side: left of the symbol the lines are
aligned right, right of it they are aligned left, anywhere else they are
centred. Corner points keep the texts level with the symbol's body.

The command has a shortcut entry (*Diagram editors*), with no key assigned by
default.

---

## 2. From a script

```javascript
// symbols on folio 0, label and notes to the right of each
qet.placeElementTexts(0, uuids, "right");
```

`where` is one of `top-left`, `top`, `top-right`, `left`, `center`, `right`,
`bottom-left`, `bottom`, `bottom-right`. It returns `true` when at least one
symbol's texts were placed, in one undo step. All the symbols must be on the
folio given. In a read-only project it logs a message and does nothing. See
[Scripting](scripting).

---

## 3. Width and height, fixed or free

In a symbol's text properties, **Width** and **Height** each have a tick box.

| Setting | Ticked | Not ticked |
|---|---|---|
| **Width fixed** | The field keeps the width in the row above and the text wraps inside it. | The field is as wide as the text; the value only shows the size it has now. |
| **Height fixed** | The field keeps the height above and lines that do not fit are cut off. | The field is as high as the text. |

A text kept at a fixed width is **outlined and clicked only where it is
written**, not over its whole box.

Text groups keep the point they are aligned on, so a group that grows or
shrinks stays anchored where you set it.

---

## 4. Text format painter

Select a symbol, use **Copy text format**, then select other symbols and use
**Apply text format**. The styling and layout of the texts are carried over; the
texts themselves are not changed. The status bar confirms each step.

---

## 5. Title block cells in bulk

In the title block template editor, *Format text of cells...* opens **Format
title block cells**. Only the properties you tick are changed; alignment
applies to the whole cell.

| Control | Choices |
|---|---|
| **Apply to** | *Selected cells* or *All text cells* |
| **Text** | *Captions and values*, *Captions only*, *Values only* |
| Font | **Font family**, **Font size** (via *Choose font...*), **Bold** and **Italic** each *Unchanged* / *On* / *Off* |
| Colour | **Text colour** (via *Choose colour...*), **Opacity** |
| **Horizontal alignment** | *Left*, *Centre*, *Right* |

See [Title blocks](title_blocks).

---

## 6. GOST ESKD title blocks

The title block collection includes templates for the Russian standard
GOST 2.104: `ESKD_Form1`, `ESKD_Form2a` and `ESKD_Form2_text`. Choose one like
any other template in the folio's properties.

---

## 7. The target folio's title: `%T`

In a folio report's text, `%T` is replaced by the **title of the folio the
report points to**. It is replaced last, so a title such as `Schema %c` stays
as typed and its own variables are not expanded. `%T` is recognised on its
own only, not as the start of a longer word. Element information also works in
composite texts. See [Variables](variables) and [Linking wires across
pages](folio_links).

---

## See also

* [Using the element editor](element_editor)
* [Title blocks](title_blocks)
* [Drawing aids](drawing_aids)

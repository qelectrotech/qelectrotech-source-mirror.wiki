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
| Set a text's anchor point with the alignment dialog | [7a](#7a-the-alignment-dialog) |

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
texts themselves are not changed. The same two commands also copy the format of
shapes, cables, free texts and dimensions, and can carry terminal-name styling
(off by default): see [Drawing aids](drawing_aids) §9.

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

## 7a. The alignment dialog

The grid of nine points that sets where a text is anchored opens from the **Alignment** row of a symbol's **Texts** tab or of the **Selection properties** panel, and from the **Alignment** button of a text, a text field or a terminal in the symbol editor.

* It opens just below what opened it, or above it when there is no room below.
* **A point applies as soon as you pick it**, and the dialog stays open. In the symbol editor and in the Selection properties panel the text moves at once, so you can try each point. In a symbol's properties dialog it moves when you press **Apply**, like the other fields.
* The button is **Close** (it was OK). Close, Esc and the title-bar close button all keep the last point picked. The points tried in one opening are one undo step.
* The arrow keys start from the point that is checked.

The **Composite text** dialog of the Texts tab and of the symbol editor opens under its button in the same way and keeps its size. Only **OK** saves the text; Cancel and the close button discard it.

Added in #1972, #1980 and #2017.

---

## 8. Keep texts clear of wires

A text that sits on top of a wire is hard to read, and moving texts one by one is
slow. **Edit → Texts → Keep texts clear of wires...** finds the symbol texts and
free texts that lie on a wire and moves each to the nearest free spot. The dialog
(*Keep texts clear of wires*) has:

| Field | Meaning | Default |
|---|---|---|
| **Look at** | *Selected texts and symbols* or *This folio*. The first is offered only when something is selected | the selection if there is one, else the folio |
| **Gap to keep** | the gap left between a text's box and a wire | 4 |
| **Move a text at most** | a text is never moved further than this | 30 |
| **Direction** | *Shortest way*, *Sideways only* or *Up or down only* | *Shortest way* |

The dialog says how many texts **would** move (for example "3 text(s) would move")
and how many more sit on a wire with no free place within reach. **Move texts**
does it, as **one undo step**; it is greyed out when nothing would move. A second
run moves nothing.

The texts of wires, and texts inside a text group, stay where they are. The
command has no default shortcut. From a script:

```javascript
// folio 0, keep a gap of 4, move a text at most 30; returns how many moved
var moved = qet.clearTextsFromWires(0, 4, 30);
```

Idea from #1650. Added in #1700.

---

## 9. Dragging symbol texts

Since 0.100, dragging a symbol's label moves the whole symbol unless you hold
**Shift**. To get the older behaviour back, tick **Drag symbol texts without
holding Shift** (*Settings → Configure QElectroTech → General*, tab **Mouse and
input**, group **Drawing and moving**; off by default):

| | Setting off | Setting on |
|---|---|---|
| plain drag on a symbol's text | moves the symbol | moves the text |
| **Shift** + drag | moves the text | moves the symbol |
| plain click | selects the symbol | selects the text, so **Space** turns the text instead of the symbol |

The hover tip and the status bar hint during a drag say which key does what.
Text groups already move without Shift. See [Mouse modifiers](mouse_modifiers) §2.

Added in #1726 (issue #1576).

---

## 10. Upright texts

With **Upright symbol texts read from bottom to top** ticked (see
[Drawing aids](drawing_aids) §10), a text on a turned symbol is drawn the other
way round so it never reads top to bottom. Two cases still came out wrong and
are fixed: a text that changed size, or a text added to a symbol already turned,
which is what happens when a sheet is opened (seen on a sheet with 45 turned
folio reports). Added in #1713.

---

## 11. The rich text editor

Free texts open the **Edit text** dialog, with a **Rich Text** tab and a
**Source** tab. Pasting from a web page or a PDF used to bring stubborn blue
links, dark backgrounds, headings that do not scale and, sometimes, an empty
paste. Now:

* **Simplify Rich Text** unwraps headings and external hyperlinks into plain
  paragraphs, strips dark backgrounds and no longer leaves an empty paste.
* **Font size** scales every text block of the text.
* Applying a colour, or **Default project font**, strips the blue link styling so
  the text is uniformly coloured.
* A **Font family** box is on the editor's toolbar.
* **Text Color** and **Text Background Color** show a solid swatch and a quick
  palette in their drop-down, with **No background color** and **More colors...**.
* **Default project font** works again without freezing the editor when it
  unifies the formatting.
* The text field placing tool shows a small badge on the cursor, and **Esc**
  cancels the text creation cleanly.

Added in #1797.

### The toolbar, button by button

Select a free text and click **Advanced Editor** in **Selection properties**
to open **Edit text**. Once a text has formatting, its content, size and font
can only be changed here: the properties panel says so.

| Control | Key | What it does |
|---|---|---|
| **Font family**, **Font size** | | for the selected text |
| **Default project font** | | puts the selection back in the project's text font |
| **Bold**, **Italic**, **Underline** | Ctrl+B, Ctrl+I, Ctrl+U | |
| **Left Align**, **Center**, **Right Align** | | the paragraph's alignment |
| **Superscript**, **Subscript** | | raise or lower the selected characters, for `m²` or `U₁` |
| **Insert link** | | asks for a **Title** and a **URL** (*Insert Link*) |
| **Text Color**, **Text Background Color** | | see above |
| **Simplify Rich Text** | | when ticked, keeps only simple formatting, as above |

The keys can be changed in *Settings → Customize... → Shortcuts*, category
**Text editor**. The **Source** tab shows the text as HTML; its right-click
menu has **Insert HTML entity** (`&amp;`, `&nbsp;`, `&lt;`, `&gt;`, `&copy;`,
`&reg;`). **OK** applies the text, **Cancel** leaves it as it was. The editor's
code also has **Justify** and **Insert Image**, but both are hidden in this
version.

---

## See also

* [Using the element editor](element_editor)
* [Title blocks](title_blocks)
* [Drawing aids](drawing_aids)
* [Symbols already on the sheet](placed_symbols)
> Checked against build `7d5728e20` on 2026-12-05 (by hand): §4 is now a pointer to [Drawing aids](drawing_aids) §9; the Edit → Texts commands were opened, the rest is from the program source.
> The toolbar of the rich text editor: checked by hand on build `7d5728e20` on 2026-12-05 (a free text opened in **Edit text**, toolbar and the Source tab's right-click menu seen); keys read from source, `richtexteditor.cpp`.
> Earlier sections: the alignment dialog section was read from the source of build `3a06a1c6d` on 2026-12-01 (the Close button and the OK-only composite text dialog confirmed in the source); the rest was checked against build `b49ce16c4` on 2026-11-27.

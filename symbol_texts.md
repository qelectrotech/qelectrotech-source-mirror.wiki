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

## 1a. The designation left of or above the symbol (IEC 61082-1, 7.1.6.1)

IEC 61082-1 (7.1.6.1) puts the designation of a symbol **to its left** on a
vertical line and **above it** on a horizontal line. It never goes on the
right: that side is kept for mechanical links and cross references. About half
of the library symbols come with their label field on the right. Two tools
help, and both are off until you switch them on:

| Tool | Where | What it does |
|---|---|---|
| **Put the designation of a placed symbol on its left, or above it (IEC 61082-1, 7.1.6.1)** | *Project properties → General* | A symbol placed with its designation on the wrong side has its texts placed left of it, or above it. |
| **Designation side** check | *Project properties → General → Checks*, then *Project → Check project* | Lists the symbols already drawn with their designation on the wrong side. |

![Project properties, General page: Put the designation of a placed symbol on its left, or above it (IEC 61082-1, 7.1.6.1), ticked](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/symbol-texts-designation-side-setting.png)

### Which line a symbol is on

QElectroTech reads it from the symbol's terminals, as they face on the folio:

| Terminals | Line | Designation goes |
|---|---|---|
| all up or down (north, south) | vertical | to the left, centred on the body |
| all left or right (east, west) | horizontal | above, centred |
| both ways, or none | none | nothing is checked or moved |

A coil turned a quarter (Space while placing) has its terminals left and right,
so it is on a horizontal line.

### What counts as the designation

Each text of the symbol that shows its label, in a text group or not: the
**label** field, or a composite text with `%{label}`, `%{structure_id}` or
`%{structure_id_full}`.
A text hidden only by *View › Show* still counts. A folio report has no
designation here, because its text says where its other end is.

A designation is on the **wrong side** when it stands level with the body of
the symbol and starts past its middle: its left edge right of the middle on a
vertical line, its top below the middle on a horizontal one. A designation
above a vertical symbol is not
reported.

### Placing

With the setting ticked, placing works as follows:

1. Place a symbol: drop it from the collections and click, drag to drop a
   copy on each line the drag crosses, or place the parts of a device type
   (*One by one* or *All side by side* in the *Parts of …* question).
2. If its designation is on the wrong side, its texts are placed with the code
   of *Place symbol texts* (section 1):
   - left of the symbol on a vertical line, its lines aligned right;
   - above it, centred, on a horizontal line.
3. A longer label later grows away from the symbol, not into it.

The texts move as one block, the label with its notes, as *Place symbol texts*
does. The move is part of the same undo step as the placing: one *Undo* takes
the symbol away.

An empty label counts too, by where its box stands. A symbol numbered or named
after placing then fills its label in on the right side.

Below, K1 was placed before the setting was ticked; K2 and K3 after, K3 turned
a quarter:

![Three coils: K1 with its designation on its right, placed before the setting was ticked; K2 with its designation on its left; K3 on a horizontal line with its designation above](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/symbol-texts-designation-side-placed.png)

Symbols already on the folios do not move, and the library files do not
change. To fix symbols already drawn, run the check, then select them and use
*Place symbol texts* (left, or top).

### The check

Tick **Designation side** among the checks of *Project properties → General*,
or right-click the check in the Check panel and choose **Switch this check on
for this project**. It is off in every project until then, at both drawing
scales. *Project → Check project* then lists each symbol on the wrong side:

![The Check panel: Designation side (1), K1: designation to the right of a symbol on a vertical line](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/symbol-texts-designation-side-check.png)

A symbol whose designation has no label of its own, written only with
`%{structure_id}`, is named by the text it shows.

### In the project file

The setting is saved as `<designation_side on_placing="left_or_above"/>`, and
the check as `DesignationSide` in the `check_rules_on` property. Each is
written only when it is on, in `.qet`, `.qetz` and `.qetdb`. A project that
uses neither is saved as before.

### Limits

- Only placing moves the designation: dropping from the collections, the
  copies dropped along a drag, and the parts of a device type. Paste,
  *Replace the symbols...* and the scripting `addElement()` do not, and neither
  does turning a symbol after it is placed: the check finds it.
- While *View › Show* hides the symbol texts, placing moves nothing:
  *Place symbol texts* would move the other texts without the designation.
- A contact whose cross reference sits "by alignment", and whose label has
  neither top nor bottom alignment, gets the cross reference between the label
  and the symbol. Library labels are top-aligned, and the placement keeps that.

Added in #2123.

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

Both commands are on the **Tools** toolbar (the main toolbar), two brush
buttons right after **Duplicate**; they are also in *Edit → Texts*, with the keys
Ctrl+Alt+C and Ctrl+Alt+V.

![The Tools toolbar: New, Open, Save, Save as, Close, Print, Export to PDF, Undo, Redo, Cut, Copy, Paste, Duplicate, then the two brush buttons Copy text format and Apply text format, greyed out until a symbol is selected](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/textformat-toolbar.png)

The buttons are in the *default* toolbar. If you have changed what the
**Tools** toolbar holds (*Settings → Customize... → Toolbar contents*), yours
is kept as you left it and the two buttons do not appear on their own: add
**Copy text format** and **Apply text format** from *Available commands*, or
press **Default values** to get the original toolbar back (which also drops your
other changes to it). See [Customising QElectroTech](customising) §3.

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
> Checked against build `7e82f9b88` on 2026-12-19 (§4 toolbar buttons: seen by hand on that build's default main toolbar, the screenshot above is of it, both buttons grey with nothing selected; labels, shortcuts and the default toolbar list read from source, `qetdiagrameditor.cpp` and `diagramtoolbarsettings.cpp`; the kept-customised-toolbar behaviour and the Default values button were not run). Earlier: checked against build `057cad105` on 2026-12-09 (§1a, its changes of that day: ctest `tst_designationside`, 20 tests, among them a drag dropping copies, a designation in a text group and a label above a vertical symbol). Earlier: checked against build `9daebfce4` on 2026-12-08 (§1a by hand on that build: a library coil dropped with the setting off and on, turned with Space, Undo and Redo, Designation side switched on and Check project run; ctest `tst_designationside`, full suite 378/378). Earlier: checked against build `7d5728e20` on 2026-12-05 (by hand): §4 is now a pointer to [Drawing aids](drawing_aids) §9; the Edit → Texts commands were opened, the rest is from the program source.
> The toolbar of the rich text editor: checked by hand on build `7d5728e20` on 2026-12-05 (a free text opened in **Edit text**, toolbar and the Source tab's right-click menu seen); keys read from source, `richtexteditor.cpp`.
> Earlier sections: the alignment dialog section was read from the source of build `3a06a1c6d` on 2026-12-01 (the Close button and the OK-only composite text dialog confirmed in the source); the rest was checked against build `b49ce16c4` on 2026-11-27.

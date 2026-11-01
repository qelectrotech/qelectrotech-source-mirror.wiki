# Symbols and parts: several at once, relay contacts, grouped parts lists

| Task | Section |
|---|---|
| Edit the information of several symbols at once | [1](#1-editing-several-symbols-at-once) |
| Choose how one relay shows its contacts | [2](#2-relay-contact-display) |
| Export a parts list with identical parts added up | [3](#3-grouped-parts-list) |
| Where a symbol is, taken from its folio | [4](#4-the-place-of-a-symbol) |

---

## 1. Editing several symbols at once

Select several symbols and the information panel edits **all of them together**.
The panel says *Elements edited: n*, and if other items are selected too,
*Other selected items, left unchanged: n*.

* A field on which the symbols differ shows the placeholder **Multiple values**.
  Leave it alone and every symbol keeps its own; type something and every
  symbol gets it.
* Each field has a restore button, tooltip *Restore the values the elements
  had*, that undoes your edit of that field.
* The tick boxes act on all the symbols: **Exclude from the bill of
  materials**, **Function separation**, **Exclude from automatic numbering**,
  **Show name**.

---

## 2. Relay contact display

How a relay shows the contacts of its slave symbols is set **per relay**.
Select the relay and choose **Relay contact display...**. The dialog opens with
a reminder: *The contact display keeps its electrical links.*

| Control | Choices |
|---|---|
| **Appearance** | **Cross** or **Contact symbols** |
| **Position** | **Under device label**, **Below symbol**, **Folio footer**, **Manual position** |
| **Line thickness** | 0.1 to 10 |
| **Gap below symbol** | distance, when below the symbol |
| **Manual offset X / Y** | offset of the display's top left corner from the symbol |
| **Show defined contacts even when not linked** | also draw contacts the relay defines but that no slave uses yet |
| **Use the project setting** | drop this relay's own choices and follow the project |

For a manual position you can also Shift-drag the display on the folio. The
change is one undo step, *Change relay contact display*.

---

## 3. Grouped parts list

In the **Export to CSV** dialog (the bill of materials) tick **Group identical
parts and add up the quantities**. You then get one line per part: identical
manufacturer, part number and unit are added up, with the labels of the symbols
using it. It replaces the choices of the fields below it in the dialog.

See [Building a nomenclature query](nomenclature_query).

---

## 4. The place of a symbol

A project laid out by its folios (`=plant +location` in the title block) used
to show no place in the BOM, the nomenclature tables and queries, because the
symbols' own plant and location are empty unless typed into each one. The
database view now falls back to the **folio's plant and location when the
symbol has none of its own**, much as EPLAN builds a device tag from the page
structure. A symbol's own value still wins.

---

## See also

* [Project database](project_database)
* [Linking elements](element_linking)
* [Auto-numbering](autonumbering)
